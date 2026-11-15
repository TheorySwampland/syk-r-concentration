# Positive curvature along the stationary residual path

Date: 2026-11-15. Status: a deterministic curvature bound on the well-conditioned part of a typical invariant fiber, and a stationary path consequence, pending independent review. This does not prove a global fiber spectral gap or microscopic universality.

## Result

Use the five invariant statistics and residual projector \(Q=Q_4\) from [one-body control](one-body-control.md). Let
\[
U=(h,\ b/\sigma_b,\ c/\sigma_c,\ d_{22}/\sigma_{22},\ d_F/\sigma_F),
\qquad G=U^\top U,
\tag{1}
\]
where each \(\sigma_a^2=\mathbb E\|a\|^2\), so
\[
\sigma_b\asymp N^{-1},\qquad
\sigma_c,\sigma_{22},\sigma_F\asymp N^{-2}.
\]
These are the pure polynomial columns used in [Mehler bound](mehler-bound.md), with Gaussian degrees \(1,2,3,3,3\).

Write \(r=\|h\|^2\), \(F_3=\tau H^3\), and retain the quartic invariants \(Y,F_{22},F\) and their means \(y,\mu,f\). Define the invariant event
\[
\begin{aligned}
\mathcal A_{N,\varepsilon}=\{&
|r-1|\le N^{-2+\varepsilon},\
|F_3|\le N^{-3+\varepsilon},\\
&|Y-y|\le N^{-4+\varepsilon},\
|F_{22}-\mu|\le N^{-4+\varepsilon},\
|F-f|\le N^{-4+\varepsilon}\},
\end{aligned}
\tag{2}
\]
where \(1/2<\varepsilon<1\). Its probability satisfies
\[
\boxed{\quad
\mathbb P(\mathcal A_{N,\varepsilon}^c)
\le C_\varepsilon
\exp\!\left[-\frac{c_\varepsilon N^{2\varepsilon}}{\log^2(2N)}\right].
\quad}
\tag{3}
\]
The event is preserved exactly by the residual diffusion.

For every fixed \(\kappa>0\), at every point of a fiber with values in (2) and \(G\ge\kappa I_5\), the conditional weighted Ricci tensor obeys
\[
\boxed{\quad
\left\|\operatorname{Ric}_{\mu}-I_{T\Sigma}\right\|
\le C_\kappa N^{-1+\varepsilon}.
\quad}
\tag{4}
\]
Unlike the preceding typical-point estimate, this is deterministic throughout the stated part of the fiber.

There is a fixed \(\kappa_0>0\) for which the stationary residual diffusion, started with Gaussian coefficients, satisfies
\[
\mathbb P\{\inf_{0\le t\le T}\lambda_{\min}(G(J_t))<\kappa_0\}
\le C(1+T)e^{-cN^{4/3}}.
\tag{5}
\]
Taking \(\varepsilon=3/4\), equations (3)–(5) imply
\[
\boxed{\quad
\mathbb P\{\operatorname{Ric}_{\mu}(J_t)\ge\tfrac12I_{T\Sigma}
\text{ for all }0\le t\le T\}
\ge1-C(1+T)e^{-cN^{4/3}}.
\quad}
\tag{6}
\]
In particular this holds with probability tending to one for every \(T\le D^A\), with fixed \(A\). It is a statement about stationary paths, not about all points of a sampled fiber.

## Two deterministic bounds supplied by the conserved invariants

Let \(A=\Phi(h)\) be the pair flattening. Since \(A\) is symmetric,
\[
\|A\|\le(\operatorname{Tr}A^4)^{1/4}=F_{22}^{1/4}.
\]
The exact contraction identity in [quartic contraction](quartic-contraction.md) gives
\[
\|\mathsf T(J)\|\le6\sqrt M\,\|\Phi(h)\|.
\tag{7}
\]
On every fiber in (2), \(F_{22}=O(N^{-2})\), and hence
\[
\|\Phi(h)\|\le CN^{-1/2},\qquad
\|\mathsf T(J)\|\le CN^{3/2}.
\tag{8}
\]
These bounds hold even at atypical points of that fiber.

For the one-body contraction, let \(L_{ij}=\langle\iota_i h,\iota_jh\rangle\), \(C=L-4rI/N\), and \(\mathcal R_h(S)=\rho(S)h\), for symmetric traceless \(S\). Realizing \(\rho(S)\) as the sum of \(S\) acting on four tensor slots gives
\[
\|\rho(S)h\|^2
\le4\langle h,\rho(S^2)h\rangle
=4\operatorname{Tr}(S^2L)
\le4\|L\|\,\|S\|_{\mathrm F}^2.
\]
Consequently
\[
\boxed{\quad
\|\mathcal R_h\|^2\le4\|L\|
\le\frac{16r}{N}+4\sqrt F.
\quad}
\tag{9}
\]
Since \(F=O(N^{-3})\) on (2), this implies \(\|\mathcal R_h\|\le CN^{-1/2}\) everywhere on that fiber. No probabilistic matrix-norm estimate is needed for (8)–(9).

