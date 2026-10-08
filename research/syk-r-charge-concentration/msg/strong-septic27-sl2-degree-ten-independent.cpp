// Independent retained-witness verifier. No seed projection or author code.
// Adapted from the accepted independent quintic audit, without reading the
// author septic implementation. Physical execution waits for author FULL_PASS
// and a root-supplied immutable retained-bank manifest.
#include "strong-septic27-sl2-degree-ten-independent-arithmetic.hpp"
#include <algorithm>
#include <bit>
#include <cfenv>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
#include <sys/resource.h>

namespace {
using U32 = std::uint32_t;
using U64 = std::uint64_t;
constexpr U32 prime = 65521;
constexpr U32 full = (U32(1) << 27) - 1;
using Clock = std::chrono::steady_clock;
const auto process_start = Clock::now();

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
}
double elapsed() {
    return std::chrono::duration<double>(Clock::now() - process_start).count();
}
void progress(const std::string& phase) {
    std::cout << std::fixed << std::setprecision(3) << elapsed() << "s " << phase << '\n' << std::flush;
}
U64 rss() {
    rusage usage{};
    require(getrusage(RUSAGE_SELF, &usage) == 0, "getrusage failed");
    return static_cast<U64>(usage.ru_maxrss);
}
template<class T> void write_array(const std::string& path, const std::vector<T>& data) {
    require(!std::filesystem::exists(path), "refusing existing output " + path);
    std::ofstream out(path, std::ios::binary | std::ios::trunc);
    require(bool(out), "cannot open output " + path);
    out.write(reinterpret_cast<const char*>(data.data()), static_cast<std::streamsize>(data.size() * sizeof(T)));
    require(bool(out), "cannot write output " + path);
}
int index_sum(U32 mask) {
    int result = 0;
    while (mask) { int i = std::countr_zero(mask); result += i; mask &= mask - 1; }
    return result;
}
U32 reflect(U32 mask) {
    U32 result = 0;
    while (mask) { int i = std::countr_zero(mask); result |= U32(1) << (26 - i); mask &= mask - 1; }
    return result;
}
int cross_parity(U32 left, U32 right) {
    int result = 0;
    while (left) {
        int i = std::countr_zero(left);
        result ^= std::popcount(right & ((U32(1) << i) - 1)) & 1;
        left &= left - 1;
    }
    return result;
}

