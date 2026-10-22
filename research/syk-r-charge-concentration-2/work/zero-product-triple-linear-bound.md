# Linear subspace bound for zero-product triples

Date: 2026-10-22. Author: Lacia research team. Status: direct analytic deduction, not independently reviewed. The unit entry was reread in full. No finite-parameter rank calculation or instance enumeration was performed. This note bounds every linear construction inside the triple incidence, including correlated constructions, and records its limited incidence consequence. It does not bound the dimension of an arbitrary component or remove the high-dimensional quotient branch.

## Statement

Let $q$ be odd, let $T$ have dimension $n\ge3q$, and put
\[
E=\Lambda^qT,\qquad M=\binom nq,\qquad
Z_3=\{(\beta,h,d)\in E^3:\beta h=\beta d=hd=0\}.
\]
Then every vector subspace $L\subset E^3$ contained in $Z_3$ satisfies
\[
\boxed{\dim L\le M.}
\tag{1}
\]
The bound is sharp: $E\times0\times0$ has dimension $M$ and is contained in $Z_3$.

### Slot degeneration

Independently scaling the three slots preserves $Z_3$, since each defining product is merely multiplied by the product of two nonzero scalars. Choose three distinct integer weights and act on $E^3$ by the corresponding diagonal one-parameter subgroup. The limit of $L$ in the Grassmannian of $\dim L$ dimensional subspaces is the associated graded space of its slot filtration, hence has the form
\[
L_0=A_1\oplus A_2\oplus A_3,
\qquad A_i\subset E
\]
in the three respective slots. Its dimension is still $\dim L$. Because the Grassmannian condition of lying in the closed quadratic cone $Z_3$ is closed, $L_0\subset Z_3$.

The three spaces are therefore pairwise cross-annihilating:
\[
A_iA_j=0\qquad(i\ne j).
\tag{2}
\]
This step does not assume that the original $L$ splits between its slots.

### Physical monomial degeneration

Choose a basis of $T$ and diagonal weights for which all degree-$q$ monomial weights are distinct. Simultaneously degenerate the three $A_i$ under this one-parameter subgroup of $\operatorname{GL}(T)$. Each limiting space has a monomial basis and the same dimension as $A_i$. Equation (2) persists, since exterior multiplication is equivariant and vanishing is closed.

Let $\mathcal F_i$ be the family of $q$-subsets indexing the limiting monomial basis. These families are cross-intersecting: if $I\in\mathcal F_i$ and $J\in\mathcal F_j$ with $i\ne j$, then $I\cap J\ne\varnothing$.

Choose a uniformly random ordered triple $(I_1,I_2,I_3)$ of pairwise disjoint $q$-subsets of $\{1,\ldots,n\}$. Such triples exist because $n\ge3q$. At most one of the events $I_i\in\mathcal F_i$ can occur, by cross-intersection. Each $I_i$ is uniformly distributed among all $M$ possible $q$-subsets. Taking expectations gives
\[
\frac{|\mathcal F_1|+|\mathcal F_2|+|\mathcal F_3|}{M}\le1.
\]
Since the numerator is $\dim L$, this proves (1).

## Nonlinear limitation

Because $q$ is odd, all proportional triples
\[
(a\omega,b\omega,c\omega),
\qquad \omega\in E,\quad(a,b,c)\in\mathbb C^3,
\]
belong to $Z_3$. Their cone is the rank-at-most-one matrix variety in $E\otimes\mathbb C^3$, of dimension
\[
M+2.
\tag{3}
\]
Thus (1) cannot be promoted to a dimension bound for $Z_3$ itself.

Nor does (1) apply automatically to a tangent space of a nonlinear component. If $z\in Z_3$ and $v$ is tangent there, the equations only force the terms linear in $t$ in the products of $z+tv$ to vanish. The quadratic terms are the pairwise products of the slots of $v$, and need not vanish. A tangent space therefore need not be a linear subspace contained in $Z_3$.

The same issue limits a joint-kernel fiber argument. For a fixed pair $(\beta,h)$, the third-slot fiber is the linear space
\[
J=\operatorname{Ann}(\beta)^q\cap\operatorname{Ann}(h)^q.
\]
One cannot replace this fiber by $J\oplus J\oplus J$ inside $Z_3$ without additionally proving $J^2=0$. The component identities $J^3=0$ and $J^2\subset\beta\operatorname{Ann}(h)^q\cap h\operatorname{Ann}(\beta)^q$ do not give that stronger assertion.

