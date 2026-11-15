# Imaginary time cavity localization and weighted resolvent approximation

Status: complete proposed derivation, awaiting independent review. The supplied Jacobian estimate implies a bounded imaginary-time cocycle between the actual full Hamiltonian and its one-mode diagonal pinching. This gives coherent exponential energy-transfer tails in both directions and a uniform physical exponential moment for every actual diagonal-bath eigenstate. An explicit weighted polynomial then extends cubic-outlier avoidance for full resolvent vectors below the resonant scale: at bounded physical detuning it suffices that $\eta\sqrt L\log L\to\infty$. Exact-eigenstate outlier weight and strong subsystem ETH remain unresolved.

The subsequent [spin-window construction](spin-window-outlier-obstruction.md) shows that the coherent window condition at the end cannot follow from independent spin invariance, matching coefficient covariance, small outlier rank, and single-state dressing avoidance alone. Its correlated quartic clock violates the physical Jacobian bound exponentially, leaving that stronger iid input available to exclude the mechanism.

The later [actual iid window lower bound](outlier-window-lower-bound.md) goes further: the physical Jacobian controls intensity-energy commutators and makes a persisting deeper outlier generate almost fully outlying central windows at widths $r/\sqrt L$ with $r\to\infty$. Thus the broad-window avoidance condition below would force operator-level disappearance of deeper outliers. Their existence probability is unknown; the exact-state and resolvent results in this note remain at their stated quantifiers.

The [entry](../ENTRY.md) was reread in full. The new step uses the Hermitian mixed-CAR similarity in [Cai–Zhan–Zlokapa, equation `eq:sim` and Corollary `cor:jacobian_high_probability`](../input/arxiv-2610.05953v1/source/main.tex), together with the retained [dressing theorem](cubic-outlier-dressing.md). It avoids the dimension loss in reconstructing a single imaginary-time Majorana from a whole operator column. No numerical calculation is needed.

## Physical normalization and local pinching

Let $N=8k+2$, $L=N-2$, and set

$$
K=\sqrt L\,H_N,\qquad A=Z_1=-i\gamma_1\gamma_2,
\qquad K_0=\frac{K+AKA}{2},\qquad V=K-K_0.
\tag{1}
$$

Thus $K_0$ is exactly the physical diagonal cavity operator $\sqrt L\operatorname{diag}((H_0+K_{\mathrm b})_+,(H_0-K_{\mathrm b})_-)$; $K_{\mathrm b}$ here denotes the quadratic bath term, to distinguish it from the full physical Hamiltonian $K$. The perturbation $V$ is the physical off-diagonal cubic coupling. We first work on the full fermionic Hilbert space and then restrict these even operators to positive parity.

In the supplied source convention with coefficient variance $6J^2/N^3$, the physical Hamiltonian has

$$
J_N^2=\frac{LN^3}{6\binom N4}
=\frac{4N^2}{(N-1)(N-3)}\le9\qquad(N\ge10).
\tag{2}
$$

Fix $J_*=3$ and $s_0=(532J_*)^{-1}$. On one event of probability at least $1-2e^{-N}$, the supplied Jacobian theorem gives

$$
\|D\gamma(t)-I\|
\le\frac{133J_N|t|}{1-133J_N|t|},
\qquad
\gamma_i(t)=e^{-tK}\gamma_ie^{tK}.
\tag{3}
$$

All bounds below use this same event.

## A bounded imaginary time strip

For real $s$, the diagonal mixed anticommutator satisfies the exact similarity identity

$$
M_i(s):=\frac12\{\gamma_i(s),\gamma_i(s)^\dagger\}
=e^{sK}(D\gamma)_{ii}(2s)e^{-sK}.
\tag{4}
$$

The left side is Hermitian and positive. For $|s|\le s_0$, (3) implies $\|(D\gamma)_{ii}(2s)-I\|\le1$. Its eigenvalues, and hence those of $M_i(s)$, lie within distance one of $1$. Therefore

