# Fourth-chaos operator bound for the sixth current

Status: the fourth Gaussian chaos of $Q_3$ is negligible after multiplication by $L^2$ and compression to a fixed broad central band. The proof closes the connected degree-eight contraction graphs by Gaussian decoupling and a sparse derivative frame, bounds every disconnected graph, and combines these estimates with the preceding degree-twelve lift. The sixth Gaussian chaos remains separate. The new derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. Retain $M=\binom L4$, $R=\mathsf P_4(G^2)$, $H_{ij}=\partial_j\partial_iG$, $T_{ijk}=\partial_k\partial_j\partial_iG$, and the scalar fourth derivative $F_{ijkl}=\partial_l\partial_k\partial_j\partial_iG$. Clifford and Gaussian projections are denoted $\mathsf P_s$ and $\Pi_k$.

## Statement

For every fixed $R_0<\infty$ and $P_{R_0}=\mathbf1_{[-R_0,R_0]}(G)$,

$$
\boxed{\quad
\|L^2P_{R_0}(\Pi_4Q_3)P_{R_0}\|_{L^2(\Pr;\mathrm{op})}
=O_{R_0}(L^{-1/2}).
\quad}
\tag{1}
$$

The principal new full-space estimate is

$$
\boxed{\qquad
\|\mathsf P_8\Pi_4Q_3\|_{L^2(\Pr;\mathrm{op})}
=O(L^{-5/2}).
\qquad}
\tag{2}
$$

This does not assert full-space decay for the degree-twelve component; its centrally negligible lift is used explicitly.

## Four-edge invariant classification

After one Gaussian pair is contracted in the degree-six current, the fourth-chaos coefficient is an orthogonally covariant symmetric fourth-degree polynomial in a four-form, with alternating Clifford degree eight as output. Of the sixteen unpaired input indices, eight remain as output and eight are paired into four metric contractions. Pairing two indices within the same four-form gives zero. Hence the possible contraction tensors are loop-free multigraphs with four vertices, four edges, and vertex degree at most four.

The graph classification includes repeated numerical labels through its tensor contractions; one must not separately discard such configurations. No Levi-Civita tensor enters the construction.

For each nonzero graph tensor choose distinct labels for its edges and for its eight free output slots. This gives four quartets with precisely the prescribed pair-intersection graph. Every nonzero contraction on this label pattern must follow those edges. Consequently its coefficient extracts that invariant with a nonzero integer normalization independent of $L$. A graph whose symmetry reverses the sign of this canonical coefficient is the zero tensor. This makes the following component-dependent coefficient bound legitimate without an ill-conditioned invariant-basis inversion.

Let $c$ be the number of connected components in the residual graph. In $Q_3$, the two rooted nested-commutator branches form one connected intersection graph. The contracted quartet must therefore meet all $c$ residual components. It has at most $4-c$ fresh labels. Its summed coefficient is bounded by $CL^{4-c}M^{-3}$. A normalized four-form graph has coefficient scale $M^{-2}$, so its multiplier in $\mathsf P_8\Pi_4Q_3$ is bounded by

$$
\boxed{\qquad C L^{4-c}/M=O(L^{-c}).\qquad}
\tag{3}
$$

There are only finitely many graphs. Wick multiplicities, root choices, tensor orientations, and quartet orderings cost fixed constants. The same bound covers the graph with a fourfold edge, where the two identical quartets give a repeated Gaussian index: the remaining three components must still be joined by the contracted quartet.

The fresh [degree-eight count](sixth-fourth-chaos-lift.md) confirms that the same-end-pendant and chain graphs have nonzero leading coefficients; the proof below retains both rather than inferring their absence.

## Elementary Gaussian decoupling

For a fixed operator-valued four-linear form $\mathcal T$, let $g_1,\ldots,g_4$ be independent standard Gaussian coefficient vectors and set $g=(g_1+\cdots+g_4)/2$. Conditional Gaussian moments give

$$
\mathbb E[\mathcal T(g_1,g_2,g_3,g_4)\mid g]
=\frac1{16}\Pi_4[\mathcal T(g,g,g,g)].
$$

Indeed, conditional means are $g/2$ and conditional cross covariances are $-I/4$; the resulting fourth conditional moment is exactly the fourth Wick polynomial divided by $16$. Jensen's inequality implies

$$
\|\Pi_4\mathcal T(g,g,g,g)\|_{L^2(\mathrm{op})}
\le16\|\mathcal T(g_1,g_2,g_3,g_4)\|_{L^2(\mathrm{op})}.
\tag{4}
$$

Thus each graph can be bounded after assigning an independent quartic Gaussian copy to each vertex. This retains the coupled Wick coefficient and uses a dimension-independent constant.

