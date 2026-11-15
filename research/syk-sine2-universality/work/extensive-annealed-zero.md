# An extensive complex-zero cloud at the annealed crossover

Date: 2026-11-15. The entry was reread in full. This note derives a quantitative consequence of the actual complex-zero theorem without another cumulant expansion. The number of zeros at the square-root scale is of order $N$, rather than merely nonzero. The result concerns complex frequency and does not establish decay on the real-time axis or a finer endpoint regulator.

## Result

Keep the actual quartic ensemble and write

\[
\mathcal M_N(z)=\mathbb E\tau e^{zH},\qquad
\alpha_N=\mathbb P(Q_AQ_B=-Q_BQ_A)\sim16/N.
\]

Let $n_N(R)$ count the complex zeros of $\mathcal M_N$ in $|z|\le R$, with their analytic multiplicities. Put

\[
R_N^*=\sqrt{50/\alpha_N}.
\]

Then

\[
\boxed{\qquad
\frac1{32\alpha_N}\le n_N(R_N^*)
\le\frac{100}{\alpha_N\log2}.
\qquad}
\tag{1}
\]

The constants are deliberately loose. All these zeros lie outside $|z|<(e\alpha_N)^{-1/2}$. Thus a fixed annulus after the rescaling $z\mapsto\sqrt{\alpha_N}z$ contains $\Theta(\alpha_N^{-1})=\Theta(N)$ actual zeros.

This strengthens [annealed crossover](annealed-crossover.md), which located the first zero at distance $\Theta(\sqrt N)$. It prevents interpreting that obstruction as only finitely many zeros whose contribution to a normalized logarithm disappears with $N$.

## Exact input

Only three statements from the preceding note are needed:

\[
\mathcal M_N(0)=1,\qquad
|\mathcal M_N(z)|\le e^{|z|^2/2},
\tag{2}
\]

\[
[z^4]\log\mathcal M_N(z)=-\frac{\alpha_N}{12},
\tag{3}
\]

and the zero-free disk

\[
\mathcal M_N(z)\ne0\quad\text{for }|z|<(e\alpha_N)^{-1/2}.
\tag{4}
\]

Equation (2) follows from Gaussian Wick pairing and the Clifford trace bound, (3) from the exact fourth moment, and (4) from the already established connected-Wick bound. No higher-order coefficient asymptotic, zero-location conjecture, or continuation of a logarithm through a zero is used below.

## Removing the finitely many zeros in a disk

Choose $r$ such that

\[
48/\alpha_N<r^2<49/\alpha_N
\tag{5}
\]

and no zero lies on $|z|=r$. Zeros of a nonzero entire function are discrete, so such a choice is possible. List the zeros inside this disk as $\zeta_1,\ldots,\zeta_m$, with multiplicity. They are all nonzero.

For each zero define a disk Blaschke factor

\[
b_{\zeta,r}(z)
=c_\zeta\frac{r(z-\zeta)}{r^2-\bar\zeta z},
\qquad |c_\zeta|=1,
\]

where the phase is chosen so that $b_{\zeta,r}(0)>0$. Put

\[
B_r(z)=\prod_{j=1}^m b_{\zeta_j,r}(z),\qquad
F_r(z)=\mathcal M_N(z)/B_r(z).
\tag{6}
\]

Each denominator zero is outside the closed disk. The zeros in the numerator cancel with their correct multiplicities, so $F_r$ is analytic and zero-free near the closed disk. On its boundary $|B_r|=1$. Moreover

\[
F_r(0)=\prod_{j=1}^m\frac r{|\zeta_j|}\ge1.
\]

Choose the analytic logarithm $h_r=\log F_r$ with real value at zero. By (2) on the boundary and the harmonic maximum principle,

\[
\operatorname{Re}h_r(z)\le r^2/2\qquad(|z|\le r),
\qquad h_r(0)\ge0.
\tag{7}
\]

The elementary positive-real-part coefficient inequality, proved directly by a boundary Fourier coefficient in annealed-crossover.md, therefore gives

\[
|[z^4]h_r(z)|
\le\frac{r^2-2h_r(0)}{r^4}
\le\frac1{r^2}.
\tag{8}
\]

This bound concerns the zero-free quotient in a finite disk. It does not assume that $\mathcal M_N$ has a global logarithm.

## A fourth coefficient forces many zeros

Near zero, a single factor has logarithmic coefficient

\[
[z^4]\log b_{\zeta,r}(z)
=-\frac1{4\zeta^4}+\frac{\bar\zeta^4}{4r^8}.
\tag{9}
\]

The phase and constant term have no effect on this coefficient. Equations (4)–(5) give

