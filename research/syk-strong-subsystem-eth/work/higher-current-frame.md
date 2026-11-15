# Higher current graph structure and a grouped frame repair

Status: an exact graph formula identifies when the existing single-slot tensor product bound loses a power of the system size. A rooted-tree coefficient formula explains why a surviving eighth-current graph has this deficit. For that explicit graph, partial Gaussian decoupling preserves a same-disorder commutator block and recovers the required operator-norm gain. These are forward structural results, not an all-order current concentration theorem or a strong-ETH proof. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The derivative tensor bounds and Gaussian frames are the retained inputs from [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md) and [fourth-chaos-operator.md](fourth-chaos-operator.md). The new eighth-order enumeration is retained separately in [eighth_current_frame.py](eighth_current_frame.py) and [eighth-current-frame.json](eighth-current-frame.json).

## Exact score of a unicyclic graph

Let $\mathcal G$ be a connected loopless unicyclic multigraph with $n$ vertices, $n$ edges and maximum degree four. A parallel-edge cycle of length two is permitted. Let $B$ be its number of degree-three or degree-four vertices, and let $C$ count those vertices lying on the unique cycle.

For a removed vertex $v$ and an ordering $\sigma$ of the other vertices, let $i_j$ count edges from $j$ to earlier vertices in that ordering. Edges incident to $v$ are boundary outputs and are not counted in $i_j$. Define

$$
\mathfrak s(v,\sigma)
=d_v+\sum_{j\ne v}\min(i_j,d_j-i_j).
$$

Then

$$
\boxed{\max_{v,\sigma}\mathfrak s(v,\sigma)
=n-B+\min(2,C).}
\tag{1}
$$

Equivalently, the deficit from the full score $n$ is

$$
B-C+\max(C-2,0).
$$

It counts all branch vertices off the cycle and all cycle branches beyond the first two. In particular, the full score is available precisely when every branch lies on the cycle and there are at most two.

### Lower bound for the deficit

Complete $\sigma$ by placing $v$ last, and orient every edge forward. This is an acyclic orientation with $v$ a sink. Since $\sum_{j\ne v}i_j=n-d_v$,

$$
n-\mathfrak s(v,\sigma)
=\sum_{j\ne v}(2i_j-d_j)_+.
\tag{2}
$$

The unicyclic handshake identity is $n_1=n_3+2n_4$, so the number of odd-degree vertices is $2B$. Consequently

$$
n-\mathfrak s(v,\sigma)
=B-\left\lceil\frac{d_v}{2}\right\rceil+T,
\qquad
T=\frac12\sum_{j\ne v}
\bigl(|2i_j-d_j|-(d_j\bmod2)\bigr)\ge0.
\tag{3}
$$

This gives the lower deficit bound $B-2$ whenever $C\ge2$.

If $C=1$, and $d_v\le2$, (3) gives the stronger bound $B-1$. If instead $d_v\ge3$, an acyclic orientation of the unique cycle has a cycle source and a distinct cycle sink. At least one is a degree-two vertex different from $v$, because the cycle has only one branch vertex. This vertex contributes one to $T$, again giving $B-1$.

If $C=0$, there are no attached trees: their attachment would itself be a cycle branch. Thus $B=0$ and the graph is a pure cycle. Equation (2) supplies the remaining lower bound zero.

### Attaining the bound

When $C\ge2$, choose two cycle branches $w\ne v$ and orient both cycle arcs from $w$ toward $v$. Orient all attachments at $v$ into $v$, making it a sink. At $w$, direct its one or two attachments into $w$; its imbalance is then minimal for its parity. Every other degree-three cycle vertex has one incoming and one outgoing cycle edge and may orient its attachment either way. At a degree-four cycle vertex, orient one attachment in and the other out. Every non-$v$ cycle vertex now contributes zero to $T$.

An attached tree can always be oriented with a prescribed direction on its edge to the cycle and with parity-minimal imbalance at all its vertices. Root the tree at that boundary. At each vertex, the parent-edge direction is already fixed; orient its child edges to make the total indegree either $\lfloor d/2\rfloor$ or $\lceil d/2\rceil$. Such a choice is always possible, including at a leaf, and proceed outward. The resulting orientation is acyclic. A topological ordering ending at $v$ therefore has $T=0$, giving deficit $B-2$.

When $C=1$, choose its branch as $v$ and a degree-two cycle vertex as $w$. The same construction gives $T=1$, arising only at $w$, and deficit $B-1$. For a pure cycle, delete any vertex and orient the remaining path; the full score is attained. This proves (1), including the two-cycle case.

## A coefficient formula from balanced tree cuts

Consider a pairwise-incidence configuration of $2r$ quartic supports. Each shared Majorana label occurs in exactly two supports and gives one edge; all other labels occur once. Suppose its graph is connected and unicyclic. Its Clifford output has degree $4r$. Write

