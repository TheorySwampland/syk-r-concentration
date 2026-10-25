# Critical Pfaffian forest criterion

Date: 2026-10-25. Author: Lacia research team. Status: exact reformulation and cancellation obstruction, awaiting independent review. No finite exterior instance, instance enumeration, or numerical rank calculation is used. The criterion below does not prove a nonzero Pfaffian.

The critical exterior matrix is a Pfaffian tree matrix after diagonal scaling. Identifying several roots gives a forest formula for every principal Pfaffian, including the minors needed by the [growing-annihilator quotient criterion](seed-growing-annihilator-rigidity-20261025.md). The formula keeps the actual shared exterior coefficients. It isolates the missing assertion as a signed sum within one vertex-degree fiber, rather than the existence of an unsigned matching or forest.

## Actual exterior matrix

Let $q\ge3$ be odd, let $W$ have ordered basis $e_1,\ldots,e_{3q}$, and put

\[
\mathcal V=\binom{[3q]}q,
\qquad T=|\mathcal V|=\binom{3q}q,
\qquad \gamma=\sum_{I\in\mathcal V}x_I e_I.
\]

Order $\mathcal V$ once and for all. For three of its vertices define

\[
\varepsilon_{IJK}=[e_1\cdots e_{3q}](e_Ie_Je_K).
\]

This is alternating because $q$ is odd. It is nonzero precisely when $I,J,K$ partition $[3q]$. The matrix of the critical alternating form is

\[
M(x)_{IJ}=\sum_{K\in\mathcal V}\varepsilon_{IJK}x_K.
\tag{1}
\]

Thus $\ker M(x)=\operatorname{Ann}_W(\gamma)^q$, and for $\gamma\ne0$,

\[
\dim H_\gamma^q=\operatorname{corank}M(x)-1.
\tag{2}
\]

The column $x=(x_I)$ is in the kernel of $M(x)$ by antisymmetry.

Let $\mathcal H_q$ be the 3-uniform hypergraph on $\mathcal V$ whose edges are the unordered partitions $\{I,J,K\}$ of $[3q]$. With $D(x)=\operatorname{diag}(x_I)$, set

\[
L(x)=D(x)M(x)D(x),
\qquad
y_{IJK}=\varepsilon_{IJK}x_Ix_Jx_K.
\tag{3}
\]

