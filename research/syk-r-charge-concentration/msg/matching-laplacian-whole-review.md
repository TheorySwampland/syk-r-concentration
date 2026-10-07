# Independent review of the matching-Laplacian theorem

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for both complete sources, with their stated scope.** No mathematical correction is required.

## Source binding and independence

The reviewed frozen sources are:

| Source | SHA-256 |
| --- | --- |
| [Coefficient vanishing from the matching Laplacian](matching-laplacian-coefficient-vanishing.md) | `f80c887dfcba96e0f3460c19c69e25a1452a4a280b392ae179a0951c115d48e3` |
| [Noncentrality of the uniform matching Laplacian](matching-laplacian-noncentrality.md) | `1c440e54880f870518cbf177a0d8de3cf021c3f25c3e1748ad2e1d459567c6c2` |

The reviewer did not participate in either derivation. Each source was first read after its freeze notice; the positive source was read only in its final version above. Both hashes were verified before reading and again before this review was written. Neither source was modified. A separate read-only subaudit by `/root/kernel_wall_whole_review/dependency_quantifier_check` independently checked the noncentrality source's orientation and unique commutator path and reached the same conclusion. That subauditor did not read the positive source.

The unit entry, input guide, fixed RC definition, and the following accepted dependencies and scope reviews were read:

| Dependency | SHA-256 |
| --- | --- |
| [Veronese bridge](../work/veronese-bridge.md) | `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c` |
| [Bridge review](veronese-review.md) | `e464d4785ad3ef6ac5f63a0428327d24aa198f6279077c7fa169995ebee85139` |
| [First incoming-layer saturation](../work/veronese-saturation.md) | `09ac6735487290e3df06a3e5949d953a73fe4a0be1b52c63d1d782b23f1ea8b5` |
| [Saturation review](veronese-saturation-review.md) | `7d18d7fd1392908aa1bcce442c6b9f09d4122a1ae1307eb586e6a420a65681be` |
| [Width and prior coefficient-bound review](veronese-width-review.md) | `9ced92e5c7cad296444620a26211350aa7b90b5a89bcc8c14648dddbf7e02b49` |

These accepted records were used at their stated scope. No archived rank certificate, large computation, or literature review was replayed. The new proofs were checked algebraically, without parameter enumeration, rank trials, or plethysm scans.

## Actual Laplacian and orientation

The block orientation, with no internal orientation on a \(q\)-subset, is consistent in both sources. If the lower boundary deletes a block in slot \(i\), insertion of a new block followed by restoration to that slot contributes the same sign \((-1)^{i-1}\); the two signs cancel. Thus the lower Laplacian contributes coefficient \(+1\) to every allowed replacement in that slot, including the diagonal contribution \(d\).

For a replacement wholly inside the originally free set, the corresponding upper-Laplacian path has the opposite sign. Its two boundary deletions differ by one position after the replacement block is restored to the deleted slot. Hence it cancels exactly the disjoint replacement, while contributing \(\binom{s}{q}\) on the diagonal. Replacements meeting the old block remain, with their displayed positive slot coefficient. This proves the complete formula in the noncentrality source.

In the positive source, \(i_\tau(e_B)=[B,\tau]\) incorporates these same signs. It is an isometry onto the span of matchings containing the fixed oriented face \(\tau\), and changing the chosen orientation of \(\tau\) changes both factors in \(i_\tau A i_\tau^*\) by the same sign. Every \(d\)-matching contains exactly \(d\) such faces, giving
\[
\sum_\tau i_\tau i_\tau^*=dI.
\]
The exact identities
\[
\partial^*\partial=\sum_\tau i_\tau U i_\tau^*,
\qquad
\partial\partial^*=\binom{s}{q}I-\sum_\tau i_\tau K i_\tau^*
\]
therefore have the correct normalization and diagonal. There is no omitted exchange term.

For a cycle \(v\), the coefficient of \(\partial v\) at the oriented face \(\tau\) is precisely the coordinate sum of \(i_\tau^*v\). Thus every such local vector is mean zero. This justifies removing \(U\) when using the local spectral inequality; the proof does not apply a mean-zero estimate to arbitrary chain vectors.

