// Deterministic implementation of the frozen low-singlet product recipe.
// No coefficient search, prime change, or other physical rank is performed.
// Build: clang++ -O3 -std=c++20 <this file> -o <temporary executable>
// Run: <executable> <output-prefix> <generator-sha256>

#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using Field = uint32_t;
using Mask = uint32_t;
constexpr Field prime = 65521;
constexpr const char* plan_sha =
    "990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72";

Field multiply(Field a, Field b) {
    return static_cast<Field>((static_cast<uint64_t>(a) * b) % prime);
}

Field subtract(Field a, Field b) {
    return a >= b ? a - b : a + prime - b;
}

Field inverse(Field value) {
    if (value == 0) throw std::runtime_error("Cannot invert zero");
    Field result = 1;
    for (Field exponent = prime - 2; exponent; exponent >>= 1) {
        if (exponent & 1) result = multiply(result, value);
        value = multiply(value, value);
    }
    return result;
}

void enumerate_weight(int left, int first, int sum, Mask mask,
                      std::vector<Mask>& output) {
    if (left == 0) {
        if (sum == 0) output.push_back(mask);
        return;
    }
    const int minimum = left * first + left * (left - 1) / 2;
    const int maximum = left * 24 - left * (left - 1) / 2;
    if (sum < minimum || sum > maximum) return;
    for (int index = first; index <= 25 - left; ++index)
        enumerate_weight(left - 1, index + 1, sum - index,
                         mask | (Mask{1} << index), output);
}

std::vector<Mask> weight_basis(int degree, int spin_weight) {
    std::vector<Mask> result;
    enumerate_weight(degree, 0, 12 * degree - spin_weight, 0, result);
    return result;
}

std::unordered_map<Mask, size_t> row_index(const std::vector<Mask>& masks) {
    std::unordered_map<Mask, size_t> result;
    result.reserve(2 * masks.size());
    for (size_t row = 0; row < masks.size(); ++row)
        result.emplace(masks[row], row);
    return result;
}

struct Chart {
    int degree = 0;
    size_t source_size = 0;
    size_t raising_rows = 0;
    std::vector<Mask> masks;
    std::vector<size_t> pivots;
    std::vector<size_t> free_columns;
    std::vector<std::vector<Field>> basis;
    Field pivot_determinant = 1;
    size_t row_swaps = 0;
    bool raising_check = false;
    bool lowering_check = false;
    bool complete = false;
};

bool check_invariance(const Chart& chart, bool raising) {
    const auto target = weight_basis(chart.degree, raising ? 1 : -1);
    const auto index = row_index(target);
    for (const auto& column : chart.basis) {
        std::vector<Field> image(target.size(), 0);
        for (size_t c = 0; c < chart.masks.size(); ++c) {
            if (column[c] == 0) continue;
            for (Mask bits = chart.masks[c]; bits; bits &= bits - 1) {
                const int i = std::countr_zero(bits);
                const int j = raising ? i - 1 : i + 1;
                if (j < 0 || j > 24) continue;
                const Mask bit_j = Mask{1} << j;
                if (chart.masks[c] & bit_j) continue;
                const Mask next = chart.masks[c] ^ (Mask{1} << i) ^ bit_j;
                const Field coefficient = raising ? i : 24 - i;
                const size_t row = index.at(next);
                // Moving to the adjacent unoccupied index preserves tuple position.
                image[row] = (image[row] + multiply(coefficient, column[c])) % prime;
            }
        }
        if (std::any_of(image.begin(), image.end(), [](Field x) { return x != 0; }))
            return false;
    }
    return true;
}

