# Conormal pencil extension review

Date: 2026-10-06. Reviewer: Lacia (`conormal_pencil_review`), initially uninvolved in the construction. **Pass** for the special-family theorem in [the extension note](conormal-pencil-extension.md): for the stated four-term pencil and every odd $q\ge5$,

$$
\dim(L^2+RT)-\dim L
\ge \binom{2q}{q}-(8q^2-3q+4)>0.
$$

The source was read in full. This review independently reconstructs the monomial criterion and complement count, including an alternative Johnson-graph count and the cubic boundary. A delegated checker, initially uninvolved in the derivation, separately verified the shadow bound and binomial comparison. No exterior matrix, nullspace, product-space rank computation, or earlier certificate was rerun. The result concerns this specified family; it proves neither the conormal inequality on all relevant reachable strata nor RC.

## Monomial criterion

Write $s=q-1$, and let $a,b,c$ be volumes of the pairwise disjoint $s$-dimensional blocks $A,B,C$. For

$$
\alpha=xa+xc+yb+yc,
$$

a basis monomial annihilates every displayed term if and only if its support meets all four supports. If it contains both $x,y$, it is divisible by $xy$. If it contains only $x$, it must additionally meet $B,C$; if it contains only $y$, it must meet $A,C$; if it contains neither, it must meet all three blocks. This proves the source's exact description

$$
I=(xy,xBC,yAC,ABC).
$$

It is used only as a monomial subspace of the actual annihilator: $I_q\subseteq L$. No equality with the full annihilator is asserted or required.

For a selected support $D$ of size $2q$, let $(u,v,w)$ be its block occupancies. Membership of its monomial in $I_q^2$ is equivalent to the following table.

| Selected distinguished vector | Necessary and sufficient condition | Disjoint generator pair |
| --- | --- | --- |
| Both $x,y$ | $u,v,w\ge1$ | $xy$, $ABC$ |
| $x$ alone | $u\ge1$, $v,w\ge2$ | $xBC$, $ABC$ |
| $y$ alone | $v\ge1$, $u,w\ge2$ | $yAC$, $ABC$ |
| Neither | $u,v,w\ge2$ | $ABC$, $ABC$ |

Necessity follows by distributing $x,y$ between the two factors. In the first case they are either together, forcing an $ABC$ factor on the other side, or separate, forcing an $xBC$ and a $yAC$ factor. The latter alternative still implies the stated weaker requirements. In the remaining cases the displayed generator type is forced on the factor without a distinguished vector, or on both factors.

For sufficiency, choose disjoint instances of the generators in the final column. Their degrees are at most three, hence at most $q$. The remaining $2q-d_1-d_2$ selected vectors can be distributed arbitrarily to fill capacities $q-d_1$ and $q-d_2$, which are nonnegative and have exactly that sum. This constructs two disjoint degree-$q$ monomials in $I$. Their wedge is the target monomial up to a nonzero sign; no cancellation can remove this exhibited product. The unused distinguished vector $z$ is just another available filler.

## Occupancy count

The source's four counts are correct. Here the two columns specify absence or presence of $z$.

| Status of $x,y$ | $z$ absent | $z$ present |
| --- | ---: | ---: |
| Both present | $3$ | $6s$ |
| $x$ alone | $2s$ | $4s^2+3$ |
| $y$ alone | $2s$ | $4s^2+3$ |
| Neither | $0$ | $3s$ |

For both $x,y$, badness means an empty block. The other blocks have total occupancy $2s$ or $2s-1$, giving $3$ or $3(2s)$ choices. More than one empty block is impossible.

For $x$ alone, the block total is $2s+1$ or $2s$. At total $2s+1$, the only failures have exactly one vector in $B$ or $C$ and the other blocks full, giving $2s$. At total $2s$, an empty block gives three choices. A singleton $B$ gives $s$ choices for that vector and $2s$ choices for the omitted vector of $A\oplus C$; a singleton $C$ gives the same count. An empty $A$ cannot coexist with either singleton event. Simultaneous singleton $B,C$ would require $2s-2>s$ vectors in $A$, which is impossible for $s\ge4$. Thus all counted events are disjoint. The $y$ row follows by exchanging $A,B$.

For neither $x,y$, the block total is $2s+2$ or $2s+1$. A block of size at most one is impossible at the first total. At the second, exactly one block has one vector and the other blocks are full, giving $3s$ possibilities.

