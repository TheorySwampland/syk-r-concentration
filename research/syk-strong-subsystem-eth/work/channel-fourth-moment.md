# Uniform fourth energy-transfer moment

Status: a uniform fourth-moment upper bound is proved below for the cubic covariance channel, including every coherent vector in a resonant bath-energy window. The proof uses the supplied Jacobian theorem and a degree-specific Clifford Euler identity. It does not prove convergence to the scalar fourth moment $7680$ of the limiting three-root Liouvillian law, and it does not establish strong subsystem ETH. Independent review has not been performed.

## Statement

Let $L$ be even, let $G$ be variance-one quartic SYK on $L$ Majoranas, and define

$$
\Sigma_3(A)=\binom L3^{-1}\sum_{|T|=3}\Gamma_TA\Gamma_T,
\qquad \Gamma_{abc}=i\eta_a\eta_b\eta_c.
$$

There are absolute constants $c_2,c_4<\infty$ such that, on an event of probability at least $1-2e^{-L}$, the operator inequalities

$$
\mathcal K_{2,3}:=\binom L3^{-1}\sum_T
[G,\Gamma_T]^\dagger[G,\Gamma_T]
\le\frac{c_2}{L}I,
$$

$$
\boxed{\quad
\mathcal K_{4,3}:=\binom L3^{-1}\sum_T
(\operatorname{ad}_G^2\Gamma_T)^\dagger
(\operatorname{ad}_G^2\Gamma_T)
\le\frac{c_4}{L^2}I
\quad}
$$

hold on the full bath Hilbert space. The constants are not optimized.

For every real $E$ and every $w\ge0$, set

$$
P_{E,w}=\mathbf1_{[E-w/\sqrt L,E+w/\sqrt L]}(G).
$$

On the same event, simultaneously for all $E,w$,

$$
\boxed{\quad
P_{E,w}\Sigma_3((G-E)^4)P_{E,w}
\le\frac{3(w^4+4c_2w^2+c_4)}{L^2}P_{E,w}.
\quad}
$$

In particular, if $G\psi=E\psi$, then

$$
\langle\psi,\Sigma_3((G-E)^4)\psi\rangle
\le\frac{c_4}{L^2}.
$$

These are operator inequalities, rather than normalized trace estimates. They remain valid in either parity sector; the cubic channel maps between the two sectors.

## Supplied input

The supplied [Cai–Zhan–Zlokapa source](../input/arxiv-2610.05953v1/source/main.tex), Corollary `cor:jacobian_high_probability` and its proof at lines 1142–1189, give on one event of probability at least $1-2e^{-L}$

$$
\|F_m\|\le(133J)^m,
\qquad
(F_m)_{ij}=\frac{(-1)^m}{2m!}
\{\eta_j,\operatorname{ad}_G^m\eta_i\}.
$$

The norm is the operator norm of the $L\times L$ matrix of spin-operator blocks. To match coefficient variance $\binom L4^{-1}$, put

$$
J=J_L:=\sqrt{\frac{L^3}{6\binom L4}},
\qquad
\kappa_L=133J_L=O(L^{-1/2}).
$$

Only $m=1,2$ is used below. In particular, the proof does not infer a decay or a long-time estimate from the Jacobian theorem.

## Clifford Euler reconstruction

For an odd operator $Z$, its Clifford derivative is

$$
\partial_jZ=\frac12\{\eta_j,Z\}.
$$

If $Z_s$ is homogeneous of odd Clifford degree $s$, then

$$
Z_s=\frac1s\sum_j(\partial_jZ_s)\eta_j.
$$

For a monomial, the derivative is zero unless $j$ belongs to its support. Otherwise it removes $\eta_j$ with the appropriate sign, and right multiplication by $\eta_j$ reconstructs the monomial. Summing counts its $s$ indices. The derivative has even degree and excludes $j$, so it commutes with $\eta_j$; there is no ordering ambiguity in this identity.

Define the operator columns

$$
Y_i=\operatorname{ad}_G\eta_i,
\qquad X_i=\operatorname{ad}_G^2\eta_i.
$$

The first commutator $Y_i$ has degree three only. Therefore, with $D^{(1)}_{ij}=\partial_jY_i=-(F_1)_{ij}$,

$$
Y_{\mathrm{col}}=\frac13D^{(1)}\eta_{\mathrm{col}}.
$$

The Majorana column $\eta_{\mathrm{col}}:\psi\mapsto(\eta_j\psi)_j$ has norm $\sqrt L$. Thus

$$
\boxed{\quad
S_Y:=\sum_iY_i^\dagger Y_i
\le\frac L9\|F_1\|^2I
\le\frac L9\kappa_L^2I.
\quad}
$$

The second commutator $X_i$ has degrees one and five only: commuting a quartic with an odd cubic requires support intersection one or three, giving precisely those degrees. Consequently

$$
D^{(2)}_{ij}:=\partial_jX_i=2(F_2)_{ij}
$$

has only degrees zero and four. Let $D_0$ be its degree-zero part, and $D_4=D^{(2)}-D_0$. The map taking the normalized spin trace in each block is a unital completely positive conditional expectation, so

$$
\|D_0\|\le\|D^{(2)}\|.
$$

Euler reconstruction on the two degrees gives

$$
X_{\mathrm{col}}
=\left(D_0+\frac15D_4\right)\eta_{\mathrm{col}}
=\left(\frac15D^{(2)}+\frac45D_0\right)\eta_{\mathrm{col}}.
$$

