// Synthetic regression only: no Basis construction or physical entry-point call.
// The production translation unit is included unchanged except for renaming main.
#include <cerrno>
#include <cstdio>
#include <cstring>
#include <exception>
#include <fcntl.h>
#include <sys/param.h>
#include <sys/stat.h>
#include <unistd.h>

namespace close_probe {
using Function = int (*)(FILE*);
extern Function real_fclose;
extern bool armed;
extern char target[MAXPATHLEN];
extern unsigned injections;
extern int descriptor_close_result;
extern int real_result;
extern int real_errno;
extern int uncaught_at_close;
extern off_t bytes_before_close;
}
extern "C" bool p10_resolve_fclose();

#if defined(P10_SYNTHETIC_CLOSE_INTERPOSER)
namespace close_probe {
Function real_fclose = nullptr;
bool armed = false;
char target[MAXPATHLEN]{};
unsigned injections = 0;
int descriptor_close_result = -1;
int real_result = 0;
int real_errno = 0;
int uncaught_at_close = -1;
off_t bytes_before_close = -1;
}
extern "C" bool p10_resolve_fclose() {
    if (!close_probe::real_fclose)
        close_probe::real_fclose = &fclose;
    return close_probe::real_fclose != nullptr;
}

// Darwin symbol interposition in this synthetic executable only. The genuine
// fclose reference in this interposing image retains the original dyld binding.
// Disarm before closing the selected file's
// descriptor: the immediately following real fclose must then fail with EBADF.
// Other streams and every unarmed call are forwarded without modification.
extern "C" int p10_synthetic_fclose(FILE* stream) {
    if (!p10_resolve_fclose()) {
        errno = EIO;
        return EOF;
    }
    if (close_probe::armed) {
        const int descriptor = fileno(stream);
        char path[MAXPATHLEN]{};
        if (descriptor >= 0 && fcntl(descriptor, F_GETPATH, path) == 0
            && std::strcmp(path, close_probe::target) == 0) {
            close_probe::armed = false;
            ++close_probe::injections;
            close_probe::uncaught_at_close = std::uncaught_exceptions();
            struct stat info{};
            if (fstat(descriptor, &info) == 0) close_probe::bytes_before_close = info.st_size;
            close_probe::descriptor_close_result = ::close(descriptor);
            errno = 0;
            close_probe::real_result = close_probe::real_fclose(stream);
            close_probe::real_errno = errno;
            return close_probe::real_result;
        }
    }
    return close_probe::real_fclose(stream);
}
__attribute__((used)) static const struct {
    const void* replacement;
    const void* original;
} close_interposition __attribute__((section("__DATA,__interpose"))) = {
    reinterpret_cast<const void*>(&p10_synthetic_fclose),
    reinterpret_cast<const void*>(&fclose)
};

#else
#define main p10_physical_entrypoint_never_called
#include "strong-quintic25-sl2-degree-ten.cpp"
#undef main

