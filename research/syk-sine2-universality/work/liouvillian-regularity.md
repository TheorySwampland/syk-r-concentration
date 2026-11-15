# Regularity of the limiting transfer law

Date: 2026-11-15. Status: consequences of the proved one-root recursion, pending independent review. These estimates concern the limiting transfer measure at scale \(N^{-1/2}\). They do not give a regulator-uniform finite-\(N\) density bound or microscopic level statistics.

The later [quantitative-transfer theorem](quantitative-transfer.md) bounds the finite-\(N\) Kolmogorov error by \(O_p((\log\log N)^{-1/2})\) and controls a growing scaled-time window. The singular-integral limitation below remains.

## Nonlinear Stieltjes identity

Let \(\mu=\mu_1\) be the symmetric one-root law from [Liouvillian limit](liouvillian-limit.md), and write
\[
m(z)=\int_{\mathbb R}\frac{\mu(dx)}{x-z},\qquad
m_3(z)=\int_{\mathbb R}\frac{\mu^{*3}(dx)}{x-z},
\qquad \operatorname{Im}z>0.
\]
The [first-return recursion](liouvillian-recursion.md) implies the exact identity
\[
\boxed{\qquad
-\frac1{m(z)}=z+16m_3(z).
\qquad}
\tag{1}
\]
The convolution in \(m_3\) is ordinary convolution of three independent scalar laws. It is not a matrix self-energy approximation at a finite \(N\).

To prove (1), let
\[
f(t)=\int e^{itx}\,\mu(dx).
\]
It is real and even on the real line, with \(|f|\le1\). The recursion gives
\[
f'(t)=-16\int_0^t f(s)f(t-s)^3\,ds,
\qquad f(0)=1,
\tag{2}
\]
first near zero by its convergent Taylor series and then for all real \(t\) by analyticity in its finite-exponential-moment strip.

For \(s>0\), define the absolutely convergent Laplace transforms
\[
F(s)=\int_0^\infty e^{-st}f(t)\,dt,\qquad
F_3(s)=\int_0^\infty e^{-st}f(t)^3\,dt.
\]
Equation (2) and integration by parts give
\[
sF(s)-1=-16F(s)F_3(s),\qquad
F(s)=\frac1{s+16F_3(s)}.
\]
Symmetry and the Fourier transform of the Poisson kernel give
\[
m(is)=iF(s),\qquad m_3(is)=iF_3(s).
\]
This proves (1) on the positive imaginary axis. Both sides extend analytically to the upper half-plane. The denominator \(z+16m_3(z)\) has strictly positive imaginary part, so it never vanishes there. Analytic continuation proves the stated identity.

## Uniform interval-mass bound

For every real \(x\) and \(r>0\),
\[
\boxed{\qquad
\mu([x-r,x+r])\le\min(1,\sqrt r).
\qquad}
\tag{3}
\]
In particular, \(\mu\) has no atoms and its distribution function is uniformly Hölder continuous with exponent \(1/2\).

Take imaginary parts of (1). If \(v=\operatorname{Im}m(z)\) and \(v_3=\operatorname{Im}m_3(z)\), then
\[
\frac{v}{|m(z)|^2}=\operatorname{Im}z+16v_3.
\]
Since \(v\le|m|\), this implies
\[
v\,v_3\le\frac1{16}.
\tag{4}
\]

Put \(a=\mu([x-r,x+r])\). By symmetry, the interval centered at \(-x\) with the same radius also has mass \(a\). Adding two independent variables in the first interval and one in the reflected interval gives
\[
\mu^{*3}([x-3r,x+3r])\ge a^3.
\]
Evaluate at \(z=x+i\sqrt3\,r\). The scalar Poisson kernel then yields
\[
v\ge\frac{\sqrt3}{4r}a,\qquad
v_3\ge\frac{\sqrt3}{12r}a^3.
\]
Substitute into (4):
\[
\frac{a^4}{16r^2}\le\frac1{16}.
\]
This is (3). The choice of imaginary height \(\sqrt3\,r\) gives the displayed constant for the normalization of \(H_N\) used in this unit.

For every fixed grade \(p\), \(\mu_p=\mu^{*p}\). Convolution with a probability measure cannot increase the supremum of interval masses. Consequently
\[
\boxed{\qquad
\sup_x\mu_p([x-r,x+r])\le\min(1,\sqrt r)
\quad\text{for every }p\ge1.
\qquad}
\tag{5}
\]
The bound does not claim absolute continuity or a bounded density. Atomlessness and a Hölder distribution function are the precise conclusions.

