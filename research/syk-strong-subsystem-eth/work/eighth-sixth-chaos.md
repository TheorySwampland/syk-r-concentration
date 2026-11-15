# Sixth Gaussian chaos and the positive eighth-current correction

Status: the sixth Gaussian chaos of the eighth current reduces, uniformly on every fixed broad central band, to a positive multiple of the odd-current square. Its coefficient is $3840L^{-2}$ to leading order, and every other contribution is $O_{L^2}(L^{-7/2})$. The positive term is retained; no scalar concentration is inferred without a further bound on the full central column of the odd current. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. Use

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\quad M=\binom L4,
\quad z_{4,i}=-\frac12\operatorname{ad}_G^4\gamma_i,
\quad Q_4=\sum_i z_{4,i}^2.
$$

Write $\Pi_k$ for Gaussian chaos and $\mathsf P_s$ for Clifford degree projection. Set

$$
d_i=\partial_iG,\quad H=\partial^2G,\quad T=\partial^3G,\quad F=\partial^4G,
\quad C=[G,H],\quad E=[G,C],\quad R=\mathsf P_4(G^2),
$$

and retain the Hermitian, pure-third-chaos odd current

$$
V=V_8=\mathsf P_8\sum_i d_i[G,d_i]
=-2\mathsf P_8\sum_{i,j}d_iH_{ij}d_j.
$$

## Central identity

For every fixed $A<\infty$, with $P_A=\mathbf1_{[-A,A]}(G)$,

$$
\boxed{\quad
\left\|P_A\left(\Pi_6Q_4-3840L^{-2}V^2\right)P_A\right\|_{L^2(\mathrm{op})}
=O_A(L^{-7/2}).
\quad}
\tag{1}
$$

Thus the rescaled contribution is

$$
L^3P_A\Pi_6Q_4P_A
=3840L\,P_AV^2P_A+O_{L^2(\mathrm{op}),A}(L^{-1/2}).
\tag{2}
$$

The displayed leading operator is positive. The known bound $\|V\|_{L^p}=O_p(L^{-1/2})$ only makes it bounded. The missing scalar-concentration input is a bound on $\sqrt L\,VP_A$, or on the corresponding full column at exact eigenspaces; a bound on $P_EVP_E$ does not replace it.

## Residual invariant coefficient

After one Gaussian pair is contracted, six quartic factors remain. At Clifford degree $s$, their invariant tensors are loopless multigraph contractions on six vertices, with

$$
e=\frac{24-s}{2}
$$

edges and maximum degree four. The [general connected-support lemma](current-wick-component.md) gives, for a graph with $c$ connected components, a normalized tensor multiplier

$$
|\lambda_{\mathcal G,L}|\le CL^{-c}.
\tag{3}
$$

Its proof uses a canonical distinct-label coefficient to extract each nonzero graph invariant, then counts the labels of the paired quartet needed to join its residual components. The final tensor identity includes all coincident labels. All constants below depend only on these finite graph families.

When bounding a disconnected sixth-chaos graph, each connected component may first be replaced by its highest Gaussian chaos. Any lower chaos would reduce the total ordinary Gaussian degree below six and disappear under $\Pi_6$. This observation is essential for a fourfold-edge component: it contributes $q-1$, not $q$, where $q=\tau G^2$ and $\|q-1\|_{L^p}=O_p(L^{-2})$.

## Clifford degree sixteen

Here there are four edges on six vertices. A connected component of two vertices with one or three parallel edges vanishes: it is an odd exterior square of two identical derivative forms. After excluding these factors, the two-component forest possibilities are exactly:

* A connected five-vertex tree and an isolated $G$.
* Two three-vertex paths, giving a fixed multiple of $\mathsf P_{16}(V^2)$.

All other surviving components have $c\ge3$ and will be bounded below.

### The exact two-path coefficient

Use six residual quartets

$$
\begin{aligned}
I_0&=\{0,2,3,4\},&I_1&=\{0,1,5,6\},&I_2&=\{1,7,8,9\},\\
I_3&=\{10,12,13,14\},&I_4&=\{10,11,15,16\},&I_5&=\{11,17,18,19\}.
\end{aligned}
\tag{4}
$$

They form two disjoint paths and have a twenty-label union. Let $U=\Gamma_{I_0}\Gamma_{I_1}\Gamma_{I_2}$ and $U'=\Gamma_{I_3}\Gamma_{I_4}\Gamma_{I_5}$. The [retained exact path calculation](odd-current-central-lift-obstruction.md) gives

$$
[g_{I_0}\cdots g_{I_5}]\,\Pi_6\mathsf P_{16}(V^2)
=32M^{-3}UU'.
\tag{5}
$$

A paired quartet must meet both residual path components, so it has at most two fresh labels. Its maximal-fresh-label form is

