# Mirror cycle and zero-product family

Date: 2026-10-27. Author: Lacia research team.

Status: exact cycle-space description and a coupled linear family with constant source kernel and constant cycle space on a nonempty open. The construction characterizes the zero-product branch but does not bound its corank or exclude it.

The [unit entry](../ENTRY.md) was reread in full. The [actual invisible-potential theorem](20261027-actual-invisible-potential-elimination.md) and [joint quotient resolution](20261027-joint-quotient-linear-resolution.md) were read for this batch. No finite exterior instance, enumeration, or numerical rank computation is used.

## Actual cycle space

Let

$$
q=2s+3\ge5,\qquad N=3q-3,\qquad E=\Lambda W,
\qquad D=L^s,
\qquad M=(D:E^q\xrightarrow{\sim}E^{2q-3})^{-1}.
$$

Take $\beta\in E^q$ in the intersection of the established nonempty opens for the [lower gap](20261027-constant-secondary-kernel-schur-reduction.md#constant-kernel) and [maximum-rank stationarity](20261027-effective-odd-coefficient-and-stationary-kernel.md#generic-stationary-kernel). Thus

$$
\beta:E^{q-3}\longrightarrow E^{2q-3}
\quad\text{is injective}.
\tag{1}
$$

Set

$$
\widetilde K=\ker[\beta M\beta:E^{q-3}\to E^{2q}],
\qquad K=\widetilde K/\mathbb CD,
\qquad \kappa=\dim K.
$$

The lift-independent actual cycle space is

$$
\boxed{
Z=\ker[\beta:E^q\to E^{2q}]
\cap M(\beta E^{q-3})
=M(\beta\widetilde K).
}
\tag{2}
$$

By (1), the map

$$
\phi:\widetilde K\xrightarrow{\sim}Z,
\qquad \phi(a)=M(\beta a)
\tag{3}
$$

is an isomorphism. It sends $D$ to $\beta$, so $\dim Z=\kappa+1$. The degree-$q$ boundary space in $\beta$-cohomology is exactly $\mathbb C\beta$. Consequently the earlier constant-kernel exact sequence becomes the literal identification

$$
\boxed{
K\simeq Z/\mathbb C\beta
\simeq
\ker[D:H_\beta^q\to H_\beta^{2q-3}].
}
\tag{4}
$$

In particular, the boundary line is retained before passing to cohomology; it is not an additional independent kernel direction.

## Zero-product condition

Choose a basis $a_0=D,a_1,\ldots,a_\kappa$ of $\widetilde K$, and put $z_i=\phi(a_i)$, so $z_0=\beta$. The mirror equation and maximum-rank stationarity give, for all indices,

$$
Dz_i=\beta a_i,\qquad
\beta z_i=0,\qquad
a_i z_j=a_j z_i.
\tag{5}
$$

For $i,j>0$, the product $z_i z_j$ is unchanged if either $a_i$ is changed by a multiple of $D$, because that changes $z_i$ by a multiple of $\beta$ and $\beta Z=0$. Thus the actual [normal product map](20261027-effective-odd-coefficient-and-stationary-kernel.md#actual-variation-of-the-even-column) is

$$
\mathfrak p_\beta:\Lambda^2K\longrightarrow
\operatorname{Ann}(L^{s-1})_{2q},
\qquad [a_i]\wedge[a_j]\longmapsto z_i z_j.
$$

Since $z_0Z=\beta Z=0$, its zero branch has the exact description

$$
\boxed{\mathfrak p_\beta=0\quad\Longleftrightarrow\quad ZZ=0.}
\tag{6}
$$

The right side means that every pair of elements of the actual space (2) has zero exterior product. It is stronger than vanishing of their products only in cohomology.

## Coupled linear family

For scalar parameters $t=(t_0,\ldots,t_\kappa)$ define

$$
D_t=\sum_i t_i a_i,\qquad
\beta_t=\sum_i t_i z_i.
\tag{7}
$$

The locus where $D_t:E^q\to E^{2q-3}$ is invertible is nonempty and open, since it contains $t=(1,0,\ldots,0)$. Write its inverse as $M_t$. The commutativity relation in (5) gives the exact identities

$$
\beta_t a_j=D_t z_j,
\qquad M_t(\beta_t a_j)=z_j,
\qquad
\beta_tM_t(\beta_t a_j)=\sum_i t_i z_i z_j.
\tag{8}
$$

It follows that (6) is equivalent to persistence of every fixed source $a_j$ in the unreduced kernel throughout this central-isomorphism locus. Conversely, if these sources are in the kernel on any nonempty open subset of that locus, the last expression in (8) vanishes as a polynomial in $t$. Each coefficient $z_i z_j$ is then zero. This converse retains both the fixed sources and the coupled coefficients (7).

In the zero-product branch, the containment upgrades to equality on a nonempty parameter open:

$$
\boxed{\begin{aligned}
\ker[\beta_tM_t\beta_t:E^{q-3}\to E^{2q}]&=\widetilde K,\\
\ker[\beta_t:E^q\to E^{2q}]
\cap M_t(\beta_tE^{q-3})&=Z.
\end{aligned}}
\tag{9}
$$

Indeed, (8) puts the fixed $(\kappa+1)$-dimensional space $\widetilde K$ in every kernel. A nonzero rank minor at the original point remains nonzero on a nonempty open of this family, so the rank there is at least its original value. The fixed kernel containment gives the reverse inequality, proving the first equality. Applying $M_t\beta_t$ and using (8) gives the second.

The lower-gap condition for $\beta_t$ also holds on a nonempty open containing the original point, by the nonzero injection minor in (1). Intersect these finite opens. The reduced kernel and cohomological mirror defect along the resulting family are exactly

$$
\boxed{
\widetilde K/\mathbb CD_t
\simeq Z/\mathbb C\beta_t
\simeq\ker[D_t:H_{\beta_t}^q\to H_{\beta_t}^{2q-3}],
\qquad\dim=\kappa.
}
\tag{10}
$$

Thus both unreduced vector spaces stay fixed, while their distinguished boundary lines vary together. This is an exact family, not only a first-order rank condition. It does not assert that its even columns remain symplectic powers.

## Uniform limitation of square-zero arguments

Every $\beta\in E^q$ lies in a nine-dimensional subspace $Z'\subset E^q$ with $Z'Z'=0$. This assertion does not impose the mirror condition in (2).

To prove it uniformly, write

$$
a=\binom{3q-3}{q},\qquad b=\binom{3q-3}{q-3},
\qquad \frac ab=8+\frac{12}{q-2}.
\tag{11}
$$

A square-zero $k$-plane in $E^q$ imposes at most $kb$ linear conditions on a form that annihilates it, because the common target of multiplication is $E^{2q}$, of dimension $b$. Its common annihilator therefore has dimension at least $a-kb$. For $k\le8$, using $b\ge q-2$ gives

$$
a-kb\ge a-8b=\frac{12b}{q-2}\ge12>k.
$$

There is consequently a vector outside the $k$-plane annihilating every vector in it. Its own square is zero because $q$ is odd. Starting from $\mathbb C\beta$ for nonzero $\beta$ and extending inductively proves the assertion. If $\beta=0$, start from any nonzero $q$-form.

Nor can a generic zero-product branch be explained by a common exterior factor. In fact, a generic $\beta\in E^q$ has no factorization $\beta=fg$ with both factors of positive degree. For fixed $1\le d\le q-1$, the projective locus of such products has dimension at most

$$
\binom Nd+\binom N{q-d}-2
\le N+\binom N{q-1}-2
<\binom Nq-1.
\tag{12}
$$

For the middle inequality, the successive binomial ratios through degree $q-1$ exceed two, so the successive differences strictly increase; the symmetric sum is largest at $d=1$ or $q-1$. For the last inequality,

$$
\binom Nq-\binom N{q-1}
=\frac{q-2}{q}\binom N{q-1}
\ge\frac{q-2}{q}\binom N2>N-1.
$$

The last bound uses $q\ge5$ and $N=3q-3$. Taking closures of the finitely many product loci in (12) leaves a nonempty generic complement. Since the actual $Z$ contains $\beta$, it cannot have a common exterior factor of degree strictly between zero and $q$ on this additional open. A common factor of degree $q$ would force $Z$ to be a line, hence $\kappa=0$. Even the common-linear-factor conclusion is already excluded by (1).

The nine-dimensional construction applies also to these factor-free generic coefficients. It follows that small dimension or a common factor cannot be inferred from square-zero products alone. The fixed mirror image and the source relations in (5) are essential extra data.

## Scope

The [invisible-potential theorem](20261027-actual-invisible-potential-elimination.md#statement) requires a potential whose universal-vector product takes values in the common annihilator. Every nonzero constant cycle $z=\phi(a)$ from (2) fails this hypothesis: $D(vz)=v\beta a=vDz$ is not identically zero, because $Dz\ne0$ and its exterior degree is below $N$. Hence that theorem does not directly remove the present branch. Likewise the [joint annihilator resolution](20261027-joint-quotient-linear-resolution.md#statement) concerns $\operatorname{Ann}(D,\alpha,\beta)$; the degree-$q$ space $Z$ is not contained in that annihilator, since $D$ is injective in degree $q$.

The remaining criterion is whether a generic stationary mirror space with corank above its parity minimum can satisfy (6), equivalently the constant-source and constant-cycle family (7)--(10). The present note proves this equivalence and the stated limitations; it gives no small-corank bound or exclusion of the zero-product branch.
