# Exact pair reduction of the Dunkl closure defect

Date: 2026-10-28. Status: the pair identity, source decomposition, and weighted defect identities below are proved; independent review pending. They retain the actual full multiplication map. The required Dunkl closure is not proved.

Use the convention of [gaudin-dunkl-intersection.md](gaudin-dunkl-intersection.md): $N=3p-1$, $p\ge2$, $c=1/(2p)$, $V=P_p(T_N)$, $W=(T_N)_{p-1}$, and $B=\star M_h$. The exact defect is

$$
\mathcal E_i
=c\sum_{j\ne i}\frac{(1-T_{ij})B(1+S_{ij})}{a_i-a_j},
\qquad
B\mathsf D_i^V k=-\mathcal E_i k\quad(k\in\mathcal K=\ker B).
\tag{1}
$$

The missing statement is $\mathcal E_i\mathcal K=0$. Stability of the scalar Specht syzygy module does not establish it. This note reduces each summand of (1) to a specified smaller projected-power multiplier and records the full correlated source condition.

## Antisymmetric pair projection

Fix $i\ne j$. Put

$$
T'=\mathbb C[z_\ell:\ell\ne i,j]/(z_\ell^2),
\qquad f'=\sum_{\ell\ne i,j}f_\ell,
\qquad
h'_{ij}=\pi_{p-1}^{T'}\left(\sum_{\ell\ne i,j}a_\ell z_\ell\right)^{p-1}.
$$

There are $N-2=3(p-1)$ remaining Boolean sites. The antisymmetric part of $P_p(T_N)$ is exactly

