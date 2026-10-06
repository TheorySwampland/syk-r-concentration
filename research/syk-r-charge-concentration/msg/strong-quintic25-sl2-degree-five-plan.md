# Degree-five plan for one invariant quintic on \(\operatorname{Sym}^{24}\)

This is a prospective feasibility plan only. It defines one fixed coefficient tuple, all degree-five spin blocks, a rational lift, exact evidence, and cost bounds. It does not report a physical map construction, a modular rank run, or a strong-25 result. Only arithmetic on the existing character-count JSON was performed to prepare it. No executed product-gate source was inspected or changed.

The proposed next calculation is the degree-five map for
\[
V=\operatorname{Sym}^{24}(\mathbb Q^2),\qquad
C=C_0+C_1+C_2+C_3+C_4,\qquad
d_C^5:\Lambda^5V\longrightarrow\Lambda^{10}V,
\quad \alpha\longmapsto C\wedge\alpha.
\]
The \(C_a\) are exactly the ordered, normalized rational invariant basis fixed by the [frozen product recipe](strong-quintic25-sl2-product-plan.json), over the local ring \(\mathbb Z_{(65521)}\). The tuple \((1,1,1,1,1)\) is chosen here without testing alternatives. It is nonzero in that basis. There is no coefficient search in this plan.

The target rank is \(\binom{25}{5}-1=53129\). Success would prove degree-five exactness and injectivity through degree four for this single rational invariant quintic. It would leave degree six through degree ten unresolved. The companion [declarative plan JSON](strong-quintic25-sl2-degree-five-plan.json) records every spin block and exact count-derived bound.

## Input

* The count source is [the frozen character-count JSON](strong-quintic25-sl2-character-count.json), SHA-256 `9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99`. This plan reuses its multiplicities; it does not repeat exterior-character enumeration.
* The invariant-basis source is [the frozen product recipe](strong-quintic25-sl2-product-plan.json), SHA-256 `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72`. Its prime, order, pivot rule, normalization, and basis names are fixed.
* The parent reports that the previously executed product gate attained ranks 20 and 10. Its fresh full review was pending when this plan was prepared. The degree-five singlet import below is conditional on that review passing and on a recorded reviewed certificate hash. This plan supplies no independent acceptance of the executed gate.
* Any later implementation and execution need separate authorization. This plan itself authorizes no physical work, gate replay, extra degree, replacement prime, or replacement tuple.

## Rank condition

Write \(D_j=\operatorname{Sym}^{2j}(\mathbb Q^2)\) and
\[
\Lambda^5V=\bigoplus_{j\ge0}M_{5,j}\otimes D_j,
\qquad m_{5,j}=\dim M_{5,j}.
\]
The quintic \(C\) is invariant, so \(d_C^5\) is equivariant. At spin \(j\), it is enough to certify the multiplicity rank
\[
r_j=m_{5,j}-\delta_{j0}.
\]
There are 50 nonzero source multiplicity spaces, with spins \(0,1,\ldots,48,50\). Spin 49 is absent. The largest multiplicity is **57**, at spins 14 and 16; a bound of 56 would be incorrect. The exact totals are
\[
\sum_jm_{5,j}=1394,\qquad
\sum_jr_j=1393,\qquad
\sum_j(2j+1)r_j=53129.
\]
The required singlet rank is 4; \(C\) already supplies a kernel line. Every nonsinglet target is full source multiplicity rank.

The physical weight dimensions below are
\[
w_{p,j}=\sum_{\ell\ge j}m_{p,\ell}.
\]
They count the increasing \(p\)-tuples \(I\subset\{0,\ldots,24\}\) with \(\sum_{i\in I}i=12p-j\). These are raw coordinate counts, not multiplicity dimensions.

