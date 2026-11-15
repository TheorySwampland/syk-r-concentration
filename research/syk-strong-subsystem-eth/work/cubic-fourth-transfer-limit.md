# Cubic fourth transfer limit

Status: the full fourth transfer moment of the cubic conjugation channel converges uniformly over all bounded-energy bath eigenspaces to $7680/L^2$. The proof combines the established current limit, the new second-degree calculation, and the third-degree remainder estimate below. It concerns the conditional covariance channel, not the realized cubic coupling or the original strong subsystem ETH proposition. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The [fourth-chaos operator estimate](fourth-chaos-operator.md) and the [second-degree calculation](second-degree-fourth-transfer.md) are used as inputs; their proofs are not repeated.

## Statement

Let $G$ be variance-one Gaussian quartic SYK on $L$ Majoranas, let $\Sigma_3$ average conjugation by all cubic Majorana monomials, and let $P_E=\mathbf1_{\{E\}}(G)$. For every fixed $R<\infty$,

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\left\|L^2P_E\Sigma_3((G-E)^4)P_E-7680P_E\right\|
=O_{\Pr,R}(L^{-1/2}).
\quad}
\tag{1}
$$

An empty supremum is zero. The estimate includes every vector in each eigenspace and both parity directions. It is not an assertion about arbitrary coherent vectors spanning different bath energies.

## Derivative input

Write $\mathcal N$ for Clifford degree and put

$$
d_i=\partial_iG,\quad H_{ij}=\partial_j\partial_iG,
\quad T_{ijk}=\partial_k\partial_j\partial_iG,
\quad x_i=[G,d_i],\quad C_{ij}=[G,H_{ij}].
$$

The $d_i,H_{ij}$ are anti-Hermitian; the $T_{ijk}$ are Hermitian. The derivative tensors are alternating in their indices. Subscripts ``col'' or ``row'' below mean an operator column or row containing all indicated entries. Let $q=\tau G^2$ and $R_4=\mathsf P_4(G^2)$. The existing estimates imply, jointly,

$$
\begin{gathered}
\|G\|=O_{\Pr}(\sqrt L),\qquad q=O_{\Pr}(1),\qquad
\|d_{\rm col}\|=\|d_{\rm row}\|=O_{\Pr}(1),\\
\|H\|=O_{\Pr}(L^{-1/2}),\qquad
\|H_{\rm col}\|=\|H_{\rm row}\|=O_{\Pr}(1),\\
\|x_{\rm col}\|=O_{\Pr}(L^{-1/2}),\qquad
\|C_{\rm col}\|=O_{\Pr}(L^{-1/2}).
\end{gathered}
\tag{2}
$$

Here $H$ is the auxiliary $L\times L$ block matrix, whereas $H_{\rm col}$ contains all its $L^2$ entries. The column bounds follow from $\sum_i d_i^\dagger d_i=4qI+2R_4$, $\operatorname{Tr}_{\rm aux}H^2=12qI+2R_4$, and $\|C_{\rm col}\|\le\sqrt L\|C\|$. The full operator bound for $G$ also follows directly from the Gaussian matrix-series bound with variance $I$ and spin dimension $2^{L/2}$.

For the third derivative,

$$
\sum_{i,j,k}T_{ijk}^2=24qI,
\qquad
\|T_{(i,j),k}\|=O_{\Pr}(L^{-1/2}).
\tag{3}
$$

The first identity follows by cancellation of cross terms in the square of each real linear Clifford polynomial and counting the $24$ ordered removals of three labels from each quartet. The second is a consequence of the centered third-derivative Gram estimate (16) in [fourth-chaos-operator.md](fourth-chaos-operator.md): its centered norm is $O_{\Pr}(L^{-3/2})$, and the mean Gram matrix has norm at most $48/L$. To see the latter bound directly, its diagonal blocks are $(24/L)I$; each off-diagonal block has norm $(L-2)(L-3)/\binom L4=24/[L(L-1)]$, since the two coefficient supports must be the same quartet. The block row-sum bound gives $48/L$. The mean Gram matrix need not be scalar. Alternation and taking adjoints give the same estimate for every one-versus-two index placement.

One further, weaker bound suffices for the third-derivative current:

$$
\|[G,T]_{\rm col}\|=O_{\Pr}(1).
\tag{4}
$$

Indeed write $T_{ijk}=\sum_a F_{(ijk),a}\gamma_a$ with real scalar coefficients. Then $[G,T]_{\rm col}=-2F d_{\rm col}$, and $\|F\|\le\|F\|_{\rm F}=\sqrt{24q}$. No new concentration estimate for this scalar flattening is needed.

## Third-degree remainder

For each fixed $R$, uniformly over the eigenspaces with $|E|\le R$,

