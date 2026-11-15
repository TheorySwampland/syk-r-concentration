# Polynomial bounds for the actual body recoupling remainder

Date: 2026-11-15. Status: the explicit operator-norm bounds below follow from the exact vector ratios in [the universal subprincipal calculation](body-vector-subprincipal.md). The constants are intentionally coarse. They retain every body multiplicity and do not use finite physical instances.

The [entry](../ENTRY.md) was reread in full. All norms are taken in fixed compact invariant norms on the complete three body grades used by the compound. Let $b$ bound their angular spins and let

$$
B=b+1,\qquad M=\max_i\|x_i\|,
$$

where the maximum also includes both consecutive grade maps. Write $H=h(h+1)$, $t=T(T+1)$, $\tau=T+1/2$, and $R^2=4H+1-\tau^2$ as in the operator note. Suppose

$$
0<\delta\le1,\qquad
\delta\le t/H\le4-\delta,
\qquad
\boxed{\sqrt H\ge16B/\delta.}
\tag{1}
$$

The stable auxiliary coupling range is assumed; the eventual body-spin window supplies it in the application. In particular, for $H\ge1$,

$$
\sqrt{\delta H}\le\tau,R\le3\sqrt H.
\tag{2}
$$

## Explicit vector estimate

Use the complete actual graded vector formulas

$$
\begin{aligned}
\mathcal S&=S_0+S_1+E_S,
&S_0&=-\tau Z,
&S_1&=-\tfrac12L_zZ-\tfrac12C,\\
\mathcal D&=D_0+D_1+E_D,
&D_0&=RX,
&D_1&=-\frac R{4\tau}\{Z,L_x\}-\frac\tau{2R}\{X,L_z\},
\end{aligned}
\tag{3}
$$

where $C=\mathbf L\cdot x$ includes generator spin. Then

$$
\boxed{
\|E_S\|\le\frac{2MB^2\delta^{-1/2}}{\sqrt H},
\qquad
\|E_D\|\le\frac{1536MB^2\delta^{-3/2}}{\sqrt H}.}
\tag{4}
$$

Here is an explicit coefficient proof. For the $S$ off-diagonal angular transition, the exact scalar factor is $-\sqrt{A^2-v^2/4}$, where $A=\tau+k/2$ and $|v|\le B$. Its retained term is $-A$. Since (1) gives $\tau\ge4B$, rationalizing the difference bounds the scalar error by $B^2/\tau$. The spin-preserving component has zero error.

For a $D$ transition with $k'=k+1$, write its exact scalar factor multiplying the $X$ block as $UV$, with

$$
U=\sqrt{R^2-2\tau a-a^2},\qquad |a|\le B,
$$

$$
V=\sqrt{\frac{(1+pz)(1+qz)}{(1+rz)(1+sz)}},
\qquad z=\frac1{2\tau},\qquad |p|,|q|,|r|,|s|\le2B.
\tag{5}
$$

These are exactly the three rows of the vector-ratio table, with $a=k+1/2$. The first-order term of $V$ is

$$
v=\frac{p+q-r-s}{4\tau},\qquad |v|\le B/\tau.
$$

For the three possible angular transitions this is respectively $(2L-2k+1)/(4\tau)$, $-(2k+1)/(4\tau)$, and $-(2L+2k+1)/(4\tau)$.

Condition (1) implies

$$
\left|\frac{-2\tau a-a^2}{R^2}\right|
\le\frac{6B}{\delta\sqrt H}+\frac{B^2}{\delta H}<\frac12.
$$

Using $|\sqrt{1+w}-1-w/2|\le w^2$ for $|w|\le1/2$ therefore gives

$$
\left|U-R+\frac{\tau a}{R}\right|
\le\frac{B^2}{2R}+\frac{9\tau^2B^2}{R^3}
\le\frac{82B^2\delta^{-3/2}}{\sqrt H}.
\tag{6}
$$

To bound $V$, put $f(z)=V$ and $g(z)=\log f(z)$. Along the interval from zero to $z$, all four linear factors in (5) lie in $[3/4,5/4]$. Hence $f\le2$, $|g'|\le6B$, $|g''|\le15B^2$, and $|f''|\le102B^2$. Taylor's theorem gives

$$
|V-1-v|\le13B^2/\tau^2.
\tag{7}
$$

Also $|R-\tau a/R|\le2R$. Combining (6)–(7), including their mixed first-order product, bounds the error after retaining $R+Rv-\tau a/R$ by

