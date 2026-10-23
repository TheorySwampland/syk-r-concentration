# Obstruction to a six-variable middle lift

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform algebraic obstruction to the coefficient family below, not independently reviewed. It excludes a natural recursive witness construction for the middle symplectic map. It is not a counterexample to generic middle injectivity or to RC.

The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, numerical rank calculation, or enumeration was used. The argument uses the exact coefficient invariance of the middle operator from [the Lefschetz-center note](cohomology-lefschetz-center.md#actual-primitive-model).

## Recursive family

Let

\[
q=2s+3\ge5,\qquad \dim W=3q-1,
\]

and fix a symplectic two-form \(\omega\) on \(W\). Let \(U\) be a six-dimensional space with symplectic two-form \(\eta\), and put

\[
V=W\oplus U,\qquad
\Omega=\omega+\eta,\qquad
Q=q+2,\qquad
\dim V=3Q-1.
\]

The new middle multiplier is

\[
D=\Omega^{s+1}.
\]

Choose an old coefficient \(\beta\in\Lambda^qW\), a scalar \(a\), a two-form \(E_U\in\Lambda^2U\), and arbitrary odd forms \(\alpha_j\in\Lambda^jU\) for \(j=1,3,5\). Consider the actual new coefficient

\[
\boxed{\quad
C=\beta(a\omega+E_U)
+\alpha_1\omega^{s+2}
+\alpha_3\omega^{s+1}
+\alpha_5\omega^s
\in\Lambda^QV.
\quad}
\tag{1}
\]

This family uses one old odd coefficient, an arbitrary quadratic multiplier on the six added variables, and every odd form on those variables multiplied by the power of the old symplectic form required by total degree. The quadratic multiplier need not be proportional to \(\eta\).

On the new primitive parameter space \(B=\Lambda^{Q-2}V=\Lambda^qV\), define

\[
S_C(b)=C D^{-1}(Cb).
\tag{2}
\]

The inverse is the actual ambient Lefschetz isomorphism

\[
D:\Lambda^{Q+1}V\xrightarrow{\sim}\Lambda^{2Q-2}V.
\]

The fixed forced kernel is \(DV\), of dimension \(\dim V\).

**Theorem.** If \(a\ne0\) and \(\beta\notin\omega^{s+1}W\), then

\[
\boxed{\qquad \dim\ker S_C\ge\dim V+1.\qquad}
\tag{3}
\]

If \(a=0\), then without any condition on \(\beta\),

\[
\boxed{\quad
\dim\ker S_C
\ge\dim V+14\binom{3q-1}{q-4}.
\quad}
\tag{4}
\]

Every old coefficient on the accepted lower-gap open satisfies \(\beta\notin\omega^{s+1}W\). Therefore no coefficient in (1), starting from such an old coefficient, can give the desired minimal corank \(\dim V\) for the new middle operator. This conclusion holds even if a member of the new family itself lies on a lower-gap open.

## Exact quotient reduction

Put \(r=s+1\), and define

\[
\begin{aligned}
\Gamma&=\omega\alpha_1+\alpha_3-r\eta\alpha_1\in\Lambda^3V,\\
\tau&=\alpha_5-r\eta\alpha_3+\binom{r+1}{2}\eta^2\alpha_1
\in\Lambda^5U.
\end{aligned}
\tag{5}
\]

The following is a literal exterior identity:

\[
\boxed{\qquad
C-D\Gamma=\beta(a\omega+E_U)+\omega^s\tau.
\qquad}
\tag{6}
\]

To verify it, expand \((\omega+\eta)^r\Gamma\). Any term with \(U\)-degree greater than six vanishes. Thus only the displayed terms survive, and

\[
\begin{aligned}
D\Gamma
={}&\alpha_1\omega^{r+1}+\alpha_3\omega^r\\
&+\omega^{r-1}
\left(r\eta\alpha_3+
\left[\binom r2-r^2\right]\eta^2\alpha_1\right).
\end{aligned}
\]

Since \(r^2-\binom r2=\binom{r+1}{2}\), this is (6).

The middle operator is unchanged by this reduction:

\[
S_{C-D\Gamma}=S_C.
\tag{7}
\]

For completeness, the general identity follows by expanding

\[
(C+D\gamma)D^{-1}\bigl((C+D\gamma)b\bigr).
\]

The inverse sends \(D\gamma b\) to \(\gamma b\). The cross terms are \(C\gamma b+\gamma Cb=0\), since \(C\) and \(\gamma\) are odd, and the last term is \(D\gamma^2b=0\). No cohomology or lower-gap assumption is used in (7).

## Hidden odd factor

Suppose \(a\ne0\), and put

\[
b_0=\beta+a^{-1}\omega^{s-1}\tau\in\Lambda^qV.
\tag{8}
\]

The exponent is nonnegative because \(q\ge5\). Since \(E_U\tau\) has \(U\)-degree seven, it vanishes. Consequently (6) factors exactly as

\[
\boxed{\qquad
C-D\Gamma=(a\omega+E_U)b_0.
\qquad}
\tag{9}
\]

The form \(b_0\) has odd degree, so \(b_0^2=0\). It follows that

\[
(C-D\Gamma)b_0=0,
\qquad S_C(b_0)=0
\tag{10}
\]

by (7).

If \(b_0\) belonged to \(DV\), comparison of its component of \(U\)-degree zero would give

\[
\beta=\omega^{s+1}v\qquad\text{for some }v\in W.
\]

This contradicts the hypothesis in (3), proving that \(b_0\) is an additional kernel vector. If \(\beta\) has the lower gap, this hypothesis is automatic: a nonzero coefficient of the form \(\omega^{s+1}v\) is annihilated by the nonzero one-form \(v\).

The factorization concerns the representative \(C-D\Gamma\), rather than asserting that the original coefficient \(C\) itself factors. The exact invariance (7) transfers the obstruction to the actual operator of \(C\).

## Pure added-variable kernel

Suppose \(a=0\), and define

\[
Z=\ker\!\left(E_U:\Lambda^4U\longrightarrow\Lambda^6U\right).
\]

The target is one-dimensional, so \(\dim Z\ge14\). Every \(z\in Z\) annihilates both terms on the right of (6): one has \(E_Uz=0\), while \(\tau z=0\) for degree reasons. Hence

\[
Z\otimes\Lambda^{q-4}W
\subseteq\ker S_{C-D\Gamma}=\ker S_C.
\tag{11}
\]

This subspace has pure \(U\)-degree four and is disjoint from \(DV\). Indeed, if \(D(v_W+v_U)\) had only \(U\)-degree four, its degree-zero component would force

\[
\omega^{s+1}v_W=0.
\]

Ambient Lefschetz injectivity on \(W\) gives \(v_W=0\). The degree-one component then gives \(\omega^{s+1}v_U=0\), so \(v_U=0\) as well. Adding the dimensions of (11) and the forced kernel proves (4).

## Scope

The obstruction excludes the whole family (1) as a recursive minimal-corank witness, uniformly for an old odd degree \(q\ge5\). It does not analyze the initial passage from old degree three to degree five, where the factor in (8) would require a negative symplectic exponent.

A successful induction must therefore add coefficients beyond (1), such as new old-variable odd forms independent of \(\beta\), or mixed forms that couple old and added variables beyond the displayed symplectic powers. No sufficiency claim is made for these changes. The exact middle problem for an unrestricted coefficient remains open.
