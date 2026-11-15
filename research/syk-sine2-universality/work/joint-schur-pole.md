# Joint Schur cancellation at a bare pole

Date: 2026-11-15. Status: exact pole identities, an actual-model directional average, and a comparison-model Wegner theorem are derived, pending independent review. They do not bound the full SYK resolvent trace.

## Actual bare-pole cancellation

Use the actual block decomposition

\[
H=\begin{pmatrix}B_+&V\\V^*&B_-\end{pmatrix},
\qquad
G_{++}(z)=\left[B_+-z-V(B_--z)^{-1}V^*\right]^{-1},
\]

with \(z=E+i\eta\), \(\eta>0\). Let \(v\) be a unit eigenvector of \(B_-\), with eigenvalue \(\mu\), and put \(w=Vv\). Separate just this rank-one summand:

\[
(B_--z)^{-1}
=\frac{vv^*}{\mu-z}+R_{\mathrm{reg}}.
\]

The remainder retains all other poles and satisfies
\(\operatorname{Im}R_{\mathrm{reg}}\ge0\).
Define

\[
G_0=
\left[B_+-z-VR_{\mathrm{reg}}V^*\right]^{-1},
\qquad
\alpha=w^*G_0w.
\]

The inverse defining \(G_0\) exists, and
\(\operatorname{Im}G_0\ge0\), so \(\operatorname{Im}\alpha\ge0\).
Woodbury's identity gives

\[
G_{++}
=G_0+
\frac{G_0ww^*G_0}{\mu-z-\alpha},
\]

and therefore

\[
\boxed{\quad
w^*G_{++}w
=\frac{\alpha(\mu-z)}{\mu-z-\alpha}.
\quad}
\tag{1}
\]

No independence between \(w\) and \(G_0\) is assumed. In SYK they are correlated through the other columns of \(V\); identity (1) keeps that correlation.

Write \(s=\mu-E\). For every \(\alpha\) in the closed upper half-plane, the scalar in (1) obeys

\[
0\le
\operatorname{Im}\frac{\alpha(s-i\eta)}{s-i\eta-\alpha}
\le\frac{s^2+\eta^2}{\eta}.
\tag{2}
\]

For nonzero \(\alpha\), the inverse of this scalar is
\(\alpha^{-1}-(s-i\eta)^{-1}\), whose imaginary part is at most
\(-\eta/(s^2+\eta^2)\). This places the scalar in the corresponding closed disk in the upper half-plane and proves (2). The case \(\alpha=0\) follows by continuity.

At the exact bare pole, \(\mu=E\), the upper bound is \(\eta\), rather than \(\eta^{-1}\). More generally,

\[
|\mu-E|\le L\eta
\quad\Longrightarrow\quad
0\le\operatorname{Im}(w^*G_{++}w)
\le(1+L^2)\eta.
\tag{3}
\]

Thus a large bare self-energy pole suppresses the resolvent response in its own coupling direction. Treating the Hermitian shift and absorption as unrelated matrices would lose this cancellation.

## A cluster version

Let \(P_-\) be any spectral projection of \(B_-\) onto eigenvalues in
\([E-\omega,E+\omega]\). Use an orthonormal basis of its range and define

\[
W=VP_-,
\qquad
Z=P_-(B_--z)P_-.
\]

The notation treats \(W\) as a map from that spectral subspace. Remove this whole cluster from the opposite resolvent and define \(G_0\) from the remaining part. Set
\(\Gamma=W^*G_0W\), with \(\operatorname{Im}\Gamma\ge0\).
The matrix version of (1) is

\[
F:=W^*G_{++}W
=\Gamma+\Gamma(Z-\Gamma)^{-1}\Gamma.
\tag{4}
\]

For invertible \(\Gamma\),
\[
F^{-1}=\Gamma^{-1}-Z^{-1}.
\]
Since
\[
\operatorname{Im}Z^{-1}
\ge\frac{\eta}{\omega^2+\eta^2}I,
\]
one has
\[
\operatorname{Im}F^{-1}
\le-\frac{\eta}{\omega^2+\eta^2}I.
\]
Regularize \(\Gamma\) by \(\Gamma+i\varepsilon I\) and pass to the limit if it is singular. This yields the exact operator bound

\[
\boxed{\quad
0\le \operatorname{Im}(W^*G_{++}W)
\le\frac{\omega^2+\eta^2}{\eta}I.
\quad}
\tag{5}
\]

In particular, a cluster of width \(L\eta\) has an \(O(\eta)\) coupling-weighted response, uniformly in all the other matrix data.

