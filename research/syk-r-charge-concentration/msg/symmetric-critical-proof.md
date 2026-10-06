# Symmetric critical determinant proof

Date: 2026-10-06. This is an independent proof and scope audit of the symmetric analogue of the [critical Pfaffian certificate](critical-pfaffian.md). The unit entry, input guide, and fixed conjecture were read. No input material was changed and no numerical rank calculation is used.

## Result

The proposed determinant certificate is valid. Exhausting a current matching color with $m$ edges forces $m$ transpositions in every determinant term attaining degree $2m$ in that color. After an ordered exhaustion prefix, a tail with distinct edge colors may use vertex-disjoint doubled edges and simple odd cycles. Its specified monomial has coefficient $\pm 2^c$, where $c$ is the number of odd cycles.

The maximum possible number of vertices covered by such a tail equals the cardinality of a maximum matching in the bipartite double cover of the residual graph. A direct normalization gives a certificate containing only doubled edges and odd cycles. This equality counts covered original vertices, not half that number.

These are general finite combinatorial statements. They do not establish a sufficiently large tail uniformly, and a critical endpoint rank statement by itself is not the full RC assertion.

## Exterior matrix

Let $q\geq3$ be odd, let $p\geq2$ be even, and let $N=q+2p$. Fix a volume on $V=\mathbb C^N$ and use the increasing support basis of $W=\Lambda^pV$. Write

$$
C=\sum_{|S|=q}c_S e_S,
\qquad
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}.
$$

The matrix $A_C$ is symmetric because interchanging two degree-$p$ arguments contributes $(-1)^{p^2}=1$. Its diagonal is zero: every basis vector $e_a$ has positive degree and $e_a\wedge e_a=0$. For distinct $p$-subsets $a,b$,

$$
(A_C)_{ab}=
\begin{cases}
\sigma_{ab}c_{[N]\setminus(a\cup b)},&a\cap b=\varnothing,\\
0,&a\cap b\ne\varnothing,
\end{cases}
\qquad
\sigma_{ab}=\sigma_{ba}\in\{1,-1\}.
$$

Thus the support graph has the $p$-subsets as vertices, disjointness as adjacency, and a $q$-subset as the color of each edge. For a fixed color $S$, an incident vertex $a$ determines its unique possible neighbor

$$
b=[N]\setminus(S\cup a).
$$

Consequently every color class is a matching, and remains one after arbitrary vertex deletion. The full color class has $\tfrac12\binom{2p}{p}$ edges. The case $p=0$ is a separate one-dimensional diagonal matrix and is not covered by this loopless graph description.

Top-wedge duality identifies $A_C$ with the wedge map $d_C:\Lambda^pV\to\Lambda^{p+q}V$. Therefore their ranks agree.

## Prefix coefficient

The following argument applies to any finite loopless graph whose edges have colors, whose color classes are matchings, and whose symmetric matrix entry on edge $e$ is $\sigma_e x_{\operatorname{col}(e)}$ with $\sigma_e\in\{1,-1\}$.

Start with a vertex set $R_0$. At stage $i$, choose a color $s_i$, let $E_i$ be **every** edge of color $s_i$ in the induced graph on $R_{i-1}$, and put

$$
m_i=|E_i|,\qquad P_i=V(E_i),\qquad R_i=R_{i-1}\setminus P_i.
$$

Stages with $m_i=0$ may be omitted. Each $P_i$ has $2m_i$ vertices, the sets $P_i$ are pairwise disjoint, and a previously exhausted color has no edge in any later residual graph. In particular, positive stages never repeat a color.

After $k$ stages, choose any $U\subseteq R_k$ and form the principal vertex set

$$
T=P_1\sqcup\cdots\sqcup P_k\sqcup U.
$$

**Lemma.** With iterated coefficient extraction in the displayed color order,

$$
\left[x_{s_1}^{2m_1}\cdots x_{s_k}^{2m_k}\right]\det A_T
=(-1)^{m_1+\cdots+m_k}\det A_U.
\tag{1}
$$

**Proof.** Consider stage one. Its $m_1$ edges are all the edges of color $s_1$ on $T$, since their endpoints were all included in $T$. Each edge provides exactly two directed matrix entries, and a determinant term uses each directed entry at most once. Hence the exponent of $x_{s_1}$ is at most $2m_1$.

