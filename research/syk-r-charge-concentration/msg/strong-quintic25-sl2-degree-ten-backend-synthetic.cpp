// Synthetic-only verification. No physical tuple, vector recipe, projector,
// exterior map, determinant, or rank is generated or loaded by this program.
#include "strong-quintic25-sl2-degree-ten-backend.hpp"

#include <iomanip>
#include <iostream>
#include <string>
#include <string_view>
#include <utility>

#ifndef P10_BACKEND_BUILD_FLAGS
#define P10_BACKEND_BUILD_FLAGS "unspecified"
#endif

namespace {

std::uint64_t state = 0x84bd37209fa065e1ULL;
std::uint64_t checksum = 14695981039346656037ULL;
std::size_t checked_entries = 0;
std::size_t checked_cases = 0;
std::size_t rejection_cases = 0;

std::uint64_t next_word() {
    state ^= state >> 12;
    state ^= state << 25;
    state ^= state >> 27;
    return state * 2685821657736338717ULL;
}

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

void hash_word(std::uint64_t value) {
    for (unsigned shift = 0; shift < 64; shift += 8) {
        checksum ^= (value >> shift) & 255ULL;
        checksum *= 1099511628211ULL;
    }
}

std::string json_string(std::string_view value) {
    constexpr char hex[] = "0123456789abcdef";
    std::string result = "\"";
    for (const unsigned char c : value) {
        if (c == '"' || c == '\\') {
            result += '\\';
            result += static_cast<char>(c);
        } else if (c < 32) {
            result += "\\u00";
            result += hex[c >> 4];
            result += hex[c & 15];
        } else {
            result += static_cast<char>(c);
        }
    }
    result += '"';
    return result;
}

void test_shape(std::size_t w, std::size_t n, unsigned pattern) {
    std::vector<double> h(w * n), f(w * n);
    for (std::size_t t = 0; t < w * n; ++t) {
        if (pattern == 0) {
            h[t] = static_cast<double>(next_word() % 65521);
            f[t] = static_cast<double>(next_word() % 65521);
        } else if (pattern == 1) {
            h[t] = f[t] = 65520.0;
        } else if (pattern == 2) {
            h[t] = (t % 3 == 0) ? 65520.0 : 0.0;
            f[t] = (t % 5 == 0) ? 0.0 : 65520.0;
        } else if (pattern == 4) {
            h[t] = f[t] = static_cast<double>(next_word() % 65521);
        } else {
            h[t] = f[t] = 0.0;
        }
    }
    const auto original_h = h;
    const auto original_f = f;
    constexpr std::size_t guard = 16;
    constexpr double sentinel = -314159.0;
    std::vector<double> guarded(n * n + 2 * guard, sentinel);
    double* b = guarded.data() + guard;
    p10_backend::gram_exact(h.data(), pattern == 4 ? h.data() : f.data(), w, n, b);
    require(h == original_h && f == original_f, "Input mutation");
    for (std::size_t t = 0; t < guard; ++t) {
        require(guarded[t] == sentinel, "Output prefix overwrite");
        require(guarded[guard + n * n + t] == sentinel, "Output suffix overwrite");
    }
    // Independent complete uint64 scalar dot reference, not the FMA kernel.
    for (std::size_t a = 0; a < n; ++a) {
        for (std::size_t c = 0; c < n; ++c) {
            std::uint64_t exact = 0;
            for (std::size_t r = 0; r < w; ++r)
                exact += static_cast<std::uint64_t>(h[r * n + a]) *
                         static_cast<std::uint64_t>(f[r * n + c]);
            const double actual = b[a * n + c];
            require(std::isfinite(actual) && actual >= 0.0 &&
                    actual <= static_cast<double>(p10_backend::max_dot), "Output range");
            require(!std::signbit(actual), "Output is negative zero");
            require(actual == static_cast<double>(exact), "Binary64/integer mismatch");
            require(static_cast<std::uint64_t>(actual) == exact, "Integer conversion mismatch");
            require(static_cast<std::uint64_t>(actual) % 65521 == exact % 65521,
                    "Integer modular reduction mismatch");
            hash_word(exact);
            ++checked_entries;
        }
    }
    ++checked_cases;
}

template <class Function>
void rejects(Function function) {
    bool rejected = false;
    try { function(); }
    catch (const std::invalid_argument&) { rejected = true; }
    require(rejected, "Expected contract rejection missing");
    ++rejection_cases;
}

void test_rejection() {
    double good = 1.0;
    double output = 0.0;
    for (double bad : {-1.0, -0.0, 0.5, 65521.0,
                       std::numeric_limits<double>::infinity(),
                       std::numeric_limits<double>::quiet_NaN()}) {
        rejects([&] { p10_backend::gram_exact(&bad, &good, 1, 1, &output); });
        rejects([&] { p10_backend::gram_exact(&good, &bad, 1, 1, &output); });
    }
    rejects([&] { p10_backend::gram_exact(&good, &good, 70923, 1, &output); });
    rejects([&] { p10_backend::gram_exact(&good, &good, 1, 2306, &output); });
    rejects([&] { p10_backend::gram_exact(nullptr, &good, 1, 1, &output); });
    rejects([&] { p10_backend::gram_exact(&good, nullptr, 1, 1, &output); });
    rejects([&] { p10_backend::gram_exact(&good, &good, 1, 1, nullptr); });
    rejects([&] { p10_backend::gram_exact(&good, &good, 1, 1, &good); });
    const int saved_round = std::fegetround();
    require(std::fesetround(FE_DOWNWARD) == 0, "Cannot set synthetic rounding mode");
    rejects([&] { p10_backend::gram_exact(&good, &good, 1, 1, &output); });
    require(std::fesetround(saved_round) == 0, "Cannot restore rounding mode");
}

}  // namespace