$$
\boxed{\quad
\left\|P_E\mathcal N^3((G-E)^4)P_E\right\|
=O_{\Pr,R}(\sqrt L).
\quad}
\tag{5}
$$

The intentionally loose power in (5) is sufficient. The argument keeps the current whenever two undifferentiated factors occur; bounding both by $\|G\|$ would lose a power and would not suffice.

### Pair-contraction expansion

For parity-homogeneous Clifford polynomials,

$$
\mathcal N(XY)=(\mathcal NX)Y+X(\mathcal NY)
+2(-1)^{|X|}\sum_i(\partial_iX)(\partial_iY).
\tag{6}
$$

Apply this formula three times to the four-factor product $(G-E)^4$. Every term is obtained by applying degree to individual factors, or by joining two distinct factors with one derivative contraction. Thus it is a sum over multigraphs with at most four factor vertices and at most three edges. There is no loop: each contraction differentiates two different factors. An edge supplies one derivative to each incident vertex. Repeated indices may be included because alternating derivatives vanish when labels coincide within a factor.

The coefficients are bounded constants depending only on $R$: individual degree acts on $\partial^{r}G$ by multiplication by $4-r$, and sends $G-E$ to $4G$. Equivalently, expand each initial factor as $G-E$ first. This leaves at most four $G$ factors and bounded scalar powers of $E$, and establishes the same finite graph expansion without an inhomogeneous factor.

The term with no contraction is

$$
\sum_{v=0}^4\binom4v(-E)^{4-v}(4v)^3G^v.
$$

Its compression by $P_E$ vanishes: the fourth finite difference annihilates the cubic polynomial $v^3$.

The remaining graph contractions have the following bounds. The order of the factors in each word is retained; auxiliary traces are not cycled.

| Edge count and graph | Derivative factor | Bound after central compression |
| --- | --- | --- |
| One edge | Two $d$ factors and at most two $G$ factors | $O_{\Pr,R}(1)$ |
| Two disjoint edges | Four $d$ factors | $O_{\Pr}(1)$ |
| Two-edge path | One $H$, two $d$, and at most one $G$ | $O_{\Pr}(\sqrt L)$ |
| Two parallel edges | Two $H$ factors and at most two $G$ factors | $O_{\Pr,R}(1)$ |
| Three-edge star | One $T$ and three $d$ factors | $O_{\Pr}(1)$ |
| Three-edge path | Two $H$ and two $d$ factors | $O_{\Pr}(1)$ |
| Double edge and disjoint edge | Two $H$ and two $d$ factors | $O_{\Pr}(1)$ |
| Triangle | Three $H$ factors and at most one $G$ | $O_{\Pr}(1)$ |
| Double edge with a pendant | One $T$, one $H$, one $d$, and at most one $G$ | $O_{\Pr}(\sqrt L)$ |
| Three parallel edges | Two $T$ factors and at most two $G$ factors | $O_{\Pr,R}(1)$ |

These are all multigraphs with one, two, or three edges on at most four nonconstant vertices. The following placement estimates justify the table.

### Current for a repeated pair

For any indexed Hermitian or anti-Hermitian family $B_\alpha$, the columns $B_{\rm col}P_E$ and

$$
(GB_\alpha P_E)_\alpha
=E(B_\alpha P_E)_\alpha+([G,B_\alpha]P_E)_\alpha
\tag{7}
$$

control every compressed word with two $B$ factors carrying the same index and at most two $G$ factors. A $G$ at either endpoint is replaced by $E$. The remaining possibilities are sums of $B_\alpha^2$, $B_\alpha G B_\alpha$, and $B_\alpha G^2B_\alpha$. Their norms are bounded by the column norm, its product with the column in (7), and the square of that column norm, respectively. Taking $B=d,H,T$ and using (2)–(4) proves the one-edge, two-parallel-edge, and three-parallel-edge rows. It is exactly here that microscopic eigenspace compression is used.

### Product column and path

If $D^2=\|\sum_i d_i^\dagger d_i\|$, every ordered product column $(d_{i_1}\cdots d_{i_r})$ and its row has norm at most $D^r$, by successive positive sums. Inserting a fixed operator $Z$ at any position costs at most $\|Z\|$. This proves the disjoint-edge row by operator Cauchy–Schwarz.

For the two-edge path $H_{ij}d_id_j$, an endpoint $H$ is paired by Cauchy–Schwarz with the product column $(d_id_j)_{ij}$; an interior $H$ uses the block product $d_{\rm row}H d_{\rm col}$, with index reversal handled by $H_{ji}=-H_{ij}$. An inserted $G$ costs at most $\|G\|=O_{\Pr}(\sqrt L)$ in either placement. This proves the two-edge-path row.

