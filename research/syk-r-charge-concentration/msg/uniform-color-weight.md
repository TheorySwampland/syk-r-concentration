# Uniform color weight

Date: 2026-10-06. This note addresses the color-refinement gap in [symmetric uniform progress](symmetric-uniform-progress.md). The unit entry and input guide were read, together with the sector and sign arguments. The Markdown style skill is applied. No accepted file or input was changed, no certificate was replayed, and no numerical search was performed.

## Result

Two new conclusions sharpen the proposed weighting route.

* A strict vertex-potential certificate proves a determinant coefficient nonzero even when colors repeat. It replaces global tail-color uniqueness by an explicit finite system of linear inequalities.
* After either two or three disjoint colors, the actual residual graph contains induced blocks on $2r$ vertices for every odd $3\le r\le q+2$, whose cross blocks are generic odd skew matrices. Their determinant vanishes coefficientwise for **every** color weighting. Pair-interaction weights already realize arbitrary symmetric costs on these blocks, so their failure is not a lack of expressive power. A nonzero global determinant must couple each full block to the rest through at least two outgoing and two incoming permutation arcs, after the natural determinant grouping.

The identities below also determine what additive and pair-interaction weights can measure. No uniform feasible potential system or uniform nonzero residual determinant has been constructed; this note supplies a sharper criterion and an obstruction, not a new RC parameter case.

## Color constraint

Fix any vertex family $H$ of $p$-subsets of $\Omega$, where $N=q+2p$, and let $\sigma$ be a permutation of $H$ with $I\cap\sigma(I)=\varnothing$. Its determinant color exponent is

\[
m_S=\#\{I\in H:\Omega\setminus(I\cup\sigma(I))=S\}.
\]

Put $h=|H|$, $d_i=\#\{I\in H:i\in I\}$, and $d_{ij}=\#\{I\in H:i,j\in I\}$. Since each vertex occurs once as a source and once as a target,

\[
\sum_Sm_S=h,\qquad
\sum_{S\ni i}m_S=h-2d_i.
\tag{1}
\]

Thus every additive coordinate weight $w(S)=\sum_{i\in S}a_i$ has the same total on every cover of $H$.

For $i\ne j$, define the endpoint-interaction count

\[
\tau_{ij}(\sigma)=\sum_{I\in H}
\left(1_{i\in I,j\in\sigma(I)}+1_{j\in I,i\in\sigma(I)}\right).
\]

Expanding the indicator that both coordinates belong to the color gives

\[
\sum_{S\supset\{i,j\}}m_S
=h-2d_i-2d_j+2d_{ij}+\tau_{ij}.
\tag{2}
\]

The interaction counts obey

\[
\tau_{ij}=\tau_{ji}\ge0,\qquad
\sum_{j\ne i}\tau_{ij}=2p\,d_i,
\qquad
\tau_{ij}\le2\min(d_i-d_{ij},d_j-d_{ij}).
\tag{3}
\]

For example, the first summand in $\tau_{ij}$ can occur only at a source containing $i$ but not $j$, and only at a target containing $j$ but not $i$; bijectivity bounds it by the displayed minimum. The other summand has the same bound.

Consequently, for a pair-interaction weight

\[
w(S)=\sum_{\{i,j\}\subset S}b_{ij},
\]

its cover cost differs from a constant depending only on $H$ by

\[
\sum_{i<j}b_{ij}\tau_{ij}(\sigma).
\tag{4}
\]

This identifies the actual new information supplied by quadratic weights. In particular $b_{ij}=u_i+u_j$ supplies none, since it gives the additive weight $w(S)=(q-1)\sum_{i\in S}u_i$.

The equivalent character identity is useful for diagnosing proposed higher interactions. For $A\subseteq\Omega$, put $\chi_A(I)=(-1)^{|A\cap I|}$, and let $b_A(\sigma)$ count sources with $\chi_A(I)=+1$ and $\chi_A(\sigma(I))=-1$. The opposite crossing count is the same, so