$$
K=\{a,b,20,21\},\qquad \{a,b\}\subset\{0,\ldots,19\}.
$$

The new [integer coefficient script](eighth_sixth_tree_coefficient.py) sums all $\binom{20}{2}=190$ possibilities. The [compact certificate](eighth-sixth-tree-coefficient.json) records every contribution; $68$ choices are nonzero. The exact total coefficient in $Q_4$, before $M^{-4}$, is

$$
10240\,UU'.
\tag{6}
$$

For clarity, the recurrence operates on eight labelled quartet slots. For a fixed root $i$ and a subset $A$, its nested-commutator coefficient is

$$
c_i(A)=\sum_{v\in A}
2\,\mathbf1_{|I_v\cap(\triangle_{u\in A\setminus\{v\}}I_u\triangle\{i\})|\ \mathrm{odd}}
\,\epsilon\!\left(I_v,\triangle_{u\in A\setminus\{v\}}I_u\triangle\{i\}\right)
 c_i(A\setminus\{v\}),
\quad c_i(\varnothing)=1.
$$

Here $\epsilon$ is the exact integer Clifford multiplication sign. The script sums the products over all splits into two four-slot currents and all roots, multiplies by $1/4$ from the definitions of $z_4$, and divides by $2!$ for the identical $K$ slots. Since $K$ differs from the six residual quartets, contracting $g_K^2$ has Wick weight one. This is a finite coefficient identity, not a large-$L$ fit, and no previous certificate is rerun.

Consequently the multiplier of the two-path invariant is

$$
a_L=\frac{320\binom{L-20}{2}+O(L)}{M}
=3840L^{-2}+O(L^{-3}).
\tag{7}
$$

The remainder comes from paired quartets with at most one fresh label; their number and Wick multiplicities are bounded by $CL$. On the canonical pattern, all contractions yielding the sixteen free output labels follow precisely the two path graphs. Thus (5) extracts their invariant multiplier without mixing it with an isolated-vertex graph.

### Five-vertex tree bound

Let $\mathcal W_t$ be a normalized connected five-vertex tree tensor at Clifford degree twelve, and put $W_t=\Pi_5\mathcal W_t$. There are three unlabelled tree shapes. Each satisfies

$$
\|W_t\|_{L^p(\mathrm{op})}=O_p(L^{-3/2}).
\tag{8}
$$

For the path, the tensor is a fixed multiple of $\mathsf P_{12}(d_{\rm row}H^3d_{\rm col})$. For the fork with degrees $(3,2,1,1,1)$, group one degree-three vertex and a pendant leaf into $C$; its tensor is a fixed multiple of $\mathsf P_{12}(d_{\rm row}CHd_{\rm col})$, up to transposes and signs. The retained bounds

$$
\|d_{\rm col}\|=\|d_{\rm row}\|=O_{L^p}(1),\quad
\|H\|=O_{L^p}(L^{-1/2}),\quad
\|C\|=O_{L^p}(L^{-1}),\quad
\|E\|=O_{L^p}(L^{-3/2})
\tag{9}
$$

therefore prove (8) for those shapes.

For the star, use the exact [top Hessian-current identity](sixth-chaos-hessian.md)

$$
\mathsf P_6E_{ij}
=-2\mathsf P_6\sum_k [G,d_k]T_{ijk}
+4\mathsf P_6\sum_{k,l}F_{ijkl}d_kd_l.
\tag{10}
$$

Multiply by the two outer gradients and project to degree twelve. The left side is bounded by the $E$ block in (9). Since $[G,d]=-2Hd$, the first right-hand term is a fork tensor and has the bound just proved. The last term is a nonzero fixed multiple of the star tensor $\mathsf P_{12}\sum F_{ijkl}d_id_jd_kd_l$. This proves (8) for the star. Every physical reordering here is within the total top-degree projection. Bounded Gaussian projection transfers these bounds to $W_t$.

### A central lift for the isolated vertex

Define the Hermitian pure-sixth-chaos operator

$$
\mathcal F_t=\Pi_6\frac{\{G,W_t\}}2.
\tag{11}
$$

It has the same degree-sixteen component as $\Pi_6\mathsf P_{16}(G\mathcal W_t)$. Its possible Clifford degrees are eight, twelve, and sixteen. We claim

$$
\|P_A\mathcal F_tP_A\|_{L^2(\mathrm{op})}
=O_A(L^{-3/2}).
\tag{12}
$$

The unprojected anticommutator has central norm at most $A\|W_t\|$. Because $W_t$ is pure fifth Gaussian chaos, its product with $G$ has only Gaussian degrees six and four. The fourth-chaos cross contraction is $O_{L^2}(L^{-2})$ globally, as follows.

