# Symplectic two-volume rank

## Statement

Let $q=2k+1\ge3$, put $s=k+1$, and let $W=U\oplus Z$ be a symplectic vector space over a field of characteristic zero, where $\dim U=2q$ and $\dim Z=2s=q+1$. Choose Darboux generators $a_i,b_i$, $1\le i\le q$, of $U$, and write

\[
\omega=\sum_{i=1}^q a_i b_i+\omega_Z,
\qquad L=\omega\wedge(-),
\qquad A=a_1\cdots a_q,
\quad B=b_1\cdots b_q,
\quad \eta=A+B.
\]

Exterior products are written without wedge symbols where unambiguous. Linear symplectic Lefschetz gives an isomorphism

\[
L^k:\Lambda^{q+1}W\longrightarrow\Lambda^{2q}W.
\]

Fix a nonzero top-degree functional on $W$. The symmetric bilinear form on $\Lambda^qW$

\[
S_\eta(\alpha,\beta)
=\int_W (L^k)^{-1}(\eta\alpha)\,\eta\beta
\]

has exact rank

\[
\boxed{\operatorname{rank}S_{A+B}
=2\binom{2q+1}{q}-4q-3.}
\tag{1}
\]

The symmetry follows by writing $\eta\alpha=L^kx$, $\eta\beta=L^ky$: both $x$ and $y$ have even degree $q+1$, so $\int xL^ky=\int yL^kx$.

This proves a uniform lower bound of (1) for the generic rank of $S_\eta$ with $\eta\in\Lambda^qW$. It does not prove maximal rank modulo the forced radical $L^kW+\mathbb C\eta$, and it supplies no new RC instance by itself. For example, the ranks for $q=3,5,7,9$ are respectively $55,901,12839,184717$.

## Torus reduction

Every exterior monomial containing at least one active $a_i$ and at least one active $b_j$ is killed by multiplication by $\eta$. After discarding this evident kernel, the domain consists of the pure $Z$ summand and the summands

\[
a_I\Lambda^{q-r}Z,
\qquad b_I\Lambda^{q-r}Z,
\qquad |I|=r,\quad 1\le r\le q.
\]

For $1\le r<q$, multiplication by $\eta$ sends these to $Ba_I\Lambda^{q-r}Z$ and $Ab_I\Lambda^{q-r}Z$. Under the full symplectic torus $a_i\mapsto t_i a_i$, $b_i\mapsto t_i^{-1}b_i$, these two images have opposite weights supported precisely on $I^c$. Since the inverse Lefschetz operator and the top pairing preserve this torus, a summand can pair only with the opposite summand bearing the identical subset $I$. Thus each such $I$ gives one block of the form

\[
\begin{pmatrix}0&T_r\\T_r^{\mathsf T}&0\end{pmatrix}.
\tag{2}
\]

The torus is being applied to the two images separately; no invariance of $\eta=A+B$ under the full torus is asserted.

For $r=0$, every $\alpha\in\Lambda^qZ$ is uniquely $L_Z^ku$ for $u\in Z$. Because $\omega_UA=\omega_UB=0$, one has

\[
(L^k)^{-1}(\eta\alpha)=\eta u.
\]

Consequently $S_\eta(\alpha,\beta)=0$ for every $\beta$, since $\eta u\eta=0$. For $r=q$, the source is $\operatorname{span}(A,B)$, with images $-AB,AB$. This block has rank at most one; its nonzero pairing is established below.

## Primitive calculation

Fix $I$, with $r=|I|\ge1$, and freeze the $q-r$ singly occupied active pairs in an opposite-weight pairing. The remaining symplectic space is $U_I\oplus Z$, of dimension $2(r+s)$. Up to fixed nonzero exterior-order signs, the pairing is obtained by applying inverse Lefschetz to

\[
\frac{x^r}{r!}\,\zeta,
\qquad x=\omega_{U_I},
\qquad \zeta\in\Lambda^{q-r}Z,
\]

and then pairing the result with $(x^r/r!)\xi$. Only the component of the inverse with zero $U_I$-degree contributes.

Write a primitive summand of $\zeta$ as

\[
\zeta=y^jp_\ell,
\qquad y=\omega_Z,
\qquad \deg p_\ell=\ell,
\qquad 2j+\ell=q-r.
\]

The actual primitive range is

\[
0\le\ell\le\min(q-r,r+1),
\qquad \ell\equiv q-r\pmod2.
\]

Put $h=s-\ell$ and $b=(r+1-\ell)/2$; then $j+b=h$. The tensor product of the $x$-chain and the primitive $y$-chain is the truncated polynomial space

\[
\mathbb C[x,y]/(x^{r+1},y^{h+1}).
\]

We must solve

\[
(x+y)^k\sum_{i=0}^{b}c_i x^iy^{b-i}=x^ry^j.
\tag{3}
\]

Here $0\le b\le\min(r,h)$; for $r\ge1$, the bound $b\le r$ follows from $r+\ell\ge1$. Comparing coefficients of $x^{r-b+v}y^{h-v}$, $0\le v\le b$, gives

\[
\sum_{i=0}^{b}\binom{k}{a+v-i}c_i=\delta_{v,b},
\qquad a=r-b=k-j.
\tag{4}
\]

Here $\binom{k}{t}=0$ when $t<0$ or $t>k$. Let

\[
D_n(k,a)=\det\left[\binom{k}{a+v-i}\right]_{v,i=0}^{n-1},
\qquad D_0(k,a)=1.
\]

For $0\le a\le k$, the determinant formula proved in the next section gives

