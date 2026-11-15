# Highest Gaussian chaos of the eighth current

Status: the full eighth Gaussian chaos of the eighth current has physical operator norm $O_{L^2}(L^{-7/2})$. Pendant commutator blocks repair every deficient highest-Clifford-degree graph, while two new contraction families cover the next Clifford degree without grouping. The remaining Clifford degrees follow from a coefficient count. This is a full-spin-space estimate. The lower Gaussian chaoses, the scalar limit of the whole eighth current, and the strong subsystem ETH target are not settled here. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The analytic inputs are the [quartic derivative tensor estimates](sixth-middle-graph-bound.md), the [same-disorder block and partial-decoupling rule](higher-current-frame.md), and the supplied fixed-even-degree coefficient inequality recorded in [literature-route.md](literature-route.md). The previously completed coefficient enumeration was reused; it was not rerun.

The subsequent [full eighth-current reduction](eighth-current-reduction.md) now controls all lower Gaussian chaoses and retains the positive correction $3840L V_8^2$ above the rescaled scalar mean $10485760$. The highest-chaos theorem here is unchanged; the unresolved scalar limit is precisely the corresponding odd-current column estimate.

## Statement

Write

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,
\qquad z_i=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_i^2.
$$

Here $z_i$ is Hermitian and has Clifford degrees $1,5,9$. Write $\Pi_k$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree projection. Then

$$
\boxed{\qquad
\|\Pi_8Q_4\|_{L^2(\mathrm{op})}=O(L^{-7/2}).
\qquad}
\tag{1}
$$

In particular,

$$
\mathbb E\|L^3P\Pi_8Q_4P\|^2=O(L^{-1})
\tag{2}
$$

for every possibly disorder-dependent orthogonal projection $P$. The only possible Clifford degrees of the real Hermitian even polynomial $Q_4$ are $0,4,8,12,16$.

## A graph bound with a preserved block

For an ordinary quartic derivative vertex of degree $d$, with $i$ auxiliary indices entering and $d-i$ leaving, the retained bound is

$$
\|\partial^dG\|_{i\mid d-i,L^p(\mathrm{op})}
\le C_pL^{-\min(i,d-i)/2}.
\tag{3}
$$

A degree-three vertex joined to a degree-one pendant leaf can be replaced, under top Clifford projection, by a fixed multiple of

$$
C_{ab}=[G,H_{ab}]
=-2\mathsf P_4\sum_k d_kT_{abk},
\qquad H=\partial^2G,\quad T=\partial^3G.
$$

This replacement uses the same Gaussian field in its two factors. As a two-leg tensor, the block $C$ has full row and column norms $O_{L^p}(L^{-1/2})$ and matrix norm $O_{L^p}(L^{-1})$. Therefore it contributes exponent

$$
w_C(i)=1+\min(i,2-i),\qquad i=0,1,2,
\tag{4}
$$

in units of $L^{-1/2}$. An ordinary vertex contributes $w_j(i)=\min(i,d_j-i)$.

Choose pairwise disjoint pendant groups, expose an original ungrouped vertex $v$ of degree $h$, and order the other atoms. Edges incident to $v$ are boundary outputs; they do not count as incoming edges at a remaining atom. If $i_j$ counts edges to earlier atoms, put

$$
S=h+\sum_{j\ne v}w_j(i_j).
\tag{5}
$$

For a graph tensor with eight original quartic factors whose displayed physical degrees sum to the final Clifford degree $s\in\{12,16\}$, the graph estimate is

$$
\boxed{\quad
\|\Pi_8\mathcal T_{\mathcal G}\|_{L^2(\mathrm{op})}
\le C L^{(1-S)/2}.
\quad}
\tag{6}
$$

The constant may depend on the finite graph, not on $L$.

To prove (6), place the exposed vertex's physical factor on the left and order all remaining physical factors in reverse elimination order. Such reordering uses only graded commutativity inside the final top-degree projection. Composing the native tensor maps, including their active auxiliary identities, bounds the remaining boundary column $B_{\boldsymbol a}$ by

$$
\|B_{\rm col}\|_{L^p}\le C_pL^{-(S-h)/2}.
\tag{7}
$$

No auxiliary trace or partial transpose is used. Each processed vertex consumes exactly its incoming active indices and creates its outgoing ones.

Expose only the selected Gaussian slot. The exact conditional identity from [higher-current-frame.md](higher-current-frame.md), with $n=8$, bounds the original eighth-chaos expression by a fixed multiple of the series whose outer field is independent and whose coefficient column is $\Pi_7B(g)$. Every grouped pair remains in the common field $g$. Fixed-degree Gaussian projection preserves (7).

For the exposed quartet there are at most $24$ assignments of its $h$ boundary labels and $4-h$ free physical labels. Thus the unprojected Gaussian coefficient column satisfies

