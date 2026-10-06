// One deterministic degree-five calculation for the frozen all-ones quintic.
// The companion Python runner verifies inputs and supplies the stored singlet
// restriction. No coefficient search, prime change, or projector is used.

#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using Field = uint32_t;
using Mask = uint32_t;
constexpr Field prime = 65521;
using Clock = std::chrono::steady_clock;
constexpr const char* plan_sha =
    "9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2";
constexpr const char* plan_note_sha =
    "8988c242e5d7b60407511b8a252ba998fb956c4a906e5466e0e7b6567bc03dbc";
constexpr const char* imported_certificate_sha =
    "9ef5f8f0220365960e264abd7cf58ba6c46133a2c021ed412bfcfd777e5bb4f9";
constexpr const char* imported_review_sha =
    "5f553fa9bafbb226e94cd546fe5a3f41d537acadfc49d06d8ff4175f1a0c6d8c";

Field multiply(Field a, Field b) {
    return static_cast<Field>((static_cast<uint64_t>(a) * b) % prime);
}

Field subtract(Field a, Field b) {
    return a >= b ? a - b : a + prime - b;
}

Field inverse(Field a) {
    if (!a) throw std::runtime_error("Attempted inverse of zero");
    Field result = 1;
    for (Field exponent = prime - 2; exponent; exponent >>= 1) {
        if (exponent & 1) result = multiply(result, a);
        a = multiply(a, a);
    }
    return result;
}

void enumerate(int left, int first, int sum, Mask mask, std::vector<Mask>& out) {
    if (!left) {
        if (!sum) out.push_back(mask);
        return;
    }
    if (sum < left * first + left * (left - 1) / 2 ||
        sum > left * 24 - left * (left - 1) / 2)
        return;
    for (int index = first; index <= 25 - left; ++index)
        enumerate(left - 1, index + 1, sum - index,
                  mask | (Mask{1} << index), out);
}

std::vector<Mask> weight_basis(int degree, int spin) {
    std::vector<Mask> result;
    enumerate(degree, 0, 12 * degree - spin, 0, result);
    return result;
}

std::unordered_map<Mask, size_t> row_index(const std::vector<Mask>& masks) {
    std::unordered_map<Mask, size_t> result;
    result.reserve(masks.size() * 2 + 1);
    for (size_t row = 0; row < masks.size(); ++row)
        result.emplace(masks[row], row);
    return result;
}

bool negative_wedge(Mask left, Mask right) {
    int parity = 0;
    for (Mask bits = left; bits; bits &= bits - 1) {
        const int i = std::countr_zero(bits);
        parity ^= std::popcount(right & ((Mask{1} << i) - 1)) & 1;
    }
    return parity != 0;
}

Field determinant(std::vector<Field> matrix, size_t n) {
    Field result = 1;
    for (size_t c = 0; c < n; ++c) {
        size_t selected = c;
        while (selected < n && !matrix[selected * n + c]) ++selected;
        if (selected == n) return 0;
        if (selected != c) {
            for (size_t j = 0; j < n; ++j)
                std::swap(matrix[selected * n + j], matrix[c * n + j]);
            result = prime - result;
        }
        const Field pivot = matrix[c * n + c];
        result = multiply(result, pivot);
        const Field reciprocal = inverse(pivot);
        for (size_t r = c + 1; r < n; ++r) {
            const Field factor = multiply(matrix[r * n + c], reciprocal);
            for (size_t j = c; j < n; ++j)
                matrix[r * n + j] =
                    subtract(matrix[r * n + j], multiply(factor, matrix[c * n + j]));
        }
    }
    return result;
}

struct Minor {
    std::vector<size_t> selected_rows;
    std::vector<size_t> echelon_columns;
    std::vector<Field> entries;
    Field determinant = 0;
    uint64_t elimination_update_slots = 0;
};