\[
D_n(k,a)=\prod_{i=0}^{n-1}
\frac{(k+i)!i!}{(a+i)!(k-a+i)!}>0.
\tag{5}
\]

If $a\ge1$, Cramer's rule applied to (4) gives

\[
c_0=(-1)^b\frac{D_b(k,a-1)}{D_{b+1}(k,a)}\ne0.
\tag{6}
\]

The sole case $a=0$ with $r\ge1$ is $r=1,\ell=0,j=k,b=1$. In that case the first equation in (4) is $c_0=0$. Thus precisely the scalar primitive summand $\mathbb C\omega_Z^k\subset\Lambda^{q-1}Z$ is lost when $r=1$; for every $r\ge2$, all primitive summands have a nonzero coefficient.

For clarity, nonzero $c_0$ proves nondegeneracy on the full primitive summand, not merely on one vector: the resulting pairing is a nonzero scalar times

\[
(p_\ell,p'_\ell)\longmapsto
\int_Z p_\ell p'_\ell\,\omega_Z^{s-\ell},
\]

which is nondegenerate by linear symplectic Lefschetz. Distinct primitive degrees do not pair: for $\ell\ne\ell'$ of the same parity, the pairing contains the factor $y^{s-(\ell+\ell')/2}$, whose exponent is at least $s-\max(\ell,\ell')+1$; this kills the primitive factor of larger degree. Therefore

\[
\operatorname{rank}T_r
=\binom{q+1}{q-r}-\mathbf1_{r=1}.
\tag{7}
\]

At $r=q$, the only primitive degree is $\ell=0$, and $a=k\ge1$. Equation (6) proves that the self-pairing of $AB$ after inverse Lefschetz is nonzero. The block on $\operatorname{span}(A,B)$ therefore has rank exactly one, with kernel $\mathbb C(A+B)$.

Combining (2) and (7) yields

\[
\begin{aligned}
\operatorname{rank}S_\eta
&=2\sum_{r=1}^{q-1}\binom qr
\left(\binom{q+1}{q-r}-\mathbf1_{r=1}\right)+1\\
&=2\left(\binom{2q+1}{q}-(q+1)-1\right)-2q+1\\
&=2\binom{2q+1}{q}-4q-3,
\end{aligned}
\]

as claimed.

## Radical

The exact rank also identifies the whole radical:

\[
\boxed{\ker S_\eta
=\ker\!\left(\eta\wedge:\Lambda^qW\to\Lambda^{2q}W\right)
\oplus L^kW.}
\tag{8}
\]

Indeed, the torus decomposition shows that multiplication by $\eta$ has rank

\[
(q+1)+2\sum_{r=1}^{q-1}\binom qr\binom{q+1}{q-r}+1
=2\binom{2q+1}{q}-q-2.
\]

The only relation after discarding mixed active monomials is $\eta=A+B$ itself. Both summands on the right of (8) lie in the radical: the first is immediate, while for $v\in W$,

\[
(L^k)^{-1}(\eta L^kv)=\eta v,
\qquad
\eta v\eta=0.
\]

Multiplication $\eta:W\to\Lambda^{q+1}W$ is injective by the distinct active and spectator multidegrees of its images. Since $L^k:\Lambda^{q+1}W\to\Lambda^{2q}W$ is an isomorphism, this implies that $\ker(\eta\wedge)\cap L^kW=0$. The difference between the displayed multiplication rank and (1) is exactly $3q+1=\dim W$, proving (8) by dimension. Thus this family has no further radical beyond the annihilator of $\eta$ and the forced copy of $W$.

## Determinant proof

This proves (5) directly, including boundary cases. Put $K=k+n-1$ and let

\[
P_i(t)=t^{\underline i}(K-t)^{\underline{n-1-i}},
\qquad 0\le i<n,
\]

where the underline denotes a falling factorial. Factoring $k!/[(a+v)!(K-a-v)!]$ from row $v$ of the determinant leaves the evaluation matrix $P_i(a+v)$. Each $P_i$ has degree at most $n-1$, so its evaluation determinant is its coefficient determinant times the Vandermonde determinant of the evaluation points.

Evaluate first at $t=0,\ldots,n-1$. This matrix is lower triangular, with diagonal $i!(K-i)!/k!$. Dividing its determinant by the Vandermonde product $\prod_{i=0}^{n-1}i!$ shows that the coefficient determinant is

\[
\frac{\prod_{i=0}^{n-1}(k+i)!}{(k!)^n}.
\]

The equally spaced points $a,\ldots,a+n-1$ have the same Vandermonde product. Restoring the row factors proves (5), after reversing the index in the second denominator product.

## Verification and scope

The independent [cubic exterior-algebra check](../msg/symplectic-two-volume-q3-check.py) constructs actual wedge matrices over $\mathbb F_{1009}$: it inverts $L:\Lambda^4\mathbb F_{1009}^{10}\to\Lambda^6\mathbb F_{1009}^{10}$, forms the complete $120\times120$ matrix $S_{A+B}$, checks its symmetry, and obtains rank (55). Run with `uv run research/syk-r-charge-concentration/msg/symplectic-two-volume-q3-check.py`. The characteristic-zero proof above establishes the exact rank; the modular computation is an independent implementation check of signs and block accounting in the first case.

The substantial remaining radical comes from the two-volume support itself. The result is a constructive generic rank lower bound for this symplectic slice and an exact analysis of this special family. It does not show that an arbitrary perturbation has only the forced radical, nor that the retained first-row layer in the Veronese formulation vanishes.