namespace {
void check(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

std::string read_text(const fs::path& path) {
    std::ifstream input(path);
    check(bool(input), "Cannot read synthetic summary");
    return std::string(std::istreambuf_iterator<char>(input), {});
}

void arm_close(const fs::path& path) {
    const auto text = path.string();
    check(text.size() < sizeof(close_probe::target), "Synthetic path too long");
    std::memcpy(close_probe::target, text.c_str(), text.size() + 1);
    close_probe::armed = true;
}

void check_summary(const fs::path& directory) {
    const auto text = read_text(directory / "generator-certificate.json");
    check(text.find("\"status\":\"synthetic-no-physical-calculation\"") != std::string::npos,
          "Synthetic status absent");
    check(text.find("\"completed_blocks\":0") != std::string::npos,
          "Synthetic empty result count differs");
    check(text.find("\"basis_index_operator_allocated_bytes\":360") != std::string::npos,
          "Synthetic metadata value absent");
    check(text.size() >= 3 && text.substr(text.size() - 3) == "\n}\n",
          "Synthetic final JSON delimiter absent");
}
}

int main(int argc, char** argv) {
    try {
        check(argc == 2, "Expected one existing synthetic temporary directory");
        check(p10_resolve_fclose(), "Cannot locate genuine fclose");
        const fs::path root = fs::canonical(argv[1]);
        check(fs::is_directory(root), "Synthetic root is not a directory");

        std::vector<std::vector<u32>> mask;
        std::vector<p10_projector::Operator> up, down;
        check(basis_vector_metadata_bytes(mask, up, down) == 0, "Empty metadata counter differs");
        mask.reserve(3); up.reserve(5); down.reserve(7);
        const u64 reserved = mask.capacity() * sizeof(decltype(mask)::value_type)
                           + up.capacity() * sizeof(decltype(up)::value_type)
                           + down.capacity() * sizeof(decltype(down)::value_type);
        check(basis_vector_metadata_bytes(mask, up, down) == reserved,
              "Reserved-capacity metadata counter differs");
        check(mask.empty() && up.empty() && down.empty() && reserved > 0,
              "Reserved case must distinguish capacity from size");
        mask.resize(2); up.resize(3); down.resize(4);
        check(basis_vector_metadata_bytes(mask, up, down) == reserved,
              "Outer size change incorrectly changes reserved metadata count");
        for (const auto& row : mask) check(row.capacity() == 0, "Unexpected mask payload");
        for (const auto& op : up) check(op.capacity() == 0, "Unexpected raising payload");
        for (const auto& op : down) check(op.capacity() == 0, "Unexpected lowering payload");
        mask.clear(); up.clear(); down.clear();
        check(basis_vector_metadata_bytes(mask, up, down) == reserved,
              "Clear incorrectly removes retained metadata capacity");
        mask.reserve(11);
        const u64 grown = mask.capacity() * sizeof(decltype(mask)::value_type)
                        + up.capacity() * sizeof(decltype(up)::value_type)
                        + down.capacity() * sizeof(decltype(down)::value_type);
        check(grown > reserved && basis_vector_metadata_bytes(mask, up, down) == grown,
              "Actual grown metadata capacity omitted");
        decltype(mask)().swap(mask); decltype(up)().swap(up); decltype(down)().swap(down);
        check(basis_vector_metadata_bytes(mask, up, down) == 0, "Released metadata still counted");
        const u64 requested_physical_metadata = 76 * (sizeof(std::vector<u32>)
                                                   + 2 * sizeof(p10_projector::Operator));
        check(requested_physical_metadata == 5472, "Frozen requested metadata arithmetic differs");

        Progress progress;
        const std::vector<BlockResult> empty_results;
        const auto normal = root / "normal";
        check(fs::create_directory(normal), "Cannot create normal synthetic directory");
        write_final(normal, empty_results, progress, "synthetic-no-physical-calculation", "", 360, 0);
        check_summary(normal);
        bool refused_existing = false;
        try {
            write_final(normal, empty_results, progress, "synthetic-no-physical-calculation", "", 360, 0);
        } catch (const std::runtime_error&) {
            refused_existing = true;
        }
        check(refused_existing, "Existing synthetic summary was overwritten");
        check_summary(normal);

        // Negative control: destructor-only close swallows the same real EBADF.
        // This reproduces the old failure mechanism without editing production.
        const auto control = root / "destructor-control.json";
        bool destructor_threw = false;
        try {
            std::ofstream output(control);
            check(bool(output), "Cannot create destructor control");
            output.exceptions(std::ios::badbit | std::ios::failbit);
            output << "{\"synthetic\":true}\n";
            arm_close(control);
        } catch (const std::ios_base::failure&) {
            destructor_threw = true;
        }
        check(!destructor_threw && close_probe::injections == 1 && !close_probe::armed,
              "Destructor control did not swallow exactly one close failure");
        check(close_probe::descriptor_close_result == 0 && close_probe::real_result == EOF
              && close_probe::real_errno == EBADF && close_probe::uncaught_at_close == 0,
              "Destructor control did not produce genuine EBADF outside unwinding");

        const auto failing = root / "close-failure";
        check(fs::create_directory(failing), "Cannot create failing synthetic directory");
        arm_close(failing / "generator-certificate.json");
        bool checked_close_threw = false;
        try {
            write_final(failing, empty_results, progress, "synthetic-no-physical-calculation", "", 360, 0);
        } catch (const std::ios_base::failure&) {
            checked_close_threw = true;
        }
        check(checked_close_threw && close_probe::injections == 2 && !close_probe::armed,
              "Production write_final did not propagate exactly one close failure");
        check(close_probe::descriptor_close_result == 0 && close_probe::real_result == EOF
              && close_probe::real_errno == EBADF && close_probe::uncaught_at_close == 0,
              "Production close did not produce genuine EBADF outside unwinding");
        check(close_probe::bytes_before_close > 0, "No bytes were written before close injection");
        check_summary(failing); // Failed-close artifact is preserved, not removed.

        std::cout << "{\n  \"status\":\"pass\",\n  \"physical_entrypoint_called\":false,"
                  << "\n  \"Basis_constructed\":false,\n  \"physical_data_constructed\":false,"
                  << "\n  \"metadata_cases\":6,\n  \"reserved_metadata_bytes\":" << reserved
                  << ",\n  \"grown_metadata_bytes\":" << grown
                  << ",\n  \"frozen_requested_outer_metadata_bytes\":" << requested_physical_metadata
                  << ",\n  \"normal_summary_checked\":true,\n  \"existing_summary_refused\":true,"
                  << "\n  \"destructor_only_control_swallowed_failure\":true,"
                  << "\n  \"checked_close_propagated_ios_failure\":true,"
                  << "\n  \"close_injection_count\":" << close_probe::injections
                  << ",\n  \"production_injection_count\":1,\n  \"real_fclose_result\":" << close_probe::real_result
                  << ",\n  \"real_fclose_errno\":" << close_probe::real_errno
                  << ",\n  \"real_fclose_errno_name\":\"EBADF\","
                  << "\n  \"uncaught_exceptions_at_close\":" << close_probe::uncaught_at_close
                  << ",\n  \"production_bytes_before_close\":" << close_probe::bytes_before_close
                  << ",\n  \"failed_close_artifact_preserved\":true\n}\n";
        return 0;
    } catch (const std::exception& error) {
        close_probe::armed = false;
        std::cerr << "Synthetic regression failure: " << error.what()
                  << "; injections=" << close_probe::injections
                  << "; real_fclose_result=" << close_probe::real_result
                  << "; real_fclose_errno=" << close_probe::real_errno << '\n';
        return 1;
    }
}
#endif