$$
\begin{aligned}
&2\frac{82B^2\delta^{-3/2}}{\sqrt H}
+26\frac{RB^2}{\tau^2}+\frac{B^2}{R}\\
&\hspace{1cm}\le\frac{243B^2\delta^{-3/2}}{\sqrt H}
\le\frac{256B^2\delta^{-3/2}}{\sqrt H}.
\end{aligned}
\tag{8}
$$

The reversed auxiliary transition has the same bound by the reverse-grade adjoint identity used in the operator note.

The passage from scalar factors to operator norm does not incur a multiplicity-dimension loss. Decompose the vector map by its changes in angular labels $(\Delta L,\Delta k)$. For $D$ there are six patterns: $\Delta L\in\{-1,0,1\}$ and $\Delta k\in\{-1,1\}$. In each pattern, both the source and target angular label occur at most once. The retained operator is therefore a direct sum of matrices between the original multiplicity spaces. Every such block has norm at most $M$, because it is a block of $X$. Multiplying its scalar factor by an error bounded by (8) gives a norm at most $M$ times that bound. Summing six patterns proves the second estimate in (4). The two off-diagonal patterns for $S$ prove the first. This argument retains arbitrary multiplicities without estimating their dimensions.

## Compound estimate

The exact graded factorization is $K=\mathcal S\mathcal S-\mathcal D\mathcal D$, through the full middle body grade and the appropriate auxiliary exchange sector. The complete first correction is

$$
K_1=\frac\tau2\{Z^2+2X^2,L_z\}
+\frac{R^2}{2\tau}\{XZ,L_x\}
+\frac\tau2\{Z,C\}.
\tag{9}
$$

Since $\|C\|\le3bM$, direct multiplication gives

$$
\boxed{\|K_1\|\le27bM^2\delta^{-1/2}\sqrt H.}
\tag{10}
$$

Indeed the first and third terms together are bounded by $6\tau bM^2$, and the middle one by $(R^2/\tau)bM^2$.

Let $E_K=K-Hq_{t/H}-K_1$, where $q_u=uZ^2-(4-u)X^2$. Then

$$
\boxed{\|E_K\|\le22000M^2B^2\delta^{-3/2}.}
\tag{11}
$$

For clarity, this bound follows by summing all terms, not by suppressing a product error. The leading constant adjustment is bounded by $M^2$, since $\tau^2-t=1/4$ and $R^2-(4H-t)=3/4$. Further,

$$
\|S_1\|\le2bM,\qquad
\|D_1\|\le5bM\delta^{-1/2},
$$

and (1) makes both at most $M\sqrt H$. Thus $\|S_0+S_1\|,\|D_0+D_1\|\le4M\sqrt H$. The linear terms in $E_S,E_D$ have total norm at most

$$
12304M^2B^2\delta^{-3/2}.
$$

Their two quadratic terms are bounded by

$$
\frac{2359300M^2B^4\delta^{-3}}H
\le9216.1M^2B^2\delta^{-1}
\le9217M^2B^2\delta^{-3/2}.
$$

The squares of $S_1,D_1$ contribute at most $29M^2B^2\delta^{-1}$, and the leading constant adjustment at most $M^2B^2\delta^{-3/2}$. Their sum is less than the coefficient in (11). All products here mean the corresponding maps across consecutive actual grades; the same uniform bounds apply on each side.

## A polynomial specialization for the actual body

For the application put $m=s+c$ and $n=m+1\ge2$. Suppose the compact symplectic body norm gives $M\le\sqrt{m(m+1)}/2\le n$, and use the coarse spin bound $b\le3n$, hence $B\le4n$. Take the supplied coherent window

$$
\delta=\frac1{4096n^4}.
$$

The sufficient threshold

$$
\boxed{h\ge2^{20}n^5}
\tag{12}
$$

implies (1). The following simple power-of-two estimates then hold uniformly for every actual block in that window:

$$
\boxed{
\begin{aligned}
\|E_S\|&\le2^{11}n^5H^{-1/2},\\
\|E_D\|&\le2^{33}n^9H^{-1/2},\\
\|K_1\|&\le2^{13}n^5\sqrt H,\\
\|K-Hq_{t/H}-K_1\|&\le2^{37}n^{10}.
\end{aligned}}
\tag{13}
$$

For the last estimate, $22000\cdot16\cdot4096^{3/2}<2^{37}$. The balanced-chain normalization and the subsequent Schur constants are separate finite-body estimates; they are not included in (13). The exact one-complement property of $K_1$ remains valid before and after these bounds, so estimating its norm does not discard repeated-cluster cancellation.
