# Signed same-half contact after energy averaging

Date: 2026-11-15. Status: a uniform microscopic-regulator estimate for an energy-averaged signed contact, pending independent review. At any fixed loop order, the same-half-plane contact defect vanishes after averaging the common physical energy on a specified polynomial window. This does not control the contact at the single energy zero or the mixed-half-plane hierarchy required for Sine₂.

## Result

Use the fixed quartic model, normalized trace \(\tau=D^{-1}\operatorname{Tr}\), coefficient dimension \(M=\binom N4\), and the complete residual coefficient projector \(Q_4(J)\). Let

\[
b=\pi Dd_N,\qquad R_w=(bH-w)^{-1},\qquad s_N(w)=\operatorname{Tr}R_w,
\]

where \(d_N\) stays bounded above and below by positive constants. Define the actual contact and its unitary target by

\[
\mathcal K_N^{Q_4}(w,v)
=\frac{D^3}{a_NMb^3}
q(w/b)^\top Q_4q'(v/b),
\quad q_A(z)=\tau[Q_A(H-z)^{-1}],
\]

\[
\mathcal J_N(w,v)
=\sum_i(b\lambda_i-w)^{-1}(b\lambda_i-v)^{-2}.
\tag{1}
\]

Fix \(p\ge2\) and \(w_1,\ldots,w_p\), all in the same open half-plane. Let \(\phi\) be a Schwartz function with \(\int\phi=1\), and define a common physical-energy average

\[
\phi_\ell(E)=\ell^{-1}\phi((E-E_0)/\ell),
\qquad W_r(E)=w_r+bE.
\]

Then, pathwise in the Gaussian coefficients,

\[
\boxed{\begin{aligned}
\left|\int_{\mathbb R}\phi_\ell(E)
\mathcal K_N^{Q_4}(W_1(E),W_2(E))
\prod_{r=3}^p s_N(W_r(E))\,dE\right|
&\le\frac{C_{p,\phi}}{a_NM\ell^{p+1}},\\
\left|\int_{\mathbb R}\phi_\ell(E)
\mathcal J_N(W_1(E),W_2(E))
\prod_{r=3}^p s_N(W_r(E))\,dE\right|
&\le\frac{C_{p,\phi}}{D^2\ell^{p+1}}.
\end{aligned}}
\tag{2}
\]

The constants depend on fixed bounds for \(d_N\), but not on the imaginary parts of the \(w_r\), their real parts, \(E_0\), \(N\), or \(\ell\). In particular, the physical heights \(|\operatorname{Im}w_r|/b\) may be of order \(D^{-1}\) or smaller. The sign of the imaginary parts, rather than their size, is essential.

Taking expectation proves the same bound for the signed averaged contact defect. With \(a_N\ge a_*>0\), it tends to zero when

\[
M\ell^{p+1}\longrightarrow\infty.
\tag{3}
\]

For the two-source contact, this permits every polynomial window \(\ell=N^{-\delta}\) with \(\delta<4/3\). For every fixed loop order simultaneously, one may choose a window shrinking more slowly than every power, such as \(\ell=(\log N)^{-1}\). These are averages over the common physical energy; they are not fixed-center microscopic estimates.

The proof works for any measurable real symmetric coefficient contraction \(0\le Q\le I\) independent of the spectral sources. In particular, it works for the full adaptive projector, its invariant cutoffs, and without making a Gaussian-chaos truncation. It is a signed analytic cancellation, rather than a consequence of microscopic isotropy.

## Fourier representation

For real \(t\), put

\[
p_A(t)=\tau(Q_Ae^{-itH}),\qquad u(t)=\tau(e^{-itH}).
\]

Clifford orthogonality and unitarity give the deterministic bounds

\[
\|p(t)\|_2\le1,\qquad |u(t)|\le1.
\tag{4}
\]

For \(\operatorname{Im}z>0\), the absolutely convergent Laplace representations are

\[
q(z)=i\int_0^\infty e^{izt}p(t)\,dt,
\qquad
q'(z)=-\int_0^\infty t e^{izt}p(t)\,dt,
\]

\[
\tau(H-z)^{-1}=i\int_0^\infty e^{izt}u(t)\,dt.
\tag{5}
\]

Use the Fourier convention

\[
\widehat\phi(v)=\int_{\mathbb R}\phi(E)e^{iEv}\,dE.
\]

When every source is in the upper half-plane, the common energy \(E\) in the product contributes the phase

\[
e^{iE(t_1+\cdots+t_p)}.
\]

After energy integration this becomes \(\widehat\phi_\ell(t_1+\cdots+t_p)\). The remaining exponential from the source offsets has modulus at most one. The bilinear coefficient factor obeys

\[
|p(t_1)^\top Q_4p(t_2)|\le1.
\]

The derivative source contributes the single factor \(t_2\). Therefore

\[
\begin{aligned}
&\left|\int\phi_\ell(E)
q(E+w_1/b)^\top Q_4q'(E+w_2/b)
\prod_{r=3}^p\tau(H-E-w_r/b)^{-1}\,dE\right|\\
&\hspace{2em}\le
\int_{[0,\infty)^p}t_2
|\widehat\phi_\ell(t_1+\cdots+t_p)|\,dt_1\cdots dt_p\\
&\hspace{2em}=
\frac1{p!}\int_0^\infty v^p|\widehat\phi_\ell(v)|\,dv\\
&\hspace{2em}=\frac1{p!\ell^{p+1}}
\int_0^\infty v^p|\widehat\phi(v)|\,dv.
\end{aligned}
\tag{6}
\]

