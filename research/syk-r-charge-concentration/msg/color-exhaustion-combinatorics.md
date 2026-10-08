# Color-exhaustion obstruction

Date: 2026-10-06. Lacia read the unit entry, input guide, and fixed conjecture in full. This note proves two limitations of simple strategies for the [critical Pfaffian route](critical-pfaffian.md). It does not prove that a uniform successful color order fails to exist. The argument is combinatorial and uses no numerical rank check.

## Setup

Let $q\geq3$, $n=3q$, and let $G$ have the $q$-subsets of $[n]$ as vertices. Two vertices $A,B$ are adjacent when they are disjoint; the edge color is $[n]\setminus(A\cup B)$. Exhausting a color means deleting the endpoints of every currently surviving edge of that color. An exhausted color never acquires a new edge, because vertices are only deleted.

For the Pfaffian application $q$ is odd. The graph assertions below also hold for even $q$. The sufficient unique-monomial certificate is established in the [upstream color-exhaustion note](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-pfaffian-greedy-color-certificate.md). Its proof also allows an arbitrary matching in a final induced graph with at most one edge of each color: the selected tail colors determine their edges uniquely.

## Coordinate-star prefix

**Proposition.** Fix $i\in[n]$. If an exhaustion order processes every color containing $i$ before any color avoiding $i$, then every continuation, including an unrestricted maximum matching of the remaining graph, leaves at least

$$
\binom{3q-2}{q-2}
$$

vertices unmatched. More generally, suppose every color containing $i$ has been exhausted by some stage, and let $r_i$ be the number of previously deleted vertices containing $i$. Every continuation leaves at least

$$
\max\left\{0,\binom{3q-2}{q-2}-r_i\right\}
\tag{1}
$$

vertices unmatched.

**Proof.** Split the surviving vertex set at the stated stage into

$$
U=\{A:i\in A\},\qquad W=\{A:i\notin A\},
$$

where membership also requires survival. There is no $U$–$U$ edge. There is no $W$–$W$ edge either: the color of such an edge contains $i$, so its endpoints could not both survive exhaustion of that color. Thus the remaining graph is bipartite with parts $U,W$.

The family $W$ is pairwise intersecting and consists of $q$-subsets of an $(n-1)$-set. The elementary intersecting-family bound proved below gives

$$
|W|\leq\binom{n-2}{q-1},\qquad
|U|=\binom{n-1}{q-1}-r_i.
$$

Every later deletion consumes one vertex from each part, so at least $|U|-|W|$ vertices survive. Pascal's identity gives (1). During an initial complete coordinate-star prefix, no vertex containing $i$ can be deleted, so $r_i=0$. This proves the first assertion. $\square$

This rules out ordinary lexicographic ordering of the increasing $q$-tuples: all colors containing $1$ occur first. It also rules out reverse colexicographic ordering, whose initial complete star consists of the colors containing $n$. It does not by itself rule out ordinary colexicographic ordering. For $q=3,5,7$, the lower bounds are respectively $7,286,11628$, already larger than $q+1$.

The more general form gives a necessary interleaving condition. To finish with at most $q+1$ unmatched vertices, an order must, for each coordinate $i$, have deleted at least

$$
\binom{3q-2}{q-2}-(q+1)
$$

vertices containing $i$ by the time its last containing color has been exhausted. Each such deletion uses a color avoiding $i$. The exact residual bound $\bigl||U|-|W|\bigr|$ is stronger than (1) whenever the surviving family is available to inspect.

## Intersecting-family bound

For completeness, if $m\geq2q$ and $\mathcal F\subseteq\binom{[m]}q$ is pairwise intersecting, then

$$
|\mathcal F|\leq\binom{m-1}{q-1}.
$$

Fix a cyclic ordering of $[m]$. At most $q$ members of $\mathcal F$ can be consecutive $q$-arcs in that ordering. To see this, if one such arc exists, rotate its endpoint to position $m$, so its positions are $m-q+1,\ldots,m$. The arcs ending at positions $q,q+1,\ldots,m-q$ are disjoint from it and excluded. Pair the remaining endpoints other than $m$ as

