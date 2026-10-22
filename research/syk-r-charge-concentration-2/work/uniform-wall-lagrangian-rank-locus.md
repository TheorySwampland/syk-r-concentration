# A Lagrangian family inside the critical rank locus

Date: 2026-10-22. Author: Lacia research team.

Status: uniform exploratory derivation, not independently reviewed. The new result is an actual constant-critical-rank family through the line-factor coefficient, together with its explicit kernel. Its nonzero perturbations are concise and have no linear annihilator, although they fail the full lower gap. It also gives a counterexample to a proposed small quadratic tangent cone. No generic concentration conclusion or counterexample follows.

The unit [entry](../ENTRY.md) was read in full. No finite parameter enumeration or numerical rank calculation was used. The symbolic Lefschetz argument below holds for every odd degree in its stated range. The commuting-operator construction recalled near the end is inherited from [old result 19](../../syk-r-charge-concentration/output/RESULT.md#19-a-restriction-on-products-between-character-spaces), rather than a new result.

## Family

Write

\[
q=2r+1\ge3,\qquad
W=\mathbb Cv\oplus U,\qquad
\dim U=6r+2=2m,\qquad m=3r+1.
\]

Choose a symplectic splitting

\[
U=L\oplus L',\qquad \dim L=\dim L'=m,
\qquad
\omega=\sum_{i=1}^{m}p_iq_i,
\]

where \(p_i\in L\) and \(q_i\in L'\). For an arbitrary form \(\sigma\in\Lambda^qL\), put

\[
\beta_\sigma=v\omega^r+\sigma,
\qquad
A=\binom{3q-1}{q-1},\qquad
M=\binom{3q}{q}=3A.
\tag{1}
\]

Then every coefficient in this family has

\[
\boxed{\quad
\dim\ker(\beta_\sigma:\Lambda^qW\longrightarrow\Lambda^{2q}W)=A,
\qquad h^q_{\beta_\sigma}=A-1.
\quad}
\tag{2}
\]

More precisely, let

\[
T_\sigma=(\omega^r)^{-1}\circ\mu_\sigma:
\Lambda^{q-1}U\longrightarrow\Lambda^qU,
\tag{3}
\]

where the inverse is that of the Lefschetz isomorphism

\[
\omega^r:\Lambda^qU\xrightarrow{\ \sim\ }\Lambda^{2q-1}U.
\tag{4}
\]

The complete raw critical kernel is the graph

\[
\boxed{\quad
K_{\beta_\sigma}
=\{v\eta+T_\sigma\eta:\eta\in\Lambda^{q-1}U\}.
\quad}
\tag{5}
\]

For every \(\sigma\ne0\), the coefficient \(\beta_\sigma\) has no linear annihilator. Every coefficient, including \(\sigma=0\), is concise. Nevertheless, for every \(\sigma\),

\[
\boxed{\quad
\operatorname{Ann}^{r+1}(\beta_\sigma)\ne0,
\qquad r+1=(q+1)/2<q.
\quad}
\tag{6}
\]

Thus concision and the absence of a linear factor do not suffice to exclude critical nullity \(A\). The full lower-gap hypothesis still excludes the whole family.

## Kernel proof

Give \(L\) weight \(+1\) and \(L'\) weight \(-1\). The symplectic form \(\omega\) has weight zero, and \(\sigma\) has weight \(q\). The Lefschetz inverse in (3) preserves weight.

Every weight in \(\Lambda^{q-1}U\) is at least \(-(q-1)\). Consequently every nonzero weight component of \(T_\sigma\eta\) has weight at least one. The product \(\sigma T_\sigma\eta\) would therefore have weight at least \(q+1\).

But the largest possible weight in \(\Lambda^{2q}U\) is

\[
2m-2q=q-1.
\]

Indeed, a degree-\(2q\) monomial has at most \(m\) factors from \(L\), so its weight is at most \(m-(2q-m)\). It follows that

\[
\sigma T_\sigma\eta=0
\quad\text{for every }\eta\in\Lambda^{q-1}U.
\tag{7}
\]

For \(a\in\Lambda^qU\), literal exterior multiplication gives

\[
\beta_\sigma(a+v\eta)
=\sigma a+v(\omega^ra-\sigma\eta).
\tag{8}
\]

The second summand vanishes exactly when \(a=T_\sigma\eta\), and (7) then kills the first summand. Conversely, the two summands belong to different spectator components, so every kernel vector has this form. This proves (5) and (2), without estimating a matrix rank.

## Support and annihilator

Suppose \(av+x\in W\), with \(x\in U\), annihilates \(\beta_\sigma\). Separating the spectator component gives

\[
x\sigma=0,
\qquad x\omega^r=a\sigma.
\tag{9}
\]

The image \(\omega^rU\) has only weights \(+1\) and \(-1\), whereas a nonzero \(\sigma\) has weight \(q\ge3\). Thus the second equation implies \(a=0\) and \(x\omega^r=0\). Lefschetz injectivity on \(U\) gives \(x=0\). This proves the absence of a linear annihilator when \(\sigma\ne0\).

For concision, suppose a covector \(av^*+\lambda\in W^*\) contracts \(\beta_\sigma\) to zero. Its component containing \(v\) is \(-v\iota_\lambda\omega^r\), so

\[
\iota_\lambda\omega^r
=r(\iota_\lambda\omega)\omega^{r-1}=0.
\]

Nondegeneracy of \(\omega\), together with Lefschetz injectivity of multiplication by \(\omega^{r-1}\) on one-forms, gives \(\lambda=0\). The remaining component is \(a\omega^r\), hence \(a=0\). The contraction map is injective, proving concision for every \(\sigma\).

Finally,

\[
\sigma:\Lambda^rL\longrightarrow\Lambda^{3r+1}L
\tag{10}
\]

has a one-dimensional target and a source of dimension \(\binom{3r+1}{r}>1\). Choose a nonzero \(\eta\) in its kernel. Then

\[
\beta_\sigma(v\eta)=-v\sigma\eta=0,
\]

and \(v\eta\ne0\) has degree \(r+1<q\). This proves (6). There is no incoming boundary in this degree, so it is also a nonzero cohomology class.

## Local quadratic constraint

Here is the local construction that led to the family. Let \(E=\Lambda^qW\), and suppose a nonzero coefficient \(\beta\) has a square-zero critical kernel \(K=K_\beta\), of dimension \(k\). This assumption is allowed at an exceptional coefficient; global maximal rank is not imposed in this paragraph.

On \(\overline E=E/K\), the alternating form

\[
B(\bar a,\bar b)=\operatorname{top}(\beta ab)
\]

is symplectic. For \(\alpha\in K\), define \(S_\alpha\in\operatorname{End}(\overline E)\) by

\[
B(S_\alpha\bar a,\bar b)=\operatorname{top}(\alpha ab).
\tag{11}
\]

This is well-defined because \(K^2=0\). Each \(S_\alpha\) is self-adjoint relative to \(B\), \(S_\beta=I\), and \(\alpha\mapsto S_\alpha\) is injective. For the last claim, if \(S_\alpha=0\), the coefficient \(\alpha\) pairs to zero with every product of two degree-\(q\) forms; those products span \(\Lambda^{2q}W\), so perfect top-wedge pairing gives \(\alpha=0\).

Choose any complement to \(K\). The matrix of the alternating form for \(\beta+a\) has block shape

\[
\begin{pmatrix}
0&C_a\\
-C_a^{\mathsf T}&B+D_a
\end{pmatrix}.
\tag{12}
\]

The zero block is identically zero for all perturbations because \(K^2=0\). On the open set where \(B+D_a\) is invertible, the local rank condition \(\dim K_{\beta+a}\ge k\) is exactly the vanishing of

\[
C_a(B+D_a)^{-1}C_a^{\mathsf T}.
\tag{13}
\]

Up to a common minus sign, the degree-two term is the alternating form on \(K\)

\[
\begin{aligned}
Q_\beta(\bar a)(\alpha,\rho)
&=B(S_\alpha\bar a,S_\rho\bar a)\\
&=\frac12 B\bigl(\bar a,[S_\alpha,S_\rho]\bar a\bigr).
\end{aligned}
\tag{14}
\]

The equality follows from symplectic self-adjointness and polarization. In particular, if \(\mathcal R_k=\{\theta:\dim K_\theta\ge k\}\), the tangent cone of its reduced locus at \(\beta\) lies in

\[
\{a\in E:Q_\beta(\bar a)=0\}.
\tag{15}
\]

Writing \(V(Q_\beta)\subseteq\overline E\) for the common zero locus of these quadrics yields the local bound

\[
\operatorname{codim}_{E,\beta}\mathcal R_k
\ge\operatorname{codim}_{\overline E}V(Q_\beta).
\tag{16}
\]

This implication uses initial equations only; it does not claim that the quadratic equations generate the reduced tangent cone.

At globally maximal rank, (13) vanishes for every perturbation, hence all the operators \(S_\alpha\) commute. That consequence and its higher-order continuation are already accepted in the old unit. The local formulation (15) instead concerns arbitrary square-zero kernels, where the commutators need not vanish and the first-order product-normal bound is silent.

## A false small-cone shortcut

At \(\beta_0=v\omega^r\), the quotient \(E/K_{\beta_0}\) is naturally \(\Lambda^qU\). Changing the factor line gives perturbation directions \(\omega^rU\). A tempting strengthening of (15) would identify the quadratic zero locus with this small subspace.

The family (1) disproves that identification. Every \(\sigma\in\Lambda^qL\) is the derivative of the actual constant-rank line

\[
t\longmapsto v\omega^r+t\sigma.
\]

Consequently \(\Lambda^qL\) belongs to the reduced tangent cone, and hence to \(V(Q_{\beta_0})\). But

\[
\Lambda^qL\cap\omega^rU=0
\tag{17}
\]

by the weights \(q\) versus \(\pm1\). This is an actual coefficient family outside the proposed line-factor tangent directions, not an artifact of nonreduced first-order equations.

## Remaining gap

The graph formula (5), its constant nullity, and the support and annihilator claims are complete derivations. They show why a local analysis around the line-factor family must retain higher-degree annihilators, even after enforcing concision and excluding linear factors.

The local quadratic constraint (15) supplies a precise further condition at square-zero kernels. It does not bound its own zero locus uniformly, and the new family prevents the simplest small-cone description at the line-factor point. No estimate reaching \(\dim Z_q\le M+3q-1\) is proved here, and no family exceeding that target is constructed. The unresolved problem remains the full lower-gap, concise coefficient locus relevant to generic moving quotients.