The simplex integral equals \(v^p/p!\): its volume is \(v^{p-1}/(p-1)!\), and symmetry makes the average of \(t_2\) equal to \(v/p\). For all lower-half-plane sources, use negative Fourier frequencies and obtain the analogous bound. Taking the maximum of the two Fourier integrals gives a common constant.

Each additional unfolded scalar trace is \((D/b)\tau(H-z)^{-1}\). Thus the total prefactor for the first line of (2) is

\[
\frac{D^3}{a_NMb^3}\left(\frac Db\right)^{p-2}
=\frac{D^{p+1}}{a_NMb^{p+1}}
\asymp\frac1{a_NM}.
\]

This proves that line. Fubini is first justified by positive spectral heights; the final bound is uniform as those heights decrease.

## The unitary target has the same cancellation

The target in (1) equals

\[
\mathcal J_N(W_1(E),W_2(E))
=\frac D{b^3}\tau\!\left[
(H-E-w_1/b)^{-1}(H-E-w_2/b)^{-2}\right].
\]

Its Laplace representation has the same \(t_2\) factor as (6). The coefficient pairing is replaced by \(u(t_1+t_2)\), whose modulus is at most one. Hence the same simplex integral applies. The prefactor is now

\[
\frac D{b^3}\left(\frac Db\right)^{p-2}
=\frac{D^{p-1}}{b^{p+1}}\asymp D^{-2}.
\]

This proves the second line of (2), and therefore the claimed bound for the averaged defect. There is no appeal to density matching or local random-matrix statistics.

The vanishing average of the target is consistent with its analytic form. It does not mean that the target vanishes pointwise. In particular, this averaged same-half-plane test discards spectral information retained by mixed-half-plane sources.

## Noise interpolation and the mixed-half obstruction

The argument also applies to the noise-interpolated contact: the coefficient factors may be evaluated at \(J\) and \(J_\rho\), with the corresponding bounded projectors, because (4) holds separately for every Hamiltonian. The same-half-plane estimate is therefore uniform in \(0\le\rho\le1\), including the layer \(1-\rho\asymp D^{-2}\). This controls the signed energy-averaged contact throughout that layer, without estimating a Mehler approximation error.

Opposite-half-plane sources change the Fourier frequency from a sum to a difference. For example,

\[
q(E+i\eta)^\top Q_4q'(E-i\eta)
=-i\int_0^\infty\!\int_0^\infty
s\,e^{-\eta(t+s)}e^{iE(t-s)}
p(t)^\top Q_4p(-s)\,dt\,ds.
\tag{7}
\]

Energy averaging now inserts \(\widehat\phi_\ell(t-s)\). It does not suppress the diagonal \(t\approx s\gg1\). Applying only (4), changing variables to \(v=t-s\) and \(u=t+s\), and integrating \(u\ge|v|\), gives

\[
\left|\int\phi_\ell(E)
q(E+i\eta)^\top Q_4q'(E-i\eta)\,dE\right|
\le\frac{C}{\eta^2}\int_{\mathbb R}|\widehat\phi_\ell(v)|\,dv
\le\frac{C_\phi}{\ell\eta^2}.
\tag{8}
\]

Thus the same signed analytic method improves the same-half bound by two powers of the ratio \(\eta/\ell\), but leaves the long-time diagonal in the opposite-half problem. At \(\eta\asymp D^{-1}\), (8) still has an exponential loss after the contact prefactor.

The complementary [noise resolvent contact](noise-resolvent-contact.md) makes that obstruction positive and exact after full energy integration. For the projected time frame \(U_t=\chi Q_4p(t)\), it identifies

\[
V_\rho(t)=\mathbb E[U_t(J)^\top\overline{U_t(J_\rho)}]\ge0
\]

and represents the fully integrated opposite-half derivative contact by

\[
-2\pi i\int_0^\infty t e^{-2\eta t}V_\rho(t)\,dt.
\tag{9}
\]

The complete cubic subtraction controls \(V_\rho(t)\) at short time, but \(\eta\asymp D^{-1}\) leaves times of order \(D\) in (9). Energy averaging alone does not remove them.

## Scope

Equation (2) is a new signed bound for the actual contact defect, at arbitrarily small resolvent height and on explicitly shrinking energy windows. It removes the exponential absolute-value loss for this averaged same-half-plane portion of the hierarchy. It applies to all fixed same-half-plane source configurations at each fixed loop order, not only coincident sources.

It gives no modulus of continuity in the physical energy that would transfer the average to the specified center. It also leaves mixed-half-plane contacts, the real-background-adjusted one-point term, and canonical density matching unresolved. Those omissions prevent any conclusion about the full Sine₂ point process.

## Source

* [Projected loop](projected-loop.md): contact normalization and the prior exponential absolute bound.
* [One-body control](one-body-control.md): the actual five-direction residual projector.
* [Residual chaos gap](residual-chaos-gap.md): the adaptive invariant-weighted frame and its noise interpolation.
* [Noise resolvent contact](noise-resolvent-contact.md): the complementary positive time-domain identity and signed interpolation estimate.

All estimates are analytic. No numerical run was performed.
