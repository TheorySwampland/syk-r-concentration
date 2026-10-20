# Source plan for one old nonic kernel

Date: 2026-10-20. Status: source-only plan; no new coefficient, physical basis, matrix, factor, rank, or native job has been created.

The companion [source description](nonic-five-fano-33-old-wall-source-note.md) gives the explicit common-\(72\) removal rule, local character dimensions, literal exterior signs, and completed coarse profile. The [survivor decomposition](nonic-five-fano-33-survivor-decomposition.md) places the tensor mechanism in the broader partial-block decomposition.

The most informative first old-family character is

\[
\chi=(1,1,2,2,1)\pmod{H_2},
\qquad
H_2=\langle(1,1,1,1,0),(0,0,0,0,3)\rangle.
\]

The [accepted common-kernel census](nonic-five-fano-33-h2-kernel-census.md) gives wall dimension \(37\,748\), common dimension \(288\), incoming dimension zero, and orbit multiplicity \(216\). This common orbit accounts for \(62\,208\) of the total \(78\,624\) common vectors. One actual old kernel in this block distinguishes whether the large common space exhausts the old kernel or leaves additional first-order partners. It does not by itself settle the enlarged family or transfer a numerical coefficient to another character.

## Tensor reduction

Let \(F\) be the four full Fano blocks, of dimension \(28\), and let \(z=e_3\) be the distinguished partial coordinate. Put \(P=\langle e_4,e_5,e_6,e_7\rangle\), using local partial labels. The quotient character \(\chi\) forces every source monomial to use exactly two coordinates of \(P\), with one from \(\{4,7\}\) and one from \(\{5,6\}\). Its \(P\)-factor belongs to

\[
R=\operatorname{span}(e_{45},e_{46},e_{57},e_{67}).
\]

On \(F\), its character belongs to the two-element coset

\[
\psi=\{(1,1,2,2),(0,0,3,3)\}.
\]

Consequently the entire degree-twelve source block is

\[
\bigl(z\wedge(\Lambda^9F)_\psi
\mathbin{\oplus}(\Lambda^{10}F)_\psi\bigr)\otimes R.
\]

Two disjoint source supports exhaust \(P\). Every coefficient using any coordinate of \(P\) therefore makes zero contribution to this whole wall block. Only

\[
C_{00}=C_{F,9}+z\wedge C_{F,8}\in\Lambda^9(F\oplus\langle z\rangle)
\]

survives. Both full-block coefficient characters are \(0000\) and \(1111\). Their exact dimensions are

| Coefficient component | Character \(0000\) | Character \(1111\) | Total |
| --- | ---: | ---: | ---: |
| \(C_{F,9}\) | 1,372 | 1,744 | 3,116 |
| \(C_{F,8}\) | 294 | 765 | 1,059 |
| **Surviving coefficient** | | | **4,175** |

The full old \(33\)-variable coefficient space has dimension \(6664\); its other \(2489\) positions vanish on this selected block.

In the displayed order of \(R\), its wedge pairing \(J\) has nonzero entries \(J_{1,4}=J_{4,1}=1\) and \(J_{2,3}=J_{3,2}=-1\). Thus \(J^2=I\) and \(\det J=1\). The partial degree is two, so commuting this factor past the other factors introduces no sign. The old physical wall is exactly

\[
Q_{33,\chi}=Q_{29,\psi}\otimes J,
\qquad
\operatorname{rank}Q_{33,\chi}=4\operatorname{rank}Q_{29,\psi},
\qquad
\ker Q_{33,\chi}=(\ker Q_{29,\psi})\otimes R.
\]

Here \(Q_{29,\psi}\) is a symmetric physical wall with \((n,p,q)=(29,10,9)\), in the coordinate order of the original full \(28\) coordinates followed by \(z\). Its source dimension is

\[
9437=3262+6175,
\]

where the first summand contains \(z\). The [fixed-coordinate proof](nonic-five-fano-33-common-pair-gate-result.md) puts the common kernel entirely in that first summand. Tensor reduction gives common dimension \(72\). Its monomials are literal zero rows and columns for every old coefficient, and must be removed before any full-row star test.

The reduced wall has dimension \(9365\), with coordinate-star dimensions

\[
m=3262-72=3190,\qquad n=6175,\qquad h=n-m=2985.
\]

No assertion that this reduced \(B\) has full row rank has been made.

## Resource and information gate

All following counts use four-byte field storage at prime \(251\). They are array sizes, not measured process peaks.