## Uniform derivatives on such a fiber

All derivatives here are in the original Gaussian coordinates \(J\). For a matrix of five columns, the operator norm of a derivative uses the Frobenius norm in its output; the number of columns is fixed.

The exact formulas already proved give
\[
Db=\frac2M\mathsf T(J),
\]
\[
Dc=\frac2{\sqrt M}
\left[\mathsf T(b)+\frac2M\mathsf T(J)^2-yI\right],
\]
\[
\|Dd_{22}\|\le\frac{18}{\sqrt M}\|\Phi(h)\|^2
+\frac{\mu}{\sqrt M},
\]
\[
Dd_F=\frac2{\sqrt M}
[\rho(C)+2\mathcal R_h\mathcal R_h^*-fI].
\tag{10}
\]
Use \(\|b\|=\sqrt Y=O(N^{-1})\), \(\|\mathsf T(b)\|\le C\|b\|\), and (8)–(9). Dividing the columns by their deterministic scales in (1) proves
\[
\|DU\|\le CN^{-1}.
\tag{11}
\]

Differentiating (10) once more gives
\[
\|D^2U\|\le CN^{-5/2}.
\tag{12}
\]
For clarity, \(D^2b=O(M^{-1})\); in \(D^2c\), the two relevant terms are \(\mathsf T(Db)/\sqrt M\) and \(\mathsf T(J)\mathsf T(\cdot)/(M\sqrt M)\), both \(O(N^{-9/2})\). The pair field has \(D^2d_{22}=O(M^{-1}\|\Phi(h)\|)=O(N^{-9/2})\). For the one-body field, \(DC=2\mathcal R_h^*/\sqrt M\) and \(D\mathcal R_h=O(M^{-1/2})\), so \(D^2d_F=O(N^{-9/2})\). Normalizing the cubic columns gives (12). The linear column has zero second derivative.

## Tangent traces are controlled by invariant values

Let \(n_0=h/\sqrt r,n_1,\ldots,n_4\) be the orthonormal normal frame obtained from (1). For \(i\ge1\), write
\[
n_i=\sum_{j=0}^4\ell_{ij}U_j.
\]
Since \(G\ge\kappa I\) and \(\|n_i\|=1\),
\[
\|\ell_i\|\le\kappa^{-1/2}.
\tag{13}
\]
Orthogonality to \(h\) improves the radial coefficient. The exact radial overlaps are
\[
\begin{aligned}
h\cdot U_1&=F_3/\sigma_b,\\
h\cdot U_2&=2(Y-yr)/\sigma_c,\\
h\cdot U_3&=(F_{22}-\mu r)/\sigma_{22},\\
h\cdot U_4&=2(F-fr)/\sigma_F.
\end{aligned}
\tag{14}
\]
All are \(O(N^{-2+\varepsilon})\) under (2). Thus
\[
|\ell_{i0}|
=r^{-1}\left|\sum_{j=1}^4\ell_{ij}(h\cdot U_j)\right|
\le C_\kappa N^{-2+\varepsilon}.
\tag{15}
\]

The raw divergences are also explicit:
\[
\operatorname{div}U_0=\sqrt M,\qquad
\operatorname{div}U_1=0,
\]
\[
\operatorname{div}U_2
=\frac{2\sqrt M\,y(r-1)}{\sigma_c},\qquad
\operatorname{div}U_3
=\frac{\sqrt M\,\mu(r-1)}{\sigma_{22}},\qquad
\operatorname{div}U_4
=\frac{2\sqrt M\,f(r-1)}{\sigma_F}.
\tag{16}
\]
The last three are \(O(N^\varepsilon)\) on (2).

Set \(S_i=Q(Dn_i)Q|_{T\Sigma}\). Differentiating \(\ell_{ij}\) contributes a normal vector, which disappears under the tangent projection. Therefore
\[
S_i=\sum_j\ell_{ij}Q(DU_j)Q|_{T\Sigma}.
\]
Equations (11), (13) imply \(\|S_i\|\le C_\kappa/N\). Taking the tangent trace uses
\[
\operatorname{Tr}(QDU_jQ)
=\operatorname{div}U_j
-\sum_{\alpha=0}^4
\langle n_\alpha,DU_j[n_\alpha]\rangle.
\]
The normal correction has fixed rank. Equations (15)–(16) control the large radial divergence and give
\[
\boxed{\quad
\|S_i\|\le C_\kappa N^{-1},\qquad
|\operatorname{Tr}S_i|\le C_\kappa N^\varepsilon,
\quad 1\le i\le4.
\quad}
\tag{17}
\]
This avoids differentiating a Gram–Schmidt coefficient and then estimating a full \(M\)-dimensional trace by its operator norm.

