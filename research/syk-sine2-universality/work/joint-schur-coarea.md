# Joint Schur normalization and energy coarea

Research date: 2026-11-15. Status: the exact finite-regulator criterion, compression bound, and pivot-root cancellation below are derived, pending independent review. The remaining balanced-root average is not bounded here.

## Joint normalization of the actual Schur complement

Use the paired-sector decomposition

\[
H=
\begin{pmatrix}
B_+&V\\
V^*&B_-
\end{pmatrix},
\qquad
B_+=tI+B_{0,+},\quad
B_-=-tI+B_{0,-},
\quad t\sim N(0,M^{-1}),
\]

with sector dimension \(d=D/2\). Put \(z=E+i\eta\),

\[
R=(B_--z)^{-1},
\qquad
L=VR,
\qquad
Z_\eta=I+LL^*.
\]

The Schur complement has the exact form

\[
S(z)=B_+-z-VRV^*
=K_\eta-i\eta Z_\eta,
\]

where

\[
K_\eta
=
B_+-E-
V(B_--E)\bigl[(B_--E)^2+\eta^2I\bigr]^{-1}V^*.
\]

Define the Hermitian normalized Schur matrix

\[
F_\eta
=
Z_\eta^{-1/2}K_\eta Z_\eta^{-1/2}.
\tag{1}
\]

Then

\[
G_{++}(z)
=
Z_\eta^{-1/2}(F_\eta-i\eta)^{-1}Z_\eta^{-1/2}.
\tag{2}
\]

This normalization keeps the actual relation between the Hermitian self-energy and its absorption. It does not replace the latter by an arbitrary positive matrix.

## Large bare-pole terms cancel under normalization

Set \(C=Z_\eta^{-1/2}\) and \(J=CL\). Then

\[
CC^*+JJ^*=I.
\]

Since \(\operatorname{Re}(VRV^*)=L(B_--E)L^*\),

\[
F_\eta
=
[C,J]
\begin{pmatrix}
B_+-E&0\\
0&-(B_--E)
\end{pmatrix}
[C,J]^*.
\tag{3}
\]

The row operator \([C,J]\) is a coisometry. Consequently

\[
\boxed{\quad
\|F_\eta\|
\le
\max\{\|B_+-E\|,\|B_--E\|\},
\quad}
\tag{4}
\]

uniformly in \(\eta>0\) and in \(V\). The potentially large real self-energy near a bare pole disappears from this norm bound.

Conditioning on \(B_-,V,t\) and the shared overlap-zero coefficients leaves \(W_+\) independent. In this conditioning, \(F_\eta\) is the congruenced noise \(CW_+C\) plus its correlated compression offset. The factor \(C\) can be ill-conditioned, but the offset cannot be chosen independently of it.

The bound also has a useful size dependence. The bare blocks are Gaussian Pauli sums of total variance

\[
v_N=\frac{1+\binom q4+6\binom q2}{M}\le1,
\qquad q=N-4.
\]

Their even trace moments are at most
\(d(2k-1)!!\,v_N^k\), by Gaussian pairing and the absolute bound one on each scalar commutation sign. Taking \(k\) of order \(\log(2d)+p\) gives, for \(p\ge1\),

\[
\sup_{\eta>0}
\bigl\|\|F_\eta\|\bigr\|_{L^p}
\le
|E|+C\sqrt{v_N(\log(2d)+p)}.
\tag{5}
\]

Thus these normalized offsets have uniform-in-regulator polynomial moments of order \(O_p(\sqrt N)\). This is a norm statement, not a bound on their density near zero.

## Exact positive comparison with the full Poisson trace

Define, for a fixed realization,

\[
A_\eta=\operatorname{Im}\operatorname{Tr}R,
\qquad
B_\eta=\operatorname{Im}\operatorname{Tr}(F_\eta-i\eta)^{-1},
\qquad
T_\eta=\operatorname{Im}\operatorname{Tr}(H-z)^{-1}.
\]

Block inversion gives

\[
\operatorname{Tr}(H-z)^{-1}
=
\operatorname{Tr}R+
\operatorname{Tr}(I+VR^2V^*)G_{++}.
\]

Because

\[
I+VR^2V^*
=
Z_\eta+2i\eta LRL^*,
\]

and \(\operatorname{Tr}Z_\eta G_{++}=\operatorname{Tr}(F_\eta-i\eta)^{-1}\),

\[
T_\eta
=
A_\eta+B_\eta+
2\eta\,\operatorname{Re}\operatorname{Tr}
\bigl(RL^*G_{++}L\bigr).
\tag{6}
\]

The last term has the useful bound

\[
\left|
2\eta\,\operatorname{Re}\operatorname{Tr}
(RL^*G_{++}L)
\right|
\le2\sqrt{A_\eta B_\eta}.
\tag{7}
\]