For the outer Gaussian factor, the rectangular matrix Gaussian-series inequality supplies a factor $C\sqrt{\log(2d)}=O(\sqrt L)$ times the larger row/column variance square root. Fixed Clifford projections are completely bounded on fixed-degree polynomials, so they cost only fixed constants.

## Derivative input

The established Jacobian, quartic-square, and third-derivative Gram estimates give, in every fixed moment,

$$
\begin{gathered}
\|d_{\rm col}\|=\|d_{\rm row}\|=O(1),\qquad
\|H\|=O(L^{-1/2}),\\
\left\|\sum_{ij}H_{ij}^\dagger H_{ij}\right\|
=\left\|\sum_{ij}H_{ij}H_{ij}^\dagger\right\|=O(1),\\
\|T_{(i,j),k}\|=O(L^{-1/2}).
\end{gathered}
\tag{5}
$$

All tensor index permutations needed below change only a sign, and adjoints handle the rectangular orientation. The $H$ entries are anti-Hermitian; $T$ entries are Hermitian. In a decoupled expression the same estimates apply to each independent copy.

## Connected graph

There are five connected graphs. Each has the following fourth-chaos operator bound:

$$
\|\Pi_4\mathcal I_{\rm connected}\|_{L^2(\mathrm{op})}
=O(L^{-3/2}).
\tag{6}
$$

Combined with its $O(L^{-1})$ coefficient in (3), this gives $O(L^{-5/2})$.

### Four-cycle and triangle

The four-cycle is $\mathsf P_8\operatorname{Tr}_{\rm aux}H^4$, up to a fixed numerical factor. Its $O(L^{-3/2})$ fourth-chaos norm is the established cycle estimate in [fourth-chaos-operator.md](fourth-chaos-operator.md).

The triangle with a pendant is zero. At top Clifford degree its two adjacent quadratic factors form the auxiliary-symmetric degree-four part of $H^2$, whereas the third derivative attached to them is antisymmetric in those two indices. Contracting the symmetric and antisymmetric tensors gives zero. This is an algebraic cancellation, not a probabilistic estimate.

### Double edge with both pendants at one endpoint

The tensor is, up to signs and normalization,

$$
\mathsf P_8\sum_{i,j,k,l}F_{ijkl}H_{ij}d_kd_l.
\tag{7}
$$

Decouple the four vertices and condition on the copies supplying $H,d,d$. The remaining $F$ is a scalar Gaussian four-form. Each outer coefficient is a sum of at most $24$ terms of the form
$M^{-1/2}H_{ij}d_kd_l$.
Finite-term Cauchy–Schwarz and positive summation show that both variance orientations are bounded by

$$
\frac C M
\left\|\sum_{ij}H_{ij}^\dagger H_{ij}\right\|
\|d_{\rm col}^{(3)}\|^2\|d_{\rm col}^{(4)}\|^2
=O_{L^1}(L^{-4}).
\tag{8}
$$

For the row square, sum $k,l$ first and then $i,j$; for the column square, sum $i,j$ first and then $k,l$. The respective Hermitian/anti-Hermitian entry types make the needed row and column sums equal. The Gaussian-series factor $\sqrt L$ gives $O(L^{-3/2})$ in $L^2$. Equation (4) transfers the bound to the coupled fourth chaos.

### Double edge with an attached two-edge chain

The tensor is

$$
\mathsf P_8\sum_{i,j,k,l}T_{ijk}H_{ij}H_{kl}d_l.
\tag{9}
$$

Choose the first $T$ as the outer Gaussian copy and define, using the other two relevant copies,

$$
b_k=\mathsf P_5\sum_lH_{kl}^{(3)}d_l^{(4)}.
$$

At total degree eight only this degree-five component contributes. Each $b_k$ is Hermitian, and bounded degree projection gives

$$
\|b_{\rm col}\|=\|b_{\rm row}\|
\le C\|H^{(3)}\|\|d_{\rm col}^{(4)}\|
=O(L^{-1/2}).
$$

The outer coefficient has at most $24$ terms
$M^{-1/2}H_{ij}^{(2)}\gamma_a b_k$.
After finite-term Cauchy–Schwarz, extend the positive sums to all $i,j,k,a$. The free Majorana label $a$ costs $L$. Using (5), both row and column variances are bounded by

$$
\frac {CL}{M}
\left\|\sum_{ij}(H_{ij}^{(2)})^\dagger H_{ij}^{(2)}\right\|
\|b_{\rm col}\|^2
=O_{L^1}(L^{-4}).
\tag{10}
$$

The outer Gaussian estimate and (4) prove (6) for this graph.

### Double edge with opposite pendants

The tensor is

$$
\mathsf P_8\sum_{i,j,k,l}T_{ijk}T_{ijl}d_kd_l.
\tag{11}
$$