\[
\sum_Sm_S\chi_A(S)
=(-1)^{|A|}\sum_{I\in H}\chi_A(I)\chi_A(\sigma(I))
=(-1)^{|A|}(h-4b_A(\sigma)).
\tag{5}
\]

The congruence modulo four in (5) already follows from (1); it is not a further universal linear constraint.

## Universal and fixed-family kernel

For $p=q+1$, $N=3q+2$, the additive coordinate weights are the **entire universal kernel**, where universal means constant across the covers of every fixed principal vertex family $H$. This assertion concerns all such families, not just the particular two-color or three-color remainder.

To prove it, fix distinct coordinates $x,y$, and arbitrary $(q-1)$-sets $R,T$ avoiding them. Choose a $q$-set $Q$ disjoint from $R\cup T\cup\{x,y\}$, which is possible because that union has at most $2q$ elements. Set $U=\Omega\setminus(Q\cup\{x,y\})$, so $|U|=2q$. If $R\ne T$, the four vertices

\[
Q+x,\quad Q+y,\quad U\setminus R,\quad U\setminus T
\]

induce a $K_{2,2}$: the first pair intersects in $Q$, the second pair intersects because both have size $q+1$ inside $U$, and all four cross edges exist. The two doubled-edge covers have equal weight only if

\[
w(R+x)-w(R+y)=w(T+x)-w(T+y).
\tag{6}
\]

The same equation is tautological for $R=T$. Thus the exchange derivative depends only on $x,y$; write it $d_{xy}$. A $(q-1)$-set avoiding three specified coordinates shows $d_{xy}+d_{yz}=d_{xz}$. Therefore $d_{xy}=a_x-a_y$. Subtracting $\sum_{i\in S}a_i$ from $w(S)$ leaves a function constant on the connected graph of $q$-subsets joined by a single exchange. Its remaining constant can be absorbed into the $a_i$. This proves the assertion.

For a **single** fixed $H$, there is an exact description that accounts for accidental additional degeneracy. Suppose $H$ has a cover, and let $E^*$ contain precisely the undirected edges used by at least one cover. Then

\[
w\text{ has constant cost on all covers of }H
\iff
w(\operatorname{col}(IJ))=f_I+f_J
\quad(IJ\in E^*)
\tag{7}
\]

for some real vertex potentials $f_I$. Unused colors or edges impose no condition.

Here is the linear-algebra proof. In the bipartite double cover, the average of all perfect matchings is strictly positive on every usable directed edge. Hence its matching polytope has affine hull given by the row and column sums on those edges. A linear functional constant on every matching is therefore $a_I+b_J$ on every usable arc $I\to J$. Transposing any matching shows that usability is symmetric. Averaging the identities for $I\to J$ and $J\to I$ gives (7) with $f_I=(a_I+b_I)/2$. The converse follows by summing the potential over all sources and targets.

## Strict potential certificate

Let $G$ be any finite graph with a symmetric matrix whose edge entry is $\epsilon_e c_{\operatorname{col}(e)}$, where $\epsilon_e\in\{1,-1\}$. Let $F$ be a spanning union of doubled edges and simple odd cycles. Regard $E(F)$ as its underlying undirected edge set, and let $c(F)$ be the number of odd cycles.

**Lemma.** Suppose real color weights $w_s$ and vertex potentials $y_I$ satisfy

\[
w_{\operatorname{col}(IJ)}\ge y_I+y_J
\quad(IJ\in E(G)),
\tag{8}
\]

with equality if and only if $IJ\in E(F)$. Then the determinant monomial of $F$ has coefficient

\[
(-1)^{d(F)}2^{c(F)}
\prod_{K\text{ an odd cycle of }F}\ \prod_{e\in E(K)}\epsilon_e,
\tag{9}
\]

even if colors repeat in $F$ or in the rest of $G$.

