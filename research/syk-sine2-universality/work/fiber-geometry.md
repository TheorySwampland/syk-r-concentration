# Quantitative geometry of the residual fiber

Date: 2026-11-15. Status: a stationary path cutoff estimate and typical weighted-curvature estimate, pending independent review. These strengthen the five-statistic diffusion construction. They do not give a uniform conditional spectral gap or the microscopic unitary covariance comparison.

## Result

Use the five-direction projection \(Q=Q_4\) from [complete third-chaos projection](one-body-control.md), with orthogonal fields \(h,w,u,e,v\) and squared norms
\[
r,\quad X,\quad Z_2,\quad Z_3,\quad Z_4.
\]
Set
\[
b_1=y_N,\qquad b_2=\zeta_N,\qquad
b_3=36/M,\qquad b_4=\zeta_F,
\]
so the corresponding squared norms divided by these scales converge to one. Their fixed-fraction lower tails are bounded by \(Ce^{-cN^{4/3}}\).

Let \(J_t\) be the global residual diffusion
\[
dJ_t=Q(J_t)\,dB_t+\frac12\operatorname{div}Q(J_t)\,dt,
\qquad J_0\sim\gamma_M.
\tag{1}
\]
Here \(QJ=0\), and \(\gamma_M\) is standard Gaussian measure on coefficient space. Almost every initial fiber is compact and regular, so (1) is defined globally. Its conditional invariant measure on the initial component is the coarea measure from one-body-control.md. Their Gaussian mixture is stationary and reversible.