The case \(d=1\) is included: the only face has zero blocks, the lower boundary is the augmentation, and its kernel is the usual mean-zero subspace of vertices.

## Noncentrality

The exchange operator \(T\) is well-defined on oriented matchings. Relabeling vertices transports its selected occupied-block transpositions bijectively, so it commutes with every represented group element and hence with every element of the represented group algebra.

The commutator coefficient is exactly \(+1\) for every \(q\ge3,d\ge2,s\ge2\). In the order \(\Delta T\), the first step preserves the original occupied support. The final single-block replacement could introduce the originally free vertices \(f,g\) only into the same block. Since they lie in distinct blocks of the target \(\tau\), that coefficient is zero regardless of block ordering.

In the order \(T\Delta\), the intermediate occupied support is forced to be
\[
(U\setminus\{a_1,a_2\})\cup\{f,g\}.
\]
Only the original block \(A\) contains both removed vertices, so the intermediate matching is uniquely \([X,B,A_3,\ldots,A_d]\). Its Laplacian coefficient is \(+1\), because \(|A\cap X|=q-2\ge1\).

A final exchange retains \(q-1\) vertices in each affected block. The intersection sizes
\[
|X\cap Y|=|B\cap Z|=q-1,\qquad
|X\cap Z|=|B\cap Y|=1
\]
therefore force \(X\mapsto Y\) and \(B\mapsto Z\). The reversed unordered assignment is impossible even at \(q=3\), where \(q-1=2>1\). An additional block cannot participate: an affected block retains \(q-1\) of its original vertices, so it cannot become a different target block, and changing one of its vertices also prevents it from remaining its original target block. The unique exchange is consequently \((f\,b)\), with positive displayed slot order.

Thus
\[
[\tau](T\Delta-\Delta T)\sigma=1.
\]
This excludes \(\Delta\) from the entire represented group algebra, not merely from its transposition class sum. Since \(\Delta\) is equivariant, the optional isotypic interpretation is also correct: on at least one multiplicity space its action is nonscalar. The argument does not identify that representation or locate it inside the physical width cutoff.

## Local spectrum and affine inequality

The positive source supplies a complete algebraic derivation of both local spectra. On functions on subset levels, the adjoint up and down operators satisfy
\[
DR-RD=(m-2j)I.
\]
The norm identity proves injectivity of the up map below the middle level and surjectivity of the corresponding down map. Hence
\[
\dim H_j=\binom mj-\binom m{j-1}.
\]
For \(h\in H_j\), the iterated commutator identity
\[
DR^r h=r(m-2j-r+1)R^{r-1}h
\]
shows that its lift to level \(q\) is nonzero. Every required scalar is positive in the stated range.

The vanishing sums over proper lower subsets follow by iterating \(Dh=0\). Inclusion-exclusion then gives
\[
\sum_{I\subseteq B^c}h(I)=(-1)^j\sum_{I\subseteq B}h(I),
\]
and counting disjoint \(q\)-subsets produces
\[
k_j=(-1)^j\binom{s-j}{q-j}.
\]
For the Johnson operator, the old-subset contribution and inserted-vertex contribution are respectively \(s(q-j)\) and \(-j(q-j+1)\) times the lifted vector. Their sum is
\[
x_j=(q-j)(s-j)-j.
\]
The values \(x_j\) are distinct, since \(x_j-x_{j+1}=m-2j>0\). Self-adjointness therefore makes the channels orthogonal, and their telescoping dimension sum fills the whole \(q\)-subset space. This verifies completeness as well as the eigenvalues; mean zero removes exactly the constant channel \(j=0\).

With
\[
a=\frac{\binom{s-2}{q-2}+1}{(q-2)(s-1)},\qquad b=qa-1,
\]
the proposed line is equal to \(k_j\) at \(j=2\) and \(j=q\). For each other even \(j\), the inequality reduces exactly to \(f(q-j)\le f(q-2)\). The monotonicity proof checks: \(f(1)=1\), its first comparison is equivalent to \(t^2-t-8\ge0\), and each later binomial numerator grows by a factor greater than two while its denominator grows by a factor less than two. The stated hypotheses guarantee every inequality used. For \(q=3\), only the singleton interval remains and gives \(a=1,b=2\).