## The coarea weight

The columns \(U\) are constant rescalings of gradients of
\((r,F_3,Y^{[4]},F_{22}^{[4]},F^{[4]})\).
Replacing the three Wick-ordered statistics by \(Y,F_{22},F\) is a triangular change using \(r\), with constant determinant. Thus the conditional potential on a fixed-radius fiber can be represented by
\[
V=\frac12\log\det G,
\tag{18}
\]
up to a constant along that fiber.

For \(U^+=G^{-1}U^\top\),
\[
dV=\operatorname{Tr}(U^+\,dU).
\]
On \(G\ge\kappa I\), \(\|U^+\|\le\kappa^{-1/2}\), and differentiating the full-column-rank pseudoinverse gives
\[
\|dU^+\|\le C_\kappa\|dU\|.
\]
Consequently (11)–(12) imply
\[
\|\nabla V\|\le C_\kappa N^{-1},\qquad
\|\operatorname{Hess}V\|\le C_\kappa N^{-2}.
\tag{19}
\]
These estimates depend on the smallest Gram eigenvalue, not on an upper bound for the raw column norms.

The fiber Hessian differs from the ambient Hessian by contraction of \(\nabla V\) with the second fundamental form. The radial shape has norm \((Mr)^{-1/2}\), and (17) bounds the remaining shapes. Hence
\[
\|\operatorname{Hess}_\Sigma V\|\le C_\kappa N^{-2}.
\tag{20}
\]
The Euclidean Gauss equation and the exact radial contribution now give
\[
\operatorname{Ric}_{\mu}
=\frac{M-6}{Mr}I_{T\Sigma}
+\sum_{i=1}^4[(\operatorname{Tr}S_i)S_i-S_i^2]
+\operatorname{Hess}_\Sigma V.
\]
Equations (2), (17), and (20) prove (4).

## Concentration of the conserved values

Here are the details behind (3). Write \(\Lambda=\log(2N)\). The Gaussian-series estimates and their deterministic coefficient Lipschitz constants imply
\[
\begin{array}{c|c|c}
\text{linear matrix series}&\text{chosen norm bound}&
\text{exceptional probability}\\ \hline
\mathsf T(J)&CN\sqrt\Lambda&Ce^{-cN^2\Lambda}\\
\Phi(h)&CN^{-1}\sqrt\Lambda&Ce^{-cN^2\Lambda}\\
\mathcal R_h&CN^{-1/2}\sqrt\Lambda&Ce^{-cN^3\Lambda}.
\end{array}
\tag{21}
\]
Each sublevel set is convex, because the matrix depends linearly on \(J\). The first row uses the dimension-independent bound \(\|\mathsf T(J-K)\|\le C\|J-K\|\), not the weaker variance-parameter tail at the same threshold.

On the first sublevel set, \(b\) is \(CN^{-3}\sqrt\Lambda\)-Lipschitz. Its norm has median \(O(N^{-1})\), so a Lipschitz extension gives
\(\mathbb P(\|b\|>C_1/N)\le Ce^{-cN^2\Lambda}\).
On that additional good set, the endpoint identity
\[
Y(J)-Y(K)=\langle b(J)+b(K),b(J)-b(K)\rangle
\]
makes \(Y\) \(CN^{-4}\sqrt\Lambda\)-Lipschitz. Its median differs from \(y\) by \(O(N^{-4})\), by the exact variance bound.

Intersecting the first sublevel set with \(r\le2\), the gradient
\(\nabla F_3=3b/\sqrt M\) is bounded by \(CN^{-3}\sqrt\Lambda\). This intersection is convex, and the median of \(F_3\) is zero up to an \(O(N^{-3})\) extension error. Likewise, on the second sublevel set and \(r\le2\), the gradient of \(F_{22}\) is bounded by \(CN^{-4}\Lambda\), while its median differs from \(\mu\) by \(O(N^{-4})\).

For \(F\), the third sublevel set gives
\[
\|DC\|\le CN^{-5/2}\sqrt\Lambda.
\]
Thus \(\|C\|_{\mathrm F}\), whose median is \(O(N^{-3/2})\), has an upper fixed-fraction tail \(Ce^{-cN^2/\Lambda}\) at a sufficiently large multiple of \(N^{-3/2}\). On that event, polarization of \(F=\|C\|_{\mathrm F}^2\) gives endpoint Lipschitz constant \(CN^{-4}\sqrt\Lambda\). Its median differs from \(f\) by \(O(N^{-4})\).

