# Saturated quadratic moments and a finite set of stabilizer types

Date: 2026-11-15. Status: the equality-case consequences below are established algebraically. They do not classify the spinor fibers or prove a new density bound. The batch stopped at Owner's compute limit; no further classification or certificate search was run.

## The equality stabilizer

The all-state argument in [rank-zero Clifford geometry](rank-zero-clifford.md) proves that every quartic-flat state satisfies

\[
\|\mu_2\|^2=\sum_{i<j}\langle\psi,-i\gamma_i\gamma_j\psi\rangle^2\le1.
\]

Assume equality. With the same sign convention, the quadratic operator

\[
B=-i\sum_{i<j}\mu_{ij}\gamma_i\gamma_j
\]

satisfies

\[
B\psi=\psi,\qquad
\sum_{i<j}\mu_{ij}^2=1.
\tag{1}
\]

After a Spin rotation, write

\[
B=\sum_{j=1}^{n}a_jZ_j,\qquad
Z_j=-i\gamma_{2j-1}\gamma_{2j},\qquad
\sum_j a_j^2=1,\qquad n=N/2.
\tag{2}
\]

Signs compatible with the chosen orientation can remain in the \(a_j\); nothing below requires all of them to be nonnegative.

The coefficient norm is unchanged by the Spin rotation. The quadratic moment vector in these coordinates is diagonal, so

\[
\langle Z_j\rangle_\psi=a_j.
\tag{3}
\]

For distinct \(i,j\), \(Z_iZ_j\) is quartic and therefore

\[
\langle Z_iZ_j\rangle_\psi=0.
\tag{4}
\]

## Finite rational coefficient lists

Measure the commuting operators \(Z_1,\ldots,Z_n\) in the state \(\psi\), and denote the random sign vector by \(S\in\{\pm1\}^n\). Its support lies in the appropriate parity half of the sign cube. Equations (1)–(4) imply

\[
a\cdot S=1\ \text{almost surely},\qquad
\mathbb ES=a,\qquad
\mathbb E SS^\top=I_n.
\tag{5}
\]

In particular, the sign vectors with positive probability span all of \(\mathbb R^n\). Otherwise a nonzero vector \(b\) orthogonal to that support would obey

\[
0=\mathbb E(b\cdot S)^2=|b|^2.
\]

Choose \(n\) linearly independent sign vectors from the support, and place them in the rows of an invertible sign matrix \(M\). Then

\[
Ma=\mathbf1,\qquad
\boxed{a=M^{-1}\mathbf1.}
\tag{6}
\]

Thus \(a\) is rational and belongs to a finite set determined solely by \(n\). This conclusion does not depend on the nonzero amplitudes or phases of \(\psi\). Permuting the \(a_j\) and imposing the usual Spin orientation convention can only reduce the finite set of canonical lists.

Equation (6) is a necessary finite-type classification, not a sufficient state construction. A candidate list must still satisfy the unit-norm condition, the probability constraints in (5), the full off-diagonal quartic-flatness equations, and the existence of a pure state with those properties.

The two-sign probabilities give the additional necessary inequalities

\[
\mathbb P(S_i=\varepsilon,S_j=\delta)
=
\frac14(1+\varepsilon a_i+\delta a_j)\ge0,
\]

hence

\[
|a_i|+|a_j|\le1
\qquad(i\ne j).
\tag{7}
\]

If \(q\) is a common positive denominator for the entries of \(a\), it can be chosen to divide \(|\det M|\). Hadamard's determinant bound gives

\[
q\le n^{n/2}.
\tag{8}
\]

This bound is crude but uniform at fixed \(N\).

## An actual quartic annihilator with a controlled nonresonant gap

Because the \(Z_j\) commute and square to the identity,

\[
\boxed{
B^2-I=2\sum_{i<j}a_i a_jZ_iZ_j\in\mathcal V_4,
\qquad
(B^2-I)\psi=0.
}
\tag{9}
\]

It is zero as an operator precisely when at most one \(a_j\) is nonzero, in which case its nonzero entry is \(\pm1\). This is the decomposable two-form case.

Otherwise (9) is a nonzero actual quartic annihilator. Its eigenvalue at a sign configuration \(s\) is

\[
(a\cdot s)^2-1.
\tag{10}
\]

Using (8), every nonzero value in (10) has magnitude at least

\[
q^{-2}\ge n^{-n}.
\tag{11}
\]

Indeed, \(a\cdot s=u/q\) for an integer \(u\), and the numerator \(u^2-q^2\), when nonzero, has absolute value at least one.

The remaining kernel is the union of the \(B=1\) and \(B=-1\) eigenspaces within the selected parity block. It can be large. Adding a large multiple of \(B^2-I\) to another annihilating Hamiltonian controls the complement of these resonant sectors, but neither simplicity nor a high-Hessian-rank witness follows without controlling the compressed Hamiltonian inside them. No such control was established in this batch.

## The complete annihilator respects the quadratic weights

Conjugation by \(e^{itB}\) preserves the actual quartic coefficient space because \(B\) is quadratic. Equation (1) also gives

\[
e^{itB}H e^{-itB}\psi=0
\qquad(H\in\mathcal A_\psi).
\tag{12}
\]

Thus the complete real annihilator is invariant under this orthogonal coefficient-space action.

In the complexified quartic space, decompose

\[
H=\sum_\omega H_\omega,\qquad
[B,H_\omega]=\omega H_\omega.
\tag{13}
\]

Then

\[
B(H_\omega\psi)=(1+\omega)H_\omega\psi.
\]

Different weights land in orthogonal \(B\)-energy spaces. Therefore

\[
H\psi=0
\quad\Longleftrightarrow\quad
H_\omega\psi=0\ \text{for every }\omega.
\tag{14}
\]

For a Hermitian \(H\), the terms satisfy \(H_{-\omega}=H_\omega^\dagger\). Pairing opposite weights gives the corresponding real orthogonal decomposition of the complete annihilator. In particular, the condition of annihilating \(\psi\) does not require cancellations between different quadratic weights.

In the canonical coordinates (2), a quartic flips zero, two, or four occupation signs. Its possible weights are consequently

\[
\omega
=
2\sum_{j\in F}\varepsilon_j a_j,
\qquad |F|\in\{0,2,4\},\quad \varepsilon_j\in\{\pm1\},
\tag{15}
\]

for the flips allowed by that quartic. Since (6) gives only finitely many coefficient lists, the saturated quadratic stabilizer has only finitely many possible weight patterns at each fixed \(N\).

This yields an exact decomposition of the actual coefficient geometry. It does not supply a density estimate inside each weight sector.

## What remains pending

The established equality-case result is a finite set of rational quadratic-stabilizer types, together with the actual quartic annihilator (9), a nonresonant gap, and the complete-annihilator weight decomposition (14).

The spinor fibers within a fixed type remain unclassified. In particular, the finite list of \(a\)'s does not imply finitely many spinor orbits, and it does not imply that every saturated state is equivalent to a parity pair tensored with a real core. No rank-zero exclusion, universal same-state high-rank witness, or global finite-density conclusion follows from the current argument.
