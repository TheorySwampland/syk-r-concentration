// Capture a completed symmetric Schur PLUQ without changing the closed adapter.
#ifndef UNDECIC_PLUQ_SCHUR_CAPTURE_ADAPTER_H
#define UNDECIC_PLUQ_SCHUR_CAPTURE_ADAPTER_H

#include "undecic-pluq-safe-adapter.h"
#include <CommonCrypto/CommonDigest.h>
#include <cmath>
#include <filesystem>
#include <iomanip>

namespace undecic_schur_capture {
inline std::string quote(const std::string& value) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32)
            out << "\\u" << std::hex << std::setw(4) << std::setfill('0')
                << unsigned(c) << std::dec;
        else out << c;
    }
    return out.str() + '"';
}

class FreshWriter {
    int descriptor_ = -1;
    CC_SHA256_CTX digest_;
    uint64_t bytes_ = 0;
public:
    explicit FreshWriter(const std::string& path) {
        descriptor_ = ::open(path.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0644);
        if (descriptor_ < 0)
            throw std::runtime_error("cannot create fresh Schur capture: " + path);
        CC_SHA256_Init(&digest_);
    }
    FreshWriter(const FreshWriter&) = delete;
    FreshWriter& operator=(const FreshWriter&) = delete;
    ~FreshWriter() {
        if (descriptor_ >= 0) ::close(descriptor_);
    }
    void write(const void* data, size_t count) {
        auto* cursor = static_cast<const unsigned char*>(data);
        while (count) {
            const size_t part = std::min(count, size_t(8) << 20);
            const ssize_t written = ::write(descriptor_, cursor, part);
            if (written < 0 && errno == EINTR) continue;
            if (written <= 0) throw std::runtime_error("Schur capture write failed");
            CC_SHA256_Update(&digest_, cursor, static_cast<CC_LONG>(written));
            bytes_ += uint64_t(written);
            cursor += written;
            count -= size_t(written);
        }
    }
    std::string finish() {
        if (::fsync(descriptor_)) throw std::runtime_error("Schur capture fsync failed");
        const int result = ::close(descriptor_);
        descriptor_ = -1;
        if (result) throw std::runtime_error("Schur capture close failed");
        unsigned char digest[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(digest, &digest_);
        std::ostringstream out;
        for (unsigned char byte : digest)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(byte);
        return out.str();
    }
    uint64_t bytes() const { return bytes_; }
};

inline void fresh_path(const std::string& path) {
    if (std::filesystem::exists(path) || std::filesystem::is_symlink(path))
        throw std::runtime_error("Schur capture path already exists: " + path);
}

struct CapturePath {
    std::string factor, row_lapack, column_lapack, row_order, column_order, report;
    explicit CapturePath(const char* prefix)
        : factor(std::string(prefix) + ".factor.f32"),
          row_lapack(std::string(prefix) + ".row-lapack.u32"),
          column_lapack(std::string(prefix) + ".column-lapack.u32"),
          row_order(std::string(prefix) + ".row-order.u32"),
          column_order(std::string(prefix) + ".column-order.u32"),
          report(std::string(prefix) + ".capture.json") {
        for (const auto& value : {factor, row_lapack, column_lapack,
                                  row_order, column_order, report})
            fresh_path(value);
    }
};

inline std::string save_order(const std::string& path,
                              const size_t* values, const size_t count) {
    FreshWriter writer(path);
    std::vector<unsigned char> buffer;
    buffer.reserve(count * 4);
    for (size_t i = 0; i < count; ++i) {
        if (values[i] >= count || values[i] > UINT32_MAX)
            throw std::runtime_error("invalid Schur permutation entry");
        for (unsigned shift = 0; shift != 32; shift += 8)
            buffer.push_back(static_cast<unsigned char>(values[i] >> shift));
    }
    writer.write(buffer.data(), buffer.size());
    const std::string hash = writer.finish();
    std::ostringstream out;
    out << "{\"path\":" << quote(path) << ",\"sha256\":" << quote(hash)
        << ",\"byte_count\":" << writer.bytes()
        << ",\"format\":\"uint32-le\",\"count\":" << count << ",\"index_base\":0}";
    return out.str();
}

inline void check_bijection(const std::vector<size_t>& order) {
    std::vector<unsigned char> seen(order.size(), 0);
    for (size_t value : order) {
        if (value >= order.size() || seen[value])
            throw std::runtime_error("decoded Schur order is not bijective");
        seen[value] = 1;
    }
}

template<class Field>
void save(const CapturePath& path, const size_t size, const size_t rank,
          typename Field::ConstElement_ptr matrix, const size_t* P, const size_t* Q) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("Schur factor capture requires little-endian storage");
    // Validate before creating a completion artifact. Raw and decoded orders
    // are both retained, with the same forward-swap convention as the rank code.
    for (size_t i = 0; i < size; ++i)
        if (P[i] >= size || Q[i] >= size)
            throw std::runtime_error("raw Schur LAPACK index is outside the matrix");
    std::vector<size_t> row(size), column(size);
    FFPACK::LAPACKPerm2MathPerm(row.data(), P, size);
    FFPACK::LAPACKPerm2MathPerm(column.data(), Q, size);
    check_bijection(row);
    check_bijection(column);
    for (size_t i = 0; i < size * size; ++i) {
        const double value = matrix[i];
        if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
            throw std::runtime_error("Schur factor contains a nonintegral or unbalanced entry");
    }
    FreshWriter factor(path.factor);
    factor.write(matrix, size * size * sizeof(typename Field::Element));
    const std::string factor_hash = factor.finish();
    const std::string rp = save_order(path.row_lapack, P, size);
    const std::string cp = save_order(path.column_lapack, Q, size);
    const std::string ro = save_order(path.row_order, row.data(), size);
    const std::string co = save_order(path.column_order, column.data(), size);
    std::ostringstream out;
    out << "{\"status\":\"complete_safe_schur_factor_capture\""
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_safe_st\""
        << ",\"adapter_function\":\"FFPACK::PLUQ_undecic_capture_safe_st\""
        << ",\"local_pluq_sha256\":" << quote(undecic_safe_pluq::local_pluq_sha256)
        << ",\"prime\":251,\"entry_bytes\":4,\"rows\":" << size << ",\"cols\":" << size
        << ",\"leading_dimension\":" << size << ",\"rank\":" << rank
        << ",\"permutation_convention\":\"factor position maps to original Schur free coordinate\""
        << ",\"factor\":{\"path\":" << quote(path.factor)
        << ",\"sha256\":" << quote(factor_hash) << ",\"byte_count\":" << factor.bytes()
        << ",\"format\":\"float32-le-row-major\",\"rows\":" << size << ",\"cols\":" << size
        << "},\"row_lapack\":" << rp << ",\"column_lapack\":" << cp
        << ",\"row_order\":" << ro << ",\"column_order\":" << co << "}\n";
    const std::string text = out.str();
    FreshWriter report(path.report);
    report.write(text.data(), text.size());
    report.finish();
}
} // namespace undecic_schur_capture