Minor earliest_minor(const std::vector<Field>& matrix, size_t rows, size_t columns) {
    Minor result;
    std::vector<std::vector<Field>> echelon;
    for (size_t r = 0; r < rows; ++r) {
        std::vector<Field> row(columns);
        for (size_t c = 0; c < columns; ++c) row[c] = matrix[r * columns + c];
        for (size_t k = 0; k < echelon.size(); ++k) {
            const Field factor = row[result.echelon_columns[k]];
            if (!factor) continue;
            for (size_t c = 0; c < columns; ++c)
                row[c] = subtract(row[c], multiply(factor, echelon[k][c]));
            result.elimination_update_slots += columns;
        }
        size_t pivot = 0;
        while (pivot < columns && !row[pivot]) ++pivot;
        if (pivot == columns) continue;
        const Field reciprocal = inverse(row[pivot]);
        for (Field& entry : row) entry = multiply(entry, reciprocal);
        result.selected_rows.push_back(r);
        result.echelon_columns.push_back(pivot);
        echelon.push_back(std::move(row));
        if (echelon.size() == columns) break;
    }
    if (result.selected_rows.size() == columns) {
        for (const size_t r : result.selected_rows)
            for (size_t c = 0; c < columns; ++c)
                result.entries.push_back(matrix[r * columns + c]);
        result.determinant = determinant(result.entries, columns);
        if (!result.determinant)
            throw std::runtime_error("A selected full-rank minor has zero determinant");
    }
    return result;
}

struct Specification {
    int spin = 0;
    size_t source_weight_size = 0;
    size_t raising_rows = 0;
    size_t multiplicity = 0;
    size_t target_weight_size = 0;
};

struct Chart {
    std::vector<Mask> masks;
    std::vector<size_t> pivots;
    std::vector<size_t> free_columns;
    std::vector<Field> highest_basis;  // Physical source rows, highest columns.
    size_t row_swaps = 0;
    Field pivot_determinant = 1;
    uint64_t elimination_update_slots = 0;
    bool raising_check = false;
    bool free_identity_check = false;
    bool complete = false;
};