The matrix in parentheses has norm at most $\|D^{(2)}\|$. Therefore

$$
\boxed{\quad
S_X:=\sum_iX_i^\dagger X_i
\le L\|D^{(2)}\|^2I
=4L\|F_2\|^2I
\le4L\kappa_L^4I.
\quad}
$$

This is the required additional gradient-to-function argument. It retains a factor $L$ for the entire operator column, while the degree-two Jacobian contributes $L^{-2}$. It does not assert an arbitrary-degree operator-norm Euler estimate without such a loss.

In the notation $d_i=\frac12[\eta_i,G]$, one also obtains

$$
\sum_i[G,d_i]^\dagger[G,d_i]
=\frac14S_X\le L\kappa_L^4I=O(L^{-1})I.
$$

This controls the positive second-commutator covariance that appears in the exact fourth-transfer algebra.

## Product rule for the cubic observable

Write $\delta=\operatorname{ad}_G$. For an ordered triple of distinct indices,

$$
\begin{aligned}
\delta^2(\eta_a\eta_b\eta_c)
={}&X_a\eta_b\eta_c+\eta_aX_b\eta_c+\eta_a\eta_bX_c\\
&+2Y_aY_b\eta_c+2Y_a\eta_bY_c+2\eta_aY_bY_c.
\end{aligned}
$$

The scalar phase in $\Gamma_{abc}$ does not affect squared norms. Use

$$
\left(\sum_{j=1}^6Z_j\right)^\dagger
\left(\sum_{j=1}^6Z_j\right)
\le6\sum_{j=1}^6Z_j^\dagger Z_j.
$$

Let $A_X=4L\kappa_L^4$ and $A_Y=L\kappa_L^2/9$, so $S_X\le A_XI$ and $S_Y\le A_YI$. Summing each of the three $X$ terms over all ordered indices, allowing repeated indices for an upper bound, gives at most $L^2A_XI$ per term.

Each of the three $YY$ terms gives at most $LA_Y^2I$ before its coefficient $2$ is squared. For example,

$$
\begin{aligned}
\sum_{a,b,c}(Y_aY_b\eta_c)^\dagger(Y_aY_b\eta_c)
&=\sum_{b,c}\eta_cY_b^\dagger S_YY_b\eta_c\\
&\le A_Y\sum_c\eta_cS_Y\eta_c
\le LA_Y^2I.
\end{aligned}
$$

The middle placement $Y_a\eta_bY_c$ is controlled by first summing $a$, and the left placement $\eta_aY_bY_c$ by first summing $b$. Thus the ordering of the noncommuting factors does not require an entrywise bound.

There are $L(L-1)(L-2)$ ordered distinct triples. Every unordered triple has six representatives, differing only by a phase. Hence

$$
\mathcal K_{4,3}
\le
\frac{18L^2A_X+72LA_Y^2}{L(L-1)(L-2)}I
=O(L^{-2})I.
$$

Similarly,

$$
\delta(\eta_a\eta_b\eta_c)
=Y_a\eta_b\eta_c+\eta_aY_b\eta_c+\eta_a\eta_bY_c,
$$

and the three-term Cauchy inequality gives

$$
\mathcal K_{2,3}
\le\frac{9L^2A_Y}{L(L-1)(L-2)}I
=O(L^{-1})I.
$$

Both bounds hold on the same source event and have constants independent of the Hilbert-space dimension.

## Coherent spectral-window bound

Put $D_E=G-E$ and $P=P_{E,w}$. The exact intertwining identity is

$$
D_E^2\Gamma_TP
=\Gamma_TD_E^2P+2(\delta\Gamma_T)D_EP
+(\delta^2\Gamma_T)P.
$$

Taking the squared norm of this three-term operator sum, averaging over $T$, and using $\|D_EP\|\le w/\sqrt L$ gives

$$
\begin{aligned}
P\Sigma_3(D_E^4)P
&\le3\left(PD_E^4P
+4PD_E\mathcal K_{2,3}D_EP
+P\mathcal K_{4,3}P\right)\\
&\le\frac{3(w^4+4c_2w^2+c_4)}{L^2}P.
\end{aligned}
$$

No eigenbasis or net is used, so the inequality is simultaneous over all coherent vectors in the window and all centers $E$. At an exact eigenvalue the first two terms vanish, giving the sharper $c_4/L^2$ upper bound stated initially.

## Relation to the exact fourth moment

The scalar limiting Liouvillian measure for a cubic root is $\mu^{*3}$, whose second and fourth moments are $48$ and $7680$. The proof here establishes only a finite dimension-independent fourth-moment upper bound. It does not show that the fourth moment converges uniformly over central eigenstates to $7680$.

The exact degree decomposition and number-operator identities in [channel-fourth-algebra.md](channel-fourth-algebra.md) identify the additional polynomial terms that such a uniform limit would require. The present bound is already sufficient for a uniform Paley–Zygmund lower bound on nonzero energy-transfer weight once combined with the central second-moment estimate from [quartic-square-channel.md](quartic-square-channel.md). The resulting high-rank channel consequence is developed in [operator-channel-route.md](operator-channel-route.md).

These steps control the averaged cubic conjugation channel. They do not by themselves prove invertibility of a realized complex cubic coupling on the same window, or balance of the two components of every full cavity eigenvector.
