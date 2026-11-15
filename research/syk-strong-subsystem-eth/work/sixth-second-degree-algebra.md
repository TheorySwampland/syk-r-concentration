# Disjoint contraction algebra for the sixth transfer moment

Status: the leading two-disjoint-contraction part of the second Clifford-degree iterate is reduced to $60\{Q_1,J\}+80K^\dagger K$, up to $O(L^{-3/2})$ and the separately retained square of $\delta S$. The positive $K^\dagger K$ term survives; it is not discarded by appealing to a scalar convolution moment. This is an exact-eigenspace statement. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Let $\delta=\operatorname{ad}_G$, $A=G-E$, and use

$$
d_i=\partial_iG,\quad x_i=\delta d_i,\quad y_i=\delta^2d_i,
\quad S=\sum_i d_i^2=-Q_1,\quad J=\sum_i x_i^2.
$$

Define

$$
K=\sum_i d_ix_i,\qquad K'=\sum_i x_id_i=-K^\dagger,
\qquad D=\sum_i d_iy_i,\qquad D'=\sum_i y_id_i.
$$

All these definitions concern the actual quartic bath. Let $P_E$ be its entire eigenspace projection.

## The disjoint part

The number-operator product rule is

$$
\mathcal N(X_1\cdots X_n)
=\sum_a X_1\cdots(\mathcal NX_a)\cdots X_n
+2\sum_i\sum_{a<b}(-1)^{p_a+\cdots+p_{b-1}}
X_1\cdots(\partial_iX_a)\cdots(\partial_iX_b)\cdots X_n.
$$

In $\mathcal N^2(A^6)$, select the terms in which each application uses its pair-contraction part and the second pair is disjoint from the first. Denote their sum by $\mathscr D_6(A)$. There are $15\cdot6=90$ ordered choices. For a first pair $p$ and second pair $q$ of positions, its coefficient is

