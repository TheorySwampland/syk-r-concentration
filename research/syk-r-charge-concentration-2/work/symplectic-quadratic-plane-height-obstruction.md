# A fixed-symbol obstruction to complete-intersection height

Date: 2026-10-27. Author: Lacia research team.

Status: an exact factorization of the full actual scalar equations for a quadratic-plane symbol, with an explicit common-zero linear subspace. Its codimension is strictly smaller than the number of independent equations. No exact height, component classification, or generic endpoint obstruction is asserted.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Let

\[
p=2m+1,\qquad m\ge2,\qquad
\dim H=6m+4,
\qquad X=\Lambda^pH,
\qquad Y=\Lambda^{p-1}H.
\]

Split off a symplectic plane:

\[
H=\langle e,f\rangle\oplus H',\qquad
z=ef,\qquad \omega=z+\omega'.
\]

Retain the actual operators and alternating form

\[
J_a=(\omega^{m+1}\wedge-)^{-1}(\omega a\wedge-),
\qquad
\Omega(u,v)=\int_H\omega^{m+1}uv,
\]

\[
S_\beta(a,b)=\Omega(J_a\beta,J_b\beta).
\]

Fix the nonprincipal symbol

\[
\boxed{a=z\omega^{m-1}.}
\tag{1}
\]

**Theorem.** The full coefficient zero set

\[
Z_a=\{\beta\in X:S_\beta(a,b)=0\text{ for every }b\in Y\}
\]

contains a linear subspace of codimension

\[
\boxed{
\rho_m=\dim P_{H'}^p
=\binom{6m+2}{2m+1}-\binom{6m+2}{2m-1}
=\frac{m+1}{3m+2}\dim X.
}
\tag{2}
\]

In particular,

\[
\boxed{\operatorname{codim}_X Z_a\le\rho_m<\dim Y-2.}
\tag{3}
\]

By the [same-level centralizer theorem](symplectic-same-level-centralizer.md), the full scalar equation space has dimension exactly \(\dim Y-2\). It therefore does not form a regular sequence for this actual symbol.

## Exact coefficient decomposition

Every coefficient has a unique decomposition

\[
\beta=P+\omega'\gamma+eu+fv+zw,
\tag{4}
\]

where

\[
P\in P_{H'}^p,
\qquad
\gamma,w\in\Lambda^{p-2}H',
\qquad
u,v\in\Lambda^{p-1}H'.
\]

Uniqueness follows from the complementary Lefschetz decomposition and injection by \(\omega'\) in degree \(p-2\).

The actual operator at (1) has the simple formula

\[
\boxed{J_a\beta=\frac{P}{m+1}+z\gamma.}
\tag{5}
\]

Indeed, \(\omega a=z(\omega')^m\) kills the last three components in (4). Also,

\[
\omega^{m+1}=(\omega')^{m+1}
 +(m+1)z(\omega')^m.
\]

The symplectic rank of \(H'\) is \(3m+1\), so \((\omega')^{m+1}P=0\). Multiplying the right side of (5) by \(\omega^{m+1}\) gives

\[
z(\omega')^mP+z(\omega')^{m+1}\gamma,
\]

which is exactly \(\omega a\beta\). The ambient Lefschetz isomorphism proves (5).

Define

\[
A=\omega'\gamma+eu+fv+z\bigl(w-(m+1)\gamma\bigr).
\tag{6}
\]

Since \(P\) and \(\gamma\) have odd degree, their squares vanish, while the products of \(z\) with the \(e\)- and \(f\)-components vanish. Expanding (4)–(5) therefore gives the exact factorization

\[
\boxed{\beta(J_a\beta)=\frac{AP}{m+1}.}
\tag{7}
\]

The transformation \((P,\gamma,u,v,w)\mapsto(P,A)\) is invertible and linear. More precisely, let

\[
E=\omega'\Lambda^{p-2}H'
\oplus e\Lambda^{p-1}H'
\oplus f\Lambda^{p-1}H'
\oplus z\Lambda^{p-2}H'.
\]

Then \(X=P_{H'}^p\oplus E\), and (6) is an invertible linear reparametrization of the \(E\)-coordinates, changing only \(w\) to \(w-(m+1)\gamma\).

## The entire scalar equation system

Self-adjointness of \(J_b\) for \(\Omega\) gives

\[
\begin{aligned}
S_\beta(a,b)
&=\Omega(J_bJ_a\beta,\beta)\\
&=\int_H\omega b(J_a\beta)\beta\\
&=-\frac1{m+1}\int_H\omega bAP.
\end{aligned}
\tag{8}
\]

The degree of \(\omega AP\) is \(2p+2\), complementary to the degree \(p-1\) of \(b\) in \(H\). Perfect exterior pairing therefore shows that all the full radical equations are equivalent to

\[
\boxed{\omega AP=0.}
\tag{9}
\]

Thus the entire actual quadric system becomes bilinear in the independent coordinates \((P,A)\in P_{H'}^p\oplus E\). In particular, it vanishes identically on

\[
\boxed{\{P=0\}=E\subset X,}
\tag{10}
\]

which has codimension \(\rho_m\). It also vanishes on \(\{A=0\}\), but the first subspace supplies the smaller codimension in the range used here. Neither subspace is asserted to be an irreducible component of \(Z_a\).

## Comparison with the number of equations

Put \(b_X=\dim X=\binom{6m+4}{2m+1}\). Elementary binomial identities give

\[
\rho_m=b_X\frac{m+1}{3m+2},
\qquad
\dim Y=b_X\frac{2m+1}{4m+4}.
\]

Their difference is

\[
\dim Y-\rho_m
=b_X\frac{2m^2-m-2}{4(m+1)(3m+2)}>2
\qquad(m\ge2).
\tag{11}
\]

For example, uniformly in that range the fraction is at least \(1/24\), while \(b_X\ge\binom{6m+4}{2}\ge120\). This verifies the strict inequality without an exterior instance or rank calculation.

Equations (10)–(11) prove (3). The independent equation count \(\dim Y-2\) therefore exceeds the actual common-zero codimension by a quantity that grows with \(m\).

## Consequence for stratification

The coefficient dependence is explicit and cannot be replaced by a generic collection of \(\dim Y-2\) quadrics. The fixed symbol (1) lies on a small symplectic orbit, so its failure to give a complete intersection does not establish a generic radical direction. Previous mixed-equation incidence already excludes this nonprincipal quadratic family from the generic full radical.

The calculation isolates the needed distinction: full centralizer control determines the number of independent equations, while a full-radical proof must also compare their actual height with the dimension of the symbol stratum on which such a factorization occurs. No conclusion about the remaining highest-symbol strata follows solely from this example.