The sum is $8s^2+13s+9=8q^2-3q+4$, as claimed.

## Independent Johnson-graph count

There is a second direct way to count the same complement. Let $S_1,S_2,S_3,S_4$ be the supports of $xa,xc,yb,yc$, and let $K=V\setminus D$ denote the coordinate complement of a selected degree-$2q$ support. The occupancy criterion above is equivalently

$$
|D\cap S_i|\ge2\quad\text{for every }i.
$$

Since $|S_i|=|K|=q$, failure means $|K\cap S_i|\ge q-1$, or that $K$ lies in the closed radius-one Johnson ball about $S_i$ in $J(3q,q)$. Each such ball has size

$$
1+q(3q-q)=1+2q^2.
$$

Among the six center distances, $S_2,S_4$ are adjacent, $d(S_1,S_2)=d(S_3,S_4)=q-1$, and the other three distances are $q$. Thus for $q\ge5$ only the adjacent balls can intersect. To count their intersection, write their centers as $C\cup\{x\}$ and $C\cup\{y\}$, with $|C|=q-1$. A vertex within distance one of both is of one of two disjoint kinds:

* It contains all of $C$, plus one vector outside $C$: $3q-(q-1)=2q+1$ choices, including both centers.
* It omits one vector of $C$ and contains both $x,y$: $q-1$ choices.

The intersection therefore has $3q$ vertices. There is no triple intersection because every other center is at distance greater than two from at least one of these two centers. Consequently the union has size

$$
4(1+2q^2)-3q=8q^2-3q+4.
$$

This independent count matches every occupancy stratum in total. Since products of monomials remain monomials, their span has no hidden linear dependence beyond repeated supports. Hence

$$
\dim I_q^2=\binom{3q}{2q}-(8q^2-3q+4).
$$

## Shadow bound and comparison

Fix any nonzero coefficient $\alpha_S$ of any degree-$q$ form on a $3q$-dimensional coordinate space. Restrict the source columns of multiplication by $\alpha$ to $q$-subsets $U\subseteq S^c$, and target rows to $S\cup U'$ with $U'\subseteq S^c$ of size $q$. A matrix entry can be nonzero only if

$$
U\subseteq S\cup U'.
$$

Because $U$ is disjoint from $S$, this forces $U\subseteq U'$, hence $U=U'$. The diagonal entry is $\pm\alpha_S$, so this is an invertible square submatrix of size $\binom{2q}{q}$. Other coefficients of $\alpha$ cannot create off-diagonal entries in this submatrix. Therefore

$$
\dim L\le\binom{3q}{q}-\binom{2q}{q}.
$$

Together with $I_q^2\subseteq L^2\subseteq Q$, the exact monomial count gives the asserted lower bound on $\dim Q-\dim L$. The arithmetic also passes: for $f(q)=8q^2-3q+4$,

$$
\binom{10}{5}-f(5)=252-189=63,
\qquad
\frac{\binom{2q+2}{q+1}}{\binom{2q}{q}}
=4-\frac{2}{q+1}>3\quad(q\ge2),
$$

while $3f(q)-f(q+1)=16q^2-22q+3>0$ for every integer $q\ge2$. Induction proves strict positivity for every integer $q\ge5$, in particular every odd degree under consideration.

## Cubic boundary and scope

At $q=3$, each of the two center pairs formerly at distance $q-1$ is now at distance two. Two Johnson radius-one balls whose centers have distance two meet in four vertices: a common neighbor retains their common core and chooses one vector from each two-element difference. These two extra intersections are disjoint from all other pair intersections, because the relevant third centers have distance three. The bad-support union therefore has size

$$
4(1+2\cdot3^2)-3\cdot3-4-4=59.
$$

Thus the monomial-square dimension is $\binom93-59=25$, confirming the source's corrected boundary claim without using the full cubic rank calculation. The cited full cubic values $\dim L=30$ and $\dim Q=28$ retain their separate [analytic review](conormal-cubic-review.md); this review neither recomputes nor extends those values.

No correction to the extension theorem or its proof is required. The accepted content is the strict conormal inequality for this actual four-term pencil in odd degree at least five. It supplies no classification of lower-singular forms and no generic maximal-rank reachability assertion.
