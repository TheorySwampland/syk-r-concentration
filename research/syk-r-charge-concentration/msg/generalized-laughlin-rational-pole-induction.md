# Generalized Laughlin injection by rational pole induction

Date: 2026-10-08. Author: `/root/generic_rc_independent_reset`, with the direct exterior application and the complex-parameter simplification supplied by `/root`. Status: complete contributor derivation, awaiting separate whole-source review. No matrix experiment, certificate replay, aggregate edit, or commit was used.

For every even \(p\ge2\) and every odd integer \(m\ge3\), the explicit alternating form \(C=\Delta_{p+1}^{m}\) on \(V=\operatorname{Sym}^{mp}\mathbb C^2\) has injective multiplication
\[
C\wedge-:\Lambda^pV\longrightarrow\Lambda^{2p+1}V.
\tag{1}
\]
The proof uses a rational differential-operator theorem and the actual exterior shuffle. Here \(q=p+1\) is the physical exterior order, \(N=mp+1\), and \(m\) is the Laughlin exponent. Thus (1) controls the fixed source degree \(p=q-1\), including its lower degrees; it does not establish the full lower-window exactness needed for RC.

## Rational theorem

Write \(\Delta_n(x)=\prod_{i<j}(x_j-x_i)\), and let
\[
\mathscr R_n=\mathbb C[x_1,\ldots,x_n,\Delta_n^{-1}]^{S_n}.
\]
These are symmetric rational functions whose finite poles lie on pair diagonals. Put \(\mathscr R_0=\mathbb C\). A matching \(M\) is a collection of disjoint unordered pairs in \(\{1,\ldots,n\}\), and \(U(M)\) denotes its unmatched set. Define the normally ordered operator
\[
\mathcal I_{n,m}
=\sum_M(2m)^{|M|}
  \prod_{\{i,j\}\in M}\frac1{(x_i-x_j)^2}
  \prod_{i\in U(M)}\partial_i,
\qquad
F_{n,m}=\sum_{i=1}^n(mx_i-x_i^2\partial_i).
\tag{2}
\]
All derivatives in a summand of (2) act on the input to their right. Set \(\mathcal I_{0,m}=1\).

**Theorem.** Let \(m\in\mathbb C\setminus\{0\}\). If a vector subspace \(K\subseteq\mathscr R_n\) satisfies
\[
F_{n,m}K\subseteq K,
\qquad
\mathcal I_{n,m}K=0,
\tag{3}
\]
then \(K=0\). Equivalently, a rational function \(f\in\mathscr R_n\) satisfying \(\mathcal I_{n,m}F_{n,m}^{\ell}f=0\) for every integer \(\ell\ge0\) is zero. No finite-dimensionality or degree bound is assumed.

The equivalence follows by taking the span of all \(F_{n,m}^{\ell}f\). The exclusion \(m=0\) is necessary: for \(n\ge1\), constants already give a nonzero stable kernel.

## Polynomial dependency

The accepted [contravariant ideal-descent theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), Theorem 1, is used in exactly the following form. Define
\[
T_i^{(\kappa)}=\partial_i+
\kappa\sum_{j\ne i}\frac{1-s_{ij}}{x_i-x_j},
\qquad C_\kappa=\prod_{i=1}^nT_i^{(\kappa)}.
\tag{4}
\]
If \(\kappa\) is a regular Dunkl parameter and \(D+\kappa j\ne0\) for \(0\le j<n\), an \(F_{n,D}\)-stable subspace of the full symmetric polynomial ring killed by \(C_\kappa\) is zero. This statement has no rectangle, grading, or finite-dimensionality hypothesis. Every integer \(\kappa\) is regular in the plus-sign convention (4); the negative singular parameters are nonintegral rational numbers of the specified type in the source.

This is a polynomial theorem. The proof below first removes all rational poles before applying it; no contravariant pairing on a rational or fractional-power module is invoked.

## Matching identity

Use commuting square-zero variables \(\epsilon_i\), and write \([\epsilon]\) for the coefficient of \(\epsilon_1\cdots\epsilon_n\). The accepted top Dunkl product identity and row determinant, equations (11), (14), and (15) of the same source, give on symmetric functions
\[
C_\kappa H
=\Delta_n(x)^{-1}[\epsilon]\,
\Delta_n(x+\kappa\epsilon)H(x+\epsilon).
\tag{5}
\]
Indeed, expansion of each determinant row gives

