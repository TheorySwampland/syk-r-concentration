# Mixed second-order result for literal character 1346

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((1O,b=2)\), of weight \(108\), has generically \(H^{11}=0\). The [production certificate](nonic-mixed-second-order-1346-coupling.json) establishes
\[
H_2\in\mathbb F_{251}^{1128\times1128},\qquad
\operatorname{rank}H_2=1128,
\]
with ordered full-minor determinant **\(208\pmod{251}\)**. Its complete pivot index lists and upper diagonal are retained. The merged wall has full generic rank \(82428\), zero incoming dimension, and weighted cohomology upper bound \(108\cdot0=0\). This closes this orbit's bound, pending independent review.

## Coefficient

The [preparation manifest](nonic-mixed-second-order-1346-manifest.json) pairs literal characters \(1346\) and \(329\) using the charge-\(1035\) perturbation \(\gamma_{1035}\). It is the exact signed inverse transport of the existing charge-\(1033\) pilot perturbation, seed `202610201033452442`, under the recorded forward operation \((U,I)\) followed by exchange of the two full seven-coordinate regions.

All \(8544\) nonzero terms among \(8568\) allowed supports are transported without resampling; \(2618\) monomial signs are negative, the top orientation sign is \(-1\), and the signed round trip is exact. The literal probe keeps the original \(C_0\), seed `202610213111485251`, unchanged. The forward map sends this witness to the transported old coefficient plus the original \(\gamma_{1033}\), within the same mixed family. The orientation sign preserves rank.

## Physical rank

The new [literal χ1346 rank certificate](nonic-mixed-chi1346-rank.json) gives
\[
B_{1346}\in\mathbb F_{251}^{18932\times18932},\qquad
\operatorname{rank}B_{1346}=18368,
\]
with ordered pivot-minor determinant \(112\pmod{251}\). This is an actual calculation on the literal χ1346 basis and fixed \(C_0\), independent of the historical canonical χ1345 certificate. Its two isotropic spectator halves give
\[
A_{1346}=\begin{pmatrix}0&B_{1346}\\-B_{1346}^T&0\end{pmatrix},\qquad
\dim A_{1346}=37864,\quad
\operatorname{rank}A_{1346}=36736,\quad
\dim\ker A_{1346}=1128.
\]

The [kernel recovery](nonic-mixed-second-order-1346-kernel.json) streams the already retained full PLUQ array and performs only the two triangular solves
\[
X=U_{11}^{-1}U_{12},\qquad Y=L_{11}^{-T}L_{21}^{T}.
\]
It restores the left and right kernels to the original physical W-then-U basis, with ascending free-coordinate order and identity coordinate rows. The resulting \(K\) has shape \(37864\times1128\). No rank elimination is repeated during kernel recovery; the original full factor remains unchanged, and the leading \(18368\times18368\) factor plus positive X and Y are retained.

The invertible partner is the historical literal χ329 wall, old type `220`. Its [B certificate](nonic-finite-star-rank.json), [X solve](nonic-finite-star-solve.json), and [Schur certificate](nonic-finite-star-schur-rank.json) already establish
\[
\operatorname{rank}B_{329}=15808,\qquad
\dim S_{329}=\operatorname{rank}S_{329}=12948,\qquad
\operatorname{rank}A_{329}=2(15808)+12948=44564.
\]
The projected solve reuses the saved B factor, X, sparse F, and S. Its required S factor was materialized once and retained, with determinant \(75\pmod{251}\), agreeing with the closed Schur certificate. The closed historical rank records remain unchanged.

## Rank implication

The [literal cross construction](nonic-mixed-second-order-1346-cross.json) supplies
\[
G_{ij}=\operatorname{top}(e_i\wedge\gamma_{1035}\wedge e_j),
\qquad G\in\mathbb F_{251}^{37864\times44564}.
\]
For the wall of \(C_0+t\gamma_{1035}\), eliminating the invertible \(A_{329}\) gives \(A_{1346}+t^2GA_{329}^{-1}G^T\). Eliminating a nondegenerate complement of \(\ker A_{1346}\) leaves
\[
t^2H_2+O(t^4),\qquad
H_2=K^TGA_{329}^{-1}G^TK.
\]
The projected solver computes this form from \(U=G^TK\) and the retained star decomposition. The certified nonzero full minor proves generic merged rank at least
\[
36736+44564+1128=\boxed{82428},
\]
equal to the total dimension \(37864+44564\). With no incoming degree-two space, generic \(H^{11}=0\). The nonzero polynomial minor modulo \(251\) lifts to characteristic-zero existence and a nonempty rank-open subset; normalizer transport covers the orbit's \(108\) characters.

## Artifact

All raw files remain under `../tmp/`; the linked certificates retain exact paths, physical index maps, source hashes, and predecessor hashes.

| Artifact | SHA256 |
| --- | --- |
| Transported \(\gamma_{1035}\) binary | `6167cdd177ed6ee5086eb037593c115b2eda551cd33226eba716d274eda588cb` |
| Original full χ1346 PLUQ | `601659647000391d9cfe2a8e7bfd654491a37d216980f356c627aab5ffac1ddb` |
| Physical K, \(37864\times1128\) | `e8ddfcee1bc7409ea5f860fdf4ba9584bec7ed0429ff26a8d0573bd92bed62a3` |
| Retained χ329 Schur factor | `61ec99a8601a2da1c7bca8642f03c8e4ae4904975c5ee52150bdbed524e6519b` |
| Untouched \(H_2\), \(1128\times1128\) | `deff1cf6b7cd6e9b60b49c0b58f4a1342ef1c6eb7b0b8aee6c4a58f3dfb51d0a` |
| Final coupling certificate | `d68648d1f21b80ae913983b88b098a8ca83552e4143e5780bfc3155b3bbe0177` |

The new χ1346 rank certificate SHA256 is `1ac15786cd43037814fd44caf9b0a46a619a2ddf4f5d070df2a7f7d5b3319fd3`; the final manifest SHA256 is `9334c5c716187b34b4857374d145776a3318816f2f4f5e7d21a94d536bad09f6`.

## Execution

| Stage | Wrapper wall time | Peak resident memory |
| --- | ---: | ---: |
| New literal B construction | 0.12 s | Not recorded |
| New literal B factorization | 14.99 s | 1.83 GiB |
| Kernel extraction from retained PLUQ | 4.65 s | 1.50 GiB |
| Literal mixed cross construction | 0.23 s | Not recorded |
| Projected form and certificate | 13.18 s | 1.57 GiB |

The projected stage includes \(7.07\) s for the necessary Schur-factor materialization. Every stage completed within its 300-second limit, and each individual dense array stayed below 2 GiB. This note records the completed production evidence; no additional test or numerical rerun was performed.
