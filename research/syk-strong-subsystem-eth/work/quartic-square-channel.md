# Quartic square and a uniform cubic-channel moment

Status: a physical operator-norm estimate for the degree-four component of a quartic SYK square is proved here. It yields a second energy-transfer moment uniformly over every central eigenstate and every coherent vector in a resonant bath window. The arguments have not received independent review. They do not by themselves prove a smallest-singular-value bound or strong subsystem ETH.

## Setup

Let $L$ be even and sufficiently large, let $M=\binom L4$, and set

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad g_I\sim\mathcal N(0,1)
$$

independently, with Hermitian quartic involutions $\Gamma_I$. Use the full Clifford grading and normalized trace. Define

$$
Q=\tau(G^2)=M^{-1}\sum_Ig_I^2,
\qquad R=P_4(G^2).
$$

Two quartics anticommute when their intersection has odd size. The odd-intersection contributions therefore cancel in the square, giving the exact decomposition

$$
G^2=QI+R+P_8(G^2).
\tag{1}
$$

The physical operator norms below are on the full spin space. Restriction to either bath parity sector preserves every operator inequality.

## Operator-norm theorem

There is an absolute constant $C$ such that

$$
\boxed{
\left(\mathbb E\|R\|_{\mathrm{op}}^{2p}\right)^{1/(2p)}
\le \frac C{\sqrt L},
\qquad 1\le p\le L.
}
\tag{2}
$$

In particular $\mathbb E\|R\|_{\mathrm{op}}^2=O(L^{-1})$. Increasing the fixed constant gives

