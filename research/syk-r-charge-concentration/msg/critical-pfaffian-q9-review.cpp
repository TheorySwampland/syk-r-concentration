// Independent replay. This implementation was written without reading the
// generator. It enumerates every complement partition for every claimed color.
// Compile: c++ -O3 -std=c++17 <this-file> -o /tmp/critical-pfaffian-q9-review
// Run: /tmp/critical-pfaffian-q9-review <certificate.json>
#include <algorithm>
#include <chrono>
#include <cctype>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>
#include <array>

namespace {
void require(bool truth, const std::string& why) {
    if (!truth) throw std::runtime_error(why);
}

// The four consumed fields contain only nonnegative decimal integers. Reject
// duplicate keys, nonintegral values, missing delimiters and integer overflow.
struct Input {
    std::string s;
    std::size_t p = 0;
    void ws() { while (p < s.size() && std::isspace(static_cast<unsigned char>(s[p]))) ++p; }
    void at(const std::string& key) {
        const auto quoted = std::string("\"") + key + "\"";
        const auto i = s.find(quoted);
        require(i != std::string::npos, "missing key " + key);
        require(s.find(quoted, i + quoted.size()) == std::string::npos, "duplicate key " + key);
        p = i + quoted.size(); ws(); take(':');
    }
    void take(char c) {
        ws(); require(p < s.size() && s[p] == c, "unexpected delimiter"); ++p;
    }
    uint32_t number() {
        ws(); require(p < s.size() && s[p] >= '0' && s[p] <= '9', "expected integer");
        uint64_t value = 0;
        do { value = 10 * value + (s[p++] - '0'); require(value <= UINT32_MAX, "integer overflow"); }
        while (p < s.size() && s[p] >= '0' && s[p] <= '9');
        ws(); require(p < s.size() && (s[p] == ',' || s[p] == ']' || s[p] == '}'), "noninteger token");
        return static_cast<uint32_t>(value);
    }
    std::vector<uint32_t> array(const std::string& key) {
        at(key); take('['); ws(); std::vector<uint32_t> result;
        if (p < s.size() && s[p] == ']') { ++p; return result; }
        for (;;) {
            result.push_back(number());
            if (s[p] == ']') { ++p; return result; }
            take(',');
        }
    }
    std::vector<std::array<uint32_t, 3>> triple_array(const std::string& key) {
        at(key); take('['); ws(); std::vector<std::array<uint32_t, 3>> result;
        if (p < s.size() && s[p] == ']') { ++p; return result; }
        for (;;) {
            take('['); const uint32_t a = number(); take(',');
            const uint32_t b = number(); take(','); const uint32_t c = number(); take(']');
            result.push_back({a, b, c}); ws();
            require(p < s.size(), "truncated triple array");
            if (s[p] == ']') { ++p; return result; }
            take(',');
        }
    }
};

struct Replay {
    static constexpr unsigned q = 9, n = 27;
    static constexpr uint32_t universe = (uint32_t(1) << n) - 1;
    std::vector<uint64_t> active = std::vector<uint64_t>(uint32_t(1) << (n - 6));
    uint32_t coordinate[18]{};
    uint32_t complement = 0;
    uint64_t matched = 0, partitions = 0;
    uint32_t last_a = 0, last_b = 0;
    bool has(uint32_t mask) const { return (active[mask >> 6] >> (mask & 63)) & 1; }
    void add(uint32_t mask) { active[mask >> 6] |= uint64_t(1) << (mask & 63); }
    void erase(uint32_t mask) { active[mask >> 6] &= ~(uint64_t(1) << (mask & 63)); }
    static bool valid_vertex(uint32_t mask) { return mask <= universe && __builtin_popcount(mask) == q; }
    template<class F> static void every_vertex(F f) {
        uint32_t mask = (uint32_t(1) << q) - 1;
        while (mask <= universe) {
            f(mask);
            const uint32_t low = mask & -mask, next = mask + low;
            mask = next | (((mask ^ next) >> 2) / low);
        }
    }
    // Fix the smallest coordinate of the 18-element complement in A. Choose
    // its eight partners among the other seventeen coordinates, visiting each
    // unordered disjoint pair {A, B} exactly once and independently of activity.
    void enumerate(unsigned begin, unsigned need, uint32_t a) {
        if (need == 0) {
            ++partitions;
            const uint32_t b = complement ^ a;
            if (has(a) && has(b)) {
                ++matched;
                last_a = a; last_b = b;
                erase(a); erase(b);
            }
            return;
        }
        for (unsigned i = begin; i + need <= 18; ++i)
            enumerate(i + 1, need - 1, a | coordinate[i]);
    }
    uint64_t exhaust(uint32_t color) {
        complement = universe ^ color;
        unsigned size = 0;
        for (unsigned bit = 0; bit < n; ++bit)
            if (complement & (uint32_t(1) << bit)) coordinate[size++] = uint32_t(1) << bit;
        require(size == 18, "invalid complement size");
        matched = 0; partitions = 0;
        enumerate(1, 8, coordinate[0]);
        require(partitions == 24310, "complement enumeration did not visit 24310 partitions");
        return matched;
    }
};
}