// Enumerates masks in lexicographic tuple order, without character enumeration.
template<class Callback>
void subsets(const std::vector<int>& pool, int start, int count, int sum, U32 mask, Callback& emit) {
    if (count == 0) { if (sum == 0) emit(mask); return; }
    const int size = static_cast<int>(pool.size());
    if (size - start < count) return;
    int minimum = 0, maximum = 0;
    for (int a = 0; a < count; ++a) {
        minimum += pool[start + a];
        maximum += pool[size - 1 - a];
    }
    if (sum < minimum || sum > maximum) return;
    for (int at = start; at <= size - count; ++at) {
        subsets(pool, at + 1, count - 1, sum - pool[at], mask | (U32(1) << pool[at]), emit);
    }
}
struct Basis {
    std::vector<U32> mask;
    std::unordered_map<U32,U32> row;
};
Basis basis(int degree, int sum) {
    std::vector<int> pool(27); std::iota(pool.begin(), pool.end(), 0);
    Basis result;
    auto emit = [&](U32 mask) { result.mask.push_back(mask); };
    subsets(pool, 0, degree, sum, 0, emit);
    result.row.reserve(2 * result.mask.size() + 1);
    for (std::size_t i = 0; i < result.mask.size(); ++i)
        require(result.row.emplace(result.mask[i], static_cast<U32>(i)).second, "duplicate physical tuple");
    return result;
}
struct CSR {
    U32 columns = 0;
    std::vector<U32> pointer, column, value;
};
CSR pack(std::vector<std::vector<std::pair<U32,U32>>>& rows, U32 columns, U32 row_bound) {
    CSR result; result.columns = columns; result.pointer.push_back(0);
    U64 total = 0;
    for (const auto& row : rows) total += row.size();
    require(total <= std::numeric_limits<U32>::max(), "CSR total exceeds uint32");
    result.pointer.reserve(rows.size() + 1);
    result.column.reserve(static_cast<std::size_t>(total));
    result.value.reserve(static_cast<std::size_t>(total));
    for (auto& row : rows) {
        std::sort(row.begin(), row.end());
        require(row.size() <= row_bound, "sparse row cap exceeded");
        U32 previous = 0; bool first = true;
        for (auto [column,value] : row) {
            require(column < columns && value > 0 && value < prime, "invalid sparse entry");
            require(first || previous < column, "duplicate sparse coordinate");
            first = false; previous = column;
            result.column.push_back(column); result.value.push_back(value);
        }
        require(result.column.size() <= std::numeric_limits<U32>::max(), "CSR pointer overflow");
        result.pointer.push_back(static_cast<U32>(result.column.size()));
        std::vector<std::pair<U32,U32>>().swap(row);
    }
    return result;
}
void write_csr(const std::string& path, const CSR& matrix) {
    require(!std::filesystem::exists(path), "refusing existing CSR output");
    std::ofstream out(path, std::ios::binary | std::ios::trunc);
    require(bool(out), "cannot open CSR output");
    U32 rows = static_cast<U32>(matrix.pointer.size() - 1);
    U64 count = matrix.column.size();
    out.write(reinterpret_cast<const char*>(&rows), sizeof(rows));
    out.write(reinterpret_cast<const char*>(&matrix.columns), sizeof(matrix.columns));
    out.write(reinterpret_cast<const char*>(&count), sizeof(count));
    for (const auto* values : {&matrix.pointer, &matrix.column, &matrix.value})
        out.write(reinterpret_cast<const char*>(values->data()), static_cast<std::streamsize>(values->size() * sizeof(U32)));
    require(bool(out), "cannot write CSR output");
}
CSR raising(const Basis& source, const Basis& target) {
    std::vector<std::vector<std::pair<U32,U32>>> rows(target.mask.size());
    for (std::size_t col = 0; col < source.mask.size(); ++col) {
        U32 mask = source.mask[col], remainder = mask;
        while (remainder) {
            int i = std::countr_zero(remainder); remainder &= remainder - 1;
            if (i == 0 || (mask & (U32(1) << (i - 1)))) continue;
            U32 replacement = mask ^ (U32(1) << i) ^ (U32(1) << (i - 1));
            auto found = target.row.find(replacement);
            require(found != target.row.end(), "raising target missing");
            rows[found->second].emplace_back(static_cast<U32>(col), static_cast<U32>(i));
        }
    }
    return pack(rows, static_cast<U32>(source.mask.size()), 10);
}
std::vector<std::pair<U32,U32>> coefficient(const std::string& path) {
    std::ifstream input(path); std::string magic; U32 p = 0, count = 0;
    input >> magic >> p >> count;
    require(magic == "SEPTIC27_FIXED_INVARIANT_V1" && p == prime && count == 19138, "fixed coefficient header mismatch");
    std::vector<std::pair<U32,U32>> result;
    for (U32 a = 0; a < count; ++a) {
        U32 mask = 0, value = 0; input >> mask >> value;
        require(bool(input) && (mask & ~full) == 0 && std::popcount(mask) == 7 && index_sum(mask) == 91 && value < prime, "fixed coefficient coordinate mismatch");
        if (a != 0) {
            U32 difference = result.back().first ^ mask;
            require(difference != 0, "duplicate accepted coefficient support");
            U32 first_difference = U32(1) << std::countr_zero(difference);
            require((result.back().first & first_difference) != 0, "accepted coefficient supports are not lexicographic");
        }
        result.emplace_back(mask,value);
    }
    input >> std::ws;
    require(input.eof(), "unexpected coefficient text suffix");
    std::unordered_map<U32,U32> value_at;
    U32 nonzero = 0;
    for (auto [mask,value] : result) {
        require(value_at.emplace(mask,value).second, "duplicate coefficient support");
        if (value) ++nonzero;
    }
    require(nonzero == 19136, "fixed coefficient nonzero support mismatch");
    for (auto [mask,value] : result)
        require(value_at.at(reflect(mask)) == value, "fixed coefficient Weyl symmetry mismatch");
    return result;
}
CSR physical_kernel(int spin, const Basis& source, const std::vector<std::pair<U32,U32>>& C) {
    std::vector<std::vector<std::pair<U32,U32>>> rows(source.mask.size());
    U64 expected_entries = 0;
    for (auto [S, coefficient] : C) {
        if (!coefficient) continue;
        std::vector<int> complement;
        for (int i = 0; i < 27; ++i) if (!(S & (U32(1) << i))) complement.push_back(i);
        auto emit = [&](U32 I) {
            U32 T = full ^ (S | I), J = reflect(T);
            auto irow = source.row.find(I), jrow = source.row.find(J);
            require(irow != source.row.end() && jrow != source.row.end(), "kernel tuple weight mismatch");
            // Literal sign of the concatenation (S,I,T), then Weyl sorting.
            int parity = cross_parity(S,I) ^ cross_parity(S | I,T) ^ ((spin + 1) & 1);
            U32 value = parity ? prime - coefficient : coefficient;
            rows[irow->second].emplace_back(jrow->second,value);
            ++expected_entries;
        };
        subsets(complement, 0, 10, 130 - spin, 0, emit);
    }
    auto result = pack(rows, static_cast<U32>(source.mask.size()), 1768);
    require(result.column.size() == expected_entries, "kernel entry count mismatch");
    for (U32 row = 0; row < source.mask.size(); ++row) {
        for (U32 at = result.pointer[row]; at < result.pointer[row + 1]; ++at) {
            U32 col = result.column[at];
            auto begin = result.column.begin() + result.pointer[col];
            auto end = result.column.begin() + result.pointer[col + 1];
            auto other = std::lower_bound(begin,end,row);
            require(other != end && *other == row, "kernel transpose entry missing");
            require(result.value[static_cast<std::size_t>(other - result.column.begin())] == result.value[at], "kernel not symmetric");
        }
    }
    return result;
}
std::vector<U32> read_H(const std::string& path, std::size_t count) {
    std::ifstream input(path, std::ios::binary | std::ios::ate);
    require(bool(input), "cannot open retained H");
    require(input.tellg() == static_cast<std::streamoff>(count * sizeof(U32)), "retained H size mismatch");
    input.seekg(0);
    std::vector<U32> result(count);
    input.read(reinterpret_cast<char*>(result.data()), static_cast<std::streamsize>(count * sizeof(U32)));
    require(bool(input), "retained H read failed");
    for (U32 value : result) require(value < prime, "noncanonical retained H entry");
    return result;
}
void check_highest(const CSR& E, const std::vector<U32>& H, std::size_t w, std::size_t n) {
    for (std::size_t col = 0; col < n; ++col) {
        for (std::size_t row = 0; row + 1 < E.pointer.size(); ++row) {
            U32 sum = 0;
            for (U32 at = E.pointer[row]; at < E.pointer[row + 1]; ++at)
                sum += E.value[at] * H[col * w + E.column[at]];
            require(sum <= 17035200, "raising accumulation bound violated");
            require(sum % prime == 0, "retained H fails exact raising equation");
        }
    }
}
std::vector<double> image(const CSR& M, const std::vector<U32>& H, std::size_t w, std::size_t n) {
    std::vector<double> F(w * n);
    for (std::size_t col = 0; col < n; ++col) {
        for (std::size_t row = 0; row < w; ++row) {
            U64 sum = 0;
            for (U32 at = M.pointer[row]; at < M.pointer[row + 1]; ++at)
                sum += U64(M.value[at]) * H[col * w + M.column[at]];
            require(sum <= U64(1768) * (prime - 1) * (prime - 1), "image accumulation bound violated");
            F[col * w + row] = static_cast<double>(sum % prime);
        }
    }
    return F;
}
void write_image(const std::string& path, const std::vector<double>& F) {
    require(!std::filesystem::exists(path), "refusing existing image output");
    std::ofstream out(path, std::ios::binary | std::ios::trunc);
    require(bool(out), "cannot open image output");
    constexpr std::size_t chunk = 262144;
    std::vector<U32> temporary;
    for (std::size_t start = 0; start < F.size(); start += chunk) {
        std::size_t count = std::min(chunk,F.size() - start); temporary.resize(count);
        for (std::size_t i = 0; i < count; ++i) temporary[i] = static_cast<U32>(F[start + i]);
        out.write(reinterpret_cast<const char*>(temporary.data()), static_cast<std::streamsize>(count * sizeof(U32)));
    }
    require(bool(out), "cannot write image output");
}
void json_array(std::ostream& out, const std::vector<U32>& values) {
    out << '[';
    for (std::size_t i = 0; i < values.size(); ++i) { if (i) out << ','; out << values[i]; }
    out << ']';
}
void contract_check() {
    static_assert(std::endian::native == std::endian::little, "file contract requires little endian host");
    static_assert(sizeof(U32) == 4 && sizeof(U64) == 8);
    static_assert(sizeof(double) == 8 && std::numeric_limits<double>::digits == 53 && std::numeric_limits<double>::is_iec559);
    require(std::fesetround(FE_TONEAREST) == 0 && std::fegetround() == FE_TONEAREST, "round-to-nearest unavailable");
}
}

