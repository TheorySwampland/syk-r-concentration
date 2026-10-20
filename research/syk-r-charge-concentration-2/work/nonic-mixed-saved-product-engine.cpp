// Direct exact identities for saved ordinary second-order products over F_251.
// G: physical old wall rows by partner W+U columns; B: partner W by U.
// u: G^T K=U; z: B Z=U_W; h2: U_U^T Z-Z^T U_U=H2.
// No factorization, triangular solve, FFLAS, FFPACK, or rank claim.
#include <Accelerate/Accelerate.h>
#include <CommonCrypto/CommonDigest.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <algorithm>
#include <cerrno>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
constexpr uint64_t array_cap = uint64_t(3) << 30, rss_cap = uint64_t(8) << 30;
constexpr uint64_t reserve = (uint64_t(1) << 30) + (uint64_t(16) << 20);
constexpr uint64_t exact_limit = uint64_t(1) << 53;
constexpr uint16_t prime = 251;
static_assert(sizeof(float) == 4 && sizeof(double) == 8
              && std::numeric_limits<float>::is_iec559
              && std::numeric_limits<double>::is_iec559, "IEEE754 storage required");

void require(bool okay, const std::string& message) {
    if (!okay) throw std::runtime_error(message);
}
uint64_t peak() {
    rusage value{};
    require(!getrusage(RUSAGE_SELF, &value), "getrusage failed");
    const auto bytes = uint64_t(value.ru_maxrss); // macOS reports bytes.
    require(bytes < rss_cap, "measured peak RSS reaches 8 GiB");
    return bytes;
}
uint64_t bytes(size_t rows, size_t cols, size_t width) {
    require(width && (!rows || cols <= std::numeric_limits<size_t>::max() / rows / width),
            "array size overflow");
    const auto result = uint64_t(rows) * cols * width;
    require(result < array_cap, "one array or mapping reaches 3 GiB");
    return result;
}
uint64_t number(const std::string& value) {
    require(!value.empty() && value.find_first_not_of("0123456789") == std::string::npos,
            "expected unsigned decimal integer");
    return std::stoull(value);
}
std::string quote(const std::string& value) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32) out << "\\u" << std::hex << std::setw(4)
                            << std::setfill('0') << unsigned(c) << std::dec;
        else out << c;
    }
    return out.str() + '"';
}
struct Digest {
    CC_SHA256_CTX state;
    Digest() { CC_SHA256_Init(&state); }
    void add(const void* data, size_t length) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (length) {
            const auto part = std::min(length, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, cursor, CC_LONG(part));
            cursor += part;
            length -= part;
        }
    }
    std::string finish() {
        unsigned char raw[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(raw, &state);
        std::ostringstream out;
        for (auto value : raw)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(value);
        return out.str();
    }
};
uint32_t u32(const unsigned char* p) {
    return uint32_t(p[0]) | (uint32_t(p[1]) << 8)
        | (uint32_t(p[2]) << 16) | (uint32_t(p[3]) << 24);
}
uint16_t u16(const unsigned char* p) { return uint16_t(p[0]) | (uint16_t(p[1]) << 8); }
void put32(unsigned char* p, uint32_t v) {
    for (size_t i = 0; i < 4; ++i) p[i] = static_cast<unsigned char>(v >> (8 * i));
}
uint16_t mod(int64_t value) {
    const auto v = value % prime;
    return uint16_t(v < 0 ? v + prime : v);
}
uint16_t lift(float value) { return mod(static_cast<int64_t>(value)); }
struct Input { std::string path, sha; };
struct Argument {
    std::string stage, residual, output;
    size_t m = 0, n = 0, h = 0;
    bool prime_seen = false;
    std::map<std::string, Input> input;
};
Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout << "--stage u|z|h2 --kernel-rows M --b-size N --kernel-cols H --prime 251\n"
                << "u: --g-input G.bin --g-sha256 HASH --k-input K.f32 --k-sha256 HASH\n"
                << "z: --b-input B.bin --b-sha256 HASH --z-input Z.f32 --z-sha256 HASH\n"
                << "h2: --z-input Z.f32 --z-sha256 HASH --h2-input H2.f32 --h2-sha256 HASH\n"
                << "all: --u-input U.f32 --u-sha256 HASH --residual-output NEWBIN --output NEWJSON\n"
                << "G: M by 2N; K: M by H; B: N by N; U: 2N by H; Z: N by H; H2: H by H.\n"
                << "Sparse packed <IIH>; dense little-endian row-major float32.\n";
            std::exit(0);
        }
        require(seen.insert(key).second && i + 1 < argc, "repeated option or missing value");
        const std::string value = argv[++i];
        if (key == "--stage") a.stage = value;
        else if (key == "--kernel-rows") a.m = number(value);
        else if (key == "--b-size") a.n = number(value);
        else if (key == "--kernel-cols") a.h = number(value);
        else if (key == "--prime") { require(number(value) == prime, "prime must be 251"); a.prime_seen = true; }
        else if (key == "--residual-output") a.residual = value;
        else if (key == "--output") a.output = value;
        else {
            bool found = false;
            for (const std::string name : {"g", "k", "b", "u", "z", "h2"}) {
                if (key == "--" + name + "-input") { a.input[name].path = value; found = true; }
                if (key == "--" + name + "-sha256") { a.input[name].sha = value; found = true; }
            }
            require(found, "unknown option: " + key);
        }
    }
    require(a.prime_seen && a.m && a.n && a.h && a.m <= INT32_MAX
            && a.n <= INT32_MAX / 2 && a.h <= INT32_MAX
            && (a.stage == "u" || a.stage == "z" || a.stage == "h2"),
            "invalid dimensions, prime, or stage");
    const std::set<std::string> needed = a.stage == "u" ? std::set<std::string>{"g", "k", "u"}
        : a.stage == "z" ? std::set<std::string>{"b", "z", "u"}
                        : std::set<std::string>{"z", "h2", "u"};
    require(a.input.size() == needed.size(), "wrong input set for stage");
    std::set<std::string> occupied;
    for (const auto& name : needed) {
        auto& in = a.input[name];
        require(!in.path.empty() && in.sha.size() == 64
                && in.sha.find_first_not_of("0123456789abcdef") == std::string::npos,
                "each stage input requires path and lowercase SHA256");
        in.path = std::filesystem::weakly_canonical(std::filesystem::absolute(in.path)).string();
        require(occupied.insert(in.path).second, "input paths must be distinct");
    }
    for (auto* path : {&a.residual, &a.output}) {
        require(!path->empty() && !std::filesystem::exists(*path)
                && !std::filesystem::is_symlink(*path), "output must be fresh");
        *path = std::filesystem::weakly_canonical(std::filesystem::absolute(*path)).string();
        require(occupied.insert(*path).second, "output aliases another path");
        const auto parent = std::filesystem::path(*path).parent_path();
        const auto prefix = std::filesystem::path(*path).filename().string() + ".partial.";
        for (const auto& entry : std::filesystem::directory_iterator(parent))
            require(entry.path().filename().string().rfind(prefix, 0) != 0,
                    "partial output already exists");
    }
    return a;
}
struct Mapping {
    int fd = -1;
    void* data = MAP_FAILED;
    size_t length;
    Mapping(const Input& in, size_t size) : length(size) {
        fd = ::open(in.path.c_str(), O_RDONLY);
        require(fd >= 0, "cannot open dense input");
        struct stat st{};
        if (fstat(fd, &st) || st.st_size < 0 || uint64_t(st.st_size) != size) {
            ::close(fd); fd = -1; throw std::runtime_error("dense input byte length mismatch");
        }
        data = mmap(nullptr, size, PROT_READ, MAP_PRIVATE, fd, 0);
        if (data == MAP_FAILED) { ::close(fd); fd = -1; throw std::runtime_error("mmap failed"); }
    }
    Mapping(const Mapping&) = delete;
    ~Mapping() { if (data != MAP_FAILED) munmap(data, length); if (fd >= 0) ::close(fd); }
    float at(size_t i) const { return static_cast<const float*>(data)[i]; }
    void hash(const std::string& expected) const {
        Digest digest;
        for (size_t at = 0; at < length;) {
            const auto part = std::min(size_t(8) << 20, length - at);
            digest.add(static_cast<const unsigned char*>(data) + at, part); at += part; peak();
        }
        require(digest.finish() == expected, "dense input SHA256 mismatch");
    }
};
struct Encoding {
    double minimum = std::numeric_limits<double>::infinity(), maximum = -std::numeric_limits<double>::infinity();
    uint64_t noncanonical = 0, checked = 0;
};
Encoding validate(const Mapping& map) {
    Encoding e;
    for (size_t i = 0; i < map.length / 4; ++i) {
        const double v = map.at(i);
        require(std::isfinite(v) && v == std::trunc(v) && std::abs(v) <= exact_limit,
                "dense input must be finite integral binary32 with absolute value <= 2^53");
        e.minimum = std::min(e.minimum, v); e.maximum = std::max(e.maximum, v);
        e.noncanonical += v < 0 || v >= prime; ++e.checked;
        if ((i & ((1 << 20) - 1)) == 0) peak();
    }
    return e;
}
class Fresh {
    std::string path, temporary;
    int fd = -1;
public:
    explicit Fresh(const std::string& p) : path(p), temporary(p + ".partial." + std::to_string(getpid())) {
        fd = ::open(temporary.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0600);
        require(fd >= 0, "cannot exclusively create partial output");
    }
    ~Fresh() { if (fd >= 0) ::close(fd); } // Preserve partial output on all failures.
    void write(const void* data, size_t length) {
        const auto* p = static_cast<const unsigned char*>(data);
        while (length) {
            const auto part = ::write(fd, p, std::min(length, size_t(8) << 20));
            if (part < 0 && errno == EINTR) continue;
            require(part > 0, "output write failed"); p += part; length -= size_t(part);
        }
    }
    void publish() {
        require(!fsync(fd), "output fsync failed");
        const int result = ::close(fd); fd = -1;
        require(!result && !::link(temporary.c_str(), path.c_str()), "cannot publish output without replacement");
        require(!::unlink(temporary.c_str()), "cannot remove published partial link");
    }
};
struct Sample { uint32_t row, column; uint16_t expected, actual, residual; };
struct Residual {
    Fresh file;
    Digest digest;
    std::vector<unsigned char> buffer;
    std::vector<Sample> first;
    uint64_t count = 0, checked = 0;
    explicit Residual(const std::string& path) : file(path) { buffer.reserve(655360); first.reserve(16); }
    void flush() { file.write(buffer.data(), buffer.size()); digest.add(buffer.data(), buffer.size()); buffer.clear(); }
    void compare(size_t row, size_t column, uint16_t actual, uint16_t expected) {
        ++checked;
        const auto v = mod(int64_t(actual) - expected);
        if (!v) return;
        ++count;
        if (first.size() < 16) first.push_back({uint32_t(row), uint32_t(column), expected, actual, v});
        const auto at = buffer.size(); buffer.resize(at + 10);
        put32(buffer.data() + at, uint32_t(row)); put32(buffer.data() + at + 4, uint32_t(column));
        buffer[at + 8] = static_cast<unsigned char>(v); buffer[at + 9] = static_cast<unsigned char>(v >> 8);
        if (buffer.size() == 655360) flush();
    }
    std::string finish() { flush(); return digest.finish(); }
};
void file_hash(const Input& in, uint64_t expected_bytes) {
    std::ifstream stream(in.path, std::ios::binary);
    require(bool(stream), "cannot open sparse input");
    std::vector<unsigned char> buffer(1 << 20);
    Digest digest; uint64_t count = 0;
    while (stream) {
        stream.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const auto got = size_t(stream.gcount());
        require(count <= expected_bytes && got <= expected_bytes - count, "sparse byte length increased");
        digest.add(buffer.data(), got); count += got; peak();
    }
    require(stream.eof() && !stream.bad() && count == expected_bytes
            && digest.finish() == in.sha, "sparse input byte length, read, or SHA256 mismatch");
}
struct SparseInfo { uint64_t records = 0, nonzero = 0, maximum_degree = 0; };
SparseInfo sparse_product(const Input& in, size_t rows, size_t cols, size_t h,
                          bool transpose, const std::vector<uint16_t>& source,
                          std::vector<int64_t>& target, uint64_t expected_bytes) {
    require(expected_bytes % 10 == 0 && expected_bytes / 10 <= uint64_t(INT64_MAX) / 62500,
            "sparse global signed-int64 bound exceeded");
    std::ifstream stream(in.path, std::ios::binary);
    require(bool(stream), "cannot open sparse product input");
    std::vector<unsigned char> buffer(655360);
    std::vector<uint64_t> degree(transpose ? cols : rows, 0);
    SparseInfo info; Digest digest;
    while (stream) {
        stream.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const auto got = size_t(stream.gcount());
        require(got % 10 == 0, "truncated sparse triplet");
        digest.add(buffer.data(), got);
        for (size_t at = 0; at < got; at += 10) {
            const auto row = u32(buffer.data() + at), col = u32(buffer.data() + at + 4);
            const auto coefficient = u16(buffer.data() + at + 8);
            require(row < rows && col < cols && coefficient < prime
                    && info.records < expected_bytes / 10, "invalid sparse record or changed length");
            ++info.records;
            if (!coefficient) continue;
            ++info.nonzero;
            const size_t destination = transpose ? col : row, origin = transpose ? row : col;
            ++degree[destination];
            int64_t* out = target.data() + destination * h;
            const uint16_t* input = source.data() + origin * h;
            for (size_t j = 0; j < h; ++j) out[j] += int64_t(coefficient) * input[j];
        }
        peak();
    }
    require(stream.eof() && !stream.bad() && info.records == expected_bytes / 10
            && digest.finish() == in.sha, "sparse product input SHA256 or length mismatch");
    for (auto v : degree) info.maximum_degree = std::max(info.maximum_degree, v);
    return info;
}
int run(const Argument& a) {
    const uint16_t endian = 1;
    require(*reinterpret_cast<const unsigned char*>(&endian) == 1, "little-endian storage required");
    const auto start = Clock::now();
    const bool is_u = a.stage == "u", is_z = a.stage == "z";
    const size_t target_rows = is_u ? 2 * a.n : is_z ? a.n : a.h;
    std::map<std::string, uint64_t> plan;
    plan["u_mapping"] = bytes(2 * a.n, a.h, 4);
    uint64_t sparse_bytes = 0;
    if (is_u || is_z) {
        const auto name = is_u ? "k" : "z";
        const size_t source_rows = is_u ? a.m : a.n;
        plan[std::string(name) + "_mapping"] = bytes(source_rows, a.h, 4);
        plan["source_canonical_u16"] = bytes(source_rows, a.h, 2);
        plan["target_int64"] = bytes(target_rows, a.h, 8);
        plan["target_degree_u64"] = bytes(target_rows, 1, 8);
        sparse_bytes = std::filesystem::file_size(a.input.at(is_u ? "g" : "b").path);
        require(sparse_bytes % 10 == 0 && sparse_bytes / 10 <= uint64_t(INT64_MAX) / 62500,
                "sparse signed-int64 accumulation bound exceeded");
    } else {
        plan["z_mapping"] = bytes(a.n, a.h, 4);
        plan["h2_mapping"] = bytes(a.h, a.h, 4);
        plan["u_U_canonical_double"] = bytes(a.n, a.h, 8);
        plan["z_canonical_double"] = bytes(a.n, a.h, 8);
        plan["pairing_product_double"] = bytes(a.h, a.h, 8);
        require(uint64_t(a.n) <= (exact_limit - 1) / 62500, "dense integer dot bound reaches 2^53");
    }
    uint64_t planned = reserve;
    for (const auto& [name, size] : plan) planned += size;
    require(planned < rss_cap, "planned arrays plus reserve reach 8 GiB");
    std::map<std::string, std::unique_ptr<Mapping>> mapped;
    std::map<std::string, Encoding> encoding;
    for (const auto& [name, in] : a.input) {
        if (name == "g" || name == "b") continue;
        const size_t rows = name == "k" ? a.m : name == "u" ? 2 * a.n : name == "z" ? a.n : a.h;
        auto map = std::make_unique<Mapping>(in, bytes(rows, a.h, 4));
        map->hash(in.sha); encoding[name] = validate(*map); mapped[name] = std::move(map);
    }
    Residual residual(a.residual);
    SparseInfo sparse;
    if (is_u || is_z) {
        const auto& source = *mapped.at(is_u ? "k" : "z");
        std::vector<uint16_t> canonical(source.length / 4);
        for (size_t i = 0; i < canonical.size(); ++i) canonical[i] = lift(source.at(i));
        std::vector<int64_t> target(target_rows * a.h, 0);
        sparse = sparse_product(a.input.at(is_u ? "g" : "b"), is_u ? a.m : a.n,
                                is_u ? 2 * a.n : a.n, a.h, is_u, canonical, target, sparse_bytes);
        const auto& saved = *mapped.at("u");
        for (size_t i = 0; i < target_rows; ++i) {
            for (size_t j = 0; j < a.h; ++j)
                residual.compare(i, j, mod(target[i * a.h + j]), lift(saved.at(i * a.h + j)));
            if ((i & 255) == 0) peak();
        }
        file_hash(a.input.at(is_u ? "g" : "b"), sparse_bytes);
    } else {
        const auto& u = *mapped.at("u"); const auto& z = *mapped.at("z"); const auto& h2 = *mapped.at("h2");
        std::vector<double> left(a.n * a.h), right(a.n * a.h), product(a.h * a.h);
        for (size_t i = 0; i < a.n * a.h; ++i) {
            left[i] = lift(u.at(a.n * a.h + i)); right[i] = lift(z.at(i));
        }
        cblas_dgemm(CblasRowMajor, CblasTrans, CblasNoTrans, int(a.h), int(a.h), int(a.n),
                    1.0, left.data(), int(a.h), right.data(), int(a.h), 0.0, product.data(), int(a.h));
        const uint64_t bound = uint64_t(a.n) * 62500;
        for (double v : product)
            require(std::isfinite(v) && v >= 0 && v <= bound && v == std::trunc(v),
                    "dense product violated exact integer bound");
        for (size_t i = 0; i < a.h; ++i) {
            for (size_t j = 0; j < a.h; ++j) {
                const auto v = int64_t(product[i * a.h + j]) - int64_t(product[j * a.h + i]);
                residual.compare(i, j, mod(v), lift(h2.at(i * a.h + j)));
            }
            if ((i & 255) == 0) peak();
        }
    }
    for (const auto& [name, map] : mapped) map->hash(a.input.at(name).sha);
    const auto residual_sha = residual.finish();
    require(residual.checked == uint64_t(target_rows) * a.h, "incomplete identity comparison");
    std::ostringstream out;
    out << std::setprecision(17) << "{\"status\":"
        << quote(residual.count ? "saved_product_identity_mismatch" : "saved_product_identity_verified")
        << ",\"stage\":" << quote(a.stage) << ",\"prime\":251,\"kernel_rows\":" << a.m
        << ",\"b_size\":" << a.n << ",\"kernel_cols\":" << a.h
        << ",\"identity\":" << quote(is_u ? "G^T*K=U" : is_z ? "B*Z=U_W" : "U_U^T*Z-Z^T*U_U=H2")
        << ",\"physical_order\":\"old wall W+U; partner W+U; Z in physical partner U order\""
        << ",\"rank_computed\":false,\"all_entries_checked\":true"
        << ",\"checked_entries\":" << residual.checked << ",\"nonzero_residual_count\":" << residual.count
        << ",\"all_expected_sha256_verified_before_and_after\":true,\"input\":{";
    bool comma = false;
    for (const auto& [name, in] : a.input) {
        if (comma) out << ','; comma = true;
        out << quote(name) << ":{\"path\":" << quote(in.path) << ",\"sha256\":" << quote(in.sha)
            << ",\"bytes\":" << (name == "g" || name == "b" ? sparse_bytes : mapped.at(name)->length) << '}';
    }
    out << "},\"encoding\":{"; comma = false;
    for (const auto& [name, e] : encoding) {
        if (comma) out << ','; comma = true;
        out << quote(name) << ":{\"minimum\":" << e.minimum << ",\"maximum\":" << e.maximum
            << ",\"checked_entries\":" << e.checked << ",\"noncanonical_entries\":" << e.noncanonical
            << ",\"finite_integral_verified\":true,\"absolute_integer_lift_limit\":" << exact_limit
            << ",\"normalization\":\"exact int64 cast, modulo 251 to [0,250]\"}";
    }
    out << "},\"arithmetic\":{\"sparse\":\"signed int64 sum of canonical products; duplicates added\""
        << ",\"sparse_record_count\":" << sparse.records << ",\"sparse_nonzero_record_count\":" << sparse.nonzero
        << ",\"sparse_maximum_target_degree\":" << sparse.maximum_degree
        << ",\"sparse_global_integer_bound\":" << sparse.records * 62500
        << ",\"dense\":\"canonical nonnegative binary64 DGEMM, then exact int64 difference\""
        << ",\"dense_dot_integer_bound\":" << uint64_t(a.n) * 62500
        << ",\"binary64_exact_limit\":" << exact_limit << "}"
        << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_sha)
        << ",\"bytes\":" << residual.count * 10 << ",\"nonzero_count\":" << residual.count
        << ",\"rows\":" << target_rows << ",\"cols\":" << a.h
        << ",\"format\":\"packed little-endian <IIH>; row,column,product-minus-saved modulo251\"}"
        << ",\"first_mismatch\":[";
    for (size_t i = 0; i < residual.first.size(); ++i) {
        const auto& e = residual.first[i]; if (i) out << ',';
        out << "{\"row\":" << e.row << ",\"column\":" << e.column
            << ",\"saved\":" << e.expected << ",\"product\":" << e.actual << ",\"residual\":" << e.residual << '}';
    }
    out << "],\"memory_plan\":{\"array\":{"; comma = false;
    for (const auto& [name, size] : plan) { if (comma) out << ','; comma = true; out << quote(name) << ':' << size; }
    out << "},\"reserve_bytes\":" << reserve << ",\"planned_peak_bytes\":" << planned
        << ",\"single_array_cap_bytes\":" << array_cap << ",\"resident_cap_bytes\":" << rss_cap << "}"
        << ",\"peak_resident_bytes\":" << peak()
        << ",\"wall_seconds\":" << std::chrono::duration<double>(Clock::now() - start).count() << "}\n";
    residual.file.publish();
    Fresh report(a.output); const auto result = out.str(); report.write(result.data(), result.size()); report.publish();
    return residual.count ? 2 : 0;
}
} // namespace
int main(int argc, char** argv) {
    try { return run(parse(argc, argv)); }
    catch (const std::exception& error) { std::cerr << error.what() << '\n'; return 1; }
}
