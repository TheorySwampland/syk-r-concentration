# Degree-ten source arithmetic review

Date: 2026-10-07. Status: **arithmetic and memory layout pass source review; final-certificate I/O has a blocking defect**.

This is a fresh source-only review of the author's frozen binary64 backend and C++ generator, with their projector storage interface, execution contract, mathematical plan, and saved build record. It is not the independent physical verifier. No generator, verifier, compiler, synthetic test, accepted certificate replay, or exterior construction was invoked. The only calculations were integer arithmetic on constants and array dimensions already present in the frozen source. The author files were not changed. The unit's full entry document, input README, pause checkpoint, and current result context were read; `AGENTS2.md` was not read.

## Finding

The positive binary64 contractions, their bounds, modular conversions, exact determinant elimination, buffer indexing, worker ownership, and normal exception cleanup are sound for the frozen Darwin arm64 build and the stated canonical inputs. The counted allocation and archive bounds agree with the source, subject to the explicitly excluded runtime and allocator overhead. This is a conditional implementation conclusion, not a physical rank result or execution authorization.

One defect prevents acceptance of the complete success/failure contract before a physical run:

* **Final certificate write failure can be reported as success.** `write_final` in [the generator](strong-quintic25-sl2-degree-ten.cpp), lines 546–581, opens an exception-enabled stream but never explicitly calls `flush()` or `close()`. Unlike the per-spin streams, its last buffered write and file close occur only during `std::ofstream` destruction. A destructor does not communicate that close failure to this caller. For example, creation can succeed while a later buffered write fails because storage is exhausted. The function can then return normally and `main` can return zero at line 615 with a truncated `generator-certificate.json`. The source-audit lead separately confirmed that the runner can index this truncated file and describe the zero exit as `generator_success`; it does not parse the certificate to close this gap. The correction should explicitly close the exception-enabled stream before returning. A close failure will then reach the existing outer exception handler and produce a nonzero exit. The frozen source and dependent bindings must be updated deliberately if this correction is adopted. No failure injection or execution is needed to establish this source defect.

There is also a small reporting defect that does not change a determinant or the planned memory bound:

* **The emitted basis allocation metric omits 5,472 bytes.** `Basis::storage_bytes` adds each mask bank, the dense index, the weight vector, and the operator row banks, but omits the heap arrays of `std::vector` objects owned by the three outer vectors `mask`, `up`, and `down`. Their requested metadata payload is `3 * 76 * 24 = 5472` bytes. With the ordinary requested capacities, the code emits 310,873,168 bytes, while the correctly stated contract total is 310,878,640 bytes. The field is used for reporting, not allocation or a memory gate. It should either include those outer capacities or be described as excluding them.

## Source identity

The following SHA-256 values were read from the current files, without invoking any executable. The backend, generator, projector, contract Markdown, and saved build record agree with the bindings in the contract JSON.

| File | SHA-256 |
| --- | --- |
| [Backend](strong-quintic25-sl2-degree-ten-backend.hpp) | `c12a5f64f41e1330bbd3e4973edfec25e4f46e3c13b12eae2665a756f9311cea` |
| [Generator](strong-quintic25-sl2-degree-ten.cpp) | `21199d5a909ff05e7bc41d453d903b1043f84814737d9431a02899b2afa5e8ac` |
| [Projector](strong-quintic25-sl2-degree-ten-projector.hpp) | `59e4d3eeb71953bb1d16fd9c736b4cd04705307fd113b3aad06452571f5d1936` |
| [Contract Markdown](strong-quintic25-sl2-degree-ten-execution-contract.md) | `8417c37854f67be433880d4f0dc4ec5a4b9ebbec0c41e5d29dc58baa1b7f5e22` |
| [Contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json) | `c1fc806d51e62f22a89f0fdea3f8f15f412e106d9eb8a56d0532daf97ee2d309` |
| [Plan Markdown](strong-quintic25-sl2-degree-ten-plan.md) | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| [Build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) | `77f01b934a49f88cc864031de8d0aabb26b0da33ebcfde0ff1cc7edf3e656246` |
| [Archive record](../work/strong-quintic25-sl2-degree-ten-build/archive-record.json) | `7337a800afcffc3effd53bf1c98ab53482dd3cc967e0bd2bb032ad7b7126987c` |