**Proof.** Summing (8) around any permutation cover gives total color cost at least $2\sum_Iy_I$. A cover supported on $F$ attains that bound. Every determinant term with the same color monomial has the same cost, so it also attains the bound and can use only tight edges. On an isolated doubled edge, its permutation is forced. On an odd cycle, a spanning permutation cannot tile the vertices by transpositions and therefore must use the whole cycle in one of its two orientations. Those orientations have equal signs because the original matrix is symmetric. Thus these are precisely the $2^{c(F)}$ contributing terms and they add as in (9). $\square$

This is a finite linear feasibility certificate. By scaling, the strict inequalities can equivalently require slack at least one on every edge outside $F$. Repeated colors are allowed because their alternative edges can have strictly different vertex-potential sums.

A necessary obstruction to (8) is especially simple. If another fractional cover $x'_e\ge0$ has vertex degree two and has the same color totals as $F$, while using an edge outside $F$, then (8) is impossible: its total color cost agrees with $F$, but its strict slack makes it larger than $2\sum_Iy_I$. Thus balanced color trades must be excluded at the fractional level, not merely by selecting a preferred integral cover.

Neither the symmetric-chain construction nor arbitrary generic choices of pair weights currently supply (8) for the whole residual family. The lemma isolates the exact additional assertion a successful deterministic weighting proof could verify.

## Odd crown obstruction after three colors

Let $\Omega=X\sqcup Y\sqcup R$, where $|X|=|Y|=q$, $|R|=q+2$, and $q$ is odd. For an odd subset $L\subseteq R$, with $r=|L|\ge3$, form

\[
U_i=X\cup\{i\},\qquad V_i=Y\cup\{i\},\qquad i\in L.
\tag{10}
\]

Their induced graph is the crown $K_{r,r}$ with the $r$ diagonal edges removed. The edge $U_iV_j$, $i\ne j$, has color $R\setminus\{i,j\}$. In the vertex order $U_L,V_L$, its symmetric exterior matrix is

\[
K_L=\begin{pmatrix}0&M_L\\ M_L^{\mathsf T}&0\end{pmatrix},
\qquad M_L^{\mathsf T}=-M_L,
\tag{11}
\]

after consistent basis signs. All upper-triangular entries of $M_L$ are independent color variables up to signs.

For the sign check, order coordinates as $X,Y,R$ and use basis vectors $e_Xe_i,e_Ye_i$. Moving

\[
(e_{R\setminus\{i,j\}})(e_Xe_i)(e_Ye_j)
\]

to $e_Xe_Y(e_{R\setminus\{i,j\}})e_ie_j$ contributes $(-1)^{2q^2+q}=-1$. Exchanging $i,j$ changes the final sign, proving the skew relation in (11).

An odd skew matrix has zero determinant and generic rank $r-1$: a block diagonal specialization with $(r-1)/2$ nonzero $2\times2$ skew blocks witnesses the lower bound. Hence

\[
\det K_L=0,\qquad
\operatorname{rank}K_L=2r-2
\quad\text{generically}.
\tag{12}
\]

The six-cycle from the previous sign audit is just $r=3$. The largest block has $r=q+2$ and generic nullity two on $2q+4$ vertices.

These larger obstructions lie in the **actual three-color residual family** for every odd $q\ge3$. Write the initially exhausted disjoint colors as

\[
A=\{a_1,\ldots,a_q\},\quad
B=\{b_1,\ldots,b_q\},\quad
D=\{d_1,\ldots,d_q\},
\]

with two remaining coordinates. Choose

\[
X=\{a_1,\ldots,a_{q-2},b_1,d_1\},\qquad
Y=\{a_{q-1},b_2,\ldots,b_{q-1},d_2\}.
\tag{13}
\]

Both sets have size $q$, are disjoint, meet each of $A,B,D$, and use at most $q-2$ coordinates in each block. Therefore every $X+i$ and $Y+i$, for $i\in R=\Omega\setminus(X\cup Y)$, meets each initial color in between one and $q-1$ coordinates. All vertices (10) survive the third exhaustion and belong to its nonisolated family $H'$. They consequently belong to the two-color family as well.

## Why pair weight cannot cure the block