$$
\left\|\sum_I A_I^\dagger A_I\right\|
\le\frac{CL^{4-h}}M
\left\|\sum_{\boldsymbol a}(\Pi_7B_{\boldsymbol a})^\dagger
(\Pi_7B_{\boldsymbol a})\right\|.
\tag{8}
$$

The physical free-label monomial is unitary and cancels in this column square. The projected coefficients $\mathsf P_sA_I$ are Hermitian: all coefficients are real, and real Clifford monomials of degrees twelve and sixteen are Hermitian. Complete boundedness of fixed Clifford projection therefore bounds the unique Hermitian Gaussian variance by the right-hand side of (8). The Gaussian matrix-series inequality costs $O(L)$ because the spin dimension is $2^{L/2}$. Combining this with (7) gives squared norm $O(L^{1-S})$, proving (6).

This argument retains the actual physical operator order throughout the unprojected column contraction. Reordering occurs only where the total displayed physical degree equals the final projection degree.

## Clifford degree sixteen

Set $a_i=\mathsf P_9z_i$ and $b_i=\mathsf P_5z_i$. Only $a_i^2$ contributes to Clifford degree sixteen. The exact one-contraction identity is

$$
\mathsf P_{16}(a_i^2)
=\mathsf P_{16}\sum_j(\partial_j a_i)^2.
\tag{9}
$$

A highest-degree fourth current is a sum of rooted four-vertex tree tensors. Indeed, after the initial derivative at the root, each of the three commutators must increase Clifford degree by two and hence uses exactly one contraction with the preceding polynomial. Every newly inserted quartic therefore attaches by one edge. Up to tree symmetry, the rooted shapes are a path rooted at an endpoint or an internal vertex, and a star rooted at its center or a leaf.

Equation (9) joins two such trees by the summed root index and one extra derivative edge. The resulting graph has eight vertices and eight edges, with degree at most four. The [stored ungrouped enumeration](eighth-current-frame.json) contains all $225$ labelled cases. Its exact current coefficients leave $197$ nonzero cases, but the present bound treats all $225$ and needs no cancellation.

The new [pendant grouping script](eighth_current_grouped_frame.py) and [complete witness data](eighth-current-grouped-frame.json) establish:

| Original current coefficient | No group needed | One group needed | Two groups needed | Total |
| --- | ---: | ---: | ---: | ---: |
| Nonzero | 159 | 36 | 2 | 197 |
| Zero | 12 | 14 | 2 | 28 |

Every case attains $S\ge8$. The script imports all original coefficients and ungrouped ordering results, checks only new nonempty groupings when required, and records the source-file SHA-256. It performs $75$ new grouped ordering optimizations. Every exposed vertex is an ungrouped original vertex, as required by (6).

For example, the surviving score-seven graph with edges

$$
01,\ 12,\ 23,\ 45,\ 56,\ 67,\ 05,\ 16
$$

has current coefficient $1536$ before $M^{-4}$. Group vertices $(5,4)$, expose vertex $1$, and use atom order

$$
(7),\ (6),\ (4,5),\ (0),\ (3),\ (2).
$$

The outer degree is three and the successive weights are $0,1,2,1,0,1$, giving $S=8$. The previously insufficient single-slot product estimate is repaired by an actual same-field commutator block.

Applying (6) to the finite family proves

$$
\boxed{\|\Pi_8\mathsf P_{16}Q_4\|_{L^2(\mathrm{op})}
=O(L^{-7/2}).}
\tag{10}
$$

## Clifford degree twelve

Only $a_i^2$ and $\{a_i,b_i\}$ contribute to degree twelve. The third-contraction identity for the degree-nine odd polynomial is

$$
\mathsf P_{12}(a_i^2)
=-\frac16\mathsf P_{12}
\sum_{j,k,l}(\partial_l\partial_k\partial_j a_i)^2.
\tag{11}
$$

For the mixed product,

$$
\mathsf P_{12}\{a_i,b_i\}
=\mathsf P_{12}\sum_j
\{\partial_j a_i,\partial_j b_i\}.
\tag{12}
$$

Both identities follow from the Clifford number-product rule. For (11), the successive factors are $3,-2,1$, giving $-6$. Every derivative product in (11) and (12) has total displayed Clifford degree twelve, so the reordering used in (6) remains legitimate.

The square term in (11) has two rooted four-vertex trees, their root edge, and a multiset of three further cross edges. A vertex of degree greater than four vanishes. The new [three-cross-edge script](eighth_current_q3_frame.py) and [certificate](eighth-current-q3-frame.json) enumerate all $7,262$ labelled cases, representing $5,789$ distinct labelled multigraphs. Every case admits an ungrouped score of at least eight:

| Best score $S$ | Case count |
| --- | ---: |
| 8 | 62 |
| 9 | 3,555 |
| 10 | 3,645 |

