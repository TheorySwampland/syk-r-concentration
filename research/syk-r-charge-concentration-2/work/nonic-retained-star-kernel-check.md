# Physical star kernel

The new [K24 adapter](nonic-retained-star-kernel-check.py) and [generic native checker](nonic-star-kernel-residual-engine.cpp) verify a saved kernel directly in the physical wall coordinates. They do not use a retained LU factor, solve, Schur factor or randomized test to decide whether a column is a physical kernel vector.

## Identity

For K24, W has dimension 14,712, U has dimension 25,653, and the physical alternating wall is

\[
A=\begin{pmatrix}0&B\\-B^\mathsf{T}&D\end{pmatrix},
\qquad
K=\begin{pmatrix}K_W\\K_U\end{pmatrix}.
\]

The saved file has shape 40,365 × 879 in the original W row-mask order followed by the original U column-mask order. The checker verifies all 35,480,835 entries of

\[
BK_U=0,\qquad -B^\mathsf{T}K_W+DK_U=0.
\]

It separately verifies all 772,641 entries of the coordinate submatrix K[R,:] = I₈₇₉. R is the complete ordered root field `kernel_coordinate_rows` of [the saved kernel metadata](nonic-mixed-second-order-24-kernel.json), not `schur_free_column_index`. Its indices must be distinct and in range. The physical coordinate order is not inferred from a later factorization.

If both checks pass, the 879 columns are linearly independent physical kernel vectors. Together with a separately certified physical wall-rank lower bound

\[
\operatorname{rank}A\ge 2(14712)+10062=39486=40365-879,
\]

this proves that they form the complete kernel. The adapter itself reports only annihilation and independence; it does not assert that the separate rank premise has passed.

The native checker also accepts a symmetric star, with lower-left block +Bᵀ. The supplied D must explicitly contain its complete sparse matrix. Duplicate entries are combined modulo 251 before symmetry is checked; an alternating D must also have zero diagonal.

## Arithmetic

The binary32 K input must contain finite integers of absolute value at most 2⁵³. Each is converted exactly to int64 and reduced modulo 251. The certificate records the observed range and noncanonical count. An unsupported encoding is an incomplete-check error rather than a nonzero mathematical residual.

The native checker forms a canonical uint16 copy of K and accumulates the complete physical residual in signed int64. It bounds accumulation by the actual maximum duplicate-combined physical row degree times 250² before multiplication. Every physical output entry is compared, and every nonzero residual is streamed with its physical row and kernel-column index. This checker uses neither FFLAS/FFPACK nor BLAS.

Expected hashes bind B, D, K and the ordered coordinate-row file. Mapped K is authenticated before and after use; the sparse inputs and coordinate bytes are authenticated as well. Fresh outputs use no-overwrite publication. A completed failed comparison exits zero and records failed verification fields, so the caller must inspect the report. An incomplete or malformed computation exits nonzero.

## Resource

The K24 preparation uses these planned allocations:

| Allocation | Bytes |
| --- | ---: |
| Mapped binary32 K | 141,923,340 |
| Canonical uint16 K | 70,961,670 |
| Complete int64 residual | 283,846,680 |
| B sparse-entry capacity | 20,220,612 |
| D sparse-entry capacity | 16,236,624 |
| Physical row degrees | 322,920 |
| Index allowance | 11,028,224 |
| Planned base | 544,540,070 |
| Base plus 1-GiB reserve | 1,618,281,894 |

The native process is limited to 300 seconds, periodically monitored below 8 GiB RSS, and bounded to 3 GiB per array. Compilation binds source, compiler, flags, resolved header closure, SDK stubs and runtime library provenance into its executable-cache key.

## Invocation

Preparation reads source and bounded JSON metadata, stats retained files, and builds the executable. It neither hashes large matrix files nor starts a numerical check.

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-kernel-check.py --case 24 --stage prepare
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-kernel-check.py --case 24 --stage run
```

The `run` stage writes the ordered coordinate-row file and fresh residual, native result and report. The success report status is `physical_star_kernel_verified`. It does not modify a ledger or certify a mixed coupling.