Attaining $2m_1$ requires using both directed entries of every one of these $m_1$ edges. For an edge $ab$, this forces the permutation assignments $a\mapsto b$ and $b\mapsto a$. Therefore every such edge is a transposition, and no longer permutation cycle can pass through its endpoints. The product of its two edge signs is $\sigma_{ab}^2=1$, while its permutation sign is $-1$. Removing all these transpositions gives

$$
[x_{s_1}^{2m_1}]\det A_T=(-1)^{m_1}\det A_{T\setminus P_1}.
$$

Now the color-$s_2$ edges on $T\setminus P_1$ are exactly $E_2$: the construction retained all their endpoints and there are no additional surviving color-$s_2$ edges in $R_1$. Repeat the argument, and continue inductively. This proves (1). $\square$

This is stronger than merely selecting a plausible leading term: it identifies its complete remaining coefficient polynomial. Edges of a later selected color that touched an earlier deleted endpoint cause no problem, because that endpoint has already been forced into an earlier transposition. Omitting an edge of a currently selected color would invalidate this particular proof; exhaustion is essential.

## Tail coefficient

Assume every edge of the final residual graph on $R_k$ has a different color. Choose a vertex-disjoint union $H$ consisting of $d$ doubled edges and $c$ simple odd cycles, and let $U=V(H)$. The doubled edge means a permutation $2$-cycle, not a second edge of the underlying simple graph. Write $D$ for its undirected edge set and $\mathcal C$ for its cycle set. Define

$$
M_H=
\prod_{e\in D}x_{\operatorname{col}(e)}^2
\prod_{K\in\mathcal C}\prod_{e\in E(K)}x_{\operatorname{col}(e)}.
$$

**Lemma.** The coefficient of $M_H$ in $\det A_U$ is

$$
[M_H]\det A_U
=(-1)^d2^c
\prod_{K\in\mathcal C}\prod_{e\in E(K)}\sigma_e.
\tag{2}
$$

**Proof.** Distinct edge colors force every determinant term contributing to $M_H$ to have exactly the undirected support of $H$. Any other edge on $U$ introduces a variable absent from $M_H$. A doubled edge has exponent two and therefore forces both orientations, giving its transposition with contribution $-1$ after removing its variable factor.

On a selected simple cycle, every edge occurs once. At each vertex, the determinant permutation must have one incoming and one outgoing edge. Choosing one edge orientation therefore forces all the others; there are exactly two choices, the two cyclic orientations. Reversing the cycle preserves the product of entry signs because the matrix is symmetric. An odd cycle of length $\ell$ has permutation sign $(-1)^{\ell-1}=1$, so its two terms add to twice the product of its edge signs. Distinct components contribute independently, proving (2). $\square$

Combining (1) and (2), the full principal determinant has the monomial

$$
\left(\prod_{i=1}^k x_{s_i}^{2m_i}\right)M_H
$$

with exact coefficient

$$
(-1)^{m_1+\cdots+m_k+d}2^c
\prod_{K\in\mathcal C}\prod_{e\in E(K)}\sigma_e.
\tag{3}
$$

No tail color equals a prefix color, since an exhausted color has no remaining edge. In particular, (3) is nonzero over $\mathbb C$, and also in every odd characteristic.

Oddness of the tail cycles is not required for nonvanishing of a symmetric determinant. An even cycle also has two equal contributions, now with cycle permutation sign $-1$. Restricting to odd cycles is useful because an even cycle can instead be covered by alternate doubled edges with the same number of vertices.

The distinct-color hypothesis may be weakened to uniqueness, within the chosen induced graph on $U$, of every color used in $M_H$. Merely requiring the selected edges to have distinct colors is insufficient if an unselected edge on $U$ repeats one of those colors.

## Double-cover matching

For a finite simple graph $G$ on vertex set $R$, let $B(G)$ have left and right copies of $R$, with edges $u_Lv_R$ and $v_Lu_R$ whenever $uv$ is an edge of $G$. Let $\nu(B(G))$ be its maximum matching cardinality.

**Theorem.**

$$
\nu(B(G))=
\max_H |V(H)|,
\tag{4}
$$

where $H$ ranges over vertex-disjoint unions of doubled edges and simple odd cycles of $G$.