Choose the first $T$ as outer noise and put
$b_{ij}=\mathsf P_4\sum_lT_{ijl}^{(2)}d_l^{(4)}$.
The entries of $b$ are Hermitian and its pair-indexed column and row norms are $O(L^{-1/2})$ by (5). The remaining third-copy gradient column has norm $O(1)$.

Each outer coefficient is a bounded sum of
$M^{-1/2}b_{ij}\gamma_a d_k^{(3)}$,
up to a sign from top-degree reordering. Summing both variance orientations gives
$(CL/M)\|b_{\rm col}\|^2\|d_{\rm col}^{(3)}\|^2=O_{L^1}(L^{-4})$.
This proves (6). No estimate of a coupled product is obtained by pretending its factors are independent; independence is introduced only through the exact decoupling inequality (4).

## Disconnected graph

The remaining possibilities are exhausted by component sizes $2+2$, $3+1$, and $2+1+1$.

For $2+2$, edge multiplicities $1+3$ give zero, since a single or triple contraction of two identical four-forms is an odd exterior square. Multiplicities $2+2$ give a fixed multiple of $\mathsf P_8(R^2)$. Its fourth-chaos norm is $O(L^{-1})$, by $\|R\|_{L^4(\mathrm{op})}=O(L^{-1/2})$ and bounded Gaussian chaos projection. Its coefficient is $O(L^{-2})$, so the contribution is $O(L^{-3})$.

For $3+1$, the connected three-vertex component has four edges, with edge multiplicities $(3,1,0)$, $(2,2,0)$, or $(2,1,1)$, up to permutation. Its output is a cubic-Gaussian Clifford-degree-four polynomial $Z_4$. In its third chaos, each coefficient is a bounded multiple of $M^{-3/2}$, and the three-quartet union has at most $(12+4)/2=8$ labels. Hence

$$
\|\Pi_3Z_4\|_{L^2(\mathrm{HS},\tau)}=O(L^{-2}),
\qquad
\|\Pi_3Z_4\|_{L^4(\mathrm{op})}=O(L^{-1}).
$$

The second estimate uses the deterministic degree-four coefficient bound and fixed-chaos Hilbert-space hypercontractivity. The isolated vertex contributes one $G$, with $\|G\|_{L^4(\mathrm{op})}=O(\sqrt L)$. Thus the fourth-chaos degree-eight product is $O(L^{-1/2})$ in operator $L^2$. Its coefficient is $O(L^{-2})$, yielding $O(L^{-5/2})$.

For $2+1+1$, four parallel edges give a multiple of $qG^2$ at output degree eight. Its exact fourth-chaos part is

$$
\Pi_4(qS_8)=(q-1-4/M)S_8,\qquad S_8=\mathsf P_8(G^2).
$$

Since $q-1=O_{L^p}(L^{-2})$ and $\|S_8\|_{L^p(\mathrm{op})}=O(L)$, its norm is $O(L^{-1})$. The three-component coefficient in (3) is $O(L^{-3})$, so this contribution is $O(L^{-4})$.

All disconnected contributions therefore satisfy the scale needed in (2).

## Completion with the degree-twelve lift

The [degree-twelve calculation](sixth-fourth-chaos-lift.md) supplies a Hermitian pure-fourth-chaos operator $E_L$ satisfying

$$
\mathsf P_{12}E_L=\mathsf P_{12}\Pi_4Q_3,\qquad
\|P_{R_0}E_LP_{R_0}\|_{L^2(\mathrm{op})}=O_{R_0}(L^{-5/2}).
$$

Its possible degree-eight subtraction causes no new problem. The relevant factor is
$F_4=\Pi_4\{G,V_8\}/2$, with
$V_8=\mathsf P_8\sum_i d_ix_i$.
The three quartets in $V_8$ form a connected two-edge path. Multiplication by the external $G$ followed by projection to degree eight adds exactly two cross contractions, joining that fourth vertex to the existing component. Therefore $\mathsf P_8F_4$ is a fixed linear combination of the connected four-edge graph tensors above, with dimension-independent coefficients. Equation (6) gives

$$
\|\mathsf P_8F_4\|_{L^2(\mathrm{op})}=O(L^{-3/2}),
\qquad
\|\mathsf P_8E_L\|_{L^2(\mathrm{op})}=O(L^{-7/2}).
$$

The scalar and degree-four components of $\Pi_4Q_3$ are already controlled in [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md), and those of the lift are smaller. Combining these bounds, (2), and the broad-central lift proves (1).

This closes the fourth Gaussian chaos without replacing it by its scalar mean. Together with the second- and sixth-chaos estimates, it proves the [uniform central sixth-current concentration theorem](sixth-current-concentration.md).
