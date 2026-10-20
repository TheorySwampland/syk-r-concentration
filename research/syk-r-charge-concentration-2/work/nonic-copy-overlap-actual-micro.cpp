// One copy-only MatrixApplyT fixture at the observed failing call's geometry.
// Position labels are exactly represented floats; no field arithmetic is called.
#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular-balanced.h>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr size_t n = 8901, stride = 17802, half = 4450;
constexpr size_t r1 = 3664, r2 = 722, r3 = 722, r4 = 2878;

void save(const std::filesystem::path& path, const float* data, size_t count) {
    if (std::filesystem::exists(path)) throw std::runtime_error("output exists");
    std::ofstream output(path, std::ios::binary);
    output.write(reinterpret_cast<const char*>(data), count * sizeof(float));
    if (!output) throw std::runtime_error("artifact write failed");
}
}

int main(int argc, char** argv) {
    try {
        if (argc != 2) throw std::runtime_error("provide a fresh artifact directory");
        const std::filesystem::path directory(argv[1]);
        if (!std::filesystem::is_directory(directory))
            throw std::runtime_error("artifact directory missing");
        Givaro::ModularBalanced<float> field(251);
        float* actual = FFLAS::fflas_new(field, stride);
        std::vector<float> original(stride), expected;
        for (size_t i = 0; i < stride; ++i) original[i] = actual[i] = float(i);
        const auto append = [&](size_t begin, size_t end) {
            expected.insert(expected.end(), original.begin() + begin, original.begin() + end);
        };
        append(0, r1);
        append(half, half + r2);
        append(r1, r1 + r3);
        append(half + r2, half + r2 + r4);
        append(r1 + r3, half);
        append(half + r2 + r4, stride);
        if (expected.size() != stride) throw std::runtime_error("invalid fixture");
        save(directory / "input.f32", original.data(), stride);
        save(directory / "expected.f32", expected.data(), stride);
        FFPACK::MatrixApplyT(field, actual, stride, 1, half, r1, r2, r3, r4);
        save(directory / "actual.f32", actual, stride);
        size_t mismatch = 0, padding = 0;
        for (size_t i = 0; i < stride; ++i) {
            mismatch += actual[i] != expected[i];
            padding += i >= n && actual[i] != original[i];
        }
        std::cout << "{\"fixture_count\":1,\"storage\":\"float32\","
                  << "\"no_factorization_or_rank_called\":true,"
                  << "\"operator\":\"FFPACK::MatrixApplyT\","
                  << "\"input_rule\":\"distinct exact float position labels; copy only\","
                  << "\"shape\":{\"active_columns\":8901,\"N2\":4450,"
                  << "\"R1\":3664,\"R2\":722,\"R3\":722,\"R4\":2878,"
                  << "\"width\":1,\"lda\":17802},"
                  << "\"overlapping_move\":{\"source_offset\":5172,"
                  << "\"destination_offset\":5108,\"length\":2878,\"left_shift\":64},"
                  << "\"mismatch_count\":" << mismatch
                  << ",\"padding_mismatch_count\":" << padding
                  << ",\"first_mismatch\":[";
        size_t shown = 0;
        for (size_t i = 0; i < stride && shown < 32; ++i) {
            if (actual[i] == expected[i]) continue;
            if (shown++) std::cout << ',';
            std::cout << "{\"index\":" << i << ",\"expected\":" << expected[i]
                      << ",\"actual\":" << actual[i] << '}';
        }
        std::cout << "]}\n";
        FFLAS::fflas_delete(actual);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
