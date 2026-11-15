# Mobility-weighted density from a Gaussian circle

Date: 2026-11-15. Status: a continuous finite central mobility-weighted density, a uniform cutoff-removal estimate, and a fixed-center diagonal mixed-half contact bound, pending independent review. These concern eigenvalue mobility weights, not the unweighted canonical density in the original proposition. The off-diagonal mixed-half contact and its unitary comparison remain open.

The subsequent [Gaussian-sphere argument](mobility-wedge-rice.md) bounds determinant-weighted factorial densities for several levels, without a covariance cutoff. The complementary [coherent-mobility lower bound](remaining-coherent-mobility.md) shows that the total five-direction residual measure still has mass at least \(cDM^{-17}\). Neither result locates that mass at zero or controls the linear off-diagonal contact. The continuity statement below is for the smooth-cutoff density; the uncut density is controlled by the stated \(L^\infty\) approximation.

## Result

For sufficiently large target sizes \(N=8k+2\ge18\), write \(M=\binom N4\), \(D=2^{N/2-1}\), and \(H(J)=M^{-1/2}\sum_AJ_AQ_A\). The deterministic quartic operator estimate gives a constant

\[
L_N\le C\frac N{\sqrt M}=O(N^{-1})
\tag{1}
\]

such that every ordered eigenvalue is \(L_N\)-Lipschitz in the Gaussian coefficient coordinates. Let \(Q=Q_4\), let \(\chi\) be a smooth invariant normalization cutoff as in [one-body control](one-body-control.md), and require \(B(J)=\chi(J)^2Q(J)\) to extend as a smooth positive coefficient contraction. Put

\[
K^Q_{ii}=\langle\nabla\lambda_i,Q\nabla\lambda_i\rangle,
\qquad
\kappa_\chi(dE)=\mathbb E\sum_i\chi^2K^Q_{ii}\delta_{\lambda_i}(dE).
\]

Then this measure has a continuous density on the entire real line and

\[
\boxed{\qquad
0\le\kappa_\chi(E)\le\frac{D L_N}{\sqrt{2\pi}}
\le C\frac DN,
\qquad E\in\mathbb R.
\qquad}
\tag{2}
\]

In particular its Poisson prescription has a finite central limit:

\[
\lim_{\eta\downarrow0}\frac1\pi
\mathbb E\sum_i\chi^2K^Q_{ii}
\frac\eta{\lambda_i^2+\eta^2}
=\kappa_\chi(0)<\infty.
\tag{3}
\]

No positive lower bound for this value is proved here.

For the full uncut mobility measure \(\kappa_Q\), the existing exponentially good normalization cutoff can be chosen so that

\[
\boxed{\qquad
\|\kappa_Q-\kappa_\chi\|_{L^\infty}
\le C DN e^{-cN^{4/3}}.
\qquad}
\tag{4}
\]

Thus replacing the full mobility measure by the continuous cutoff density changes every weighted Poisson regularization, at every real center and every height, by at most the right side of (4). Equation (4) does not assert continuity of the uncut density at each fixed \(N\), or existence of its exact uncut boundary value there.

## Gaussian circle and the eigenvalue gradient

