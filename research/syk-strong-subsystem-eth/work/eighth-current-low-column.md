# Degree five suppression in the eighth current

Status: the pure fourth-Gaussian-chaos, Clifford-degree-five fourth-current column has norm $O_p(L^{-2})$ for every fixed finite moment $p$. The proof retains both genuine variance orientations after exposing a nonroot quartic slot. A finite graph classification closes every formal contraction diagram, including coincident labels. The derivation awaits independent review; it does not establish strong subsystem ETH.

The [entry](../ENTRY.md) was read in full. Use

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,
\qquad z_{4,i}=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad u_{5,i}=\Pi_4\mathsf P_5z_{4,i}.
$$

Here $\Pi_k$ projects Gaussian chaos and $\mathsf P_s$ projects Clifford degree. With the derivative-array estimates from [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md), the result is

$$
\boxed{\quad
\|(u_{5,i})_i\|_{L^p(\mathrm{op\ column})}
+\|(u_{5,i})_i\|_{L^p(\mathrm{op\ row})}
=O_p(L^{-2}).
\quad}
\tag{1}
$$

Every entry is a real Clifford polynomial of degree five and therefore Hermitian, so the two norms coincide pointwise. The argument below proves the column estimate directly.

## Formal contraction graph

The exterior-contraction formula for a commutator of an even quartic and an odd Clifford polynomial retains only odd contraction numbers, namely one or three. After the first bracket differentiates the root quartet at index $i$, its degree is three. To finish at degree five after three more quartic insertions, the three contraction numbers must be a permutation of $(1,1,3)$.

Applying the exterior Leibniz rule at each insertion therefore expresses $\mathsf P_5z_{4,i}$ as a fixed finite linear combination of unrestricted derivative contractions with these properties:

* There are four quartic vertices and five internal contraction edges, with parallel edges allowed and no loops.
* An external root derivative $i$ is attached to one vertex $r$.
* If $d_v$ is internal degree and $D_v=d_v+\mathbf1_{v=r}$, then $D_v\le4$.
* Each factor at vertex $v$ is $\partial^{D_v}G$, and the total remaining Clifford degree is $\sum_v(4-D_v)=5$.
* The graph has a root-first vertex order in which every later vertex has an odd number of edges, counted with multiplicity, to earlier vertices.

The last property implies that the graph obtained by retaining only edges of odd multiplicity is connected. Indeed, the first vertex of any other component would have an even number of edges to the earlier set.

This is an identity of derivative contractions, without any distinct-label restriction. Internal labels may coincide whenever the derivative tensors allow it, quartic Gaussian labels may repeat, and the same exterior identity still applies. A disconnected odd-edge graph is absent from the formal commutator expansion; excluding it does not infer a polynomial identity from a generic-support coefficient calculation.

## Two variance orientation

Fix a contraction graph and expose a vertex $v\ne r$. Write $h=d_v=D_v$, and let $a=(a_1,\ldots,a_h)$ be its boundary indices after removal. Contract the remaining three derivative tensors over their internal edges and project their product to its top Clifford degree:

$$
B_{i;a}=\mathsf P_{h+1}
\left[\text{remaining ordered derivative contraction}\right].
\tag{2}
$$

The grade is $h+1$ because the exposed factor has grade $4-h$ and the complete graph has top grade five. Under this top projection, permuting homogeneous physical factors changes only their fixed graded sign. Thus one may choose different factor orders when estimating the two actual tensor norms

$$
\|B\|_{\rm col}
=\left\|\sum_{i,a}B_{i;a}^\dagger B_{i;a}\right\|^{1/2},
\qquad
\|B\|_{\rm mat}
=\|[B_{i;a}]_{i\mid a}\|.
\tag{3}
$$

Let $m_{jk}$ be the edge multiplicity. For an order $\sigma$ of the other three vertices and a vertex $j$, put

