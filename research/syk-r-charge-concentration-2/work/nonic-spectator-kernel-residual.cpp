// Exact integer residuals for physical K=diag(L,N) and D=[[0,B],[-B^T,0]].
// No rank, factorization, solve, floating GEMV, or random projection is used.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
struct ResidualArgument {
    size_t size = 0, kernel_dimension = 0;
    std::string input, input_hash, kernel, kernel_hash, coordinate_rows;
    std::string right_output, left_output, output;
    std::string source_hash, backend_hash, kernel_certificate_hash, rank_certificate_hash;
};

ResidualArgument residual_argument(int argc, char** argv) {
    ResidualArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout << "--size N --kernel-dimension 2H --input B --input-sha256 H\n"
                << "--kernel-input K --kernel-sha256 H --coordinate-rows INDEX.u32\n"
                << "--right-residual-output BN.u16 --left-residual-output BTL.u16 --output JSON\n"
                << "[--source-sha256 H --backend-sha256 H --kernel-certificate-sha256 H"
                << " --rank-certificate-sha256 H]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--size") a.size = number(value);
        else if (key == "--kernel-dimension") a.kernel_dimension = number(value);
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--kernel-input") a.kernel = value;
        else if (key == "--kernel-sha256") a.kernel_hash = value;
        else if (key == "--coordinate-rows") a.coordinate_rows = value;
        else if (key == "--right-residual-output") a.right_output = value;
        else if (key == "--left-residual-output") a.left_output = value;
        else if (key == "--output") a.output = value;
        else if (key == "--source-sha256") a.source_hash = value;
        else if (key == "--backend-sha256") a.backend_hash = value;
        else if (key == "--kernel-certificate-sha256") a.kernel_certificate_hash = value;
        else if (key == "--rank-certificate-sha256") a.rank_certificate_hash = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.size || a.size > UINT32_MAX / 2 || !a.kernel_dimension
        || a.kernel_dimension % 2 || a.kernel_dimension > 2 * a.size)
        throw std::runtime_error("require 0 < 2H <= 2N <= UINT32_MAX");
    if (a.input_hash.size() != 64 || a.kernel_hash.size() != 64)
        throw std::runtime_error("input and kernel SHA256 are required");
    for (const auto& hash : {a.source_hash, a.backend_hash,
                            a.kernel_certificate_hash, a.rank_certificate_hash})
        if (!hash.empty() && hash.size() != 64)
            throw std::runtime_error("metadata SHA256 must have 64 characters");
    std::vector<std::string> paths;
    for (const auto& path : {a.input, a.kernel, a.coordinate_rows}) {
        if (path.empty()) throw std::runtime_error("every input path is required");
        paths.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.right_output, a.left_output, a.output}) {
        if (path.empty()) throw std::runtime_error("every output path is required");
        if (std::filesystem::exists(path) || std::filesystem::is_symlink(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto normalized = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), normalized) != paths.end())
            throw std::runtime_error("outputs must differ from every input and output");
        paths.push_back(normalized);
    }
    return a;
}

unsigned kernel_residue(float value) {
    if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
        throw std::runtime_error("K has a non-balanced, nonintegral, or nonfinite entry");
    const int integer = static_cast<int>(value);
    return integer < 0 ? integer + 251 : integer;
}

struct Coordinate {
    std::vector<size_t> index, inverse;
    std::string hash;
};

