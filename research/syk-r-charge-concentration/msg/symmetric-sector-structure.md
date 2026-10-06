# Symmetric sector structure after two disjoint colors

Date: 2026-10-06. Independent combinatorial analysis of the graph used in [the symmetric determinant certificate](symmetric-critical-proof.md). The unit entry, input guide, and fixed conjecture were read. No rank computation or large enumeration is used.

## Result

Let $q\geq3$, $p=q+1$, and $N=3q+2$. Partition the ground set as

$$
\Omega=A\sqcup B\sqcup Z,
\qquad |A|=|B|=q,\quad |Z|=q+2.
$$

On the graph of $p$-subsets, adjacent when disjoint and colored by the $q$-element complement of their union, exhaust color $A$ and then color $B$.

The surviving graph has exactly $N$ isolated vertices:

$$
\mathcal I=\{A\cup\{v\}:v\notin A\}
\sqcup\{B\cup\{a\}:a\in A\}.
\tag{1}
$$

Its nonisolated vertex set is

$$
\mathcal H=
\left\{I\in\binom{\Omega}{q+1}:
1\leq |I\cap A|\leq q-1,
\quad1\leq |I\cap B|\leq q-1\right\}.
\tag{2}
$$

**Theorem.** The disjointness graph on $\mathcal H$ has a perfect matching in its bipartite double cover, and consequently a spanning disjoint union of doubled edges and simple odd cycles. Thus the maximum number of residual vertices covered by such a union is exactly $|R_2|-N$.

This theorem does not require $q$ to be odd. Oddness is needed in the intended application to make $p$ even and the exterior matrix symmetric. The theorem is a graph-support statement: it does not prove the tail-color uniqueness or coefficient noncancellation required for an exterior determinant certificate.

An ordinary perfect matching cannot be substituted for any odd $q$: the identity

$$
\binom{3q+2}{q+1}=2\binom{3q+2}{q}
$$

and formula (5) give $|\mathcal H|\equiv q\pmod2$. Thus $|\mathcal H|$ is odd throughout the intended range, and every spanning $2$-matching must contain an odd cycle. For example, $q=3$ gives $|\mathcal H|=189$.

## Residual set

Color $A$ is the perfect matching on all $p$-subsets of $\Omega\setminus A$, which has size $2p$. Therefore its exhaustion removes exactly the vertices disjoint from $A$. The first residual set is

$$
R_1=\{I:|I|=p,\ I\cap A\neq\varnothing\}.
$$

A color-$B$ edge has endpoints $I$ and $(A\sqcup Z)\setminus I$. Both endpoints lie in $R_1$ precisely when

$$
I\cap B=\varnothing,
\qquad 1\leq |I\cap A|\leq q-1.
$$

Hence

$$
R_2=
\{I:|I|=p,\ I\cap A\neq\varnothing,\ I\cap B\neq\varnothing\}
\cup\{I:|I|=p,\ A\subset I\}.
\tag{3}
$$

Every $A\cup\{v\}$ is isolated because every residual vertex meets $A$. For $B\cup\{a\}$, any disjoint residual vertex must avoid $B$, so by (3) it must contain $A$; this is impossible because it would contain $a$. The two displayed families in (1) are disjoint for $q\geq2$, and their total cardinality is $(2q+2)+q=N$.

Removing these vertices from (3) gives exactly (2). Every vertex of (2) has a neighbor in (2), as follows either from the theorem proved below or directly: the complement of $I$ contains between $1$ and $q-1$ elements of each of $A$ and $B$, and has $2q+1$ elements in total. Choose one available element from each of $A$ and $B$, then choose another $q-1$ elements arbitrarily from the remaining complement. The resulting $(q+1)$-subset belongs to (2) and is disjoint from $I$. Thus (1) lists every isolated vertex.

For reference, the number of vertices removed at the second stage is

$$
2m_B=\binom{2q+2}{q+1}-2q-4.
\tag{4}
$$

Indeed, among the $p$-subsets of $A\sqcup Z$, exclude the $q+2$ sets with zero $A$-elements and the $q+2$ sets containing all of $A$. Consequently

$$
|R_2|=\binom{3q+2}{q+1}-2\binom{2q+2}{q+1}+2q+4,
$$

$$
|\mathcal H|=\binom{3q+2}{q+1}-2\binom{2q+2}{q+1}-q+2.
\tag{5}
$$

## Symmetric chain construction

All ranks in the following proof are ordinary subset cardinalities, including on truncated Boolean posets. A symmetric chain in a poset of ambient rank $n$ is a saturated chain whose initial and final ranks sum to $n$.

**Product lemma.** A product of posets with symmetric chain decompositions has a symmetric chain decomposition, with ambient rank the sum of the ambient ranks.

**Proof.** It is enough to decompose a product of two chains. After shifting the starting ranks, such a product is the grid

$$
\{0,\ldots,r\}\times\{0,\ldots,s\},
$$

ranked by the coordinate sum. Assume $r\geq s$, interchanging the coordinates otherwise. For $k=0,\ldots,s$, take the chain

$$
(0,k),(1,k),\ldots,(r-k,k),
(r-k,k+1),\ldots,(r-k,s).
\tag{6}
$$

These chains partition the grid: the first removes its bottom row and rightmost column, and each subsequent chain does the same to the remaining rectangle. Their endpoint ranks are $k$ and $r+s-k$. Restoring the starting ranks preserves symmetry relative to the sum of the two original ambient ranks, since the original chains were symmetric. Apply this to every pair of chains in the factor decompositions. $\square$