| Spin \(j\) | \(m_{5,j}\) | Required \(r_j\) | Source \(w_{5,j}\) | Raw target \(w_{10,j}\) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | 4 | 1394 | 70922 |
| 1 | 6 | 6 | 1389 | 70842 |
| 2 | 16 | 16 | 1383 | 70517 |
| 3 | 17 | 17 | 1367 | 70042 |
| 4 | 26 | 26 | 1350 | 69322 |
| 5 | 27 | 27 | 1324 | 68462 |
| 6 | 36 | 36 | 1297 | 67375 |
| 7 | 36 | 36 | 1261 | 66157 |
| 8 | 44 | 44 | 1225 | 64732 |
| 9 | 43 | 43 | 1181 | 63201 |
| 10 | 51 | 51 | 1138 | 61481 |
| 11 | 49 | 49 | 1087 | 59678 |
| 12 | 55 | 55 | 1038 | 57719 |
| 13 | 52 | 52 | 983 | 55698 |
| 14 | 57 | 57 | 931 | 53551 |
| 15 | 54 | 54 | 874 | 51376 |
| 16 | 57 | 57 | 820 | 49099 |
| 17 | 53 | 53 | 763 | 46822 |
| 18 | 56 | 56 | 710 | 44480 |
| 19 | 51 | 51 | 654 | 42159 |
| 20 | 53 | 53 | 603 | 39803 |
| 21 | 48 | 48 | 550 | 37497 |
| 22 | 49 | 49 | 502 | 35178 |
| 23 | 44 | 44 | 453 | 32932 |
| 24 | 44 | 44 | 409 | 30701 |
| 25 | 39 | 39 | 365 | 28556 |
| 26 | 39 | 39 | 326 | 26446 |
| 27 | 34 | 34 | 287 | 24440 |
| 28 | 33 | 33 | 253 | 22481 |
| 29 | 28 | 28 | 220 | 20636 |
| 30 | 28 | 28 | 192 | 18854 |
| 31 | 23 | 23 | 164 | 17186 |
| 32 | 22 | 22 | 141 | 15589 |
| 33 | 18 | 18 | 119 | 14112 |
| 34 | 17 | 17 | 101 | 12705 |
| 35 | 14 | 14 | 84 | 11417 |
| 36 | 13 | 13 | 70 | 10202 |
| 37 | 10 | 10 | 57 | 9097 |
| 38 | 10 | 10 | 47 | 8064 |
| 39 | 7 | 7 | 37 | 7136 |
| 40 | 7 | 7 | 30 | 6272 |
| 41 | 5 | 5 | 23 | 5504 |
| 42 | 5 | 5 | 18 | 4797 |
| 43 | 3 | 3 | 13 | 4173 |
| 44 | 3 | 3 | 10 | 3603 |
| 45 | 2 | 2 | 7 | 3108 |
| 46 | 2 | 2 | 5 | 2656 |
| 47 | 1 | 1 | 3 | 2269 |
| 48 | 1 | 1 | 2 | 1920 |
| 50 | 1 | 1 | 1 | 1358 |

## Source chart

Use \(e_i=x^{24-i}y^i\), indexed by \(0\le i\le24\), with spin weight \(12-i\), raising operator \(Ee_i=i e_{i-1}\), and lowering operator \(Fe_i=(24-i)e_{i+1}\). Exterior tuples are increasing and ordered lexicographically. Both operators act as degree-zero derivations on wedges.

For each nonsinglet spin \(j\) with \(m_{5,j}>0\), form only
\[
R_j=E:\bigl(\Lambda^5V\bigr)_j
\longrightarrow\bigl(\Lambda^5V\bigr)_{j+1}.
\]
Its dimensions are \(w_{5,j+1}\times w_{5,j}\), and its required rank is the full row count \(w_{5,j+1}=w_{5,j}-m_{5,j}\). The spin-zero chart is the existing invariant chart, with its reviewed pivot specification imported unchanged.