The exterior $G$ must pair with one of the five fields in the connected tree. If the four residual fields have $c$ components, the paired quartet meets every component and has at most $4-c$ fresh labels. Its normalized four-field multiplier is therefore $O(L^{-c})$. At Clifford degree sixteen the graph consists of four isolated vertices: the bound is $O(L^{-4})\|G^4\|_{L^2}=O(L^{-2})$. At degree twelve the nonzero graphs are a two-edge path plus an isolated vertex, and a double edge plus two isolated vertices. Their bounds are respectively $O(L^{-2})\|GV\|_{L^2}=O(L^{-2})$ and $O(L^{-3})\|RG^2\|_{L^2}=O(L^{-5/2})$. At degree eight the [four-vertex graph bounds](sixth-fourth-chaos-operator.md) give $O(L^{-5/2})$ or smaller with these multipliers. No lower Clifford degree occurs in the product of grades four and twelve. Subtracting this fourth-chaos term proves (12).

The lift introduces negligible lower Clifford components after multiplication by its $O(L^{-2})$ invariant coefficient. At degree twelve, multiplication of the five-vertex tree by the external $G$ uses two cross contractions and creates a connected six-vertex, six-edge graph. The [new residual graph certificate](eighth-sixth-residual-graph.md) gives ordinary or grouped score at least five for every such graph, hence

$$
\|\mathsf P_{12}\mathcal F_t\|_{L^2}=O(L^{-2}).
\tag{13}
$$

At degree eight there are four cross contractions, giving a connected six-vertex, eight-edge graph. The same note supplies score at least six, hence

$$
\|\mathsf P_8\mathcal F_t\|_{L^2}=O(L^{-5/2}).
\tag{14}
$$

Thus replacing each $O(L^{-2})$ multiple of $\Pi_6\mathsf P_{16}(G\mathcal W_t)$ by its full lift (11) creates only $O(L^{-4})$ lower-degree errors and gives a central contribution $O_A(L^{-7/2})$.

### Remaining degree-sixteen component

All other nonzero component partitions have the bounds below. Norms refer to the highest Gaussian chaos of each component before multiplication; the final sixth-chaos projection is bounded on every fixed moment.

| Component structure | Component count | Product norm | Multiplier | Contribution |
| --- | ---: | ---: | ---: | ---: |
| Four-vertex, four-edge component and two isolated vertices | 3 | $O(L^{-1/2})$ | $O(L^{-3})$ | $O(L^{-7/2})$ |
| Three-vertex path, double edge, and isolated vertex | 3 | $O(L^{-1/2})$ | $O(L^{-3})$ | $O(L^{-7/2})$ |
| Three-vertex, four-edge component and three isolated vertices | 4 | $O(L^{1/2})$ | $O(L^{-4})$ | $O(L^{-7/2})$ |
| Two double edges and two isolated vertices | 4 | $O(1)$ | $O(L^{-4})$ | $O(L^{-4})$ |
| Fourfold edge and four isolated vertices | 5 | $O(1)$ | $O(L^{-5})$ | $O(L^{-5})$ |

The first row uses the connected four-edge norm $O(L^{-3/2})$ and two factors $G$. The second uses $V$, $R$, and $G$. For the third, a three-field, degree-four tensor has highest-chaos Hilbert–Schmidt norm $O(L^{-2})$, hence operator norm $O(L^{-1})$ by the degree-four coefficient inequality; the isolated factors cost $L^{3/2}$. The fourth uses $R^2G^2$. In the last row the fourfold edge is a multiple of $q-1$, whose norm is $O(L^{-2})$, cancelling the $O(L^2)$ cost of $G^4$. Components with an odd parallel-edge pair vanish and exhaust the omitted partitions.

Together with (7) and the lifts, this isolates the only leading degree-sixteen tensor as $3840L^{-2}\Pi_6\mathsf P_{16}(V^2)$.

## Clifford degree twelve

The connected six-vertex residual graph has six edges. The [new finite graph proof](eighth-sixth-residual-graph.md) treats all $25$ isomorphism classes: $18$ have ordinary score six, and six more reach six after pendant $C$ grouping. Their normalized sixth-chaos norms are $O(L^{-5/2})$, and the multiplier (3) is $O(L^{-1})$.

The unique remaining graph has a degree-four fork attached to a doubled-edge cycle and has score five. Its canonical union has eighteen labels. For each possible leading paired quartet $K=\{x,18,19,20\}$, $0\le x<18$, its exact current coefficient is zero, separately at every root. Hence its multiplier improves from $O(L^{-1})$ to $O(L^{-2})$; its $O(L^{-2})$ normalized tensor norm then contributes $O(L^{-4})$. This is a coefficient cancellation, not an assumption that a deficient graph is absent.

The disconnected cases also have the required gain:

