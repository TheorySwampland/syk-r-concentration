# Degree-ten implementation contract

Status: **UNEXECUTED READY, REVISION1**. The four corrections identified in the [whole source review](strong-quintic25-sl2-degree-ten-source-review.md), focused synthetic checks, and the single authorized build-only rebuild are complete. No physical degree-ten tuple, vector, projector, matrix, or rank calculation has been performed. A physical run still requires separate explicit authorization after review of the final revised source and contract. The [revision history](strong-quintic25-sl2-degree-ten-revision-history.json) preserves the original source, contract, build, and archived executable identities.

This contract implements the unchanged [frozen proposal](strong-quintic25-sl2-degree-ten-plan.md) and [declarative plan](strong-quintic25-sl2-degree-ten-plan.json). The [contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json) binds every source, accepted input, validation report, compiler command, and compiled binary.

## Fixed calculation

The coefficient is the accepted rational all-ones invariant quintic on Sym24, prime65521. Exactly n_j fixed dense SHAKE256 vectors use the original seed/byte recipe. Candidate projection uses the stated rational extremal projector, now evaluated in batches of at most16. This groups independent columns without changing them. Active spins run in descending order75,73,...,0; spin74 has no quotient block but its raw weight space remains in the operator cache. No coefficient/seed/prime retry, additional candidate, other degree, or alternative method is implemented.

The generator recursively visits increasing ten-tuples in lexicographic order, appends them to their raw weight banks, and checks every bank against the frozen dimensions. It builds a dense25-bit mask-to-local-row table and both exact raising/lowering gather operators. Adjacent noncolliding replacements have positive exterior sign. Raising from index i to i−1 has coefficient i; the reverse lowering coefficient is25−i.

The exact projector core accumulates E/F rows in uint32 with bound15,724,800, uses uint64 for projector scalar combinations, and checks every EH residue. Its sparse update counter includes that final EH check; the combined count bound is696,680,392,850. The chain and both accumulator buffers are freed before full-bank Gram assembly.

The physical kernel uses the unique complementary quintic coefficient. For disjoint S,I, the top sorting parity inv(S,I)+(75−j) and Weyl parity j+1 reduce to inv(S,I). Sorted/coalesced CSR rows are checked against the273-entry bound and every transpose coefficient is compared. Accepted degree-five incoming ranks and C²=0 provide the exact boundary inclusion; no old image or rank is replayed.

## Arithmetic backend

The physical binary requires Darwin arm64 and the explicit NEON backend; portable std::fma is a synthetic comparison only. Compilation uses Apple clang21 with -O3, -std=c++20, -Wall, -Wextra, -Wpedantic, -Werror, -fno-fast-math, -ffp-contract=off, and -pthread. The runtime requires round-to-nearest.

Sparse F=MH uses full-binary64 NEON FMA on canonical residues, then exact int64 conversion and integer remainder; F is reduced before the Gram contraction. Gram HᵀF uses4×8 output microtiles,128×128 cache tiles,256-row packing panels, and four workers owning disjoint128-row output tiles. Packing adds only positive zero. All accumulator operations are direct positive binary64 FMA sums, bounded by70922·65520²=304458954508800<2^49. There is no packaged BLAS, reduced precision, subtraction-based matrix multiplication, or floating determinant. The backend's four packing workspaces total2,097,152bytes.

All logical Gram entries are computed. Microtile padding adds11,800,757,241 zero-product multiply-accumulates to the frozen logical4,579,760,435,623 count, giving4,591,561,192,864 implemented lane operations. This padding does not change a coefficient or exactness bound.

After canonical conversion, the generator checks every Gram transpose entry and archives the entire upper triangle before exact modular elimination. Determinant pivot_rows[k] records the ordered transposition(k,pivot_rows[k]); these records reconstruct the row permutation. A first zero pivot column records determinant0 and that column index, not a claimed matrix rank. A nonzero determinant certifies rank n_j. Both sparse-worker and backend thread-launch failures join started workers before propagating the error.

## Storage and artifact

The chosen variant retains full uint32 H,F and full binary64 H,F banks. It converts Gram values one at a time to int64, so it does not allocate a full int64 Gram copy. Large banks are released before determinant elimination.

| Requested array payload | Bytes |
| --- | ---: |
| All raw mask banks | 6,679,364 |
| Dense mask-to-index table | 134,217,728 |
| Both gather caches:3,268,759 rows,52bytes each | 169,975,468 |
| Inner vector metadata and weight vector | 6,080 |
| Total basis/index/operator payload | 310,878,640 |
| Maximum batch16 upward chain | 106,869,824 |
| Two maximum batch16 accumulator arrays | 9,078,016 |
| Maximum archive-column scratch | 283,688 |
| Maximum SHAKE output scratch | 141,844 |
| Four backend packing buffers | 2,097,152 |
| Peak full-bank/Gram/CSR/basis array payload | 3,285,909,608 |
| Peak projection-phase array payload | 836,782,804 |

The two phase peaks occur at spin13. Chain metadata and coefficients are included in the projection-phase figure. The global chain maximum occurs at spin0 and is not added again to the full-bank phase. The runtime allocation counter includes the capacities of the three outer vector arrays, whose requested metadata payload is5,472bytes. Small coefficient vectors, fixed stack objects, thread stacks, stream buffers, allocator overhead, and runtime libraries are additional; actual vector capacities and peak resident memory are recorded during any future run. The figures are allocation counts, not an observed memory measurement. Installed RAM is the previously reported24GiB; no artificial1GB cap or Owner compute budget is assumed.