For a three-edge path, relabel its factors as $d_i,H_{ij},H_{jk},d_k$ in their actual word order. If the $H$ factors are adjacent, sum their shared index into a block entry of $H^2$, with possible signs and an index reversal. The column of all entries of $H^2$ has norm at most $\sqrt L\|H\|^2=O_{\Pr}(L^{-1/2})$. Pairing with both $d$ factors on the same side costs $D^2$. If the $d$ factors lie on opposite sides, a direct Cauchy–Schwarz bound costs at most an additional $\sqrt L$, from the repeated endpoint index. This still gives $O_{\Pr}(1)$ and does not require a block-transpose norm estimate.

If the $H$ factors are separated, split the word into its two consecutive $H$–$d$ pairs. When the $d$ in each pair does not share an index with its $H$, both pair families cover all three summed indices. Their row and column squares are bounded by $D^2\|\sum_{ij}H_{ij}^\dagger H_{ij}\|=O_{\Pr}(1)$ in either factor order. When both pairs share an index, first perform the endpoint sums. Each resulting one-index family has one of its row or column norms bounded by $D\|H\|=O_{\Pr}(L^{-1/2})$; its other orientation is at most $\sqrt L$ times this bound. Their contracted product is therefore $O_{\Pr}(1)$. These alternatives exhaust the placements and prove the three-edge-path row.

For the disconnected double edge, adjacent $H$ factors sum directly into $\sum_{ij}H_{ij}^2$. Otherwise split into two $H$–$d$ pairs; both pairs cover all three indices, and the preceding positive-sum Cauchy–Schwarz estimate applies.

### Star and triangle

For a star $T_{ijk}d_id_jd_k$, an endpoint $T$ is bounded by its row or column and the three-$d$ product column. For an interior $T$, group the one and two endpoint indices on either side and use the rectangular block norm in (3). Alternation permits every index placement, and product columns have norm $O_{\Pr}(1)$. This proves the star row.

For the double-edge-with-pendant contraction $T_{ijk}H_{ij}d_k$, an endpoint $T$ is paired with the product family $(H_{ij}d_k)$ or $(d_kH_{ij})$, whose two column orientations are bounded by the positive sums in (2). An interior $T$ uses $H_{\rm row}T d_{\rm col}$ or its adjoint orientation. A $G$ inserted anywhere costs at most $\|G\|$. Thus every placement is $O_{\Pr}(\sqrt L)$.

A triangle is, up to a sign and relabeling, an auxiliary trace of three $H$ blocks in their actual multiplication order. Any order of its three edges can be relabeled as the cycle $(i,j),(j,k),(k,i)$. An inserted $G$ is the diagonal auxiliary block $I\otimes G$ at the specified location. The elementary bound $\|\operatorname{Tr}_{\rm aux}Z\|\le L\|Z\|$ gives

$$
L\|H\|^3\max(1,\|G\|)=O_{\Pr}(1).
$$

No cyclic permutation of operator-valued factors is used. This proves the final nonparallel graph row and completes (5).

## Fourth moment

The [second-degree result](second-degree-fourth-transfer.md) gives

$$
P_E\mathcal N(\mathcal N-1)((G-E)^4)P_E
=384P_E+O_{\Pr,R}(L^{-1/2}).
\tag{8}
$$

The exact first-degree identity and the established current limit are

$$
P_E\mathcal N((G-E)^4)P_E=-2P_EJP_E,
\qquad
LP_EJP_E=256P_E+O_{\Pr,R}(L^{-1/2}).
\tag{9}
$$

Equations (5), (8), and (9) imply

$$
\sup_{|E|\le R}
\left\|P_E\mathcal N(\mathcal N-1)(\mathcal N-2)((G-E)^4)P_E\right\|
=O_{\Pr,R}(\sqrt L).
\tag{10}
$$

On the even Clifford algebra the cubic channel is exactly

$$
\Sigma_3=I-\frac6L\mathcal N
+\frac{12}{L(L-1)}\mathcal N(\mathcal N-1)
-\frac8{L(L-1)(L-2)}\mathcal N(\mathcal N-1)(\mathcal N-2).
$$

Compressing $(G-E)^4$, multiplying by $L^2$, and using (8)–(10) gives

$$
L^2P_E\Sigma_3((G-E)^4)P_E
=\underbrace{12\cdot256}_{3072}P_E
+\underbrace{12\cdot384}_{4608}P_E
+O_{\Pr,R}(L^{-1/2}),
$$

which proves (1). The third-degree contribution vanishes at the stated scale.

## Remaining interface

The result sharpens a uniform fourth-moment upper bound to its limiting constant. Together with the established second transfer moment $48/L$, it supplies the first two even transfer moments for every central bath eigenspace. Two moments do not imply fine-resolution spectral-channel anti-concentration: a positive measure with these moments may retain an atom at zero. The original strong subsystem ETH target still requires an exact-eigenstate amplitude mechanism, beyond these conditional channel moments.
