#include "strong-quintic25-sl2-degree-ten-shake.hpp"

#include <array>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

namespace {

std::string hex(const std::vector<std::uint8_t>& bytes) {
    static constexpr char digit[] = "0123456789abcdef";
    std::string result;
    result.reserve(bytes.size() * 2);
    for (const std::uint8_t byte : bytes) {
        result.push_back(digit[byte >> 4]);
        result.push_back(digit[byte & 15]);
    }
    return result;
}

unsigned unhex(char digit) {
    if (digit >= '0' && digit <= '9') return unsigned(digit - '0');
    if (digit >= 'a' && digit <= 'f') return unsigned(digit - 'a') + 10;
    if (digit >= 'A' && digit <= 'F') return unsigned(digit - 'A') + 10;
    throw std::invalid_argument("input must contain only hexadecimal digits");
}

std::vector<std::uint8_t> parse_hex(const std::string& input) {
    if (input.size() % 2 != 0) {
        throw std::invalid_argument("hexadecimal input must have even length");
    }
    std::vector<std::uint8_t> bytes(input.size() / 2);
    for (std::size_t i = 0; i < bytes.size(); ++i) {
        bytes[i] = static_cast<std::uint8_t>(
            (unhex(input[2 * i]) << 4) | unhex(input[2 * i + 1]));
    }
    return bytes;
}

std::size_t parse_size(const std::string& input) {
    if (input.empty()) throw std::invalid_argument("output length is empty");
    std::size_t result = 0;
    for (const char digit : input) {
        if (digit < '0' || digit > '9') {
            throw std::invalid_argument("output length must be nonnegative decimal");
        }
        const std::size_t value = static_cast<std::size_t>(digit - '0');
        if (result > (std::numeric_limits<std::size_t>::max() - value) / 10) {
            throw std::invalid_argument("output length exceeds size_t");
        }
        result = result * 10 + value;
    }
    return result;
}

void known_answer_test() {
    const std::string empty =
        "46b9dd2b0ba88d13233b3feb743eeb243fcd52ea62b81b82b50c27646ed5762f"
        "d75dc4ddd8c0f200cb05019d67b592f6fc821c49479ab48640292eacb3b7c4be";
    const std::string abc =
        "483366601360a8771c6863080cc4114d8db44530f8f1e1ee4f94ea37e78b5739"
        "d5a15bef186a5386c75744c0527e1faa9f8726e462a12a4feb06bd8801e751e4";
    if (hex(p10_shake::shake256({}, 64)) != empty
        || hex(p10_shake::shake256({'a', 'b', 'c'}, 64)) != abc) {
        throw std::runtime_error("SHAKE256 known-answer test failed");
    }
    if (!p10_shake::shake256({'a', 'b', 'c'}, 0).empty()) {
        throw std::runtime_error("SHAKE256 zero-length test failed");
    }
}

void emit_case(const std::vector<std::uint8_t>& input, std::size_t out_len) {
    // Tab-separated input hex, decimal output length, output hex. Empty hex
    // fields are intentional. An independent caller compares every byte.
    std::cout << hex(input) << '\t' << out_len << '\t'
              << hex(p10_shake::shake256(input, out_len)) << '\n';
}

void synthetic_cases() {
    static constexpr std::array<std::size_t, 17> input_length = {
        0, 1, 7, 8, 9, 31, 32, 135, 136, 137,
        271, 272, 273, 1023, 1024, 1025, 4096
    };
    static constexpr std::array<std::size_t, 12> output_length = {
        0, 1, 7, 8, 9, 64, 135, 136, 137, 272, 273, 1025
    };
    // This xorshift state is only an artificial test-message source. It does
    // not encode a physical coefficient/vector seed, spin, or candidate.
    std::uint64_t random_state = 0x3141592653589793ULL;
    for (const std::size_t length : input_length) {
        std::vector<std::uint8_t> input(length);
        for (auto& byte : input) {
            random_state ^= random_state << 13;
            random_state ^= random_state >> 7;
            random_state ^= random_state << 17;
            byte = static_cast<std::uint8_t>(random_state & 0xffU);
        }
        for (const std::size_t count : output_length) emit_case(input, count);
    }
    for (const std::size_t count : output_length) emit_case({'a', 'b', 'c'}, count);
    emit_case(std::vector<std::uint8_t>(136, 0), 4096);
    emit_case(std::vector<std::uint8_t>(272, 0xff), 4096);
    emit_case(std::vector<std::uint8_t>(5000, 0xa5), 5000);
}

}  // namespace

int main(int argc, char** argv) {
    try {
        known_answer_test();
        if (argc == 1) {
            std::cout << "SHAKE256 synthetic known-answer tests passed\n";
        } else if (argc == 2 && std::string(argv[1]) == "--synthetic-cases") {
            synthetic_cases();
        } else if (argc == 4 && std::string(argv[1]) == "--digest") {
            std::cout << hex(p10_shake::shake256(parse_hex(argv[2]),
                                                parse_size(argv[3]))) << '\n';
        } else {
            std::cerr << "Usage: " << argv[0]
                      << " [--synthetic-cases | --digest HEX OUTPUT_BYTES]\n";
            return 2;
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