Let \(J,J'\) be independent standard Gaussian vectors and define

\[
J_\theta=J\cos\theta+J'\sin\theta,
\qquad
\dot J_\theta=-J\sin\theta+J'\cos\theta,
\qquad 0\le\theta<2\pi.
\tag{5}
\]

For each fixed \(\theta\), \(J_\theta\) and \(\dot J_\theta\) are independent standard Gaussians. At simple eigenvalues,

\[
g_i(J):=\nabla\lambda_i(J)
=\frac1{\sqrt M}(\langle u_i,Q_Au_i\rangle)_A,
\qquad
\dot\lambda_i(\theta)=g_i(J_\theta)\cdot\dot J_\theta.
\tag{6}
\]

Conditional on \(J_\theta\), the last variable is Gaussian with variance \(\|g_i\|^2\). The operator estimate \(\|\sum_Ax_AQ_A\|\le CN\|x\|_2\) proves (1), either by Weyl's inequality or by duality in (6).

For a fixed real level \(E\),

\[
\theta\longmapsto\det\bigl(H(J)\cos\theta+H(J')\sin\theta-EI\bigr)
\tag{7}
\]

is a trigonometric polynomial of degree at most \(D\). Unless it vanishes identically, it has at most \(2D\) roots on the circle, with multiplicity. This controls the total number of eigenvalue-level encounters, including encounters at degeneracy.

Almost surely no eigenvalue branch of this matrix circle is constant. One sufficient observation is that a generic quartic parity block has no eigenvalue pair \(\lambda,-\lambda\), including zero. To verify the required polynomial nondegeneracy, consider a diagonal quartic Hamiltonian

\[
H(c)=\sum_{a<b}c_{ab}Z_aZ_b,
\qquad Z_a=-i\gamma_{2a-1}\gamma_{2a}.
\]

The energy of an occupation vector \(z\) is \(\sum_{a<b}c_{ab}z_az_b\). Pair-character vectors of two configurations cannot be negatives: that would require \(r_ar_b=-1\) for every pair, where \(r_a=z_az'_a\), which is impossible on any triangle. Hence generic coefficients give no opposite energy pair. Their pair-character vectors are equal only for an overall sign flip; because \(N/2\) is odd, that flip exchanges the parity blocks. Thus the same generic diagonal witness also has simple spectrum in the selected block.

The discriminant and the resultant of the characteristic polynomials at \(x\) and \(-x\) are consequently nonzero polynomials in the full quartic coefficients. Their exceptional sets have Gaussian measure zero. A constant eigenvalue of the circle would belong to both \(H(J)\) at \(\theta=0\) and \(-H(J)\) at \(\theta=\pi\), contradicting the absence of opposite pairs. Therefore (7) is nonzero for every level on almost every random circle, and its root bound is available simultaneously in \(E\).

## Two level-crossing identities

The one-dimensional coarea formula on the circle, followed by conditional Gaussian expectation in (6), gives the measure identity

\[
\mathbb E\sum_i\|g_i\|\delta_{\lambda_i}(dE)
=\frac1{2\pi\sqrt{2/\pi}}
\mathbb E[n_E(J,J')]\,dE,
\tag{8}
\]

where \(n_E\) counts regular level crossings. A direct rigorous interpretation is to integrate both sides against a nonnegative test function, apply one-dimensional coarea, and then use
\(\mathbb E(|\dot\lambda_i|\mid J_\theta)=\sqrt{2/\pi}\|g_i\|\).
The root bound proves

\[
\frac{d}{dE}\mathbb E\sum_i\|g_i\|\delta_{\lambda_i}(dE)
\le\frac D{\sqrt{2\pi}}
\quad\text{almost everywhere}.
\tag{9}
\]

Since \(g_i^\top B g_i\le L_N\|g_i\|\), (9) proves the almost-everywhere version of (2), without any assertion about the unweighted spectral density.

For continuity, use a second weighted crossing identity. Define

\[
\beta_i(J)=\begin{cases}
g_i(J)^\top B(J)g_i(J)/\|g_i(J)\|^2,&g_i(J)\ne0,\\
0,&g_i(J)=0.
\end{cases}
\qquad 0\le\beta_i\le1.
\]

The identity \(\mathbb E(\dot\lambda_i^2\mid J_\theta)=\|g_i\|^2\), together with circle coarea, gives

\[
\boxed{\qquad
\kappa_\chi(E)
=\frac1{2\pi}\mathbb E
\sum_{\theta,i:\lambda_i(J_\theta)=E}
\beta_i(J_\theta)|\dot\lambda_i(\theta)|.
\qquad}
\tag{10}
\]

Initially (10) is an almost-everywhere density formula. At critical crossings the summand is assigned zero. Its right side will provide the continuous version.

## Continuity at critical levels and at zero

Rellich's analytic perturbation theorem supplies local analytic eigenvalue branches and analytic orthonormal eigenvectors for the Hermitian analytic circle. This standard statement is recorded, for example, as Result 7.2 of [Alekseevsky–Kriegl–Losik–Michor, *Choosing roots of polynomials smoothly*](https://www.mat.univie.ac.at/~michor/roots.pdf). A finite cover suffices on the circle; branch permutations between charts do not change the crossing sum.

Along an analytic eigenvector branch, the vector in (6) is analytic, while \(B(J_\theta)\) is continuous. The product

\[
\beta_i(J_\theta)|\dot\lambda_i(\theta)|
\]

is continuous even at \(g_i=0\), because it is bounded by
\(\|g_i\|\|\dot J_\theta\|\). At a critical level crossing it tends to zero as the neighboring roots merge. At a regular crossing, the implicit-function theorem makes both the root and its weight continuous in \(E\). There are at most \(2D\) roots, and no branch is constant. Therefore the weighted root sum on the right of (10) is continuous in \(E\) for almost every random circle, including at its critical values. Analytic eigenvalue crossings do not change this argument: use the analytic branches through the crossing and sum their weights.

It also has an integrable majorant independent of the level:

\[
\sum_{\lambda_i(J_\theta)=E}\beta_i|\dot\lambda_i|
\le2D L_N\sqrt{\|J\|^2+\|J'\|^2}.
\tag{11}
\]

Dominated convergence in (10) proves continuity. The almost-everywhere upper bound (2) consequently extends to every real level. Since \(\kappa_\chi\) is bounded and integrable, the Poisson approximate identity gives (3).

The cancellation of the coarea denominator is essential here. The ordinary density would instead involve reciprocal crossing speeds. Those can diverge when roots merge, so the argument does not transfer to the canonical unweighted mean density.

## Uniform removal of the normalization cutoff

Choose the fixed-fraction cutoff \(\chi\) with a slightly larger outer bad-set cutoff \(\vartheta\), so that

\[
\vartheta=1\quad\text{where }\chi\ne1,
\qquad
\mathbb E\vartheta^2+\mathbb E\|\nabla\vartheta\|^2
\le Ce^{-cN^{4/3}}.
\tag{12}
\]

The nested normalization construction and its derivative estimate are those used in [fiber geometry](fiber-geometry.md). That proof bounds the full Euclidean gradient energy, not only its tangent component, so (12) applies to the present Gaussian circle.

For an absolutely continuous function on the circle, the elementary Sobolev bound gives

\[
\sup_\theta|f(\theta)|^2
\le C\int_0^{2\pi}(|f|^2+|f'|^2)\,d\theta.
\]

Apply it to \(f(\theta)=\vartheta(J_\theta)\). Independence of \(J_\theta\) and \(\dot J_\theta\) gives

\[
\mathbb P\{\exists\theta:\chi(J_\theta)\ne1\}
\le C\left(\mathbb E\vartheta^2+\mathbb E\|\nabla\vartheta\|^2\right)
\le Ce^{-cN^{4/3}}.
\tag{13}
\]

The weighted crossing identity applies as a measurable density identity to the uncut \(Q\), which is bounded even where smoothness is not used. Its difference from (10) has weight at most the indicator of the event in (13). Equation (11), Cauchy–Schwarz, and \(\mathbb E(\|J\|^2+\|J'\|^2)=2M\) yield

\[
\begin{aligned}
\|\kappa_Q-\kappa_\chi\|_{L^\infty}
&\le C D L_N\sqrt M\,
\mathbb P\{\exists\theta:\chi(J_\theta)\ne1\}^{1/2}\\
&\le C DN e^{-cN^{4/3}}.
\end{aligned}
\]

This proves (4). Its proof uses bounded projected covariance and a rare path event, not inverse Gram moments. Convolution with any nonnegative kernel of integral one preserves the same error bound, including Poisson kernels at arbitrarily small height.

## Fixed-center mixed-half diagonal sector

Take the cutoff even under \(J\mapsto-J\), as is true for the normalization cutoffs above. Then \(\kappa_\chi\) is even. The diagonal part of the physical opposite-half contact is therefore exactly

\[
\begin{aligned}
C_{\mathrm{diag},\chi}(\eta)
&=\mathbb E\sum_i
\frac{\chi^2K^Q_{ii}}{(\lambda_i-i\eta)(\lambda_i+i\eta)^2}\\
&=-i\eta\int_{\mathbb R}
\frac{\kappa_\chi(x)}{(x^2+\eta^2)^2}\,dx.
\end{aligned}
\tag{14}
\]

Its imaginary sign is fixed, and (2) gives

\[
0\le-\operatorname{Im}C_{\mathrm{diag},\chi}(\eta)
\le\frac{\pi\|\kappa_\chi\|_\infty}{2\eta^2},
\qquad
\eta^2 C_{\mathrm{diag},\chi}(\eta)
\longrightarrow-\frac{i\pi}{2}\kappa_\chi(0).
\tag{15}
\]

The limit in (15) is a fixed-\(N\) central limit; no uniform modulus of continuity for \(\kappa_\chi\) has been proved.

For the actual microscopic normalization \(b=\pi Dd_N\), the diagonal part of \(\mathcal K_N^Q(iv,-iv)\) is \(D/(a_Nb^3)\) times (14), with \(\eta=v/b\). If \(d_N\) and \(v>0\) stay in fixed compact positive ranges,

\[
\boxed{\qquad
\left|\mathbb E\mathcal K_{N,\mathrm{diag}}^{Q,\chi}(iv,-iv)\right|
\le C\frac{D}{a_NN}.
\qquad}
\tag{16}
\]

The uncut diagonal contact obeys the same bound, with an additional error \(C DN a_N^{-1}e^{-cN^{4/3}}\), by (4) and the mass of the squared Poisson kernel in (14). Thus this part of the fixed-center mixed-half contact gains an exponential factor relative to the generic full-contact envelope \(D^2/(a_NM)\). It still exceeds the desired order-one unitary scale by an exponential factor.

## Scope and remaining step

The new control is pointwise in the central energy for a mobility-weighted measure, and the cutoff error is uniform in the regulator. Together with [spectral Dirichlet energy](spectral-dirichlet-energy.md), it makes the diagonal boundary coefficient in the smoothed-count and logarithmic-modulus energies finite and canonically defined for the smooth cutoff model.

It does not estimate the off-diagonal \(K^Q_{ij}\), \(i\ne j\), in a microscopic window, provide a uniform rate in (15), or prove the order-one diagonal value required by the unitary comparison. The unweighted density would require control of inverse crossing speeds, which this argument deliberately avoids. Therefore neither canonical-density existence for the original model nor the full Sine₂ limit follows.

## Source

* [Spectral Dirichlet energy](spectral-dirichlet-energy.md): the weighted mobility measure and its relation to counting and logarithmic-modulus energy.
* [Coherent drift](coherent-drift.md): the supplied deterministic quartic operator bound underlying (1).
* [Fiber geometry](fiber-geometry.md): exponentially small normalization-cutoff probability and Euclidean gradient energy used in (12).
* [Alekseevsky–Kriegl–Losik–Michor, *Choosing roots of polynomials smoothly*, Result 7.2](https://www.mat.univie.ac.at/~michor/roots.pdf): analytic eigenvalue and eigenvector branches for a Hermitian analytic matrix curve.

The Gaussian-circle identities and bounds are derived here. No numerical run was performed.