Apply the frozen earliest-column, first-available-row pivot rule over \(\mathbb F_{65521}\). If the prescribed full row rank fails, stop. For the original pivot submatrix \(P_j\), let the ordered free columns determine
\[
H_j=\begin{pmatrix}-P_j^{-1}R_{j,\mathrm{free}}\\I\end{pmatrix},
\]
with coordinates placed back in their original tuple order. Thus \(H_j\) has \(m_{5,j}\) normalized highest-weight columns. Retain the ordered pivot and free column indices, pivot determinant, tuple convention, and modular chart entries; check \(R_jH_j=0\) and the free-coordinate identity. For spin 50 the raising matrix has zero rows and the chart is the one coordinate vector, with empty pivot determinant 1.

This is a rational construction even when large rational coefficients are never expanded. The raising matrix has integer entries and \(\det P_j\not\equiv0\pmod{65521}\). Therefore the displayed chart is defined over \(\mathbb Z_{(65521)}\), and its reduction is the computed chart. Characteristic-zero representation theory identifies its kernel with the spin-\(j\) highest-weight space. The frozen spin-zero chart similarly defines \(C\) as a rational invariant.

The initial raising matrices are sparse: each exterior basis column has at most five transitions. Their inverses and kernel charts need not remain sparse. A dense row-reduction implementation must be costed as such; initial sparsity alone does not give an elimination-time guarantee.

## Physical image

For each nonsinglet spin \(j\), compute the literal wedge image of each column of \(H_j\) by the fixed \(C\). Use only raw target spin-weight-\(j\) coordinates: increasing ten-tuples with index sum \(120-j\), in lexicographic order. There is no target highest-weight basis to construct or invert.