Chart source_chart(const Specification& spec) {
    Chart chart;
    chart.masks = weight_basis(5, spec.spin);
    const auto target = weight_basis(5, spec.spin + 1);
    if (chart.masks.size() != spec.source_weight_size || target.size() != spec.raising_rows)
        throw std::runtime_error("A source weight count differs from the frozen plan");
    const size_t rows = target.size();
    const size_t columns = chart.masks.size();
    const auto target_index = row_index(target);
    std::vector<Field> matrix(rows * columns, 0);
    for (size_t c = 0; c < columns; ++c) {
        for (Mask bits = chart.masks[c]; bits; bits &= bits - 1) {
            const int i = std::countr_zero(bits);
            if (!i || (chart.masks[c] & (Mask{1} << (i - 1)))) continue;
            const Mask next = chart.masks[c] ^ (Mask{1} << i) ^ (Mask{1} << (i - 1));
            matrix[target_index.at(next) * columns + c] += i;
        }
    }
    size_t pivot_row = 0;
    for (size_t c = 0; c < columns && pivot_row < rows; ++c) {
        size_t selected = pivot_row;
        while (selected < rows && !matrix[selected * columns + c]) ++selected;
        if (selected == rows) continue;
        if (selected != pivot_row) {
            for (size_t j = 0; j < columns; ++j)
                std::swap(matrix[selected * columns + j],
                          matrix[pivot_row * columns + j]);
            chart.pivot_determinant = prime - chart.pivot_determinant;
            ++chart.row_swaps;
        }
        const Field pivot = matrix[pivot_row * columns + c];
        chart.pivot_determinant = multiply(chart.pivot_determinant, pivot);
        const Field reciprocal = inverse(pivot);
        for (size_t j = c; j < columns; ++j)
            matrix[pivot_row * columns + j] =
                multiply(matrix[pivot_row * columns + j], reciprocal);
        for (size_t r = 0; r < rows; ++r) {
            if (r == pivot_row) continue;
            const Field factor = matrix[r * columns + c];
            if (!factor) continue;
            matrix[r * columns + c] = 0;
            for (size_t j = c + 1; j < columns; ++j)
                matrix[r * columns + j] =
                    subtract(matrix[r * columns + j],
                             multiply(factor, matrix[pivot_row * columns + j]));
            chart.elimination_update_slots += columns - c - 1;
        }
        chart.pivots.push_back(c);
        ++pivot_row;
    }
    if (chart.pivots.size() != rows) return chart;
    for (size_t c = 0, p = 0; c < columns; ++c) {
        if (p < chart.pivots.size() && chart.pivots[p] == c)
            ++p;
        else
            chart.free_columns.push_back(c);
    }
    if (chart.free_columns.size() != spec.multiplicity)
        throw std::runtime_error("Highest kernel dimension differs from the frozen plan");
    const size_t m = spec.multiplicity;
    chart.highest_basis.assign(columns * m, 0);
    for (size_t b = 0; b < m; ++b) {
        const size_t free = chart.free_columns[b];
        chart.highest_basis[free * m + b] = 1;
        for (size_t r = 0; r < rows; ++r) {
            const Field value = matrix[r * columns + free];
            chart.highest_basis[chart.pivots[r] * m + b] = value ? prime - value : 0;
        }
    }
    chart.free_identity_check = true;
    for (size_t a = 0; a < m; ++a)
        for (size_t b = 0; b < m; ++b)
            chart.free_identity_check &=
                chart.highest_basis[chart.free_columns[a] * m + b] == (a == b ? 1u : 0u);
    std::vector<Field> raised(rows * m, 0);
    for (size_t c = 0; c < columns; ++c) {
        for (Mask bits = chart.masks[c]; bits; bits &= bits - 1) {
            const int i = std::countr_zero(bits);
            if (!i || (chart.masks[c] & (Mask{1} << (i - 1)))) continue;
            const Mask next = chart.masks[c] ^ (Mask{1} << i) ^ (Mask{1} << (i - 1));
            const size_t r = target_index.at(next);
            for (size_t b = 0; b < m; ++b)
                raised[r * m + b] =
                    (raised[r * m + b] + multiply(i, chart.highest_basis[c * m + b])) % prime;
        }
    }
    chart.raising_check =
        std::all_of(raised.begin(), raised.end(), [](Field x) { return x == 0; });
    chart.complete = chart.free_identity_check && chart.raising_check;
    return chart;
}

struct Block {
    Specification specification;
    Chart chart;
    Minor minor;
    std::vector<Mask> selected_target_masks;
    uint64_t nonzero_coefficient_pair_checks = 0;
    uint64_t support_pair_checks = 0;
    uint64_t disjoint_support_pairs = 0;
    uint64_t nonzero_coefficient_updates = 0;
    double chart_seconds = 0;
    double image_seconds = 0;
    double rank_seconds = 0;
    bool complete = false;
};