\[
\Delta_n^{-1}\det\!\left[
x_i^{j-1}\left(\partial_i+\frac{\kappa(j-1)}{x_i}\right)
\right]_{i,j=1}^n
=\left(\prod_i x_i\right)^{-1}S_n(0,\kappa)=C_\kappa.
\]

Here the columns use ascending powers; reversing the columns in the accepted descending-power determinant changes its numerator and denominator by the same sign. Equality extends to symmetric rational functions: both sides restrict to the same finite-order rational differential operator.

For an even integer \(r\), apply (5) to \(H=\Delta_n^{-r}f\), which remains symmetric. For one pair put \(a=(\epsilon_j-\epsilon_i)/(x_j-x_i)\). Since \(a^3=0\),
\[
(1+ra)(1+a)^{-r}
=1-\frac{r(r-1)}2a^2
=1+\frac{r(r-1)\epsilon_i\epsilon_j}{(x_i-x_j)^2}.
\tag{6}
\]
Only disjoint pairs survive when these factors are multiplied. Consequently, whenever \(r(r-1)=2m\),
\[
\mathcal I_{n,m}f
=\Delta_n^r C_r(\Delta_n^{-r}f).
\tag{7}
\]
All powers in the application of (7) are integral. Also,
\[
F_{n,m}(\Delta_n^rH)
=\Delta_n^r F_{n,m-r(n-1)}H,
\tag{8}
\]
because \(\sum_i x_i^2\partial_i\log\Delta_n=(n-1)\sum_i x_i\).

## Pole reduction

We prove the rational theorem by induction on \(n\). For \(n=0\), \(\mathcal I_{0,m}=1\). For \(n=1\), \(\mathcal I_{1,m}=\partial_1\), so an element of \(K\) is constant; applying \(\partial_1F_{1,m}\) to that constant gives \(m\) times it. Thus both bases hold.

Suppose \(n\ge2\), and choose nonzero \(f\in K\). At the generic diagonal \(x_1=x_2\), use
\[
\delta=x_1-x_2,\qquad y=(x_1+x_2)/2,\qquad z=(x_3,\ldots,x_n).
\]
The rational function has a formal expansion
\[
f=\delta^r h(y,z)+O(\delta^{r+1}),
\qquad r\in\mathbb Z,\quad h\ne0.
\tag{9}
\]
Symmetry under \(x_1\leftrightarrow x_2\) makes \(r\) even. The only terms of \(\mathcal I_{n,m}f\) that can contribute at order \(\delta^{r-2}\) are those in which \(1,2\) are both unmatched, or are matched to each other. Since
\[
\partial_1\partial_2=\tfrac14\partial_y^2-\partial_\delta^2,
\]
their coefficient is
\[
\bigl(2m-r(r-1)\bigr)\mathcal I_{n-2,m}h.
\tag{10}
\]
Every denominator involving one of \(1,2\) and a remaining index is regular at the generic diagonal, and those terms contain at most one normal derivative. Thus there is no omitted contribution to (10).

The first two summands of \(F_{n,m}\) are
\[
2my-(y^2+\delta^2/4)\partial_y-2y\delta\partial_\delta.
\]
They preserve the lower bound \(r\) on the \(\delta\)-order. The coefficient of \(\delta^r\) in \(F_{n,m}^{\ell}f\) is therefore \((A+B)^{\ell}h(y,z)\), where
\[
A=F_{n-2,m}\text{ acting on }z,
\qquad B=(2m-2r)y-y^2\partial_y.
\tag{11}
\]
This statement includes the possibility that the coefficient vanishes and the valuation rises.

Suppose \(2m-r(r-1)\ne0\). Equations (3), (10), and (11) imply
\[
\mathcal I_{n-2,m}(A+B)^{\ell}h=0
\quad\text{for every integer }\ell\ge0.
\tag{12}
\]
Here \(B\) commutes with both \(A\) and \(\mathcal I_{n-2,m}\). Expanding the binomial and inducting on the exponent in (12) gives
\[
\mathcal I_{n-2,m}A^{\ell}h=0
\quad\text{for every integer }\ell\ge0.
\tag{13}
\]
No commutation between \(A\) and \(\mathcal I_{n-2,m}\) is assumed.