$$
0\le M_i(s)\le2I,
\qquad \gamma_i(s)^\dagger\gamma_i(s)\le4I,
\qquad \|\gamma_i(s)\|\le2.
\tag{5}
$$

This argument uses Hermiticity after similarity; it does not bound the norm of the similarity transformation itself. For complex $s=x+iy$, real-time unitary conjugation gives $\|\gamma_i(x+iy)\|=\|\gamma_i(x)\|$. Hence (5) holds throughout the vertical strip $|\operatorname{Re}s|\le s_0$.

Consequently

$$
A(s):=e^{-sK}Ae^{sK}=-i\gamma_1(s)\gamma_2(s),
\qquad \|A(s)\|\le4
$$

throughout that strip. Banach-valued Cauchy differentiation on a circle of radius $s_0/2$ gives

$$
\|A'(s)\|\le8/s_0\qquad
(|\operatorname{Re}s|\le s_0/2).
\tag{6}
$$

Since $A(s)^2=I$ and $A'(s)=[A(s),K]$,

$$
V(s):=e^{-sK}Ve^{sK}
=\frac{K-A(s)KA(s)}2
=\frac12A(s)A'(s).
$$

Thus the actual evolved cavity interaction obeys the dimension-independent bound

$$
\boxed{\|V(s)\|\le B:=16/s_0\qquad(|\operatorname{Re}s|\le s_0/2).}
\tag{7}
$$

The constants are deliberately unoptimized. No independent draw of an evolved coupling is introduced.

## Bounded relative cocycle

For real $t$, put $F(t)=e^{tK}e^{-tK_0}$. Its derivative is

$$
F'(t)=e^{tK}Ve^{-tK_0}=V(-t)F(t),\qquad F(0)=I.
$$

Equation (7) and Grönwall yield

$$
\boxed{\|e^{tK}e^{-tK_0}\|\le e^{B|t|}\qquad(|t|\le s_0/2).}
\tag{8}
$$

Taking adjoints at $-t$ gives the same bound for $e^{tK_0}e^{-tK}$. Choose

$$
t_0=s_0/4,\qquad a=2t_0=s_0/2.
$$

Both cocycles have norm at most $e^4$ at $t=\pm t_0$.

## Coherent spectral localization

For every real center $e$ and $w,r\ge0$, define $P_0=\mathbf1_{|K_0-e|\le w}$. Exponential sandwiching gives

$$
\begin{aligned}
\|\mathbf1_{K>e+w+r}P_0\|
&\le\|\mathbf1_{K>e+w+r}e^{-t_0K}\|
\|F(t_0)\|\|e^{t_0K_0}P_0\|\\
&\le e^4e^{-t_0r}.
\end{aligned}
$$

The lower tail uses $-t_0$. Their orthogonal output ranges yield

$$
\boxed{
\|\mathbf1_{|K-e|>w+r}\mathbf1_{|K_0-e|\le w}\|
\le\sqrt2e^4e^{-t_0r}.
}
\tag{9}
$$

The reverse cocycle proves the same inequality with $K$ and $K_0$ interchanged. These bounds are simultaneous in every center and width, and apply to arbitrary coherent input vectors, including ones selected after observing all the disorder.

In particular, every exact full eigenspace with physical energy $e$ obeys

$$
\boxed{
\|\mathbf1_{|K_0-e|>r}\mathbf1_{\{e\}}(K)\|
\le\sqrt2e^4e^{-t_0r}.
}
\tag{10}
$$

In the original normalization the diagonal-bath window has half-width $r/\sqrt L$. This is a genuine operator-norm localization statement for full exact eigenstates, although that bath window still contains exponentially many levels.

## Uniform source exponential moment

Let $e_j$ be any normalized eigenvector of $K_0$, with energy $\lambda_j$, including either actual diagonal cavity block. Set $X_j=K-\lambda_j I$, and let $\mu_j$ be its scalar spectral measure in $e_j$. Equation (8) gives

