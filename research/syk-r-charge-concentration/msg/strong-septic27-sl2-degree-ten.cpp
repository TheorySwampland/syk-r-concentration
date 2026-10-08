// Fixed septic27 degree-ten implementation for one prescribed coefficient.
// Compilation and synthetic validation do not execute the physical certificate.
#include "strong-septic27-sl2-degree-ten-backend.hpp"
#include "strong-septic27-sl2-degree-ten-projector.hpp"
#include "strong-quintic25-sl2-degree-ten-shake.hpp"
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <mutex>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>
#include <sys/resource.h>

#if !defined(__APPLE__) || !defined(__aarch64__)
#error "The frozen physical implementation is Darwin arm64 only."
#endif
#if defined(__FAST_MATH__)
#error "Fast math is forbidden for the exact physical implementation."
#endif

namespace fs = std::filesystem;
using u32 = std::uint32_t;
using u64 = std::uint64_t;
using Clock = std::chrono::steady_clock;
constexpr u32 P = 65521;
constexpr u32 FULL = (1u << 27) - 1;
constexpr u32 BAD = std::numeric_limits<u32>::max();
constexpr std::size_t BATCH = 16;
constexpr std::size_t WORKERS = 4;
constexpr std::array<u32, 86> WEIGHT = {165821, 165661, 165046, 164118, 162745, 161073, 158976, 156605, 153840, 150832, 147468, 143900, 140021, 135982, 131680, 127268, 122645, 117959, 113117, 108262, 103303, 98377, 93398, 88496, 83588, 78796, 74037, 69429, 64891, 60528, 56265, 52198, 48252, 44516, 40917, 37534, 34298, 31279, 28409, 25753, 23246, 20941, 18780, 16811, 14975, 13316, 11779, 10401, 9134, 8008, 6978, 6072, 5249, 4531, 3883, 3325, 2823, 2396, 2015, 1694, 1410, 1174, 965, 795, 646, 526, 421, 339, 267, 212, 164, 128, 97, 75, 55, 42, 30, 22, 15, 11, 7, 5, 3, 2, 1, 1};
constexpr std::array<u32, 86> MULTIPLICITY = {160, 615, 928, 1373, 1672, 2097, 2371, 2765, 3008, 3364, 3568, 3879, 4039, 4302, 4412, 4623, 4686, 4842, 4855, 4959, 4926, 4979, 4902, 4908, 4792, 4759, 4608, 4538, 4363, 4263, 4067, 3946, 3736, 3599, 3383, 3236, 3019, 2870, 2656, 2507, 2305, 2161, 1969, 1836, 1659, 1537, 1378, 1267, 1126, 1030, 906, 823, 718, 648, 558, 502, 427, 381, 321, 284, 236, 209, 170, 149, 120, 105, 82, 72, 55, 48, 36, 31, 22, 20, 13, 12, 8, 7, 4, 4, 2, 2, 1, 1, 0, 1};
constexpr std::array<u32, 86> INCOMING = {1, 0, 1, 1, 2, 1, 3, 2, 3, 3, 4, 3, 5, 4, 4, 4, 4, 3, 4, 3, 3, 3, 3, 2, 3, 2, 2, 2, 2, 1, 2, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
constexpr std::array<u32, 86> TARGET = {159, 615, 927, 1372, 1670, 2096, 2368, 2763, 3005, 3361, 3564, 3876, 4034, 4298, 4408, 4619, 4682, 4839, 4851, 4956, 4923, 4976, 4899, 4906, 4789, 4757, 4606, 4536, 4361, 4262, 4065, 3945, 3735, 3598, 3382, 3236, 3018, 2870, 2656, 2507, 2305, 2161, 1969, 1836, 1659, 1537, 1378, 1267, 1126, 1030, 906, 823, 718, 648, 558, 502, 427, 381, 321, 284, 236, 209, 170, 149, 120, 105, 82, 72, 55, 48, 36, 31, 22, 20, 13, 12, 8, 7, 4, 4, 2, 2, 1, 1, 0, 1};
constexpr const char* SEED = "syk-r-charge-concentration/strong-septic27/p10-dense-v1/projected-c7-v1";
static_assert(std::endian::native == std::endian::little);
static_assert(sizeof(u32) == 4 && sizeof(u64) == 8);
static_assert(sizeof(std::vector<u32>) == 24, "Frozen libc++ vector metadata size differs");
static_assert(sizeof(septic27_p10_projector::SmallRow) == 52);
static_assert(P == septic27_p10_projector::P);

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
}
std::string escaped(const std::string& s) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : s) {
        if (c == '"' || c == '\\') out << '\\' << static_cast<char>(c);
        else if (c == '\n') out << "\\n";
        else if (c == '\r') out << "\\r";
        else if (c == '\t') out << "\\t";
        else if (c < 32) out << "\\u" << std::hex << std::setw(4) << std::setfill('0') << unsigned(c) << std::dec;
        else out << static_cast<char>(c);
    }
    out << '"';
    return out.str();
}
u64 peak_rss_bytes() {
    rusage r{};
    require(getrusage(RUSAGE_SELF, &r) == 0, "getrusage failed");
    return static_cast<u64>(r.ru_maxrss); // Darwin reports bytes.
}
struct Progress {
    Clock::time_point start = Clock::now();
    Clock::time_point last = start;
    int spin = -1;
    std::string phase = "initial";
    double elapsed() const { return std::chrono::duration<double>(Clock::now() - start).count(); }
    void emit(const std::string& next, u64 done = 0, u64 total = 0, bool force = true) {
        phase = next;
        const auto now = Clock::now();
        if (!force && std::chrono::duration<double>(now - last).count() < 10.0) return;
        last = now;
        std::cout << "{\"event\":\"progress\",\"spin\":" << spin
                  << ",\"phase\":" << escaped(phase) << ",\"done\":" << done
                  << ",\"total\":" << total << ",\"elapsed_seconds\":" << std::setprecision(12)
                  << elapsed() << ",\"peak_rss_bytes\":" << peak_rss_bytes() << "}\n" << std::flush;
    }
};
std::ofstream new_file(const fs::path& path, bool binary = false) {
    require(!fs::exists(path), "Refusing existing artifact: " + path.string());
    std::ofstream out(path, std::ios::out | (binary ? std::ios::binary : std::ios::openmode(0)));
    require(bool(out), "Cannot create artifact: " + path.string());
    out.exceptions(std::ios::badbit | std::ios::failbit);
    return out;
}
void write_u32(std::ostream& out, const u32* values, std::size_t count) {
    out.write(reinterpret_cast<const char*>(values), static_cast<std::streamsize>(4 * count));
}
std::string spin_name(int j) {
    std::ostringstream out;
    out << "spin-" << std::setw(3) << std::setfill('0') << j;
    return out.str();
}
u32 sum_indices(u32 mask) {
    u32 sum = 0;
    while (mask) { const u32 i = std::countr_zero(mask); sum += i; mask &= mask - 1; }
    return sum;
}
bool lex_less(u32 a, u32 b) {
    const u32 different = a ^ b;
    return different && ((a & (different & (0u - different))) != 0);
}
u32 reversed(u32 mask) {
    u32 out = 0;
    while (mask) { const u32 i = std::countr_zero(mask); out |= 1u << (26 - i); mask &= mask - 1; }
    return out;
}
u32 inverse(u32 value) {
    require(value != 0 && value < P, "Nonunit modular inverse");
    u64 x = value, result = 1;
    for (u32 exponent = P - 2; exponent; exponent >>= 1) {
        if (exponent & 1u) result = result * x % P;
        x = x * x % P;
    }
    return static_cast<u32>(result);
}
struct Term { u32 mask; u32 coefficient; };
std::vector<Term> read_coefficient(const fs::path& input) {
    std::ifstream in(input);
    require(bool(in), "Cannot read accepted coefficient input");
    std::string magic;
    u32 prime = 0, count = 0;
    in >> magic >> prime >> count;
    require(magic == "SEPTIC27_FIXED_INVARIANT_V1" && prime == P && count == 19138,
            "Accepted coefficient header differs");
    std::vector<Term> all;
    all.reserve(count);
    for (u32 a = 0; a < count; ++a) {
        Term t{};
        in >> t.mask >> t.coefficient;
        require(bool(in) && t.mask <= FULL && std::popcount(t.mask) == 7 && sum_indices(t.mask) == 91,
                "Invalid accepted septic coordinate");
        require(t.coefficient < P, "Noncanonical accepted coefficient");
        require(all.empty() || lex_less(all.back().mask, t.mask), "Accepted septic tuple order differs");
        all.push_back(t);
    }
    std::vector<Term> nonzero;
    for (const auto& t : all) {
        const u32 reverse = reversed(t.mask);
        const auto it = std::lower_bound(all.begin(), all.end(), reverse,
                                        [](const Term& x, u32 key) { return lex_less(x.mask, key); });
        require(it != all.end() && it->mask == reverse && it->coefficient == t.coefficient,
                "Fixed septic Weyl invariance check failed");
        if (t.coefficient) nonzero.push_back(t);
    }
    require(nonzero.size() == 19136, "Accepted modular support differs");
    return nonzero;
}
u64 basis_vector_metadata_bytes(const std::vector<std::vector<u32>>& mask,
                                const std::vector<septic27_p10_projector::Operator>& up,
                                const std::vector<septic27_p10_projector::Operator>& down) {
    return mask.capacity() * sizeof(std::vector<u32>)
         + (up.capacity() + down.capacity()) * sizeof(septic27_p10_projector::Operator);
}
struct Basis {
    std::vector<std::vector<u32>> mask{86};
    std::vector<u32> index;
    std::vector<std::size_t> weight;
    std::vector<septic27_p10_projector::Operator> up{86}, down{86};
    u64 operator_entries = 0;
    u64 storage_bytes = 0;
    void enumerate(unsigned next, unsigned left, unsigned sum, u32 chosen) {
        if (left == 0) {
            if (sum <= 130) {
                const unsigned j = 130 - sum;
                require(j <= 85, "Unexpected physical weight");
                mask[j].push_back(chosen);
            }
            return;
        }
        const unsigned min_rest = left * (2 * next + left - 1) / 2;
        if (sum + min_rest > 130) return;
        for (unsigned i = next; i + left <= 27; ++i)
            enumerate(i + 1, left - 1, sum + i, chosen | (1u << i));
    }
    explicit Basis(Progress& progress) : index(1u << 27, BAD), weight(WEIGHT.begin(), WEIGHT.end()) {
        progress.emit("enumerate-lexicographic-degree-ten-weight-banks");
        for (unsigned j = 0; j <= 85; ++j) mask[j].reserve(WEIGHT[j]);
        enumerate(0, 10, 0, 0);
        for (unsigned j = 0; j <= 85; ++j) {
            require(mask[j].size() == WEIGHT[j], "Raw weight dimension differs from frozen count");
            for (u32 r = 0; r < mask[j].size(); ++r) {
                require(index[mask[j][r]] == BAD, "Duplicate physical mask");
                require(r == 0 || lex_less(mask[j][r - 1], mask[j][r]), "Raw tuple ordering differs");
                index[mask[j][r]] = r;
            }
            storage_bytes += mask[j].capacity() * sizeof(u32);
        }
        storage_bytes += index.capacity() * sizeof(u32) + weight.capacity() * sizeof(std::size_t);
        storage_bytes += basis_vector_metadata_bytes(mask, up, down);
        progress.emit("construct-exact-raising-lowering-gather-cache");
        for (unsigned t = 0; t < 85; ++t) {
            up[t].resize(WEIGHT[t + 1]);
            down[t].resize(WEIGHT[t]);
            for (u32 r = 0; r < WEIGHT[t + 1]; ++r) {
                const u32 target = mask[t + 1][r];
                auto& row = up[t][r];
                for (u32 bits = target; bits; bits &= bits - 1) {
                    const u32 k = std::countr_zero(bits);
                    if (k == 26 || (target & (1u << (k + 1)))) continue;
                    const u32 source = (target ^ (1u << k)) | (1u << (k + 1));
                    require(index[source] < WEIGHT[t], "Raising cache source index missing");
                    row.index[row.count] = index[source];
                    row.coefficient[row.count] = static_cast<std::uint8_t>(k + 1);
                    ++row.count;
                }
                operator_entries += row.count;
            }
            for (u32 r = 0; r < WEIGHT[t]; ++r) {
                const u32 target = mask[t][r];
                auto& row = down[t][r];
                for (u32 bits = target; bits; bits &= bits - 1) {
                    const u32 k = std::countr_zero(bits);
                    if (k == 0 || (target & (1u << (k - 1)))) continue;
                    const u32 source = (target ^ (1u << k)) | (1u << (k - 1));
                    require(index[source] < WEIGHT[t + 1], "Lowering cache source index missing");
                    row.index[row.count] = index[source];
                    row.coefficient[row.count] = static_cast<std::uint8_t>(27 - k);
                    ++row.count;
                }
                operator_entries += row.count;
            }
            storage_bytes += (up[t].capacity() + down[t].capacity()) * sizeof(septic27_p10_projector::SmallRow);
            progress.emit("construct-exact-raising-lowering-gather-cache", t + 1, 85, false);
        }
        progress.emit("physical-weight-banks-and-operator-cache-checked", operator_entries, storage_bytes);
    }
};
struct Kernel {
    std::vector<u32> offset, column, value;
    u64 pair_checks = 0;
    std::size_t max_row = 0;
    u64 storage_bytes() const {
        return 4ULL * (offset.capacity() + column.capacity() + value.capacity());
    }
};
Kernel make_kernel(int j, const Basis& basis, const std::vector<Term>& coefficient, Progress& progress) {
    const std::size_t w = WEIGHT[j];
    Kernel m;
    m.offset.resize(w + 1);
    // The fixed reserve makes CSR capacity part of the proved memory bound.
    const std::size_t cap = std::min<std::size_t>(1768 * w, w * w);
    m.column.reserve(cap);
    m.value.reserve(cap);
    std::vector<std::pair<u32, u32>> row;
    row.reserve(1768);
    for (std::size_t r = 0; r < w; ++r) {
        row.clear();
        const u32 I = basis.mask[j][r];
        for (const auto& term : coefficient) {
            ++m.pair_checks;
            if (term.mask & I) continue;
            const u32 remainder = FULL ^ (term.mask | I);
            const u32 J = reversed(remainder);
            const u32 c = basis.index[J];
            require(c < w, "Physical paired column is missing");
            unsigned parity = 0;
            for (u32 bits = term.mask; bits; bits &= bits - 1) {
                const u32 k = std::countr_zero(bits);
                parity ^= std::popcount(I & ((1u << k) - 1)) & 1u;
            }
            // Literal top sorting has parity inv(S,I)+(85-j), and Weyl has
            // parity j+1. The last two cancel, leaving inv(S,I) exactly.
            const u32 value = parity ? P - term.coefficient : term.coefficient;
            row.emplace_back(c, value);
        }
        std::sort(row.begin(), row.end());
        for (std::size_t k = 0; k < row.size();) {
            const u32 column = row[k].first;
            u64 value = 0;
            do { value += row[k].second; ++k; } while (k < row.size() && row[k].first == column);
            const u32 reduced = static_cast<u32>(value % P);
            if (reduced) { m.column.push_back(column); m.value.push_back(reduced); }
        }
        m.offset[r + 1] = static_cast<u32>(m.column.size());
        const std::size_t length = m.offset[r + 1] - m.offset[r];
        require(length <= 1768 && m.column.size() <= cap, "Physical sparse row bound exceeded");
        m.max_row = std::max(m.max_row, length);
        progress.emit("assemble-literal-symmetric-physical-kernel", r + 1, w, false);
    }
    for (std::size_t r = 0; r < w; ++r) {
        for (u32 k = m.offset[r]; k < m.offset[r + 1]; ++k) {
            const u32 c = m.column[k];
            const auto begin = m.column.begin() + m.offset[c];
            const auto end = m.column.begin() + m.offset[c + 1];
            const auto found = std::lower_bound(begin, end, static_cast<u32>(r));
            require(found != end && *found == r, "Physical kernel symmetry support failed");
            const auto position = static_cast<std::size_t>(found - m.column.begin());
            require(m.value[position] == m.value[k], "Physical kernel symmetry coefficient failed");
        }
        progress.emit("check-every-physical-kernel-transpose-entry", r + 1, w, false);
    }
    progress.emit("physical-kernel-symmetry-passed", m.column.size(), w);
    return m;
}
std::vector<std::uint8_t> candidate_bytes(int j, std::size_t a, std::size_t w) {
    const std::string seed(SEED);
    std::vector<std::uint8_t> input(seed.begin(), seed.end());
    input.push_back(0);
    for (u32 x : {static_cast<u32>(j), static_cast<u32>(a)})
        for (unsigned b = 0; b < 4; ++b) input.push_back(static_cast<std::uint8_t>(x >> (8 * b)));
    return p10_shake::shake256(input, 2 * w);
}
struct ProjectionStats { u64 updates = 0, scalar_updates = 0, peak_workspace_bytes = 0; };
std::vector<u32> make_highest(int j, const Basis& basis, const fs::path& directory,
                              Progress& progress, ProjectionStats& stats) {
    const std::size_t w = WEIGHT[j], n = TARGET[j];
    std::vector<u32> H(w * n);
    auto archive = new_file(directory / (spin_name(j) + "-H.u32le"), true);
    std::vector<u32> column(w);
    for (std::size_t first = 0; first < n; first += BATCH) {
        const std::size_t batch = std::min(BATCH, n - first);
        std::vector<u32> input(w * batch);
        for (std::size_t b = 0; b < batch; ++b) {
            const auto bytes = candidate_bytes(j, first + b, w);
            for (std::size_t r = 0; r < w; ++r)
                input[r * batch + b] = (static_cast<u32>(bytes[2 * r]) |
                                       (static_cast<u32>(bytes[2 * r + 1]) << 8)) % P;
        }
        auto projected = septic27_p10_projector::project_batch(j, 85, basis.weight, basis.up, basis.down,
                                                      std::move(input), batch);
        stats.updates += projected.updates;
        stats.scalar_updates += projected.scalar_updates;
        stats.peak_workspace_bytes = std::max<u64>(stats.peak_workspace_bytes, projected.peak_workspace_bytes);
        require(projected.values.size() == w * batch, "Projector result shape differs");
        for (std::size_t b = 0; b < batch; ++b) {
            for (std::size_t r = 0; r < w; ++r) {
                const u32 x = projected.values[r * batch + b];
                require(x < P, "Projector result is not canonical");
                H[r * n + first + b] = x;
                column[r] = x;
            }
            write_u32(archive, column.data(), column.size());
        }
        archive.flush();
        progress.emit("project-and-check-and-retain-fixed-dense-columns", first + batch, n, true);
    }
    archive.close();
    return H;
}
template<class Function>
void parallel_rows(std::size_t count, Function function) {
    std::atomic<bool> failed{false};
    std::exception_ptr error;
    std::mutex mutex;
    auto worker = [&](std::size_t id) {
        try {
            for (std::size_t r = id; r < count && !failed.load(std::memory_order_relaxed); r += WORKERS)
                function(r, id);
        } catch (...) {
            failed.store(true, std::memory_order_relaxed);
            std::lock_guard<std::mutex> lock(mutex);
            if (!error) error = std::current_exception();
        }
    };
    std::array<std::thread, WORKERS - 1> threads;
    try {
        for (std::size_t t = 1; t < WORKERS; ++t) threads[t - 1] = std::thread(worker, t);
    } catch (...) {
        failed.store(true, std::memory_order_relaxed);
        for (auto& thread : threads) if (thread.joinable()) thread.join();
        throw;
    }
    worker(0);
    for (auto& thread : threads) thread.join();
    if (error) std::rethrow_exception(error);
}
void apply_kernel(const Kernel& m, const std::vector<double>& Hd, std::size_t w, std::size_t n,
                  std::vector<double>& Fd, Progress& progress) {
    Fd.assign(w * n, 0.0);
    std::atomic<std::size_t> done{0};
    parallel_rows(w, [&](std::size_t r, std::size_t worker) {
        double* output = Fd.data() + r * n;
        for (u32 k = m.offset[r]; k < m.offset[r + 1]; ++k) {
            const double coefficient = static_cast<double>(m.value[k]);
            const double* input = Hd.data() + static_cast<std::size_t>(m.column[k]) * n;
            const float64x2_t multiplier = vdupq_n_f64(coefficient);
            std::size_t c = 0;
            for (; c + 2 <= n; c += 2) {
                const auto value = vfmaq_f64(vld1q_f64(output + c), vld1q_f64(input + c), multiplier);
                vst1q_f64(output + c, value);
            }
            if (c < n) output[c] = std::fma(input[c], coefficient, output[c]);
        }
        constexpr u64 bound = 1768ULL * (P - 1) * (P - 1);
        for (std::size_t c = 0; c < n; ++c) {
            const double x = output[c];
            require(std::isfinite(x) && x >= 0.0 && x <= static_cast<double>(bound) && std::floor(x) == x,
                    "Sparse binary64 dot violates the exact-integer contract");
            const auto integer = static_cast<std::int64_t>(x);
            const u32 residue = static_cast<u32>(integer % P);
            output[c] = static_cast<double>(residue); // Reduce before the Gram multiplication.
        }
        const std::size_t finished = done.fetch_add(1, std::memory_order_relaxed) + 1;
        if (worker == 0) progress.emit("exact-sparse-kernel-times-highest-bank", finished, w, false);
    });
    progress.emit("sparse-image-canonical-reduction-passed", w, w);
}
struct Determinant {
    u32 value = 1;
    int first_zero_pivot_column = -1;
    std::vector<u32> pivot_rows, pivot_values;
};
Determinant determinant(std::vector<u32>& a, std::size_t n, Progress& progress) {
    Determinant out;
    out.pivot_rows.reserve(n);
    out.pivot_values.reserve(n);
    for (std::size_t k = 0; k < n; ++k) {
        std::size_t pivot = k;
        while (pivot < n && a[pivot * n + k] == 0) ++pivot;
        if (pivot == n) {
            out.value = 0;
            out.first_zero_pivot_column = static_cast<int>(k);
            return out; // This is a zero determinant, not a claimed rank k.
        }
        out.pivot_rows.push_back(static_cast<u32>(pivot));
        if (pivot != k) {
            for (std::size_t c = k; c < n; ++c) std::swap(a[k * n + c], a[pivot * n + c]);
            out.value = out.value ? P - out.value : 0;
        }
        const u32 diagonal = a[k * n + k];
        out.pivot_values.push_back(diagonal);
        out.value = static_cast<u32>(static_cast<u64>(out.value) * diagonal % P);
        const u32 inv = inverse(diagonal);
        for (std::size_t r = k + 1; r < n; ++r) {
            const u32 factor = static_cast<u32>(static_cast<u64>(a[r * n + k]) * inv % P);
            a[r * n + k] = 0;
            if (!factor) continue;
            for (std::size_t c = k + 1; c < n; ++c) {
                const u32 product = static_cast<u32>(static_cast<u64>(factor) * a[k * n + c] % P);
                const u32 old = a[r * n + c];
                a[r * n + c] = old >= product ? old - product : old + P - product;
            }
        }
        progress.emit("exact-modular-determinant-elimination", k + 1, n, false);
    }
    return out;
}
void json_array(std::ostream& out, const std::vector<u32>& values) {
    out << '[';
    for (std::size_t i = 0; i < values.size(); ++i) { if (i) out << ','; out << values[i]; }
    out << ']';
}
struct BlockResult {
    int spin = -1;
    u32 determinant = 0;
    int first_zero_pivot_column = -1;
    u64 kernel_nnz = 0, kernel_pair_checks = 0, kernel_storage_bytes = 0;
    std::size_t max_kernel_row = 0;
    ProjectionStats projection;
    double elapsed_seconds = 0;
};
BlockResult run_block(int j, const Basis& basis, const std::vector<Term>& coefficient,
                      const fs::path& directory, Progress& progress) {
    progress.spin = j;
    progress.emit("begin-fixed-spin", WEIGHT[j], TARGET[j]);
    const auto started = Clock::now();
    const std::size_t w = WEIGHT[j], n = TARGET[j];
    BlockResult result;
    result.spin = j;
    auto masks = new_file(directory / (spin_name(j) + "-mask.u32le"), true);
    write_u32(masks, basis.mask[j].data(), w);
    masks.close();
    std::vector<u32> Hu = make_highest(j, basis, directory, progress, result.projection);
    Kernel m = make_kernel(j, basis, coefficient, progress);
    result.kernel_nnz = m.column.size();
    result.kernel_pair_checks = m.pair_checks;
    result.kernel_storage_bytes = m.storage_bytes();
    result.max_kernel_row = m.max_row;
    std::vector<double> Hd(Hu.begin(), Hu.end());
    std::vector<u32>().swap(Hu); // Retained on disk; no longer needed after canonical conversion.
    std::vector<double> Fd;
    apply_kernel(m, Hd, w, n, Fd, progress);
    std::vector<double> Bd(n * n);
    progress.emit("full-exact-binary64-gram", 0, static_cast<u64>(w) * n * n);
    septic27_p10_backend::gram_exact(Hd.data(), Fd.data(), w, n, Bd.data());
    std::vector<u32> B(n * n);
    for (std::size_t k = 0; k < B.size(); ++k) {
        const double x = Bd[k];
        require(std::isfinite(x) && x >= 0.0 && x <= static_cast<double>(septic27_p10_backend::max_dot) && std::floor(x) == x,
                "Gram binary64 output violates the exact-integer contract");
        B[k] = static_cast<u32>(static_cast<std::int64_t>(x) % P);
    }
    for (std::size_t r = 0; r < n; ++r) for (std::size_t c = r + 1; c < n; ++c) {
        if (B[r * n + c] != B[c * n + r]) {
            auto failed = new_file(directory / (spin_name(j) + "-Gram-nonsymmetric-full.u32le"), true);
            write_u32(failed, B.data(), B.size());
            failed.close();
            throw std::runtime_error("Full exact Gram symmetry check failed");
        }
    }
    auto gram = new_file(directory / (spin_name(j) + "-Gram-upper.u32le"), true);
    for (std::size_t r = 0; r < n; ++r) write_u32(gram, B.data() + r * n + r, n - r);
    gram.close();
    progress.emit("gram-symmetry-and-complete-archive-passed", n * (n + 1) / 2, n * n);
    // Release the large physical banks before exact modular determinant work.
    std::vector<double>().swap(Hd); std::vector<double>().swap(Fd); std::vector<double>().swap(Bd);
    std::vector<u32>().swap(m.offset); std::vector<u32>().swap(m.column); std::vector<u32>().swap(m.value);
    const auto det = determinant(B, n, progress);
    result.determinant = det.value;
    result.first_zero_pivot_column = det.first_zero_pivot_column;
    result.elapsed_seconds = std::chrono::duration<double>(Clock::now() - started).count();
    auto record = new_file(directory / (spin_name(j) + ".json"));
    record << "{\n\"spin\":" << j << ",\n\"raw_weight_dimension\":" << w
           << ",\n\"source_multiplicity\":" << MULTIPLICITY[j]
           << ",\n\"incoming_multiplicity\":" << INCOMING[j]
           << ",\n\"required_quotient_rank\":" << n
           << ",\n\"candidate_count\":" << n
           << ",\n\"determinant_mod_65521\":" << det.value
           << ",\n\"first_zero_pivot_column\":" << det.first_zero_pivot_column
           << ",\n\"rank_certified\":";
    if (det.value) record << n; else record << "null";
    record << ",\n\"highest_weight_all_entries_checked\":true,\n\"physical_kernel_symmetry_checked\":true,"
           << "\n\"Gram_symmetry_checked\":true,\n\"kernel_nnz\":" << result.kernel_nnz
           << ",\n\"kernel_max_row_nnz\":" << result.max_kernel_row
           << ",\n\"kernel_support_pair_checks\":" << result.kernel_pair_checks
           << ",\n\"kernel_allocated_bytes\":" << result.kernel_storage_bytes
           << ",\n\"projector_and_EH_sparse_updates\":" << result.projection.updates
           << ",\n\"projector_scalar_updates\":" << result.projection.scalar_updates
           << ",\n\"peak_projector_workspace_bytes\":" << result.projection.peak_workspace_bytes
           << ",\n\"sparse_image_updates\":" << result.kernel_nnz * n
           << ",\n\"full_gram_multiply_accumulates\":" << static_cast<u64>(w) * n * n
           << ",\n\"elapsed_seconds\":" << std::setprecision(15) << result.elapsed_seconds
           << ",\n\"process_peak_rss_bytes\":" << peak_rss_bytes()
           << ",\n\"pivot_rows\":";
    json_array(record, det.pivot_rows);
    record << ",\n\"pivot_values\":"; json_array(record, det.pivot_values);
    record << "\n}\n";
    record.close();
    progress.emit(det.value ? "spin-determinant-nonzero" : "spin-determinant-zero-stop", det.value, n);
    return result;
}
void write_final(const fs::path& directory, const std::vector<BlockResult>& results,
                 const Progress& progress, const std::string& status, const std::string& error,
                 u64 basis_bytes, u64 operator_entries) {
    auto out = new_file(directory / "generator-certificate.json");
    u64 weighted_rank = 0, updates = 0, scalar = 0, images = 0, grams = 0;
    for (const auto& r : results) {
        if (r.determinant) weighted_rank += (2ULL * r.spin + 1) * TARGET[r.spin];
        updates += r.projection.updates;
        scalar += r.projection.scalar_updates;
        images += r.kernel_nnz * TARGET[r.spin];
        grams += static_cast<u64>(WEIGHT[r.spin]) * TARGET[r.spin] * TARGET[r.spin];
    }
    out << "{\n\"status\":" << escaped(status) << ",\n\"error\":" << escaped(error)
        << ",\n\"prime\":65521,\n\"coefficient_definition\":\"fixed P7,0 SHAKE invariant v1\",\n\"candidate_seed\":" << escaped(SEED)
        << ",\n\"processing_order\":\"descending85,83,...,0\",\n\"backend\":" << escaped(septic27_p10_backend::backend_name())
        << ",\n\"backend_workers\":" << septic27_p10_backend::worker_count()
        << ",\n\"projector_batch\":16,\n\"SmallRow_bytes\":" << sizeof(septic27_p10_projector::SmallRow)
        << ",\n\"basis_index_operator_allocated_bytes\":" << basis_bytes
        << ",\n\"operator_nonzero_entries\":" << operator_entries
        << ",\n\"completed_blocks\":" << results.size()
        << ",\n\"certified_physical_rank_lower_bound\":" << weighted_rank
        << ",\n\"required_physical_rank\":8433360"
        << ",\n\"projector_and_EH_sparse_updates\":" << updates
        << ",\n\"projector_scalar_updates\":" << scalar
        << ",\n\"sparse_image_updates\":" << images
        << ",\n\"full_gram_multiply_accumulates\":" << grams
        << ",\n\"elapsed_seconds\":" << std::setprecision(15) << progress.elapsed()
        << ",\n\"peak_rss_bytes\":" << peak_rss_bytes()
        << ",\n\"last_spin\":" << progress.spin << ",\n\"last_phase\":" << escaped(progress.phase)
        << ",\n\"block_record\":[";
    for (std::size_t i = 0; i < results.size(); ++i) {
        if (i) out << ',';
        out << escaped(spin_name(results[i].spin) + ".json");
    }
    out << "]\n}\n";
    out.close();
}
int main(int argc, char** argv) {
    if (argc != 4 || std::string(argv[1]) != "--execute-fixed-septic27") {
        std::cerr << "No calculation performed. Required physical command: generator --execute-fixed-septic27 accepted-input new-artifact-directory\n";
        return 2;
    }
    const fs::path input(argv[2]), directory(argv[3]);
    Progress progress;
    std::vector<BlockResult> results;
    bool created = false;
    u64 basis_bytes = 0, operator_entries = 0;
    try {
        require(septic27_p10_backend::has_neon_backend(), "The frozen physical variant requires the NEON backend");
        require(septic27_p10_backend::worker_count() == WORKERS, "Backend worker count differs");
        require(std::fegetround() == FE_TONEAREST, "Round-to-nearest binary64 mode is required");
        require(!fs::exists(directory), "Refusing existing artifact directory");
        created = fs::create_directory(directory);
        require(created, "Cannot exclusively create artifact directory");
        progress.emit("validate-accepted-fixed-C-input");
        const auto coefficient = read_coefficient(input);
        Basis basis(progress);
        basis_bytes = basis.storage_bytes;
        operator_entries = basis.operator_entries;
        for (int j = 85; j >= 0; --j) {
            if (!TARGET[j]) continue;
            results.push_back(run_block(j, basis, coefficient, directory, progress));
            if (!results.back().determinant) {
                write_final(directory, results, progress, "zero-determinant-stop", "No later block was generated", basis_bytes, operator_entries);
                return 10;
            }
        }
        require(results.size() == 85, "Final block count differs");
        write_final(directory, results, progress, "all-required-determinants-nonzero", "", basis_bytes, operator_entries);
        progress.emit("fixed-degree-ten-calculation-complete", 8433360, 8433360);
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "STOP: " << e.what() << '\n';
        if (created && !fs::exists(directory / "generator-certificate.json")) {
            try { write_final(directory, results, progress, "check-or-runtime-failure-stop", e.what(), basis_bytes, operator_entries); }
            catch (const std::exception& writing) { std::cerr << "Failure record error: " << writing.what() << '\n'; }
        }
        return 20;
    }
}