Thus \(a\ge1\) and \(b\ge q-1>0\). For odd \(j<q\), \(k_j<0\) while \(x_j\ge s-2q+2>0\); the endpoint \(j=q\) is equality. This proves the operator inequality
\[
K\le aJ+bI
\]
on the entire local mean-zero space, rather than only on selected channels or selected examples.

## Global width estimate

The exact decomposition
\[
J_{\rm glob}=\Omega_n-\Omega_{\rm occ}-\binom s2 I
\]
holds on the actual oriented chains. Transpositions within the free set act trivially; transpositions within an occupied block also act trivially; transpositions across occupied blocks give \(T\). The remaining occupied-to-free transpositions are precisely the local Johnson exchanges, with coefficient one. In particular,
\[
\Omega_{\rm occ}=T+d\binom q2 I
\]
retains the exchange contribution excluded from a naive class-sum formula for \(\Delta\).

Fixing occupied support identifies the chain representation with
\[
\operatorname{Ind}_{\mathfrak S_{qd}\times\mathfrak S_s}^{\mathfrak S_n}
(V_d\boxtimes\mathbf1).
\]
An irreducible summand \([\alpha]\) of \(V_d\) carries the occupied transposition sum with scalar \(\kappa(\alpha)\). The induced summand is an \(\mathfrak S_n\)-subrepresentation; Pieri's rule gives the horizontal-strip condition \(\mu/\alpha\) of size \(s\). On its \((\mu,\alpha)\) component, the auxiliary Johnson operator consequently has scalar
\[
\kappa(\mu)-\kappa(\alpha)-\binom s2.
\]
Multiplicity of \([\alpha]\) in \(V_d\) creates no issue, since the occupied central element has the same scalar on every such copy.

For \(\mu_1\le w\), the strip boxes lie in \(s\) distinct columns at most \(w\), and each content is at most its column minus one. Their total is therefore at most
\[
\sum_{c=w-s+1}^{w}(c-1)=sw-\frac{s(s+1)}2.
\]
Subtracting \(\binom s2\) gives the stated bound \(s(w-s)\). The induced decomposition can be chosen orthogonal, since the finite-group action is unitary. This proves
\[
J_{\rm glob}\le s(w-s)I
\]
on the whole low-width isotypic subspace.

This argument diagonalizes the auxiliary operator through the occupied representation; it does not diagonalize the genuine Laplacian. The latter may mix those multiplicity components, consistently with the noncentrality theorem. Neither invariance of cycles under \(J_{\rm glob}\) nor scalar action of \(\Delta\) is assumed or needed.

## Harmonic and universal transfer

For a low-width cycle \(v\), apply the local inequality to each mean-zero \(i_\tau^*v\), and sum the resulting quadratic forms. The exact norm count is \(d\|v\|^2\), giving
\[
\langle v,\Delta v\rangle
\ge\left[\binom sq-as(w-s)-bd\right]\|v\|^2.
\]
Since \(a>0\), using an upper bound for \(J_{\rm glob}\) has the correct direction. Strict positivity excludes a nonzero harmonic vector in this subspace.

The group action is unitary and commutes with boundary, adjoint, and Laplacian. Its orthogonal isotypic projections thus preserve the harmonic space. The finite-dimensional Hodge identification proves the asserted exclusion of homology constituents, not merely a restriction on a chosen representative.