| Array or simultaneous dense storage | Bytes | MiB |
| --- | ---: | ---: |
| Reduced full wall, \(9365^2\) | 350,812,900 | 334.561 |
| Star \(B\), \(3190\times6175\) | 78,793,000 | 75.143 |
| Full \(D\), if stored densely | 152,522,500 | 145.457 |
| Either \(X\) or \(Y\), \(3190\times2985\) | 38,088,600 | 36.324 |
| Schur \(S\), \(2985^2\) | 35,640,900 | 33.990 |
| Simultaneous \(X,Y,S\) | 111,818,100 | 106.638 |
| Retained \(B\) factor, \(X\), unfactored \(S\), and \(S\) factor | 188,163,400 | 179.447 |

The completed source profile identifies \(666\) rows forced to use the \(3304\)-column opposite old-character half. That single capacity cut passes; global Hall saturation remains unconfirmed. The proposed first implementation should prepare a bounded coefficient-free support profile, check exact local degree counts and the \(72\) deleted common rows, and record any forced degree or Hall defect before choosing a rank path. A matching certificate would only remove a support obstruction; it would not certify the physical rank.

The **robust first rank option** is one direct \(9365\times9365\) reduced-wall factorization with a retained factor and complete physical-matrix/factor identity certificate. It determines \(\ker Q_{29,\psi}/A_{29,\psi}\) without assuming full-row \(B\). Its single dense array is about \(335\) MiB and fits the existing three-GiB array limit comfortably. If the reduced wall is invertible, the original actual kernel is exactly its \(288\)-dimensional common space for this coefficient, and the retained complement factor supplies later second-order inverse channels without refactorization. If it is singular, the retained factor provides a route to the additional actual-kernel vectors needed by first-order pairing. The \(72\) common coordinate vectors are then restored explicitly, and the tensor factor reconstructs the \(33\)-variable kernel.

The star option uses smaller arrays, but requires a successful full-row \(B\) certificate before its existing Schur wrapper can run. A deficient \(B\) must not be silently fed to that wrapper. Because the complete reduced wall is already small, a new rank-deficient-star implementation is unnecessary for this first pilot.

The bounded source stage should remain below \(512\) MiB and \(60\) seconds. A future numerical stage can retain the existing \(300\)-second and sampled eight-GiB process limits, with only the sole heavy-job launcher executing it. Reserve one GiB for the direct factor and its small source/triplet records before launch; use a measured support-count budget if additional raw arrays are to be retained. No wall-clock performance claim follows from the array arithmetic.

## Constructor and coefficient plan

The existing [64-bit physical constructor](undecic-wall-stream.cpp) and [wrapper](undecic-wall-stream.py) accept any positive even source degree and odd coefficient degree satisfying \(n=2p+q\). They therefore already accept both \((33,12,9)\) and the reduced \((29,10,9)\). The safe rank backend is dimension-based; its unique safe PLUQ contract does not depend on \(q=11\). The symmetric Schur backend is likewise generic but enforces full-row \(B\).

The existing [undecic preparation script](undecic-star-prepare.py) is hardcoded to its five full blocks and production parameters. It must remain unchanged. A separately named nonic preparer is needed; no new native arithmetic engine is needed.

After implementation authorization, preparation would proceed as follows:

* Freeze one full \(6664\)-position old coefficient assignment over \(\mathbb F_{251}\), with an explicit deterministic seed and no retry or resampling. Preserve it in increasing unsigned support order. Project its \(4175\) surviving positions to the \(29\)-variable input, retaining a hash-bound map from the full assignment. The same full coefficient remains available for later character blocks.
* Enumerate each local Fano block's \(128\) masks once. Filter by the two required global character patterns and use degree suffix counts to emit only the selected \(3262\) degree-nine and \(6175\) degree-ten full-block masks. Enumerate the four coefficient degree/character choices by the same local method. This does not visit all \(\binom{33}{12}\) source masks.
* Classify the \(72\) common \(z\)-rows by the old common-annihilator support DP; preserve them as a separate literal basis and delete them from the numerical wall. Keep the original-to-reduced index map and all source hashes. The planned counts must agree with the accepted census before any coefficient assignment or matrix construction is consumed.
* For a direct square, use the physical constructor's explicit `pair` mode at \((29,10,9)\) on the same reduced row and column basis. Require zero omitted complementary rows as an additional source/provenance check. For a star, use its existing B/D modes with \(z\) as coordinate \(28\).
* Preserve the physical triplets, literal coefficient and basis files, factor, ordered pivot minor, and exact factor-identity certificate. Extract an extra kernel only if a certified rank defect warrants it; verify its physical residual and independence before using it in a perturbation pairing.

Deleting the known common rows preserves B/D complement closure: a disjoint coefficient/source pair with an omitted complementary row would produce a nonzero entry on a common-kernel monomial, contradicting its definition.

This plan introduces no numerical claim. The cheap common/common route is closed; this single reduced old wall supplies the missing actual-kernel information at substantially lower cost than a \(37\,748\)-dimensional construction.