Indeed, \(CL\) is a contraction, so

\[
\|L^*G_{++}L\|_{\rm F}
=
\|(CL)^*(F_\eta-i\eta)^{-1}(CL)\|_{\rm F}
\le\|(F_\eta-i\eta)^{-1}\|_{\rm F}.
\]

Use Hilbert–Schmidt Cauchy–Schwarz and
\(A_\eta=\eta\|R\|_{\rm F}^2\),
\(B_\eta=\eta\|(F_\eta-i\eta)^{-1}\|_{\rm F}^2\).

It follows that

\[
T_\eta\le2(A_\eta+B_\eta),
\qquad
B_\eta\le2(T_\eta+A_\eta).
\tag{8}
\]

The bare block has its independent scalar Gaussian shift, so

\[
\frac1{\pi d}\mathbb E A_\eta
\le
\|\phi_{1/M}\|_\infty
=
\sqrt{\frac M{2\pi}}
\]

uniformly in \(E,\eta\).

For the normalized averages

\[
C_H=\frac{\mathbb E T_\eta}{\pi D},
\qquad
C_-=\frac{\mathbb E A_\eta}{\pi d},
\qquad
C_F=\frac{\mathbb E B_\eta}{\pi d},
\]

equation (8) reads

\[
C_H\le C_-+C_F,
\qquad
C_F\le4C_H+2C_-.
\tag{9}
\]

Therefore the missing fixed-\(N\) uniform central Poisson bound for the full model is equivalent to

\[
\boxed{\qquad
\sup_{0<\eta\le1}
\frac1{\pi d}\mathbb E
\operatorname{Tr}
\frac{\eta}{F_\eta(0)^2+\eta^2I}<\infty.
\qquad}
\tag{10}
\]

Unlike a negative moment of absorption alone, (10) retains the joint Hermitian and imaginary Schur law. The matrix \(F_\eta\) depends on the regulator; it is not a new fixed Gaussian ensemble. Formula (9), rather than a presumed convergence of its law, is the justification for this criterion.

## Energy coarea on a real bare gap

Now fix a real energy \(E\notin\operatorname{spec}B_-\). The real Schur complement and its energy Jacobian are

\[
S_0(E)=B_+-E-V(B_--E)^{-1}V^*,
\]

\[
Z_0(E)=I+V(B_--E)^{-2}V^*.
\]

They satisfy

\[
\partial_E S_0(E)=-Z_0(E)<0.
\tag{11}
\]

If \(S_0(E)u=0\) with \(\|u\|=1\), the corresponding full eigenvector is proportional to

\[
\begin{pmatrix}
u\\
-(B_--E)^{-1}V^*u
\end{pmatrix},
\]

whose squared norm is \(\langle u,Z_0u\rangle\). Consequently the local spectral counting measure has the energy-coarea form

\[
\sum_{\lambda\in\operatorname{spec}H}\delta(E-\lambda)
=
\operatorname{Tr}\bigl[Z_0(E)\,\delta(S_0(E))\bigr]
\tag{12}
\]

on intervals avoiding bare poles, with multiplicity. Each Schur zero has slope
\(-\langle u,Z_0u\rangle\); the factor \(Z_0\) cancels that slope.

The normalized real matrix
\(F_0(E)=Z_0(E)^{-1/2}S_0(E)Z_0(E)^{-1/2}\)
has energy derivative \(-1\) on each normalized zero mode. Derivatives of \(Z_0^{-1/2}\) do not contribute on the zero space. This is the real-energy interpretation of the joint normalization in (1).

Bare poles do not create additional full eigenvalues. The inertia identity

\[
n_-(H-E)=n_-(B_--E)+n_-(S_0(E))
\]

shows how a jump of the bare count is canceled by the corresponding Schur jump. Common eigenvalues require separate bookkeeping, but they are nongeneric in the actual Gaussian family. No unweighted determinant singularity is being counted in (12).

## The pivot Jacobian cancels large bare-pole weights

Retain the actual opposite scalar shifts
\(B_\pm=\pm tI+B_{0,\pm}\). At fixed \(E\) on a bare gap,

\[
\partial_t S_0(E,t)
=
I-V(B_--E)^{-2}V^*
=
2I-Z_0.
\tag{13}
\]

For a simple zero with unit Schur vector \(u\), put

\[
w=\|(B_--E)^{-1}V^*u\|^2.
\]

Combining (11) and (13), implicit differentiation gives the exact full-eigenvalue derivative

\[
\lambda'(t)=\frac{1-w}{1+w}.
\tag{14}
\]

This equals the difference of the two normalized sector weights. The pivot-coarea contribution of such a root is

\[
\phi_{1/M}(t)\frac{1+w}{|1-w|}.
\tag{15}
\]