Block physical_block(const Specification& spec, const std::vector<Mask>& coefficient_masks,
                     const std::vector<Field>& coefficient_values) {
    Block block;
    block.specification = spec;
    auto start = Clock::now();
    block.chart = source_chart(spec);
    block.chart_seconds = std::chrono::duration<double>(Clock::now() - start).count();
    if (!block.chart.complete) return block;
    start = Clock::now();
    const auto target = weight_basis(10, spec.spin);
    if (target.size() != spec.target_weight_size)
        throw std::runtime_error("A target weight count differs from the frozen plan");
    const auto target_index = row_index(target);
    const size_t m = spec.multiplicity;
    std::vector<Field> image(target.size() * m, 0);
    std::vector<std::vector<std::pair<size_t, Field>>> source_entries(block.chart.masks.size());
    for (size_t r = 0; r < block.chart.masks.size(); ++r)
        for (size_t c = 0; c < m; ++c) {
            const Field value = block.chart.highest_basis[r * m + c];
            if (value) source_entries[r].emplace_back(c, value);
        }
    // This is a loop interchange of the prescribed literal column images:
    // one support/sign lookup, then all its nonzero highest-column updates.
    for (size_t i = 0; i < coefficient_masks.size(); ++i) {
        if (!coefficient_values[i]) continue;
        for (size_t j = 0; j < block.chart.masks.size(); ++j) {
            if (source_entries[j].empty()) continue;
            ++block.support_pair_checks;
            block.nonzero_coefficient_pair_checks += source_entries[j].size();
            if (coefficient_masks[i] & block.chart.masks[j]) continue;
            ++block.disjoint_support_pairs;
            const size_t r = target_index.at(coefficient_masks[i] | block.chart.masks[j]);
            Field factor = coefficient_values[i];
            if (negative_wedge(coefficient_masks[i], block.chart.masks[j]))
                factor = prime - factor;
            for (const auto [c, value] : source_entries[j]) {
                Field& entry = image[r * m + c];
                entry = (entry + multiply(factor, value)) % prime;
            }
            block.nonzero_coefficient_updates += source_entries[j].size();
        }
    }
    block.image_seconds = std::chrono::duration<double>(Clock::now() - start).count();
    start = Clock::now();
    block.minor = earliest_minor(image, target.size(), m);
    block.rank_seconds = std::chrono::duration<double>(Clock::now() - start).count();
    for (const size_t row : block.minor.selected_rows)
        block.selected_target_masks.push_back(target[row]);
    block.complete =
        block.minor.selected_rows.size() == m && block.minor.determinant != 0;
    return block;  // The full raw image is released here.
}

template <class T>
void array(std::ostream& out, const std::vector<T>& values) {
    out << '[';
    for (size_t i = 0; i < values.size(); ++i) {
        if (i) out << ',';
        out << values[i];
    }
    out << ']';
}

void json_string(std::ostream& out, const std::string& value) {
    out << '"';
    for (const unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c == '\n') out << "\\n";
        else if (c >= 32) out << c;
    }
    out << '"';
}

void write_minor(std::ostream& out, const Minor& minor) {
    out << "{\"rank\":" << minor.selected_rows.size()
        << ",\"determinant\":" << minor.determinant
        << ",\"elimination_update_slots\":" << minor.elimination_update_slots
        << ",\"selected_rows\":";
    array(out, minor.selected_rows);
    out << ",\"echelon_columns\":";
    array(out, minor.echelon_columns);
    out << ",\"square_entries_row_major\":";
    array(out, minor.entries);
    out << '}';
}

void write_block(std::ostream& out, const Block& block) {
    const auto& spec = block.specification;
    const auto& chart = block.chart;
    out << "{\"spin\":" << spec.spin << ",\"required_rank\":" << spec.multiplicity
        << ",\"source_weight_dimension\":" << spec.source_weight_size
        << ",\"raising_rows\":" << spec.raising_rows
        << ",\"target_weight_dimension\":" << spec.target_weight_size
        << ",\"complete\":" << (block.complete ? "true" : "false")
        << ",\"chart_seconds\":" << block.chart_seconds
        << ",\"image_seconds\":" << block.image_seconds
        << ",\"rank_seconds\":" << block.rank_seconds
        << ",\"support_pair_checks\":" << block.support_pair_checks
        << ",\"nonzero_coefficient_pair_checks\":" << block.nonzero_coefficient_pair_checks
        << ",\"disjoint_support_pairs\":" << block.disjoint_support_pairs
        << ",\"nonzero_coefficient_updates\":" << block.nonzero_coefficient_updates
        << ",\"chart\":{\"rank\":" << chart.pivots.size()
        << ",\"row_swaps\":" << chart.row_swaps
        << ",\"pivot_minor_determinant\":" << chart.pivot_determinant
        << ",\"elimination_update_slots\":" << chart.elimination_update_slots
        << ",\"raising_check\":" << (chart.raising_check ? "true" : "false")
        << ",\"free_identity_check\":" << (chart.free_identity_check ? "true" : "false")
        << ",\"complete\":" << (chart.complete ? "true" : "false")
        << ",\"pivot_columns\":";
    array(out, chart.pivots);
    out << ",\"free_columns\":";
    array(out, chart.free_columns);
    out << ",\"source_masks_in_lex_tuple_order\":";
    array(out, chart.masks);
    out << ",\"highest_basis_row_major\":";
    array(out, chart.highest_basis);
    out << "},\"minor\":";
    write_minor(out, block.minor);
    out << ",\"selected_target_masks\":";
    array(out, block.selected_target_masks);
    out << '}';
}