## Fractional singular integrals of the limiting law

For \(0<s<1/2\), layer integration of (5) gives
\[
\boxed{\qquad
\sup_{E\in\mathbb R}\int |x-E|^{-s}\,\mu_p(dx)
\le\frac1{1-2s}.
\qquad}
\tag{6}
\]
Indeed, the pointwise bound by one plus the layer integral over radii below one gives
\[
s\int_0^1 r^{-s-1}\mu_p([E-r,E+r])\,dr
\le\frac{s}{1/2-s}.
\]
This is a bound for the limit law. The finite-\(N\) transition measure generally has an atom at zero from its diagonal matrix elements, so the analogous unregularized inverse-transfer integral can be infinite at every finite \(N\). No exchange of these singular integrals with the limit is being made.

## A qualitative finite-\(N\) consequence

Let \(F_{N,p}\) and \(F_p\) be the distribution functions of \(\mu_{N,p}\) and \(\mu_p\). Weak convergence to the continuous distribution function \(F_p\) gives
\[
d_{N,p}:=\sup_x|F_{N,p}(x)-F_p(x)|\longrightarrow0.
\]
This elementary uniform-convergence fact follows by choosing a finite partition whose limiting interval masses are small, using convergence at its endpoints, and controlling the two tails.

For closed intervals, the same bound applies to left limits of the distribution functions. Thus
\[
\sup_x\mu_{N,p}([x-r,x+r])
\le\sqrt r+2d_{N,p}.
\tag{7}
\]
The subsequent quantitative-transfer theorem bounds \(d_{N,p}\) by \(O_p((\log\log N)^{-1/2})\). This rate remains too slow for mean-spacing comparisons.

For any sequence \(\varepsilon_N=o(N^{-1/2})\), (7) implies
\[
\mathbb E\,\frac1L\sum_{i,j}
|\langle u_i,\Gamma_Su_j\rangle|^2
\mathbf1_{\{|\lambda_i-\lambda_j|\le\varepsilon_N\}}
\longrightarrow0.
\tag{8}
\]
For \(p=4\), this is the same statement with the annealed averaged transition weights \(T_{ij}\). It includes an arbitrarily narrow transfer window, but only asserts that its total weight vanishes; it supplies no comparison with the exponentially small weight predicted for a microscopic interval.

The macroscopic-energy joint limit also permits conditioning on a fixed energy interval of positive Gaussian mass. It does not permit replacing that fixed interval by a shrinking central one without a further estimate.

## Averaged return amplitude

The characteristic function for grade \(p\) is \(f_p(t)=f(t)^p\). Bound (5) implies the quantitative time-average estimate
\[
\boxed{\qquad
\frac1T\int_{-T}^T
\left(1-\frac{|t|}{T}\right)|f_p(t)|^2\,dt
\le C T^{-1/2},
\qquad T\ge1.
\qquad}
\tag{9}
\]
It also gives \(T^{-1}\int_0^T|f_p(t)|^2dt\le C'T^{-1/2}\), by applying (9) with \(2T\).

For completeness, the left side of (9) is
\[
\iint
\left[\frac{\sin(T(x-y)/2)}{T(x-y)/2}\right]^2
\,\mu_p(dx)\mu_p(dy).
\]
The squared sinc kernel is bounded by \(\min(1,4/(T^2|x-y|^2))\). For each \(x\), split the \(y\)-integral into \(|x-y|\le2/T\) and dyadic annuli. Equation (5) bounds the first part by \((2/T)^{1/2}\). The annuli are bounded by a constant times
\[
T^{-1/2}\sum_{k\ge0}2^{-2k}2^{k/2},
\]
which proves (9).

This is an averaged statement about the limiting return amplitude. It does not prove pointwise decay at every large time, nor a finite-\(N\) estimate at times growing with \(N\).

## Remaining microscopic gap

The recursion and (1) give analytic information that the fixed moments alone did not supply. The limiting transfer law is atomless, has uniform square-root interval bounds, and has a decaying averaged return probability.

The actual universality criterion concerns adaptive matrix elements within a shrinking central spectral window and a regulator of order \(D^{-1}\). The unknown rate \(d_{N,p}\), conditioning on those windows, and the residual diagonal-noise contact remain outside these results. The transfer law is also distinct from the canonical density of the Hamiltonian itself; its regularity does not prove finite \(c_N\).
