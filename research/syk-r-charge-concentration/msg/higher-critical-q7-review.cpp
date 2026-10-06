// Independent certificate replay, written without reading higher-critical.cpp.
// The color has q=7 coordinates; each matrix vertex has p=9 coordinates.
// Compile with: c++ -O3 -std=c++17 -Wall -Wextra -pedantic <this-file> -o /tmp/higher-critical-q7-review
#include <algorithm>
#include <array>
#include <chrono>
#include <cctype>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
void require(bool assertion, const std::string& message) {
    if (!assertion) throw std::runtime_error(message);
}

// Read only the certificate's numerical proof fields. Reject duplicate keys,
// noninteger numerical tokens, overflow, and malformed consumed arrays.
struct Input {
    std::string data;
    std::size_t position = 0;
    void space() {
        while (position < data.size() && std::isspace(static_cast<unsigned char>(data[position]))) ++position;
    }
    void take(char delimiter) {
        space();
        require(position < data.size() && data[position] == delimiter, "unexpected delimiter");
        ++position;
    }
    void key(const std::string& name) {
        const auto quoted = "\"" + name + "\"";
        const auto found = data.find(quoted);
        require(found != std::string::npos, "missing key " + name);
        require(data.find(quoted, found + quoted.size()) == std::string::npos, "duplicate key " + name);
        position = found + quoted.size(); take(':');
    }
    uint32_t number() {
        space();
        require(position < data.size() && data[position] >= '0' && data[position] <= '9', "expected nonnegative integer");
        uint64_t value = 0;
        do {
            value = value * 10 + data[position++] - '0';
            require(value <= UINT32_MAX, "integer overflow");
        } while (position < data.size() && data[position] >= '0' && data[position] <= '9');
        space();
        require(position < data.size() && (data[position] == ',' || data[position] == ']' || data[position] == '}'), "noninteger token");
        return static_cast<uint32_t>(value);
    }
    uint32_t scalar(const std::string& name) { key(name); return number(); }
    std::vector<uint32_t> array(const std::string& name) {
        key(name); take('['); space();
        std::vector<uint32_t> result;
        if (position < data.size() && data[position] == ']') { ++position; return result; }
        for (;;) {
            result.push_back(number());
            if (data[position] == ']') { ++position; return result; }
            take(',');
        }
    }
    std::vector<std::array<uint32_t, 2>> pair_array(const std::string& name) {
        key(name); take('['); space();
        std::vector<std::array<uint32_t, 2>> result;
        if (position < data.size() && data[position] == ']') { ++position; return result; }
        for (;;) {
            take('['); const auto a = number(); take(','); const auto b = number(); take(']');
            result.push_back({a, b}); space();
            require(position < data.size(), "truncated pair array");
            if (data[position] == ']') { ++position; return result; }
            take(',');
        }
    }
};

struct Replay {
    static constexpr unsigned q = 7, p = 9, n = 25;
    static constexpr uint32_t universe = (uint32_t(1) << n) - 1;
    std::vector<uint64_t> active = std::vector<uint64_t>(uint32_t(1) << (n - 6));
    std::array<uint32_t, 2 * p> coordinate{};
    uint32_t complement = 0;
    uint64_t count = 0, partitions = 0;

    static bool mask_has_weight(uint32_t mask, unsigned weight) {
        return mask <= universe && static_cast<unsigned>(__builtin_popcount(mask)) == weight;
    }
    bool has(uint32_t vertex) const { return (active[vertex >> 6] >> (vertex & 63)) & 1; }
    void add(uint32_t vertex) { active[vertex >> 6] |= uint64_t(1) << (vertex & 63); }
    void erase(uint32_t vertex) { active[vertex >> 6] &= ~(uint64_t(1) << (vertex & 63)); }
    template<class F> static void every_vertex(F callback) {
        for (uint32_t mask = (uint32_t(1) << p) - 1; mask <= universe;) {
            callback(mask);
            const uint32_t low = mask & -mask, next = mask + low;
            mask = next | (((mask ^ next) >> 2) / low);
        }
    }
    std::vector<uint32_t> remaining() const {
        std::vector<uint32_t> result;
        every_vertex([&](uint32_t vertex) { if (has(vertex)) result.push_back(vertex); });
        return result;
    }
    // Independently enumerate every unordered partition of an 18-element
    // complement into 9-subsets. Put its least coordinate in the first subset,
    // then choose eight more among the other seventeen, including inactive
    // candidates. For each color, distinct edges have disjoint endpoints.
    void choose(unsigned start, unsigned need, uint32_t first) {
        if (!need) {
            ++partitions;
            const uint32_t second = complement ^ first;
            if (has(first) && has(second)) { ++count; erase(first); erase(second); }
            return;
        }
        for (unsigned i = start; i + need <= coordinate.size(); ++i)
            choose(i + 1, need - 1, first | coordinate[i]);
    }
    uint64_t exhaust(uint32_t color) {
        complement = universe ^ color;
        unsigned size = 0;
        for (unsigned i = 0; i < n; ++i)
            if (complement & (uint32_t(1) << i)) coordinate[size++] = uint32_t(1) << i;
        require(size == 2 * p, "invalid complement size");
        partitions = count = 0;
        choose(1, p - 1, coordinate[0]);
        require(partitions == 24310, "incomplete complement partition enumeration");
        return count;
    }
};
}