Extend each scalar with its displayed Lipschitz constant and apply Gaussian concentration at the thresholds in (2). The weakest exponent is \(N^{2\varepsilon}/\Lambda^2\), from \(F_{22}\). The exceptional probabilities in (21), the auxiliary norm tails, and the radius chi-square tail are smaller. This proves (3). Only fixed-order variances locate the medians; the deviation estimates use Lipschitz concentration rather than fixed-degree polynomial hypercontractivity.

## A Gram cutoff along the stationary path

There are fixed constants \(d_0,K>0\) such that
\[
\mathbb P\{\det G<d_0\ \text{or}\ \operatorname{Tr}G>K\}
\le Ce^{-cN^{4/3}}.
\tag{22}
\]
For the determinant, Gram–Schmidt gives exactly
\[
\det G
=r\frac X{\sigma_b^2}
\frac{Z_2}{\sigma_c^2}
\frac{Z_3}{\sigma_{22}^2}
\frac{Z_4}{\sigma_F^2}.
\]
The previously established successive lower tails bound it below by a fixed constant except on the event in (22).

For the trace, all five normalized raw norms have fixed upper bounds outside an event of the same size. The bound for \(b\) was just proved. The endpoint formula for \(c\), on the first event in (21) and \(\|b\|\le C/N\), is \(CN^{-3}\)-Lipschitz; its norm median is \(O(N^{-2})\), yielding an upper tail at a large multiple of \(N^{-2}\). The pair field uses its convex \(\Phi(h)\) norm cutoff and derivative \(O(N^{-4}\Lambda)\). The one-body field uses the last event in (21) and the bound for \(\|C\|_{\mathrm F}\); its endpoint Lipschitz constant is \(O(N^{-3}\Lambda)\). Their norm medians are \(O(N^{-2})\). All these upper-tail probabilities are bounded by \(Ce^{-cN^2/\Lambda^2}\), which suffices for (22).

Choose a smooth invariant cutoff \(\chi(G)\), equal to one on the event complementary to (22), supported where \(\det G>d_0/2\) and \(\operatorname{Tr}G<2K\). The support has \(G\ge\kappa_0 I\), for a fixed \(\kappa_0>0\). Conversely, by making \(\kappa_0\) smaller, \(\lambda_{\min}(G)\le\kappa_0\) forces \(\chi=0\).

The normalized polynomial-column identity
\[
\mathbb E\|DU\|_{\mathrm{HS}}^2=12
\]
and fixed-degree hypercontractivity give bounded fixed moments of \(D\chi\). Both \(1-\chi\) and its derivative are supported on an event bounded as in (22), with slightly adjusted thresholds. Cauchy–Schwarz therefore gives
\[
\int(1-\chi)^2\,d\gamma_M+
\int\langle D\chi,QD\chi\rangle\,d\gamma_M
\le Ce^{-cN^{4/3}}.
\tag{23}
\]
The stationary maximal inequality from [fiber geometry](fiber-geometry.md) applied to \(1-\chi\) proves (5).

Since all statistics in (2) are preserved by \(Q\), an initial point in \(\mathcal A_{N,\varepsilon}\) stays on such a fiber. For \(\varepsilon=3/4\), the probability in (3) is eventually smaller than \(Ce^{-cN^{4/3}}\). Combining it with (4)–(5) proves (6).

## A stopped transport consequence and its limit

Let \(\tau_{\rm bad}\) be the first exit from the Gram-good part of a fiber in \(\mathcal A_{N,3/4}\). Along the residual diffusion, damped parallel transport with the weighted Ricci tensor obeys
\[
\frac{D}{dt}\mathcal W_t
=-\frac12\operatorname{Ric}_{\mu}^{\#}(J_t)\mathcal W_t.
\]
Up to \(\tau_{\rm bad}\), equation (4) gives, for large \(N\),
\[
\|\mathcal W_t\|\le e^{-t/4}.
\tag{24}
\]
The chance of needing this stopping time before \(D^A\) is exponentially negligible by (6).

This is not yet a global semigroup-gradient or Poincaré estimate. The damped transport can grow on the exceptional part of a fiber, and a small probability of entering it does not by itself bound that growth or a boundary term in a stopped gradient formula. The theorem also does not prove fiber connectivity or identify spectral covariances. A further argument must control those exceptional transport contributions or compare the relevant spectral test functions directly.

The positive result is deterministic curvature control from the conserved values plus a quantitative stationary path cutoff. The remaining Sine₂ contact and canonical-density requirements are unchanged.
