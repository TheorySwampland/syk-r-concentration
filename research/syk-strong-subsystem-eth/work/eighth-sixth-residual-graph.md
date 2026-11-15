# Residual graph bound for the eighth current's sixth chaos

Status: three new connected residual graph families satisfy the tensor bounds needed for the Clifford-degree-twelve and degree-eight parts of $\Pi_6Q_4$. A sole score-deficient unicyclic class has zero leading one-pair Wick coefficient, which supplies the missing decay. These are finite exact graph and integer-Clifford certificates; no earlier certificate was rerun. The derivation awaits independent review. Other invariant components and the full current are outside this note's scope.

The [entry](../ENTRY.md) was reread in full. Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,
\qquad z_{4,i}=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_{4,i}^2.
$$

Write $\Pi_k$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree.

## Frame criterion

Use the derivative tensor estimates of [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md) and the partial-decoupling rule of [higher-current-frame.md](higher-current-frame.md). For a normalized quartic derivative contraction graph, expose an original vertex $v$ of degree $h$ and order the remaining vertices. If $i_j$ counts edges to previously processed vertices, with the exposed edges treated as boundary outputs, define

$$
S=h+\sum_{j\ne v}\min(i_j,d_j-i_j).
\tag{1}
$$

Its top-Clifford-degree, highest-Gaussian-chaos norm is

$$
\|\Pi_n\mathcal I_{\mathcal G}\|_{L^p(\mathrm{op})}
\le C_pL^{(1-S)/2}
\tag{2}
$$

for fixed $p$ and $n$. The present outputs have Clifford degrees eight or twelve, so the projected real Gaussian coefficients are Hermitian. The proof therefore uses the boundary-column variance, complete boundedness of fixed-degree Clifford projection, and the $O(L)$ Gaussian matrix-series logarithm. Physical reordering is performed only under the final top-degree projection.

One may also group disjoint degree-three vertices with pendant degree-one leaves into the same-disorder block $C=[G,\partial^2G]$. A grouped two-leg vertex contributes

$$
1+\min(i,2-i)
$$

to (1). The exposed vertex must remain an ungrouped singleton. Partial Gaussian decoupling keeps each grouped block in the common remaining Gaussian field. This is precisely the sufficient grouping rule already proved in [higher-current-frame.md](higher-current-frame.md).

## Connected six-edge graph

The first new family consists of all connected loopless multigraphs on six vertices with six edges and maximum degree four. Its normalized graph tensors have Clifford degree twelve. The [new generator](eighth_sixth_connected_graph.py) enumerates all edge multisets, rejects only disconnected or excessive-degree cases, and identifies isomorphism classes by all permutations within the degree classes. It then optimizes the subset-ordering recurrence, followed by every allowed disjoint pendant grouping when needed.

The complete [compact certificate](eighth-sixth-connected-graph.json) contains $25$ isomorphism classes, representing $9,570$ labelled graphs:

| Ordinary score | Best grouped score | Class count |
| --- | ---: | ---: |
| 6 | 6 | 18 |
| 5 | 6 | 6 |
| 5 | 5 | 1 |

Every successful class has a retained exposed vertex and explicit tensor order. Groupings that consume all vertices are excluded because they leave no independent Gaussian slot to expose.

The unique deficient class has edges

$$
05,\ 15,\ 25,\ 34,\ 34,\ 45,
\tag{3}
$$

and degree sequence $(1,1,1,2,3,4)$. Its degree-four fork lies off the doubled-edge cycle, and it has no eligible pendant $C$ pair. Exposing vertex $3$ and using order $(2,1,5,4,0)$ gives score five.

## Exact leading coefficient of the deficient graph

Choose canonical residual quartets for (3):

$$
\begin{aligned}
I_0&=\{0,6,7,8\},& I_1&=\{1,9,10,11\},& I_2&=\{2,12,13,14\},\\
I_3&=\{3,4,15,16\},& I_4&=\{3,4,5,17\},& I_5&=\{0,1,2,5\}.
\end{aligned}
\tag{4}
$$

Their union has eighteen labels and their symmetric difference has twelve labels. In the one-pair Wick contraction producing $\Pi_6Q_4$, a paired quartet $K$ must meet this residual union: the two rooted current branches have a connected intersection graph. The maximal three-fresh-label contribution therefore has exactly the form