This only controls the range of \(W\). On that range, a right inverse gives
\[
\operatorname{Tr}_{\operatorname{ran}W}\operatorname{Im}G_{++}
\le
\frac{\omega^2+\eta^2}{\eta}
\sum_{s_j(W)>0}s_j(W)^{-2}.
\tag{6}
\]
It does not control directions outside \(\operatorname{ran}W\).

## An actual Gaussian average of the pole channels

Let \(q=N-4\), \(M=\binom N4\), and \(d=D/2\). For any unit bare-sector vector \(v\), independent of \(V\), the \(q\) overlap-three quartics with fixed inside triple \(\{1,2,3\}\) give real-orthonormal error vectors. Conditioning on all other off-diagonal coefficients, the Gaussian negative-moment lemma gives

\[
\mathbb E_V\|Vv\|^{-2}\le\frac{M}{q-2}.
\tag{7}
\]

No sector-flatness condition is needed for (7). The target sequence has \(q\ge6\), so this negative moment is finite.

For a measurable eigenbasis \(v_j\) of \(B_-\), define
\[
w_j=Vv_j,\qquad h_j=w_j/\|w_j\|.
\]
These normalized directions are well-defined almost surely. Combining (3) with (7), conditional on both diagonal blocks, gives

\[
\mathbb E_V\!\left[
\mathbf1_{\{|\mu_j-E|\le L\eta\}}
\operatorname{Im}\langle h_j,G_{++}(E+i\eta)h_j\rangle
\right]
\le
\mathbf1_{\{|\mu_j-E|\le L\eta\}}
(1+L^2)\eta\,\frac{M}{q-2}.
\tag{8}
\]

This bound remains valid although \(h_j\), \(G_0\), and \(G_{++}\) all depend on the same \(V\): (3) was pointwise before applying the inverse-coupling moment.

Now use the actual independent pivot
\[
B_-=-tI+B_{0,-},\qquad t\sim N(0,M^{-1}).
\]
Its scalar density is bounded by \(\sqrt{M/(2\pi)}\), so
\[
\mathbb E_t\,\#\{j:|\mu_j-E|\le L\eta\}
\le2L\eta\,d\sqrt{\frac{M}{2\pi}}.
\]
Thus the normalized sum of resonant pole-channel responses satisfies

\[
\boxed{\quad
\frac1d\mathbb E
\sum_{\{j:|\mu_j-E|\le L\eta\}}
\operatorname{Im}\langle h_j,G_{++}(E+i\eta)h_j\rangle
\le
\frac{2L(1+L^2)}{\sqrt{2\pi}}
\frac{M^{3/2}}{q-2}\,\eta^2.
\quad}
\tag{9}
\]

The diagonal blocks may share all their overlap-zero disorder. The proof only uses their independence from \(V\) and the scalar translation by \(t\), both of which hold in the actual model.

There is also a bare-on-shell version. If
\(E_j(B_+)=\varepsilon_j+t\),
then
\[
\mu_k-E_j(B_+)=\nu_k-\varepsilon_j-2t.
\]
The scalar density bound is smaller by a factor two. Accordingly, (9) holds at that random bare energy, for each bare positive-sector level selected from the diagonal-block data, with the factor \(2L\) replaced by \(L\).

Equation (9) is a joint Schur regularization estimate for an actual observable. The directions \(h_j\) need not be orthogonal, so their sum is not the full resolvent trace.

## Why a dark Schur direction is still possible

The pole-channel suppression does not prove a trace bound. In (1), if the Hermitian boundary value of
\(\alpha=w^*G_0w\)
is small, the full resolvent can have a large contribution in the direction \(G_0w\), even while its response in the direction \(w\) is suppressed. An indefinite \(G_0\) can make \(w^*G_0w=0\) with \(w\ne0\).

Thus a lower bound on \(\|w\|\) alone does not control the denominator
\(\mu-z-w^*G_0w\).
One must average that Hermitian quadratic form together with its imaginary part, or control the complementary subspace. In actual SYK, \(G_0\) depends on the same Gaussian coefficients as \(w\), so an independent-quadratic-form density theorem cannot simply be conditioned into this identity.

## A joint regularization theorem when the cross noise is complete

There is a larger comparison class in which the joint problem does close. Let

\[
\mathsf H=
\begin{pmatrix}
tI_k+A&X\\
X^*&-tI_l+B
\end{pmatrix},
\tag{10}
\]