For disjoint increasing tuples \(I,J\), the wedge coefficient uses
\[
(-1)^{\#\{(i,k)\in I\times J:i>k\}}
\]
and the increasing tuple \(I\cup J\); an intersection gives zero. Coefficients are collected exactly modulo 65521. The resulting matrix \(A_j\) has \(w_{10,j}\) rows and \(m_{5,j}\) columns. Equivariance ensures that every column is highest weight in characteristic zero, but keeping the raw coordinates loses no information.

Scan raw target rows in their prescribed order and retain the earliest independent rows. Success requires a nonzero \(m_{5,j}\times m_{5,j}\) determinant. The witness must retain the physical row tuples, all source column indices, the square minor entries and determinant, and the source-chart data identifying the actual rational input vectors. One spin block may be assembled, checked, and released before the next is built.

In any later separately authorized execution, process spins in increasing order. Stop on a failed source chart, failed exact consistency check, or a block rank below its prescribed target. Record the failure without changing the tuple or prime. A modular deficiency is inconclusive about characteristic-zero rank, and even genuine deficiency for this fixed \(C\) would not exclude every invariant quintic.

## Singlet import

The already executed all-family product map
\[
W:\Lambda^2 A_5\longrightarrow\Lambda^{10}V,
\qquad A_5=(\Lambda^5V)^{SL_2},
\]
has reported rank 10. Once its fresh review passes, this proves rank 4 for multiplication by every nonzero \(C\in A_5\) on \(A_5\), because the kernel of \(D\mapsto C\wedge D\) in the coefficient space is exactly \(\mathbb Q C\). In particular, it settles the degree-five singlet target for the fixed all-ones tuple. The rank-20 quartic product gate is not needed for this implication.

A retained physical rank-four minor can be derived from that existing witness without regenerating a product map. Read the ten recorded rows of the retained product artifact at the reviewed rank-ten pivot rows, giving an invertible \(10\times10\) matrix \(T\) in columns \((a,b)\), \(a<b\). Select the four input vectors \(C_0,\ldots,C_3\) and form the integer \(10\times4\) coefficient matrix
\[
Q_{(a,b),i}=\delta_{b,i}-\delta_{a,i},\qquad 0\le i<4.
\]
Its rows \((i,4)\) form \(-I_4\), so \(Q\) has rank 4. The matrix \(TQ\) is the restriction of the four actual products \(C\wedge C_i\) to the previously retained ten physical rows. Select its earliest four independent rows and retain the resulting physical minor and determinant. This uses the reviewed stored product data and small exact arithmetic; it does not replay the physical gate. Its four input vectors complement \(\mathbb Q C\) because the coefficient of \(C_4\) in \(C\) is 1.

The full degree-five evidence therefore consists of this imported-and-derived singlet witness plus 49 new nonsinglet physical minors. If the reviewed product artifact or its provenance is unavailable, the singlet import is unavailable; the remedy is not an automatic replay within this plan.

## Cost

The table separates inclusive count bounds from the new nonsinglet work when the reviewed singlet chart and witness are imported. Counts are exact arithmetic on the frozen multiplicities. Packed uint32 estimates concern coefficient arrays only; Python object storage, tuple indexing, elimination temporaries, the invariant form, and allocator overhead are excluded.

| Quantity | All 50 spins | New 49 nonsinglet spins |
| --- | ---: | ---: |
| Highest-weight chart entries \(\sum_j w_{5,j}m_{5,j}\) | 1,000,462 | 993,492 |
| Dense raising entries \(\sum_j w_{5,j+1}w_{5,j}\) | 26,587,811 | 24,651,545 |
| Dense square pivot-factor entries \(\sum_jw_{5,j+1}^2\) | 25,645,037 | 23,715,716 |
| Raw image entries \(\sum_jw_{10,j}m_{5,j}\) | 60,115,695 | 59,761,085 |
| Retained square-minor entries \(\sum_jr_j^2\) | 57,679 | 57,663 |
| Literal wedge support-pair checks, upper bound | 1,394,644,028 | 1,384,927,848 |
| Naïve raising elimination row-update slots, upper bound | 29,953,491,925 | 27,264,018,451 |
| Naïve raw-image rank update slots, upper bound | 2,651,163,535 | 2,650,028,783 |

The all-spin raw-image bound includes all five singlet input columns. Keeping only four selected singlet columns reduces it to 60,044,773 entries; importing the existing witness removes new singlet assembly entirely. The new nonsinglet image arrays would total 239,044,340 bytes if all retained simultaneously. The plan streams them instead.

The largest source raising rectangle is \(1389\times1394=1,936,266\) entries, approximately 7.75 MB packed. Its square pivot factor is \(1389^2=1,929,321\) entries. The largest source chart has 58,038 entries, at spin 10. The largest raw image is at spin 12: \(57719\times55=3,174,545\) entries, or 12,698,180 bytes (about 12.70 MB). These individual array bounds do not add up to a claim about observed peak process memory.

The wedge support bound uses \(|\operatorname{supp}C|\le1394\) and at most \(w_{5,j}\) terms per highest-weight column. It is the pre-intersection-filter count
\[
1394\sum_jw_{5,j}m_{5,j}.
\]
It does not include tuple lookup, sign computation, or coefficient accumulation costs. The raising elimination bound is \(\sum_jw_{5,j+1}^2w_{5,j}\), and the raw-image rank bound is \(\sum_jw_{10,j}r_j^2\). A scalar update may require both multiplication and addition. These deliberately loose bounds expose a substantial possible arithmetic cost despite the small multiplicity blocks. Sparse elimination, compiled modular kernels, and early completion of row scans may help, but no benchmark or runtime claim has been established here.

## Rational conclusion

Every retained nonzero minor is the reduction of a minor in a specified rational physical map, with all chart denominators units at 65521. Thus it proves the corresponding characteristic-zero multiplicity rank. Equivariance then gives
\[
\operatorname{rank}_{\mathbb Q}d_C^5
\ge\sum_j(2j+1)r_j=53129.
\]
Since \(C\) has odd degree, \(C\wedge C=0\). The nonzero form \(C\) is therefore already in the kernel, giving the opposite rank bound. Success proves
\[
\operatorname{Ann}^5(C)=\mathbb Q C,
\qquad H_C^5=0.
\]
No semisimplicity statement for the modular target is needed: finite-field determinants provide lower bounds for rational highest-weight images, and the representation-theoretic conclusion is taken in characteristic zero.

For completeness, this forces injectivity through degree four. If a nonzero \(\alpha\in\Lambda^4V\) satisfied \(C\wedge\alpha=0\), then \(\alpha\wedge V\subset\operatorname{Ann}^5(C)=\mathbb Q C\). But every nonzero four-form in a 25-dimensional space has \(\dim(\alpha\wedge V)\ge25-4=21\): fix a nonzero coordinate coefficient of \(\alpha\) and project onto its wedge extensions by the 21 complementary basis vectors. The resulting independent extensions cannot lie in a line. A nonzero annihilator in smaller degree can likewise be wedged to a nonzero degree-four annihilator. Hence \(d_C^p\) is injective for \(0\le p\le4\).

This conclusion remains a partial fixed-quintic result. It does not certify the remaining degree-six through degree-ten conditions, strong-25, or a new concentration theorem.

## Later projector option

A later phase could replace the nonsinglet source RREF charts with rational extremal-projector columns. This is a separate costed possibility, not an automatic fallback or an instruction to construct them now. The highest spin in \(\Lambda^5\operatorname{Sym}^{24}\) is 50. On its spin-weight-\(j\) subspace, use
\[
\mathcal P_j=
\sum_{k=0}^{50-j}
\frac{(-1)^kF^kE^k}{k!(2j+2)_k},
\qquad
(2j+2)_k=(2j+2)(2j+3)\cdots(2j+k+1).
\]
This is identity on the spin-\(j\) highest-weight space and zero on the weight-\(j\) lines of higher-spin irreducibles. The denominator starts at \(2j+2\), not \(2j+1\). Every formal denominator factor is at most 100 for these source spaces. The fixed prime 65521 is good for them, and the imported invariant-chart denominators are already units. Thus projected coordinate columns are explicit rational highest-weight vectors with well-defined reductions; no dense raising inverse is required by the formula.

A nonzero physical image minor in columns \(C\wedge\mathcal P_je_I\) proves the requisite independence directly. If source columns are selected first by their projected-coordinate rank, retain that selection specification and its exact witness as well. Merely counting projected vectors is not an independence certificate. A deterministic scan of raw coordinate columns must be specified before implementation, with the same fixed \(C\); preselecting \(r_j\) independent candidates without proof cannot be assumed.

For one candidate, form \(u_k=E^ke_I\) upward and evaluate the sum backward by \(s_K=a_Ku_K\), \(s_k=a_ku_k+Fs_{k+1}\), where \(K=50-j\) and \(a_k=(-1)^k/[k!(2j+2)_k]\). There are exactly \(2K\) sparse operator applications. Using at most five transitions per degree-five basis column gives the bound
\[
U_j=5\left(w_{5,j}+w_{5,50}
+2\sum_{s=j+1}^{49}w_{5,s}\right)
\quad(j<50),\qquad U_{50}=0.
\]
The largest \(U_j\) is 265,645. Existing count data give:

| Projector candidate scope | Candidate count | Sparse multiply-accumulate updates, upper bound | Scalar-combination entries, upper bound |
| --- | ---: | ---: | ---: |
| Already selected required columns | 1,393 | 108,879,235 | 11,388,154 |
| Every raw source coordinate at active spins | 27,261 | 3,715,946,900 | 385,402,457 |

The first row is a cost after a successful selection has been justified; it is not a guarantee that a scan finds independent candidates in that many trials. These inclusive counts include spin zero even though its chart may be imported. The peak upward chain stores 27,262 field elements, and chain plus one backward accumulator needs at most 28,656. Source fill remains bounded by the relevant raw weight spaces, but wedge-image assembly, source-column selection, target elimination, index storage, and coefficient handling are additional costs. Projectors may reduce dense source-factorization storage; they are not automatically a cheaper total calculation.

## Evidence boundary

A later executable proposal should freeze this plan's hash, its generator hash, the reviewed product-gate certificate hash, prime 65521, the all-ones coefficient tuple, tuple ordering, source-chart rule, and stop rule. Success evidence must identify all 50 spin ranks, retain the actual physical minors and their source lifts, and sum their weighted ranks to 53129. A fresh reconstruction review would then be a separate work item. None of those physical execution or review steps has been performed in preparing this prospective plan.
