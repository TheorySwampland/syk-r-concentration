# Dyson spectral regularity

Status: the limiting scalar Dyson equation implies a global fourth-power time-integrability bound, full spectral support, absolute continuity, and a uniform positive bath spectral damping bound on every compact frequency interval. This supplies the starting point for the subsequent [global interval-mass bootstrap](dyson-global-regularity.md) and [causal stability theorem](causal-dyson-stability.md), which close the remaining integrability gap and prove exponential limiting decay. The deductions await independent review.

The starting input is the symmetric probability measure constructed in [the dynamical limit](dynamical-limit.md), whose characteristic function also appears in [the dimension-decreasing impurity argument](two-root-factorization.md). No finite-$N$ approximation is used below.

## Convention and statement

Let $\mu$ be a symmetric probability measure on $\mathbb R$, put $\nu=\mu^{*3}$, and assume

$$
m_\mu(z)=-\frac1{z+16m_\nu(z)},
\qquad
m_\sigma(z)=\int_{\mathbb R}\frac{d\sigma(x)}{x-z},
\qquad \operatorname{Im}z>0.
\tag{1}
$$

Thus the Stieltjes transform has positive imaginary part in the upper half-plane. Use the Fourier convention

$$
\widehat h(t)=\int_{\mathbb R}e^{itx}h(x)\,dx,
\qquad
h(x)=\frac1{2\pi}\int_{\mathbb R}e^{-itx}\widehat h(t)\,dt,
$$

and write

$$
c(t)=\int e^{itx}\,d\mu(x).
$$

The function $c$ is real and even, $c(0)=1$, and $|c|\le1$. The following conclusions hold.

* The time integral satisfies $\int_{\mathbb R}|c(t)|^4\,dt\le1/2$.
* The measure $\nu$ has a density $g\in L^1\cap L^2\cap L^4$, with $\|g\|_2^2\le1/(4\pi)$ and $\|g\|_4\le(4\pi)^{-3/4}$.
* The measure $\mu$ has full support and a density $f\in L^1\cap L^\infty_{\mathrm{loc}}$. Both $f$ and $g$ are strictly positive almost everywhere, and $c(t)\to0$ as $|t|\to\infty$.
* For every $R<\infty$, there is $d_R>0$ such that

    $$
    \inf_{\substack{|E|\le R\\0<\eta\le1}}
    \operatorname{Im}m_\nu(E+i\eta)\ge d_R,
    \qquad
    \sup_{\substack{|E|\le R\\0<\eta\le1}}
    |m_\mu(E+i\eta)|\le\frac1{16d_R}.
    \tag{2}
    $$

The constants $d_R$ are not asserted to have a useful uniform lower bound as $R\to\infty$.

## Integrated imaginary-part inequality

For $\eta>0$, define

$$
b_\eta(E)=\operatorname{Im}m_\mu(E+i\eta),
\qquad
d_\eta(E)=\operatorname{Im}m_\nu(E+i\eta).
$$

Both are nonnegative and have integral $\pi$. If $a_\eta(E)=E+16\operatorname{Re}m_\nu(E+i\eta)$, equation (1) gives

$$
b_\eta(E)=
\frac{\eta+16d_\eta(E)}
{a_\eta(E)^2+(\eta+16d_\eta(E))^2}.
$$

Consequently

$$
0\le b_\eta d_\eta
\le\frac{d_\eta}{\eta+16d_\eta}
\le\frac1{16}.
\tag{3}
$$

The pointwise bound alone is not integrated over the whole line. Instead, $b_\eta d_\eta\le\tfrac14\sqrt{b_\eta d_\eta}$, followed by Cauchy–Schwarz, gives

$$
\int_{\mathbb R}b_\eta(E)d_\eta(E)\,dE
\le\frac14
\left(\int b_\eta\right)^{1/2}
\left(\int d_\eta\right)^{1/2}
=\frac\pi4.
\tag{4}
$$

The unnormalized Poisson kernel $\eta/(x^2+\eta^2)$ has Fourier transform $\pi e^{-\eta|t|}$. Therefore

$$
\widehat b_\eta(t)=\pi e^{-\eta|t|}c(t),
\qquad
\widehat d_\eta(t)=\pi e^{-\eta|t|}c(t)^3.
$$

These functions are in $L^2$ for every $\eta>0$, so Plancherel applies before any limiting argument. Since $c$ is real,

$$
\int b_\eta d_\eta
=\frac\pi2\int_{\mathbb R}e^{-2\eta|t|}|c(t)|^4\,dt.
$$

Monotone convergence as $\eta\downarrow0$ now proves

$$
\boxed{\int_{\mathbb R}|c(t)|^4\,dt\le\frac12.}
\tag{5}
$$

This argument uses symmetry in identifying the cross-Plancherel integrand with the nonnegative fourth power. It does not first assume that either spectral measure has a density.