For fixed sufficiently small fractions, define the bad normalization set
\[
\mathcal B_N=
\{r\notin[1/4,4]\}
\cup\{X\le b_1/64\}
\cup\bigcup_{j=2}^4\{Z_j\le b_j/64\}.
\]
There are constants \(c,C>0\), independent of \(N,T\), such that
\[
\boxed{\quad
\mathbb P_{\gamma_M}\{\exists\,t\in[0,T]:J_t\in\mathcal B_N\}
\le C(1+T)e^{-cN^{4/3}}.
\quad}
\tag{2}
\]
In particular the path avoids these denominators with probability tending to one for every \(T\le D^A\), with fixed \(A\), and even for \(T\le e^{c'N^{4/3}}\) with a sufficiently small \(c'>0\).

The fiber's weighted Ricci tensor is also quantitatively controlled at a typical Gaussian point. On a fixed-fraction good normalization set \(\mathcal G_N\), for every fixed finite \(q\),
\[
\boxed{\quad
\left\|\mathbf1_{\mathcal G_N}
\|\operatorname{Ric}_{\mu}-I_{T\Sigma}\|_{\mathrm{op}}
\right\|_{L^q(\gamma_M)}
\le C_q\frac{\log(2N)}{N}.
\quad}
\tag{3}
\]
Here \(\Sigma\) is the five-statistic fiber through the point, the metric is induced from the unscaled Euclidean \(J\)-coordinates, and \(\operatorname{Ric}_\mu=\operatorname{Ric}_\Sigma+\operatorname{Hess}_\Sigma V\) for conditional density \(e^{-V}\). Thus weighted Ricci is at least \(1/2\) at a Gaussian point with probability \(1-O_A(N^{-A})\), for every fixed \(A\).

Statement (3) is a typical-point estimate, not a lower bound at every point of almost every fiber. In particular it cannot be inserted as a global Bakry–Émery curvature hypothesis.

## Stationary maximal inequality

For a stationary reversible diffusion with covariance \(Q\), let
\(\Gamma(f)=\langle\nabla f,Q\nabla f\rangle\). The symmetric forward/backward martingale decomposition gives, for \(0\le t\le T\),
\[
f(J_t)-f(J_0)
=\frac12M_t+\frac12(\widehat M_{T-t}-\widehat M_T),
\tag{4}
\]
where the two martingales have expected terminal quadratic variations
\[
\mathbb E\langle M\rangle_T
=\mathbb E\langle\widehat M\rangle_T
=T\int\Gamma(f)\,d\gamma_M.
\]
This is the symmetric case of the Lyons–Zheng decomposition; see [Trutnau, equation (1) and Theorem 3.2](https://bibos.math.uni-bielefeld.de/preprints/07-06-262.pdf).

The formula can also be derived directly here. Itô's formula in forward time gives a martingale plus \(\int_0^t\mathscr L_Qf(J_s)\,ds\). Reversibility gives the corresponding backward-time formula with the opposite integral. Averaging cancels the finite-variation terms. Doob's inequality then implies
\[
\mathbb E\sup_{0\le t\le T}|f(J_t)|^2
\le C\left[\int f^2\,d\gamma_M
+T\int\Gamma(f)\,d\gamma_M\right].
\tag{5}
\]
Apply this first to smooth functions on each compact regular fiber. Integrating over the coarea disintegration gives (5) under the stationary Gaussian mixture whenever the right side is finite. Equivalently, approximation in the associated Dirichlet norm supplies (5) for its form domain. No global inverse-normalization drift moment is needed.

## A cutoff with exponentially small energy

Choose smooth factors \(\chi_0,\ldots,\chi_4\) as follows. The radius factor equals one on \([1/2,2]\), vanishes outside \([1/4,4]\), and lies in \([0,1]\). For the other factors, use a fixed smooth increasing \(\chi\) with
\[
\chi(x)=0\quad(x\le1/64),\qquad
\chi(x)=1\quad(x\ge1/32),
\]
and apply it to \(X/b_1,Z_2/b_2,Z_3/b_3,Z_4/b_4\), respectively. Put
\[
\theta=1-\prod_{j=0}^4\chi_j.
\]
The factors are constructed in this order. Whenever an earlier denominator could vanish, an earlier factor vanishes on a neighborhood, so the product has a smooth extension by zero there. This is the same nested-cutoff construction used for the microscopic projection identities.

Then \(\theta=1\) on \(\mathcal B_N\). The support of \(\theta\), and also of its gradient, is contained in the union of the radius exceptional event and fixed-fraction lower-tail events at threshold \(1/32\). The previous estimates at threshold \(1/16\) imply
\[
\int\theta^2\,d\gamma_M\le Ce^{-cN^{4/3}}.
\tag{6}
\]

The derivative estimates already proved for the orthogonal fields give, on the support of the relevant preceding factors,
\[
\begin{array}{c|c}
\text{normalized statistic}&\text{gradient, in fixed }L^q\\ \hline
r&O_q(N^{-2})\\
X/b_1&O_q(N^{-2}\sqrt{\log(2N)})\\
Z_2/b_2,\ Z_3/b_3&O_q(N^{-1})\\
Z_4/b_4&O_q(N^{-1}\log(2N)).
\end{array}
\tag{7}
\]
The denominators in this table are deterministic scales. Random denominators inside the fields are controlled by the preceding cutoff factors. In particular \(\|\nabla\theta\|_{L^4}\) is bounded by a fixed power of \(N\), and in fact is bounded uniformly for large \(N\). Since \(\nabla\theta\) is supported on the exceptional event,
\[
\begin{aligned}
\int\Gamma(\theta)\,d\gamma_M
&\le\int\|\nabla\theta\|^2\,d\gamma_M\\
&\le
\left(\mathbb E\|\nabla\theta\|^4\right)^{1/2}
\mathbb P\{\nabla\theta\ne0\}^{1/2}
\le Ce^{-cN^{4/3}}.
\end{aligned}
\tag{8}
\]
Polynomial factors are absorbed by reducing \(c\). Equations (5)–(8) prove (2), since hitting \(\mathcal B_N\) forces \(\sup_t\theta(J_t)^2=1\).

This proves a path estimate from a Dirichlet-energy cutoff. A pointwise tail followed only by a union bound over a time grid would not control excursions between the grid points.

If the initial law has density bounded by \(K_N\) relative to \(\gamma_M\), the right side of (2) is multiplied by \(K_N\). Also, with \(p_T(J)\) denoting the conditional hitting probability from \(J\), Markov's inequality gives
\[
\gamma_M\{p_T>\varepsilon\}
\le \frac{C(1+T)}{\varepsilon}e^{-cN^{4/3}}.
\tag{9}
\]
Thus the annealed result also supplies a typical-initial-point statement. It is not uniform over every point on a realized fiber.

## Derivative control for the normal frame

Write the orthonormal normal frame as
\[
n_0=h/\sqrt r,\quad n_1=w/\sqrt X,\quad
n_2=u/\sqrt{Z_2},\quad n_3=e/\sqrt{Z_3},\quad
n_4=v/\sqrt{Z_4}.
\]
The fixed-fraction good set can be chosen as
\[
\mathcal G_N=\{1/2\le r\le2,\ X\ge b_1/64,\
Z_j\ge b_j/64\ (2\le j\le4)\}.
\]
All estimates in the rest of this note are moments restricted to this set or to the corresponding preceding cutoff sets.

The previous first-derivative and structural-divergence estimates imply
\[
\|Dn_i\|=O_{L^q}(N^{-1}\log(2N)),\qquad
\operatorname{div}n_i=O_{L^q}(1),
\quad 1\le i\le4.
\tag{10}
\]
For divergence, use
\[
\operatorname{div}(f/\|f\|)
=\frac{\operatorname{div}f}{\|f\|}
-\frac{\langle f,(Df)^\top f\rangle}{\|f\|^3}.
\tag{11}
\]
The second term is at most \(\|Df\|/\|f\|\). For \(w\), the first term has order \(N^{-1}/N^{-1}=1\); for \(u,e,v\) it has order \(N^{-2}/N^{-2}=1\). These structural divergence bounds are essential: the estimate \(M\|Dn_i\|\) would be useless.

For the weight Hessian, second derivatives are needed. They follow without a new high-dimensional trace estimate. Start with the rescaled raw fields
\[
h,\quad Nb,\quad N^2c,\quad N^2d_{22},\quad N^2d_F.
\tag{12}
\]
All have bounded fixed moments. Their first derivatives have operator norm \(O_{L^q}(N^{-1}\log(2N))\). Their second derivatives, as bilinear maps from coefficient space to coefficient space, have norm \(O_{L^q}(N^{-5/2}\sqrt{\log(2N)})\) or smaller:

* \(D^2b[\xi,\omega]=2\mathsf T(\xi)\omega/M\), so \(D^2(Nb)=O(N^{-3})\).
* Differentiating the exact formula for \(Dc\) in third-direction-control.md gives \(D^2c=O_{L^q}(N^{-5}\sqrt{\log(2N)})\), hence \(D^2(N^2c)=O_{L^q}(N^{-3}\sqrt{\log(2N)})\).
* Differentiating \(\Phi^*(\Phi(h)^3)\) twice gives six terms with one \(\Phi(h)\) and two increments of size \(M^{-1/2}\). Thus \(D^2d_{22}=O_{L^q}(N^{-5}\sqrt{\log(2N)})\).
* For \(d_F\), use
    \[
    Dd_F=\frac2{\sqrt M}
    [\rho(C)+2\mathcal R_h\mathcal R_h^*-f_NI],
    \quad
    \|D\mathcal R_h[\xi]\|\le4\|\xi\|/\sqrt M,
    \]
    and \(\|DC\|\le2\|\mathcal R_h\|/\sqrt M\), with
    \(\|\mathcal R_h\|=O_{L^q}(\sqrt{\log(2N)/N})\). This gives
    \(D^2d_F=O_{L^q}(N^{-9/2}\sqrt{\log(2N)})\).

The orthogonal residuals of (12) have norms bounded away from zero on \(\mathcal G_N\), at their rescaled order-one normalization. Gram–Schmidt is a fixed-dimensional smooth operation involving products and inverse residual norms there. Its first and second derivatives are bounded by polynomials in those quantities. The inverse residual norms are bounded by fixed constants, and the raw field norms have bounded fixed moments. The chain rule consequently gives
\[
\|D^2n_i\|=O_{L^q}(N^{-2}\log^2(2N)).
\tag{13}
\]
The same estimate holds for the Hessian of the logarithm of every rescaled residual norm. This argument uses a fixed number of columns and does not introduce a factor \(M\).

## Gauss equation and weighted curvature

Let \(m=M-5\) be the fiber dimension. For each normal \(n_i\), write
\[
S_i=Q(Dn_i)Q\big|_{T\Sigma}.
\]
Up to a common sign, these are the shape operators. The Gauss equation in Euclidean space gives
\[
\operatorname{Ric}_{\Sigma}
=\sum_{i=0}^4[(\operatorname{Tr}S_i)S_i-S_i^2].
\tag{14}
\]
For the radial normal,
\[
S_0=(Mr)^{-1/2}I_{T\Sigma},
\qquad
(\operatorname{Tr}S_0)S_0-S_0^2
=\frac{M-6}{Mr}I_{T\Sigma}.
\tag{15}
\]
For the other normals, the tangent trace satisfies
\[
\operatorname{Tr}S_i
=\operatorname{div}n_i
-\sum_{\beta=0}^4
\langle n_\beta,Dn_i[n_\beta]\rangle.
\]
Equations (10)–(11) therefore give
\[
\operatorname{Tr}S_i=O_{L^q}(1),\qquad
\|S_i\|=O_{L^q}(N^{-1}\log(2N)).
\]
Combining with (14)–(15),
\[
\left\|
\operatorname{Ric}_{\Sigma}
-\frac{M-6}{Mr}I_{T\Sigma}
\right\|=O_{L^q}(N^{-1}\log(2N)).
\tag{16}
\]

The conditional density is proportional to
\[
\frac1{R\sqrt{XZ_2Z_3Z_4}}.
\]
On the fixed-radius fiber the factor \(R^{-1}\) is constant. We can thus use the ambient extension
\[
V=\frac12(\log X+\log Z_2+\log Z_3+\log Z_4).
\]
The derivative argument above gives
\[
\|\nabla V\|=O_{L^q}(N^{-1}\log(2N)),\qquad
\|\operatorname{Hess}V\|=O_{L^q}(N^{-2}\log^2(2N)).
\tag{17}
\]
Restriction to the fiber obeys
\[
\operatorname{Hess}_{\Sigma}V(a,b)
=\operatorname{Hess}V(a,b)
+\langle\nabla V,\mathrm{II}(a,b)\rangle.
\]
The second fundamental form has bilinear operator norm bounded by \(\sum_i\|S_i\|=O_{L^q}(N^{-1}\log(2N))\). Hence (17) implies
\[
\|\operatorname{Hess}_{\Sigma}V\|
=O_{L^q}(N^{-2}\log^2(2N)).
\tag{18}
\]
Finally \(r-1=O_{L^q}(M^{-1/2})\) on the radius cutoff. Adding (16) and (18) proves (3).

The weighted tensor convention is \(\operatorname{Ric}_\mu=\operatorname{Ric}_{\Sigma}+\operatorname{Hess}_{\Sigma}V\) for \(e^{-V}d\mathrm{vol}\); see [Wei–Wylie, comparison geometry](https://arxiv.org/abs/0706.1120). Only this convention is used here; no global comparison theorem is invoked.

## What remains

The path estimate makes normalization failures negligible along the stationary residual evolution for exponentially long coefficient times. The curvature estimate shows that a Gaussian point of a regular fiber has nearly the positive curvature of the ambient high-dimensional sphere, including the coarea weight.

Neither assertion proves a uniform fiber Poincaré inequality. The path theorem controls the norm denominators, whereas the typical curvature theorem also involves derivative and divergence fluctuations. Their exceptional sets are different. Moreover, a small stationary measure for negative curvature does not exclude a thin geometric bottleneck or control all initial points.

Even a uniform coefficient-fiber mixing rate would not by itself identify the instantaneous eigenbasis covariance with the unitary contact term. Such a conclusion still requires a spectral comparison or a relaxation theorem adapted to this highly correlated quartic noise. The Sine₂ proposition and eventual finite canonical density remain unresolved.

The later [fiber curvature path theorem](fiber-curvature-path.md) strengthens the curvature conclusion using the conserved invariant values: positivity holds throughout the Gram-good part of each typical fiber and along long stationary paths with exponentially small exception. The [orbit frame gap](orbit-frame-gap.md) also gives a quantitative conditional gap restricted to equivariant vector fields. Neither supplies a gap for invariant scalar spectral observables or removes the exceptional transport issue.

## Source

* [Complete third-chaos projection](one-body-control.md), [third-direction control](third-direction-control.md), and [pair-invariant control](pair-invariant-control.md): normalization tails, field derivatives, divergences, and the global five-statistic diffusion.
* [Regular fiber](regular-fiber.md): conditional reversibility and coarea disintegration.
* [Trutnau](https://bibos.math.uni-bielefeld.de/preprints/07-06-262.pdf): the forward/backward martingale identity used in (4).
* [Wei–Wylie](https://arxiv.org/abs/0706.1120): weighted Ricci convention.

This note uses analytic estimates and the cited standard stochastic/geometric identities. No new numerical calculation was needed.
