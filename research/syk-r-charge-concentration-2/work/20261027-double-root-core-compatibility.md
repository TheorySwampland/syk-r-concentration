# A double coefficient root preserves the core conditions

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform extension of the Boolean pencil argument to one repeated coefficient root. It verifies that the explicit cores used for the many-pair normal coupling retain both established common-radical conclusions and every required product Lefschetz inverse. No individual Schur rank is inferred from a common radical.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, numerical rank calculation, or review of an unchanged assertion is used.

## The required core family

Let $q=2m+1\ge5$, put $z_j=x_jy_j$, and take

$$
\omega=\sum_{j=1}^qz_j,
\qquad
\eta=\sum_{j=3}^q\lambda_jz_j,
\qquad
\omega_i=\omega+t_i\eta\quad(1\le i\le m),
\tag{1}
$$

where the $\lambda_j$ are distinct and nonzero, and the $t_i$ are distinct and sufficiently close to zero. The coefficient pencil has two equal coefficients, both $s$, on physical pairs $1,2$. Its other coefficients are $s+\lambda_jt$, with distinct zero points different from the zero of $s$.

For the actual cores (1),

$$
\boxed{\qquad
\bigcap_i\omega_i\Lambda^{d-2}B=0
\quad(0\le d\le q-2),
\qquad
\bigcap_i\omega_i\Lambda^{q-3}B
=\mathbb C\prod_i\omega_i.
\qquad}
\tag{2}
$$

The product in (2) is nonzero. All product Lefschetz maps used to eliminate the split carrier core are invertible as well: at $t_i=0$ each is an ordinary power of the symplectic form $\omega$, and their finitely many determinants stay nonzero for sufficiently small $t_i$.

Thus the repeated coefficient root introduces no additional fixed first- or second-block radical. The exact common radicals remain the canonical line and zero, respectively, by the accepted [first-block](20261027-first-wick-primitive-commutator.md) and [second-block](20261027-second-wick-universal-row-kernel.md) identifications.

## Boolean pencil with one double root

Let

$$
R_n=\mathbb C[z_1,\ldots,z_n]/(z_j^2),
\qquad n\ge2r+1,
\qquad r\ge1,
$$

and consider $L(p)=\sum_j\ell_j(p)z_j$. Suppose exactly two coefficient functions are proportional, normalized as $\ell_1=\ell_2$, while every other projective zero point is distinct. The same argument applies if the pair $1,2$ is absent and all roots are distinct.

The Boolean multiplication map

$$
L(p):(R_n)_{r-1}\longrightarrow(R_n)_r
\tag{3}
$$

is injective at every point of $\mathbb P^1$. Only the double-root point needs an additional argument. There, split by the subset of the two inactive variables that occurs in a monomial. If that subset has size $a$, the active-variable map is from degree $r-1-a$ to degree $r-a$ on $n-2\ge2r-1$ variables. It is injective by ordinary Boolean Lefschetz. In the limiting case $n-2=2r-1$, the $a=0$ map is the central isomorphism; the others are below the middle degree.

Consequently the pencil image is still a copy of $\mathcal O(-1)^{\binom n{r-1}}$ inside the trivial degree-$r$ bundle, and

$$
\bigcap_{p\in\mathbb P^1}L(p)(R_n)_{r-1}=0.
\tag{4}
$$

This is the same constant-rank argument proved in the [distinct-root divisibility note](20261027-distinct-core-divisibility-vanishing.md).

## Matching section at the double root

Use the degree-$r$ polynomial left-kernel sections

$$
u_M(p)=\prod_{(a,b)\in M}
\bigl(\ell_b(p)z_a-\ell_a(p)z_b\bigr),
\tag{5}
$$

where $M$ consists of $r$ disjoint pairs. They still span the left kernel of (3) at every point. At the double root, let $A$ be the set of $n-2$ active indices. The lowering kernel decomposes as

$$
\bigoplus_{T\subseteq\{1,2\}}
z_T\ker\left(d_A:(R_A)_{r-|T|}\to(R_A)_{r-|T|-1}\right).
\tag{6}
$$

