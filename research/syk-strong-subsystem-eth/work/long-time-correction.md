# A controlled pre-collision range and the missing kinetic closure

Status: a logarithmic-physical-time off-flavor anticommutator bound is proved below as a consequence of the supplied Jacobian theorem. The same-flavor factorization isolated here is now proved at that scale by [the dimension-decreasing impurity argument](two-root-factorization.md). Exact low-order corrections and a leading ladder candidate identify concrete restrictions on a kinetic argument; no dissipative collision gap or removal of the norm-edge states is claimed. New deductions await independent review.

The full entry and the new [resonant-kernel obstruction](resonant-kernel-obstruction.md) were read before this continuation. The target remains exact strong subsystem ETH. The coherent near-kernel vectors and polarized quasimodes do not settle it.

## An all-time degree-Dirichlet bound

Let $K_N=\sqrt N H_N$, $U_t=e^{itK_N}$, and let $\mathcal N$ count Clifford degree. Define

$$
J_N=\sqrt{\frac{N^4}{6\binom N4}}\longrightarrow2,
\qquad \kappa_N=133J_N.
$$

The supplied fast-mixing source proves, on an event of probability at least $1-2e^{-N}$, that its block Hilbert–Schmidt superoperator $\mathsf M(\gamma,\gamma)$ has norm at most $\kappa_N$ in this normalization. Its filtering proof, [source lines 727–743](../input/arxiv-2610.05953v1/source/main.tex), then gives the following consequence:

$$
\boxed{
\|\mathcal N^{1/2}(U_tYU_t^\dagger)\|_{2,\tau}
\le e^{\kappa_N|t|}\|\mathcal N^{1/2}Y\|_{2,\tau}
}
\tag{1}
$$

simultaneously for every operator $Y$ and every real $t$. In particular, $Y$ may depend on the realized disorder. This is a quenched upper transport estimate on the full operator Hilbert space, not a Taylor-series statement restricted to small time.

### Exact domain and sign check

At inverse temperature zero the source uses $c_i(X)=[\gamma_i,X]/2$. For even $Y$, $c_i(Y)$ is the Clifford derivative $\partial_iY$. For odd $Y$,

$$
c_i(P_NY)=-P_N\partial_iY.
$$

Parity commutes with the Hamiltonian, and multiplication by parity preserves the Hilbert–Schmidt norm. Apply the source's $v(s)$ differential equation and Grönwall argument to $Y$ in the even case and $P_NY$ in the odd case. The two parity parts are orthogonal. The identity $\sum_i\|\partial_iY\|_2^2=\|\mathcal N^{1/2}Y\|_2^2$ proves (1).

One can equivalently use the real-time fermionic Jacobian. Its coefficient map is $\mathsf M(\gamma(t),-\gamma(t))$. There is no new probability assumption for this sign variant: right multiplication $R_P(X)=XP_N$ obeys exactly

$$
\mathsf M(\gamma,\gamma)R_P
=R_P\mathsf M(\gamma,-\gamma).
$$

Thus the two maps have equal Hilbert–Schmidt operator norm for every realization. Real-time evolution conjugates this block map unitarily. No comparison of different disorder spectra or mixed-time imaginary evolutions enters the argument.

## Logarithmic-time off-flavor CAR

Write $X_i(t)=U_t\gamma_iU_t^\dagger$. Its normalized Hilbert–Schmidt norm is one, so its Clifford size

$$
\mathsf s_i(t)=\|\mathcal N^{1/2}X_i(t)\|_2^2
$$

lies between one and $N$. Equation (1) gives $\mathsf s_i(t)\le e^{2\kappa_N|t|}$ on the source event.

For an odd Clifford expansion, the squared norm of $\{X_i(t),\gamma_j\}/2$ is exactly the sum of coefficient squares on supports containing $j$. Permutation symmetry among $j\ne i$, followed by the trivial size bound on the exceptional event, proves

$$
\boxed{
\mathbb E\left\|\frac{\{X_i(t),X_j(u)\}}2\right\|_2^2
\le\frac{e^{2\kappa_N|t-u|}}{N-1}
+\frac{2Ne^{-N}}{N-1},\qquad i\ne j.
}
\tag{2}
$$

A common time translation reduces the two times to $t-u,0$. In particular, for every fixed $\epsilon>0$, the right side tends to zero uniformly when

$$
|t-u|\le\frac{1-\epsilon}{2\kappa_N}\log N.
\tag{3}
$$

This reaches a small constant times $\log N$ in physical time, or $\sqrt N\log N$ in the target Hamiltonian normalization. Its constants are not optimized. It improves the available **off-flavor** range beyond the earlier $\log\log N$ window; it does not by itself improve the full scalar-CAR or time-average endpoint theorem.

## The exact same-flavor bottleneck

Let

$$
c_N(t)=\mathbb E\tau[X_i(t)\gamma_i],
\qquad
b_N(t)=\mathbb E\tau[A(t)A],\quad A=i\gamma_1\gamma_2.
$$

The same orthogonally invariant four-tensor identity used in [the multi-time proof](multitime-route.md) gives

