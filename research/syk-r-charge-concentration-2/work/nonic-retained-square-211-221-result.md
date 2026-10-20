# Retained B211 and B221 result

The retained-factor checks pass for both physical square blocks over \(\mathbb F_{251}\). Each check covers every matrix entry and establishes exact full rank from the supplied factor and complete mathematical row and column permutations.

| Block | Literal character | Shape | Entries checked | Exact rank | Ordered determinant |
| --- | ---: | --- | ---: | ---: | ---: |
| [B211](nonic-retained-square-211-report.json) | 1097 | 19,562 × 19,562 | 382,671,844 | 19,562 | 148 |
| [B221](nonic-retained-square-221-report.json) | 1353 | 20,192 × 20,192 | 407,716,864 | 20,192 | 224 |

The [B211 native certificate](nonic-retained-square-211-residual.json) and [B221 native certificate](nonic-retained-square-221-residual.json) both record
\[
B[\mathrm{row\_order},\mathrm{column\_order}]=LU,
\]
with zero residual, bijective permutations, valid normalized factor entries, and every U diagonal entry nonzero. Unit lower-triangular L and nonsingular U therefore prove the displayed ranks. The determinant uses the supplied, unsorted mathematical row and column orders; it is not a determinant in sorted physical order.

The independent checker uses direct binary64 integer products followed by reduction modulo 251, without FFLAS or FFPACK. Its largest dot-product bound is \(20192\cdot250^2=1{,}262{,}000{,}000<2^{53}\). All **790,388,708** entries across the two blocks were checked. Both complete residual streams are empty. No new PLUQ was executed.

| Block | Wrapper elapsed time | Peak resident bytes | Peak resident GiB |
| --- | ---: | ---: | ---: |
| B211 | 80.03 s | 1,760,428,032 | 1.640 |
| B221 | 83.13 s | 1,865,285,632 | 1.737 |

The [B211 preparation manifest](nonic-retained-square-211-manifest.json) and [B221 preparation manifest](nonic-retained-square-221-manifest.json) bind the original sparse B, retained full factor, complete mathematical orders, unchanged C0 family, physical basis metadata, and compiler/cache provenance. Factor hashes were checked before and after comparison; original sparse inputs were authenticated on both CSR passes. Each parent-controlled execution stayed below the 300-second, 3-GiB single-array, and 8-GiB resident limits.

The new [shared adapter](nonic-retained-square-factor-check.py) preserves the historical inputs and certificates. These results restore the two invertible B roots for downstream use. Saved inverse actions, Schur constructions, projected forms, and mixed-orbit acceptance retain their own dependency gates. B201 was not rerun, and this note changes no ledger.