\[
\left|[z^4]\log b_{\zeta,r}\right|
\le\frac1{4|\zeta|^4}+\frac1{4r^4}
\le\frac{\alpha_N^2}{4}\left(e^2+48^{-2}\right)
<2\alpha_N^2.
\tag{10}
\]

On the other hand, the identity $\log\mathcal M_N=h_r+\log B_r$ holds near zero after choosing consistent constants. By (3), (5), and (8),

\[
\left|[z^4]\log B_r\right|
\ge\frac{\alpha_N}{12}-\frac1{r^2}
\ge\frac{\alpha_N}{16}.
\tag{11}
\]

Summing (10) over the $m$ zeros and using (11) yields

\[
m\ge\frac1{32\alpha_N}.
\]

Since $r<R_N^*$, this proves the lower bound in (1).

The proof also retains angular information. Since the fourth coefficient in (3) is real,

\[
\sum_{|\zeta|<r}
\left(|\zeta|^{-4}-\frac{|\zeta|^4}{r^8}\right)
\cos(4\arg\zeta)
\ge\frac{\alpha_N}{4}.
\tag{12}
\]

Indeed the left side equals $\alpha_N/3+4\operatorname{Re}[z^4]h_r$, and (8) gives the asserted lower bound. Thus the relevant zero cloud cannot be replaced by a rotationally uniform distribution in this weighted fourth angular moment. Equation (12) still allows zeros near either the real or imaginary axes and does not select the real-time axis.

## Upper count from the same entire-function bound

Jensen's finite-disk identity gives, for any $R>0$,

\[
\sum_{|\zeta|<2R}\log\frac{2R}{|\zeta|}
=\frac1{2\pi}\int_0^{2\pi}
\log|\mathcal M_N(2Re^{i\theta})|\,d\theta
\le2R^2.
\tag{13}
\]

For clarity, this identity needs no global product representation. Factor the finitely many zeros inside the disk; the logarithm of the zero-free quotient has the mean-value property, while the circular average of $\log|Re^{i\theta}-\zeta|$ equals $\log\max(R,|\zeta|)$. Taking a limit covers a zero on the circle.

Every zero in $|z|\le R$ contributes at least $\log2$ to the left side of (13). Hence

\[
n_N(R)\le\frac{2R^2}{\log2}.
\tag{14}
\]

Setting $R=R_N^*$ proves the upper bound in (1). The stronger bound $|\mathcal M_N(z)|\le e^{(\operatorname{Re}z)^2/2}$ would improve this numerical constant, without changing the scale or any conclusion here.

## Meaning for a rescaled logarithm

Normalize the zero-counting measure on the compact annulus by

\[
\sigma_N
=\alpha_N\sum_{|\zeta|\le R_N^*}
\delta_{\sqrt{\alpha_N}\zeta}.
\tag{15}
\]

Its support lies in $\{e^{-1/2}\le|w|\le\sqrt{50}\}$ and its total mass stays between positive absolute constants. Consequently it has weakly convergent subsequences on this compact annulus, and every such limit is nonzero. This is a quantitative extensive-zero statement for the actual ensemble.

The local potential identity

\[
\Delta_w\left[\alpha_N\log\left|
\mathcal M_N(w/\sqrt{\alpha_N})\right|\right]
=2\pi\alpha_N\sum_{\zeta}\delta_{\sqrt{\alpha_N}\zeta}
\tag{16}
\]

holds distributionally on the plane. It follows by factoring an analytic function near each zero and using $\Delta\log|w|=2\pi\delta_0$. Thus the zeros carry nonvanishing normalized logarithmic charge at the crossover. No convergence of the full potentials outside the earlier common zero-free disk is inferred from the weak compactness of (15).

## What this does not control

Finite-disk factorization (6) is an exact signed resummation of the zeros, but its remaining harmonic factor is only bounded by (7). The zero count and weighted angular constraint do not determine $|\mathcal M_N(it)|$: the Blaschke factors may approach or avoid that axis, and their effect must be combined with the harmonic factor. Hence this argument supplies no decay estimate at real times larger than $c\sqrt N$.

In particular it does not extend the endpoint height $(\log N)^2/\sqrt N$, prove a uniform unweighted central density, or identify the adaptive $W$ contact. The new information is that a continuation mechanism cannot discard the complex zeros as a finite correction. Direct real-time Gaussian identities, analyzed separately in [quartic zero bias](quartic-zero-bias.md), remain a possible route that does not use a single logarithm.

## Dependency

All model-specific input is the exact Gaussian/Clifford calculation and the existing zero-free disk in [annealed crossover](annealed-crossover.md) and [growing-order control](growing-order-control.md). The finite Blaschke, positive-real-part, and Jensen steps were proved above in the form used. No niche external theorem or new literature search is required. No numerical computation was performed, and no claim of microscopic universality is made.