Chart make_chart(int degree, size_t expected_source, size_t expected_rows,
                 size_t expected_kernel) {
    Chart chart;
    chart.degree = degree;
    chart.masks = weight_basis(degree, 0);
    const auto target = weight_basis(degree, 1);
    chart.source_size = chart.masks.size();
    chart.raising_rows = target.size();
    if (chart.source_size != expected_source || chart.raising_rows != expected_rows)
        throw std::runtime_error("Source weight count disagrees with frozen recipe");
    const auto index = row_index(target);
    const size_t columns = chart.source_size;
    const size_t rows = chart.raising_rows;
    std::vector<Field> matrix(rows * columns, 0);
    for (size_t c = 0; c < columns; ++c) {
        for (Mask bits = chart.masks[c]; bits; bits &= bits - 1) {
            const int i = std::countr_zero(bits);
            if (i == 0 || (chart.masks[c] & (Mask{1} << (i - 1)))) continue;
            const Mask next = chart.masks[c] ^ (Mask{1} << i) ^ (Mask{1} << (i - 1));
            matrix[index.at(next) * columns + c] += i;
        }
    }

    size_t pivot_row = 0;
    for (size_t c = 0; c < columns && pivot_row < rows; ++c) {
        size_t selected = pivot_row;
        while (selected < rows && matrix[selected * columns + c] == 0) ++selected;
        if (selected == rows) continue;
        if (selected != pivot_row) {
            for (size_t j = 0; j < columns; ++j)
                std::swap(matrix[selected * columns + j],
                          matrix[pivot_row * columns + j]);
            chart.pivot_determinant =
                chart.pivot_determinant == 0 ? 0 : prime - chart.pivot_determinant;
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
            if (factor == 0) continue;
            matrix[r * columns + c] = 0;
            for (size_t j = c + 1; j < columns; ++j)
                matrix[r * columns + j] =
                    subtract(matrix[r * columns + j],
                             multiply(factor, matrix[pivot_row * columns + j]));
        }
        chart.pivots.push_back(c);
        ++pivot_row;
    }
    if (chart.pivots.size() != rows) return chart;
    for (size_t c = 0, p = 0; c < columns; ++c) {
        if (p < chart.pivots.size() && chart.pivots[p] == c) {
            ++p;
        } else {
            chart.free_columns.push_back(c);
        }
    }
    if (chart.free_columns.size() != expected_kernel)
        throw std::runtime_error("Unexpected normalized kernel size");
    for (const size_t free : chart.free_columns) {
        std::vector<Field> column(columns, 0);
        column[free] = 1;
        for (size_t r = 0; r < rows; ++r) {
            const Field value = matrix[r * columns + free];
            column[chart.pivots[r]] = value == 0 ? 0 : prime - value;
        }
        chart.basis.push_back(std::move(column));
    }
    chart.raising_check = check_invariance(chart, true);
    chart.lowering_check = check_invariance(chart, false);
    chart.complete = chart.raising_check && chart.lowering_check;
    return chart;
}

bool wedge_negative(Mask left, Mask right) {
    int parity = 0;
    for (Mask bits = left; bits; bits &= bits - 1) {
        const int index = std::countr_zero(bits);
        parity ^= std::popcount(right & ((Mask{1} << index) - 1)) & 1;
    }
    return parity != 0;
}

Field determinant(std::vector<Field> matrix, size_t size) {
    Field result = 1;
    for (size_t column = 0; column < size; ++column) {
        size_t row = column;
        while (row < size && matrix[row * size + column] == 0) ++row;
        if (row == size) return 0;
        if (row != column) {
            for (size_t j = 0; j < size; ++j)
                std::swap(matrix[row * size + j], matrix[column * size + j]);
            result = prime - result;
        }
        const Field pivot = matrix[column * size + column];
        result = multiply(result, pivot);
        const Field reciprocal = inverse(pivot);
        for (size_t r = column + 1; r < size; ++r) {
            const Field factor = multiply(matrix[r * size + column], reciprocal);
            for (size_t j = column; j < size; ++j)
                matrix[r * size + j] =
                    subtract(matrix[r * size + j],
                             multiply(factor, matrix[column * size + j]));
        }
    }
    return result;
}

struct Product {
    int degree = 0;
    size_t columns = 0;
    std::vector<Mask> masks;
    std::vector<Field> matrix;
    std::vector<size_t> pivot_rows;
    std::vector<size_t> echelon_columns;
    Field minor_determinant = 0;
    uint64_t monomial_pairs_checked = 0;
    std::string binary_path;
};