int main(int argc, char** argv) {
    try {
        contract_check();
        if (argc == 2 && std::string(argv[1]) == "--contract") {
            std::cout << "{\"binary64_bits\":53,\"little_endian\":true,\"round_to_nearest\":true,\"arithmetic\":\"explicit positive binary64 FMA; uint64 modular sparse action and determinant\"}\n";
            return 0;
        }
        require(argc == 8, "usage: verifier spin width order H.bin accepted-C.txt output-prefix raising-width");
        int spin = std::stoi(argv[1]);
        std::size_t w = std::stoull(argv[2]), n = std::stoull(argv[3]), expected_raising = std::stoull(argv[7]);
        require(spin >= 0 && spin <= 85 && spin != 84 && w > 0 && w <= 165821 && n > 0 && n <= 4976, "invalid block parameters");
        const std::string prefix = argv[6];
        progress("begin spin " + std::to_string(spin));
        auto source = basis(10,130-spin), target = basis(10,129-spin);
        require(source.mask.size() == w && target.mask.size() == expected_raising, "physical weight dimension differs from frozen count");
        write_array(prefix + "-source-mask.bin",source.mask);
        write_array(prefix + "-raising-target-mask.bin",target.mask);
        auto C = coefficient(argv[5]);
        std::vector<U32> Cvalues; for (auto [mask,value] : C) Cvalues.push_back(value);
        write_array(prefix + "-coefficient.bin",Cvalues);
        auto E = raising(source,target);
        const U64 raising_nnz = E.column.size();
        write_csr(prefix + "-raising.csr",E);
        auto H = read_H(argv[4],w*n);
        check_highest(E,H,w,n);
        E = CSR{};
        target = Basis{};
        const double highest_seconds = elapsed();
        progress("complete all retained highest-vector equations");
        auto M = physical_kernel(spin,source,C);
        const U64 kernel_nnz = M.column.size();
        write_csr(prefix + "-kernel.csr",M);
        source = Basis{};
        const double kernel_seconds = elapsed();
        progress("complete physical kernel and exact symmetry");
        auto F = image(M,H,w,n);
        M = CSR{};
        write_image(prefix + "-image.bin",F);
        const double image_seconds = elapsed();
        progress("complete exact uint64 image");
        std::vector<double> Hd(H.begin(),H.end());
        std::vector<U32>().swap(H);
        std::vector<U32> B;
        p10audit::gram(Hd.data(),F.data(),w,n,B);
        require(B.size() == n*n, "Gram shape mismatch");
        for (std::size_t a = 0; a < n; ++a)
            for (std::size_t b = 0; b < n; ++b)
                require(B[a*n+b] < prime && B[a*n+b] == B[b*n+a], "complete Gram symmetry failed");
        const double gram_seconds = elapsed();
        progress("complete every Gram entry and symmetry");
        write_array(prefix + "-gram-full.bin",B);
        std::vector<U32> triangle; triangle.reserve(n*(n+1)/2);
        for (std::size_t a = 0; a < n; ++a)
            for (std::size_t b = a; b < n; ++b) triangle.push_back(B[a*n+b]);
        write_array(prefix + "-gram-upper.bin",triangle);
        std::vector<double>().swap(Hd);
        std::vector<double>().swap(F);
        std::vector<U32>().swap(triangle);
        auto det = p10audit::determinant(B,n);
        const double determinant_seconds = elapsed();
        progress(std::string("determinant ") + (det.nonsingular ? "nonzero " : "zero ") + std::to_string(det.determinant));
        require(!std::filesystem::exists(prefix + "-result.json"), "refusing existing result");
        std::ofstream record(prefix + "-result.json");
        require(bool(record), "cannot write result JSON");
        record << std::setprecision(17)
               << "{\"spin\":" << spin << ",\"prime\":" << prime << ",\"width\":" << w << ",\"order\":" << n
               << ",\"raising_width\":" << expected_raising << ",\"H_entries_checked\":" << w*n
               << ",\"raising_residual_entries_checked\":" << expected_raising*n
               << ",\"raising_nnz\":" << raising_nnz << ",\"kernel_nnz\":" << kernel_nnz
               << ",\"image_entries_reconstructed\":" << w*n << ",\"Gram_entries_reconstructed\":" << n*n
               << ",\"Gram_triangle_entries\":" << n*(n+1)/2 << ",\"full_Gram_multiply_accumulates\":" << U64(w)*n*n
               << ",\"determinant\":" << det.determinant << ",\"nonsingular\":" << (det.nonsingular ? "true" : "false")
               << ",\"determinant_trailing_updates\":" << det.trailing_updates << ",\"pivot_rows\":";
        json_array(record,det.pivot_rows); record << ",\"pivots\":"; json_array(record,det.pivots);
        record << ",\"cumulative_seconds\":{\"highest\":" << highest_seconds << ",\"kernel\":" << kernel_seconds
               << ",\"image\":" << image_seconds << ",\"Gram\":" << gram_seconds << ",\"determinant\":" << determinant_seconds
               << "},\"max_rss_native\":" << rss() << ",\"rss_note\":\"Darwin reports bytes; Linux reports KiB\"}\n";
        require(bool(record), "result write failed");
        return det.nonsingular ? 0 : 2;
    } catch (const std::exception& error) {
        std::cerr << "independent audit stopped: " << error.what() << '\n';
        return 1;
    }
}
