# Independent septic arithmetic review

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/septic_critical_arithmetic`. Status: **source audit and bounded synthetic validation pass**. This report covers the independent arithmetic header only. It supplies no physical coefficient, degree-ten rank, or execution authorization. Fresh complete preflight remains separate.

The unit entry and input README were read in full. `AGENTS2.md` was not read. The contributor and its independent source reviewer did not read or import the new author septic main program, backend, projector, runner, or backend test. No old physical certificate was rerun. The allowed mathematical input was the new septic plan and character feasibility; the accepted independent quintic arithmetic header, independent plan, readiness report, and relevant existing arithmetic review supplied implementation context.

## Source identity

| Artifact | SHA-256 |
| --- | --- |
| [Independent arithmetic header](strong-septic27-sl2-degree-ten-independent-arithmetic.hpp) | `e0decaee0aed5f7080ee17b0fa1a87fc7d35d469b12483048640cb56b6e1ebd2` |
| [Synthetic C++ source](strong-septic27-sl2-degree-ten-independent-arithmetic-test.cpp) | `f84a0933f159085d62bca32af635972985a5631c3537599e7590a58755af460a` |
| [Synthetic build harness](strong-septic27-sl2-degree-ten-independent-arithmetic-test.py) | `9be37525c9b76e99ae45d9cd3bb25a4d892fc95724dc5841a7056920cef2fe05` |
| [Complete synthetic log](strong-septic27-sl2-degree-ten-independent-arithmetic-test.log) | `516367aface5197f837dd8851ef40bceb767726a4b18d7a2de1c12be46ecdd21` |
| [Machine-readable build and test record](strong-septic27-sl2-degree-ten-independent-arithmetic-test.json) | `55e13e3e6d86a5cf9fd04f1578b81443ff6d2eb9d11e4ebf069a33aa4ad0744f` |
| [Accepted independent quintic header](strong-quintic25-sl2-degree-ten-audit-arithmetic.hpp) | `1248ed4ce29162e98bff5c54ae89c8fd0a6febf34c45c1e1b4e291930e004024` |
| [Septic mathematical plan](strong-septic27-sl2-degree-ten-plan.md) | `6fb2429488b2ccd7b086b76d50b7504609af12b5f34a6b4096b0c5b884513585` |
| [Septic character feasibility](strong-septic27-sl2-degree-ten-feasibility.md) | `404f6e247fa0644da32d2a4397c6517bc90708aac37808a32526d4a0dc348964` |

The new header retains the public `p10audit::P`, `DetResult`, `determinant`, and `gram` interface. The exact determinant implementation is unchanged. The changes from the accepted independent header are a distinct inclusion guard; the septic full-dot bound and its exact-value assertion; explicit rejection of finite-math-only compilation and signed-zero Gram input; and the separately requested four-worker Gram scheduling. The tile shape, panel length, canonical conversion, integer modular reduction, and per-entry FMA order are unchanged. No existing accepted file was edited.

## Arithmetic contract

The fixed prime is 65521 and every input to `gram` must be an exactly represented integer in `[0,65520]`, with positive zero. The header checks the entire two input arrays, rejecting NaN, infinity, fractions, negative numbers, negative zero, and out-of-range values before writing the output. Shape multiplication is checked against `size_t` overflow. Nonempty inputs must have nonnull pointers. The caller supplies complete valid column-major input arrays and a separate output vector whose storage does not overlap those inputs; the input lifetimes extend through the call.

The compile-time checks require IEC 559 semantics, radix two, 53 significand bits, and maximum exponent 1024. Compilation with `__FAST_MATH__` or positive `__FINITE_MATH_ONLY__` is rejected. The calling thread and every arithmetic worker require `FE_TONEAREST`. The tested strict build uses `-fno-fast-math -ffp-contract=off`; explicit `vfmaq_f64` and `std::fma` remain ordinary full-binary64 fused operations. There is no BLAS dispatch or mixed-precision implementation.

The exact bounds are

$$
(p-1)^2=4292870400<2^{32},
$$

$$
4096(p-1)^2=17583597158400<2^{44},
$$

$$
165821(p-1)^2=711848062598400<2^{50}<2^{53}.
$$

Each output entry is processed in increasing panels of at most 4096 contracted coordinates. Within a panel, the two SIMD lanes accumulate the even and odd coordinates separately, starting from positive zero. Each lane is a nonnegative integer sum bounded by the complete panel sum. The horizontal addition is bounded by that same sum, and an odd final coordinate is added with an explicit scalar FMA. Every product and intermediate sum is an exactly represented integer. `panel_residue` checks the bound and exact integer round trip, converts to uint64, and reduces by integer remainder. Adding two canonical modular residues produces at most 131040, safely uint32. Thus the proof applies to every complete Gram entry and does not infer exactness from observed agreement or symmetry.

The source intentionally preserves the general panel-based API rather than adding a runtime `w <= 165821` restriction. The planned physical bound is stronger than required by the panel proof. Likewise the arithmetic header does not impose the application-specific `n <= 4976`; the physical caller and overall preflight remain responsible for the prescribed shapes.

## Integer image boundary

Sparse image construction belongs to the independent caller, not this arithmetic header. Its required input contract is canonical uint32 coefficients and bank entries with at most 1768 nonzero terms per row. The entire unreduced integer row dot is bounded by

$$
1768(p-1)^2=7589794867200<2^{43}<2^{64}.
$$

Consequently a uint64 product-and-sum loop followed by integer remainder is exact. Its reduced output converts exactly to the binary64 input format required by `gram`. The synthetic suite validates this maximal sum as an integer calculation; it does not build or validate any physical sparse matrix. The eventual caller's support enumeration, canonical checks, row-count enforcement, storage, and complete sparse multiplication require their own source review.

## Determinant

The unchanged `determinant` routine first validates the square shape and every canonical uint32 entry. It performs exact forward elimination over the fixed prime, selecting the first nonzero row at or below each pivot. A complete row exchange flips the accumulated determinant sign; the routine multiplies by each unnormalized pivot and eliminates below with a Fermat modular inverse. It records the selected row, raw pivot, and actual number of trailing scalar updates. A zero active pivot column returns singularity with only the successful pivot prefix; it makes no claim that the prefix length is a matrix rank.

Each modular product is promoted to uint64 before multiplication and has bound `(p-1)^2`. Modular subtraction stays in `[0,p-1]`, with the intermediate addition below `2p`. At maximal planned order 4976, the square has 24,760,576 entries, and the maximum trailing-update count is

$$
\sum_{r=0}^{4975}r^2=41057162600<2^{64}.
$$

The implementation also checks the update counter before each increment. The matrix is passed by value, so elimination has a private complete copy. No floating determinant, tolerance, numerical rank threshold, or supplied pivot sequence is used.

## Worker and storage

For positive dimensions, the number of workers is `min(4,ceil(n/4))`. Worker `r` owns tile starts `i0 = 4r + 4*workers*k`. These are exactly the residue classes of output tile-group indices, so every output row has one owner. The last tile uses its actual height and width. A worker processes all panels in increasing order for its owned rows; each individual output entry follows the same two-lane FMA and modular-addition order as the accepted serial source. Different workers neither share accumulators nor update the same `B` element.

Both inputs are read-only. `B` is fully allocated and initialized before thread creation. There are at most three `std::thread` objects; the caller executes worker zero. The workers use small stack arrays, with no full input, image, or Gram copies added by the scheduling change. Normal output storage is `4*n*n` bytes. At the maximal planned order that is 99,042,304 bytes, apart from the caller-owned input banks, determinant copy, allocator overhead, and thread stacks.

A worker checks its own rounding mode inside a `try` block and captures any exception into its dedicated `exception_ptr` slot. Only that worker writes the slot. The caller reads the slots after joining all started threads, then rethrows the first stored failure. If a thread constructor throws, the caller first joins every previously started thread and then rethrows. The captured arrays, output vector, and exception slots therefore remain alive until all workers have stopped. There is no scheduling-dependent arithmetic order, and no failure is reported as a successful Gram result. A worker failure permits other already started workers to finish their assigned work before propagation.

The independent reviewer `/root/principal_resolution_mechanism/septic_critical_arithmetic/review_arithmetic` read the complete frozen header and synthetic C++ source at the hashes above, checked the exact difference from the accepted header, independently recomputed the bounds, and found no blocking arithmetic, indexing, or thread-lifetime issue. That review did not inspect author code or execute physical data.

## Synthetic validation

The retained harness was invoked with

```sh
uv run python research/syk-r-charge-concentration/msg/strong-septic27-sl2-degree-ten-independent-arithmetic-test.py
```

The build directory is [the retained synthetic build](../work/strong-septic27-sl2-degree-ten-independent-arithmetic-test-v2/). The JSON record contains every compiler/executable command, exit status, captured output, elapsed time, and binary/assembly SHA-256. The build is Apple clang 21.0.0 on Darwin arm64, C++20, `-O3 -fno-fast-math -ffp-contract=off -pthread -Wall -Wextra -Werror`. The scalar build additionally uses `-U__aarch64__` to exercise the portable branch. The sanitizer build uses `-O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer` with the same strict arithmetic flags.

All three builds passed the same **75 full-Gram cases, 102 determinant cases, nine injected launch failures, and 1301 assertions**. No sanitizer diagnostic was emitted. The cases include:

* A literal nonsymmetric two-by-two output verifies column-major input and complete row-major output orientation.
* Patterned synthetic constants use `w` in `{0,1,2,3,4095,4096,4097,8192,8193}` and `n` in `{0,1,3,4,5,7,17,25}`, covering empty shapes, full and partial tiles, all worker boundaries, repeated worker tile groups, even/odd lanes, and panel tails. Every complete result is compared with an independent uint64 full-dot oracle.
* One-column all-65520 arrays of lengths 4096 and 165821 check maximal positive panel and full-dot values without constructing a physical bank. The latter result is 34779 modulo 65521.
* Exact determinant checks include empty, singular, row-swap, nonzero elimination, first-zero-column, pivot-row, raw-pivot, and trailing-count cases. Deterministic matrices of orders one through six are compared with an independent integer modular Leibniz expansion; deliberately repeated rows include singular cases.
* Invalid inputs exercise every canonical-input rejection, null input, shape/product overflow, nonintegral and out-of-bound panel sums, and a non-nearest rounding mode.
* A test-only global allocation override injects `std::bad_alloc` in the calling thread after output capacity is reserved. Budgets zero through fifteen sweep launch-time allocations; nine cases throw and the remaining cases complete. Every injected case is followed by a complete successful Gram call. This exercises cleanup after partial thread launch without adding fault hooks to the production header; the sanitizer run checks the same paths.

The separately compiled native assembly contains ordinary binary64 `fmla.2d` and scalar `fmadd d...` instructions. Compiling with `-ffast-math` and, separately, `-ffinite-math-only` failed at the header's explicit guard as required.

The first harness run passed all native/scalar/sanitizer arithmetic cases, then its assembly recognizer rejected Apple's `fmla.2d` spelling because it expected the GNU spelling. The first harness, log, and report are preserved in [the first build directory](../work/strong-septic27-sl2-degree-ten-independent-arithmetic-test/). Only the harness recognizer was corrected; the header and C++ synthetic source were unchanged. The complete corrected harness then passed, including both forbidden-mode compile checks. The earlier harness failure was not an arithmetic failure.

No physical coefficient or exterior object was read, generated, projected, reconstructed, or ranked during this work. The bound and synthetic checks certify this arithmetic implementation under its stated input contract. They do not certify the independent physical caller, a prescribed bank, any critical determinant, or the final septic theorem.