## Bath density

Since $|c|\le1$, equation (5) implies

$$
\int|c^3|^2\le\frac12,
\qquad
\int|c^3|^{4/3}\le\frac12.
$$

The Fourier transform of $\nu$ is $c^3$. The Fourier criterion for absolute continuity, Plancherel, and inverse Hausdorff–Young therefore give a density $g$ with

$$
\|g\|_2^2
=\frac1{2\pi}\int|c|^6
\le\frac1{4\pi},
\qquad
\|g\|_4
\le(2\pi)^{-3/4}\|c^3\|_{4/3}
\le(4\pi)^{-3/4}.
\tag{6}
$$

One can justify the density criterion distributionally: the inverse Fourier transform of $c^3$ in $L^2$ has the same action on Schwartz test functions as $\nu$, hence is its density. The $L^4$ inverse agrees with this density by Fourier uniqueness. In particular $g\ge0$, $\int g=1$, and $g$ is symmetric.

For almost every $E$, the Stieltjes boundary value exists and is

$$
m_\nu(E+i0)=u(E)+i\pi g(E),
\qquad u(E)=\operatorname{pv}\int\frac{g(x)}{x-E}\,dx.
\tag{7}
$$

Here $u$ is finite almost everywhere; this is the usual $L^p$, $1<p<\infty$, Hilbert-transform boundary theorem. Write $f$ for the density of the absolutely continuous part of $\mu$ at this stage. At almost every point with $g(E)>0$, equations (1) and (7), together with the Poisson boundary formula for the absolutely continuous part, give

$$
f(E)=
\frac{16g(E)}
{(E+16u(E))^2+(16\pi g(E))^2}>0.
\tag{8}
$$

Since $g$ is a probability density, this already proves that $\mu$ has a nonzero absolutely continuous part. It does not yet exclude an additional singular part.

## Propagation of support

Choose a symmetric, bounded, compactly supported, nonzero subdensity $f_0\le f$. For example, for a sufficiently large finite $R_0$ and any finite $M_0>0$ with nonzero resulting integral, take

$$
f_0(E)=\min\{f(E),M_0\}\,\mathbf1_{[-R_0,R_0]}(E).
$$

The symmetry of $\mu$ makes $f$ symmetric almost everywhere, so $f_0$ may be taken symmetric. Put $h_0=f_0*f_0$. Since $f_0\in L^2$, the function $h_0$ is continuous; translation continuity in $L^2$ proves this directly. Moreover

$$
h_0(0)=\int f_0(E)^2\,dE>0.
$$

Thus there are $\delta>0$ and $a>0$ such that $h_0(E)\ge a$ whenever $|E|\le\delta$. Positivity of convolution gives the measure inequality

$$
\nu=\mu*\mu*\mu
\ge\mu*(f_0\,dE)*(f_0\,dE)
=k(E)\,dE,
\qquad
k=\mu*h_0.
\tag{9}
$$

The function $k$ is continuous and nonnegative. Let $S=\operatorname{supp}\mu$. If $E\in S+(-\delta,\delta)$, choose $x\in S$ with $|E-x|<\delta$. A sufficiently small neighborhood of $x$ has positive $\mu$-mass and lies where $h_0(E-\cdot)\ge a$. Hence $k(E)>0$ on the open set $S+(-\delta,\delta)$.

Equation (9) says that $g\ge k$ almost everywhere. Equation (8) therefore makes $f>0$ almost everywhere on that open set. Every open neighborhood there has positive $\mu$-mass, so

$$
S+(-\delta,\delta)\subset S.
$$

The support $S$ is nonempty. Iterating this inclusion around any point in $S$ covers the whole real line. Consequently

$$
\operatorname{supp}\mu=\mathbb R,
\qquad
k(E)>0\quad\text{for every }E\in\mathbb R.
\tag{10}
$$

The second statement follows from the same neighborhood argument, now with $x=E$. In particular $g>0$ almost everywhere on the whole line.

## Removal of the singular part

Fix $R<\infty$ and define

$$
\kappa_R=\min_{|E|\le R+1}k(E)>0.
$$

For $|E|\le R$ and $0<\eta\le1$, equation (9) gives

$$
\begin{aligned}
d_\eta(E)
&\ge\kappa_R\int_{E-1}^{E+1}
\frac{\eta\,dx}{(x-E)^2+\eta^2}\\
&=2\kappa_R\arctan(1/\eta)
\ge\frac\pi2\kappa_R.
\end{aligned}
\tag{11}
$$

Thus (2) holds with $d_R=\pi\kappa_R/2$. Equation (1) also yields

$$
0\le b_\eta(E)\le|m_\mu(E+i\eta)|
\le\frac1{8\pi\kappa_R}.
\tag{12}
$$

The measures $\pi^{-1}b_\eta(E)\,dE$ converge weakly to $\mu$ as $\eta\downarrow0$. Testing (12) against nonnegative continuous functions compactly supported in $(-R,R)$ proves