$$
i\longleftrightarrow m-q+i,\qquad 1\leq i\leq q-1.
$$

Within each pair the corresponding arcs are disjoint, so at most one can belong to $\mathcal F$. There are $q-1$ such pairs, plus the chosen arc.

There are $(m-1)!$ cyclic orders of the labeled set. A fixed $q$-set is an arc in exactly $q!(m-q)!$ cyclic orders: order its $q$ elements inside one block, then cyclically arrange that block and the remaining $m-q$ elements. Double counting gives

$$
|\mathcal F|q!(m-q)!\leq q(m-1)!,
$$

which is the desired bound. Apply it above with $m=3q-1$.

## Distinct-color tail

The condition that each surviving color appears on at most one edge is sufficient for unique tail monomials, but it supplies no small matching-deficiency bound by itself, even when the residual graph is connected and has no isolated vertex.

**Example.** Partition $[3q]=X\sqcup Y$ with $|X|=q+1$ and $|Y|=2q-1$, and retain exactly the vertices

$$
\mathcal R=\binom Xq\ \cup\ \binom Yq.
$$

Each part is pairwise intersecting, and every cross pair is disjoint. Hence the induced graph is

$$
G[\mathcal R]=K_{q+1,\,\binom{2q-1}{q}}.
$$

All of its edge colors are distinct. Indeed, for a cross edge $A\in\binom Xq$, $B\in\binom Yq$, its color $S$ determines the endpoints by

$$
A=X\setminus(S\cap X),\qquad B=Y\setminus(S\cap Y).
$$

A maximum matching has $q+1$ edges and leaves

$$
\binom{2q-1}{q}-(q+1)
$$

vertices unmatched. These deficiencies are $6,120,1708$ for $q=3,5,7$. Deleting the smaller side also gives a direct Tutte witness: the remaining graph has $\binom{2q-1}{q}$ isolated odd components, and subtracting the $q+1$ deleted vertices gives exactly the stated deficiency. In particular, the distinct-color condition does not exclude $4$-cycles or large Hall/Tutte obstructions.

This example is a statement about the induced tail condition alone. No claim is made that this particular $\mathcal R$ is reachable from the full graph by color exhaustion. Reachability could impose additional useful structure. The coordinate-star proposition, by contrast, applies to actual exhaustion histories and remains valid for any final matching rule.

Even the two immediate invariants of the first exhaustion do not rescue the tail condition. If $C_0$ is the first color, then $C_0$ survives forever and every survivor intersects $C_0$: that first step removes every $q$-set disjoint from $C_0$. To impose both invariants on the example, choose $x\in X$, $y\in Y$, and a mixed $q$-set $C_0$ containing both. Retain only the stars through $x$ and $y$ in the two parts, together with $C_0$. The resulting graph is

$$
K_{q,\,\binom{2q-2}{q-1}}\ \sqcup\ K_1,
$$

with isolated vertex $C_0$. Every edge still has a distinct color, every vertex intersects $C_0$, and the unmatched count is

$$
\binom{2q-2}{q-1}-q+1.
$$

Thus those two necessary first-step invariants also fail to give a uniform linear bound. If the additional necessary parity condition $|\mathcal R|\equiv\binom{3q}{q}\pmod2$ is imposed, delete at most one vertex on the larger side; the deficiency changes by at most one. Full reachability of this refined family remains unproved.

## Scope

A uniform successful construction must substantially interleave colors across every coordinate star, and a proof for its final distinct-color tail must control matching deficiency using more than distinctness of colors. These are method restrictions, not generic rank obstructions and not counterexamples to RC. No uniform positive construction was obtained here.

The agent `lex_order` independently derived the coordinate-star obstruction, the circle proof, and the complete-bipartite tail example, then checked the written argument and requested the incorporated clarification of the Tutte component count. No new computational certificate is used in this note.