$$
\int e^{\pm ax}\,\mu_j(dx)
=\|e^{\pm t_0K}e^{\mp t_0K_0}e_j\|^2\le e^8.
$$

Since $e^{a|x|}\le e^{ax}+e^{-ax}$,

$$
\boxed{
\sup_j\int e^{a|x|}\,\mu_j(dx)\le M:=2e^8.
}
\tag{11}
$$

No union bound over the seed index is needed. The exponential-moment statement remains valid for every vector in a degenerate $K_0$ eigenspace. For the block-supported bath seeds used below, one also has $\int x\,d\mu_j=0$, because $V$ is off diagonal between the two bath blocks. In particular

$$
\int x^2\,d\mu_j\le S_2:=2M/a^2.
\tag{12}
$$

This is the required full coupled source measure. The earlier positive channel tail, which averages cubic conjugations against an independent bath, is not substituted for it.

## Explicit weighted polynomial

Fix $0<b<a/\pi$, a physical detuning $u\in\mathbb R$, and $0<\epsilon\le1$. For an integer $m\ge1$, put $z=u+i\epsilon$ and define

$$
q_m(x;z)=\frac{\displaystyle\prod_{k=1}^m\left(1-\frac{ib(x-u)}k\right)}
{\displaystyle\prod_{k=1}^m\left(1+\frac{b\epsilon}k\right)},
\qquad p_{m-1}(x;z)=\frac{1-q_m(x;z)}{x-z}.
\tag{13}
$$

Here $q_m(z;z)=1$, so $p_{m-1}$ is a polynomial of degree at most $m-1$. This construction permits controlled exponential growth outside a central interval instead of ignoring that growth.

For real $y$, monotonicity of $t\mapsto\log(1+b^2y^2/t^2)$ gives

$$
\log\prod_{k=1}^m\left(1+\frac{b^2y^2}{k^2}\right)
\le\int_0^\infty\log\left(1+\frac{b^2y^2}{t^2}\right)dt
=\pi b|y|.
$$

The integral follows by differentiation in $b|y|$ and its value at zero. On the other hand, $\log(1+t)\ge t-t^2/2$ for $t\ge0$ gives

$$
\prod_{k=1}^m\left(1+\frac{b\epsilon}k\right)
\ge e^{-\pi^2b^2/12}(m+1)^{b\epsilon}.
$$

Consequently

$$
\boxed{
|q_m(x;z)|^2
\le C_b(m+1)^{-2b\epsilon}e^{\pi b|x-u|}
\quad(x\in\mathbb R).
}
\tag{14}
$$

For a seed measure satisfying (11), set $I_j(u,\epsilon)=\int[(x-u)^2+\epsilon^2]^{-1}\mu_j(dx)$. Jensen and (12) imply

$$
I_j(u,\epsilon)\ge\frac1{S_2+u^2+\epsilon^2}.
$$

Split the exponentially weighted integral into $|x-u|\le1$ and its complement. On the first set the exponential factor is at most $e^{\pi b}$; on the complement the reciprocal denominator is at most one. Hence, for every fixed $U<\infty$,

$$
\frac{\displaystyle\int\frac{e^{\pi b|x-u|}}{(x-u)^2+\epsilon^2}\,\mu_j(dx)}
{I_j(u,\epsilon)}
\le e^{\pi b}+Me^{\pi bU}(S_2+U^2+1)=:C_U,
\quad |u|\le U.
\tag{15}
$$

The constant is uniform down to arbitrarily small positive $\epsilon$. Combining (14)–(15) with the exact identity $(x-z)^{-1}-p_{m-1}(x;z)=q_m(x;z)(x-z)^{-1}$ proves the source-weighted relative approximation

$$
\boxed{
\frac{\|[(X_j-z)^{-1}-p_{m-1}(X_j;z)]e_j\|}
{\|(X_j-z)^{-1}e_j\|}
\le C_U'(m+1)^{-b\epsilon},
\quad |u|\le U,\quad0<\epsilon\le1.
}
\tag{16}
$$

