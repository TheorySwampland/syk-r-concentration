# A polarization source map and its missing correction

Date: 2026-11-01. Status: the explicit source map, its injectivity in the crossed-root range, its exchange rule, and the obstruction below have complete algebraic derivations. The source map does not supply the actual critical lift. The antisymmetric-lift parity bridge remains open.

The [entry](../ENTRY.md) was read in full. This note concerns the complete depth-zero model and retains the actual first-factor operators. The calculation at formal label parameter $c=1$ is a symbolic obstruction to an all-$c$ ansatz, not a finite physical-parameter rank experiment.

## An actual source map

Write the auxiliary spinors as $A=(a,b)$ and $B=(r,s)$, the old body spinor as $E=(e,f)$, and the new one as $U=(u,v)$. Put

$$
n=2h,\qquad R=[AB]=as-br,\qquad p_A=[UA],\qquad p_B=[UB],
$$

$$
D_A=E\cdot\partial_A=e\partial_a+f\partial_b,
\qquad D_B=E\cdot\partial_B=e\partial_r+f\partial_s.
$$

For $1\le j\le c$, define the invariant differential map

$$
\boxed{
X_j(w)=R\,p_A^{j-1}p_B^{c-j}
D_A^jD_B^{c+1-j}w.}
\tag{1}
$$

The derivatives act before all displayed multiplications. Each map preserves the two auxiliary degrees $n,n$ and has body bidegree $(c+1,c-1)$. It therefore lands in the actual complete critical source

$$
U_h\otimes U_h\otimes
\operatorname{Sym}^{c+1}E\otimes\operatorname{Sym}^{c-1}U.
$$

No free body presentation or target projection is used.

Let $w_T=R^{n-T}a^Tr^T$ be the usual highest vector of total auxiliary spin $T$. The maps (1), restricted to $R_T$, are linearly independent whenever $T\ge c$ and $n\ge c$. Indeed their $U$-dependence consists of the independent binary monomials $p_A^{j-1}p_B^{c-j}$ over the fraction field of $A,B,E$. Every coefficient is nonzero: after taking the derivatives, specialize $E=A$ and use

$$
w_T(A+zE,B+tE)\big|_{E=A}
=(1+z)^nR^{n-T}a^T(r+ta)^T.
$$

The coefficient of $z^jt^{c+1-j}$ is nonzero because both falling factorials $n_{\underline j}$ and $T_{\underline{c+1-j}}$ are nonzero. This applies to every possible crossed-root spin, since the [compression bound](depth-zero-casimir-compression.md) gives $T\ge c+2$.

## The exact exchange rule

Let $\tau$ exchange the two actual auxiliary factors. Since $R$ changes sign,

$$
\tau X_j(w)=-X_{c+1-j}(\tau w).
$$

On $R_T\subset U_h\otimes U_h$, one has $\tau w=(-1)^T w$, because $n=2h$ is even. Hence

$$
\boxed{
\tau X_j(w)=-(-1)^T X_{c+1-j}(w).}
\tag{2}
$$

Thus a coefficient vector with reflection sign $\varepsilon$ produces a source tensor with exchange sign $-(-1)^T\varepsilon$. This is the desired sign rule on the explicit subspace (1). It does not identify that subspace with the actual product kernel.

## The bare map does not contain the actual lift

The missing identification cannot be supplied merely by matching the number of coordinates. Already at formal $c=1$, the sole map is

$$
X_1(w)=R D_A D_B w.
$$

At $U=(1,0)$, the actual first factors are

$$
\Omega_A=J_A\partial_e+F_A\partial_f,
\qquad
\Omega_B=J_B\partial_e+F_B\partial_f,
$$

where $J_A=(a\partial_a-b\partial_b)/2$, $F_A=b\partial_a$, and similarly for $B$. Expanding the body derivatives gives

$$
\begin{aligned}
\Omega_A\Omega_BX_1(w)={}&
2J_AJ_B\bigl(R\partial_a\partial_rw\bigr)\\
&+(J_AF_B+F_AJ_B)
\bigl(R(\partial_a\partial_s+\partial_b\partial_r)w\bigr)\\
&+2F_AF_B\bigl(R\partial_b\partial_sw\bigr).
\end{aligned}
\tag{3}
$$

Evaluate (3) on $w_T$ at $A=(1,0)$ and $B=(1,1)$. Terms with a left factor $F_A$ vanish. Writing $k=n-T$, the two remaining contributions are

$$
\frac{n^2T}{2}(2T-n-2),
\qquad
\frac{nT}{2}k(k-1).
$$

Consequently the exact evaluation is

$$
\boxed{
\left.\Omega_A\Omega_BX_1(w_T)\right|_{A=(1,0),\,B=(1,1),\,U=(1,0)}
=\frac{nT}{2}\,[T(T+1)-3n].}
\tag{4}
$$

The result has body degree zero, so the old spinor no longer appears. At a crossed root for $c=1$,

$$
T(T+1)=2h(h+1)+2=\frac{n(n+2)}2+2.
$$

Formula (4) becomes

$$
\boxed{\frac{nT(n-2)^2}{4},}
\tag{5}
$$

which is nonzero for $n>2$ and $T>0$. Thus the unique bare source coordinate does not give the actual product-kernel lift at such a root.

This rules out an uncorrected identity asserting that the restriction of the actual compound to (1) is the compression matrix $tI-J_c$, or that its reflection eigenvector is already the actual source lift. The exact exchange rule (2) remains useful if an actual correction or Schur reduction can be constructed while preserving it. The [full inverse and moving-kernel correction](depth-zero-crossed-normal.md) are still required; neither the source-map injectivity nor the simple crossed determinant supplies them.