The tight cases all have degree multiset $(1,1,3,3,3,3,3,3)$.

For (12), the degree-five fourth current has a connected rooted graph on four quartic vertices and five internal edges. For a homogeneous odd polynomial $X_r$, the exact Clifford product formula expands $[G,X_r]$ using only contraction orders $k=1,3$: each term is a fixed multiple of the top product of $\partial^kG$ and $\partial^kX_r$, with resulting degree $r+4-2k$. Thus the three commutators after the initial root derivative use odd contraction numbers whose sum is five: a permutation of $(1,1,3)$. The product rule attaches every newly inserted vertex to earlier vertices, giving five internal edges and ensuring connectivity. The external root leg counts toward the quartic degree limit. The other half is a rooted four-vertex tree. Add the root edge and one further cross edge; again the result has eight vertices and ten edges.

The new [mixed-degree script](eighth_current_mixed59_frame.py) and [certificate](eighth-current-mixed59-frame.json) deliberately cover a superset: every connected loopless four-vertex multigraph with five edges, every root that respects the degree-four limit, all four rooted right-tree types, and every additional cross edge. There are $138$ left multigraphs, $444$ allowed rooted versions, and $19,620$ final labelled cases, representing $15,456$ distinct labelled multigraphs. Every case has an ungrouped score at least eight:

| Best score $S$ | Case count |
| --- | ---: |
| 8 | 912 |
| 9 | 7,488 |
| 10 | 11,220 |

Neither new ten-edge family requires pendant grouping or coefficient cancellation. Both certificates retain per-exposed-vertex optima and an explicit successful order for every case. Their computations are new; neither reruns the completed eight-edge certificate.

Repeated derivative labels are included in all tensor sums. Alternation kills a repetition at one vertex. Coincidences elsewhere are retained automatically; the derivative product rules enumerate formal contraction graphs before labels are assigned. Hence these certificates do not assume that actual quartet supports have only pairwise intersections.

Applying (6) to (11) and (12) yields

$$
\boxed{\|\Pi_8\mathsf P_{12}Q_4\|_{L^2(\mathrm{op})}
=O(L^{-7/2}).}
\tag{13}
$$

The companion [degree-five column estimate](eighth-current-low-column.md) proves the reusable bound $\|(\Pi_4\mathsf P_5z_i)_i\|_{L^p(\mathrm{column/row})}=O_p(L^{-2})$. Together with the [fourth-current column bound](derivative-current-flattening.md) $O_p(L^{-3/2})$, it also bounds the mixed term in (12) by $O(L^{-7/2})$. Its proof uses two genuine variance orientations after exposing a nonroot slot; the direct mixed graph certificate above already suffices for (13).

## Lower Clifford degree

For any fixed eight quartet supports, each coefficient of $Q_4$ is bounded by $CM^{-4}$. There are finitely many word orders, and the root lies in the union of those supports, giving at most $32$ root choices. The bound includes repeated quartet supports.

If the Clifford output has degree $s$, the union of the eight supports has size at most $(32+s)/2$: every label outside their symmetric difference occurs at least twice. Orthogonality of eighth Gaussian Wick monomials, with only a bounded factorial multiplicity, gives

$$
\mathbb E\|\Pi_8\mathsf P_sQ_4\|_{2,\tau}^2
\le C_s L^{16+s/2}M^{-8}
=O(L^{-16+s/2}).
\tag{14}
$$

The supplied coefficient inequality for fixed even $s$ is

$$
\|X_s\|\le C_sL^{s/4}\|X_s\|_{2,\tau}.
\tag{15}
$$

Consequently

$$
\|\Pi_8\mathsf P_sQ_4\|_{L^2(\mathrm{op})}
=O(L^{-8+s/2}),\qquad s=0,4,8.
\tag{16}
$$

These norms are respectively $O(L^{-8})$, $O(L^{-6})$, and $O(L^{-4})$, all smaller than the scale required in (1). Combining (10), (13), and (16) proves (1).

## Remaining scope

The ordinary degree-eight polynomial $Q_4$ has Gaussian chaoses $0,2,4,6,8$. Only the last is estimated here. Full concentration of $L^3Q_4$ still requires its scalar mean at that scale and control of $\Pi_2Q_4$, $\Pi_4Q_4$, and $\Pi_6Q_4$, potentially under broad central compression. Those terms contain Wick-paired quartet sums and are not covered by the unpaired eight-vertex graph arguments above.

The graph mechanism is reusable: it preserves selected same-disorder blocks while exposing a genuinely independent Gaussian slot. The present finite certificates establish the needed grouping and ordering at current order four. They do not assert that every higher-order surviving graph has the same property, and no strong-ETH conclusion follows from this highest-chaos estimate alone.
