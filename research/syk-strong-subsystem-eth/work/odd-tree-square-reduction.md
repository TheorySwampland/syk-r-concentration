# Top-degree reduction of the odd-current square

Status: the pure sixth Gaussian chaos of the odd-current square has a strong full-space gain in every Clifford degree below sixteen. Its degree-sixteen component remains at the known $O(L^{-1})$ square scale. The independent Gaussian derivative-frame estimate in [odd-current-lower-chaos-square.md](odd-current-lower-chaos-square.md) bounds all lower Gaussian chaoses by $O(L^{-2})$ and gives the combined reduction below. These are operator estimates; no energy substitution is made inside a Clifford projection. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use the normalization and derivative conventions of [odd-transfer-current.md](odd-transfer-current.md), and set

$$
V=V_8=-2\mathsf P_8\sum_{i,j}d_iH_{ij}d_j,
\qquad
\mathcal T_{16}=\Pi_6\mathsf P_{16}(V^2).
\tag{1}
$$

Here $V$ is Hermitian, has pure third Gaussian chaos and pure Clifford degree eight, and the two projections commute.

## Quantitative reduction

For every fixed finite $p\ge2$,

$$
\boxed{\qquad
\|V^2-\mathcal T_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
\qquad}
\tag{2}
$$

The sixth-chaos estimates proved here are

$$
\begin{aligned}
\|\Pi_6\mathsf P_{12}(V^2)\|_{L^p(\mathrm{op})}&=O_p(L^{-5/2}),\\
\|\Pi_6\mathsf P_8(V^2)\|_{L^p(\mathrm{op})}&=O_p(L^{-3}),\\
\|\Pi_6\mathsf P_4(V^2)\|_{L^p(\mathrm{op})}
+\|\Pi_6\mathsf P_0(V^2)\|_{L^p(\mathrm{op})}&=O_p(L^{-7/2}).
\end{aligned}
\tag{3}
$$

The [lower-chaos derivative frame](odd-current-lower-chaos-square.md) supplies

$$
\|\Pi_k(V^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2}),
\qquad k=0,2,4.
\tag{4}
$$

Equations (3)–(4) prove (2), since the real Hermitian even operator $V^2$ has only Clifford degrees $0,4,8,12,16$ and Gaussian chaoses $0,2,4,6$.

Consequently the precise remaining central-column problem is

$$
\sup_{|E|\le R}\|L P_E\mathcal T_{16}P_E\|\longrightarrow0.
\tag{5}
$$

Indeed, (2) changes the left side of (5) by $O_{L^p}(L^{-1})$ when $\mathcal T_{16}$ is replaced by $V^2$, uniformly over all spectral compressions. Positivity then gives $\|P_EV^2P_E\|=\|VP_E\|^2$. This reduction preserves the full column $VP_E$; it does not replace it by $P_EVP_E$ or assert coherence between distinct exact energies.

## Contraction graph

Each occurrence of $V$ in (1) is the exterior product of three quartic derivative tensors joined along a two-edge path. Its primitive Clifford degrees are $3,2,3$, so the product has degree eight. The square contains two such paths, with vertex labels $0$–$1$–$2$ and $3$–$4$–$5$.

The degree-$16-2r$ component of their product is a fixed linear combination of contractions with $r$ additional cross edges. This follows from the fixed-degree Clifford product formula, or by applying $r$ exterior derivatives to each factor and pairing their derivative indices. Distributing those derivatives over the three primitive factors gives exactly the cross-edge description, with fixed numerical coefficients and signs. Only even $r$ survive the Hermitian square. A primitive quartic vertex receiving more than four derivatives vanishes.

Thus each graph has the two fixed path edge sets, $r\in\{0,2,4,6,8\}$ cross edges chosen with repetition from the nine pairs joining the two paths, and every vertex degree at most four. The total number of edges is $4+r$, and the total primitive Clifford degree is

$$
24-2(4+r)=16-2r.
$$

The final Clifford projection therefore retains precisely the exterior product. Physical primitive factors may be reordered with their fixed graded signs inside that projection. No reordering of their lower-degree products is used.

## Sparse-slot ordering certificate

Remove one vertex $v$ of original degree $a$. Order the other five vertices by $\sigma$. At a vertex $j$, let $i_j$ count its edges to vertices processed earlier, with multiplicity, and let $d_j$ be its original degree, including any edge to $v$. Define

$$
s(v,\sigma)=\sum_{j\ne v}\min(i_j,d_j-i_j).
\tag{6}
$$