The active harmonic spaces are spanned by matching products, by the earlier elementary induction. To realize a summand with a nonempty $T$, take a matching product on active indices and pair each inactive index in $T$ with an additional unused active index. The resulting factors in (5) are nonzero multiples of those inactive variables. There are enough unused indices: for $|T|=1$ the construction uses $2r-1$ active indices, and for $|T|=2$ it uses $2r-2$.

For $T=\varnothing$, active matching products span unless $n-2=2r-1$; in that boundary case the displayed harmonic space in degree $r$ is zero. This proves spanning in every summand of (6).

The interpolation argument therefore survives without change: at any $r+1$ distinct points,

$$
\bigcap_{i=1}^{r+1}L(p_i)(R_n)_{r-1}=0.
\tag{7}
$$

Indeed, pairing a common image vector with each section (5) gives a degree-$r$ polynomial with $r+1$ zero points. Fiberwise spanning and (4) then force that vector to vanish.

## The top intersection

Now let $n=2r+1$ and take $r$ distinct points $p_1,\ldots,p_r$, none equal to the double-root point. The exact top intersection remains

$$
\boxed{\qquad
\bigcap_{i=1}^rL(p_i)(R_n)_{r-1}
=\mathbb C\prod_{i=1}^rL(p_i).
\qquad}
\tag{8}
$$

Retain the scalar coefficients from the [common-radical-line proof](20261027-first-wick-common-radical-line.md): for a common image vector $v$ and a near-perfect matching $M$,

$$
\langle u_M(p),v\rangle=c_M F(p),
\tag{9}
$$

where $F$ has the $r$ selected zero points. The map $v\mapsto(c_M)$ is injective by (4)--(5).

If $M$ contains the edge $\{1,2\}$, its section has the factor $\ell_1=\ell_2$. Since $F$ does not have that zero, (9) forces

$$
c_M=0\qquad\text{when }\{1,2\}\in M.
\tag{10}
$$

For every other edge, the determinant $\Delta_{ab}=\det(\ell_a,\ell_b)$ is nonzero. The same three-index relation

$$
\ell_cu_{ab}-\ell_bu_{ac}+\ell_au_{bc}=0
$$

shows that $c_M/\prod_{ab\in M}\Delta_{ab}$ is constant under matching moves that avoid the edge $\{1,2\}$. This remains true for a three-index set containing $1,2$: its zero determinant and its zero scalar coefficient are both omitted, and the other two ratios agree.

Near-perfect matchings avoiding one forbidden edge still form a connected move graph. The constructive proof from the earlier note applies with one adjustment. When the unmatched vertex is $1$, begin a three-move insertion using whichever of the two current edges avoids vertex $2$; at most one of those two disjoint edges can contain $2$. Then neither intermediate edge is forbidden. The case of unmatched vertex $2$ is identical. If the unmatched vertex is different from $1,2$, no intermediate edge involving it is forbidden. The target edge is always allowed. Previously fixed target edges remain untouched.

Thus all allowed normalized coefficients have one value, and (10) disposes of the remaining coefficients. Injectivity of (9) proves that the intersection has dimension at most one.

The product in (8) is nonzero. The binary polarization argument still applies: choose $r$ disjoint index pairs with no pair equal to $\{1,2\}$. Such a near-perfect matching exists, and each of its coefficient-vector pairs spans $\mathbb C^2$. Squarefree coefficients selecting one index from each pair detect the full polarization of any degree-$r$ binary polynomial. Therefore evaluation of the nonzero binary product is nonzero. This proves (8).

## Exterior compatibility

Decompose exterior forms by their singleton physical pairs, exactly as in the earlier divisibility proof. After deleting the singleton indices, the retained Boolean pencil has either distinct coefficient roots or the single double root above.

In body degree $d\le q-2$, its Boolean degree satisfies $r\le m-1$ and its active variable count satisfies $n\ge2r+2$. The $m$ selected core points therefore contain the $r+1$ points required by (7). All such intersections vanish.

In body degree $q-1$, every nonzero-singleton sector again has $r\le m-1$ and vanishes by (7). The zero-singleton sector has $n=q=2m+1$ and $r=m$, so (8) leaves exactly the product line. This proves (2).

The same cores may therefore be used for the literal many-pair normal-coupling construction without sacrificing the established common-radical conditions. The rank gain in that construction must still be proved from its actual kernel pairing; it does not follow from (2).