$$
Q_r=\sum_i z_{r,i}^\dagger z_{r,i},
\qquad
z_{r,i}=-\frac12\operatorname{ad}_G^r\gamma_i.
$$

We describe the coefficient of the product of the $2r$ distinct Gaussian variables, before the normalization $\binom L4^{-r}$. A unique label cannot be the root $i$, since the other current factor would then be zero. A shared root label is an edge crossing between the two sets of $r$ quartets assigned to the current factors.

For one current factor, the first quartet must meet the root. Each later quartet must meet the current support oddly and therefore must attach to the previously inserted quartets. The selected induced graph is connected. The sum of these odd attachment counts has parity $r-1$; a connected induced unicyclic graph would have $r$ edges and is impossible. Hence each half must be a tree. The two crossing edges are therefore a two-edge cut of the unique cycle, and both resulting components must have size $r$.

Let $h(T,u)$ be the number of root-first connected orderings of a tree $T$ rooted at $u$. Equivalently, these are the linear extensions of its parent-before-child partial order. Interleaving the child subtrees gives

$$
h(T,u)=\frac{r!}{\prod_{x\in T}|T_x|},
\tag{4}
$$

where $T_x$ is the rooted descendant subtree at $x$. In each valid ordering every new quartet contributes its commutator factor two. Incomparable tree vertices have no edge and their quartic monomials commute, so all valid orderings have the same Clifford sign. The magnitude of the current coefficient is consequently $2^{r-1}h(T,u)$.

Fix an unordered balanced cycle cut with crossing edges $e,f$, and let $c$ be the cycle length. Its contribution to the full current coefficient is

$$
\boxed{
2^{2r-1}\epsilon_e
\left[h(T_1,u_e)h(T_2,v_e)
+(-1)^c h(T_1,u_f)h(T_2,v_f)\right],
}
\tag{5}
$$

with $\epsilon_e\in\{-1,1\}$ the fixed sign relative to the chosen Clifford output orientation. Sum (5) over the balanced cuts. The factor two includes the two ordered assignments of the halves.

To verify the relative sign, move the root from the $e$ endpoint to the $f$ endpoint in each tree. The forced order reverses exactly the edges on the two root-to-root paths. Their total length is $c-2$, and each reversal exchanges two anticommuting quartets. Hence the sign changes by $(-1)^{c-2}=(-1)^c$. Even cycles add the two root contributions; odd cycles subtract them. This explains cancellations that are invisible to the degree score alone, without asserting that every deficient graph cancels.

## A surviving eighth-current deficit

Take the eight-vertex graph with edges

$$
01,\ 12,\ 23,\ 45,\ 56,\ 67,\ 05,\ 16.
\tag{6}
$$

Its unique cycle is $0$–$1$–$6$–$5$–$0$. It has three branch vertices, all on that cycle, so (1) gives maximum score seven rather than eight. For example, remove vertex $5$ and use order
$(3,2,7,6,1,0,4)$; the score is seven.

There is exactly one balanced cycle cut: the halves are paths $0$–$1$–$2$–$3$ and $4$–$5$–$6$–$7$. Their root-order counts at the two crossing edges are $(1,3)$ and $(3,3)$. Equation (5) therefore gives absolute coefficient

$$
2^7(1\cdot3+3\cdot3)=1536.
\tag{7}
$$

The parent enumeration records the chosen supports, Clifford sign and an exhaustive ordering certificate for this example. It is an actual nonzero highest-current coefficient, not an arbitrary tensor chosen outside the current expansion.

The generic frame argument would give operator $L^2$ norm only $O(L^{-3})$ for this graph. The eighth-current scale requires $O(L^{-7/2})$ to gain a factor $L^{-1/2}$ below its leading $L^{-3}$ mean scale. Thus survival of the coefficient does not imply that the ungrouped score criterion is adequate.

## Partial Gaussian decoupling preserves a useful block

Full decoupling of every vertex needlessly separates the two factors in an actual commutator block. There is an exact alternative. Let $F_I(g)$ be operator-valued polynomials of ordinary Gaussian degree at most $n-1$, and let $g,g'$ be independent standardized Gaussian vectors. With $z=(g+g')/\sqrt2$,

