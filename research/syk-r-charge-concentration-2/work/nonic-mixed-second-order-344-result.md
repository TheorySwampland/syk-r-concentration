# Mixed second-order result for literal character 344

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((0O,b=2)\), of weight \(108\), has generically \(H^{11}=0\). The [production certificate](nonic-mixed-second-order-344-coupling.json) gives
\[
\operatorname{rank}_{\mathbb F_{251}}H_2=1824,\qquad
H_2\in\mathbb F_{251}^{1824\times1824},\qquad
\det H_2=73\pmod{251}.
\]
Its ordered full minor also has determinant \(73\); complete row and column indices and the upper diagonal are retained. The merged physical wall has full generic rank \(82992\), with zero incoming dimension and weighted cohomology upper bound \(108\cdot0=0\). This closes the orbit's bound, pending independent review.

## Coefficient

The [preparation manifest](nonic-mixed-second-order-344-manifest.json) pairs literal old character \(344\) with character \(1353\) (`221`) using the charge-\(1041\) perturbation \(\gamma_{1041}\). It is the exact signed inverse coordinate transport of the existing charge-\(1033\) pilot perturbation, seed `202610201033452442`: \(8544\) nonzero terms among \(8568\) allowed supports, with \(3302\) negative monomial transport signs. The recorded signed round trip is exact and the top orientation sign is \(+1\). No coefficient was resampled.

The literal calculation keeps \(C_0\), seed `202610213111485251`, fixed. The forward whole-family map sends \(C_0+t\gamma_{1041}\) to the transported old coefficient plus \(t\gamma_{1033}\), inside the original mixed family. Thus the witness transports at the family level; the manifest records the coordinate permutations and coefficient hashes.

## Physical rank

The new [literal B certificate](nonic-mixed-chi344-rank.json), [saved-factor solve](nonic-mixed-chi344-solve.json), and [physical Schur certificate](nonic-mixed-chi344-schur.json) establish
\[
B_{344}\in\mathbb F_{251}^{15880\times26728},\quad
\operatorname{rank}B_{344}=15880,\quad
\operatorname{rank}S_{344}=9024\ \text{in dimension }10848,
\]
\[
\operatorname{rank}A_{344}=2(15880)+9024=40784,\qquad
\dim A_{344}=42608,\qquad \dim\ker A_{344}=1824.
\]
The ordered B and Schur minors have determinants \(17\) and \(7\pmod{251}\), respectively. The [kernel certificate](nonic-mixed-second-order-344-kernel.json) recovers \(K\in\mathbb F_{251}^{42608\times1824}\) in the original W-then-U physical basis, with selected coordinate rows equal to the identity.

The already retained [221 factor certificate](nonic-mixed-second-order-020-factor.json) supplies the invertible \(20192\times20192\) cross block \(b_{221}\), hence the invertible physical block
\[
A_{221}=\begin{pmatrix}0&b_{221}\\-b_{221}^{T}&0\end{pmatrix},
\qquad \dim A_{221}=40384.
\]
This run reused that factor without refactoring it. The [literal mixed construction](nonic-mixed-second-order-344-cross.json) supplies \(G\in\mathbb F_{251}^{42608\times40384}\) from the exact pairing \(\operatorname{top}(e_i\wedge\gamma_{1041}\wedge e_j)\).

## Rank implication

For the physical wall of \(C_0+t\gamma_{1041}\), elimination of \(A_{221}\) gives
\[
A_{344}+t^2GA_{221}^{-1}G^T.
\]
Eliminating a nondegenerate complement of \(\ker A_{344}\) then leaves
\[
t^2H_2+O(t^4),\qquad H_2=K^TGA_{221}^{-1}G^TK.
\]
The native one-sided solve uses \(U=G^TK\), \(Z=b_{221}^{-1}U_W\), and \(H_2=U_U^TZ-Z^TU_U\). Since the full \(H_2\) determinant is nonzero, the merged generic rank is at least
\[
40784+40384+1824=\boxed{82992},
\]
equal to the whole dimension \(42608+40384\). There is no incoming degree-two space in this block, so generic \(H^{11}=0\). The nonzero polynomial minor modulo \(251\) lifts to characteristic-zero existence and a nonempty rank-open subset. Normalizer transport covers the orbit's \(108\) characters. No numerical specialization of \(t\) is needed for this conclusion.

## Artifact

The old factor, X, sparse D, Schur matrix and its reconstructed minor factor, physical K, sparse G, U, Z, and untouched \(H_2\) remain under `../tmp/`. Their certificates retain paths, permutations, source hashes, and closed-input hashes. In particular, retain the same physical \(K\) for the next \((01,b=2)\) route; no new kernel calculation is required for that reuse.

| Artifact | SHA256 |
| --- | --- |
| Old coefficient binary | `df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961` |
| Transported \(\gamma_{1041}\) binary | `6fdfefe9460e7e10d2dd760a9988c75490c6d2bed278abead789694aa6f813df` |
| Physical K, \(42608\times1824\) | `36258d8171817ee0961497164689386ed81d4844e568ecbf84b12e5477144b46` |
| Untouched \(H_2\), \(1824\times1824\) | `bf713cfb3f85404b89c916caaff2b870426f9331492f9ab0d2ed97fe43df3260` |
| Reused 221 raw factor | `4fcf23bce75a887dfd8bae1b81bc110eb862aacbbc22dc9a3f4d0ba5c0e6ab34` |
| Final coupling certificate | `d2f094a8675107c1237ffa52f104532eec355df837962496d0aaa4c763268793` |

The final manifest SHA256 is `16dbcb4280d40a35b85491d1b460100aa2442a20f41b9b9dcd0ab437673785d1`; the old Schur certificate SHA256 is `3ad50ca038e88508da7ba2f299ef7bb615542f5626670c8c067a07b862ef2d5f`. The coupling certificate confirms that all closed predecessor certificates remained unchanged.

## Execution

| Stage | Wrapper wall time | Peak resident memory |
| --- | ---: | ---: |
| Literal B construction | 0.14 s | Not recorded |
| Literal B factorization | 17.89 s | 2.44 GiB |
| Saved-factor pivot solve | 8.10 s | 1.51 GiB |
| Literal D construction | 0.08 s | Not recorded |
| Physical Schur calculation | 14.38 s | 2.30 GiB |
| Physical kernel recovery | 10.25 s | 2.37 GiB |
| Literal mixed cross construction | 0.22 s | Not recorded |
| Second-order form and certificate | 7.06 s | 2.25 GiB |

Every stage completed within its 300-second limit, and every individual dense array stayed below 2 GiB. This note records the completed production evidence; no additional numerical check or rerun was performed.
