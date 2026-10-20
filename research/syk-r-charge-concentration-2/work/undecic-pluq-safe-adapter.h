// Bind the frozen undecic entry points to the validated unique PLUQ recursion.
// Include the installed declarations before the thin translation unit defines
// its local PLUQ token alias. Compiled FFLAS arithmetic is retained.
#ifndef UNDECIC_PLUQ_SAFE_ADAPTER_H
#define UNDECIC_PLUQ_SAFE_ADAPTER_H

#ifdef PLUQ
#error "The safe adapter must be included before any PLUQ token alias."
#endif

#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular-balanced.h>
#include <algorithm>
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <fcntl.h>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unistd.h>
#include <vector>

#ifndef FFLAS_COMPILED
#error "The safe adapter retains the installed compiled FFLAS arithmetic."
#endif
#ifndef FFPACK_COMPILED
#error "The safe adapter expects the recorded compiled FFPACK configuration."
#endif

#include "nonic-pluq-safe-st.inl"

namespace undecic_safe_pluq {
constexpr size_t basecase_threshold = 256;
constexpr const char* local_pluq_sha256 =
    "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31";
static_assert(nonic_safe_st::array_byte_cap == (uint64_t(3) << 30),
              "The frozen safe S/T temporary cap must remain 3 GiB.");

inline void write_trace(const char* path, size_t rows, size_t columns,
                        size_t leading_dimension, size_t rank) {
    const auto& counter = nonic_safe_st::statistics;
    std::ostringstream out;
    out << "{\"status\":\"unique_safe_pluq_completed\""
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_safe_st\""
        << ",\"adapter_function\":\"FFPACK::PLUQ_undecic_safe_st\""
        << ",\"local_pluq_sha256\":\"" << local_pluq_sha256 << '"'
        << ",\"prime\":251,\"entry_bytes\":4"
        << ",\"compiled_fflas\":true,\"compiled_ffpack\":true"
        << ",\"basecase_threshold\":" << basecase_threshold
        << ",\"rows\":" << rows << ",\"cols\":" << columns
        << ",\"leading_dimension\":" << leading_dimension << ",\"rank\":" << rank
        << ",\"counters\":{\"entered_calls\":" << counter.entered_calls
        << ",\"completed_calls\":" << counter.completed_calls
        << ",\"basecase_calls\":" << counter.basecase_calls
        << ",\"safe_s_calls\":" << counter.safe_s_calls
        << ",\"safe_t_calls\":" << counter.safe_t_calls
        << ",\"s_assigned_entries\":" << counter.s_assigned_entries
        << ",\"t_assigned_entries\":" << counter.t_assigned_entries
        << ",\"depth\":" << counter.depth
        << ",\"maximum_depth\":" << counter.maximum_depth << "}}\n";
    const std::string text = out.str();
    const int descriptor = ::open(path, O_WRONLY | O_CREAT | O_EXCL, 0644);
    if (descriptor < 0)
        throw std::runtime_error("cannot create a fresh safe-PLUQ trace");
    size_t written = 0;
    while (written < text.size()) {
        const ssize_t count = ::write(descriptor, text.data() + written, text.size() - written);
        if (count < 0 && errno == EINTR) continue;
        if (count <= 0) {
            ::close(descriptor);
            throw std::runtime_error("safe-PLUQ trace write failed");
        }
        written += size_t(count);
    }
    if (::close(descriptor))
        throw std::runtime_error("safe-PLUQ trace close failed");
}
} // namespace undecic_safe_pluq

namespace FFPACK {
template<class Field>
inline size_t PLUQ_undecic_safe_st(
    const Field& field, const FFLAS::FFLAS_DIAG diagonal,
    const size_t rows, const size_t columns,
    typename Field::Element_ptr matrix, const size_t leading_dimension,
    size_t* row_permutation, size_t* column_permutation) {
    if (sizeof(typename Field::Element) != 4 || field.characteristic() != 251
        || diagonal != FFLAS::FflasNonUnit)
        throw std::runtime_error("the undecic safe entry requires float32, prime 251 and unit L");
    if (!rows || !columns || leading_dimension < columns)
        throw std::runtime_error("the undecic safe entry requires positive valid dimensions");
    const char* trace_path = std::getenv("UNDECIC_SAFE_PLUQ_REPORT");
    if (!trace_path || !*trace_path)
        throw std::runtime_error("UNDECIC_SAFE_PLUQ_REPORT is required for the safe entry");
    if (nonic_safe_st::statistics.depth != 0)
        throw std::runtime_error("the undecic safe entry cannot be nested");
    nonic_safe_st::statistics = {};
    const size_t rank = _PLUQ_nonic_safe_st(
        field, diagonal, rows, columns, matrix, leading_dimension,
        row_permutation, column_permutation, undecic_safe_pluq::basecase_threshold);
    const auto& counter = nonic_safe_st::statistics;
    if (rank > std::min(rows, columns) || !counter.entered_calls
        || counter.completed_calls != counter.entered_calls || counter.depth != 0)
        throw std::runtime_error("the unique safe PLUQ recursion did not complete");
    undecic_safe_pluq::write_trace(trace_path, rows, columns, leading_dimension, rank);
    return rank;
}
} // namespace FFPACK

#endif