The build record binds Apple clang 21, Darwin arm64, C++20, `-O3 -fno-fast-math -ffp-contract=off -pthread`, and warning flags. It records binary digest `0ea338116115cb86b48c4e65083e7cc53a58592ce396dc45df35bf626452da25` and no generator invocation. The archive record reports that binary's move to temporary storage. This review did not restore, execute, or independently disassemble that binary, and does not turn the saved build report into a new observed build result.

## Arithmetic

There is no packaged BLAS call, BLAS link flag, hidden GEMM dispatch, or mixed-precision fallback in the reviewed physical path. The term “Gram” refers to the explicit backend in the reviewed header. The generator rejects non-Apple or non-AArch64 compilation, then requires the NEON backend and four workers at runtime. The header checks binary64 size, radix, precision, and IEC 559 semantics, rejects fast-math and finite-math-only compilation, and checks the rounding mode. The saved compiler flags prohibit reassociation assumptions from fast-math; explicit `vfmaq_f64` and the scalar `std::fma` tail remain fused. The source proof relies on ordinary correctly rounded full-binary64 FMA, exactly as specified by these operations. It does not rely on integrality or symmetry checks as a substitute for that proof.

Every input to the sparse action is an integer in `[0,65520]`: the projector result is checked before storage, conversion from `uint32` to double is exact, and each CSR coefficient is reduced to the same interval. Every sparse row has at most 273 entries. Consequently its product accumulator is a nonnegative integer bounded by

\[
273\cdot65520^2=1171953619200<2^{41}.
\]

Every product and every partial sum is exactly representable. `apply_kernel` initializes the whole output to positive zero and performs only additions of such products. Each completed entry is checked, converted to signed 64-bit integer within range, reduced by integer remainder, and written back to the double output as a canonical residue. Thus the Gram stage receives reduced `F`; it does not multiply by the large unreduced sparse image.

The Gram backend independently checks every entry of both input arrays, including rejection of NaN, infinity, fractions, out-of-range residues, and negative zero. It initializes all output entries to positive zero. Each lane follows the contracted rows in increasing order and accumulates at most 70,922 nonnegative products, including across the 256-row panels. Its exact bound is

\[
70922\cdot65520^2=304458954508800<2^{49}<2^{53}.
\]

The bound applies to every partial sum, not merely the final result. There are no subtractive intermediates, lane reductions, nontrivial scale factors, or unreduced coefficients. Extra microtile lanes multiply only zero padding; they cannot increase this bound. The subsequent signed 64-bit conversion and integer remainder are exact. All 32 accumulator lanes in the 4-by-8 NEON microkernel map to the intended pair of a packed `H` column and packed `F` column. The portable branch has the same formula, although it is not the physical implementation selected here.

The projector interface preserves the required canonical input invariant. Its gather rows have at most ten terms of coefficient at most 24; their `uint32` sum is at most 15,724,800. Scalar coefficient products and Horner additions explicitly promote to `uint64`, so their sum is also safe before reduction. This is an arithmetic/storage audit of that interface; the mathematical projector and seed compliance have separate source-review scope.

## Determinant

`determinant` performs ordinary exact forward elimination modulo the fixed prime. It selects the first available nonzero row pivot, records the ordered row transposition, negates the running determinant on a swap, multiplies by the unnormalized diagonal, and eliminates below it using a modular inverse. Swapping only columns at or after the current pivot is valid: every earlier entry in the active rows has already been set to zero. Thus the product of pivots with the recorded swap sign is the determinant of the archived matrix.

All modular products use `uint64`. The largest input product is `65520^2`, and `old + P - product` stays below `2P`. Each eliminated entry remains canonical. Pivot inversion rejects zero. The routine never uses a floating determinant or a numerical rank threshold.

If an entire active pivot column is zero, the remaining square trailing matrix is singular, so returning determinant zero is correct. The code records that column index and writes `rank_certified: null`; it does not confuse this early column with the full matrix rank. A nonzero result certifies the full retained Gram order. The main loop stops after the first zero block and creates no subsequent spin's candidate bank. Weighted rank accumulation includes only nonzero completed block determinants; the mathematical use of that sum remains contingent on the physical witness and rational-lift review.

## Buffer and worker

All shape products are bounded well within 64-bit `size_t` on the required platform. The dense mask index has `2^25` entries. Constructed masks stay below `2^25`, source row references are checked, and each physical degree-ten tuple gives at most ten raising or lowering neighbors, so the fixed ten-entry `SmallRow` arrays are not overrun. The maximum CSR entry count, 19,361,706, fits `uint32` row offsets. The row cap follows from the fixed complement/sum combinatorial bound, not an empirical sample. The after-construction cap checks are consistent with that proven bound; they are not a substitute for it on arbitrary malformed input.

