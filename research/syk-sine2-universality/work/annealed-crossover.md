# Annealed crossover and the nearest complex zero

Date: 2026-11-15. The entry was reread in full. This note proves an actual-model limitation of the cumulant-logarithm route at the square-root time scale and identifies a non-Gaussian analytic crossover rate there. It does not establish decay beyond that scale or improve the microscopic endpoint regulator.

## Result

Let

\[
H=M^{-1/2}\sum_{A\in\binom{[N]}4}J_AQ_A,
\qquad M=\binom N4,
\qquad \mathcal M_N(z)=\mathbb E\tau e^{zH},
\]

where $N=8k+2$, the $J_A$ are independent standard real Gaussians, and $\tau$ is the normalized positive-parity-block trace. Put

\[
\alpha_N=\frac{4\binom{N-4}3+4\binom{N-4}1}{\binom N4}
\sim\frac{16}N.
\]

Let $R_N$ be the distance from zero to the nearest complex zero of $\mathcal M_N$. Such a zero exists, and

\[
\boxed{\qquad
\frac1{\sqrt{e\alpha_N}}\le R_N\le\sqrt{\frac{12}{\alpha_N}}.
\qquad}
\tag{1}
\]

Thus the actual cumulant series has radius of convergence $\Theta(\sqrt N)$. The upper bound is not a defect of the spanning-tree majorant: a complex zero of the actual mean exponential transform forces it.

There is also a limiting analytic function $\Psi$ on $|s|<(16e)^{-1/2}$ such that, locally uniformly there,

\[
\frac1N\log\mathcal M_N(\sqrt N\,s)\longrightarrow\Psi(s),
\tag{2}
\]

where the branch is fixed by $\log\mathcal M_N(0)=0$. Its first terms are

\[
\boxed{\quad
\Psi(s)=\frac{s^2}{2}-\frac43s^4+\frac{352}{45}s^6+O(s^8).
\quad}
\tag{3}
\]

In particular, for fixed sufficiently small real $u$,

\[
\frac1N\log\varphi_N(\sqrt N\,u)
\longrightarrow
-\frac{u^2}{2}-\frac43u^4-\frac{352}{45}u^6+O(u^8),
\quad \varphi_N(t)=\mathcal M_N(it).
\tag{4}
\]

The characteristic function is positive on this sufficiently small real-time interval, so the logarithm in (4) is real. The $u^4$ and $u^6$ terms survive at order $N$: the crossover is already non-Gaussian even where exponential damping is proved.

The zeros in (1) are complex. No claim is made that one lies on the imaginary $z$ axis, that $\varphi_N$ vanishes at a real time of order $\sqrt N$, or that stronger real-time decay is false.

## Entire-function bound from the actual Clifford ensemble

For every integer $m\ge0$, Wick expansion and the unitary Clifford trace bound give

\[
0\le\mathbb E\tau H^{2m}\le(2m-1)!!.
\tag{5}
\]

Odd annealed moments vanish. Consequently $\mathcal M_N$ is entire and

\[
|\mathcal M_N(z)|\le e^{|z|^2/2}.
\tag{6}
\]

One can also use positivity of the mean spectral measure to obtain $|\mathcal M_N(z)|\le\mathcal M_N(\operatorname{Re}z)\le e^{(\operatorname{Re}z)^2/2}$, but (6) is sufficient below.

The fourth moment is exact:

\[
\mathbb E\tau H^4=3-2\alpha_N,
\qquad \kappa_4=-2\alpha_N.
\tag{7}
\]

Indeed two Wick pairings have trace one. The crossing pairing contributes the mean sign $1-2\alpha_N$ of two quartic labels. This argument remains valid in the selected parity block because every fully paired Clifford word is scalar.

## A complex zero must occur at square-root distance

Suppose $\mathcal M_N$ has no zero on $|z|<R$. Then its normalized analytic logarithm $K_N(z)$ exists on this disk. Fix $r<R$ and set

\[
F_r(z)=\frac{r^2}{2}-K_N(z),\qquad |z|\le r.
\]

Equation (6) gives $\operatorname{Re}F_r\ge0$, while $F_r(0)=r^2/2$. For an analytic function $F(z)=a_0+\sum_{j\ge1}a_jz^j$ with nonnegative real part on a disk of radius $r$, the elementary positive-real-part coefficient inequality is