Expand the nonzero rational function \(h(y,z)\) at \(y=\infty\), and choose a nonzero Laurent coefficient \(b(z)\). It lies in \(\mathscr R_{n-2}\): the only possible denominators before expansion are remaining diagonals \(z_i-z_j\) and factors \(y-z_i\), and the latter expand with polynomial coefficients in \(z\). Symmetry among the \(z\)-variables is preserved. Coefficient extraction commutes with every operator in (13), so
\[
\mathcal I_{n-2,m}F_{n-2,m}^{\ell}b=0
\quad\text{for every integer }\ell\ge0.
\]
The induction hypothesis gives \(b=0\), a contradiction. We have proved that every nonzero \(f\in K\) has an even diagonal valuation satisfying
\[
r(r-1)=2m.
\tag{14}
\]

## Resonance

If (14) has no even integer solution, the proof is finished. Otherwise that solution is unique, since the other root is \(1-r\), an odd integer. Moreover \(r\ne0\), because \(m\ne0\).

By full symmetry, every pair diagonal of any nonzero \(f\in K\) has this same valuation \(r\). Since these are its only possible pole divisors,
\[
\widetilde K=\Delta_n^{-r}K
\subseteq\mathbb C[x_1,\ldots,x_n]^{S_n}.
\tag{15}
\]
This divisibility assertion also covers negative \(r\); it is simply cancellation of every possible denominator factor in the localization at \(\Delta_n\).

Equations (7) and (8) show that \(C_r\widetilde K=0\) and \(F_{n,D}\widetilde K\subseteq\widetilde K\), with \(D=m-r(n-1)\). The parameter \(r\) is a regular integer. For \(0\le j<n\),
\[
D+rj
=r\left(\frac{r-1}{2}-(n-1-j)\right)\ne0,
\tag{16}
\]
because \(r\ne0\) is even and the quantity in parentheses is a half-integer. The accepted polynomial ideal-descent theorem now gives \(\widetilde K=0\), hence \(K=0\). This completes the rational theorem.

## Exterior map

Let \(p\ge2\) be even, \(q=p+1\), and \(m\ge3\) be an odd integer. Put \(V=\operatorname{Sym}^{mp}\mathbb C^2\), so \(N=mp+1\). The alternating polynomial \(\Delta_q(z)^m\), of degree \(mp\) in each variable, defines a nonzero \(C\in\Lambda^qV\). Its homogeneous binary expression is the product of the pair brackets to the \(m\)-th power, so \(C\) is \(SL_2\)-invariant.

Identify an element of \(\Lambda^pV\) with \(\Delta_p(x)P(x)\). Then \(P\) is symmetric with each variable of degree at most
\[
D=mp-(p-1)=(m-1)p+1.
\tag{17}
\]
Let \(H_{p,m}(P)\) be the actual alternating exterior shuffle for \(C\wedge(\Delta_pP)\), divided by \(\Delta_{2p+1}\). With the archive's ascending-Slater convention, it is
\[
H_{p,m}(P)(z)
=\sum_{X\sqcup Y=[2p+1],\ |X|=p}
\frac{\Delta(z_Y)^{m-1}P(z_X)}
{\prod_{i\in X,\,j\in Y}(z_j-z_i)}.
\tag{18}
\]
The expression is a symmetric polynomial, with each target variable of degree at most \((m-2)p\). Its kernel \(K\) is stable under \(F_{p,D}\): exterior multiplication by the invariant \(C\) is \(SL_2\)-equivariant, and dividing a source alternant by \(\Delta_p\) changes the raising parameter from \(mp\) to \(D\).

The paired-confluence identity is
\[
H_{p,m}(P)(x_1,x_1,\ldots,x_p,x_p,y)
=\sigma_p\frac{
\left[\prod_{i=1}^p(\partial_{u_i}-\partial_{v_i})
\left(\Delta_p(u)^m\prod_i(y-u_i)^m
\Delta_p(v)P(v)\right)\right]_{u=v=x}}
{\Delta_p(x)^4\prod_i(y-x_i)^2},
\quad \sigma_p=(-1)^{p(p-1)/2}.
\tag{19}
\]
This is the literal generalization of the accepted [paired-shuffle identity](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-shuffle-identities.md), equation (2). Its proof is unchanged: in the coefficient of the product of the pair separations, a term putting both members of a pair into the \(C\)-block vanishes because \(m\ge3\). If \(y\) is omitted from that block, a doubled assignment is forced. Thus exactly the assignments placing \(y\) and one member of every pair in \(C\) remain. Their signed sum is the numerator in (19); the full Vandermonde contributes its denominator. The assumption \(m\ge3\) is used here and cannot be dropped from the exterior application.

