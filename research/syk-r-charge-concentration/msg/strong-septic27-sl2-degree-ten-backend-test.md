# Septic degree-ten header test

Date: 2026-10-08. Author: Lacia. Status: **both adapted headers pass the bounded synthetic checks**. Only the two new headers, the synthetic harness, and this note were written. No old source, root-owned main program, aggregate result, physical coefficient, exterior basis, multiplication matrix, or rank was changed or evaluated. The Markdown style skill is applied.

## Frozen change

The new [backend](strong-septic27-sl2-degree-ten-backend.hpp) and [projector](strong-septic27-sl2-degree-ten-projector.hpp) were copied from the frozen quintic headers. A complete text comparison confirmed that their only changes are the stated identifier, constant, and explanatory-comment substitutions. In particular the FMA kernels, blocking, traversal, packing, worker behavior, projector recurrence, and allocation logic are unchanged.

| Source | SHA-256 |
| --- | --- |
| Original quintic backend | `c12a5f64f41e1330bbd3e4973edfec25e4f46e3c13b12eae2665a756f9311cea` |
| Original quintic projector | `59e4d3eeb71953bb1d16fd9c736b4cd04705307fd113b3aad06452571f5d1936` |
| New septic backend | `262e5608db217008c8c00b1664fbe0b9fe861817145449530022bfa50c6eb505` |
| New septic projector | `86bffe5c247eef5f5da29157affca9eb9467c00150dfc7033dde9ec1ed940f68` |
| [Synthetic harness](strong-septic27-sl2-degree-ten-backend-test.cpp) | `4f049bb61104f8125d6bcc29ec1ab4104710ff4da7ad38ca8fff77be7b0fedb3` |

The namespaces are `septic27_p10_backend` and `septic27_p10_projector`. Include guards use the `STRONG_SEPTIC27_SL2_DEGREE_TEN_` prefix. Backend configuration macros use `SEPTIC27_P10_BACKEND_`, including `SEPTIC27_P10_BACKEND_FORCE_PORTABLE`.

The backend limits are now `max_w=165821`, `max_n=4976`, and

$$
\texttt{max\_dot}=165821\cdot65520^2
=711848062598400<2^{50}<2^{53}.
$$

The projector accepts sparse coefficients through 26 and still permits at most ten entries per row. Its maximum unreduced gather sum is

$$
10\cdot26\cdot65520=17035200<2^{25}<2^{32}.
$$

Thus uint32 gather accumulation remains valid. `SmallRow` remains 52 bytes, batch size remains 16, and the generic maximum-spin parameter already accommodates 85. The backend retains four workers, a $4\times8$ kernel, $128\times128$ output blocks, 256-row contraction panels, 2,097,152 bytes of packing scratch, and four 256-byte tail tiles. These unchanged layouts preserve the corresponding static capacity terms in the [feasibility note](strong-septic27-sl2-degree-ten-feasibility.md).

The FMA proof is unchanged: canonical nonnegative residue products and every partial sum stay below the stated integer bound, so ordinary binary64 FMAs represent them exactly. The caller must still reduce the sparse image to canonical residues before the Gram contraction, obey the nonaliasing output contract, and retain ordinary full-binary64 arithmetic without fast-math. Removing unused uint32 banks in the root-owned main does not alter these header contracts.

## Synthetic coverage

The harness uses artificial arrays and abstract direct sums of $\mathfrak{sl}_2$ modules. Its input generators do not read or reproduce a physical coefficient or candidate seed.

For the Gram backend, it compares **every output entry** with an independently accumulated uint64 scalar dot. Cases include dimensions immediately below, at, and above microkernel and panel boundaries; odd tail dimensions; enough output blocks to exercise all workers; zero contraction length; zero output order; all-zero, maximum-residue, structured, and artificial pseudorandom inputs; and permitted input aliasing $H=F$. Narrow arrays of contraction length 165,821 test the enlarged exact-integer bound without allocating a physical bank. Input copies and output guards check mutation and padded-tail overwrites.

Contract tests reject negative values, negative zero, nonintegral values, an out-of-range residue, infinity, NaN, dimensions above the new limits, null nonempty arrays, overlapping input/output, and an incorrect rounding mode.

For the projector, the independent oracle on a direct sum retains exactly the summands of spin $j$ and kills all higher-spin summands. Weight-bank row orders are permuted, so the oracle also checks gather indexing. Six abstract modules, including repetitions, missing spins, zero spaces, and spin 13, are tested at every batch size from one through sixteen. Spin 13 exercises lowering coefficient 26. The checks include complete equality with the oracle, idempotence, annihilation of the lowering image, exact update counters, and inclusion of every owned workspace buffer in the reported bound.

A tiny spin-at-most-13 module is also extended by **zero** weight spaces up to the upper bound 85. Ten calls exercise that truncation and its endpoint denominator logic; this is not a physical spin-85 representation or exterior-basis test. A separate ten-entry coefficient-26 gather checks the exact sum 17,035,200, and invalid-input tests cover the new coefficient limit, shape errors, zero modular denominators, overflow checks, and a deliberately incorrect lowering map.

## Build and result

Both variants were built using clang 21.0.0 (`clang-2100.1.1.101`) on aarch64 with

```text
-std=c++20 -O3 -fno-fast-math -ffp-contract=off
-Wall -Wextra -Wconversion -Werror
```

The portable variant additionally defines `SEPTIC27_P10_BACKEND_FORCE_PORTABLE=1`. The report-only macro `SEPTIC27_P10_BACKEND_BUILD_FLAGS` records the respective flags. Both final builds exited zero with empty compiler diagnostics, and both final test executions exited zero with empty stderr. No physical executable was invoked.

| Check, per variant | Result |
| --- | ---: |
| Complete Gram cases | 24 |
| Gram entries checked against uint64 | 532,163 |
| Backend contract rejection cases | 19 |
| Abstract projector calls | 3,936 |
| Additional upper-bound-85 calls | 10 |
| Projector invalid-input cases | 16 |
| Maximum gather sum | 17,035,200 |
| `SmallRow` bytes | 52 |

The native backend reported `aarch64-neon-vfmaq-f64-4x8`; the forced portable backend reported `portable-std-fma-binary64-4x8`. Both produced the same uint64-output FNV-1a checksum, `b7dae83af2535ee3`.

The temporary build directory was `/tmp/septic27-header-test.X7XjjM`; source and complete test conditions are retained in the unit. Final binary and output-stream bindings are:

| Artifact | SHA-256 |
| --- | --- |
| Native synthetic executable | `507bf3742c117cce9965a8adc097e9fdc203e979bac90b80d37d493591394608` |
| Portable synthetic executable | `41449298f548d22ddcc1a0def5a0151dd4190eb221efe42e44c77b90e6bedee6` |
| Native final output stream | `000f80e9ac9216b4d698e0ac6f8cdad606f5cf31e01789efe88b5227f02a4f79` |
| Portable final output stream | `018df1143084679ec999e53381d5f50f3254b7563ea9736c2b5da2f476335c4a` |

These tests validate the bounded arithmetic and projector implementation changes. They do not validate the separately adapted physical main, prove candidate independence, certify any physical determinant, measure physical throughput, or establish degree-ten exactness.
