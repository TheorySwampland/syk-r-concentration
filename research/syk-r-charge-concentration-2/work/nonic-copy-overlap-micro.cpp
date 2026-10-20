// One copy-only doApplyT fixture, identical shape for float and double.
// No elimination, matrix multiplication, or rank computation is invoked.
#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular-balanced.h>

#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr size_t n = 1024, half = 512;
constexpr size_t r1 = 500, r2 = 12, r3 = 8, r4 = 256;

template<class Element>
void save(const std::filesystem::path& path, const Element* data, size_t count) {
    if (std::filesystem::exists(path)) throw std::runtime_error("output already exists");
    std::ofstream output(path, std::ios::binary);
    output.write(reinterpret_cast<const char*>(data), count * sizeof(Element));
    if (!output) throw std::runtime_error("binary output failed");
}

template<class Element>
void inspect(const std::filesystem::path& directory, const std::string& name) {
    Givaro::ModularBalanced<Element> field(251);
    auto* actual = FFLAS::fflas_new(field, n);
    auto* temporary = FFLAS::fflas_new(field, half - r1);
    std::vector<Element> original(n), expected;
    for (size_t i = 0; i < n; ++i)
        original[i] = actual[i] = Element(int(i % 251) - 125);
    const auto append = [&](size_t begin, size_t end) {
        expected.insert(expected.end(), original.begin() + begin, original.begin() + end);
    };
    // Independent block permutation implied by the mathematical T.
    append(0, r1);
    append(half, half + r2);
    append(r1, r1 + r3);
    append(half + r2, half + r2 + r4);
    append(r1 + r3, half);
    append(half + r2 + r4, n);
    if (expected.size() != n) throw std::runtime_error("bad fixture definition");
    save(directory / ("input." + name), original.data(), n);
    save(directory / ("expected." + name), expected.data(), n);

    FFPACK::doApplyT(field, actual, n, temporary, 1, half, r1, r2, r3, r4);

    save(directory / ("actual." + name), actual, n);
    size_t mismatches = 0;
    for (size_t i = 0; i < n; ++i) mismatches += actual[i] != expected[i];
    std::cout << "{\"storage\":\"" << name << "\",\"mismatch_count\":" << mismatches
              << ",\"exact_block_permutation_matches\":" << (mismatches ? "false" : "true")
              << ",\"first_mismatch\":[";
    size_t shown = 0;
    for (size_t i = 0; i < n && shown < 16; ++i) {
        if (actual[i] == expected[i]) continue;
        if (shown++) std::cout << ',';
        std::cout << "{\"index\":" << i << ",\"expected\":" << expected[i]
                  << ",\"actual\":" << actual[i] << '}';
    }
    std::cout << "]}";
    FFLAS::fflas_delete(actual, temporary);
}
} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 2) throw std::runtime_error("provide one fresh artifact directory");
        const std::filesystem::path directory(argv[1]);
        if (!std::filesystem::is_directory(directory))
            throw std::runtime_error("artifact directory does not exist");
        std::cout << "{\"fixture_count\":1,\"no_factorization_or_rank_called\":true,"
                  << "\"shape\":{\"M\":1024,\"N\":1024,\"M2\":512,\"N2\":512,"
                  << "\"R1\":500,\"R2\":12,\"R3\":8,\"R4\":256,\"width\":1,\"lda\":1024},"
                  << "\"overlapping_move\":{\"source_offset\":524,\"destination_offset\":520,"
                  << "\"length\":256,\"source_increment\":1,\"destination_increment\":1},"
                  << "\"case\":[";
        inspect<float>(directory, "f32");
        std::cout << ',';
        inspect<double>(directory, "f64");
        std::cout << "]}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