$$
c_j(\sigma)=\sum_{k\text{ earlier than }j}m_{jk},
\qquad
b_j(\sigma)=m_{vj}+c_j(\sigma).
$$

The all-output column starts with no auxiliary input. The matrix in (3) starts with all exposed boundary indices $a$ as input and emits the root index $i$ as output. The derivative flattening estimate gives, with separate maxima over the six orders,

$$
\begin{aligned}
S_{\rm col}(v)&=\max_\sigma\sum_{j\ne v}\min(c_j,D_j-c_j),\\
S_{\rm mat}(v)&=\max_\sigma\sum_{j\ne v}\min(b_j,D_j-b_j),\\
\|B\|_{L^p(\rm col)}&\le C_pL^{-S_{\rm col}/2},
\qquad
\|B\|_{L^p(\rm mat)}\le C_pL^{-S_{\rm mat}/2}.
\end{aligned}
\tag{4}
$$

Each step consumes its incoming auxiliary indices and creates its outgoing indices; auxiliary permutations are unitary. The physical multiplication order is chosen accordingly before applying the top-grade projection. Equation (4) does not identify an operator block matrix with its partial transpose.

Replace $B$ by $\widetilde B=\Pi_3B$. Fixed-degree Gaussian and Clifford projections preserve both moment bounds with constants independent of $L$. Use an independent Gaussian vector $g'$ at the exposed vertex. After splitting a quartet $I$ into a bounded number of placements of $a$ and its complement $F$, a coefficient column is

$$
A_I=M^{-1/2}\mathsf P_5\left[
(I_{\rm root}\otimes U_F)\widetilde B_{:;a}\right],
\qquad |F|=4-h,
\tag{5}
$$

up to a placement sign, where $U_F$ is a Clifford monomial of norm one. The sign depends on the quartet placement, not on the free output root $i$.

Before $\mathsf P_5$, finite-term operator Cauchy–Schwarz and the $O(L^{4-h})$ complement choices imply

$$
\left\|\sum_IA_I^\dagger A_I\right\|
\le C L^{-h}\|\widetilde B\|_{\rm col}^2.
\tag{6}
$$

For the other orientation, first fix $F$. Summing the allowed boundary columns is a positive sub-sum of

$$
(I_{\rm root}\otimes U_F)
\widetilde B_{\rm mat}\widetilde B_{\rm mat}^\dagger
(I_{\rm root}\otimes U_F^\dagger).
$$

It follows that

$$
\left\|\sum_IA_IA_I^\dagger\right\|
\le C L^{-h}\|\widetilde B\|_{\rm mat}^2.
\tag{7}
$$

Restrictions within $I$ may be dropped because these sums are positive. There is no restriction on root index $i$ coming from the exposed quartet: $v\ne r$. The entrywise Clifford projection in (5) is completely bounded on both coefficient stacks and adds only a fixed constant to (6)–(7).

The conditional rectangular Gaussian-series estimate costs the logarithm of the row-plus-column dimension, which is $O(L)$ on the spin representation. Consequently

$$
\left\|\sum_Ig'_IA_I\right\|_{L^p(\rm column)}
\le C_pL^{[1-h-\min(S_{\rm col},S_{\rm mat})]/2}.
\tag{8}
$$