Thus the large \(Z_0\) factor near a bare pole is not automatically dangerous. If \(w\to\infty\), the ratio in (15) tends to one. The same is true as \(w\to0\). Only nearly balanced sector weights, \(w\approx1\), produce a large pivot Jacobian.

For example,

\[
w\le\frac12\quad\text{or}\quad w\ge2
\quad\Longrightarrow\quad
\frac{1+w}{|1-w|}\le3.
\tag{16}
\]

This is a genuine joint cancellation between the energy normalization and the pivot derivative, not an estimate of inverse absorption.

## An unconditional bound for the unbalanced contribution

For any fixed remaining coefficients, \(\det(H(t)-EI)\) is a degree-\(D\) polynomial in \(t\), with nonzero leading coefficient \(\det P\). It has at most \(D\) real roots counting multiplicity.

Apply one-dimensional area coarea to the analytic eigenvalue branches, restricted to those points where their two sector weights lie outside the open interval \((1/3,2/3)\). On this set, (14) gives \(|\lambda'(t)|\ge1/3\). Therefore, for every interval \(I\),

\[
\frac1D\mathbb E_t
\sum_j
\mathbf1_I(\lambda_j(t))
\mathbf1_{\{\text{sector weights unbalanced}\}}
\le
3\sqrt{\frac M{2\pi}}\,|I|.
\tag{17}
\]

This bound is uniform in all conditioned remainder coefficients. Pure-sector states are included by the direct derivative formula \(\lambda'=\langle P\rangle=\pm1\), even where a chosen Schur chart is unavailable.

The remaining mean measure is precisely the contribution from balanced roots. For almost every energy, its density has the coarea expression

\[
\frac1D\mathbb E_{\rm remaining}
\sum_{\substack{t:\ E\in\operatorname{spec}H(t)\\
\text{regular root},\ 1/2<w<2}}
\phi_{1/M}(t)\frac{1+w}{|1-w|}.
\tag{18}
\]

A central linear-mass bound for (18), together with (17), is sufficient and necessary for the missing central linear-mass bound up to the explicit unbalanced constant. A pointwise density claim at the single energy zero is not inferred from this almost-everywhere coarea formula.

## What a balanced root near a bare pole must satisfy

Let

\[
\Pi_\delta
=
\mathbf1_{[E-\delta,E+\delta]}(B_-).
\]

At a real Schur zero,

\[
w
\ge
\delta^{-2}\|\Pi_\delta V^*u\|^2.
\]

Hence a balanced root with \(w\le2\) necessarily obeys

\[
\|\Pi_\delta V^*u\|
\le\sqrt2\,\delta.
\tag{19}
\]

A large projected coupling to a nearby bare resonance drives the eigenvector into an unbalanced sector and places it in the uniformly bounded contribution (17). A potentially singular balanced root close to a bare pole must instead have a correspondingly weak resonant projection.

This identifies where the actual Gaussian coupling estimates could enter: they must control (19) jointly with the Schur-zero condition and the selection of \(u\). The earlier unweighted or bare-vector estimates do not establish that joint event bound. Narrow resonant projections can be empty, and \(u\) is selected by the same couplings being estimated.

## The balanced critical set is genuinely present

The exact certificates in [stabilizer rank witness](stabilizer-rank-witness.md) prove quartic-flat simple-zero Hamiltonians at \(N=26\). The [Reed–Muller rank lift](rm32-rank-lift.md), combined with Golay block sums, supplies such witnesses at every target \(N=8k+2\) with \(k\ge6\).

For any quartic pivot \(P\), their normalized zero eigenvector \(\Psi\) satisfies

\[
\langle\Psi,P\Psi\rangle=0,
\qquad
\|\Pi_+\Psi\|^2=\|\Pi_-\Psi\|^2=\frac12.
\]

Every full quartic coefficient derivative vanishes as well. Thus a uniform exclusion of balanced critical roots, or a uniform positive lower bound on the full coefficient gradient there, is false inside the actual model at all sufficiently large target sizes.

Where the chosen bare block is invertible, the corresponding Schur value is \(w=1\). Bare-block invertibility for a particular certified witness and chosen pivot is not asserted here. The full sector-weight balance does not require it.

These witnesses have additional proved local integrability mechanisms; their existence is not evidence of density divergence. Their role here is to show that the remaining average in (18) cannot be removed by assuming all balanced roots are transverse.

## Remaining step

The normalized Schur matrix has no bare-pole norm blowup and has uniformly controlled Gaussian norm moments. Its Poisson trace gives the exact all-regulator criterion (10). At real roots, the pivot coarea removes the large energy Jacobian except in the balanced-sector regime, and (19) describes the additional weak-coupling event required near a bare pole.

No estimate for the balanced-root average (18), or equivalently for (10), is proved here. The remaining difficulty is a joint spectral and adapted-vector probability, rather than an unconditional inverse-damping moment.