Product make_product(const Chart& left, const Chart& right, bool exterior_square,
                     size_t expected_rows, const std::string& binary_path) {
    Product product;
    product.degree = left.degree + right.degree;
    product.masks = weight_basis(product.degree, 0);
    if (product.masks.size() != expected_rows)
        throw std::runtime_error("Product row count disagrees with recipe");
    std::vector<std::pair<size_t, size_t>> pairs;
    for (size_t a = 0; a < left.basis.size(); ++a)
        for (size_t b = exterior_square ? a + 1 : 0; b < right.basis.size(); ++b)
            pairs.emplace_back(a, b);
    product.columns = pairs.size();
    product.matrix.assign(product.masks.size() * product.columns, 0);
    const auto index = row_index(product.masks);
    for (size_t c = 0; c < pairs.size(); ++c) {
        const auto [a, b] = pairs[c];
        for (size_t i = 0; i < left.masks.size(); ++i) {
            if (left.basis[a][i] == 0) continue;
            for (size_t j = 0; j < right.masks.size(); ++j) {
                if (right.basis[b][j] == 0) continue;
                ++product.monomial_pairs_checked;
                if (left.masks[i] & right.masks[j]) continue;
                const Field coefficient = multiply(left.basis[a][i], right.basis[b][j]);
                Field& entry = product.matrix[
                    index.at(left.masks[i] | right.masks[j]) * product.columns + c];
                if (wedge_negative(left.masks[i], right.masks[j]))
                    entry = subtract(entry, coefficient);
                else
                    entry = (entry + coefficient) % prime;
            }
        }
    }

    // Greedy row scan retains the earliest independent raw target rows.
    std::vector<std::vector<Field>> echelon;
    for (size_t r = 0; r < product.masks.size(); ++r) {
        std::vector<Field> row(product.columns);
        for (size_t c = 0; c < product.columns; ++c)
            row[c] = product.matrix[r * product.columns + c];
        for (size_t k = 0; k < echelon.size(); ++k) {
            const size_t pivot = product.echelon_columns[k];
            const Field factor = row[pivot];
            for (size_t c = 0; c < product.columns; ++c)
                row[c] = subtract(row[c], multiply(factor, echelon[k][c]));
        }
        size_t pivot = 0;
        while (pivot < product.columns && row[pivot] == 0) ++pivot;
        if (pivot == product.columns) continue;
        const Field reciprocal = inverse(row[pivot]);
        for (Field& entry : row) entry = multiply(entry, reciprocal);
        product.pivot_rows.push_back(r);
        product.echelon_columns.push_back(pivot);
        echelon.push_back(std::move(row));
        if (echelon.size() == product.columns) break;
    }
    if (product.pivot_rows.size() == product.columns) {
        std::vector<Field> minor;
        for (const size_t r : product.pivot_rows)
            for (size_t c = 0; c < product.columns; ++c)
                minor.push_back(product.matrix[r * product.columns + c]);
        product.minor_determinant = determinant(std::move(minor), product.columns);
        if (product.minor_determinant == 0)
            throw std::runtime_error("Recorded full-rank product minor is singular");
    }
    product.binary_path = binary_path;
    std::ofstream output(binary_path, std::ios::binary);
    if (!output) throw std::runtime_error("Cannot open product artifact");
    for (Field entry : product.matrix) {
        output.put(static_cast<char>(entry & 255));
        output.put(static_cast<char>((entry >> 8) & 255));
    }
    if (!output) throw std::runtime_error("Cannot write product artifact");
    return product;
}

template <class T>
void array(std::ostream& output, const std::vector<T>& values) {
    output << '[';
    for (size_t i = 0; i < values.size(); ++i) {
        if (i) output << ',';
        output << values[i];
    }
    output << ']';
}

void write_chart(std::ostream& out, const Chart& chart) {
    out << "{\"degree\":" << chart.degree
        << ",\"source_weight_zero_dimension\":" << chart.source_size
        << ",\"raising_rows\":" << chart.raising_rows
        << ",\"raising_rank\":" << chart.pivots.size()
        << ",\"row_swaps\":" << chart.row_swaps
        << ",\"pivot_minor_determinant\":" << chart.pivot_determinant
        << ",\"raising_check\":" << (chart.raising_check ? "true" : "false")
        << ",\"lowering_check\":" << (chart.lowering_check ? "true" : "false")
        << ",\"complete\":" << (chart.complete ? "true" : "false")
        << ",\"pivot_columns\":";
    array(out, chart.pivots);
    out << ",\"free_columns\":";
    array(out, chart.free_columns);
    out << ",\"source_masks_in_lex_tuple_order\":";
    array(out, chart.masks);
    out << ",\"normalized_kernel_columns\":[";
    for (size_t i = 0; i < chart.basis.size(); ++i) {
        if (i) out << ',';
        array(out, chart.basis[i]);
    }
    out << "]}";
}