Coordinate coordinate_index(const std::string& path, size_t n, size_t h) {
    const size_t k = 2 * h;
    std::vector<unsigned char> raw(4 * k);
    std::ifstream input(path, std::ios::binary);
    if (!input || !input.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("wrong coordinate-index byte length");
    Digest digest;
    digest.update(raw.data(), raw.size());
    Coordinate result;
    result.hash = digest.finish();
    result.inverse.assign(2 * n, 2 * n);
    for (size_t j = 0; j < k; ++j) {
        const size_t row = read32(raw.data() + 4 * j);
        if (row >= 2 * n || result.inverse[row] != 2 * n
            || (j < h ? row >= n : row < n))
            throw std::runtime_error("invalid coordinate row or left/right ordering");
        result.index.push_back(row);
        result.inverse[row] = j;
    }
    return result;
}

using Error = std::array<uint64_t, 3>;
void error_json(std::ostream& output, const std::vector<Error>& errors) {
    output << '[';
    for (size_t i = 0; i < errors.size(); ++i) {
        if (i) output << ',';
        array_json(output, errors[i]);
    }
    output << ']';
}

struct WrittenResidual {
    std::string hash;
    uint64_t nonzero = 0;
    std::vector<Error> block_error, physical_error;
};

WrittenResidual write_residual(const std::string& path, const std::vector<int64_t>& values,
                               size_t n, size_t h, bool left) {
    const std::string temporary = path + ".partial." + std::to_string(getpid());
    std::ofstream output(temporary, std::ios::binary | std::ios::trunc);
    if (!output) throw std::runtime_error("cannot create residual output");
    WrittenResidual result;
    Digest digest;
    std::vector<unsigned char> row(2 * h);
    for (size_t i = 0; i < n; ++i) {
        for (size_t c = 0; c < h; ++c) {
            const unsigned value = values[i * h + c] % 251;
            row[2 * c] = value & 255;
            row[2 * c + 1] = value >> 8;
            if (value) {
                ++result.nonzero;
                if (result.block_error.size() < 32) {
                    result.block_error.push_back({i, c, value});
                    result.physical_error.push_back(left
                        ? Error{n + i, c, (251 - value) % 251}
                        : Error{i, h + c, value});
                }
            }
        }
        output.write(reinterpret_cast<const char*>(row.data()), row.size());
        if (!output) throw std::runtime_error("residual output write failed");
        digest.update(row.data(), row.size());
    }
    output.close();
    if (!output || std::rename(temporary.c_str(), path.c_str()))
        throw std::runtime_error("cannot publish residual output");
    result.hash = digest.finish();
    return result;
}

void residual_object(std::ostream& out, const std::string& path, const WrittenResidual& r,
                     size_t n, size_t h, const std::string& meaning) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(r.hash)
        << ",\"rows\":" << n << ",\"cols\":" << h << ",\"byte_count\":" << 2 * n * h
        << ",\"format\":\"uint16-le-row-major\",\"meaning\":" << quoted(meaning)
        << ",\"nonzero_count\":" << r.nonzero << ",\"first_nonzero_entries\":";
    error_json(out, r.block_error);
    out << ",\"first_physical_DK_nonzero_entries\":";
    error_json(out, r.physical_error);
    out << '}';
}

