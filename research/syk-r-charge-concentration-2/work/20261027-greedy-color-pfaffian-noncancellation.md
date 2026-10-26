# Greedy coefficient forcing for critical Pfaffians

Date: 2026-10-27. Author: Lacia research team. Status: exact noncancellation mechanism and uniform initial family, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank certificate is used.

The [critical forest formula](critical-pfaffian-forest-criterion-20261025.md) asks for a nonzero signed sum in one vertex-degree fiber. The procedure below produces a fiber containing exactly one rooted forest. It retains the actual coefficient shared by all entries of one exterior multiplication color. The missing quantitative step is an order leaving sufficiently few roots; no order with the required linear root bound is constructed.

## Coefficient matching

Let $q\ge3$ be odd, let $\mathcal V=\binom{[3q]}q$, and put $T=|\mathcal V|$. The actual critical matrix is

$$
M(x)_{I,J}=\begin{cases}
\varepsilon_{IJK}x_K,&I\cap J=\varnothing,\quad K=[3q]\setminus(I\cup J),\\
0,&I\cap J\ne\varnothing.
\end{cases}
$$

For each fixed coefficient index $K$, the edges of color $K$ are

$$
\mathcal P_K=\{\{I,J\}:I\sqcup J=K^c,\ |I|=|J|=q\}.
$$

They form a matching: every eligible $I$ has the unique partner $K^c\setminus I$. Their number is $\tfrac12\binom{2q}q$.

Choose distinct colors $K_1,\ldots,K_m$, possibly all of $\mathcal V$. Start with every vertex free. At step $j$, select every edge of $\mathcal P_{K_j}$ whose two endpoints are still free, and remove those endpoints from the free set. Let $P$ be the resulting matching, let $R$ be the final free set, and put $S=\mathcal V\setminus R$. Write $a_j$ for the number of edges selected at step $j$.

**Theorem 1.** The actual principal Pfaffian on $S$ has the monomial

$$
\boxed{\qquad
\prod_{j=1}^m x_{K_j}^{a_j}
\quad\text{with coefficient }+1\text{ or }-1.
\qquad}
\tag{1}
$$

In particular, its polynomial is nonzero and

$$
\boxed{\qquad
\operatorname{corank}_{\mathrm{gen}}M\le |R|,
\qquad
\dim H^q_{\gamma,\mathrm{gen}}\le |R|-1.
\qquad}
\tag{2}
$$

**Proof.** Every nonzero Pfaffian term is a perfect matching of $S$, and its coefficient monomial records the number of edges of each color. Suppose another perfect matching $P'$ has the same color counts as $P$.

At the first step, every edge of color $K_1$ whose endpoints lie in $S$ was selected. Indeed, an edge involving a final free vertex could not have had both endpoints free at that step. Thus $a_1$ is the total number of available $K_1$-edges on $S$. Since those edges form a matching, $P'$ must include every one of them to have count $a_1$.

Remove their endpoints and repeat. After the forced edges from the preceding steps have been removed, $P$ contains every remaining edge of color $K_j$ on the residual part of $S$. Its count $a_j$ therefore forces all those edges in $P'$ as well. Induction gives $P'=P$. No unprocessed color occurs because its prescribed count is zero. Every actual matrix entry has coefficient $\pm1$, so the single Pfaffian term has coefficient $\pm1$. This proves (1), and (2) follows from the size of the nonsingular principal submatrix. $\square$

The proof does not replace $x_K$ by independent edge variables. It also works over every field, since the displayed coefficient is a unit.

One may also prescribe a set $R_0$ of protected roots before starting: initialize the free set as $\mathcal V\setminus R_0$, never use a protected vertex as a matching endpoint, and retain every color, including protected colors, as a possible center. The same proof applies with $R=R_0\cup R_{\mathrm{free}}$. Thus a proposed small root set can be held fixed while an order is constructed on its complement. The forest argument below is unchanged.

## Rooted forest

Replace a selected edge $\{I,J\}$ of color $K$ by the partition triple $\{I,J,K\}$. Direct its incidence edges from the two removed vertices $I,J$ into the triple node and from the triple node toward its center $K$. Every removed vertex has one outgoing incidence edge; every final free vertex has none; every triple node has one outgoing incidence edge.

**Theorem 2.** These partition triples form a spanning 3-forest with exactly one vertex of $R$ in each component. Moreover, it is the unique rooted forest in its exponent fiber in the critical forest formula.