int main() {
    try {
        require(std::fesetround(FE_TONEAREST) == 0, "Cannot set round-to-nearest");
        p10_backend::gram_exact(nullptr, nullptr, 13, 0, nullptr);
        test_shape(0, 9, 0);
        for (const auto [w, n] : {
                 std::pair<std::size_t, std::size_t>{1, 1}, {2, 3}, {3, 4},
                 {7, 7}, {8, 8}, {9, 9}, {13, 15}, {31, 31},
                 {255, 17}, {256, 16}, {257, 19}, {511, 127},
                 {513, 128}, {259, 129}, {17, 259}, {257, 387}, {3, 513}})
            test_shape(w, n, 0);
        test_shape(257, 9, 2);
        test_shape(513, 17, 3);
        test_shape(257, 9, 4);
        // Artificial narrow arrays at the maximum contracted length.
        // This is not any physical full-bank shape and measures no throughput.
        test_shape(70922, 1, 1);
        test_shape(70922, 8, 1);
        test_shape(70922, 9, 0);
        test_rejection();
        std::cout << "{\n  \"status\": \"passed\",\n"
                  << "  \"scope\": \"synthetic arrays only; no physical degree-ten data or rank\",\n"
                  << "  \"backend\": " << json_string(p10_backend::backend_name()) << ",\n"
#if defined(__aarch64__)
                  << "  \"architecture\": \"aarch64\",\n"
#elif defined(__x86_64__)
                  << "  \"architecture\": \"x86_64\",\n"
#else
                  << "  \"architecture\": \"other\",\n"
#endif
#if defined(__clang__)
                  << "  \"compiler\": " << json_string("clang " __clang_version__) << ",\n"
#elif defined(__GNUC__)
                  << "  \"compiler\": " << json_string("gcc " __VERSION__) << ",\n"
#endif
                  << "  \"build_flags\": " << json_string(P10_BACKEND_BUILD_FLAGS) << ",\n"
                  << "  \"checked_case_count\": " << checked_cases << ",\n"
                  << "  \"checked_entry_count\": " << checked_entries << ",\n"
                  << "  \"contract_rejection_count\": " << rejection_cases << ",\n"
                  << "  \"max_dot_exact_integer\": " << p10_backend::max_dot << ",\n"
                  << "  \"packing_scratch_bytes\": " << p10_backend::packing_bytes << ",\n"
                  << "  \"worker_count\": " << p10_backend::worker_count() << ",\n"
                  << "  \"output_uint64_little_endian_fnv1a64\": \""
                  << std::hex << std::setw(16) << std::setfill('0') << checksum << "\"\n}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "Synthetic verification failed: " << error.what() << '\n';
        return 1;
    }
}