int main(int argc, char** argv) {
    try {
        require(argc == 2, "usage: higher-critical-q7-review <certificate.json>");
        std::ifstream source(argv[1]); require(bool(source), "cannot open certificate");
        Input input{std::string(std::istreambuf_iterator<char>(source), {})};
        require(input.scalar("q") == Replay::q && input.scalar("p") == Replay::p && input.scalar("n") == Replay::n, "incorrect q, p, or n");
        const auto colors = input.array("colors"), counts = input.array("counts");
        require(colors.size() == 4809 && colors.size() == counts.size(), "incorrect prefix lengths");
        auto ordered_colors = colors;
        std::sort(ordered_colors.begin(), ordered_colors.end());
        require(std::adjacent_find(ordered_colors.begin(), ordered_colors.end()) == ordered_colors.end(), "repeated prefix color");
        for (auto color : colors) require(Replay::mask_has_weight(color, Replay::q), "color is not a seven-subset");
        for (auto count : counts) require(count > 0, "zero prefix count");
        auto omitted = input.array("remaining");
        for (auto vertex : omitted) require(Replay::mask_has_weight(vertex, Replay::p), "omitted vertex is not a nine-subset");
        std::sort(omitted.begin(), omitted.end());
        require(omitted.size() == 301 && std::adjacent_find(omitted.begin(), omitted.end()) == omitted.end(), "invalid omitted list");
        const auto tail = input.pair_array("tail_component");
        require(tail.size() == 968 && tail.size() == input.scalar("ordinary_matching_size"), "incorrect matching size");
        require(input.scalar("odd_cycle_count") == 0, "certificate uses an odd cycle");
        const uint32_t sampled = input.scalar("sampled_color_count");
        require(sampled > 0 && sampled <= colors.size(), "invalid sampled prefix length");
        const uint32_t expected_sampled_survivors = input.scalar("tail_start_vertex_count");
        const auto started = std::chrono::steady_clock::now();
        Replay replay;
        uint64_t initial = 0, prefix_edges = 0;
        Replay::every_vertex([&](uint32_t vertex) { replay.add(vertex); ++initial; });
        require(initial == 2042975 && initial == input.scalar("initial_vertex_count"), "initial vertex count mismatch");
        for (std::size_t i = 0; i < colors.size(); ++i) {
            const auto actual = replay.exhaust(colors[i]);
            require(actual == counts[i], "exhaustion count mismatch at index " + std::to_string(i));
            prefix_edges += actual;
            if (i + 1 == sampled) require(initial - 2 * prefix_edges == expected_sampled_survivors, "sampled prefix survivor mismatch");
        }
        const auto residual = replay.remaining();
        require(residual.size() == input.scalar("singleton_vertex_count"), "residual vertex metadata mismatch");
        std::vector<uint32_t> residual_colors;
        std::vector<bool> incident(residual.size(), false);
        for (std::size_t a = 0; a < residual.size(); ++a)
            for (std::size_t b = a + 1; b < residual.size(); ++b)
                if ((residual[a] & residual[b]) == 0) {
                    const auto color = Replay::universe ^ (residual[a] | residual[b]);
                    require(Replay::mask_has_weight(color, Replay::q), "invalid residual color");
                    require(!std::binary_search(ordered_colors.begin(), ordered_colors.end(), color), "prefix color survives exhaustion");
                    residual_colors.push_back(color); incident[a] = incident[b] = true;
                }
        std::sort(residual_colors.begin(), residual_colors.end());
        require(std::adjacent_find(residual_colors.begin(), residual_colors.end()) == residual_colors.end(), "repeated color in complete residual graph");
        require(residual_colors.size() == input.scalar("singleton_edge_count"), "residual edge metadata mismatch");
        const auto isolated = std::count(incident.begin(), incident.end(), false);
        require(isolated == input.scalar("singleton_isolated_count"), "isolated vertex metadata mismatch");
        std::vector<uint32_t> tail_colors;
        for (const auto& edge : tail) {
            require(Replay::mask_has_weight(edge[0], Replay::p) && Replay::mask_has_weight(edge[1], Replay::p), "tail vertex is not a nine-subset");
            require((edge[0] & edge[1]) == 0, "tail pair is not an edge");
            require(replay.has(edge[0]) && replay.has(edge[1]), "tail vertex absent or already matched");
            const auto color = Replay::universe ^ (edge[0] | edge[1]);
            require(std::binary_search(residual_colors.begin(), residual_colors.end(), color), "tail edge color absent");
            tail_colors.push_back(color); replay.erase(edge[0]); replay.erase(edge[1]);
        }
        std::sort(tail_colors.begin(), tail_colors.end());
        require(std::adjacent_find(tail_colors.begin(), tail_colors.end()) == tail_colors.end(), "repeated tail color");
        const auto remaining = replay.remaining();
        require(remaining == omitted, "exact omitted set mismatch");
        const uint64_t matched = prefix_edges + tail.size();
        require(initial == 2 * matched + remaining.size(), "vertex accounting mismatch");
        require(2 * matched == 2042674, "Pfaffian order mismatch");
        const double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - started).count();
        std::cout << "{\"verified\":true,\"q\":7,\"p\":9,\"n\":25,\"initial_vertices\":" << initial
                  << ",\"prefix_colors\":" << colors.size() << ",\"prefix_matched_edges\":" << prefix_edges
                  << ",\"complement_partitions_checked\":" << colors.size() * uint64_t(24310)
                  << ",\"residual_vertices\":" << residual.size() << ",\"residual_edges\":" << residual_colors.size()
                  << ",\"residual_isolated_vertices\":" << isolated << ",\"tail_matching_edges\":" << tail.size()
                  << ",\"matched_edges\":" << matched << ",\"pfaffian_order\":" << 2 * matched
                  << ",\"remaining_count\":" << remaining.size() << ",\"remaining\":[";
        for (std::size_t i = 0; i < remaining.size(); ++i) std::cout << (i ? "," : "") << remaining[i];
        std::cout << "],\"elapsed_seconds\":" << seconds << "}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "FAIL: " << error.what() << "\n"; return 1;
    }
}