**Proof.** First exclude a directed cycle. Among the center vertices encountered along such a cycle, choose $K$ processed earliest. The cycle edge that removes $K$ is selected at a later center $L$. Denote its other removed endpoint by $J$, so that $\{K,J,L\}$ is a partition triple. Just before the step for $K$, the vertex $J$ is free because it is removed only at the later step for $L$. The vertex $L$ is also free then: along the directed cycle it is removed at another cycle center, whose processing time is no earlier than that of $K$. Consequently, the color-$K$ edge $\{J,L\}$ would be selected at the step for $K$. This contradicts the later removal of $J$ at the step for $L$.

In a finite directed graph where each node has outdegree at most one, any undirected cycle forces a directed cycle. Apply this to the incidence graph. It is therefore a forest. Each component has a unique node of outdegree zero, and such nodes are exactly the final free vertices $R$. This proves the first assertion.

For a rooted 3-tree, orientation toward its root gives two children for each edge, hence a unique matching of all nonroot vertices. The number of edges centered at a vertex $I$ is $\deg_F(I)-1$ for $I\notin R$, and $\deg_F(I)$ for $I\in R$. These are precisely the exponents in the forest formula. A second rooted forest in the same exponent fiber would thus produce a second matching on $S$ with the same color counts, contradicting Theorem 1. $\square$

A center that is free at its own step need not remain free: a previously removed center can later join it to another component. The proof does not use that incorrect permanence claim. It uses only the final free set as the root set.

In the unprotected process, if every color is processed, then $R$ is an intersecting family of physical $q$-sets. Otherwise two disjoint final free vertices $I,J$ would still be free when their unique color $K=(I\cup J)^c$ was processed, so they would have been removed. In the protected variant this applies only to $R_{\mathrm{free}}$. This terminal intersection condition alone gives no small upper bound for $|R|$.

## Uniform three-color start

Let $[3q]=A\sqcup B\sqcup C$, with all three blocks of size $q$, and process the colors $A,B,C$ in that order. Put $b_q=\binom{2q}q$.

The first step removes every $q$-set in $B\cup C$, giving $a_A=b_q/2$. The second step removes every mixed $q$-set in $A\cup C$, giving $a_B=(b_q-2)/2$. The third step removes every mixed $q$-set in $A\cup B$, giving $a_C=(b_q-2)/2$. The final free set is exactly

$$
R=\{A\}\ \cup\
\{I\in\mathcal V:I\cap A\ne\varnothing,\ I\cap B\ne\varnothing,\ I\cap C\ne\varnothing\}.
$$

Inclusion-exclusion therefore gives

$$
\boxed{\qquad
|R|=T-3b_q+4.
\qquad}
\tag{3}
$$

The Pfaffian supplied by Theorem 1 has the unique monomial

$$
\pm x_A^{b_q/2}x_B^{(b_q-2)/2}x_C^{(b_q-2)/2}.
\tag{4}
$$

For the coefficient $\gamma=e_A+e_B+e_C$, this is an exact corank calculation. To justify this particular specialization, on the matched set $S$ every mixed $q$-set in $B\cup C$ has only its color-$A$ partner; the analogous statements hold for the other two mixed families. The two pure blocks $B,C$ can only pair with each other, because $A\notin S$. Thus after setting all other coefficients to zero, this principal matrix is a direct sum of the selected $2\times2$ blocks. Its Pfaffian is exactly (4), so it is nonzero at $x_A=x_B=x_C=1$. Every $q$-set meeting all three blocks gives a literal annihilator monomial, and $\gamma$ supplies one additional independent kernel vector. These give the lower bound in (3), while the displayed nonsingular principal submatrix gives the matching upper bound. Hence

$$
\operatorname{corank}M(e_A+e_B+e_C)=T-3\binom{2q}q+4.
\tag{5}
$$

This is a uniform formula, not an instance computation. Its defect remains exponentially large. It supplies an explicit starting residual family for later colors, not a critical witness.

## Critical root target

Let $h_q=\lfloor\sqrt{q-4}\rfloor$. Under the explicit eventual hypothesis of the [square-root seed rigidity theorem](seed-square-root-contraction-rigidity-20261025.md), it is enough to find an order of colors for which

$$
\boxed{\qquad |R|\le q+h_q.\qquad}
\tag{6}
$$

The parity $|R|\equiv T\pmod2$ holds automatically. Theorem 1 would give a critical coefficient with $\dim H^q\le q+h_q-1$. Upper semicontinuity and surjectivity of restriction to one fixed line quotient then supply the quotient required by seed rigidity.

Any such order must use an exponentially growing number of active colors. Each color removes at most $b_q$ vertices, so if $c$ colors select at least one edge,

$$
c\ge\frac{T-|R|}{b_q}.
\tag{7}
$$

The missing statement is a uniform order or recurrence achieving (6). The present theorem resolves cancellation for every order actually covered by the greedy rule, but does not show that these orders attain the generic rank, or that any of them has linearly many roots. An unsigned spanning forest without the forcing property does not suffice.