The one-element Boolean poset is a chain, so the product lemma inductively constructs a symmetric chain decomposition of every Boolean poset $2^X$. In any such decomposition, the chain containing $\varnothing$ also contains $X$: symmetry forces its endpoint rank to be $|X|$. Deleting $\varnothing$ and $X$ therefore shortens exactly this chain at both ends and leaves a symmetric chain decomposition of

$$
2^X\setminus\{\varnothing,X\}
$$

relative to the same ambient rank $|X|$, provided $|X|\geq2$.

Apply these observations to

$$
\mathcal P=
\bigl(2^A\setminus\{\varnothing,A\}\bigr)
\times
\bigl(2^B\setminus\{\varnothing,B\}\bigr)
\times 2^Z,
\tag{7}
$$

ordered by inclusion after identifying a triple with its union. This poset has a symmetric chain decomposition of ambient rank $N$. It is also closed under complementation in $\Omega$. Its rank-$p$ level is precisely $\mathcal H$.

Because $p\leq N/2$, each chain containing a rank-$p$ element also contains a unique rank-$(N-p)$ element. Conversely, every chain containing rank $N-p$ also contains rank $p$. Pair the two elements along each such chain, writing

$$
u:\mathcal P_p\longrightarrow\mathcal P_{N-p}.
$$

This is a bijection satisfying $I\subseteq u(I)$. Complementation then gives a bijection

$$
\phi:\mathcal H\longrightarrow\mathcal H,
\qquad \phi(I)=\Omega\setminus u(I),
\qquad I\cap\phi(I)=\varnothing.
\tag{8}
$$

The edges $I_L\phi(I)_R$ form a perfect matching of the bipartite double cover. This also gives an explicit Hall injection for every $X\subseteq\mathcal H$:

$$
\phi(X)\subseteq N_{\mathcal H}(X),
\qquad |N_{\mathcal H}(X)|\geq|X|.
\tag{9}
$$

The permutation $\phi$ has no fixed points because its values are disjoint from its nonempty arguments. Decompose it into cycles. Retain each odd cycle as a simple odd cycle in the graph; replace each even cycle by alternating doubled edges. These components are vertex-disjoint and cover every vertex of $\mathcal H$. This proves the theorem without an optimization algorithm. $\square$

## Sector interpretation

The usual sector of a vertex is $(a,b,z)=(|I\cap A|,|I\cap B|,|I\cap Z|)$, where

$$
1\leq a,b\leq q-1,\qquad a+b+z=q+1.
$$

It has size

$$
n_{a,b,z}=\binom qa\binom qb\binom{q+2}z.
$$

Edges between sectors $(a,b,z)$ and $(a',b',z')$ exist exactly when

$$
a+a'\leq q,\qquad b+b'\leq q,\qquad z+z'\leq q+2.
\tag{10}
$$

For a fixed vertex in the first sector, the number of neighbors in the second is

$$
\binom{q-a}{a'}\binom{q-b}{b'}\binom{q+2-z}{z'}.
\tag{11}
$$

Thus every sector pair is biregular. Averaging the perfect double-cover matching (8) over $\mathfrak S_A\times\mathfrak S_B\times\mathfrak S_Z$ yields a sector-invariant fractional perfect matching; averaging also with its transpose makes its edge weights symmetric. Equations (10)–(11) therefore have a feasible sector transport with marginals $n_{a,b,z}$ for every $q\geq3$. The chain argument proves feasibility uniformly without requiring a closed formula for the transport weights.

## Certificate boundary

The two exhausted colors remove $2m_A+2m_B$ vertices, and the graph construction covers every other vertex except the $N$ isolates. Ignoring color collisions, its total coverage is therefore exactly

$$
\binom Np-N.
\tag{12}
$$

At $(N,p)=(3q+2,q+1)$ this is the rank allowed by the generic $N$-dimensional incoming image $C\wedge V$. The incoming rank is witnessed already by $C=e_A+e_B$: the monomial supports appearing for different coordinate basis vectors are disjoint, and every coordinate vector has at least one nonzero image term, so these $N$ images are linearly independent. However, (12) is **not a proved rank lower bound**. The post-prefix graph still has repeated colors; the chain construction controls disjointness and coverage, but supplies no uniqueness statement for the induced edge-color monomial. Different permutation terms with the same color monomial may cancel with the exterior signs. The exact tail coefficient theorem in [the symmetric determinant proof](symmetric-critical-proof.md) cannot be invoked from coverage alone.

The remaining gap is therefore algebraic or colored-combinatorial, rather than a Hall obstruction in this particular two-color residual graph. Further color exhaustion could change that conclusion by creating new isolated vertices or independent-set deficits; the present theorem applies to the residual immediately after the specified two colors.

The rank-$p$ level itself is a zero-index endpoint at odd $N=3q+2$. Even a valid determinant of size (12), together with the incoming rank, would be an endpoint result and would not alone establish the complete all-dimensional RC statement.

An independent reviewing agent checked the residual description, isolate count, symmetric chain construction, Hall injection, double-cover matching, normalization to odd cycles and doubled edges, and displayed graph counts. The review found no gap in this combinatorial theorem. It did not separately review the final RC-scope paragraph; that paragraph follows directly from the fixed conjecture's zero-index formula with $(N-q)/2=q+1$ for odd $q$.
