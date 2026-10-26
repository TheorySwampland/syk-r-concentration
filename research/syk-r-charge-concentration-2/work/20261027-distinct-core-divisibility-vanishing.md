# Distinct-core divisibility below the critical body degree

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual construction eliminating simultaneous divisibility in every body degree at most $q-2$. Combined with the exact second-block common-kernel theorem, it gives a split core whose quadratic Schur family has zero common radical. It does not prove a small radical for one member of that family.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged rank assertion is used.

## Actual pencil and conclusion

Let $q=2m+1\ge5$, let $B$ have basis $x_j,y_j$ for $1\le j\le q$, and put $z_j=x_jy_j$. Choose distinct complex numbers $\lambda_1,\ldots,\lambda_q$. Consider the actual paired pencil

$$
\omega(s,t)=\sum_{j=1}^q(s+\lambda_jt)z_j.
\tag{1}
$$

Choose $m$ distinct projective points $p_1,\ldots,p_m$ at which every coefficient in (1) is nonzero, and write $\omega_i=\omega(p_i)$, with any nonzero representative of each point. Then

$$
\boxed{\qquad
\bigcap_{i=1}^m\omega_i\Lambda^{d-2}B=0
\qquad(0\le d\le q-2).
\qquad}
\tag{2}
$$

Negative exterior degrees mean the zero space. At the next degree, $d=q-1=2m$, the intersection is supported entirely in the sector with no singleton body pair:

$$
\bigcap_{i=1}^m\omega_i\Lambda^{q-3}B
\subseteq
\operatorname{span}\{z_S:|S|=m\}.
\tag{3}
$$

The product $\prod_i\omega_i$ lies in (3). Its span is not claimed to be the entire intersection.

The points $p_i$ can additionally be chosen so that the split carrier core belongs to the simultaneous product-Lefschetz open from the [actual Schur reduction](20261027-critical-split-core-schur.md). Indeed, take $p_i=[1:t_i]$ with distinct $t_i$ sufficiently close to zero. At the common limit $t_i=0$, every core product is a power of the symplectic form $\sum_jz_j$, and every required middle map is invertible. Their finitely many determinants remain nonzero nearby. Thus (2) is compatible with every core inverse used in that reduction.

Vanishing in (2) also holds on a nonempty open of unrestricted symplectic core tuples. To see this, present the intersection as the kernel of the polynomial map sending $(g_1,\ldots,g_m)$ to $(\omega_1g_1-\omega_ig_i)_{i=2}^m$. Each separate multiplication is injective in the displayed degrees, so that kernel is isomorphic to the intersection. The pencil construction witnesses injectivity of this finite-dimensional map, an open condition. Intersect the finitely many opens over $d\le q-2$ with the core open.

## A Boolean pencil lemma

Write

$$
R_n=\mathbb C[z_1,\ldots,z_n]/(z_1^2,\ldots,z_n^2)
$$

and let $(R_n)_r$ denote its degree-$r$ part. The monomial basis is orthonormal for the coefficient pairing. Suppose $n\ge2r+1$ and $r\ge1$. Let $\ell_1,\ldots,\ell_n$ be nonzero homogeneous linear functions on $\mathbb P^1$ with pairwise distinct zero points, and define

$$
L(p)=\sum_{j=1}^n\ell_j(p)z_j.
$$

**Lemma.** For any $r+1$ distinct points $p_1,\ldots,p_{r+1}$,

$$
\bigcap_{i=1}^{r+1}
L(p_i)(R_n)_{r-1}=0.
\tag{4}
$$

The points are allowed to include a zero of one coefficient. The proof retains the actual square-zero relations throughout.

### Constant column rank

Multiplication by $L(p)$ from degree $r-1$ to degree $r$ is injective at every projective point. At most one coefficient can vanish. If none vanishes, diagonal rescaling reduces the assertion to the ordinary Boolean Lefschetz injection. If the $k$th coefficient vanishes, split the algebra into the summands without and with $z_k$. The two maps are the ordinary Lefschetz maps on $n-1\ge2r$ active variables, from degrees $r-1$ and $r-2$ respectively. Both are injective.

Consequently the pencil image is a constant-rank subbundle of the trivial degree-$r$ bundle, isomorphic to

$$
\mathcal O_{\mathbb P^1}(-1)^{\binom n{r-1}}.
\tag{5}
$$

It follows that no nonzero constant vector belongs to the image at every projective point. An elementary version of the same argument is useful: the unique solution $g(t)$ of $L(1,t)g(t)=f$, if it exists at every point, is rational and has no finite pole by constant rank. It is therefore polynomial. At infinity, writing $u=1/t$ gives $g(t)=u h(u)$ with $h$ regular, again by constant rank. The polynomial $g$ tends to zero at infinity and hence is zero, so $f=0$.

### Polynomial left-kernel section