Every polynomial tail is paid for by the proved exponential source moment. There is no truncation to a narrower spectral interval.

## Subresonant full resolvent avoidance

Let $\mathsf P$ be the coupling-invariant cubic outlier lift from [outlier-resolvent-resolution.md](outlier-resolvent-resolution.md), with fixed outlier threshold. Choose a dressing degree $s_L=\lfloor\alpha L\rfloor$ allowed by the earlier theorem and $m_L=\lfloor s_L/4\rfloor+1$. On its event, every degree-$m_L-1$ polynomial in $H_N$ applied to any embedded bath eigenstate has outlier norm at most $e^{-\gamma L}$ times its norm.

Let $E_j=\lambda_j/\sqrt L$ be the original-normalization bath seed energy. For an actual full resolvent parameter $E+i\eta$, put

$$
u=\sqrt L(E-E_j),\qquad \epsilon=\sqrt L\eta.
$$

Normalized resolvent vectors for $H_N$ and $X_j$ coincide up to a nonzero scalar. Applying (16) and the same relative-error triangle inequality used in the preceding resolvent note gives, with failure at most $Ce^{-cL}$,

$$
\boxed{
\sup_{j,\ |\sqrt L(E-E_j)|\le U}
\left\|\mathsf P\frac{(H_N-E-i\eta)^{-1}e_j}
{\|(H_N-E-i\eta)^{-1}e_j\|}\right\|^2
\le C_U''\left(e^{-c'L}+L^{-2b\eta\sqrt L}\right),
\qquad 0<\eta\sqrt L\le1.
}
\tag{17}
$$

The same event works simultaneously for every displayed value of $\eta$. The constant $C_U''$ depends on $U$ and the fixed choices $a,b,\alpha$, but not on $N$, $j$, $E$ or $\eta$. The seed index, spectral center and all coefficients of the approximating polynomial may be selected after the disorder. Both actual diagonal baths are included.

For clarity, (17) implies the following asymptotic consequences at bounded physical detuning:

* If $\eta_L\sqrt L\log L\to\infty$ and $\eta_L\sqrt L\le1$, the maximum normalized outlier weight tends to zero in probability.
* For every fixed $0<c<1$, the resolution $\eta_L=1/[\sqrt L(\log L)^c]$ has error at most $C_U\exp[-2b(\log L)^{1-c}]$ plus an exponentially small term.
* At $\eta_L=\log\log L/[\sqrt L\log L]$, the error is $O_U((\log L)^{-2b})$.
* At $\eta_L=A/[\sqrt L\log L]$, the bound is $C_Ue^{-2bA}+o(1)$. Choosing a sufficiently large fixed $A$ gives any prescribed fixed accuracy; this does not assert convergence to zero for one fixed $A$.

The global-center theorem above resonance in the previous note remains valid. The new subresonant conclusion restricts the center to bounded physical distance from the chosen bath seed energy. No uniform subresonant statement over all off-shell centers is claimed.

## Remaining exact-eigenstate condition

The coherent localization (10) also yields, for every exact full eigenspace,

$$
\|\mathsf P\mathbf1_{\{e\}}(K)\|
\le\|\mathsf P\mathbf1_{|K_0-e|\le r}\|
+\sqrt2e^4e^{-t_0r}.
\tag{18}
$$

This gives a sufficient geometric condition through a coherent diagonal-bath energy window. For $r$ growing slowly, that window still contains exponentially many bath eigenstates. The later actual iid lower bound shows that its uniform avoidance would additionally require deeper outliers to disappear in operator norm. The dressing theorem for one bath eigenstate does not control its entire span, and exact-state outlier control need not follow this stronger route.

Likewise, the product-polynomial bound ceases to force a vanishing error when $\eta\sqrt L\log L$ is bounded. It does not justify taking $\eta$ to microscopic spacings or extracting an exact full eigenvector from a pole. The new result is a genuine improvement below resonance and an actual full/bath norm-localization theorem, with these remaining coherent and microscopic limits retained.
