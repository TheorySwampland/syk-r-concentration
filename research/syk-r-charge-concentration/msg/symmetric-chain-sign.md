# Symmetric-chain sign audit

Date: 2026-10-06. The unit entry, input guide, fixed conjecture, [symmetric determinant proof](symmetric-critical-proof.md), and [two-color sector argument](symmetric-sector-structure.md) were read. The Markdown style skill is applied. This note gives an independent structural check and an exact local cancellation construction; no numerical rank computation is used.

## Result

The two-color sector argument is correct: after exhausting disjoint colors $A_0,B_0$ at $p=q+1$, $N=3q+2$, the nonisolated residual graph has a perfect matching in its bipartite double cover, hence a spanning union of doubled edges and odd cycles.

The exterior signs nevertheless have an explicit cancellation obstruction inside this residual graph, for every odd $q\geq3$. An induced six-cycle has repeated opposite-edge colors, and its entire principal determinant is identically zero. Its four nonzero determinant terms have the same color monomial, with signs $-,-,+,+$. Row, column, vertex, or color sign changes cannot eliminate this cancellation.

This disproves a blanket sign-coherence or positivity inference from the symmetric-chain cover. It does **not** prove that the full residual determinant vanishes, or that a particular full symmetric-chain monomial has zero coefficient. Such a global monomial requires a separate coefficient analysis.

## Independent chain check

The first color exhaustion removes precisely the $(q+1)$-subsets disjoint from $A_0$. The second removes those disjoint from $B_0$ whose intersections with $A_0$ have cardinality between $1$ and $q-1$. The surviving isolated vertices are exactly

$$
\{A_0\cup\{v\}:v\notin A_0\}
\sqcup\{B_0\cup\{a\}:a\in A_0\},
$$

with total cardinality $N$. The remaining vertex set is

$$
\mathcal H=\left\{I\in\binom{\Omega}{q+1}:
1\leq|I\cap A_0|,|I\cap B_0|\leq q-1\right\}.
$$

It is the rank-$(q+1)$ level of the complement-stable poset

$$
\bigl(2^{A_0}\setminus\{\varnothing,A_0\}\bigr)
\times\bigl(2^{B_0}\setminus\{\varnothing,B_0\}\bigr)
\times2^{\Omega\setminus(A_0\cup B_0)}.
$$

Each truncated Boolean factor has a symmetric chain decomposition: delete the two endpoints of the unique chain that contains the empty set in a Boolean symmetric chain decomposition. A product of two chains admits the successive bottom-row/right-column decomposition, whose endpoint ranks sum to the total ambient rank; applying this to every pair of chains proves the product assertion. Thus the displayed poset has a symmetric chain decomposition of ambient rank $N$.

For each rank-$p$ element $I$, its chain contains a unique rank-$(N-p)$ element $u(I)$, and $I\subseteq u(I)$. This pairing is bijective between the two ranks. Complementation gives a permutation $\phi(I)=\Omega\setminus u(I)$ of $\mathcal H$ with $I\cap\phi(I)=\varnothing$. Hence $I_L\phi(I)_R$ is the claimed perfect double-cover matching. Replacing even permutation cycles by alternate doubled edges and retaining odd cycles gives the spanning cover. None of these steps uses an exterior sign or an edge color beyond the initial residual-set calculation.

## Cancellation construction

Choose a partition $A_0\sqcup B_0=X\sqcup Y$ such that

$$
|X\cap A_0|=q-1,\quad |X\cap B_0|=1,
\qquad
|Y\cap A_0|=1,\quad |Y\cap B_0|=q-1.
$$

The remaining $q+2$ coordinates can be written as $T\sqcup\{a,b,c\}$, where $|T|=q-1$. Consider

$$
U_i=X\cup\{i\},\qquad V_i=Y\cup\{i\},
\qquad i\in\{a,b,c\}.
$$

All six vertices belong to $\mathcal H$. Two $U$-vertices intersect in $X$, two $V$-vertices intersect in $Y$, and $U_i\cap V_j$ is nonempty exactly when $i=j$. Consequently their induced graph is exactly a six-cycle. The edge $U_iV_j$, $i\neq j$, has color $T\cup\{k\}$, where $\{i,j,k\}=\{a,b,c\}$. In particular, its three colors each occur on two opposite edges.

Fix coordinate order $T,X,Y,a,b,c$ and use the compatible increasing support basis. Put $z_i=c_{T\cup\{i\}}$. In the vertex order $U_a,U_b,U_c,V_a,V_b,V_c$, the principal matrix is

$$
K=\begin{pmatrix}0&M\\M^{\mathsf T}&0\end{pmatrix},
\qquad
M=\begin{pmatrix}
0&-z_c&z_b\\
z_c&0&-z_a\\
-z_b&z_a&0
\end{pmatrix}.
\tag{1}
$$

To check the sign, write the relevant top wedge as

$$
(e_Te_k)(e_Xe_i)(e_Ye_j).
$$

Moving $e_k$ past $e_X$ contributes $-1$ because $q$ is odd; moving the two singleton factors past $e_Y$ contributes $(-1)^{2q}=1$. The resulting singleton order is $k,i,j$. Thus the coefficient is $-\operatorname{sgn}(k,i,j)=\operatorname{sgn}(i,k,j)$ relative to the order $a,b,c$, yielding (1). Changing the original coordinate order only changes row, column, and color sign conventions and cannot affect the conclusion.

The matrix $M$ is skew-symmetric of odd size, so

$$
\det K=(-1)^3\det(M)^2=0.
\tag{2}
$$

There is also a complete determinant-term explanation. The induced six-cycle has exactly two perfect matchings and two oriented six-cycles. Each doubled perfect matching contributes

$$
-z_a^2z_b^2z_c^2,
$$

because it consists of three transpositions and every edge sign is squared. The product of the six undirected exterior edge signs is $-1$, while a six-cycle permutation has sign $-1$. Each orientation therefore contributes

$$
+z_a^2z_b^2z_c^2.
$$

These are all nonzero terms, so the coefficient is exactly $-1-1+1+1=0$. This demonstrates cancellation of a **single color monomial**, rather than merely cancellation after specializing different monomials to the same numerical value.

Multiplying rows or columns by signs multiplies every determinant term by one common sign. Multiplying a color variable by a sign changes every occurrence of this shared monomial identically; here all its exponents are even. Thus these transformations cannot make the four contributions coherent.

## Scope and next step

The six-vertex submatrix is singular despite possessing a perfect matching and a perfect double-cover matching. This local obstruction applies inside the residual graph for any choice of the two exhausted disjoint colors. It is therefore a direct warning against carrying unsigned Boolean-lattice matching arguments into the exterior determinant without a coefficient theorem.

If a full determinant permutation covers these six vertices internally, fixing its permutation on all other vertices and summing over the four local covers gives zero. Other full permutations contributing to the same monomial may use edges crossing out of this sextet, so this observation still does not determine the total coefficient of a chosen global monomial.

The existing color-exhaustion certificate avoids precisely this problem by requiring uniqueness of every tail color in the relevant induced graph. A uniform continuation of the symmetric-chain approach would instead need to prove a global monomial coefficient nonzero, or construct further exhaustive color eliminations while controlling the resulting residual graph. The current result establishes neither continuation and implies no new RC parameter case.

The cancellation construction was independently derived by a delegated sign-analysis agent and checked here through both the cross-block signs and the four principal determinant terms.
