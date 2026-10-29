# Higher ordinary torsion bound

Date: 2026-10-28. Status: the following corollary extends the accepted chain operator to every positive Koszul homological degree. It concerns ordinary homology only. It does not remove a square-image restriction on higher primitives.

The extension was identified jointly with the rectangle branch. The chain identities from [koszul-bessel-termination.md](koszul-bessel-termination.md) are reused without rederiving or reviewing them. No finite parameter calculation is used.

## Statement

For $n\ge2$, let $K_n$ be the ordinary Koszul complex on

$$
b_r=\sum_{j+k=r}a_j a_k\quad(0\le r\le n)
$$

over $\mathbb C[a_0,\ldots,a_n]$. Give $a_j$ internal degree one and each exterior generator internal degree two. Then, for every $i\ge1$,

$$
\boxed{(0:_{H_i(K_n)}a_n^\infty)_D=0
\qquad(D\ge n-2i).}
\tag{1}
$$

In particular, source-origin torsion vanishes in the same range.

## Deduction from the accepted chain identities

Use the preceding complex $K^-$ on $b_0,\ldots,b_{n-1}$, put $U=H_i(K^-)$, $x=a_0$, $t=a_n$, and

$$
c=\sum_{j=1}^{n-1}a_j a_{n-j}.
$$

The accepted operator N preserves homological degree, lowers internal degree by one, commutes with x, and acts on every $U_d$ with

$$
[N,c]=2(n-1-2d)x.
\tag{2}
$$

One has $U_d=0$ for $d<2i+1$. Below degree $2i$ there are no i-chains. At degree $2i$, a chain has constant exterior coefficients. If it is a cycle, linear independence of the quadrics $b_r$ forces every exterior contraction of it to vanish, hence the chain is zero.

For $u\in U_d$ with $cu=0$, the accepted commutator therefore gives

$$
cN^r u=2r(2d-n+2-r)xN^{r-1}u.
\tag{3}
$$

Assume $d\ge n-2i-1$. If u is nonzero, also $d\ge2i+1$. Put $q=d-2i\ge1$. Then $N^q u=0$, and every coefficient in (3) for $1\le r\le q$ is nonzero: its second factor is at least

$$
2d-n+2-q=d-n+2i+2\ge1.
$$

The last identity in (3) consequently gives $xN^{q-1}u=0$. If $q=1$, this says $xu=0$. If $q\ge2$, define

$$
\beta_0=(2d-n+1)^{-1},\qquad
\beta_j=-\frac{\beta_{j-1}}
{(j+1)(2d-n+1-j)},
\qquad0\le j\le q-2,
$$

with the recursive formula used for $j\ge1$. The finite sum

$$
h(t)=\sum_{j=0}^{q-2}t^j\beta_jN^{j+1}u
$$

satisfies $(c+2xt)h(t)=2xu$ by (3) and the terminal equality. The case $q=1$ uses the zero correction.

The ordinary mapping cone gives

$$
0\longrightarrow U[t]/(c+2xt)U[t]
\longrightarrow H_i(K_n)
\longrightarrow(0:_{H_{i-1}(K^-)[t]}(c+2xt))(-2)
\longrightarrow0.
\tag{4}
$$

The last term is a submodule of a polynomial extension, so t is injective on it. In the first term every one-step t-annihilator of internal degree D is represented by $2xu$ with $cu=0$ and $u\in U_{D-1}$. When $D\ge n-2i$, the finite correction above makes that class zero. Any nonzero higher-power torsion class in this range would give a nonzero one-step annihilator in a still larger degree, which is impossible. This proves (1).

The proof applies to arbitrary ordinary higher cycles. It neither asserts that they are products of first homology nor puts their primitives into $\alpha_j(S_j)$. Those normalization conditions remain separate in the adjacent-square connecting problem.