$$
\Pr(\|R\|_{\mathrm{op}}>C'/\sqrt L)\le e^{-cL}.
\tag{3}
$$

This improves a normalized Hilbert–Schmidt estimate into a bound valid for every state, including disorder-dependent coherent states.

### Exact derivative variance

Let $G'$ be an independent copy. Gaussian rotation and homogeneity give

$$
R(G)-R(G')\ \overset d=\ Y:=P_4(GG'+G'G).
$$

Since $\mathbb ER(G')=0$, convexity of the $2p$th power of the norm gives
$\mathbb E\|R\|^{2p}\le\mathbb E\|Y\|^{2p}$.

Conditional on $G$, the matrix $Y$ is a Hermitian Gaussian series whose coefficient at $g'_I$ is

$$
D_I=\frac{\partial R}{\partial g_I}
=\frac2M\sum_{\substack{|J|=4\\|I\cap J|=2}}g_J\Gamma_I\Gamma_J.
$$

Its conditional variance is $V(G)=\sum_ID_I^2$. The count of quartets $I$ with $|I\cap J|=|I\cap K|=2$ depends only on $r=|J\cap K|$. The even cases needed after summing $J,K$ are

$$
b_0=36,\qquad
b_2=1+8(L-6)+\binom{L-6}{2},\qquad
b_4=6\binom{L-4}{2}.
$$

For $r=0$, take two indices from each disjoint quartet. For $r=2$, choose zero, one, or two indices from the common pair; the corresponding counts are $1$, $8(L-6)$, and $\binom{L-6}{2}$. The case $r=4$ is immediate.

Put $\alpha_r=b_r/M$. Since $\Gamma_I$ commutes with both $\Gamma_J$ and $\Gamma_K$ in this sum, the exact operator identity is

$$
\begin{aligned}
V(G)
&=4\bigl[\alpha_0P_8(G^2)+\alpha_2R+\alpha_4QI\bigr]\\
&=\boxed{\,4\bigl[\alpha_0G^2+(\alpha_2-\alpha_0)R
+(\alpha_4-\alpha_0)QI\bigr].\,}
\end{aligned}
\tag{4}
$$

The odd-intersection $J,K$ terms cancel in pairs. No independence of the coefficients of $R$ is asserted or needed.

For large $L$,

$$
\alpha_0=O(L^{-4}),\qquad
\alpha_2=O(L^{-2}),\qquad
\alpha_4=O(L^{-2}),
$$

and therefore

$$
\|V(G)\|
\le\frac C{L^2}\left(Q+\|R\|+\frac{\|G\|^2}{L^2}\right).
\tag{5}
$$

As a finite combinatorial diagnostic, direct support enumeration at $L=8,10,12,16$ gave $(b_0,b_2,b_4)=(36,18,36),(36,39,90),(36,64,168),(36,126,396)$, respectively, agreeing with the counts above. The support argument establishes the identity for general $L$.

### Gaussian bootstrap

For a $d$-dimensional Hermitian Gaussian matrix series $Y$ with variance $V$, the standard Gaussian matrix tail gives

$$
\bigl(\mathbb E\|Y\|^{2p}\bigr)^{1/(2p)}
\le C\sqrt{\log(2d)+p}\,\|V\|^{1/2}.
\tag{6}
$$

This is the same Gaussian series inequality used in the [cubic norm proof](cubic-coupling.md); the moment form follows by integrating its tail. Here $d=2^{L/2}$, so $\log(2d)=O(L)$. Applying (6) conditionally and then (5), with
$x_p=(\mathbb E\|R\|^{2p})^{1/(2p)}$, gives

$$
x_p^2\le
\frac{C(L+p)}{L^2}
\left(\|Q\|_{L^p}+\|R\|_{L^p}
+\frac{\|G\|_{L^{2p}(\mathrm{op})}^2}{L^2}\right).
\tag{7}
$$

For $p\le L$, the chi-square formula gives $\|Q\|_{L^p}\le C$. The same Gaussian series bound, now using $\sum_I(\Gamma_I/\sqrt M)^2=I$, gives
$\|G\|_{L^{2p}(\mathrm{op})}^2\le C(L+p)$.
Also $\|R\|_{L^p}\le x_p$. Thus

$$
x_p^2\le\frac C L(1+x_p).
$$

Solving this quadratic inequality proves (2). Taking $p=\lfloor L\rfloor$ in Markov's inequality proves (3).

The same event may be intersected with
$\|G\|\le C\sqrt L$ and $|Q-1|\le C L^{-3/2}$, with total failure $Ce^{-cL}$, by the Gaussian matrix tail and chi-square concentration.

## Exact first derivative current

A useful consequence of the square decomposition is

$$
\boxed{
\sum_{j=1}^L[G,\eta_j]^\dagger[G,\eta_j]
=16QI+8R.
}
\tag{8}
$$

Indeed the single-Majorana conjugation channel has multiplier $1-2s/L$ on even degree $s$. Expanding the left side and using (1) cancels its degree-eight part exactly. Equation (2) therefore controls the full operator-valued first-derivative current uniformly. This is a bound on the sum, rather than an assumption that its cubic summands are independent.

## Exact cubic channel formula

Let

$$
\Sigma_3(X)=\binom L3^{-1}\sum_{|T|=3}\Gamma_TX\Gamma_T,
\qquad \Gamma_T=i\eta_T.
$$

For even Clifford degree $s$, its multiplier is

$$
\lambda_s=
\frac{(L-2s)^3-(3L-2)(L-2s)}{L(L-1)(L-2)}.
$$

In particular,
$\lambda_4=1-24/L+O(L^{-2})$ and
$\lambda_8=1-48/L+O(L^{-2})$.
Equation (1) gives the exact identity

$$
\boxed{
\Sigma_3((G-E)^2)
=\lambda_8G^2-2E\lambda_4G+E^2I
+(\lambda_4-\lambda_8)R+(1-\lambda_8)QI.
}
\tag{9}
$$

This formula is operator valued. No trace average over source eigenstates is involved.

## Uniform second moment in a resonant window

Fix constants $E_0,w_0<\infty$ and set

$$
P_{E,w}=\mathbf1_{[E-w/\sqrt L,E+w/\sqrt L]}(G).
$$

There is a constant $C_{E_0,w_0}$ such that, with probability at least $1-Ce^{-cL}$, simultaneously for all $|E|\le E_0$ and $0\le w\le w_0$,

$$
\boxed{
\left\|P_{E,w}
\left[L\Sigma_3((G-E)^2)-L(G-E)^2-48I\right]
P_{E,w}\right\|
\le\frac{C_{E_0,w_0}}{\sqrt L}.
}
\tag{10}
$$

No energy grid is needed. To prove it, put $Z=G-E$ and rewrite (9) as

$$
\begin{aligned}
\Sigma_3(Z^2)
={}&\lambda_8Z^2+2E(\lambda_8-\lambda_4)Z\\
&+(1-2\lambda_4+\lambda_8)E^2I
+(1-\lambda_8)QI+(\lambda_4-\lambda_8)R.
\end{aligned}
$$

On $\operatorname{Ran}P_{E,w}$, $\|Z\|\le w/\sqrt L$. Also
$1-2\lambda_4+\lambda_8=O(L^{-2})$.
The terms involving $Z^2$, $E^2$, and the multiplier expansions contribute $O_{E_0,w_0}(L^{-1})$ after multiplication by $L$; the linear $Z$ term and the $R$ term contribute $O_{E_0,w_0}(L^{-1/2})$. The stated event controls $Q-1$ and $\|R\|$, proving (10).

In particular, every normalized eigenvector of $G$ with $|E|\le E_0$, including every vector in a relevant eigenspace, satisfies

$$
\boxed{
\frac L{\binom L3}\sum_{|T|=3}
\|(G-E)\Gamma_T\psi\|^2=48+O(L^{-1/2})
}
\tag{11}
$$

uniformly on that event. This is a uniform statement about the channel-averaged spectral response of each eigenstate. It is different from the original local diagonal expectation.

## A global lower bound

The same calculation has a useful consequence without a source-window restriction. Completing the square in (9) gives, for large $L$,

$$
\begin{aligned}
\Sigma_3((G-E)^2)
={}&\lambda_8\left(G-\frac{\lambda_4}{\lambda_8}E\right)^2\\
&+(1-\lambda_8)QI+(\lambda_4-\lambda_8)R
+\left(1-\frac{\lambda_4^2}{\lambda_8}\right)E^2I.
\end{aligned}
$$

Since $\lambda_8>0$ and $1-\lambda_4^2/\lambda_8=O(L^{-2})$, the same high-probability event implies, uniformly for bounded $E$,

$$
\boxed{
\Sigma_3((G-E)^2)
\ge\left(\frac{48}{L}-\frac{C_{E_0}}{L^{3/2}}\right)I.
}
\tag{12}
$$

A uniform fourth-moment upper bound would turn the positive second moment into a quantitative channel escape probability. The [fourth-moment calculation](channel-fourth-moment.md) and [operator-channel consequence](operator-channel-route.md) develop that next step. The present square estimate alone does not exclude a small amount of transition weight at large energy separation, and cannot be used as an anti-concentration theorem without that additional input.

For the physical cavity bath $H_0=\sqrt{a_0}G$, with $a_0=\binom{N-2}{4}/\binom N4$, the transfer variance carries the factor $a_0$. Since $a_0\to1$ and $L=N-2$, the limiting constants stated here agree with the cavity normalization.