\[
|a_j|\le\frac{2\operatorname{Re}a_0}{r^j}.
\tag{8}
\]

For completeness, on any smaller circle of radius $r'<r$, the $j$th Fourier coefficient of the nonnegative function $\operatorname{Re}F(r'e^{i\theta})$ is $a_jr'^j/2$. Its absolute value is bounded by its mean $\operatorname{Re}a_0$. Let $r'\uparrow r$. This proves (8) without a separate analytic-function theorem being assumed.

Apply (8) to $F_r$ with $j=4$. By (7),

\[
\frac{\alpha_N}{12}
=|[z^4]K_N(z)|
\le\frac1{r^2}.
\]

Therefore every zero-free disk has radius at most $\sqrt{12/\alpha_N}$. This also proves existence of a zero: otherwise $r$ could be arbitrarily large.

For the lower bound, [growing-order control](growing-order-control.md) proves, for $m\ge2$,

\[
|\kappa_{2m}|
\le(2m-1)!!\,2^{m-1}m^{m-2}\alpha_N^{m-1}.
\tag{9}
\]

The cumulant series converges for $e\alpha_N|z|^2<1$. Its exponential agrees with the entire function $\mathcal M_N$ near zero and hence throughout that disk. It therefore supplies an actual zero-free disk of radius $(e\alpha_N)^{-1/2}$. This finishes (1).

The Taylor series of $K_N$ has radius precisely $R_N$: a zero of $\mathcal M_N$ is a singularity of its logarithm, and a normalized logarithm exists throughout the disk before the first zero. Thus (1) measures the actual cumulant-series radius, not merely a sufficient convergence range.

## Analytic crossover limit

For each fixed $m$, $\mathbb E\tau H^{2m}$ is a rational function of $N$ for sufficiently large $N$. To see this directly, fix a Wick pairing and classify its $m$ quartic labels by their finite index-incidence pattern. Every such pattern uses at most $4m$ Majorana indices. Its number of realizations is a fixed multiple of a falling factorial $(N)_v$, and its Clifford sign depends only on that pattern. Division by $M^m$ gives a rational function. There are finitely many patterns at each fixed $m$.

The same holds for the cumulant $\kappa_{2m}$, because cumulants are fixed polynomials in moments. The bound (9) implies that the rational function $N^{m-1}\kappa_{2m}$ stays bounded at infinity. It therefore has a finite limit

\[
\lambda_{2m}=\lim_{N\to\infty}N^{m-1}\kappa_{2m}.
\tag{10}
\]

This argument proves existence of every fixed coefficient; it does not supply a uniform-in-$m$ asymptotic remainder.

Nevertheless, (9) does supply a uniform majorant for taking the analytic limit. It gives

\[
\frac{|N^{m-1}\kappa_{2m}|}{(2m)!}
\le\frac{m^{m-2}}{2m!}(N\alpha_N)^{m-1},
\quad m\ge2.
\tag{11}
\]

Since $N\alpha_N\to16$, the right side is summable against $|s|^{2m}$ on every compact subdisk of $|s|<(16e)^{-1/2}$. Dominated convergence gives

\[
\Psi(s)=\frac{s^2}{2}
+\sum_{m\ge2}\frac{\lambda_{2m}}{(2m)!}s^{2m},
\]

and proves (2). This is a limit of actual logarithms on common zero-free disks, rather than a formal high-temperature series. It provides no analytic continuation outside the stated disk, and no convergence rate is asserted.

## The first triangle correction

The quartic coefficient is immediate from (7): $\lambda_4=-32$.

For the sixth coefficient, take three independent uniform quartic labels $A,B,C$ and define

\[
p_N=\mathbb P(A\text{ anticommutes with }B,\ B\text{ with }C,\ C\text{ with }A).
\]

Among the fifteen pairings of six positions, the crossing graph has respectively zero, one, two, or three edges in $5,6,3,1$ cases. The two-edge graph is a path. Its two anticommutation events are independent after conditioning on the middle label, with probability $\alpha_N^2$. Therefore, writing $q_N=1-2\alpha_N$,

