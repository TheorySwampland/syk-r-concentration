# Mixed second-order result for literal character 24

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((0O,b=0)\), of weight \(12\), has generic \(h^{11}\le1\). The [production certificate](nonic-mixed-second-order-24-coupling.json) establishes
\[
H_2\in\mathbb F_{251}^{879\times879},\qquad
\operatorname{rank}H_2=872,
\]
with ordered \(872\)-minor determinant **\(3\pmod{251}\)**. The merged wall has generic rank at least \(78164\) in dimension \(78171\), leaving raw nullity at most \(7\). Six independent actual incoming boundaries give the cohomology bound and weighted contribution at most **\(12\)**. This orbit contributes a positive cohomology budget; the result remains pending independent review.

## Coefficient

The [preparation manifest](nonic-mixed-second-order-24-manifest.json) pairs literal χ24 with χ1033, old partner type `201`, using the existing charge-\(1041\) perturbation. Its \(8544\) nonzero terms among \(8568\) permitted supports are the exact signed inverse transport of the charge-\(1033\) pilot, seed `202610201033452442`, under the recorded \((I,T)\) map. The signed round trip is exact, \(3302\) monomial signs change, and the top orientation sign is \(+1\).

The transported binary is reused unchanged, with SHA256 `6fdfefe9460e7e10d2dd760a9988c75490c6d2bed278abead789694aa6f813df`. The original \(C_0\), seed `202610213111485251`, is unchanged. Transport places this literal witness in the same charge-\(1033\) mixed family.

## Physical rank

The new literal χ24 [B certificate](nonic-mixed-chi24-rank.json), [pivot solve](nonic-mixed-chi24-solve.json), and [physical Schur certificate](nonic-mixed-chi24-schur.json) establish
\[
B_{24}:14712\times25653,\quad \operatorname{rank}B_{24}=14712,
\qquad
S_{24}:10941\times10941,\quad \operatorname{rank}S_{24}=10062.
\]
Their ordered pivot minors have determinants \(214\) and \(184\pmod{251}\), respectively. Thus
\[
\operatorname{rank}A_{24}=2(14712)+10062=39486,\qquad
\dim A_{24}=40365,\qquad \dim\ker A_{24}=879.
\]
The [kernel recovery](nonic-mixed-second-order-24-kernel.json) constructs \(K\in\mathbb F_{251}^{40365\times879}\) in the original W-then-U basis and retains the ordered Schur-minor factor.

The historical [partner rank certificate](nonic-finite-case-201-rank.json) already proves \(A_{1033}\) invertible of dimension \(37806\). The [necessary factor materialization](nonic-mixed-second-order-24-factor.json) retains its \(18903\times18903\) full-rank cross block, with ordered determinant \(16\pmod{251}\), for the projected solve. Historical certificates remain unchanged.

## Rank implication

The [literal cross construction](nonic-mixed-second-order-24-cross.json) records \(2669023\) entries of \(G_{ij}=\operatorname{top}(e_i\wedge\gamma_{1041}\wedge e_j)\), with shape \(40365\times37806\). Eliminating the invertible partner in the wall of \(C_0+t\gamma_{1041}\), then a nondegenerate complement of \(\ker A_{24}\), gives
\[
A_{24}+t^2GA_{1033}^{-1}G^T,\qquad
t^2H_2+O(t^4),\qquad
H_2=K^TGA_{1033}^{-1}G^TK.
\]
The native calculation uses \(U=G^TK\), \(Z=B_{1033}^{-1}U_W\), and \(H_2=U_U^TZ-Z^TU_U\). Its nonzero minor proves generic merged rank at least
\[
39486+37806+872=\boxed{78164}.
\]

The [independent actual incoming certificate](nonic-mixed-incoming-24.json) gives \(\operatorname{rank}(C_0\wedge E^2_{24})=6\), with physical minor determinant \(102\pmod{251}\). The production certificate also verifies
\[
K[\text{coordinate rows},:]=I,\qquad
V=KC_{\mathrm{in}},\qquad
\operatorname{rank}C_{\mathrm{in}}=6,\qquad H_2C_{\mathrm{in}}=0,
\]
with coordinate-minor determinant \(249\pmod{251}\). Under deformation, the nonzero constant incoming minor retains six independent boundaries, while \((C_0+t\gamma_{1041})^2=0\) places them in the kernel. Consequently \(h^{11}\le7-6=1\). The nonzero minors modulo \(251\) lift to characteristic-zero rank-open conditions, and normalizer transport covers the orbit's \(12\) characters.

## Artifact

The linked certificates preserve physical basis orders, complete pivot lists, upper diagonals, source and predecessor hashes, and raw paths under `../tmp/`.

| Artifact | SHA256 |
| --- | --- |
| Physical K | `1479d506f264ad5fff7ddbb07eb61219fd0fc4e8a091032c9818f16dc65ad7b1` |
| Literal G | `76120ea3fe52340bb4b313933d1db1ce8575a99b140303fd5304b23f5c7e7fff` |
| Untouched H₂ | `8cd66e76c01c8de2efe12853ab1fc7eebcda33ff9863fe860c69556eafc455c4` |
| Final coupling certificate | `5cc304949c13816daab4998024572bf626f0f9e953636a09222554cea3ca8290` |

## Execution

| Stage | Wrapper wall time | Peak resident memory |
| --- | ---: | ---: |
| Literal B / residual construction | 0.15 / 0.08 s | Not recorded |
| Literal B factorization | 14.78 s | 2.17 GiB |
| Pivot solve | 6.27 s | 1.43 GiB |
| Physical Schur | 13.77 s | 2.22 GiB |
| Physical kernel recovery | 8.10 s | 2.28 GiB |
| Partner factor materialization | 16.19 s | 1.70 GiB |
| Literal mixed cross construction | 0.19 s | Not recorded |
| Second-order form and certificate | 3.85 s | 1.66 GiB |

The separate actual incoming calculation took \(0.11\) s. Every native stage completed within its 300-second limit; each individual dense array stayed below 2 GiB. This note records completed production evidence without additional numerical work.