Each spin retains its lexicographic masks, complete column-major uint32 H, row-ordered upper-triangular uint32 Gram, exact determinant pivots, and JSON record. Binary encoding is little-endian. The complete planned binary archives total10,306,269,172bytes before JSON/log overhead. A nonsymmetric failed Gram additionally preserves its full matrix for diagnosis. Earlier completed files and partial failed-block files are never deleted or overwritten automatically.

A reviewer may verify every retained EH equation and lift canonical integer H by the rational projector, then reconstruct every physical Gram entry and determinant. This proves witness validity without repeating the full original projection chain. Compliance with the fixed dense seed remains a separate complete source/provenance-review question; EH alone does not prove that compliance.

## Runner boundary

The runner defaults to --build-only. That mode hashes accepted input bytes and compiles; it does not parse C or invoke the generator. The original completed build is preserved in the revision history. The revised build has status built_without_generator_invocation in its retained build record, and its executable has never been invoked.

Future execution is a distinct --execute-fixed-recipe mode requiring --reviewed-contract-sha256 equal to the reviewed JSON contract digest. That flag is an execution guard, not authorization by itself. The runner verifies all source/input/plan/binary/build bindings, Darwin arm64, and the accepted C coefficient hash. It refuses any existing canonical artifact directory, run record, or run log. It has no output override, resume, automatic rebuild, or retry. Preflight rejection occurs before the fixed run paths are claimed; that rejection is reported to the caller without creating a canonical run record or consuming the physical-run namespace. After the run is claimed, nonblocking output capture emits a heartbeat every20seconds, and the runner attempts to preserve the log, subprocess outcome, and artifact index on success, runtime error, or interruption. Preservation remains subject to successful I/O. During launch and output monitoring, a deferred SIGTERM handler ensures the child handle is owned before cleanup, then terminates and reaps the separately-sessioned generator. The actual generator creates threads and no descendant processes; general descendant supervision is outside this contract.

The generator explicitly checks the final close of generator-certificate.json. Before recording generator_success, the runner validates the complete75-block metadata, exact prescribed file coverage and binary lengths, nonzero determinant and pivot records, dimension and operation totals, and required check flags against the bound plan and contract. The zero-determinant exit is separately checked as a completed descending prefix; malformed or incomplete output cannot become generator_success. These are structural checks and read no physical binary entries. The runner writes certificate-index.json only after exit, hashing every artifact file. Successful numerical output would still require full independent reconstruction and whole-source review before a mathematical acceptance. A later success would prove H_C10=0 and hence existential strong25 by the full coefficient-space open intersection already specified in the plan; it would not silently establish H_C6 through H_C9 for this fixed C.

## Completed validation and handoff

* The original build is preserved in the revision history. The corrected generator compiled once with all stated warnings treated as errors; its executable was not invoked.
* The revised runner passed AST syntax validation. Focused runner tests use only artificial metadata and temporary fake child processes; they do not call the physical execution entry point.
* The NEON, portable, and ASan/UBSan backend builds passed24 artificial cases,532,163 complete integer-reference entries,19 rejected-contract cases, all four workers, ragged boundaries, and maximum-length70922 residue dots. Assembly inspection found ordinary fmla.2d operations.
* SHAKE256 passed219 byte comparisons per optimized/sanitized build against hashlib, including empty/abc known answers and5000-byte cases. No physical seed was used.
* The projector passed1,920 abstract-module checks per optimized/sanitized build and16 malformed-input checks, with spins0 through6 and batches1 through16. No exterior data was used.

* The [focused C++ revision check](strong-quintic25-sl2-degree-ten-revision-synthetic.json) passed six metadata-capacity cases and a genuine final-close EBADF failure. The destructor-only negative control swallowed that failure; the corrected explicit close propagated it and retained the output. The report discloses the earlier unsuccessful harness configurations. No physical entry point or Basis construction was called.
* The [focused runner check](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.json) passed53 artificial structural cases and two live fake-process SIGTERM cases, including a signal before Popen returned the child handle. Both cases proved direct-child reaping and preservation of the log and partial artifact. No outer cleanup was needed. The fixture dimensions and binary contents were tiny placeholders.

The original backend, SHAKE, and projector checks remain frozen and were not repeated for this revision. Pending work is the bounded changed-routine and refreshed-contract review of this unexecuted package. The sole physical run and its independent certificate review remain separate future steps requiring explicit authorization. No physical rank result or strong25 theorem is claimed by this implementation batch.

Preserve [the build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) in Git, SHA-256 `dfc7d5fe7612e47dd7a7e081782c2c0d4ed244486d96cafa8bf454f35f853bcd`. The executable is disposable and rebuildable with the frozen --build-only mode; root may move it to system temporary storage. It has not been moved by this implementation agent. A rebuild changes the build-record timestamp/hash and may change the binary digest, so refresh and freeze the contract bindings and obtain root source/contract approval before any future physical run. Execution mode never rebuilds automatically. Archival is neither source-implementation approval nor physical authorization; both remain pending.