void residual_run(const ResidualArgument& a) {
    const size_t n = a.size, k = a.kernel_dimension, h = k / 2;
    if (n > matrix_hard_limit / sizeof(int64_t) / h)
        throw std::runtime_error("one integer residual exceeds the two-GiB array cap");
    const size_t cells = n * h;
    const uint64_t base_bytes = 20 * uint64_t(cells) + 16 * uint64_t(n)
        + 32 * uint64_t(k) + 655360;
    if (base_bytes > (uint64_t(4) << 30))
        throw std::runtime_error("planned base arrays exceed four GiB");
    const auto start = Clock::now();
    const auto coordinate = coordinate_index(a.coordinate_rows, n, h);
    std::vector<uint16_t> L(cells), N(cells);
    std::vector<int64_t> left(cells, 0), right(cells, 0);
    std::vector<float> kernel_row(k);
    std::ifstream kernel_input(a.kernel, std::ios::binary);
    if (!kernel_input) throw std::runtime_error("cannot open physical K");
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("float32-le input requires a little-endian host");
    Digest kernel_digest;
    uint64_t off_diagonal_nonzero = 0, coordinate_mismatch = 0;
    std::vector<Error> first_off_diagonal, first_coordinate_mismatch;
    for (size_t row = 0; row < 2 * n; ++row) {
        const size_t bytes = k * sizeof(float);
        if (!kernel_input.read(reinterpret_cast<char*>(kernel_row.data()), bytes))
            throw std::runtime_error("physical K has wrong byte length");
        kernel_digest.update(kernel_row.data(), bytes);
        for (size_t column = 0; column < k; ++column) {
            const unsigned value = kernel_residue(kernel_row[column]);
            const bool diagonal = row < n ? column < h : column >= h;
            if (diagonal) {
                if (row < n) L[row * h + column] = value;
                else N[(row - n) * h + column - h] = value;
            } else if (value) {
                ++off_diagonal_nonzero;
                if (first_off_diagonal.size() < 32)
                    first_off_diagonal.push_back({row, column, value});
            }
            if (coordinate.inverse[row] < k
                && value != unsigned(column == coordinate.inverse[row])) {
                ++coordinate_mismatch;
                if (first_coordinate_mismatch.size() < 32)
                    first_coordinate_mismatch.push_back({row, column, value});
            }
        }
    }
    if (kernel_input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("physical K has trailing data");
    if (kernel_digest.finish() != a.kernel_hash)
        throw std::runtime_error("physical K SHA256 mismatch");
    const auto loaded = Clock::now();

    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open sparse B");
    Digest input_digest;
    std::vector<unsigned char> raw(10 * 65536);
    uint64_t records = 0;
    constexpr uint64_t record_limit = uint64_t(INT64_MAX) / 62500;
    while (input) {
        input.read(reinterpret_cast<char*>(raw.data()), raw.size());
        const size_t bytes = static_cast<size_t>(input.gcount());
        input_digest.update(raw.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial sparse B record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const size_t i = read32(raw.data() + offset), j = read32(raw.data() + offset + 4);
            const unsigned value = read16(raw.data() + offset + 8);
            if (i >= n || j >= n || value >= 251)
                throw std::runtime_error("invalid sparse B record");
            if (++records > record_limit)
                throw std::runtime_error("integer accumulation overflow bound exceeded");
            auto* right_row = right.data() + i * h;
            auto* left_row = left.data() + j * h;
            const auto* N_row = N.data() + j * h;
            const auto* L_row = L.data() + i * h;
            for (size_t c = 0; c < h; ++c) {
                right_row[c] += int64_t(value) * N_row[c];
                left_row[c] += int64_t(value) * L_row[c];
            }
        }
    }
    if (!input.eof()) throw std::runtime_error("sparse B read failed");
    if (input_digest.finish() != a.input_hash) throw std::runtime_error("sparse B SHA256 mismatch");
    const auto accumulated = Clock::now();
    const auto right_result = write_residual(a.right_output, right, n, h, false);
    const auto left_result = write_residual(a.left_output, left, n, h, true);
    const auto written = Clock::now();
    const bool block_ok = off_diagonal_nonzero == 0, coordinate_ok = coordinate_mismatch == 0;
    const bool right_ok = right_result.nonzero == 0, left_ok = left_result.nonzero == 0;
    const bool verified = block_ok && coordinate_ok && right_ok && left_ok;
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":" << quoted(verified ? "exact_spectator_kernel_residual_verified"
                                             : "exact_spectator_kernel_residual_failed")
        << ",\"prime\":251,\"size\":" << n << ",\"kernel_dimension\":" << k
        << ",\"half_kernel_dimension\":" << h
        << ",\"method\":\"signed-int64 accumulation of canonical integer residues; final reduction modulo 251\""
        << ",\"full_B_rank_recomputed\":false,\"factorization_performed\":false"
        << ",\"solve_performed\":false,\"completeness_requires_separate_rank_certificate\":true"
        << ",\"block_structure_verified\":" << (block_ok ? "true" : "false")
        << ",\"coordinate_identity_verified\":" << (coordinate_ok ? "true" : "false")
        << ",\"full_column_rank_verified\":" << (coordinate_ok ? "true" : "false")
        << ",\"right_kernel_residual_verified\":" << (right_ok ? "true" : "false")
        << ",\"left_kernel_residual_verified\":" << (left_ok ? "true" : "false")
        << ",\"off_diagonal_nonzero_count\":" << off_diagonal_nonzero
        << ",\"coordinate_identity_mismatch_count\":" << coordinate_mismatch
        << ",\"first_off_diagonal_nonzero_entries\":";
    error_json(out, first_off_diagonal);
    out << ",\"first_coordinate_identity_mismatch_entries\":";
    error_json(out, first_coordinate_mismatch);
    out << ",\"input\":{\"path\":" << quoted(a.input) << ",\"sha256\":" << quoted(a.input_hash)
        << ",\"rows\":" << n << ",\"cols\":" << n << ",\"byte_count\":" << 10 * records
        << ",\"record_count\":" << records << ",\"format\":\"triplet-u32-u32-u16\"}"
        << ",\"kernel\":{\"path\":" << quoted(a.kernel) << ",\"sha256\":" << quoted(a.kernel_hash)
        << ",\"rows\":" << 2 * n << ",\"cols\":" << k
        << ",\"byte_count\":" << 4 * uint64_t(2 * n) * k
        << ",\"format\":\"float32-le-row-major\",\"meaning\":\"diag(L,N) in original W then U order\"}"
        << ",\"coordinate_rows\":{\"path\":" << quoted(a.coordinate_rows)
        << ",\"sha256\":" << quoted(coordinate.hash) << ",\"index\":";
    array_json(out, coordinate.index);
    out << "},\"right_kernel_residual\":";
    residual_object(out, a.right_output, right_result, n, h, "B*N");
    out << ",\"left_kernel_residual\":";
    residual_object(out, a.left_output, left_result, n, h, "B^T*L, unnegated");
    out << ",\"source_sha256\":{\"checker\":" << quoted(a.source_hash)
        << ",\"frozen_backend\":" << quoted(a.backend_hash) << '}'
        << ",\"kernel_certificate_sha256\":" << quoted(a.kernel_certificate_hash)
        << ",\"rank_certificate_sha256\":" << quoted(a.rank_certificate_hash)
        << ",\"single_array_byte_cap\":" << matrix_hard_limit
        << ",\"planned_base_array_bytes\":" << base_bytes
        << ",\"integer_accumulation_record_limit\":" << record_limit
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"kernel_load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"integer_accumulation_seconds\":" << std::chrono::duration<double>(accumulated - loaded).count()
        << ",\"residual_write_seconds\":" << std::chrono::duration<double>(written - accumulated).count()
        << "}\n";
    write_result(a.output, out.str());
    std::cerr << "integer spectator residual: BN nonzero " << right_result.nonzero
        << ", B^T L nonzero " << left_result.nonzero
        << ", coordinate mismatch " << coordinate_mismatch << ", "
        << std::chrono::duration<double>(written - start).count() << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        residual_run(residual_argument(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-spectator-kernel-residual: " << error.what() << '\n';
        return 2;
    }
}
