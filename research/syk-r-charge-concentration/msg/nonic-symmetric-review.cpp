#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <unordered_map>
#include <vector>

// Independent certificate replay: immutable coordinate masks and exhaustive
// complement-subset enumeration. No search-generator data structure is used.
using Mask = std::uint32_t;

static void require(bool value, const char* message) {
    if (!value) throw std::runtime_error(message);
}

static int bits(Mask a) { return __builtin_popcount(a); }

static std::vector<Mask> subsets(int n, int k) {
    require(0 < k && k < n && n < 31, "unsupported subset parameters");
    std::vector<Mask> result;
    std::size_t cardinality = 1;
    for (int i = 1; i <= k; ++i) cardinality = cardinality * (n - i + 1) / i;
    result.reserve(cardinality);
    const Mask limit = Mask(1) << n;
    for (Mask a = (Mask(1) << k) - 1; a < limit;) {
        result.push_back(a);
        Mask low = a & -a;
        Mask next = a + low;
        a = next | (((next ^ a) >> 2) / low);
    }
    return result;
}

static int block_inversions(Mask a, Mask b) {
    int result = 0;
    while (a) {
        const Mask bit = a & -a;
        result += bits(b & (bit - 1));
        a ^= bit;
    }
    return result;
}

// Sign of the sorted concatenation (color, row support, column support).
static int exterior_sign(Mask color, Mask a, Mask b) {
    return ((block_inversions(color, a) + block_inversions(color, b)
             + block_inversions(a, b)) & 1) ? -1 : 1;
}

