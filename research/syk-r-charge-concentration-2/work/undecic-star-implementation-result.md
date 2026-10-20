# Undecic symmetric-star implementation result

**Current status.** The separately named [safe adapter and its micro fixture](undecic-safe-backend-result.md) are accepted. Native traces confirm the unique overlap-safe PLUQ entry in both rank stages; production independent certificate gates remain pending. The original implementation and computation record below is preserved, while the safe wrappers supersede its production entry points.

No \(q=11,n=35,p=12\) preparation, physical construction, or rank run was launched. A single type `050` pilot remains subject to the sole heavy-job launcher's selection after the current nonic stages, with full B/LU, physical kernel, Schur identity, and residual-rank checks required before acceptance. The [accepted plan](undecic-star-implementation-plan.md) and [exact resource record](undecic-star-resource-plan.json) retain the 3-GiB array, sampled 8-GiB process RSS, 300-second stage, and one-heavy-job limits; the pilot's disk guard must include any newly retained certification artifact.

## Backend

* [Preparation](undecic-star-prepare.py) enumerates one selected character pair by a 17/18-coordinate join, uses the safe coordinate table, and preserves all 23,320 literal coefficients plus source/star bases with hashes. It rejects stale census/resource hashes and existing output files.
* [Physical constructor](undecic-wall-stream.cpp) and [wrapper](undecic-wall-stream.py) use little-endian 64-bit support masks, including the parity-prefix shift by 32. They generate B, D, or a small explicit physical block. B/D require complement closure; D uses identical row and column bases.
* [Rank engine](undecic-wall-rank-engine.cpp) and [wrapper](undecic-wall-rank-engine.py) retain exact ordered PLUQ pivot minors and raw factors. The wrapper applies the new caps, samples RSS, preserves failures, and validates parent/source hashes and permutations before solving.
* [Symmetric Schur engine](undecic-wall-schur-engine.cpp) and [wrapper](undecic-wall-schur-engine.py) bind D to the same literal coefficient and U basis as B, verify symmetry, preserve the Schur diagonal, and output both the exact residual minor and its lifted physical minor with the factor \((-1)^m\).

All new executable caches use `/tmp`. The original nonic source files have the same SHA-256 values as the resource-plan snapshot.

## Physical fixture

The [fixture script](undecic-symmetric-fixture.py) ran once successfully. Its [result](undecic-symmetric-fixture/result.json) retains source hashes and every small artifact. The degree-three coefficient is the standard integral G2 form

\[
\varphi=e_{123}+e_{145}+e_{167}+e_{246}-e_{257}-e_{347}-e_{356},
\]

with displayed labels one based. All arithmetic used \(\mathbb F_{251}\). The fixture compares the native output against direct integer exterior signs and ordinary modular elimination on the same small matrix.

| Quantity | Actual result |
| --- | --- |
| Wall \(E^2\to E^5\) | \(21\times21\), rank 21, determinant 128 |
| Coordinate-star B | \(6\times15\), rank 6 |
| Ordered B pivot determinant | 1 |
| Saved factor column order | \(1,2,6,7,8,9,0,3,4,5,10,11,12,13,14\) |
| Symmetric residual | \(9\times9\), rank 9, determinant 128 |
| Nonzero residual diagonal count | 6 |
| Saved-factor relation | \(B_PX=B_R\), verified |
| Residual identity | \(S=K^{\mathsf T}DK\) with \(K=[-X;I]\), verified |
| Lifted ordered physical minor | Determinant agrees with direct modular elimination |

The six nonzero diagonal entries make this fixture sensitive to incorrectly reusing the alternating backend's diagonal clearing. Its nontrivial column order exercises factor permutation handling. The raw B pivot minor, saved solve, and lifted physical minor were all checked against literal physical entries.

The same script generated one \(2\times2\) actual principal block at \(n=35,q=3,p=16\), with coefficient support \(\{0,18,34\}\), coefficient value 7, one source support \(\{1,\ldots,15,33\}\), and its complementary sixteen-subset. The direct wedge calculation and native uint64 constructor both gave

\[
\begin{pmatrix}0&244\\244&0\end{pmatrix}
\quad\text{over }\mathbb F_{251}.
\]

This checks coefficient bit 34, source bits 32/33, and an exterior sign crossing the 32-bit boundary. No rank engine was run on that block.

The largest observed native peak among the G2 rank/solve/Schur stages was 7,405,568 bytes. These tiny measurements check operation, not the production peak estimate.

## Source preservation

The complete source hashes are in [the fixture result](undecic-symmetric-fixture/result.json). Their prefixes are:

| Source | SHA-256 prefix |
| --- | --- |
| `undecic-wall-rank-engine.cpp` | `f4aca808be1a2cee` |
| `undecic-wall-rank-engine.py` | `464049137cc9da1d` |
| `undecic-wall-schur-engine.cpp` | `351ea7606c446728` |
| `undecic-wall-schur-engine.py` | `40fc222bb482e61d` |
| `undecic-wall-stream.cpp` | `9cce88f493547af1` |
| `undecic-wall-stream.py` | `23d25b36994aa491` |
| `undecic-star-prepare.py` | `2519cad7ad4fb82a` |
| `undecic-symmetric-fixture.py` | `f7dcbf682ae4c40e` |

## Production handoff

The sole heavy-job launcher remains responsible for disk preflight and sequential execution. No bulk twelve-case run is authorized. After the separate outstanding nonic certificate concern is resolved, the first proposed pilot is type `050`. Preparation takes `--type 050 --output-prefix <prefix>`; its default seed is `202610200351211251`. Construction takes `--prepare-manifest <prefix-manifest.json>` and the corresponding literal input files.

For the proposed pilot, B has 14,220 rows and 27,365 columns. Supply the B construction's coefficient, row-basis, column-basis, and constructor hashes to the rank wrapper, retaining `--factor-output <factor.f32>`. A full-row result then permits `--solve-certificate <rank.json> --kernel-output <X.f32> --output <solve.json>`. The Schur wrapper requires `--solve-certificate <solve.json> --d-input <D.bin> --d-certificate <D.json> --matrix-output <S.f32> --output <schur.json>`.

A deficient B stops the direct path and retains the factor and exact pivot certificate. A timeout or budget stop likewise retains prior completed stages. The successful fixture establishes the implemented small contract; it does not prove a physical rank for the undecic family or resolve the separate nonic certificate concern.