where \(A,B\) are arbitrary fixed Hermitian matrices, \(t\) is a real Gaussian of variance \(\sigma_t^2>0\), and the real and imaginary parts of every entry of \(X\) are independent Gaussians of variance \(\sigma_x^2>0\). All these variables are independent. Independent random \(A,B\) can be included by conditioning.

Put \(m=1+2kl\) and \(\sigma_*=\min(\sigma_t,\sigma_x)\). The normalized mean spectral measure obeys

\[
\frac1{k+l}\mathbb E\operatorname{Tr}\mathbf1_I(\mathsf H)
\le
\frac{(k+l+4kl)\sqrt m}
{(k+l)\sigma_*\sqrt{2\pi}}\,|I|
\tag{11}
\]

for every interval \(I\), uniformly over \(A,B\). Consequently its normalized Poisson density is bounded by the same constant for every regulator.

For a normalized eigenvector \(\psi=(u,v)\), the unscaled derivatives satisfy the exact identity

\[
\begin{aligned}
|\partial_t\lambda|^2
&+\sum_{i,j}
\left(
|\partial_{\operatorname{Re}X_{ij}}\lambda|^2
+|\partial_{\operatorname{Im}X_{ij}}\lambda|^2
\right)\\
&=(\|u\|^2-\|v\|^2)^2
+4\|u\|^2\|v\|^2=1.
\end{aligned}
\tag{12}
\]

The gradient with respect to standard Gaussian coordinates therefore has norm at least \(\sigma_*\). At almost every parameter point, the ordered eigenvalues are differentiable. Persistent multiplicity causes no problem: at a differentiability point the coefficient compressions on a persistent cluster are scalar, so (12) holds using any eigenvector in it.

Choose a coordinate derivative of magnitude at least \(\sigma_*/\sqrt m\) and apply one-dimensional coarea. For fixed other coordinates and almost every energy \(E\), the characteristic determinant along a coefficient matrix \(A_i\) is a nonzero polynomial of degree at most \(\operatorname{rank}A_i\). A polynomial that vanishes identically in that coordinate can occur only at an eigenvalue of the fixed matrix obtained by setting the coordinate to zero; these finitely many energies do not affect coarea. Thus no invertibility assumption on the coefficient matrices is needed.

The pivot matrix has rank \(k+l\), and each of the \(2kl\) real off-diagonal coefficient matrices has rank two. The sum of their ranks is \(k+l+4kl\). The one-variable Gaussian density is at most \(1/\sqrt{2\pi}\). Summing the corresponding root counts over coordinates and dividing by \(k+l\) proves (11). The coarser bound \(m^{3/2}/(\sigma_*\sqrt{2\pi})\) would also suffice.

This proof keeps the scalar pivot, cross noise, and both Schur parts together. It does not demand a lower bound on absorption alone.

## The complete-cross-noise hypothesis fails for actual quartic eigenvectors

For the actual off-diagonal Gaussian coefficients \(T_a\), the cross contribution to the gradient is instead
\[
4\sum_a
\left(\operatorname{Re}\langle u,T_av\rangle\right)^2
\]
up to the common variance factor. A uniform lower frame estimate by a positive multiple of \(\|u\|^2\|v\|^2\) would reproduce (12), but it is false in the actual quartic model even on simple eigenvectors.

The [Golay and nonproduct certificates](stabilizer-rank-witness.md) give quartic-flat positive-parity eigenvectors with a simple zero at \(N=26\). The [Reed–Muller rank lift](rm32-rank-lift.md) adds \(N=34\); combining the two block types supplies such simple critical zeros at every target \(N=8k+2\) with \(k\ge6\). For any fixed quartic pivot, quartic flatness gives
\[
\|u\|^2=\|v\|^2=\frac12,
\qquad
\operatorname{Re}\langle u,T_av\rangle=0
\quad\text{for every off-diagonal coefficient }a.
\]
Thus the balanced cross frame vanishes at genuine actual-model simple zeros at every sufficiently large target size. The certificate families also admit the stated Hessian-rank witnesses; their existence is not evidence of divergent density.

Accordingly, theorem (11) is a comparison theorem, not an applicable first-order proof of the full SYK clause. Actual quartic regularization must also average the degenerate balanced strata.

## Remaining target

The pole-channel estimate (9) is new actual-model control uniform in the other matrix data and valid without an independence assumption between the pole coupling and the regular Schur part. It removes the bare-pole divergence from those channels.

The full trace still includes complementary directions and small Hermitian quadratic forms correlated with the coupling. Controlling those contributions requires an additional joint estimate. Neither pole-channel suppression nor the complete-cross-noise comparison theorem currently supplies that estimate for full quartic SYK.
