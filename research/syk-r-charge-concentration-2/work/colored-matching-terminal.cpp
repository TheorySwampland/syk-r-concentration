// Complete a coefficient-color matching on a supplied surviving vertex set.
// Input: n prefix_count survivor_count; prefix color masks; (global_id,mask).
// Only edges joining supplied survivors are constructed. No physical matrix.
// The continuation uses lexicographic order of all unused color supports.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_set>
#include <utility>
#include <vector>

struct Edge {
    std::uint32_t color, a, b;
};

bool color_less(std::uint32_t a, std::uint32_t b) {
    if (a == b) return false;
    const auto difference = a ^ b;
    const auto first_difference = difference & (0U - difference);
    return (a & first_difference) != 0;
}

int main() {
    const auto start = std::chrono::steady_clock::now();
    unsigned n;
    std::size_t prefix_count, count;
    if (!(std::cin >> n >> prefix_count >> count) || n >= 32)
        throw std::runtime_error("Invalid header");
    std::unordered_set<std::uint32_t> used;
    for (std::size_t i = 0; i < prefix_count; ++i) {
        std::uint32_t color;
        std::cin >> color;
        if (!used.insert(color).second)
            throw std::runtime_error("Repeated prefix color");
    }
    std::vector<std::uint32_t> global_id(count), mask(count);
    for (std::size_t i = 0; i < count; ++i)
        std::cin >> global_id[i] >> mask[i];
    if (!std::cin) throw std::runtime_error("Incomplete vertex input");
    const std::uint32_t full = (1U << n) - 1;
    std::vector<Edge> edge;
    edge.reserve(1000000);
    for (std::uint32_t a = 0; a < count; ++a)
        for (std::uint32_t b = a + 1; b < count; ++b)
            if ((mask[a] & mask[b]) == 0) {
                if (edge.size() >= 20000000)
                    throw std::runtime_error("Bounded edge-memory limit exceeded");
                edge.push_back({full ^ mask[a] ^ mask[b], a, b});
            }
    std::sort(edge.begin(), edge.end(), [](const Edge& a, const Edge& b) {
        if (a.color != b.color) return color_less(a.color, b.color);
        if (a.a != b.a) return a.a < b.a;
        return a.b < b.b;
    });
    std::vector<bool> alive(count, true);
    std::vector<std::pair<std::uint32_t, std::size_t>> active;
    std::size_t matched_pairs = 0, survivor_colors = 0;
    for (std::size_t begin = 0; begin < edge.size();) {
        std::size_t end = begin + 1;
        while (end < edge.size() && edge[end].color == edge[begin].color) ++end;
        const auto color = edge[begin].color;
        if (used.count(color))
            throw std::runtime_error("Prefix left an edge of an already-used color");
        ++survivor_colors;
        std::size_t picked = 0;
        for (std::size_t i = begin; i < end; ++i) {
            const auto a = edge[i].a, b = edge[i].b;
            if (alive[a] && alive[b]) {
                alive[a] = false;
                alive[b] = false;
                ++picked;
            }
        }
        if (picked) active.emplace_back(color, picked);
        matched_pairs += picked;
        begin = end;
    }
    std::vector<std::uint32_t> left;
    for (std::uint32_t i = 0; i < count; ++i)
        if (alive[i]) left.push_back(i);
    std::uint64_t terminal_pair_checks = 0;
    for (std::size_t a = 0; a < left.size(); ++a)
        for (std::size_t b = a + 1; b < left.size(); ++b) {
            ++terminal_pair_checks;
            if ((mask[left[a]] & mask[left[b]]) == 0)
                throw std::runtime_error("Continuation is not terminal");
        }
    std::vector<std::size_t> occurrence(n, 0);
    auto common = full;
    for (const auto v : left) {
        common &= mask[v];
        for (unsigned i = 0; i < n; ++i)
            occurrence[i] += (mask[v] >> i) & 1U;
    }
    const auto elapsed = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start).count();
    std::cout << "{\"input_survivor_count\":" << count
              << ",\"candidate_pair_checks\":" << (count * (count - 1) / 2)
              << ",\"disjoint_edge_count\":" << edge.size()
              << ",\"edge_vector_capacity_bytes\":" << edge.capacity() * sizeof(Edge)
              << ",\"surviving_edge_color_count\":" << survivor_colors
              << ",\"additional_pair_count\":" << matched_pairs
              << ",\"terminal_pair_checks\":" << terminal_pair_checks
              << ",\"terminal_pairwise_intersecting\":true"
              << ",\"unmatched_count\":" << left.size()
              << ",\"common_intersection_mask\":" << common
              << ",\"native_elapsed_seconds\":" << elapsed
              << ",\"coordinate_occurrence\":[";
    for (std::size_t i = 0; i < occurrence.size(); ++i) {
        if (i) std::cout << ',';
        std::cout << occurrence[i];
    }
    std::cout << "],\"active_continuation_color\":[";
    for (std::size_t i = 0; i < active.size(); ++i) {
        if (i) std::cout << ',';
        std::cout << '[' << active[i].first << ',' << active[i].second << ']';
    }
    std::cout << "],\"unmatched_vertex\":[";
    for (std::size_t i = 0; i < left.size(); ++i) {
        if (i) std::cout << ',';
        const auto v = left[i];
        std::cout << '[' << global_id[v] << ',' << mask[v] << ']';
    }
    std::cout << "]}\n";
}