namespace FFPACK {
template<class Field>
inline size_t PLUQ_undecic_capture_safe_st(
    const Field& field, const FFLAS::FFLAS_DIAG diagonal,
    const size_t rows, const size_t columns,
    typename Field::Element_ptr matrix, const size_t leading_dimension,
    size_t* row_permutation, size_t* column_permutation) {
    if (rows != columns || !rows || rows > UINT32_MAX || leading_dimension != columns
        || sizeof(typename Field::Element) != 4
        || rows > nonic_safe_st::array_byte_cap / columns / sizeof(typename Field::Element))
        throw std::runtime_error("Schur capture requires a square float32 array within the 3-GiB cap");
    const char* prefix = std::getenv("UNDECIC_SAFE_SCHUR_CAPTURE_PREFIX");
    if (!prefix || !*prefix)
        throw std::runtime_error("UNDECIC_SAFE_SCHUR_CAPTURE_PREFIX is required");
    const undecic_schur_capture::CapturePath path(prefix);
    const size_t rank = PLUQ_undecic_safe_st(
        field, diagonal, rows, columns, matrix, leading_dimension,
        row_permutation, column_permutation);
    undecic_schur_capture::save<Field>(path, rows, rank, matrix,
                                      row_permutation, column_permutation);
    return rank;
}
} // namespace FFPACK

#endif
