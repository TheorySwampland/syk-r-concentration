#ifndef STRONG_QUINTIC25_SL2_DEGREE_TEN_SHAKE_HPP
#define STRONG_QUINTIC25_SL2_DEGREE_TEN_SHAKE_HPP

#include <array>
#include <cstddef>
#include <cstdint>
#include <vector>

// FIPS 202 SHAKE256 for public deterministic bytes. No host-endian loads,
// compiler extensions, external library, or coefficient recipe is used here.
namespace p10_shake {
namespace detail {

inline std::uint64_t rotate_left(std::uint64_t value, unsigned shift) {
    return shift == 0 ? value : (value << shift) | (value >> (64 - shift));
}

inline void keccak_f1600(std::array<std::uint64_t, 25>& state) {
    static constexpr std::array<std::uint64_t, 24> round_constant = {
        0x0000000000000001ULL, 0x0000000000008082ULL,
        0x800000000000808aULL, 0x8000000080008000ULL,
        0x000000000000808bULL, 0x0000000080000001ULL,
        0x8000000080008081ULL, 0x8000000000008009ULL,
        0x000000000000008aULL, 0x0000000000000088ULL,
        0x0000000080008009ULL, 0x000000008000000aULL,
        0x000000008000808bULL, 0x800000000000008bULL,
        0x8000000000008089ULL, 0x8000000000008003ULL,
        0x8000000000008002ULL, 0x8000000000000080ULL,
        0x000000000000800aULL, 0x800000008000000aULL,
        0x8000000080008081ULL, 0x8000000000008080ULL,
        0x0000000080000001ULL, 0x8000000080008008ULL
    };
    // Lane (x,y) has index x + 5*y throughout.
    static constexpr std::array<unsigned, 25> rotation = {
        0, 1, 62, 28, 27,
        36, 44, 6, 55, 20,
        3, 10, 43, 25, 39,
        41, 45, 15, 21, 8,
        18, 2, 61, 56, 14
    };
    for (const std::uint64_t constant : round_constant) {
        std::array<std::uint64_t, 5> parity{};
        for (std::size_t x = 0; x < 5; ++x) {
            for (std::size_t y = 0; y < 5; ++y) {
                parity[x] ^= state[x + 5 * y];
            }
        }
        for (std::size_t x = 0; x < 5; ++x) {
            const std::uint64_t delta = parity[(x + 4) % 5]
                ^ rotate_left(parity[(x + 1) % 5], 1);
            for (std::size_t y = 0; y < 5; ++y) {
                state[x + 5 * y] ^= delta;
            }
        }

        std::array<std::uint64_t, 25> permuted{};
        for (std::size_t x = 0; x < 5; ++x) {
            for (std::size_t y = 0; y < 5; ++y) {
                permuted[y + 5 * ((2 * x + 3 * y) % 5)] =
                    rotate_left(state[x + 5 * y], rotation[x + 5 * y]);
            }
        }
        for (std::size_t x = 0; x < 5; ++x) {
            for (std::size_t y = 0; y < 5; ++y) {
                state[x + 5 * y] = permuted[x + 5 * y]
                    ^ ((~permuted[(x + 1) % 5 + 5 * y])
                       & permuted[(x + 2) % 5 + 5 * y]);
            }
        }
        state[0] ^= constant;
    }
}

inline void xor_byte(std::array<std::uint64_t, 25>& state,
                     std::size_t offset, std::uint8_t byte) {
    state[offset / 8] ^= static_cast<std::uint64_t>(byte)
        << (8 * (offset % 8));
}

}  // namespace detail

inline std::vector<std::uint8_t> shake256(
    const std::vector<std::uint8_t>& input, std::size_t out_len) {
    // Capacity 512 bits, rate 1088 bits. SHAKE's delimited suffix is 0x1f.
    constexpr std::size_t rate = 136;
    std::array<std::uint64_t, 25> state{};
    std::size_t consumed = 0;
    while (input.size() - consumed >= rate) {
        for (std::size_t i = 0; i < rate; ++i) {
            detail::xor_byte(state, i, input[consumed + i]);
        }
        detail::keccak_f1600(state);
        consumed += rate;
    }
    const std::size_t remaining = input.size() - consumed;
    for (std::size_t i = 0; i < remaining; ++i) {
        detail::xor_byte(state, i, input[consumed + i]);
    }
    detail::xor_byte(state, remaining, 0x1f);
    detail::xor_byte(state, rate - 1, 0x80);
    detail::keccak_f1600(state);

    std::vector<std::uint8_t> output(out_len);
    std::size_t written = 0;
    while (written < out_len) {
        const std::size_t count = out_len - written < rate
            ? out_len - written : rate;
        for (std::size_t i = 0; i < count; ++i) {
            output[written + i] = static_cast<std::uint8_t>(
                (state[i / 8] >> (8 * (i % 8))) & 0xffU);
        }
        written += count;
        if (written < out_len) {
            detail::keccak_f1600(state);
        }
    }
    return output;
}

}  // namespace p10_shake

#endif
