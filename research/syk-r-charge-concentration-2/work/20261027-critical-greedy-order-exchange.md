# Six-cycle exchange in the critical coefficient fiber

Date: 2026-10-27. Author: Lacia research team. Status: exact local classification and noncancellation mechanism, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, or numerical rank certificate is used.

The [greedy coefficient theorem](20261027-greedy-color-pfaffian-noncancellation.md) produces a unique Pfaffian monomial, but a uniform order leaving at most $q+\lfloor\sqrt{q-4}\rfloor$ roots remains unconstructed. The result below identifies the first possible exchange between distinct matching terms with the same actual coefficient monomial. Its sign is controlled by the parity of a physical block size. Even block size gives genuine noncancellation and also gives an exact obstruction to the completeness of the greedy method.

## Actual matching color

Let $q\ge3$ be odd and let $\mathcal V=\binom{[3q]}q$. An edge between disjoint vertices $I,J$ has its actual coefficient color

$$
\kappa(I,J)=[3q]\setminus(I\cup J).
$$

The corresponding matrix entry is $\varepsilon_{IJK}x_K$, with $K=\kappa(I,J)$ and with the exterior orientation from the [critical forest formula](critical-pfaffian-forest-criterion-20261025.md). Each color is a matching, because $I$ and $K$ determine $J$ uniquely.

Two distinct colors cannot support a cycle. More precisely, the union of two color matchings has only isolated vertices, single edges, and paths of length two. To see this, suppose $I,J$ are paired by color $K$, and $J,H$ by a different color $L$. If $H$ were eligible for color $K$, both $J,H$ would be disjoint from $K$. Since $J\sqcup H=L^c$, this would give $L^c\subseteq K^c$, hence $K=L$, a contradiction.

Consequently there is no nontrivial four-cycle switch preserving the color-count vector. A six-cycle switch preserving that vector must use three distinct colors, once in each matching.

## Complete six-cycle classification

Suppose six distinct vertices are labeled $A_1,B_1,A_2,B_2,A_3,B_3$, with indices modulo three. Suppose the two matchings

$$
P=\{A_iB_i: i=1,2,3\},
\qquad
P'=\{A_iB_{i+1}: i=1,2,3\}
$$

have the same coefficient monomial. Let $C_i$ be the color of $A_iB_i$.

**Theorem 1.** There is an integer $u$ with $1\le u\le q-1$ and a partition of the physical coordinates

$$
[3q]=X\sqcup Y\sqcup Z\sqcup U_1\sqcup U_2\sqcup U_3
$$

such that

$$
|X|=|Y|=|Z|=q-u,
\qquad |U_1|=|U_2|=|U_3|=u,
\tag{1}
$$

and

$$
\boxed{\qquad
A_i=X\cup U_{i+1},\qquad
B_i=Y\cup U_{i-1},\qquad
C_i=Z\cup U_i.
\qquad}
\tag{2}
$$

The color of $A_iB_{i+1}$ is necessarily $C_{i-1}$. Conversely, every partition satisfying (1) produces such a six-cycle exchange.

**Proof.** The preceding two-color observation shows that $C_1,C_2,C_3$ are distinct. Write the color of $A_iB_{i+1}$ as $C_{\sigma(i)}$, with $\sigma$ a permutation. A fixed point would force $B_i=B_{i+1}$, since $A_i$ and a color determine the partner. Thus $\sigma$ is a three-cycle. If $\sigma(i)=i+1$, the two partition identities with the same pair $(B_{i+1},C_{i+1})$ force $A_i=A_{i+1}$. Therefore $\sigma(i)=i-1$.

Fix one physical coordinate and write its membership indicators in $A_i,B_i,C_i$ as $a_i,b_i,c_i\in\{0,1\}$. The two partition identities give

$$
a_i+b_i+c_i=1,
\qquad
a_i+b_{i+1}+c_{i-1}=1.
$$

Thus $b_i=d+c_{i-1}$ for a fixed integer $d$. If $(c_1,c_2,c_3)$ is nonconstant, binary membership forces $d=0$. The inequalities $b_i+c_i\le1$ then imply that the $c_i$ contain exactly one $1$. Such a coordinate belongs to one of the sets $U_i$, and its three memberships are exactly those in (2).

If all $c_i$ vanish, all $b_i$ are equal; the coordinate belongs to the common $A$ part $X$ or the common $B$ part $Y$. If all $c_i$ equal one, all $a_i,b_i$ vanish, giving the common $C$ part $Z$. These exhaust the coordinates and give the asserted partition.

Since every $C_i$ has size $q$, the three $U_i$ have the same size $u=q-|Z|$. The sizes of the $A_i,B_i$ then force $|X|=|Y|=|Z|=q-u$. Distinctness of the six vertices excludes $u=0$ and $u=q$. The converse follows directly from disjointness of the six physical blocks. $\square$

## Exterior sign

**Theorem 2.** The ratio of the two signed Pfaffian terms in Theorem 1 is