int main() {
    try {
        int q, p, n;
        std::size_t stages;
        std::cin >> q >> p >> n >> stages;
        require(std::cin.good(), "missing header");
        require(q == 9 && p == 10 && n == 29, "unexpected target");
        require(n == q + 2 * p && (q & 1) && !(p & 1), "wrong exterior parameters");
        const Mask full = (Mask(1) << n) - 1;
        auto vertices = subsets(n, p);
        const std::size_t initial_vertex_count = vertices.size();
        std::size_t live_count = vertices.size();
        // An unordered complementary pair has exactly one endpoint omitting
        // the highest complement coordinate. Enumerate just that endpoint.
        const auto local_subsets = subsets(2 * p - 1, p);
        std::vector<std::uint64_t> active(std::size_t(1) << (n - 6), 0);
        auto contains = [&](Mask a) { return bool(active[a >> 6] & (std::uint64_t(1) << (a & 63))); };
        auto erase = [&](Mask a) { active[a >> 6] &= ~(std::uint64_t(1) << (a & 63)); };
        for (Mask a : vertices) active[a >> 6] |= std::uint64_t(1) << (a & 63);
        std::set<Mask> prefix_colors;
        std::uint64_t prefix_edges = 0, scanned_pairs = 0, scanned_vertices = 0;
        std::uint64_t complement_stages = 0, live_scan_stages = 0;
        int prefix_sign = 1;
        const auto started = std::chrono::steady_clock::now();

        for (std::size_t stage = 0; stage < stages; ++stage) {
            Mask color;
            std::uint64_t declared_count;
            std::cin >> color >> declared_count;
            require(std::cin.good(), "incomplete prefix");
            require(color <= full && bits(color) == q, "invalid prefix color");
            require(prefix_colors.insert(color).second, "repeated prefix color");
            require(declared_count > 0, "empty prefix stage");
            const Mask complement = full ^ color;
            // Occasionally compact the immutable-mask list. Membership is
            // still decided by the coordinate-indexed bitmap, never positions.
            if (2 * live_count < vertices.size()
                || (live_count < local_subsets.size() && 20 * vertices.size() > 21 * live_count)) {
                vertices.erase(std::remove_if(vertices.begin(), vertices.end(),
                    [&](Mask a) { return !contains(a); }), vertices.end());
                require(vertices.size() == live_count, "live list compaction mismatch");
            }
            std::uint64_t observed_count = 0;
            std::vector<Mask> deleted;
            deleted.reserve(2 * declared_count);
            auto include_pair = [&](Mask a, Mask b) {
                if (!contains(a) || !contains(b)) return;
                ++observed_count;
                deleted.push_back(a);
                deleted.push_back(b);
                int ab = exterior_sign(color, a, b);
                int ba = exterior_sign(color, b, a);
                require(ab == ba, "matrix symmetry failure");
                prefix_sign *= -ab * ba;
            };
            if (vertices.size() < local_subsets.size()) {
                ++live_scan_stages;
                scanned_vertices += vertices.size();
                for (Mask a : vertices) {
                    if ((a & color) || !contains(a)) continue;
                    Mask b = complement ^ a;
                    if (a < b) include_pair(a, b);
                }
            } else {
                ++complement_stages;
                std::vector<Mask> coordinate;
                for (int i = 0; i < n; ++i)
                    if (complement & (Mask(1) << i)) coordinate.push_back(Mask(1) << i);
                require(coordinate.size() == std::size_t(2 * p), "wrong complement size");
                // Independent three-chunk deposit of 19-bit local masks.
                // Tables use the lowest 7, next 6, and final 6 coordinates.
                std::array<Mask, 128> low{};
                std::array<Mask, 64> middle{}, high{};
                for (int value = 1; value < 128; ++value) {
                    int bit = __builtin_ctz(unsigned(value));
                    low[value] = low[value & (value - 1)] | coordinate[bit];
                }
                for (int value = 1; value < 64; ++value) {
                    int bit = __builtin_ctz(unsigned(value));
                    middle[value] = middle[value & (value - 1)] | coordinate[bit + 7];
                    high[value] = high[value & (value - 1)] | coordinate[bit + 13];
                }
                scanned_pairs += local_subsets.size();
                for (Mask local : local_subsets) {
                    Mask a = low[local & 127] | middle[(local >> 7) & 63] | high[local >> 13];
                    Mask b = complement ^ a;
                    include_pair(a, b);
                }
            }
            if (observed_count != declared_count) {
                std::cerr << "Stage " << stage << " expected " << declared_count
                          << " observed " << observed_count << '\n';
                throw std::runtime_error("prefix does not exhaust declared color");
            }
            // Delete only after enumerating the entire current color class.
            for (Mask a : deleted) {
                require(contains(a), "prefix endpoint used twice");
                erase(a);
            }
            prefix_edges += observed_count;
            live_count -= deleted.size();
            if ((stage + 1) % 1000 == 0 || stage + 1 == stages) {
                double seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - started).count();
                std::cerr << "Independent replay stage " << stage + 1 << '/' << stages
                          << ", live=" << live_count << ", seconds=" << seconds << '\n';
            }
        }

        std::size_t omission_count;
        std::cin >> omission_count;
        std::set<Mask> declared_omitted;
        for (std::size_t i = 0; i < omission_count; ++i) {
            Mask a;
            std::cin >> a;
            require(a <= full && bits(a) == p && contains(a), "invalid omitted vertex");
            require(declared_omitted.insert(a).second, "duplicate omitted vertex");
        }
        std::size_t component_count;
        std::cin >> component_count;
        std::set<Mask> covered;
        std::set<Mask> selected_colors;
        std::uint64_t doubled_edges = 0, odd_cycles = 0, cycle_edge_count = 0;
        int tail_sign = 1, cycle_edge_sign_product = 1;
        std::vector<std::size_t> odd_cycle_lengths;
        std::vector<int> odd_cycle_signs;
        for (std::size_t component = 0; component < component_count; ++component) {
            std::size_t length;
            std::cin >> length;
            require(length == 2 || (length >= 3 && (length & 1)), "invalid tail component length");
            std::vector<Mask> cycle(length);
            for (Mask& a : cycle) {
                std::cin >> a;
                require(a <= full && bits(a) == p && contains(a), "invalid tail vertex");
                require(covered.insert(a).second, "tail components share a vertex");
            }
            int component_edge_sign = 1;
            for (std::size_t i = 0; i < length; ++i) {
                Mask a = cycle[i], b = cycle[(i + 1) % length];
                require((a & b) == 0, "tail has non-exterior edge");
                const Mask color = full ^ (a | b);
                require(bits(color) == q, "wrong tail edge color size");
                require(!prefix_colors.count(color), "tail reuses exhausted color");
                if (!(length == 2 && i == 1))
                    require(selected_colors.insert(color).second, "tail selected color repeated");
                int ab = exterior_sign(color, a, b);
                require(ab == exterior_sign(color, b, a), "tail symmetry failure");
                component_edge_sign *= ab;
            }
            if (length == 2) {
                ++doubled_edges;
                require(component_edge_sign == 1, "doubled-edge sign mismatch");
                tail_sign *= -1;
            } else {
                ++odd_cycles;
                cycle_edge_count += length;
                odd_cycle_lengths.push_back(length);
                odd_cycle_signs.push_back(component_edge_sign);
                cycle_edge_sign_product *= component_edge_sign;
                tail_sign *= component_edge_sign;
            }
        }
        require(std::cin.good(), "incomplete tail input");
        std::string excess;
        require(!(std::cin >> excess), "unexpected trailing input");

        std::vector<Mask> residual;
        std::set<Mask> actual_omitted;
        for (Mask a : vertices) if (contains(a)) {
            residual.push_back(a);
            if (!covered.count(a)) actual_omitted.insert(a);
        }
        require(actual_omitted == declared_omitted, "omitted support mismatch");
        require(initial_vertex_count == 2 * prefix_edges + residual.size(), "prefix vertex accounting mismatch");
        require(live_count == residual.size(), "live count disagrees with residual support");
        require(residual.size() == covered.size() + omission_count, "tail accounting mismatch");

        std::unordered_map<Mask, std::uint64_t> residual_color_count;
        std::vector<int> residual_degree(residual.size(), 0);
        std::uint64_t residual_edges = 0;
        for (std::size_t i = 0; i < residual.size(); ++i)
            for (std::size_t j = i + 1; j < residual.size(); ++j) {
                Mask a = residual[i], b = residual[j];
                if (a & b) continue;
                Mask color = full ^ (a | b);
                require(bits(color) == q, "residual edge color size mismatch");
                require(!prefix_colors.count(color), "prefix color survives exhaustion");
                ++residual_color_count[color];
                ++residual_edges;
                ++residual_degree[i];
                ++residual_degree[j];
            }
        for (const auto& item : residual_color_count)
            require(item.second == 1, "residual graph repeats an edge color");
        for (Mask color : selected_colors)
            require(residual_color_count[color] == 1, "selected tail color not unique on residual support");
        std::set<Mask> isolated;
        for (std::size_t i = 0; i < residual.size(); ++i)
            if (!residual_degree[i]) isolated.insert(residual[i]);
        require(isolated == actual_omitted, "omission is not exactly the isolated set");
        require(omission_count == std::size_t(n + 1), "wrong cohomological deficiency");
        const std::uint64_t certified_rank = 2 * prefix_edges + covered.size();
        require(certified_rank == initial_vertex_count - n - 1, "rank misses target");
        require(odd_cycles < 63, "coefficient exceeds output representation");
        const std::int64_t coefficient = (std::int64_t(1) << odd_cycles) * prefix_sign * tail_sign;

        std::cout << "{\"verified\":true,\"q\":" << q << ",\"p\":" << p << ",\"n\":" << n
                  << ",\"initial_vertex_count\":" << initial_vertex_count
                  << ",\"prefix_stage_count\":" << stages << ",\"prefix_candidate_pairs_scanned\":" << scanned_pairs
                  << ",\"prefix_live_vertices_scanned\":" << scanned_vertices
                  << ",\"complement_enumeration_stage_count\":" << complement_stages
                  << ",\"live_vertex_scan_stage_count\":" << live_scan_stages
                  << ",\"prefix_edge_count\":" << prefix_edges << ",\"prefix_sign\":" << prefix_sign
                  << ",\"residual_vertex_count\":" << residual.size() << ",\"residual_edge_count\":" << residual_edges
                  << ",\"all_residual_colors_unique\":true,\"tail_vertex_count\":" << covered.size()
                  << ",\"doubled_edge_count\":" << doubled_edges << ",\"odd_cycle_count\":" << odd_cycles
                  << ",\"odd_cycle_lengths\":[";
        for (std::size_t i = 0; i < odd_cycle_lengths.size(); ++i)
            std::cout << (i ? "," : "") << odd_cycle_lengths[i];
        std::cout << "],\"odd_cycle_edge_sign_products\":[";
        for (std::size_t i = 0; i < odd_cycle_signs.size(); ++i)
            std::cout << (i ? "," : "") << odd_cycle_signs[i];
        std::cout << "],\"cycle_edge_sign_product\":" << cycle_edge_sign_product
                  << ",\"tail_sign\":" << tail_sign << ",\"monomial_coefficient\":" << coefficient
                  << ",\"monomial_total_degree\":" << 2 * prefix_edges + 2 * doubled_edges + cycle_edge_count
                  << ",\"omitted_count\":" << actual_omitted.size() << ",\"omitted_are_exactly_isolated\":true"
                  << ",\"double_cover_matching_optimal_by_isolated_bound\":true,\"certified_rank\":" << certified_rank
                  << ",\"generic_incoming_rank\":" << n << ",\"generic_endpoint_upper_bound\":" << initial_vertex_count - n - certified_rank
                  << ",\"omitted_masks\":[";
        bool first = true;
        for (Mask a : actual_omitted) { std::cout << (first ? "" : ",") << a; first = false; }
        std::cout << "]}\n";
    } catch (const std::exception& error) {
        std::cerr << "Independent replay failed: " << error.what() << '\n';
        return 1;
    }
}