**Proof.** Given $H$, put both orientations of each doubled edge in $B(G)$ and orient each odd cycle cyclically. Every covered original vertex has exactly one incoming and one outgoing arc, so this gives a matching in $B(G)$ of cardinality $|V(H)|$. This proves the inequality from right to left.

Conversely, let $M$ be a maximum matching in $B(G)$, and interpret a matched edge $u_Lv_R$ as a directed arc $u\to v$ on $R$. Every original vertex has indegree and outdegree at most one, so the arcs form vertex-disjoint directed paths and directed cycles. A pair of opposite arcs is a directed $2$-cycle.

For a directed path with $j$ arcs and vertices $v_0,\ldots,v_j$, replace the path by doubled alternate edges $v_0v_1,v_2v_3,\ldots$. The new arcs again form a double-cover matching, and their number is

$$
2\left\lfloor\frac{j+1}{2}\right\rfloor.
$$

If $j$ were odd, this number would be $j+1$, contradicting maximal cardinality of $M$. Thus every nontrivial path in $M$ has even length. The indicated replacement then preserves its $j$ arcs and covers exactly $j$ original vertices, omitting one endpoint.

Replace every even directed cycle by alternating doubled edges; this also preserves its arc count and covers all its vertices. Retain every odd directed cycle as its underlying simple odd cycle. All replacements are confined to vertex-disjoint components, so they combine to a union $H$ of the required type covering exactly $|M|$ original vertices. This proves the reverse inequality. $\square$

Isolated vertices are paths with no arc and remain uncovered. The normalization also shows that, for any maximum double-cover matching, its directed path components account for exactly the deficiency $|R|-\nu(B(G))$, one uncovered vertex per path component including isolated vertices.

The proof requires a **maximum**, not merely maximal, matching. It does not claim that a maximum matching can be invariant under swapping the two copies. For a triangle, the maximum cardinality is three, realized by either cyclic orientation, whereas a swap-invariant matching has cardinality at most two.

Terminology varies: (4) concerns a perfect $2$-matching on a chosen subset, with edge multiplicity two allowed and degree exactly two on every covered vertex. It should not be confused with merely maximizing the number of vertices incident to an arbitrary simple subgraph of maximum degree two, which may retain paths.

An equivalent deficiency formula follows from the deficient form of Hall's theorem:

$$
|R|-\nu(B(G))
=\max_{X\subseteq R}\bigl(|X|-|N_G(X)|\bigr)
=\max_{I\text{ independent}}\bigl(|I|-|N_G(I)|\bigr).
\tag{5}
$$

For the last equality, put $I=X\setminus N_G(X)$. Then $I$ is independent and $N_G(I)\subseteq N_G(X)\setminus X$, giving

$$
|X|-|N_G(X)|
=|I|-|N_G(X)\setminus X|
\leq |I|-|N_G(I)|.
$$

Thus odd cycles can improve on an ordinary matching, but a large independent-set neighborhood deficit remains a genuine obstruction to this fixed tail.

## Certificate scope

A replay certificate only needs to establish the exact prefix exhaustion, the relevant tail-color uniqueness, and the disjoint edge/cycle cover actually obtained. Optimality of the double-cover matching is unnecessary to certify that attained rank lower bound. If optimality is claimed for the fixed residual graph, retain a matching and a bipartite vertex cover of equal cardinality, or an equivalent Hall witness.

If the prefix deletes $2\sum_i m_i$ vertices and the certified tail covers $s$ vertices, (3) proves

$$
\operatorname{rank}A_C\geq 2\sum_i m_i+s
$$

on a nonempty Zariski-open set. It does not prove that this reaches the cohomological target. In the exterior application, the unavoidable image of $d_C:\Lambda^{p-q}V\to\Lambda^pV$ lies in the radical, and

$$
h_C^p=\binom Np-r_{p-q}(C)-\operatorname{rank}A_C.
$$

Any claimed endpoint cohomology bound must also supply the required lower bound on $r_{p-q}(C)$. At $N=q+2p$, degree $p$ is the lower endpoint of the closed central window and belongs to the zero-index residue, so a critical determinant result alone neither proves nor refutes fixed-dimensional RC.

The double-cover normalization was independently checked by a separate reviewing agent. Its key caveat, that a maximum matching need not be invariant under swapping the two copies, is included above. The determinant argument is fully supplied here rather than inferred from the skew-symmetric case, where odd-cycle reversal instead cancels.