$$
\mu\big|_{(-R,R)}\le\frac1{8\pi^2\kappa_R}\,dE.
$$

Since $R$ is arbitrary, $\mu$ has no singular part and its density is locally bounded. Equation (8) now holds almost everywhere on the whole line and shows $f>0$ almost everywhere. Finally $f\in L^1$, so the Riemann–Lebesgue lemma gives

$$
c(t)\longrightarrow0\qquad (|t|\longrightarrow\infty).
\tag{13}
$$

The removal of the singular part uses a bound uniform in $\eta$ before taking boundary values. Positivity of an almost-everywhere density alone would not exclude a singular component.

## Scalar transfer bound

The covariance solves the established causal Volterra equation

$$
c'(t)=-16\int_0^t c(t-s)^3c(s)\,ds,
\qquad c(0)=1.
$$

For $s=\eta-iE$ with $\eta>0$, define the absolutely convergent Laplace transforms

$$
C(s)=\int_0^\infty e^{-st}c(t)\,dt,
\qquad
F(s)=\int_0^\infty e^{-st}c(t)^3\,dt.
$$

Symmetry and the stated transform convention give

$$
C(\eta-iE)=-i m_\mu(E+i\eta),
\qquad
F(\eta-iE)=-i m_\nu(E+i\eta),
\qquad
C(s)=\frac1{s+16F(s)}.
\tag{14}
$$

In particular, uniformly on $|E|\le R$ and $0<\eta\le1$,

$$
\operatorname{Re}F(\eta-iE)\ge d_R,
\qquad
|\eta-iE+16F(\eta-iE)|\ge16d_R,
\qquad
|C(\eta-iE)|\le\frac1{16d_R}.
\tag{15}
$$

This is an Abel-regularized compact-frequency estimate. It permits a perturbative comparison of scalar resolvents on any fixed frequency interval once a suitable finite-$N$ transform error is available. It does not itself supply that finite-$N$ error or a global time-domain $L^1$ resolvent bound.

## Direct higher-degree consequence

For every integer $s\ge4$, the convolution $\mu^{*s}$ has a continuous bounded density $h_s$, since $|c|^s\le|c|^4\in L^1$. The inverse Fourier formula and (5) give

$$
\|h_s\|_\infty\le\frac1{2\pi}\int|c|^s\le\frac1{4\pi}.
$$

Therefore its positive time-average moment obeys, for $T>0$,

$$
\int_{\mathbb R}\operatorname{sinc}^2(T\omega/2)\,d\mu^{*s}(\omega)
\le\frac1{4\pi}\int_{\mathbb R}\operatorname{sinc}^2(T\omega/2)\,d\omega
=\frac1{2T},
\tag{16}
$$

where $\operatorname{sinc}(x)=\sin(x)/x$. This improves the limiting trace-relaxation rate for degree at least four. The leading degree-two subsystem observable is not covered by (16).

## A quantitative tail restriction

The spectral variance $16$ gives $|c'|\le4$. Hence

$$
\|(c^3)'\|_2^2
\le144\int|c|^4\le72,
\qquad
\|xg\|_2^2\le\frac{36}{\pi}.
$$

With the unnormalized Hilbert transform convention in (7), the identity

$$
xu(x)+1=\operatorname{pv}\int\frac{y g(y)}{y-x}\,dy
$$

holds in the distributional and $L^2$ boundary sense. Hilbert-transform isometry then gives

$$
\|xu+1\|_2^2\le36\pi.
$$

For $R\ge8$, define the distant cancellation set

$$
\mathcal B_R=\{x:|x|\ge R,\ |x+16u(x)|<|x|/2\}.
$$

On this set, $|xu+1|\ge x^2/64$, so

$$
|\mathcal B_R|\le C R^{-4}.
$$

Outside this set, the density formula (8) gives $f(x)\le64g(x)/x^2$. Consequently

$$
\int_{\{|x|\ge R\}\setminus\mathcal B_R}f(x)^2\,dx
\le\frac C{R^6}\|xg\|_2^2.
$$

Thus any failure of global $f\in L^2$ is confined to narrow cancellation sets in the distant tails. Their small Lebesgue measure does not control the squared density on them, so this observation does not complete a global integrability proof.

## Limit of this argument

The global Fourier input from this argument alone is $c\in L^4$, and its density bound for $\mu$ is local. Those conclusions do not by themselves imply $c\in L^2$, $c^3\in L^1$, or a lower bound on $d_R$ uniform as $R\to\infty$. The additional interval-mass argument in [dyson-global-regularity.md](dyson-global-regularity.md) now proves the needed global integrability; [causal-dyson-stability.md](causal-dyson-stability.md) then proves exponential limiting decay. These are deterministic limiting statements and do not decide the exact-eigenstate supremum.