int main(int argc, char** argv) {
    if (argc != 6) {
        std::cerr << "Usage: executable input.txt output.json cpp-sha256 runner-sha256 input-sha256\n";
        return 2;
    }
    const auto start = Clock::now();
    const std::string input_path = argv[1], output_path = argv[2];
    const std::string cpp_sha = argv[3], runner_sha = argv[4], input_sha = argv[5];
    std::vector<Mask> coefficient_masks, singlet_masks;
    std::vector<Field> coefficient_values, singlet_matrix;
    std::vector<size_t> singlet_raw_rows;
    std::vector<Specification> specifications;
    std::vector<Block> blocks;
    Minor singlet_minor;
    bool singlet_pass = false;
    std::string status = "stopped", error;
    uint64_t weighted_rank = 0;
    try {
        if (cpp_sha.size() != 64 || runner_sha.size() != 64 || input_sha.size() != 64)
            throw std::runtime_error("Invalid provenance hash argument");
        std::ifstream input(input_path);
        std::string magic;
        Field input_prime;
        size_t count;
        input >> magic >> input_prime >> count;
        if (magic != "QUINTIC25_FIXED_DEGREE_FIVE_V1" || input_prime != prime || count != 1394)
            throw std::runtime_error("Invalid fixed input header");
        coefficient_masks.resize(count);
        coefficient_values.resize(count);
        for (size_t i = 0; i < count; ++i)
            input >> coefficient_masks[i] >> coefficient_values[i];
        if (coefficient_masks != weight_basis(5, 0) ||
            std::any_of(coefficient_values.begin(), coefficient_values.end(),
                        [](Field x) { return x >= prime; }))
            throw std::runtime_error("Invalid imported coefficient order or residue");
        size_t singlet_rows, singlet_columns;
        input >> singlet_rows >> singlet_columns;
        if (singlet_rows != 10 || singlet_columns != 4)
            throw std::runtime_error("Invalid stored singlet restriction size");
        singlet_matrix.resize(40);
        singlet_raw_rows.resize(10);
        singlet_masks.resize(10);
        for (size_t r = 0; r < 10; ++r) {
            input >> singlet_raw_rows[r] >> singlet_masks[r];
            for (size_t c = 0; c < 4; ++c) input >> singlet_matrix[r * 4 + c];
        }
        size_t block_count;
        input >> block_count;
        if (block_count != 49) throw std::runtime_error("Expected exactly 49 nonsinglet blocks");
        for (size_t k = 0; k < block_count; ++k) {
            Specification spec;
            input >> spec.spin >> spec.source_weight_size >> spec.raising_rows
                  >> spec.multiplicity >> spec.target_weight_size;
            const int expected_spin = k < 48 ? static_cast<int>(k + 1) : 50;
            if (spec.spin != expected_spin ||
                spec.source_weight_size != spec.raising_rows + spec.multiplicity)
                throw std::runtime_error("Invalid block order or dimension identity");
            specifications.push_back(spec);
        }
        if (!input) throw std::runtime_error("Truncated fixed input");
        std::string extra;
        if (input >> extra) throw std::runtime_error("Unexpected fixed input suffix");
        singlet_minor = earliest_minor(singlet_matrix, 10, 4);
        singlet_pass = singlet_minor.selected_rows.size() == 4 && singlet_minor.determinant != 0;
        if (!singlet_pass) {
            status = "stopped_at_imported_singlet_check";
        } else {
            weighted_rank = 4;
            std::cout << "imported singlet rank 4 determinant "
                      << singlet_minor.determinant << std::endl;
            status = "all_degree_five_targets_passed";
            for (const auto& spec : specifications) {
                blocks.push_back(physical_block(spec, coefficient_masks, coefficient_values));
                const auto& block = blocks.back();
                std::cout << "spin " << spec.spin << " chart "
                          << block.chart.pivots.size() << '/' << spec.raising_rows
                          << " image " << block.minor.selected_rows.size() << '/'
                          << spec.multiplicity << " determinant " << block.minor.determinant
                          << " elapsed "
                          << std::chrono::duration<double>(Clock::now() - start).count()
                          << std::endl;
                if (!block.chart.complete) {
                    status = "stopped_at_source_chart_or_consistency_check";
                    break;
                }
                if (!block.complete) {
                    status = "stopped_at_first_deficient_physical_block";
                    break;
                }
                weighted_rank += (2 * spec.spin + 1) * spec.multiplicity;
            }
            if (status == "all_degree_five_targets_passed" &&
                (blocks.size() != 49 || weighted_rank != 53129))
                throw std::runtime_error("Successful block total differs from 53129");
        }
    } catch (const std::exception& exception) {
        status = "stopped_at_exception";
        error = exception.what();
    }
    const double elapsed = std::chrono::duration<double>(Clock::now() - start).count();
    std::ofstream output(output_path);
    if (!output) {
        std::cerr << "Cannot open output certificate\n";
        return 4;
    }
    output << "{\n\"schema_version\":1,\n\"plan_json_sha256\":\"" << plan_sha
           << "\",\n\"plan_note_sha256\":\"" << plan_note_sha
           << "\",\n\"imported_product_certificate_sha256\":\"" << imported_certificate_sha
           << "\",\n\"imported_product_review_sha256\":\"" << imported_review_sha
           << "\",\n\"generator_sha256\":\"" << cpp_sha
           << "\",\n\"runner_sha256\":\"" << runner_sha
           << "\",\n\"input_sha256\":\"" << input_sha
           << "\",\n\"prime\":" << prime
           << ",\n\"fixed_tuple\":[1,1,1,1,1],\n\"status\":";
    json_string(output, status);
    output << ",\n\"error\":";
    json_string(output, error);
    output << ",\n\"internal_elapsed_seconds\":" << elapsed
           << ",\n\"certified_weighted_rank_sum\":" << weighted_rank
           << ",\n\"coefficient_masks_in_lex_tuple_order\":";
    array(output, coefficient_masks);
    output << ",\n\"coefficient_values_mod_prime\":";
    array(output, coefficient_values);
    output << ",\n\"singlet\":{\"source\":\"reviewed stored product rows; no physical replay\""
           << ",\"complete\":" << (singlet_pass ? "true" : "false")
           << ",\"coefficient_basis_columns\":[0,1,2,3],\"stored_raw_rows\":";
    array(output, singlet_raw_rows);
    output << ",\"stored_raw_masks\":";
    array(output, singlet_masks);
    output << ",\"restricted_image_entries_row_major\":";
    array(output, singlet_matrix);
    output << ",\"minor\":";
    write_minor(output, singlet_minor);
    output << "},\n\"nonsinglet_blocks\":[\n";
    for (size_t i = 0; i < blocks.size(); ++i) {
        if (i) output << ",\n";
        write_block(output, blocks[i]);
    }
    output << "\n],\n\"scope\":\"One fixed rational invariant quintic, source degree five only. "
              "Success proves rank53129 and hence injection through degree four. "
              "No degree-six through degree-ten outgoing map, strong25, or RC result.\"\n}\n";
    if (!output) {
        std::cerr << "Cannot write complete output certificate\n";
        return 4;
    }
    std::cout << status << "; certified weighted rank sum " << weighted_rank
              << "; internal seconds " << elapsed << std::endl;
    if (!error.empty()) std::cerr << error << std::endl;
    return status == "all_degree_five_targets_passed" ? 0 : 3;
}