$$
\boxed{
\mathbb E\left[\sum_Ig'_I(\Pi_{n-1}F_I)(g)\mid z\right]
=2^{-n/2}\Pi_n\left[\sum_I z_I F_I(z)\right].
}
\tag{8}
$$

This is the conditional expectation of an $n$th Gaussian-chaos tensor: each independent coordinate projects onto $z$ with coefficient $1/\sqrt2$. It also follows by differentiating the conditional Wick generating function

$$
\mathbb E\left[e^{s\cdot g-|s|^2/2}e^{t\cdot g'-|t|^2/2}\mid z\right]
=e^{(s+t)\cdot z/\sqrt2-|s+t|^2/4}.
$$

Conditional Jensen gives the corresponding operator $L^2$ bound with factor $2^{n/2}$. The remaining $n-1$ polynomial factors can all use the same Gaussian field. The projection $\Pi_{n-1}$ on their coefficient column has a dimension-independent norm for each fixed $n$, by the retained fixed-degree Ornstein–Uhlenbeck interpolation argument.

## The witness regains its missing half power

Let $d_i=\partial_iG$, $H_{ij}=\partial_jd_i$, $T_{ijk}=\partial_kH_{ij}$ and $C_{ij}=[G,H_{ij}]$. The normalized invariant tensor of (6) is, up to a fixed sign,

$$
\mathcal I(G)=\mathsf P_{16}
\sum_{a,b,c,d,e,f,g,h}
H_{ag}T_{abh}H_{bc}d_c d_d T_{deg}T_{efh}d_f.
\tag{9}
$$

Every physical reordering below is inside the top Clifford-degree projection. Set $u_b=\mathsf P_5\sum_cH_{bc}d_c$. The established bounds give

$$
\|d_{\rm col}\|_{L^p}=O_p(1),\quad
\|u_{\rm col}\|_{L^p}=O_p(L^{-1/2}),\quad
\|H\|_{L^p}=O_p(L^{-1/2}),\quad
\|C\|_{L^p}=O_p(L^{-1}).
\tag{10}
$$

The $1\mid2$ flattening of $T$ has norm $O_p(L^{-1/2})$. The exact commutator relation $C_{eh}=-2\mathsf P_4\sum_f d_fT_{ehf}$ identifies $\mathsf P_4\sum_fT_{efh}d_f=-C_{eh}/2$. Lower Clifford components cannot contribute to (9).

Expose only the Gaussian field at vertex $5$, namely $T_{deg}$, using (8) with $n=8$. Its remaining coefficient tensor has boundary indices $(d,e,g)$ and is a fixed multiple of

$$
B_{d,e,g}=\mathsf P_{15}
\sum_{a,b,h}H_{ag}C_{eh}T_{abh}u_b d_d.
\tag{11}
$$

Contract in the following operator order: create the $d$ boundary with $d_d$; create $b$ with $u_b$; apply $T$ from input $b$ to outputs $(a,h)$; apply $C$ from $h$ to $e$; and apply the transpose Hessian from $a$ to $g$. Auxiliary permutations are unitary. Equations (10) and fixed-moment Hölder give

$$
\boxed{\|(B_{d,e,g})\|_{L^2(\mathrm{op\ column})}=O(L^{-5/2}).}
\tag{12}
$$

The same bound holds after $\Pi_7$. This is the extra half power: the ungrouped tree estimate gives only $L^{-2}$. The coupled block $C$ supplies matrix norm $L^{-1}$.

The outer third derivative has one free Majorana label. Its sparse Gaussian coefficients are finite sums of $\binom L4^{-1/2}\gamma_\ell(\Pi_7B_{d,e,g})$, with at most $24$ assignments per quartet. After projection to Clifford degree sixteen they are Hermitian. Complete boundedness of this projection and the positive column sum therefore bound their variance by

$$
\frac{CL}{\binom L4}\,
\mathbb E\left\|\sum_{d,e,g}(\Pi_7B_{d,e,g})^\dagger
(\Pi_7B_{d,e,g})\right\|=O(L^{-8}).
$$

The Gaussian matrix-series estimate costs $\log(2^{L/2})=O(L)$, and (8) costs only a fixed constant. Hence

$$
\boxed{\|\Pi_8\mathcal I(G)\|_{L^2(\mathrm{op})}=O(L^{-7/2}).}
\tag{13}
$$

This proves the required decay for the explicit surviving score-seven graph. It does not prove it by assigning independent fields to the two constituents of $C$.

## A reusable pendant contraction

More generally, a degree-three derivative vertex with one pendant gradient leaf can be grouped into the same $C$ block, up to its fixed top-degree factor. Its two external auxiliary legs have column and row norms $O(L^{-1/2})$ and matrix norm $O(L^{-1})$. Thus a grouped vertex contributes score $1+\min(i,2-i)$, whereas an ordinary two-leg Hessian contributes $\min(i,2-i)$.

For disjoint such groups, partial decoupling can keep all the grouped factors in the common remaining Gaussian field. If an ungrouped outer vertex and an ordering of the reduced graph have the required weighted score, the same sparse variance argument applies. In particular, grouping pendant degree-three branches can repair deficits that the ungrouped product-frame bound cannot handle.

This is a sufficient rule with an explicit restriction on the exposed vertex. Degree-four branching, longer attached trees and possible cancellations between different graph tensors require their own arguments. Neither (1) nor (13) establishes that every surviving higher-current graph has a suitable grouped representation. The full eighth current, all-order current concentration and the original strong subsystem ETH target remain open.