## Frame and collective action

Now put $n=3q+1$ and let
\[
\mathfrak X_3=\{P\in\operatorname{Gr}(3,E):P P=0\}.
\]
The full-rank triple locus of $Z_3$ is the ordered frame bundle over $\mathfrak X_3$, with fiber $\operatorname{GL}_3$ of dimension nine. The $\operatorname{GL}_3$ action is valid because odd forms square to zero, so any linear combination of a pairwise-annihilating triple again gives a pairwise-annihilating triple.

Write
\[
b=\dim\Lambda^{q-1}T.
\]
Suppose $P$ contains a coefficient $\beta$ whose multiplication is injective in degree $q-1$. Define its collective ideal-image excess by
\[
s(P)=\dim\bigl(P\Lambda^{q-1}T\bigr)-b.
\tag{4}
\]
For any basis $(\beta,h,d)$ of $P$ with this injection, (4) is exactly the coefficient evaluation rank
\[
\operatorname{rank}\left((A,B)\longmapsto
[Ad-Bh]\in\Lambda^{2q-1}T/\beta\Lambda^{q-1}T\right).
\tag{5}
\]
Indeed its image is $P\Lambda^{q-1}T/\beta\Lambda^{q-1}T$. Thus this rank depends on the plane $P$, rather than on the chosen frame or its first vector within the injective open.

Let $\mathfrak X_{3,s}$ be a locally closed stratum where $s(P)=s$ and where the necessary quotient hypotheses hold. In the moving two-plane problem, the ambient dimension is $3q+3$, and moving that two-plane costs
\[
G=\dim\operatorname{Gr}(2,3q+3)=6q+2.
\]
Over a fixed $P$, choosing the nonzero coefficient $\beta\in P$ costs three parameters. Choosing an ordered frame of $P/\mathbb C\beta$, up to the common scaling of the cohomology pair, costs three more. Adding multiples of $\beta$ to $h,d$ changes only actual boundaries and supplies no further cohomology parameter. The compatibility equation imposes exactly $s$ linear conditions on $(A,B)$.

Consequently the full coefficient image of this incidence has codimension at least
\[
\boxed{M+s-\dim\mathfrak X_{3,s}-G-6.}
\tag{6}
\]
Equivalently, if $Y_s$ is its ordered full-frame stratum in $Z_3$, then $\dim Y_s=\dim\mathfrak X_{3,s}+9$, and the bound is
\[
M+s-\dim Y_s-G+3.
\tag{7}
\]
These expressions retain the collective rank. A positive bound excludes the corresponding coefficient image. Bound (1) alone does not bound either $\dim\mathfrak X_{3,s}$ or $\dim Y_s$.

## Restricted linear-family consequence

There is a modest actual consequence when the construction is prescribed by linear spaces. Let a finite-type parameter space of dimension at most $a$ parameterize linear subspaces $L\subset Z_3$. Their union has dimension at most $M+a$ by (1). Restrict to triples for which at least one of $h,d$ is nonzero modulo $\mathbb C\beta$ and for which the uniform quotient hypotheses hold.

The [scalar action theorem](exceptional-quotient-scalar-rank.md) gives evaluation rank at least $R_r=\binom{q+r+2}{r}$ on every such triple, uniformly over moving two-plane quotients for the range stated there. Counting the union directly, without assuming that it is $\operatorname{GL}_3$ invariant or removing frame fibers, gives coefficient-image codimension at least
\[
\boxed{R_r-a-(6q+2).}
\tag{8}
\]
Hence every prescribed family of this type is excluded when $R_r>a+6q+2$. For example, the $\operatorname{GL}(T)$ translates of any one prescribed linear subspace have parameter dimension at most $n^2$, so (8) excludes that construction whenever $R_r>n^2+6q+2$; this holds for all sufficiently large odd $q$ when the largest permitted $r$ is used.

The parameter dimension in (8) must include every modulus of the chosen family. This is not a uniform exclusion over all linear subspaces of $Z_3$, whose parameter space has not been bounded here, and it gives no bound for arbitrary nonlinear components.

## Remaining question

The high-dimensional critical quotient branch requires a bound such as (6) for every relevant nonlinear stratum. The slot and physical degenerations prove that a large obstruction cannot arise from a linear space alone; they do not control the nonlinear moduli of zero-product triples or their collective ideal images. No new RC range or generic counterexample follows.