$$
\boxed{\qquad (-1)^u.\qquad}
\tag{3}
$$

In particular, an even-$u$ switch preserves the sign and an odd-$u$ switch reverses it. This is a statement about the actual exterior orientation, with the shared colors $C_i$ retained.

**Proof.** Use the block volume order $X,Y,Z,U_1,U_2,U_3$ and representatives $a_i=e_Xe_{U_{i+1}}$, $b_i=e_Ye_{U_{i-1}}$, $c_i=e_Ze_{U_i}$. These differ from the usual increasing-set representatives only by diagonal signs. Use the coefficient coordinates along the $c_i$ in the displayed calculation, still denoted $x_{C_i}$. Changing back rescales each coefficient variable by a sign, and therefore rescales the shared monomial by one overall sign. Row and column rescaling likewise multiplies every Pfaffian term on these six vertices by the same sign. Neither change affects the ratio.

Put $v=q-u$ and $\eta=(-1)^u$. Moving the three $U$ blocks past the three common cores gives the common sign $(-1)^{uv}=1$, since $q$ is odd. The original triples put the $U$ blocks in an even cyclic order; the alternative triples put them in an odd order. Hence, in vertex order $A_1,A_2,A_3,B_1,B_2,B_3$, the actual six-vertex matrix is

$$
M_6=\begin{pmatrix}0&Q\\-Q^{\mathsf T}&0\end{pmatrix},
\qquad
Q=\begin{pmatrix}
x_{C_1}&\eta x_{C_3}&0\\
0&x_{C_2}&\eta x_{C_1}\\
\eta x_{C_2}&0&x_{C_3}
\end{pmatrix}.
\tag{4}
$$

There are no omitted matrix entries involving another coefficient. Two $A$ vertices intersect in $X$, two $B$ vertices intersect in $Y$, and $A_i$ intersects $B_{i-1}$ in $U_{i+1}$. Every other cross pair has exactly the displayed complement color.

The identity $\operatorname{Pf}M_6=-\det Q$ now gives

$$
\boxed{\qquad
\operatorname{Pf}M_6
=-\bigl(1+(-1)^u\bigr)x_{C_1}x_{C_2}x_{C_3}.
\qquad}
\tag{5}
$$

This proves (3). Returning to increasing-set representatives changes only the overall sign in (5). $\square$

For odd $u$, the six-vertex matrix has generic rank four: its determinant vanishes, while the visible $2\times2$ minor $x_{C_1}x_{C_2}$ of $Q$ is nonzero. For even $u$, it has generic rank six. Thus the two cases are distinguished by an exact polynomial identity, not by numerical rank data.

## Limit of greedy forcing

Protect every vertex outside this six-vertex set, as allowed in the greedy coefficient theorem. Every color except $C_1,C_2,C_3$ is inactive on the remaining vertices. Whichever of these three colors is processed first selects its two edges and removes four vertices. The remaining two vertices intersect, so they cannot subsequently be paired by any color.

Therefore every greedy color order leaves two of the six vertices free. When $u$ is even, equation (5) nevertheless gives a nonsingular principal matrix on all six vertices, with coefficient $\pm2$ in its Pfaffian. In particular,

$$
\boxed{\qquad
\text{A nonzero actual Pfaffian need not admit a greedy unit-coefficient certificate.}
\qquad}
\tag{6}
$$

The construction is uniform for every odd $q\ge3$, by taking any even $u$ in $[2,q-1]$. It is a protected-subproblem obstruction; it does not give a lower bound for the number of roots of a greedy order on the full critical vertex set. The latter order could use vertices outside these six.

## Fiber consequence

Fix a principal vertex set $S$ and a coefficient-count vector $\nu$. Consider the graph whose vertices are perfect matchings on $S$ with coefficient monomial $x^\nu$, and whose edges are six-cycle switches preserving that monomial. Theorem 1 classifies each such edge, and Theorem 2 determines its sign.

If this graph is connected using only even-$u$ switches, every matching term has the same Pfaffian sign. Consequently

$$
[x^\nu]\operatorname{Pf}M_{S,S}
=\pm\#\{\text{matchings on }S\text{ with color count }\nu\}\ne0.
\tag{7}
$$

This supplies a sufficient same-coefficient noncancellation mechanism with more than one matching term. For example, a specialized principal matrix that splits into forced two-vertex components and $m$ blocks of the even-$u$ form (4) has a nonzero Pfaffian with the corresponding product coefficient $\pm2^m$; colors may be shared between different components. Such a decomposition must be established in the actual specialized matrix.

No global matching fiber with the required connectivity, and no such block decomposition covering all but $q+\lfloor\sqrt{q-4}\rfloor$ vertices, is constructed here. An unsigned Hamilton matching or an unsigned sequence of cycle flips does not give (7): color preservation and the parity in (3) remain separate requirements. The [critical quotient target](seed-square-root-contraction-rigidity-20261025.md#common-radical-and-critical-quotient) is therefore still open.
