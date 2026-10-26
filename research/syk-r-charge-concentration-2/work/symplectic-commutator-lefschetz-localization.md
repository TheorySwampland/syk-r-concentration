# Lefschetz localization of the actual commutator

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform localization theorem and rank ceiling for actual exterior commutators, awaiting independent review. This does not supply the rank lower bounds required by the proposed pair-incidence argument, or a bounded-nullity coefficient.

The unit entry was reread in full. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Use the notation of the [actual commutator family](symplectic-residual-commutator-boundary.md):

\[
p=2m+1,\qquad \dim H=3p+1=6m+4,
\qquad X=\Lambda^pH,\qquad Y=\Lambda^{2m}H,
\]

\[
L=\omega\wedge-,\qquad
D=L^{m+1}:X\xrightarrow{\sim}\Lambda^{2p+1}H,
\qquad J_a=D^{-1}(\omega a\wedge-).
\]

The nondegenerate alternating pairing is

\[
\Omega(u,v)=\int_H\omega^{m+1}uv.
\]

Filter the actual symbol space by

\[
Y_r=L^{m-r}\Lambda^{2r}H,
\qquad 0\le r\le m.
\tag{1}
\]

**Theorem.** If \(a\in Y_r\), \(b\in Y_s\), and \(R=\max(r,s)\), then

\[
\boxed{[J_a,J_b]\,L^R\Lambda^{p-2R}H=0.}
\tag{2}
\]

With respect to the complete Lefschetz decomposition

\[
X=\bigoplus_{i=0}^{m}L^iP_H^{p-2i},
\]

the commutator has both its source support and its image in

\[
X_{<R}:=\bigoplus_{i=0}^{R-1}L^iP_H^{p-2i}.
\tag{3}
\]

In particular,

\[
\boxed{
\operatorname{rank}[J_a,J_b]
\le\binom{3p+1}{p}-\binom{3p+1}{p-2R}.
}
\tag{4}
\]

For \(R=0\), the sum in (3) is zero and the commutator vanishes.

## Exact exterior calculation

Write

\[
a=L^{m-r}\alpha,\qquad b=L^{m-s}\delta,
\qquad \deg\alpha=2r,\quad\deg\delta=2s.
\]

For \(u=L^Rv\), where \(\deg v=p-2R\), one has

\[
J_a u
=D^{-1}L^{m-r+1}\alpha L^Rv
=L^{R-r}\alpha v.
\tag{5}
\]

The last equality follows by applying the genuine isomorphism \(D\); its proposed inverse image has degree \(p\). Similarly,

\[
\begin{aligned}
J_bJ_a u
&=D^{-1}L^{m+1+R-r-s}\delta\alpha v,\\
J_aJ_b u
&=D^{-1}L^{m+1+R-r-s}\alpha\delta v.
\end{aligned}
\tag{6}
\]

All exponents in (5)–(6) are nonnegative. Since \(\alpha\) and \(\delta\) have even degree, they commute. This proves (2).

Each \(J_a\) is \(\Omega\)-self-adjoint, so its commutator is \(\Omega\)-skew-adjoint. Its image is therefore orthogonal to its forced kernel in (2). The Lefschetz primitive summands are mutually orthogonal for \(\Omega\), and

\[
L^R\Lambda^{p-2R}H
=\bigoplus_{i=R}^{m}L^iP_H^{p-2i}.
\]

This gives (3). Lefschetz injection in degree \(p-2R\) identifies the dimension of the forced kernel with \(\binom{3p+1}{p-2R}\), proving (4).

## Consequence for incidence

For the quadratic-symbol sector \(Y_1=\omega^{m-1}\Lambda^2H\), every pair commutator is supported entirely on the top primitive representation \(P_H^p\). For arbitrary symbols in \(Y=Y_m\), every commutator annihilates \(\omega^mH\).

More generally, the quadratic function

\[
\beta\longmapsto\Omega(\beta,[J_a,J_b]\beta)
\]

depends only on the projection of \(\beta\) to (3). This follows from both the kernel and image statements, and retains the actual operators and shared coefficient.

For the full symbol space, this gives the exact invariance

\[
S_{\beta+\omega^m\ell}=S_\beta
\qquad(\ell\in H).
\]

It also has a direct coordinate meaning: in
\(\eta=\omega\beta+z\omega^{m+1}\), replacing \(\beta\) by \(\beta+\omega^m\ell\) replaces the transverse coordinate \(z\) by \(z+\ell\). Thus the full Schur family descends to the coefficient quotient \(\Lambda^pH/\omega^mH\).

These are rank ceilings on specified symbol strata. They do not prove a matching rank lower bound or determine the locus of genuinely commuting pairs. In particular, commutativity for two symbols in \(\Lambda^{2m}P\), with \(P\) a Lagrangian half, was not established in this pass. Neither common algebra generation nor the support calculation above resolves that question or the moving Schur radical.