int main(int argc, char** argv) {
    try {
        require(argc == 2, "usage: critical-pfaffian-q9-review <certificate.json>");
        std::ifstream stream(argv[1]); require(bool(stream), "cannot open input");
        Input input{std::string(std::istreambuf_iterator<char>(stream), {})};
        input.at("q"); require(input.number() == 9, "expected q = 9");
        const auto colors = input.array("colors"), counts = input.array("counts");
        require(colors.size() == counts.size(), "unequal color/count lengths");
        auto expected_remaining = input.array("remaining");
        const auto tail = input.triple_array("tail_matching_edge");
        input.at("tail_matching_count"); require(input.number() == tail.size(), "tail size mismatch");
        input.at("prefix_color_count"); const auto prefix_count = input.number();
        input.at("tail_start_vertex_count"); const auto tail_start = input.number();
        input.at("singleton_tail_isolated_count"); const auto expected_isolated = input.number();
        require(prefix_count <= colors.size(), "prefix length exceeds color length");
        require(tail.size() <= colors.size(), "tail length exceeds color length");
        for (std::size_t i = 0; i < tail.size(); ++i) {
            const auto edge = tail[i];
            require(Replay::valid_vertex(edge[0]) && Replay::valid_vertex(edge[1]) && Replay::valid_vertex(edge[2]), "invalid tail edge vertex or color");
            require((edge[0] & edge[1]) == 0 && (edge[0] | edge[1] | edge[2]) == Replay::universe, "tail edge is not a partition");
            require(edge[2] == colors[colors.size() - tail.size() + i], "tail color order mismatch");
            require(counts[counts.size() - tail.size() + i] == 1, "tail count is not one");
        }
        auto sorted_colors = colors;
        std::sort(sorted_colors.begin(), sorted_colors.end());
        require(std::adjacent_find(sorted_colors.begin(), sorted_colors.end()) == sorted_colors.end(), "repeated color");
        for (auto color : colors) require(Replay::valid_vertex(color), "invalid color");
        for (auto count : counts) require(count > 0, "nonpositive count");
        for (auto vertex : expected_remaining) require(Replay::valid_vertex(vertex), "invalid omitted vertex");
        std::sort(expected_remaining.begin(), expected_remaining.end());
        require(std::adjacent_find(expected_remaining.begin(), expected_remaining.end()) == expected_remaining.end(), "duplicate omitted vertex");
        const auto start = std::chrono::steady_clock::now();
        Replay replay;
        uint64_t initial = 0, edges = 0, singleton_tail_vertices = 0, singleton_tail_edges = 0, isolated = 0;
        Replay::every_vertex([&](uint32_t mask) { replay.add(mask); ++initial; });
        require(initial == 4686825, "initial vertex enumeration incorrect");
        for (std::size_t i = 0; i < colors.size(); ++i) {
            if (i == colors.size() - tail.size()) {
                std::vector<uint32_t> vertex, edge_color;
                Replay::every_vertex([&](uint32_t mask) { if (replay.has(mask)) vertex.push_back(mask); });
                std::vector<bool> incident(vertex.size(), false);
                for (std::size_t a = 0; a < vertex.size(); ++a)
                    for (std::size_t b = a + 1; b < vertex.size(); ++b)
                        if ((vertex[a] & vertex[b]) == 0) {
                            edge_color.push_back(Replay::universe ^ (vertex[a] | vertex[b]));
                            incident[a] = incident[b] = true;
                        }
                std::sort(edge_color.begin(), edge_color.end());
                require(std::adjacent_find(edge_color.begin(), edge_color.end()) == edge_color.end(), "tail graph has a repeated color");
                singleton_tail_vertices = vertex.size(); singleton_tail_edges = edge_color.size();
                isolated = std::count(incident.begin(), incident.end(), false);
                require(isolated == expected_isolated, "tail isolated-vertex metadata mismatch");
            }
            const auto actual = replay.exhaust(colors[i]);
            require(actual == counts[i], "count mismatch at color index " + std::to_string(i) + ": expected " + std::to_string(counts[i]) + ", found " + std::to_string(actual));
            edges += actual;
            if (i + 1 == prefix_count) require(initial - 2 * edges == tail_start, "prefix survivor metadata mismatch");
            if (i >= colors.size() - tail.size()) {
                const auto edge = tail[i - (colors.size() - tail.size())];
                require((edge[0] == replay.last_a && edge[1] == replay.last_b) || (edge[1] == replay.last_a && edge[0] == replay.last_b), "tail edge differs from unique surviving edge");
            }
            if ((i + 1) % 5000 == 0) std::cerr << "verified_colors=" << i + 1 << "\n";
        }
        std::vector<uint32_t> remaining;
        Replay::every_vertex([&](uint32_t mask) { if (replay.has(mask)) remaining.push_back(mask); });
        require(remaining == expected_remaining, "remaining vertex set mismatch");
        require(2 * edges + remaining.size() == initial, "vertex accounting failure");
        const double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count();
        std::cout << "{\"verified\":true,\"q\":9,\"initial_vertices\":" << initial
                  << ",\"colors\":" << colors.size() << ",\"matched_edges\":" << edges
                  << ",\"checked_partitions\":" << uint64_t(colors.size()) * 24310
                  << ",\"tail_edges_checked\":" << tail.size()
                  << ",\"singleton_tail_vertices\":" << singleton_tail_vertices
                  << ",\"singleton_tail_edges\":" << singleton_tail_edges
                  << ",\"singleton_tail_isolated\":" << isolated
                  << ",\"remaining\":[";
        for (std::size_t i = 0; i < remaining.size(); ++i) std::cout << (i ? "," : "") << remaining[i];
        std::cout << "],\"elapsed_seconds\":" << seconds << "}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "FAIL: " << error.what() << "\n";
        return 1;
    }
}