void write_product(std::ostream& out, const Product& product) {
    out << "{\"degree\":" << product.degree
        << ",\"rows\":" << product.masks.size()
        << ",\"columns\":" << product.columns
        << ",\"rank\":" << product.pivot_rows.size()
        << ",\"minor_determinant\":" << product.minor_determinant
        << ",\"monomial_pairs_checked\":" << product.monomial_pairs_checked
        << ",\"binary_encoding\":\"row-major unsigned uint16 little-endian\""
        << ",\"binary_path\":\"" << product.binary_path << "\""
        << ",\"pivot_row_indices\":";
    array(out, product.pivot_rows);
    out << ",\"pivot_row_masks\":[";
    for (size_t i = 0; i < product.pivot_rows.size(); ++i) {
        if (i) out << ',';
        out << product.masks[product.pivot_rows[i]];
    }
    out << "],\"echelon_pivot_columns\":";
    array(out, product.echelon_columns);
    out << '}';
}

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "Usage: executable output-prefix generator-sha256\n";
        return 2;
    }
    const auto start = std::chrono::steady_clock::now();
    const std::string prefix = argv[1];
    const std::string generator_sha = argv[2];
    if (generator_sha.size() != 64) {
        std::cerr << "Expected generator SHA-256\n";
        return 2;
    }
    try {
        std::vector<Chart> charts;
        charts.push_back(make_chart(4, 362, 358, 4));
        if (charts.back().complete) charts.push_back(make_chart(5, 1394, 1389, 5));
        const bool chart_pass = charts.size() == 2 && charts.back().complete;
        std::vector<Product> products;
        if (chart_pass) {
            products.push_back(make_product(
                charts[1], charts[0], false, 45207, prefix + "-degree-nine.bin"));
            if (products.back().pivot_rows.size() == products.back().columns)
                products.push_back(make_product(
                    charts[1], charts[1], true, 70922, prefix + "-degree-ten.bin"));
        }
        const double elapsed = std::chrono::duration<double>(
            std::chrono::steady_clock::now() - start).count();
        bool product_pass = chart_pass && products.size() == 2;
        for (const auto& product : products)
            product_pass = product_pass && product.pivot_rows.size() == product.columns;
        const std::string status =
            !chart_pass ? "stopped_at_source_chart_or_invariance_gate"
                        : (product_pass ? "both_product_maps_injective"
                                        : "product_rank_deficient_no_retry");
        std::ofstream output(prefix + "-certificate.json");
        if (!output) throw std::runtime_error("Cannot open certificate");
        output << "{\n\"schema_version\":1,\n\"plan_sha256\":\"" << plan_sha
               << "\",\n\"generator_sha256\":\"" << generator_sha
               << "\",\n\"prime\":" << prime
               << ",\n\"status\":\"" << status
               << "\",\n\"internal_elapsed_seconds\":" << elapsed
               << ",\n\"index_convention\":\"zero-based lexicographic increasing tuples\""
               << ",\n\"source_charts\":[\n";
        for (size_t i = 0; i < charts.size(); ++i) {
            if (i) output << ",\n";
            write_chart(output, charts[i]);
        }
        output << "\n],\n\"products\":[\n";
        for (size_t i = 0; i < products.size(); ++i) {
            if (i) output << ",\n";
            write_product(output, products[i]);
        }
        output << "\n],\n\"scope\":\"Only invariant degree-four and degree-five "
                  "annihilator product maps. No full cohomology, strong25, or RC "
                  "conclusion; no second prime, coefficient search, or other rank.\"\n}\n";
        if (!output) throw std::runtime_error("Cannot write certificate");
        std::cout << status << "\n";
        for (const auto& chart : charts)
            std::cout << "source degree " << chart.degree << ": raising rank "
                      << chart.pivots.size() << ", kernel " << chart.basis.size()
                      << ", pivot determinant " << chart.pivot_determinant
                      << ", invariance " << chart.complete << "\n";
        for (const auto& product : products)
            std::cout << "product degree " << product.degree << ": rank "
                      << product.pivot_rows.size() << ", determinant "
                      << product.minor_determinant << "\n";
        std::cout << "internal elapsed seconds " << elapsed << "\n";
        return chart_pass ? 0 : 3;
    } catch (const std::exception& error) {
        std::cerr << "Stopped: " << error.what() << "\n";
        return 4;
    }
}