The accepted bridge transfers this exact matching homology to
\[
\mathcal H_{d,p}^*\otimes\det V
\cong\bigoplus_{\mu_1\le N}
(\mathbf S_{\mu'}V)^{\oplus m_\mu(d,N-p,q)}.
\]
The coefficient grading, chain degree \(d-1\), and complementary physical degree \(s=N-p\) agree. Taking \(w=N=s+p\) gives exactly the sufficient criterion (3). The incoming image is already part of \(\mathcal H_{d,p}\); no cycle has been silently identified with cohomology.

Only the stable width restriction \(\mu_1\le N\) is imposed. The argument does not evaluate on a small auxiliary space before transposition or discard long partitions. It also does not need saturation: the conclusion is actual universal coefficient-degree vanishing, which is stronger than vanishing after localization in that degree.

For \(d=0\), the augmented matching complex on \(s\ge q\) vertices has a vertex, so its reduced degree-\(-1\) homology vanishes. This supplies the separate endpoint claimed in the source.

## Uniform cutoff arithmetic

For odd \(q\ge5\), \(p\ge q\), and \(s\ge p+q+1\), the source sets \(d_0=6p-7\). Since \(b>0\), checking the largest allowed degree suffices. The binomial identity
\[
\binom sq=\frac{s(s-1)}{q(q-1)}\binom{s-2}{q-2}
\]
gives exactly
\[
(q-2)(s-1)\left[\binom sq-asp-bd_0\right]=M A(s)+B(s).
\]
Both expressions for \(A,B\) and every coefficient in the expansion at \(s_0=p+q+1\), \(u=p-q\), agree with direct algebra.

For \(q\ge7\), the constant term \(2q^2(q-7)\) in \(q(q-1)A(s_0)\) is nonnegative and all its other coefficients are positive. Every coefficient of \(B(s_0)\), including its constant \(2q(q-1)(6q-17)\), is positive. For \(q=5,u\ge1\), the first polynomial is
\[
-100+40u+73u^2+3u^3\ge16,
\]
while \(B(s_0)>0\). Thus the starting positivity is uniform, apart from the one explicitly separated pair.

The derivative
\[
A'(s)=\frac{(q-2)(s-1)(3s-1)}{q(q-1)}-p
\]
is correct. The estimates \(s-1\ge q\) and \(3s-1>3p\) make it strictly positive. Likewise
\[
B'(s)=(q-2)(6p-7)-p\ge17p-21>0.
\]
The binomial \(M\) increases on the permitted integers. Hence the product-sum remains positive once \(A\ge0\) and \(B>0\).

For the exceptional pair \(q=p=5\), the values at \(s=11\) are
\[
A=-5,\quad B=520,\quad M=84,\quad MA+B=100>0.
\]
At the next integer \(s=12\), \(A=214/5>0\) and \(B=584>0\), after which the monotonicity argument applies. This separation is necessary because positivity of \(MA+B\) alone would not justify propagating it while \(A\) is negative. The source handles it correctly.

Consequently the strict margin is proved for every stated parameter triple, and the theorem gives
\[
\mathcal H_{d,p}=0
\quad\text{for}\quad
q\ge5\text{ odd},\ p\ge q,\ N\ge2p+q+1,\ 0\le d\le6p-7.
\]
This is a uniform symbolic argument, not a conclusion extrapolated from a parameter scan.

At the first boundary, the simplification to the exact threshold \(d<D(q)\) checks. In particular \(D(5)=1837/79>23\). The general cutoff gives \(D(q)>6q-7\). At \(q=3,s=7,p=3\), the margin is exactly \(14-2d\), giving \(d\le6\); equality at \(d=7\) supplies no vanishing conclusion.

## Intercept and acceptance boundary

The two local channels \(j=2,q\) impose
\[
M\le\widetilde a x+\widetilde b,\qquad
-1\le-q\widetilde a+\widetilde b,
\quad x=(q-2)(s-2)-2>0.
\]
Combining them with positive weights \(q/(x+q)\) and \(x/(x+q)\) cancels the slope and gives
\[
\widetilde b\ge\frac{qM-x}{x+q}=b.
\]
The chosen line attains this intercept, and \(M\ge s-2\) proves the stated positive lower bound \(b\ge2/(q-2)\). This is an obstruction for this local affine certificate. It is not a construction of a matching-chain vector, homology class, or generic cohomology obstruction.

The accepted advance is actual universal coefficient-degree vanishing throughout the stated finite interval in the strict lower region, together with the independent obstruction to any exact represented group-algebra formula for the matching Laplacian. A generic nonzero class can be cleared of denominators and decomposed into homogeneous universal classes, so the new interval indeed raises the possible obstruction degree to at least \(6p-6\).

The finite interval does not establish all-degree universal vanishing or reach the much larger Cramer-rule target from the bridge and saturation theorem. It therefore proves no new RC parameter pair and does not settle generic exactness at the first boundary or full RC. The reviewed sources retain all of these distinctions.