Then $L_{IJ}=\sum_K y_{IJK}$ and every row sum of $L$ is zero. This is exactly the matrix in [Masbaum–Vaintrob, Theorem 5.2](https://arxiv.org/pdf/math/0109104), with the displayed specialization of its edge variables. Their theorem expresses a signed principal Pfaffian obtained by deleting one vertex as the oriented spanning-tree sum of a 3-uniform hypergraph.

Here a 3-tree means that its incidence bipartite graph is a tree; in particular a tree with $u$ vertices has $(u-1)/2$ edges. Isolated vertices are allowed as tree components of a forest.

## Root contraction and the forest formula

Choose a nonempty root set $R\subset\mathcal V$, put $r=|R|$, and assume $T-r$ is even. Let $S=\mathcal V\setminus R$. Define $\mathfrak F_R$ to be the collection of spanning 3-forests of $\mathcal H_q$ for which every component contains exactly one root. Every such forest has $(T-r)/2$ edges.

There is a sign $\sigma_R(F)\in\{1,-1\}$ for each $F\in\mathfrak F_R$, fixed by the exterior edge orientations and the chosen vertex order, such that

\[
\boxed{\quad
\operatorname{Pf}M(x)_{S,S}
=\sum_{F\in\mathfrak F_R}\sigma_R(F)
\prod_{I\notin R}x_I^{\deg_F(I)-1}
\prod_{I\in R}x_I^{\deg_F(I)}.
\quad}
\tag{4}
\]

All exponents are nonnegative: each nonroot belongs to an edge, while an isolated component must be a root. The formula includes both parities of $T$.

To prove (4), identify every root to one new vertex $\rho$. Discard any edge with at least two roots, since it becomes a repeated-vertex edge; keep parallel edges distinctly. Give an edge $\{I,J,\rho\}$ coming from root $K$ the original oriented weight $y_{IJK}$. In the contracted hypergraph, the Pfaffian tree matrix with row and column $\rho$ removed is precisely $L(x)_{S,S}$: its $(I,J)$ entry is

\[
\sum_{K\in S}y_{IJK}+\sum_{K\in R}y_{IJK}.
\]

A tree in this contracted hypergraph lifts uniquely, after choosing the labels of its parallel edges, to a forest with one root per component. Conversely, contracting all roots of such a forest gives a tree. For example, splitting the root vertex of the incidence tree separates its branches among the original roots and cannot create a cycle. Masbaum–Vaintrob therefore gives

\[
\operatorname{Pf}L(x)_{S,S}
=\sum_{F\in\mathfrak F_R}\sigma_R(F)
\prod_{I\in\mathcal V}x_I^{\deg_F(I)}.
\]

The congruence identity for Pfaffians gives

\[
\operatorname{Pf}L(x)_{S,S}
=\left(\prod_{I\in S}x_I\right)\operatorname{Pf}M(x)_{S,S}.
\]

Dividing the common monomial proves (4) as a polynomial identity. It holds also when some $x_I$ vanish.

For an exponent vector $\nu=(\nu_I)$ let $c_{R,\nu}$ be the sum of $\sigma_R(F)$ over the forests giving that exponent vector in (4). Consequently,

\[
\boxed{\quad
\text{generic }\operatorname{corank}M\le r
\iff
\exists R,\ |R|=r,\ \exists\nu:\ c_{R,\nu}\ne0.
\quad}
\tag{5}
\]

The reverse implication is immediate. For the forward implication, an alternating matrix of rank at least $T-r$ has a nonsingular principal submatrix of that even size; equivalently, the corresponding exterior power of its alternating form has a nonzero coordinate. A unique forest in one degree fiber is a sufficient condition in (5), but no such forest is constructed here.

## Odd total dimension

If $T$ is odd, take a single root $R=\{J\}$. The sign-corrected Pfaffian cofactors have the form

\[
(-1)^{\operatorname{pos}(J)-1}\operatorname{Pf}M(x)_{J^c,J^c}
=x_J\,\mathcal F_q(x),
\tag{6}
\]

where, with the signs from the full vertex order,

\[
\mathcal F_q(x)
=\sum_{F\text{ spanning tree of }\mathcal H_q}
\sigma(F)\prod_{I\in\mathcal V}x_I^{\deg_F(I)-1}.
\tag{7}
\]

This polynomial is independent of $J$ and homogeneous of degree $(T-3)/2$. Equation (6) follows directly by applying the root-independent signed cofactor formula to $L$ in (3). Thus

\[
\mathcal F_q\ne0
\iff
\text{generic }\operatorname{corank}M=1.
\tag{8}
\]

## Exact weight and cancellation

Every edge of $\mathcal H_q$ covers each physical coordinate $i\in[3q]$ once. Since exactly $T/3=\binom{3q-1}{q-1}$ vertices contain $i$, the exponents of every monomial in (4) satisfy

\[
\sum_{I\ni i}\nu_I
=\frac{T-3r}{6}+|\{I\in R:i\in I\}|.
\tag{9}
\]

For (7), after subtracting the extra root factor in (6), every physical weight is $(T-3)/6$. This is compatible with the diagonal action of $\operatorname{GL}(W)$; it does not separate forests in the same degree fiber.

There is a useful general cancellation obstruction. Put

\[
v=\sum_{i=1}^{3q}e_i,
\qquad
\omega=\sum_{i<j}e_ie_j,
\qquad s=(q-1)/2.
\]

Then

\[
\gamma_{\boldsymbol1}=\sum_{|I|=q}e_I
=v\frac{\omega^s}{s!}.
\tag{10}
\]

Indeed, the coefficient of every increasing $2s$-fold monomial in $\omega^s/s!$ is one. Expansion of the first row of the corresponding all-ones upper-triangular skew matrix proves this by induction: its alternating sum has an odd number of terms and equals one. Multiplication by $v$ again gives an odd alternating sum, proving (10).

The kernel of multiplication by (10) contains

\[
v\Lambda^{q-1}(W/\langle v\rangle),
\qquad
\dim v\Lambda^{q-1}(W/\langle v\rangle)=T/3.
\]

Therefore, whenever $r<T/3$,

\[
\operatorname{Pf}M(\boldsymbol1)_{R^c,R^c}=0,
\qquad
\sum_{F\in\mathfrak F_R}\sigma_R(F)=0.
\tag{11}
\]

In particular, $\mathcal F_q(\boldsymbol1)=0$ when $T$ is odd. If the relevant forest collection is nonempty, its actual exterior signs cannot all agree. This rules out an automatic positivity argument at equal coefficients. It does not imply that every $c_{R,\nu}$ vanishes.

The hypergraph is a partial Steiner triple system because a pair of disjoint $q$-sets determines its third member uniquely. General 3-Pfaffian orientation criteria, such as those in [Goodall–de Mier, Section 6](https://arxiv.org/pdf/1002.3331), do not establish that this particular exterior orientation has nonzero degree-fiber sums. A freely chosen edge orientation or independent edge variables would change the problem.

## Consequence for the seed problem

Under the explicit large-$q$ threshold of the [growing-annihilator theorem](seed-growing-annihilator-rigidity-20261025.md), it would suffice to prove

\[
\exists r\le q-2,\quad r\equiv T\pmod2,\quad
\exists R,\ |R|=r,\quad \exists\nu:\ c_{R,\nu}\ne0.
\tag{12}
\]

By (5), the generic critical cohomology on $3q$ variables would then have dimension at most $q-3$. For any fixed line in a $(3q+1)$-dimensional space, restriction of coefficients onto the quotient is surjective. Hence a general seed coefficient would have a quotient with this bound, forcing its common radical to vanish by the cited theorem.

No nonzero fiber in (12) is proved here. The concrete unresolved step is cancellation control for the exterior-oriented partition hypergraph. Unsigned existence, perfect matching existence, or nonvanishing before the edge-variable specialization does not complete that step.

The subsequent [contraction-core seed theorem](seed-first-dependent-contraction-rigidity-20261025.md#one-further-contraction-dimension) strengthens this sufficient target under its separate wider threshold: it permits $r\le q+1$, with $r\equiv T\pmod2$, because then $\dim H_\gamma^q\le r-1\le q$. The forest formula is unchanged. No nonzero degree fiber in this enlarged range is constructed either.