On a full crown $L=R$, a pair weight has the form

\[
w(R\setminus\{i,j\})
=B_R-s_i-s_j+b_{ij},
\quad
B_R=\sum_{\{a,b\}\subset R}b_{ab},
\quad
s_i=\sum_{a\in R\setminus\{i\}}b_{ia}.
\tag{14}
\]

When summed over any selector permutation $i\mapsto\pi(i)$, the first three terms give a constant. Thus pair weights realize **arbitrary symmetric selector-edge costs** $b_{ij}$, modulo irrelevant potentials. No richer choice of these costs fixes the odd-skew cancellation.

Indeed, a nonzero determinant term of $M_R$ is a fixed-point-free selector permutation. Since $|R|$ is odd, it has an odd cycle of length at least three. Reverse the odd cycle containing the least coordinate among all its odd cycles. This is an involution on determinant terms. It preserves every unordered edge and therefore the exact color monomial and every possible color cost. It preserves the permutation sign and multiplies the skew-entry product by $(-1)^{\text{odd}}=-1$. The terms cancel in pairs. The same argument applies to every odd $L\subseteq R$.

Thus arbitrary weights can select a color-exponent vector, but cannot distinguish terms inside its fiber. The cancellation here is coefficientwise, so no monomial order, color specialization $c_S=t^{w_S}$, or refinement using functions of the color alone can remove it within this block. This is a local obstruction; it does not show that the determinant of the full remainder vanishes.

## Boundary escape condition

There is a useful global consequence of the rank deficiency in (12). Let a larger principal determinant contain all vertices of one odd crown $F_L$, and group its permutation terms by their assignments on all arcs not internal to $F_L$. If a group has $k$ arcs leaving $F_L$, it has exactly $k$ entering arcs. Its remaining internal sum, including signs, is a minor of $K_L$ of size $2r-k$, multiplied by the fixed external entry product.

For $k=0$ or $k=1$, that minor is identically zero by the universal bound $\operatorname{rank}K_L\le2r-2$. Therefore all such groups vanish coefficientwise. A potentially surviving group needs

\[
k\ge2:
\quad\text{at least two outgoing and two incoming boundary arcs.}
\tag{15}
\]

This does not say that each individual determinant term vanishes, nor that a monomial with one cancelling realization has zero total coefficient: other realizations can cross the boundary sufficiently often. It says that any proposed leading-face argument whose optimal covers all have $k\le1$ at one such crown has zero leading coefficient. A feasible strict potential certificate (8) must force enough boundary use to evade every enclosed odd crown.

The block structure gives a stronger necessary condition. Write $a_U,a_V$ for the number of deleted internal rows on the two crown sides and $b_U,b_V$ for the deleted columns. A nonzero internal minor must satisfy

\[
a_U=b_V,\qquad a_V=b_U,\qquad a_U,a_V\ge1.
\tag{16}
\]

The first two equalities match the row and column counts in its two off-diagonal blocks. If either deleted-row count were zero, one factor would remain the entire singular odd skew matrix. At minimal escape $k=2$, each crown side therefore has exactly one outgoing and one incoming arc.

## Scope

The symmetric-chain argument solves the uncolored coverage problem after the prescribed prefix. It does not supply the strict potential certificate. Generic pair interactions add real information through (2)–(4), but they cannot resolve exact color-fiber cancellations. The induced odd crowns exhibit this failure throughout the two-color and three-color remainders, and (15) gives a necessary escape condition for a global construction.

The remaining positive task is explicit: construct a spanning doubled-edge/odd-cycle cover and potentials satisfying (8), or establish a nonzero coefficient by another method that tolerates a larger tight graph. No such uniform construction is claimed here.

An independent delegated audit checked the strict-potential coefficient with repeated colors, the usable-edge kernel statement, the odd-crown rank, and the grouped boundary escape condition; it also supplied refinement (16). A separate delegated derivation checked the universal-kernel rectangle construction. These checks concern the local lemmas, not a uniform endpoint theorem.