The exact exhaustive certificate is [odd_tree_square_graph.py](odd_tree_square_graph.py); all maximizing witnesses are retained in [odd-tree-square-graph.json](odd-tree-square-graph.json). It enumerates all multisets of the prescribed cross edges, discards only degree-greater-than-four cases, and maximizes $a+s$ over the six removed vertices and the $5!$ orders.

| Cross-edge count $r$ | Clifford degree | Labelled graph count | Minimum certified $a+s$ |
| --- | --- | --- | --- |
| $0$ | $16$ | $1$ | $3$ |
| $2$ | $12$ | $45$ | $6$ |
| $4$ | $8$ | $314$ | $7$ |
| $6$ | $4$ | $399$ | $8$ |
| $8$ | $0$ | $35$ | $8$ |

The computation is finite and dimension independent. It makes no random sample or asymptotic fit. Reproduce it with

```sh
uv run --no-project python research/syk-strong-subsystem-eth/work/odd_tree_square_graph.py
```

## Operator bound from the certificate

The [quartic derivative tensor estimate](sixth-middle-graph-bound.md) gives, in every fixed moment, for a tensor of derivative arity $d$ flattened with $i$ incoming indices,

$$
\|\partial^dG\|_{i\mid d-i,L^q(\mathrm{op})}
\le C_qL^{-\min(i,d-i)/2}.
\tag{7}
$$

After assigning independent Gaussian copies to the six quartic vertices, process the remaining five vertices in the chosen order, leaving the $a$ indices incident to $v$ as boundary outputs. A vertex consumes its incoming auxiliary indices and creates its remaining indices. Composition of these actual tensor maps, with only unitary auxiliary permutations, gives a boundary column $B_{\boldsymbol b}$ satisfying

$$
\|B\|_{L^q(\mathrm{op\ column})}\le C_qL^{-s/2}.
\tag{8}
$$

There is no auxiliary trace or hidden factor from an auxiliary dimension. Factors in disconnected components create and then consume their own auxiliary indices.

Condition on those five independent fields. The remaining vertex contributes a Gaussian series whose coefficient for the quartet $I$ is a sum of at most $24$ terms

$$
A_I=M^{-1/2}\Gamma_{\rm free}B_{\boldsymbol b},
\qquad M=\binom L4.
$$

There are $a$ boundary labels and $4-a$ free Clifford labels. Put the free Clifford factor on the left under the final top-degree projection. Finite-term Cauchy–Schwarz and extension of positive sums give

$$
\left\|\sum_I A_I^\dagger A_I\right\|
\le \frac{CL^{4-a}}M\left\|\sum_{\boldsymbol b}B_{\boldsymbol b}^\dagger B_{\boldsymbol b}\right\|.
\tag{9}
$$

Every coefficient after the final degree-$16-2r$ projection is Hermitian: its Clifford coefficients are real and that degree is a multiple of four. Complete boundedness of fixed-degree Clifford projection therefore turns the column variance (9) into the full Hermitian Gaussian-series variance. The conditional matrix Gaussian estimate costs $O(\sqrt L)$, since the logarithm of the spin dimension is $O(L)$. Equations (8)–(9) yield

$$
\|\mathsf P_{16-2r}\mathcal I_{\rm decoupled}\|_{L^p(\mathrm{op})}
\le C_pL^{(1-a-s)/2}.
\tag{10}
$$

The exact sixth-chaos decoupling identity transfers this estimate back to the coupled Wick tensor with a fixed factor. Explicitly, for six independent standard Gaussian fields $g_1,\ldots,g_6$ and $z=(g_1+\cdots+g_6)/\sqrt6$,

$$
\mathbb E[\mathcal I(g_1,\ldots,g_6)\mid z]
=6^{-3}\Pi_6\mathcal I(z,\ldots,z).
$$

Conditional Gaussian covariance gives this identity term by term, and Jensen applies in every finite $L^p$. Substituting the certificate minima into (10) proves (3).

## Remaining tensor

For $r=0$, the graph is exactly two disconnected three-vertex paths. The same argument has $a+s=3$ and gives only

$$
\|\mathcal T_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-1}).
\tag{11}
$$

This agrees with the known global $\|V\|=O(L^{-1/2})$ scale. Equation (2) shows that lower Gaussian chaoses and lower Clifford grades cannot be the source of a failure to gain another half-power in the central column. Any proof using this Gram decomposition must control the exact degree-sixteen, sixth-Gaussian-chaos disconnected tree tensor after central compression, or obtain a cancellation that acts on that tensor before taking its operator norm. The trace estimate for $V^2$ and the fact that $\mathcal T_{16}$ is traceless do not provide such a bound.