$$
K_x=\{x,18,19,20\},\qquad x\in\{0,\ldots,17\}.
\tag{5}
$$

For every one of these eighteen choices, the exact coefficient in $Q_4$ of

$$
g_{I_0}g_{I_1}g_{I_2}g_{I_3}g_{I_4}g_{I_5}g_{K_x}^2
$$

is zero. In fact, the certificate records zero separately for every root contribution. It computes only these maximal-fresh-label coefficients for the one deficient class; no lower fresh-label coefficient is evaluated.

The arithmetic imports the coefficient routine from the new [one-pair current calculation](eighth_sixth_tree_coefficient.py), without executing that file's main routine. For eight labelled slots it computes the exact Clifford sign and nested-commutator recurrence on subsets, sums all splits into two four-slot currents, applies the factor $1/4$ from the two definitions of $z_4$, and divides by factorials of duplicate quartets. Here only $K_x$ repeats, and contracting $g_{K_x}^2$ has Wick weight one. All computations use integers.

For a nonzero invariant graph tensor, its canonical distinct-label coefficient extracts its multiplier with a fixed nonzero integer normalization. Thus the vanishing above removes the entire coefficient of

$$
\frac{\binom{L-18}{3}}{M}
$$

in that normalized residual invariant. If the graph tensor itself vanishes, its contribution is already zero. All remaining paired quartets have at most two fresh labels, and hence its multiplier is $O(L^2/M)=O(L^{-2})$.

By contrast, the generic multiplier for a connected six-vertex residual graph is $O(L^3/M)=O(L^{-1})$. Combining (2) with the certificate gives

$$
\begin{cases}
O(L^{-1})\,O(L^{-5/2})=O(L^{-7/2}),& S\ge6,\\
O(L^{-2})\,O(L^{-2})=O(L^{-4}),&\text{the unique deficient class}.
\end{cases}
\tag{6}
$$

This closes the connected Clifford-degree-twelve residual graph contribution to $\Pi_6Q_4$. The coefficient cancellation is essential for the stated product-frame argument, but no claim is made that another tensor representation could not improve the deficient graph's norm directly.

## Two denser family bounds

The second [new generator](eighth_sixth_lower_graph.py) and [compact certificate](eighth-sixth-lower-graph.json) cover two further connected loopless families of maximum degree four. These calculations use only the ordinary score (1); no coefficient or pendant grouping is needed.

| Vertex count | Edge count | Target score | Isomorphism class count | Labelled graph count | Score distribution |
| --- | ---: | ---: | ---: | ---: | --- |
| 5 | 6 | 5 | 26 | 2,035 | Five classes at 5; twenty-one at 6 |
| 6 | 8 | 6 | 159 | 79,695 | Three classes at 6; seventy at 7; eighty-six at 8 |

Each class retains the scores for every exposed vertex and an explicit maximizing order with its individual contributions. No class misses its target.

A five-vertex, six-edge tensor has output Clifford degree eight and pure-fifth-chaos norm $O_{L^p}(L^{-2})$ by (2). In the degree-twelve sixth-chaos component with one further isolated $G$, the residual graph has two components. Connectivity of the paired quartet permits at most two fresh labels, giving multiplier $O(L^2/M)=O(L^{-2})$. Since $\|G\|_{L^p}=O_p(L^{1/2})$, bounded Gaussian and Clifford projection and Hölder yield

$$
O(L^{-2})\,
\|\Pi_6\mathsf P_{12}(G\,\Pi_5\mathcal I_{5,6})\|_{L^2}
=O(L^{-2})\,O(L^{1/2})\,O(L^{-2})
=O(L^{-7/2}).
\tag{7}
$$

A connected six-vertex, eight-edge tensor has output Clifford degree eight. Its score-six bound is $O_{L^p}(L^{-5/2})$, and its one-pair invariant multiplier is $O(L^{-1})$. Its contribution is therefore also $O(L^{-7/2})$.

The present note supplies these connected graph estimates and the exact leading cancellation. It does not replace the separate classification and central lifts for the other disconnected invariant components of $\Pi_6Q_4$.