| Nonzero component structure | Product norm | Multiplier | Contribution |
| --- | ---: | ---: | ---: |
| Five vertices with six edges, and isolated $G$ | $O(L^{-3/2})$ | $O(L^{-2})$ | $O(L^{-7/2})$ |
| Four vertices with four edges, and a double edge | $O(L^{-2})$ | $O(L^{-2})$ | $O(L^{-4})$ |
| Three-vertex path and three vertices with four edges | $O(L^{-3/2})$ | $O(L^{-2})$ | $O(L^{-7/2})$ |
| Two three-vertex, three-edge components | $O(L^{-2})$ | $O(L^{-2})$ | $O(L^{-4})$ |
| Four vertices with six edges, and two isolated vertices | $O(L^{-1})$ | $O(L^{-3})$ | $O(L^{-4})$ |
| Three-vertex path, fourfold edge, and isolated vertex | $O(L^{-2})$ | $O(L^{-3})$ | $O(L^{-5})$ |
| Three vertices with four edges, double edge, and isolated vertex | $O(L^{-1})$ | $O(L^{-3})$ | $O(L^{-4})$ |
| Three double edges | $O(L^{-3/2})$ | $O(L^{-3})$ | $O(L^{-9/2})$ |
| Three vertices with six edges, and three isolated vertices | $O(L^{-3/2})$ | $O(L^{-4})$ | $O(L^{-11/2})$ |
| Fourfold edge, double edge, and two isolated vertices | $O(L^{-3/2})$ | $O(L^{-4})$ | $O(L^{-11/2})$ |

The first row uses the new five-vertex, six-edge score certificate, giving normalized norm $O(L^{-2})$ before the isolated $G$. A three-vertex, three-edge component is either a zero triangle or a fixed multiple of $\mathsf P_6[G,R]$; the retained [commutator bound](sixth-second-degree-remainder.md) is $O(L^{-1})$. A four-field degree-four component has highest-chaos norm $O(L^{-2})$ by the coefficient count, and a three-field scalar component has norm $O(L^{-3})$. The remaining rows use the same $R$, $V$, $q-1$, and four-vertex graph estimates already stated. Odd parallel-edge components vanish. These alternatives exhaust the component-size partitions of six vertices with six edges and maximum degree four.

It follows that

$$
\boxed{\|\mathsf P_{12}\Pi_6Q_4\|_{L^2(\mathrm{op})}=O(L^{-7/2}).}
\tag{15}
$$

## Clifford degree eight and below

At degree eight a connected graph has six vertices and eight edges. The [new score certificate](eighth-sixth-residual-graph.md) covers $159$ isomorphism classes and gives score at least six in every case. Its normalized tensor norm is $O(L^{-5/2})$; multiplying by $O(L^{-1})$ from (3) gives $O(L^{-7/2})$.

For a disconnected degree-eight graph, $c\ge2$ improves the multiplier to $O(L^{-2})$. Every normalized six-field degree-eight tensor has highest-chaos Hilbert–Schmidt norm $O(L^{-4})$: its quartet union has at most sixteen labels, and its coefficient is $O(M^{-3})$. The supplied even-degree coefficient inequality therefore gives operator norm $O(L^{-2})$. The disconnected contribution is $O(L^{-4})$. Consequently

$$
\boxed{\|\mathsf P_8\Pi_6Q_4\|_{L^2(\mathrm{op})}=O(L^{-7/2}).}
\tag{16}
$$

The [general low-grade count](current-wick-component.md) gives

$$
\|\mathsf P_0\Pi_6Q_4\|_{L^2}=O(L^{-7}),\qquad
\|\mathsf P_4\Pi_6Q_4\|_{L^2}=O(L^{-5}).
\tag{17}
$$

All these estimates are on the full spin space.

## Completion and limit

The degree-sixteen analysis, the central lifts (11), and (15)–(17) prove

$$
P_A\Pi_6Q_4P_A
=3840L^{-2}P_A\Pi_6\mathsf P_{16}(V^2)P_A
+O_{L^2(\mathrm{op}),A}(L^{-7/2}).
$$

The retained [odd-current square reduction](odd-tree-square-reduction.md) is

$$
\|V^2-\Pi_6\mathsf P_{16}(V^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
$$

Its substitution costs only $O(L^{-4})$ and proves (1). The $O(L^{-3})$ error in the coefficient (7) also costs $O(L^{-4})$, since $\|V^2\|_{L^2}=O(L^{-1})$.

This closes the sixth Gaussian chaos up to one explicit positive square. It is the same full-column quantity already isolated by the cubic sixth-transfer calculation. The exact coefficient does not prove that the square is nonzero in a central eigenstate, and the trace scale of that square does not prove its uniform central smallness. A separate central-column estimate is still needed to turn the resulting eighth-current identity into a scalar concentration theorem.