Packing is also bounded: at most 128 columns rounded to a multiple of four or eight, times at most 256 rows, fits each 32,768-double workspace. Each packed group starts at `group * rows * width`. Full microtiles access only valid output rows and columns. A ragged tile copies only its valid rectangle to a private 32-double stack tile, computes there, and copies back only that rectangle. The zero padding is initialized on every panel. Input/output aliasing is rejected before output initialization, while aliasing the two read-only inputs is allowed.

The Gram workers own disjoint 128-row output tiles by the assignment `i0 = worker * 128` followed by steps of 512. Every logical output row is owned once. Packed workspaces and tail tiles are private to their worker; `H` and `F` are read-only. There is no dependence on worker scheduling. Allocation takes place before thread creation. If a launch fails, all already started workers are joined before the exception propagates. The worker body performs no allocation or exception-producing validation.

The sparse-action workers similarly own disjoint rows of `F` and `Fu`. The completion counter and stop flag are atomic. The shared exception pointer is written under a mutex and read only after joining; relaxed ordering of the cancellation hint does not introduce a race. Progress emission during this phase occurs only on worker zero, which is the caller thread, and final progress is emitted after all joins. Thread creation failure joins every started worker before stack objects are destroyed. A worker failure may allow already active work in the same block to finish, but it cannot advance to a later block.

Normal C++ stack unwinding releases the vectors and streams. No cleanup deletes retained files. The large `H`, `F`, double Gram, and CSR banks are explicitly freed before modular elimination. Per-spin masks, candidate banks, Gram archives, failure matrices, and block JSON records explicitly close their exception-enabled streams. The final summary's missing close is the exception to this otherwise adequate I/O handling, and is the blocking finding above.

## Allocation

Static arithmetic on all 76 source `WEIGHT` and `TARGET` entries reproduces the contract counts below; it does not enumerate any physical tuple or construct a matrix.

| Requested payload | Bytes |
| --- | ---: |
| All raw mask banks | 6,679,364 |
| Dense mask-to-index table | 134,217,728 |
| Both operator row banks | 169,975,468 |
| Outer vector metadata plus weight vector | 6,080 |
| Complete basis/index/operator payload | 310,878,640 |
| Peak projection phase, spin 13 | 836,782,804 |
| Peak active Gram-call phase, spin 13 | 3,270,450,660 |
| Peak full conversion phase, spin 13 | 3,285,909,608 |
| Complete planned binary archive | 10,306,269,172 |

For a block of dimensions `(w,n)`, the full conversion phase is

\[
\mathrm{basis}+24wn+12n^2+8\min(273w,w^2)+4(w+1).
\]

The four full banks account for `24wn`. The simultaneous double and uint32 Gram matrices account for `12n^2`; there is no full int64 conversion array. During the backend call the uint32 Gram matrix has not yet been allocated, so its phase instead has `8n^2` plus the 2,097,152-byte packing workspace. The packing arrays have been destroyed before uint32 Gram conversion begins. Adding both phases' scratch simultaneously would overcount the source's live storage.

The projection peak includes the whole retained `H` bank, archive-column scratch, the batch upward chain, both accumulators, chain vector metadata, scalar coefficients, and the permanent basis. Moving the input into the upward chain and moving the final accumulator into the result do not duplicate their element arrays. SHAKE output scratch belongs to the preceding input-generation phase and is gone before the chain allocation. At spin 13 the quoted 836,782,804-byte projection peak follows directly from these lifetimes.

These are requested element and vector-metadata payloads. C++ `reserve` guarantees sufficient capacity, not a general implementation-independent equality with the request, so they are not universal allocator upper bounds. The frozen libc++ layout and the contract's explicit exclusion of allocator slack, small coefficient vectors, stack objects, thread stacks, stream buffers, and runtime libraries matter. The source records actual relevant capacities and process peak RSS, with the 5,472-byte basis metric omission already identified. No current free-memory or runtime-duration claim follows from these counts.

## Decision

The author arithmetic, determinant, and memory/threading implementation passes this source-only review at the hashes above. The complete execution success/failure contract does not pass until the final summary close is made observable. The small basis metric discrepancy should be corrected or disclosed at the same time. After any edit, the corrected source, build, and reviewed contract identities must be frozen again before a separately authorized physical invocation. No physical determinant, seed realization, independent witness reconstruction, strong25 statement, or new concentration dimension is certified by this report.