The transpose of multiplication is the lowering map

$$
d_p=\sum_j\ell_j(p)\partial_j:(R_n)_r\longrightarrow(R_n)_{r-1},
$$

where $\partial_jz_S=z_{S\setminus\{j\}}$ if $j\in S$, and is zero otherwise. For every collection $M$ of $r$ disjoint unordered pairs of indices, the vector

$$
u_M(p)=\prod_{(a,b)\in M}
\bigl(\ell_b(p)z_a-\ell_a(p)z_b\bigr)
\tag{6}
$$

lies in $\ker d_p$. Its coordinates are homogeneous polynomials of degree $r$ in $p$.

These vectors span $\ker d_p$ at every projective point. Here is a direct spanning proof. First, for ordinary lowering $d=\sum_j\partial_j$, the kernel on degree $r$ with $n\ge2r$ is spanned by products of $r$ differences on disjoint pairs. Induct on $n$, decomposing a harmonic vector as $f=z_ng+h$. Then $g$ is harmonic of degree $r-1$ on $n-1$ variables. By induction, it is a sum of products on $r-1$ disjoint pairs. Each product leaves an unused index $j<n$, so multiplying it by $z_n-z_j$ gives a harmonic lift of its $z_n$ coefficient. Subtract these lifts. The remainder is harmonic of degree $r$ on $n-1$ variables; apply induction if $n-1\ge2r$. In the boundary case $n=2r$, the remainder is zero because ordinary lowering is injective above the middle degree on $2r-1$ variables. Degree zero is the initial case.

When every $\ell_j(p)$ is nonzero, rescaling variables reduces (6) to this ordinary spanning statement. When exactly $\ell_k(p)=0$, write a vector as $h+z_kg$. The kernel is the direct sum of the active-variable harmonic spaces in degrees $r$ and $r-1$. Matching products that leave $k$ unused span the first space. For the second, take a matching product of degree $r-1$ on active variables and pair $k$ with an additional unused active index $b$. Such an index exists because $n-1\ge2r$. The new factor in (6) is $\ell_b(p)z_k$, so these products span the second space as well.

### Interpolation

Suppose $f$ lies in the intersection in (4). For each matching $M$, the homogeneous degree-$r$ polynomial

$$
p\longmapsto\langle u_M(p),f\rangle
$$

vanishes at $r+1$ distinct points, and is therefore identically zero. Fiberwise spanning now implies that $f$ is orthogonal to $\ker d_p$ at every point. Equivalently, $f\in\operatorname{im}L(p)$ at every point. Equation (5), or its elementary argument above, gives $f=0$. This proves the lemma.

## Exterior sector application

Decompose $\Lambda B$ by the singleton body pairs: fix a set of $k$ pairs contributing exactly one of $x_j,y_j$, and fix which singleton occurs in each. The remaining $n=q-k$ body pairs contribute either $1$ or $z_j$. In exterior degree $d$, this sector is the Boolean degree

$$
r=\frac{d-k}{2}.
\tag{7}
$$

Multiplication by every form (1) preserves the singleton data. On that sector it is exactly the Boolean pencil from degree $r-1$ to degree $r$, on the $n$ remaining indices.

If $d\le q-2$, then

$$
n-2r=q-d\ge2,
\qquad
r\le\left\lfloor\frac d2\right\rfloor\le m-1.
\tag{8}
$$

For $r=0$ the image from degree $-1$ is zero. For $r\ge1$, the $m$ distinct selected points include $r+1$ points, so the Boolean lemma makes the simultaneous image intersection zero in this sector. This proves (2).

If $d=q-1$, the singleton count $k$ is even. Every nonempty singleton sector has $k\ge2$, hence $r=m-k/2\le m-1$, and the same lemma applies since $n=2r+1$. Only $k=0$, $r=m$, remains. This proves (3).

## Consequence for the actual Schur family

For the chosen split core $K$, the [second-block common-kernel theorem](20261027-second-wick-universal-row-kernel.md) identifies

$$
\bigcap_v\ker S_2(K,v)
=A'\otimes\bigcap_i\omega_i\Lambda^{q-4}B.
$$

Taking $d=q-2$ in (2) therefore gives the actual conclusion

$$
\boxed{\qquad\bigcap_v\ker S_2(K,v)=0.\qquad}
\tag{9}
$$

For the first block, the [primitive commutator theorem](20261027-first-wick-primitive-commutator.md) identifies its common radical with $\bigcap_i\omega_i\Lambda^{q-3}B$. Equation (3) removes every nonzero-singleton contribution to that radical. It does not yet compute the remaining degree-$m$ Boolean intersection.

The assertions concern vectors fixed in the radical for every free row. The kernel of an individual alternating form may move with the free row, so (9) does not imply a nonsingular actual second block. No full critical coefficient or new RC witness is obtained here.