$$
\mathbb E\left\|
\frac{\{X_i(t),\gamma_i\}}2-c_N(t)I
\right\|_2^2
=b_N(t)-c_N(t)^2+O(\delta_{\rm off,N}(t)),
\tag{4}
$$

where $\delta_{\rm off,N}$ is the off-flavor $L^2$ norm from (2), and the error can also retain an additional smaller $O(\delta_{\rm off,N}^2)$ term. Thus the missing estimate at logarithmic time is quantitative two-root factorization, $b_N(t)\approx c_N(t)^2$.

Gaussian Poincaré does not supply that factorization. It gives the strong scalar trace-concentration bound

$$
\operatorname{Var}\bigl(\tau[X_i(t)\gamma_i]\bigr)
\le\frac{4t^2N}{\binom N4},
\tag{5}
$$

because Duhamel and Clifford Hilbert–Schmidt orthogonality give a global Lipschitz constant $2|t|\sqrt{N/\binom N4}$. Equation (5) controls disorder fluctuations of a normalized trace. It leaves the intrinsic matrix variance in (4) untouched.

For the norm-edge and positive-intensity constructions, a new approximation of $c_N$ by the limiting function $c$ is not essential. The deterministic finite-$N$ function $c_N$ is itself positive definite, has $c_N(0)=1$, and has second spectral moment exactly $16$. An $N$-dependent CAR process built from this kernel still has a trace-one time-averaging kernel and the same Rademacher endpoint argument. Therefore a useful next theorem could target (4) directly without first proving a new uniform scalar Schwinger–Dyson limit. It must nevertheless control $b_N-c_N^2$; degree growth alone does not do so.

## First connected correction

For distinct flavors, the short-time coefficient is exact:

$$
\mathbb E\left\|\frac{\{X_1(t),\gamma_2\}}2\right\|_2^2
=\frac{48}{N-1}t^2+O_N(t^4).
\tag{6}
$$

Indeed, the first derivative receives contributions only from quartets containing both indices. There are $\binom{N-2}{2}$ of them; the anticommutator coefficient has squared magnitude $4N/\binom N4$ after division by two, giving $4N\binom{N-2}{2}/\binom N4=48/(N-1)$. Odd disorder orders vanish.

The exact size identity also gives

$$
(N-1)\mathbb E\left\|\frac{\{X_1(t),\gamma_2\}}2\right\|_2^2
=\mathbb E\mathsf s_1(t)
-\mathbb E\left\|\frac{\{X_1(t),\gamma_1\}}2\right\|_2^2.
\tag{7}
$$

The first correction therefore measures the spread away from the original flavor. It is not a decay estimate for an energy-diagonal observable.

### Finite-order rooted calculation

The script [collision_moment.py](collision_moment.py), with output [collision-moment.json](collision-moment.json), marks the intermediate active support in the previously established rooted Wick paths. Its two weights are the support size and the indicator that the original flavor remains active. For each fixed Taylor order, the same fresh-support count as in the dynamical proof gives its large-$N$ coefficient; an extra support-size factor changes only the fixed-order error constant.

In the variable $u=4t$, the resulting Taylor jets are

$$
\begin{aligned}
\mathbb E\mathsf s_1(t)&\sim
1+2u^2+\frac{u^4}{3}+\frac{11u^6}{90}
-\frac{173u^8}{5040}+\frac{151u^{10}}{9072}+\cdots,\\
(N-1)\mathbb E\left\|\frac{\{X_1(t),\gamma_2\}}2\right\|_2^2
&\sim3u^2-\frac{u^4}{4}+\frac{47u^6}{120}
-\frac{61u^8}{420}+\frac{2251u^{10}}{37800}+\cdots.
\end{aligned}
\tag{8}
$$

Here $\sim$ means convergence of each displayed Taylor coefficient as $N\to\infty$, not a uniform remainder statement at increasing time. The alternating coefficients are retained; replacing them by a positive classical branching series would change the static-disorder dynamics.

## A precise ladder candidate, with its limit stated

The size-marked rooted coefficients agree through the recorded order with the two-time retarded ladder

$$
\begin{aligned}
D(t_1,t_2)={}&c(t_1)c(t_2)\\
&+48\int_0^{t_1}\!du\int_0^{t_2}\!dv\,
c(t_1-u)c(t_2-v)c(u-v)^2D(u,v).
\end{aligned}
\tag{9}
$$