Take the coefficient of the highest possible power \(y^{(m-2)p}\) in (19). With commuting square-zero \(\epsilon_i\), it equals
\[
\sigma_p\Delta_p(x)^{-4}[\epsilon]\,
\Delta_p(x+\epsilon)^m\Delta_p(x-\epsilon)P(x-\epsilon).
\tag{20}
\]
Indeed, the numerator has degree at most \(mp\) in \(y\), its leading coefficient replaces \(\prod_i(y-u_i)^m\) by \(1\), and the denominator is monic of degree \(2p\) in \(y\).

For \(P\in K\), put
\[
R=\Delta_p^{-(m-1)}P\in\mathscr R_p.
\tag{21}
\]
The parity \(m-1\in2\mathbb Z\) preserves symmetry. Pairwise,
\[
\Delta_p(x+\epsilon)^m\Delta_p(x-\epsilon)^m
=\Delta_p(x)^{2m}
\prod_{i<j}\left(1+
\frac{2m\epsilon_i\epsilon_j}{(x_i-x_j)^2}\right).
\tag{22}
\]
Here \((\epsilon_j-\epsilon_i)^2=-2\epsilon_i\epsilon_j\); all products of overlapping pairs vanish. Combining (20)--(22), the highest-\(y\) coefficient is exactly
\[
\sigma_p(-1)^p\Delta_p^{2m-4}\mathcal I_{p,m}R.
\tag{23}
\]
The sign \((-1)^p\) comes from differentiating \(R(x-\epsilon)\); every matching leaves \(p-2|M|\) unmatched variables. It is \(1\) for the physical even \(p\).

Since the full shuffle is zero on \(K\), equation (23) gives \(\mathcal I_{p,m}R=0\). Equation (8), used with exponent \(m-1\), and (17) give
\[
D-(m-1)(p-1)=m.
\]
Therefore \(\Delta_p^{-(m-1)}K\subseteq\mathscr R_p\) is \(F_{p,m}\)-stable. The rational theorem forces it to vanish. Thus \(K=0\), proving (1).

Injectivity also holds in every source degree \(0\le k\le p\). If a nonzero \(\alpha\in\Lambda^kV\) were killed by \(C\), choose a nonzero basis coefficient of \(\alpha\) and a disjoint basis wedge \(\beta\) of degree \(p-k\). Such a choice exists since \(N\ge p\), and \(\alpha\wedge\beta\ne0\), while \(C\wedge\alpha\wedge\beta=0\), contradicting (1). There is no incoming boundary in these degrees because \(k<q\).

## Scope and provenance

For \(m=3\), source and target in (1) have equal dimension, recovering the accepted adjacent Laughlin isomorphism at \(N=3q-2\). For \(m>3\), the result supplies an explicit injective family at \(N=m(q-1)+1\). It still concerns only physical degrees \(k\le q-1\). The strict lower window reaches higher physical degrees as \(N\) grows; neither their outgoing kernels modulo incoming boundaries nor full GCW are settled here. This theorem gives no new generic RC range by itself.

The polynomial dependency is the accepted source at SHA-256 `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`. Its Theorem 1 supplies full-ring ideal descent and Section 2 supplies integer-parameter regularity; Section 6 supplies the top Dunkl product and row identity used in (5). Whole-source algebraic verification is recorded in [the uniform algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-uniform-algebraic-review.md), especially Sections 2--5. The paired-confluence dependency has SHA-256 `cc1d22c828764919bfa3f3d3acaa022ecd0693d745f5392fe7b46011daa1a017`; the actual exterior-family convention is recorded in [the family source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-family-and-quintic-certificate.md), SHA-256 `84594c5193e6be6eb196573512b76def730b4179d43b90f086808865001ee77c`.

The matching gauge and rational pole induction were derived by `/root/generic_rc_independent_reset`. `/root` supplied the direct highest-free-coordinate exterior application and observed that the rational theorem holds for every nonzero complex \(m\). `/root/generic_rc_independent_reset/generic_descent_check` and `/root/linear_u_koszul_construction` independently checked the pole coefficient, the all-\(F\) binomial elimination, the Laurent coefficient ring, the matching gauge, and the polynomial endpoint. These are contributor checks; separate whole-source review is still required before canonical promotion.