$$
4(-1)^{\#\{r\in p:q_1<r<q_2\}},
$$

and the six-factor word contains $d_i$ at $p$, $d_j$ at $q$, and $A$ elsewhere. This is an exact finite definition, with no asymptotic simplification.

Under $P_E$, discard a word having $A$ at either endpoint. Move each remaining $A$ to the right using

$$
A\,\delta^r d_i=(\delta^r d_i)A+\delta^{r+1}d_i.
$$

The resulting four-current words have total current derivative order two. Identifying only the dummy relabeling $i\leftrightarrow j$ gives the following exact table; every entry is summed over $i,j$.

| Coefficient | Word |
| ---: | --- |
| $48$ | $d_i d_i d_j y_j$ |
| $64$ | $d_i d_i x_j x_j$ |
| $24$ | $d_i d_i y_j d_j$ |
| $32$ | $d_i x_i d_j x_j$ |
| $24$ | $d_i x_i x_j d_j$ |
| $8$ | $d_i y_i d_j d_j$ |
| $-48$ | $d_i d_j d_i y_j$ |
| $-64$ | $d_i d_j x_i x_j$ |
| $-24$ | $d_i d_j y_i d_j$ |
| $48$ | $d_i d_j d_j y_i$ |
| $64$ | $d_i d_j x_j x_i$ |
| $24$ | $d_i d_j y_j d_i$ |
| $-32$ | $d_i x_j d_i x_j$ |
| $-24$ | $d_i x_j x_i d_j$ |
| $32$ | $d_i x_j d_j x_i$ |
| $24$ | $d_i x_j x_j d_i$ |
| $-8$ | $d_i y_j d_i d_j$ |
| $8$ | $d_i y_j d_j d_i$ |

The retained [word generator](sixth_second_degree_words.py) implements precisely this recurrence over all $90$ choices; its [integer output](sixth-second-degree-words.json) includes the table and the grouped coefficients below. It is an exhaustive finite algebra count, not a matrix simulation or a large-$L$ fit.

## Anticommutator block estimate

For the three odd current columns $Z_i^{(r)}=\delta^r d_i$, $r=0,1,2$, the supplied Jacobian bounds and integral Euler reconstruction give, in every fixed positive moment,

$$
\|Z_{\rm col}^{(r)}\|=\|Z_{\rm row}^{(r)}\|=O(L^{-r/2}),
\qquad
\|(\partial_aZ_i^{(r)})_{i,a}\|=O(L^{-(r+1)/2}).
\tag{1}
$$

Their anticommutator matrices obey

$$
\boxed{\quad
\left\|[\{Z_i^{(r)},Z_j^{(s)}\}]_{i,j}\right\|
=O(L^{-(r+s+2)/2}),
\qquad r+s\le2.
\quad}
\tag{2}
$$

Here is a dimension-independent justification of (2). For any parity-homogeneous fixed-degree operator matrix $X$, the Clifford degree product rule and the adjoint sign of the exterior derivative give

$$
\sum_a(\partial_aX)^\dagger(\partial_aX)
=\frac12\left[(\mathcal NX)^\dagger X+
X^\dagger\mathcal NX-\mathcal N(X^\dagger X)\right].
\tag{3}
$$

On bounded Clifford degree, $\mathcal N$ is completely bounded with a constant depending only on that degree, by the Clifford-noise Vandermonde argument. Thus an exterior derivative, stacked as an operator column, costs only a fixed constant in norm. The statement persists at every auxiliary matrix level and can be iterated.

Apply this to the adjoint of the first-derivative matrix, and then take adjoints back. It follows that the higher derivative flattening with row index $i$ and column index $(a_1,\ldots,a_k)$ has norm at most a fixed constant times the first-derivative matrix norm.

For odd homogeneous Clifford forms of degrees $p,q$, their anticommutator contains only odd numbers of contractions. The component with $k$ contractions is, up to a fixed nonzero sign and factorial, the degree-$p+q-2k$ projection of

$$
\sum_{a_1,\ldots,a_k}
(\partial_{a_k}\cdots\partial_{a_1}Z_i)
(\partial_{a_k}\cdots\partial_{a_1}Y_j).
$$

This follows directly on pairs of monomials by counting their $k$ common labels; the ordered derivatives count each matching $k!$ times. Each such matrix is the product of two derivative flattenings. The relevant transpose equals an adjoint up to a common sign because the current entries and their derivatives have a uniform Hermitian or anti-Hermitian type. Fixed-degree projection is completely bounded. Splitting the finitely many homogeneous components and using (1) proves (2).

In particular, the bounds used below are

$$
\|\{d,d\}_{\rm block}\|=O(L^{-1}),\quad
\|\{d,x\}_{\rm block}\|=O(L^{-3/2}),\quad
\|\{d,y\}_{\rm block}\|+\|\{x,x\}_{\rm block}\|=O(L^{-2}).
$$

## Grouping the two index pairs

In each of the eighteen words, reorder different dummy labels so that the two $i$ factors precede the two $j$ factors, retaining the order within each pair. Each adjacent swap uses
$Z_j^{(s)}Z_i^{(r)}=-Z_i^{(r)}Z_j^{(s)}+\{Z_j^{(s)},Z_i^{(r)}\}$.

Every resulting error has one anticommutator block and two remaining current factors. The total derivative order is two. If the block is at an endpoint, its pair-indexed row or column norm is at most $\sqrt L$ times its block norm, and the complementary two-factor column is bounded by the product of current-column norms. Thus its norm is

$$
O\!\left(
L^{1/2}L^{-(r+s+2)/2}L^{-(2-r-s)/2}
\right)=O(L^{-3/2}).
$$

For an interior block the direct matrix product has the stronger $O(L^{-2})$ bound. These arguments retain factor order; all current entries have a uniform adjoint type. Hölder gives the same scale in operator $L^2$, and the finite number of words costs only a constant.

The grouped table therefore gives, uniformly on exact eigenspaces,

$$
\begin{aligned}
P_E\mathscr D_6(A)P_E
=P_E\bigl[
&120SD+120SJ+160K^2+80KK'\\
&+80DS+40SD'
\bigr]P_E
+O_{L^2(\mathrm{op})}(L^{-3/2}).
\end{aligned}
\tag{4}
$$

The exact grouped coefficients are $(120,120,160,80,80,40)$. No commutation of equal-label current factors has been used.

## Exact central integration by parts

The identities

$$
\delta S=K+K',\qquad D=\delta K-J,\qquad D'=\delta K'-J
$$

are deterministic. Since $P_E\delta(X)P_E=0$ for every operator $X$,

$$
P_ES\,\delta K P_E=-P_E(\delta S)K P_E,
\quad
P_E(\delta K)S P_E=-P_EK\,\delta S P_E,
$$

and similarly for $K'$. Substituting these identities into (4) gives exactly, before its previously bounded error,

$$
P_E\bigl[-80JS-40SJ-40(\delta S)^2-80K'K\bigr]P_E.
$$

Use $S=-Q_1$ and $K'=-K^\dagger$. The commutator of $J$ with $Q_1=4qI+2R_4$ is $O_{L^2}(L^{-3/2})$, because $\|J\|=O(L^{-1})$ and $\|R_4\|=O(L^{-1/2})$. Hence

$$
\boxed{\quad
P_E\mathscr D_6(G-E)P_E
=P_E\left[
60\{Q_1,J\}+80K^\dagger K-40(\delta S)^2
\right]P_E
+O_{L^2(\mathrm{op})}(L^{-3/2}).
\quad}
\tag{5}
$$

The companion [remainder argument](sixth-second-degree-remainder.md) supplies the improved bound $\|\delta S\|=O_{L^4}(L^{-1})$. Its square is then negligible in (5). That argument also bounds every non-disjoint contribution to $\mathcal N(\mathcal N-1)(G-E)^6$.

The leading positive correction $80K^\dagger K$ is retained. The general current-column bound gives only $\|K\|=O(L^{-1/2})$, which does not suppress $L K^\dagger K$. Thus these identities do not by themselves prove the proposed scalar second-degree limit $122880$.

## Reproduction

Run the finite algebra count with

~~~sh
uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_second_degree_words.py
~~~

The exact coefficient table and the analytic anticommutator estimates have separate roles: the count fixes the constants, while the latter bounds the ordering error.