\[
\begin{aligned}
\mathbb E\tau H^6
&=5+6q_N+3q_N^2
+\left(1-6\alpha_N+12\alpha_N^2-8p_N\right)\\
&=15-30\alpha_N+24\alpha_N^2-8p_N.
\end{aligned}
\]

The centered sixth-cumulant relation consequently gives

\[
\kappa_6=24\alpha_N^2-8p_N.
\tag{12}
\]

The leading event contributing to $p_N$ is that all three quartics share one common Majorana index and their other nine indices are distinct. Conditioning on $A$ gives its exact probability

\[
\frac{4\binom{N-4}3\binom{N-7}3}{M^2}.
\]

Any other triple satisfying the three odd-intersection constraints uses at most nine distinct Majorana indices. Indeed three quartics using ten indices incur exactly two index identifications; to meet all three pairs, those identifications must be one index shared by all three. With $A$ fixed, every other pattern therefore has at most five freely chosen indices and contributes $O(N^5/M^2)=O(N^{-3})$. Thus

\[
p_N=\frac{64}{N^2}+O(N^{-3}),
\qquad
\lambda_6=24\cdot16^2-8\cdot64=5632.
\tag{13}
\]

Dividing by $4!$ and $6!$ gives (3). Replacing the three anticommutation events by independent Bernoulli events would put $p_N$ at order $N^{-3}$ and would incorrectly give $\lambda_6=6144$. The common-Majorana triangle therefore changes the leading crossover rate; finite anticommutation-graph correlations cannot be discarded at this scale.

## What radial Gaussian averaging supplies

There is a useful exact separation of the coefficient radius. Write $J=RU$ with $R\sim\chi_M$ independent of the uniform unit vector $U$, and put

\[
B_U=\sum_AU_AQ_A,\qquad \tau B_U^2=1,
\qquad a_M=\frac{\mathbb ER}{\sqrt M}.
\]

Then $H=(R/\sqrt M)B_U$. Define $\psi_N(t)=\mathbb E_U\tau e^{itB_U}$. For real $t$, Taylor expansion in the scalar radius around its mean gives

\[
\boxed{\quad
|\varphi_N(t)-\psi_N(a_Mt)|
\le\frac{t^2\operatorname{Var}(R)}{2M}
\le\frac{t^2}{2M}.
\quad}
\tag{14}
\]

The first-order term averages to zero. The absolute second derivative is bounded by $t^2\tau B_U^2=t^2$. Finally $\operatorname{Var}(R)\le1$ follows from Gaussian Poincaré and $|\nabla\|J\||=1$ almost everywhere.

Equation (14) is an absolute comparison, useful for $t=o(N^2)$. It contains no decay bound for the fixed-radius characteristic function. At $t\asymp\sqrt N$ its error is polynomial, much larger than the exponentially small characteristic function proved in (4); it is therefore not a relative approximation at the crossover and does not extend the established exponential damping.

## Consequence for the unresolved route

The square-root crossover is an actual feature of the model in two distinct senses: the first complex zero occurs at that distance, and the scaled logarithm already has order-one non-Gaussian corrections there. This sharpens the earlier statement that the absolute resolvent-word series stops contracting when $N\eta^2=O(1)$.

It does not prove that the real-time characteristic function loses decay. A successful continuation below the endpoint height $N^{-1/2}$ could still control the actual characteristic function along the imaginary $z$ axis through or around complex zeros, or obtain cancellation estimates for resolvent words without using one analytic cumulant logarithm. The present bounds supply neither input. The small-disk crossover rate also does not determine the adaptive $W$ endpoint law at such regulators.

## Dependency and scope

The new argument uses exact Gaussian Wick pairing, quartic Clifford commutation, the elementary positive-real-part coefficient inequality proved above, and the uniform cumulant bound already derived in [growing-order control](growing-order-control.md). The pinned [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Definition `def:thetas` and the immediately following identity, identifies its profile coefficients with these same classical cumulants. No unquantified higher-order stability constant from that source is used here. The radial comparison is an independent exact calculation; no new external primary-source input is needed.

The original Sine$_2$ proposition remains unresolved. No mean-spacing count, canonical central density, adaptive microscopic contact estimate, or signed loop closure follows from this note.
