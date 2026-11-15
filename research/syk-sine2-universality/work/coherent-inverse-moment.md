# Inverse moments of the coherent norm

Date: 2026-11-15. Status: a finite-dimensional integrability theorem derived in this exploration, pending independent review. Constants may depend on \(N\); no uniform bound on normalized inverse moments is asserted.

## Result

Use \(N=8k+2\ge18\), \(M=\binom N4\), \(\ell=6\binom{N-4}{2}\), and the quantities

\[
F=\tau H^3,\quad R^2=\tau H^2,\quad
W=P_4(H^2)-\frac{F}{R^2}H,\quad X=\tau W^2.
\]

Define the integer

\[
r_N=\left\lceil\frac{\ell M}{\ell+72M}\right\rceil-1
=\frac{N^2}{24}+O(N).
\tag{1}
\]

For every \(p>0\) satisfying

\[
2p<r_N,\qquad 4p<M,
\tag{2}
\]

one has

\[
\boxed{\qquad \mathbb E X^{-p}<\infty.\qquad}
\tag{3}
\]

In particular, every fixed inverse moment exists at all sufficiently large target \(N\). This concerns the norm of a coefficient-space flow, not the boundary density \(c_N\) of the Hamiltonian.

## Angular critical point

Let \(\mathsf T(J)=\sum_AJ_A\mathsf T_A\) be the fully symmetric matching tensor from [quartic contraction](quartic-contraction.md). Its action satisfies

\[
P_4(H^2)=\frac1M\sum_A[\mathsf T(J)J]_AQ_A,
\qquad
F=M^{-3/2}J^\top\mathsf T(J)J.
\]

Put

\[
t(J)=\frac{J^\top\mathsf T(J)J}{|J|^2}.
\]

The radius-free coefficient field from [translation Ward](translation-ward.md) is exactly

\[
V(J)=\frac1{\sqrt M}\bigl[\mathsf T(J)J-t(J)J\bigr],
\qquad |V(J)|^2=MX(J).
\tag{4}
\]

Its zeros on a positive-radius sphere are the critical points of the cubic trace restricted to that sphere. At such a zero \(J\),

\[
\mathsf T(J)J=tJ.
\tag{5}
\]

For a tangent vector \(u\perp J\), tensor symmetry gives
\(D(\mathsf T(J)J)[u]=2\mathsf T(J)u\).
At (5), the derivative of \(t(J)\) in a tangent direction is zero. Hence

\[
DV(J)u=\frac1{\sqrt M}(2\mathsf T(J)-tI)u,
\qquad u\perp J.
\tag{6}
\]

Symmetry of \(\mathsf T(J)\) and (5) make \(J^\perp\) invariant under this shifted operator.

The deterministic contraction theorem proves

\[
\operatorname{Tr}\mathsf T(J)=0,\quad
\|\mathsf T(J)\|_{\rm F}^2=\ell|J|^2,\quad
\|\mathsf T(J)\|_{\rm op}\le6\sqrt2|J|.
\]

Consequently, for every real scalar \(s\),

\[
\operatorname{rank}(\mathsf T(J)-sI)
\ge\frac{\ell M}{\ell+72M}.
\]

Restricting an invariant symmetric operator to \(J^\perp\) removes at most one rank. Applying this with \(s=t/2\) in (6) shows that every angular critical point satisfies

\[
\operatorname{rank}DV|_{J^\perp}\ge r_N.
\tag{7}
\]

No classification of those critical points is required.

## Local integrability

Work first on the coefficient sphere of radius \(\sqrt M\), so \(R=1\). At a zero of \(V\), choose \(r_N\) real components of \(V\) with linearly independent differentials in sphere coordinates. The inverse-function theorem completes these components to local smooth coordinates \((z,w)\), with

\[
z=(V_{i_1},\ldots,V_{i_{r_N}}).
\]

After shrinking the chart, its volume Jacobian is bounded above and below by positive constants. From (4),

\[
X\ge\frac1M|z|^2.
\]

Thus the local integral of \(X^{-p}\) is bounded by a constant times the integral of \(|z|^{-2p}\) in \(r_N\) dimensions, which is finite under \(2p<r_N\).

The critical set is closed in a compact sphere, so finitely many such charts cover it. Outside a smaller union of these charts, \(X\) has a positive minimum. Therefore

\[
\mathbb E_{\rm sph} X^{-p}<\infty
\qquad(2p<r_N).
\tag{8}
\]

All chart constants in this argument can depend on \(N\). The proof supplies integrability, not a uniform estimate of their size.

## Gaussian radius

For a standard Gaussian coefficient vector, write \(J=RU\), with \(U\) uniform on the sphere of radius \(\sqrt M\), \(R=\chi_M/\sqrt M\), and independence. The matrix \(W\) is homogeneous of degree two in the couplings, so

\[
X(RU)=R^4X(U).
\]

When \(M>4p\),

\[
\mathbb ER^{-4p}
=\left(\frac M2\right)^{2p}
\frac{\Gamma(M/2-2p)}{\Gamma(M/2)}<\infty.
\tag{9}
\]

Combining (8) and (9) proves (3).

## Consequence for the Ward identity

The adaptive coherent projector in coefficient space is
\[
P_W=\frac{VV^\top}{MX}.
\]
Its operator norm is at most one where \(X>0\). Its derivatives have polynomial factors in the couplings divided by powers of \(\sqrt X\), together with powers of the nonzero radius. For any fixed derivative order and any fixed integrability exponent, (2) and Gaussian radial moments therefore make the corresponding expressions integrable at sufficiently large \(N\).

This supplies a way to justify the uncut adaptive integration-by-parts identities at each such finite \(N\). One may start with the smooth cutoff \(\chi(X/\epsilon)\) used in translation-ward.md and send \(\epsilon\downarrow0\). The identity
\[
|V\log X|\le6\|H\|
\]
controls its directional derivative. For example, the cutoff derivative in the combined \(T^W/K^W\) identity is bounded by a polynomial factor times \(X^{-1/2}\) on a shrinking set. The inverse moment theorem and dominated convergence remove it. For fixed \(N\), products of nonreal resolvents are bounded; their large deterministic dimension factor does not prevent this passage.

This is not a uniform-in-\(N\) estimate. The theorem does not establish
\(\sup_N\mathbb E(X/y_N)^{-p}<\infty\), nor does it by itself show that a high-probability cutoff can be discarded in a normalized microscopic limit. The later [coherent-cutoff theorem](coherent-cutoff.md) supplies a separate exponential lower tail and direct exceptional-event bound for the bounded projected covariance contractions. That removes their cutoff without requiring uniform normalized inverse moments. General pointwise uncut drift estimates retain the integrability limitation stated here.