The factor $48$ has primary-source provenance. [Maldacena–Stanford, §3.6.1, equation (3.156)](https://arxiv.org/html/1604.07818) gives the retarded kernel $J^2(q-1)G_RG_RG_{lr}^{q-2}$. At infinite temperature, $G_R=\theta c$, $G_{lr}=c/2$, and the present normalization has $J^2=64$, $q=4$. The inhomogeneous recursion is stated in [Murugan–Stanford–Witten, equation (8.12)](https://arxiv.org/html/1706.05362). The exact relation of operator size to squared anticommutators is also recorded by [Roberts–Stanford–Streicher, equations (2.7)–(2.10)](https://arxiv.org/html/1802.02633).

The seed in (9) belongs to the **total** marked response, including the original flavor. The leading distinct-flavor response is $D(t_1,t_2)-c(t_1)c(t_2)$, rather than $D$ itself. The diagonal expansion of (9) reproduces all coefficients in the first line of (8) through $u^{10}$.

Equation (9) is retained here as the appropriate leading ladder candidate. These primary sources and coefficient checks do not provide a finite-$N$ remainder through $c\log N$, nor do they justify using the ladder after its connected response becomes order $N$. A controlled continuation would require an approximate finite-$N$ two-time equation with a normed remainder, followed by stability estimates that remain valid in the desired time window. No such estimate has been established in this note.

## A high-moment nonuniformity visible at fourth order

The dependence on replica or moment order is already nontrivial before any long-time resummation. Let

$$
\overline A_t=\frac1{2t}\int_{-t}^{t}e^{isK_N}Ae^{-isK_N}\,ds,
\qquad A=i\gamma_1\gamma_2.
$$

Define the exact anticommuting fractions

$$
u_2=\frac{2\binom{N-2}{3}}{\binom N4},\qquad
u_4=\frac{4\binom{N-4}{3}+4(N-4)}{\binom N4}.
$$

Gaussian Wick contraction gives

$$
\begin{aligned}
\mu_2&=\mathbb E\tau|[K_N,A]|^2=4Nu_2,\\
\mu_4&=\mathbb E\tau\bigl(A\operatorname{ad}_{K_N}^4A\bigr)
=24N^2u_2^2+16N^2u_2u_4,\\
\kappa_4&=\mathbb E\tau|[K_N,A]|^4=2\mu_2^2.
\end{aligned}
\tag{10}
$$

For the last identity, the contributing quartets contain exactly one of the two initial indices. Their two equally sized families make the average commutation sign of two such quartets exactly zero. In the middle identity the three Wick pairings contribute $16N^2u_2^2$, $16N^2u_2u_4$, and $8N^2u_2^2$.

Since $A^2=I$, the symmetric time average satisfies

$$
\mathbb E\tau(\overline A_t^{2p})
=1-\frac p3\mu_2t^2
+\left(\frac{2p}{45}\mu_4+\frac{p(p-1)}{18}\kappa_4\right)t^4
+O_{N,p}(t^6).
\tag{11}
$$

This follows by expanding $\overline A_t=A-t^2\operatorname{ad}_{K_N}^2A/6+t^4\operatorname{ad}_{K_N}^4A/120+\cdots$ and using $\{A,\operatorname{ad}_{K_N}^2A\}=2[K_N,A]^\dagger[K_N,A]$.

In $u=4t$, the coefficient expansion is

$$
\begin{aligned}
\mathbb E\tau(\overline A_t^{2p})={}&1-
\left[\frac{2p}{3}-\frac{2p}{N}+O(pN^{-2})\right]u^2\\
&+\left[
\frac{28p}{45}+\frac{4p(p-1)}9
-\frac1N\left(\frac{88p}{15}+\frac{8p(p-1)}3\right)
+O(p^2N^{-2})\right]u^4
+O_{N,p}(u^6).
\end{aligned}
\tag{12}
$$

Thus a nonzero $p^2/N$ correction appears already at fourth order. The fourth-order coefficient of the logarithm has correction $-[\frac43p^2+\frac{16}{5}p]/N$. A fixed-$p$ error denoted merely $O(N^{-1})$ cannot be inserted unchanged at $p\asymp N/\log N$.

This coefficient observation is not a proof of breakdown of every resummed high-moment estimate. Its Taylor remainder is not uniform in $p$, and $p^2/N=o(N)$ at the stated target moment order. A successful estimate could retain such subleading exponential corrections. The calculation identifies a term that must be retained, rather than ruling out that possibility.

## Why this is not yet a kinetic gap

The annealed conjugation channel is not a time-homogeneous semigroup. For a fixed monomial $A$,

$$
\mathbb E\operatorname{Ad}_{U_t}(A)
=A-\frac{t^2}{2}\mathbb E\operatorname{ad}_{K_N}^2(A)+O(t^4).
$$

Consequently its composition at times $t,s$ differs from the channel at $t+s$ by $-ts\,\mathbb E\operatorname{ad}_{K_N}^2(A)$ at leading order. Even replacing physical time by $t^2$ does not produce a literal semigroup: for a bilinear the limiting moments are $\mu_2=32$, $\mu_4=3584$, whereas that replacement would require $\mu_4=3\mu_2^2=3072$.

This rules out those direct independent-increment substitutions starting at zero time. It does not exclude a separately justified coarse kinetic limit after an initial memory regime. The retarded two-time kernel in (9) keeps precisely the coherent memory discarded by those substitutions.

The current controlled result is therefore a pre-collision bound and a sharpened missing estimate. It shows that off-flavor influence remains small through a logarithmic physical interval, but it does not prove same-flavor factorization there, a finite-$N$ ladder closure, saturation after the ladder grows, or suppression of all coherent norm-edge states. In particular, no spectral gap for a collision process has been derived, and the original exact-eigenstate assertion remains open in this exploration.

