# Residual spectral Dirichlet energy

Date: 2026-11-15. Status: exact identities, a fixed-\(N\) energy-boundary limit, and a time-average bound, pending independent review. The limits below have no uniform microscopic rate and do not prove the unitary contact criterion.

## Form and observable

Let \(Q=Q_4\), and choose the real invariant Gram cutoff \(\chi\) from [Mehler bound](mehler-bound.md). Define the Gaussian Dirichlet form
\[
\mathcal E_\chi(f,g)=\frac12\mathbb E\bigl[\chi^2(\nabla f)^*Q\nabla g\bigr],
\qquad \mathcal E_\chi(f)=\mathcal E_\chi(f,f).
\tag{1}
\]
The cutoff can be supported where the Gram matrix is uniformly nonsingular and the radius bounded, so \(\chi^2Q\) extends as a smooth bounded positive coefficient matrix. Its Gaussian divergence-form generator is denoted by \(\mathscr L_\chi\). The associated self-adjoint nonnegative operator is \(A=-\mathscr L_\chi\). This notation does not presume a quantitative gap or ergodicity across distinct invariant fibers.

For a smooth scalar spectral function \(f\), trace differentiation gives
\[
\nabla_J\tau f(H)=\frac1{\sqrt M}\bigl(\tau Q_Af'(H)\bigr)_A.
\tag{2}
\]
Thus the projected coefficient frame is directly a spectral-statistic gradient, with its normalization fixed by \(M\).

## Smoothed count and logarithmic modulus

For real \(E\) and \(\eta>0\), put
\[
\begin{aligned}
L_\eta(E)&=\frac12\tau\log\bigl((H-E)^2+\eta^2\bigr),\\
N_\eta(E)&=\tau\left[\frac12+\frac1\pi\arctan\frac{E-H}{\eta}\right].
\end{aligned}
\tag{3}
\]
The second observable is a smoothed normalized eigenvalue count below \(E\). With \(q_A(z)=\tau Q_A(H-z)^{-1}\) and \(F_z=\chi Qq(z)\),
\[
\nabla L_\eta(E)=\frac{\operatorname{Re}q(E+i\eta)}{\sqrt M},
\qquad
\nabla N_\eta(E)=-\frac{\operatorname{Im}q(E+i\eta)}{\pi\sqrt M}.
\]
Consequently,
\[
\boxed{\quad
\mathcal E_\chi(L_\eta(E))=\frac1{2M}\mathbb E\|\operatorname{Re}F_{E+i\eta}\|^2,
\qquad
\pi^2\mathcal E_\chi(N_\eta(E))=\frac1{2M}\mathbb E\|\operatorname{Im}F_{E+i\eta}\|^2.
\quad}
\tag{4}
\]

At the center, \(J\mapsto-J\) makes the real frame odd and the imaginary frame even. Their cross expectation vanishes. Symmetry between the two copies of a bilinear contact then gives
\[
\boxed{\quad
\begin{aligned}
\mathbb E[F_{i\eta}^{\top}F'_{-i\eta}]
&=iM\partial_\eta\left[\mathcal E_\chi(L_\eta(0))+\pi^2\mathcal E_\chi(N_\eta(0))\right],\\
\mathbb E[F_{i\eta}^{\top}F'_{i\eta}]
&=-iM\partial_\eta\left[\mathcal E_\chi(L_\eta(0))-\pi^2\mathcal E_\chi(N_\eta(0))\right].
\end{aligned}
\quad}
\tag{5}
\]
The prime differentiates only the indicated complex resolvent source. These identities express the actual mixed-half-plane contact in terms of the count and logarithmic-modulus energies. Neither derivative on the right is controlled by a variance bound alone.

## Weighted density from coarea

For a simple eigenvalue, write
\[
v_i=(\langle u_i,Q_Au_i\rangle)_A,
\qquad
K^Q_{ij}=\frac1M v_i^\top Qv_j
=\langle\nabla\lambda_i,Q\nabla\lambda_j\rangle.
\]
Define a finite positive measure
\[
\kappa_N(dE)=\mathbb E\sum_{i=1}^D\chi^2K^Q_{ii}\,\delta_{\lambda_i}(dE).
\tag{6}
\]
This weighted measure is absolutely continuous even without assuming absolute continuity or regularity of the ordinary mean density. Indeed, each ordered eigenvalue is a Lipschitz function of the Gaussian coefficients. On its differentiability set,
\[
\chi^2K^Q_{ii}=\chi^2\|Q\nabla\lambda_i\|^2\le\|\nabla\lambda_i\|^2.
\]
The weight vanishes wherever that gradient vanishes. Coarea therefore gives an \(L^1\) density, represented almost everywhere by
\[
\kappa_N(E)=\sum_i\int_{\{J:\lambda_i(J)=E\}}
\frac{\chi(J)^2\|Q(J)\nabla\lambda_i(J)\|^2}{\|\nabla\lambda_i(J)\|}
\phi_M(J)\,d\mathcal H^{M-1}(J),
\tag{7}
\]
with zero integrand at zero gradients. Here \(\phi_M\) is the standard Gaussian density. This proves only weighted absolute continuity. It does not imply a finite canonical value for the unweighted mean density at zero.

The parity-block spectrum is almost surely simple. One elementary witness for its discriminant is a generic diagonal quartic Hamiltonian \(\sum_{a<b}c_{ab}Z_aZ_b\) in a fixed parity block. Here \(N/2\) is odd. Distinct spin configurations in that block have distinct pair-character vectors: equality would force the configurations to differ by an overall sign, which changes parity. Thus a generic choice of the \(c_{ab}\) gives distinct eigenvalues, and the discriminant polynomial is not identically zero. Its zero set has Gaussian measure zero.

## Exact energy-boundary limit

At every fixed permitted \(N\),
\[
\boxed{\quad
\begin{aligned}
\eta\,\mathcal E_\chi(N_\eta(\cdot))
&\longrightarrow\frac{\kappa_N(\cdot)}{4\pi D^2},\\
\eta\,\mathcal E_\chi(L_\eta(\cdot))
&\longrightarrow\frac{\pi\kappa_N(\cdot)}{4D^2}
\end{aligned}
\quad\text{in }L^1(\mathbb R,dE),\quad\eta\downarrow0.
\tag{8}
\]
In particular, the leading energy-boundary singularities in the same-half-plane difference cancel:
\[
\eta\left[\mathcal E_\chi(L_\eta(\cdot))-\pi^2\mathcal E_\chi(N_\eta(\cdot))\right]\longrightarrow0
\quad\text{in }L^1(dE).
\tag{9}
\]

To prove (8), introduce
\[
p_\eta(x)=\frac{\eta}{\pi(x^2+\eta^2)},\qquad
r_\eta(x)=\frac{x}{x^2+\eta^2}.
\]
Spectral decomposition gives
\[
\begin{aligned}
\mathcal E_\chi(N_\eta(E))
&=\frac1{2D^2}\mathbb E\sum_{i,j}\chi^2K^Q_{ij}
p_\eta(\lambda_i-E)p_\eta(\lambda_j-E),\\
\mathcal E_\chi(L_\eta(E))
&=\frac1{2D^2}\mathbb E\sum_{i,j}\chi^2K^Q_{ij}
r_\eta(\lambda_i-E)r_\eta(\lambda_j-E).
\end{aligned}
\tag{10}
\]
The diagonal terms are convolutions of \(\kappa_N\) with approximate identities:
\[
\int\eta p_\eta(x)^2\,dx=\frac1{2\pi},\qquad
\int\eta r_\eta(x)^2\,dx=\frac\pi2.
\]
They converge in \(L^1\) because \(\kappa_N\in L^1\). For every two distinct eigenvalues, each off-diagonal product multiplied by \(\eta\) tends to zero in \(L^1(dE)\). Their \(L^1\) norms are bounded uniformly in the eigenvalues and \(\eta\) by Cauchy–Schwarz and the two displayed integrals. Since the spectrum is almost surely simple and \(N\) is fixed, dominated convergence removes the finite off-diagonal sum. This proves (8).

The proof gives no rate uniform in the minimum gap, in \(N\), or in a selected energy. It does not justify replacing \(\eta\) by \(D^{-1}\), evaluating the \(L^1\) limit at zero, or differentiating its remainder in \(\eta\) inside (5).

## Trace variance and residual dynamics

Set \(\varphi_t=\tau e^{-itH}\), and let \(V_1(t)=\mathbb E\|\chi Q(\tau Q_Ae^{-itH})_A\|^2\), as in [noise resolvent contact](noise-resolvent-contact.md). Cyclicity in the derivative of the spectral trace gives
\[
\nabla\varphi_t=-\frac{it}{\sqrt M}(\tau Q_Ae^{-itH})_A.
\]
Therefore
\[
\boxed{\qquad \mathcal E_\chi(\varphi_t)=\frac{t^2}{2M}V_1(t).\qquad}
\tag{11}
\]

Let \(P_0\) be the orthogonal projection onto \(\ker A\), and let \(\nu_t\) be the spectral measure of \(\varphi_t-P_0\varphi_t\) under \(A\). Then
\[
\|\varphi_t-P_0\varphi_t\|_{L^2}^2=\int_{(0,\infty)}d\nu_t(\lambda),
\qquad
\frac{t^2}{2M}V_1(t)=\int_{(0,\infty)}\lambda\,d\nu_t(\lambda).
\tag{12}
\]
Equivalently, the stationary correlation for the residual diffusion is
\[
C_t(s)=\int e^{-s\lambda}\,d\nu_t(\lambda),\qquad
-C_t'(0)=\frac{t^2}{2M}V_1(t).
\]
The variance identity
\[
2\int_0^\infty\mathcal E_\chi(e^{-sA}\varphi_t)\,ds
=\|\varphi_t-P_0\varphi_t\|_{L^2}^2
\tag{13}
\]
is exact. On a compact connected uncut regular fiber, \(P_0\) is the component conditional mean. For the cutoff process its kernel can be larger; no identification beyond the spectral projection is required here.

A lower spectral gap \(g\) would imply
\[
V_1(t)\ge\frac{2Mg}{t^2}\|\varphi_t-P_0\varphi_t\|_{L^2}^2.
\tag{14}
\]
This is a lower bound on the energy for a given variance. It is the opposite direction from an upper estimate for the residual contact. Even a good estimate of the spectral-trace variance, combined with a component Poincaré inequality, does not control the first moment in (12) from above. Such a conclusion requires an upper bound on the spectral frequencies carried by this particular observable, or an equivalent generator estimate.

## Time-average plateau

Spectral decomposition also gives
\[
V_1(t)=\frac M{D^2}\mathbb E\sum_{i,j}\chi^2K^Q_{ij}e^{it(\lambda_i-\lambda_j)}.
\]
At fixed \(N\), simplicity and dominated convergence imply
\[
\boxed{\qquad
\lim_{T\to\infty}\frac1T\int_0^TV_1(t)\,dt
=\frac M{D^2}\mathbb E\sum_i\chi^2K^Q_{ii}
=\frac M{D^2}\int\kappa_N(E)\,dE.
\qquad}
\tag{15}
\]
The deterministic quartic estimate \(\|\sum_A\theta_AQ_A\|\le CN\|\theta\|_2\), used in [coherent drift](coherent-drift.md), implies by duality
\[
\sum_A|\langle u,Q_Au\rangle|^2\le C^2N^2
\]
for every unit vector \(u\). Hence the plateau in (15) is at most
\[
\boxed{\qquad C\frac{N^2}{D}.\qquad}
\tag{16}
\]
This is a nontrivial deterministic-structure bound on the infinite-time average. There is no convergence rate uniform in the level gaps, so it does not bound \(V_1(t)\) at times of order \(D\). It also does not yield the much smaller unitary comparison scale \(a_NM/D^2\) for polynomial mobility.

## Consequence

The fixed-center contact is exactly a source derivative of two real spectral Dirichlet energies. Coarea gives an ordinary \(L^1\) density for their diagonal mobility weight, and at fixed \(N\) this density determines their leading energy-boundary singularity. Residual diffusion relates the same time-frame norm to the first generator-frequency moment of the spectral trace; a variance or lower gap controls a different quantity. These identities specify the missing input without supplying a microscopic rate, the unitary coefficient, or the canonical unweighted density at zero.