$$
(z_i-z_j)P_{p-1}(T').
$$

For an orthonormal basis $u_\alpha$ of $P_{p-1}(T')$, the vectors $(z_i-z_j)u_\alpha/\sqrt2$ are an orthonormal basis of this antisymmetric part. Apply the actual reproducing identity $h=p!\sum_\gamma s_\gamma(a)s_\gamma(z)$ to this subspace. Since the same pair difference appears in both evaluations, it gives

$$
\boxed{
\frac{(1-s_{ij})h(a,z)}{a_i-a_j}
=p(z_i-z_j)h'_{ij}(a,z).
}
\tag{2}
$$

This is a polynomial identity, including at $a_i=a_j$ after division of the numerator. The smaller coefficient is precisely the projected power on the remaining sites; no independent coefficient has been substituted for it.

For $k\in P_p(T_N)$ write $u_{ij}=k|_{z_i=z_j=0}$. Because $\star$ commutes with permutations and $(1+s_{ij})k$ is symmetric in the pair,

$$
(1-T_{ij})B(1+S_{ij})k
=\star\bigl(((1-s_{ij})h)(1+s_{ij})k\bigr).
$$

Multiplication by $z_i-z_j$ kills the terms of $(1+s_{ij})k$ containing $z_i+z_j$ or $z_iz_j$. Equations (1)--(2) and $2cp=1$ therefore prove

$$
\boxed{
\mathcal E_i k
=\star\sum_{j\ne i}(z_i-z_j)h'_{ij}u_{ij}.
}
\tag{3}
$$

Equation (3) is the actual closure defect, not only a representation-theoretic analogy.

## Exact three-step source and its complementary primitive part

The restriction $u_{ij}$ has a stronger constraint than being an arbitrary degree-$p$ vector. Define

$$
E_{ij}=\ker(f'^3:T'_p\longrightarrow T'_{p-3}),
\qquad
\iota_{ij}(u)
=u-\frac{z_i+z_j}{2}f'u+\frac{z_iz_j}{2}f'^2u.
\tag{4}
$$

Negative target degree is interpreted as zero. Direct application of $f=f'+f_i+f_j$ shows that $\iota_{ij}(u)$ is primitive exactly when $f'^3u=0$. Every primitive vector has a unique decomposition

$$
\boxed{
k=\iota_{ij}(u)+(z_i-z_j)v,
\qquad u\in E_{ij},\quad v\in P_{p-1}(T').
}
\tag{5}
$$

For completeness, write $k=k_{00}+z_i k_{10}+z_j k_{01}+z_iz_j k_{11}$. The primitive equations are

$$
f'k_{00}=-(k_{10}+k_{01}),\qquad
f'k_{10}=f'k_{01}=-k_{11},\qquad f'k_{11}=0.
$$

Hence $u=k_{00}$, $f'^3u=0$, $k_{11}=f'^2u/2$, and $v=(k_{10}-k_{01})/2$ is primitive. This proves both uniqueness and surjectivity of the restriction map $P_p(T_N)\to E_{ij}$.

Apply (5) to the actual $h$, and put $g_{ij}=h|_{z_i=z_j=0}$ and $\delta_{ij}=a_i-a_j$. Equation (2) identifies its complementary primitive component:

$$
\boxed{
h=\iota_{ij}(g_{ij})
+\frac p2\delta_{ij}(z_i-z_j)h'_{ij},
\qquad g_{ij}\in E_{ij}.
}
\tag{6}
$$

Thus the source is exactly the three-step primitive space paired with $P_{p-1}(T')$. This is the same Boolean source structure that occurs in the fused collision description, but the two components and the coefficient in (6) remain correlated by the original $h$.

## The four actual product equations

Suppress the pair index in $g,u,v,h',\delta$. Expanding (5)--(6) in the independent pair monomials $1,z_i+z_j,z_i-z_j,z_iz_j$ gives the following equivalence:

$$
\boxed{
hk=0\quad\Longleftrightarrow\quad
\begin{aligned}
gu&=0,\\
g f'u+(f'g)u&=0,\\
gv+\frac p2\delta h'u&=0,\\
g f'^2u+(f'^2g)u+(f'g)(f'u)-2p\delta h'v&=0.
\end{aligned}
}
\tag{7}
$$

All products in (7) are products in the remaining Boolean algebra $T'$. No derivation rule for $f'$ is used: (7) follows by multiplying the displayed pair decompositions. In particular, the antisymmetric product equation implies

$$
\delta h'_{ij}u_{ij}=-\frac2p g_{ij}v_{ij}
\qquad(k\in\mathcal K).
\tag{8}
$$

On the distinct-site locus, (3) can equivalently be written

$$
\mathcal E_i k
=-\frac2p\star\sum_{j\ne i}
\frac{(z_i-z_j)g_{ij}v_{ij}}{a_i-a_j}.
\tag{9}
$$

The original form (3) is polynomial; (8) supplies its divisibility when using (9). Neither (7) nor (8) says that $h'_{ij}u_{ij}$ vanishes term by term. Closure would require the coupled sum in (3), or equivalently (9), to vanish for every actual kernel section.

There is also a uniform obstruction to attempting injectivity on the isolated source $E_{ij}$. The subspace $L'P_{p-1}(T')$ lies in $E_{ij}$, and $L'$ is injective on $P_{p-1}(T')$. Its dimension exceeds the entire target of multiplication by $h'_{ij}$:

$$
\begin{aligned}
\dim P_{p-1}(T')-\dim T'_{2p-1}
&=\binom{3p-3}{p-1}-2\binom{3p-3}{p-2}\\
&=\frac1{p-1}\binom{3p-3}{p-2}>0.
\end{aligned}
\tag{10}
$$

Thus the smaller multiplication $h'_{ij}:E_{ij}\to T'_{2p-1}$ necessarily has a kernel, even on that indicated subspace. The full coupled equations (7), not unrestricted smaller-source injectivity, must be used.

## Two exact weighted cancellations

The pair terms in (1) change sign when the index $i$ is exchanged with $j$, so

$$
\sum_i\mathcal E_i=0.
\tag{11}
$$

A second cancellation follows from the homogeneous singular-polynomial equation. Let $\mathfrak T$ be the set of transpositions and put

$$
J_V=\sum_{s\in\mathfrak T}S_s,\qquad
J_W=\sum_{s\in\mathfrak T}T_s,
\qquad H=|\mathfrak T|=\binom N2.
$$

Summing $a_i\partial_{a_i}B$ in the singular coefficient equation yields

$$
pB=c\left(HB-\sum_{s\in\mathfrak T}T_sBS_s\right).
$$

The central transposition sum on $V=S^{(2p-1,p)}$ is $J_V=(H-2p^2)I$. Therefore

$$
\begin{aligned}
\sum_i a_i\mathcal E_i
&=c\sum_{s\in\mathfrak T}(1-T_s)B(1+S_s)\\
&=pB+c(BJ_V-J_WB)\\
&=c(HI-J_W)B.
\end{aligned}
$$

In particular,

$$
\boxed{
\sum_i\mathcal E_i k=0,
\qquad \sum_i a_i\mathcal E_i k=0
\quad(k\in\mathcal K).
}
\tag{12}
$$

These are two constraints on the full family of defects. They do not force each defect to vanish.

## A regular row-reduction limitation

Every entry of $B$ is homogeneous of coefficient degree $p$, while every entry of $\mathcal E_i$ has degree $p-1$. Consequently a global zeroth-order reduction

$$
\mathcal E_i=F_i(a)B
\tag{13}
$$

with polynomial target matrices $F_i(a)$ is impossible for a nonzero $\mathcal E_i$: the right side has no homogeneous component of degree $p-1$.

The defect family is nonzero. On the target primitive block $P_j$, the operator $c(HI-J_W)$ in (12) is the scalar $j(3p-j)/(2p)$. The actual first primitive block $B_1$ is nonzero by [dunkl-module-bridge.md](dunkl-module-bridge.md), so $\sum_i a_i\mathcal E_i\ne0$. Thus a closure proof by row reduction would need parameter denominators, differential operators, or a derived identity that uses the full source relations. Degree alone excludes only the regular polynomial form (13); it does not exclude any of those stronger possibilities.

## Remaining closure statement

The exact all-degree target is now the vanishing of the coupled sum (3), subject to the four actual equations (7) for every pair and compatibility of their decompositions as restrictions of one global $k$. The source restriction is onto $\ker f'^3$, so replacing it by a primitive source loses genuine components. Conversely, treating the pair restrictions as independent loses the global compatibility that could still enforce the sum.

No resolution homotopy or nonconstant rational row reduction proving that cancellation has been obtained. The unique-proper-submodule argument of [gaudin-dunkl-intersection.md](gaudin-dunkl-intersection.md#why-closure-would-decide-every-degree) remains available if the cancellation is established. Full determinant nonvanishing and universal RC remain open.

No finite exterior instance, numerical rank, or parameter enumeration was used. This note does not edit the result record or commit the batch.