Only the exposed slot was decoupled. For $w=(g+g')/\sqrt2$, Gaussian conditional expectation gives the exact identity

$$
\mathbb E\left[
\sum_Ig'_I(\Pi_3F_I)(g)\mid w\right]
=2^{-2}\Pi_4\left[\sum_Iw_IF_I(w)\right].
\tag{9}
$$

Conditional Jensen therefore transfers (8) to the original graph with only a factor four, including repeated Gaussian labels. A sufficient condition for the desired graph-column norm is

$$
\boxed{\qquad
h+\min(S_{\rm col},S_{\rm mat})\ge5.
\qquad}
\tag{10}
$$

## Finite classification

Every connected odd-edge graph from the formal expansion has one of six underlying multigraph shapes. A triple edge leaves two single edges; the degree bound gives two shapes. One double edge leaves three single edges; connected odd-edge support gives a doubled four-cycle or a triangle with a pendant edge and the double edge in the triangle, giving three shapes. With no repeated edge the graph is $K_4$ minus one edge. Two double edges have disconnected odd-edge support and are excluded.

The following table lists all fourteen rooted classes of those six shapes, up to vertex permutation. A power indicates parallel-edge multiplicity. An order such as $231$ means process vertices $2,3,1$. Each displayed order achieves the indicated score from (4), and each row satisfies (10).

| Edge multiset | Root $r$ | Exposed $v$ | $h$ | Column order / score | Matrix order / score |
| --- | ---: | ---: | ---: | --- | --- |
| $01^3,02,13$ | 2 | 0 | 4 | $231$ / 1 | $123$ / 2 |
| $01^3,02,23$ | 1 | 0 | 4 | $132$ / 1 | $123$ / 2 |
| $01^3,02,23$ | 2 | 0 | 4 | $132$ / 1 | $123$ / 1 |
| $01^3,02,23$ | 3 | 0 | 4 | $123$ / 1 | $123$ / 2 |
| $01^2,02,03,12$ | 1 | 0 | 4 | $123$ / 1 | $123$ / 2 |
| $01^2,02,03,12$ | 2 | 0 | 4 | $123$ / 1 | $123$ / 2 |
| $01^2,02,03,12$ | 3 | 0 | 4 | $123$ / 1 | $123$ / 2 |
| $01^2,02,12,23$ | 0 | 1 | 3 | $320$ / 2 | $023$ / 3 |
| $01^2,02,12,23$ | 2 | 0 | 3 | $132$ / 2 | $123$ / 3 |
| $01^2,02,12,23$ | 3 | 0 | 3 | $123$ / 2 | $123$ / 3 |
| $01^2,02,13,23$ | 0 | 1 | 3 | $023$ / 2 | $023$ / 3 |
| $01^2,02,13,23$ | 2 | 0 | 3 | $132$ / 2 | $132$ / 3 |
| $01,02,03,12,13$ | 0 | 1 | 3 | $023$ / 2 | $203$ / 3 |
| $01,02,03,12,13$ | 2 | 0 | 3 | $123$ / 2 | $312$ / 3 |

The last row actually has zero distinct-Gaussian current coefficient, but its norm criterion already suffices; that cancellation is not needed in the proof.

The new [script](eighth_current_low_column.py) and [certificate](eighth-current-low-column.json) enumerate all $444$ admissible labelled graph/root pairs, representing $21$ rooted isomorphism classes. They store all four exposure choices, both optimal orders, canonical quartet supports, and exact coefficients from the $24$ nested-commutator permutations. Their counts are:

| Class | Count |
| --- | ---: |
| Connected odd-edge support; every case meets (10) using a nonroot vertex | 288 |
| Other cases meeting the same numerical criterion | 108 |
| Cases below the criterion | 48 |
| Nonzero current coefficients below the criterion | 0 |

The $48$ deficient cases are precisely two disjoint double edges joined by a single bridge, with arbitrary allowed root. Their odd-edge graph is disconnected, so the formal expansion excludes them for every label assignment. Combining this exclusion with the table and (8)–(10), then summing the fixed finite expansion, proves (1).

For comparison, exposing only the root would require $D_r+S\ge6$ and fails for $168$ of the $276$ nonzero canonical current coefficients. For example $01,02,03,12^2$ with root $0$ has exact coefficient $-48M^{-2}$ and root score five. Exposing vertex $1$ instead gives $h=3$, $S_{\rm col}=2$, and $S_{\rm mat}=3$. The improvement comes from the sparse nonroot quartet frame with its two actual variance norms; no centered-Gram estimate is needed here.
