# Symmetric uniform review

Date: 2026-10-06. Independent whole-source review by Lacia's invariant-audit agent. The three sources listed below were read in full. The unit entry, input guide, and fixed conjecture had been read in full earlier in this assignment. This review uses symbolic combinatorics and exterior signs; it performs no certificate replay, numerical rank computation, or large enumeration. No reviewed source or input was edited.

## Verdict

**PASS for the uniform graph theorem, its third-color extension, and the local repeated-color cancellation theorem.** All displayed residual descriptions, isolate counts, symmetric-chain constructions, vertex-count formulas, parity assertions, and exterior-sign calculations check. No substantive correction is required.

The exact accepted scope is graph coverage of every vertex except the $N$ forced isolates after the specified two or three color exhaustions, together with an actual exterior-sign cancellation example inside the two-color remainder. This proves neither a nonzero determinant of order $M-N$ nor an endpoint rank lower bound, and establishes no additional RC case.

## Reviewed source

| Source | SHA-256 |
| --- | --- |
| [Uniform progress](symmetric-uniform-progress.md) | bcad735a82321aa6f6487887defeb941e25d9276b9e2dc6aa53cb3c74c0e85eb |
| [Sector structure](symmetric-sector-structure.md) | 9194cac04b9578bc0f13ece01d93e707f5539726b32b001935bf501eb335c62a |
| [Chain sign](symmetric-chain-sign.md) | 5f65e46b61bb8a9a1baffd3904115b5cb00548161d4a2e7472748b888dc45b30 |

## Two-color residual

Put $p=q+1$, $N=3q+2$, and $\Omega=A\sqcup B\sqcup Z$ with block sizes $q,q,q+2$. The first color pairs every $p$-subset disjoint from $A$ with its complement in the $2p$-set $\Omega\setminus A$. Hence its exhaustion removes exactly those vertices.

A color-$B$ pair has endpoints $I$ and $(A\sqcup Z)\setminus I$. Both survive the first stage precisely when $I$ avoids $B$ and $1\leq|I\cap A|\leq q-1$. This gives exactly

$$
R_2=
\{I:|I|=p,\ I\cap A\ne\varnothing,\ I\cap B\ne\varnothing\}
\cup\{I:|I|=p,\ A\subset I\}.
$$

Every $A\cup\{v\}$ is isolated because every surviving vertex meets $A$. For $B\cup\{a\}$, with $a\in A$, a disjoint survivor would have to avoid $B$ and therefore contain $A$, contradicting disjointness from $a$. The two families are disjoint for $q\geq2$ and have cardinalities $2q+2$ and $q$, respectively. They give exactly $N$ vertices.

After removing them, the remaining family is exactly

$$
H=\{I:|I|=q+1,\ 1\leq|I\cap A|,|I\cap B|\leq q-1\}.
$$

There are no further isolates. For $I\in H$, its complement contains between one and $q-1$ elements in each of $A$ and $B$. Select one element from each, then another $q-1$ elements from the remaining complement. The resulting disjoint $p$-subset still has $A$- and $B$-degrees at most $q-1$, since the whole complement has those upper bounds.

Writing

$$
M=\binom{3q+2}{q+1},\qquad L=\binom{2q+2}{q+1},
$$

the first deletion has size $L$. At the second stage, exclude the $q+2$ subsets of $A\sqcup Z$ with zero $A$-degree and the $q+2$ with $A$-degree $q$. Thus the second deletion has size $L-2q-4$, and

$$
|R_2|=M-2L+2q+4,\qquad |H|=M-2L-q+2.
$$

The binomial identity $M=2\binom{3q+2}{q}$ is correct. Therefore $|H|\equiv q\pmod2$, and an ordinary perfect matching is impossible for odd $q$. Any spanning doubled-edge/odd-cycle cover must then contain at least one odd cycle. The example $q=3$ gives $|H|=189$.

## Symmetric-chain coverage

The rectangle decomposition in the sector source is valid. For chains with local ranks $0,\ldots,r$ and $0,\ldots,s$, with $r\geq s$, its $k$th chain consists of the remaining bottom row followed by the remaining right column. These chains partition the rectangle, are saturated, and have endpoint ranks $k$ and $r+s-k$.

If the original chains start at ranks $a,b$ and are symmetric about ambient ranks $n,m$, their lengths are $r=n-2a$ and $s=m-2b$. After restoring the rank shifts, the rectangle chain's endpoint sum is

$$
2(a+b)+r+s=n+m.
$$

Thus the product statement retains the original ambient ranks, including for truncated factors.

In a Boolean symmetric-chain decomposition, the chain containing the empty set necessarily ends at the full set. Removing these two endpoints preserves saturation and symmetry of its remaining segment when the block size is at least two; all other chains are unchanged. Applying the product construction gives a symmetric-chain decomposition of

$$
\bigl(2^A\setminus\{\varnothing,A\}\bigr)
\times\bigl(2^B\setminus\{\varnothing,B\}\bigr)
\times2^Z
$$

with ambient rank $N$. This poset is stable under complementation and has rank-$p$ level exactly $H$.

Since $p\leq N/2$, a symmetric chain contains a rank-$p$ element if and only if it contains a rank-$(N-p)$ element. Sending the former to the latter gives a bijection $u$ with $I\subseteq u(I)$. Complementation therefore gives a permutation

$$
\phi(I)=\Omega\setminus u(I)
$$

of $H$ with $I\cap\phi(I)=\varnothing$. No compatibility between complementation and the chosen chains is required. Both component maps are bijections between the indicated rank levels.

Consequently $\phi$ supplies a perfect double-cover matching and a Hall injection for every subset of $H$. It has no fixed point, since its nonempty arguments are disjoint from their images. Decomposing its cycles, keeping odd cycles and replacing even cycles by alternating doubled edges, produces a spanning cover of the exact claimed type without a matching optimization.

The graph assertion is valid for all integer $q\geq3$. The intended exterior application requires odd $q$, so that $p$ is even and the paired matrix is symmetric.

## Third-color extension

Write $Z=D\sqcup T$, with $|D|=q$ and $|T|=2$. A vertex of $H$ disjoint from $D$ lies in $A\sqcup B\sqcup T$. Its color-$D$ partner is its complement in that set, with $A$- and $B$-degrees $q-a,q-b$, both in $[1,q-1]$. Thus every such vertex has its partner in $H$, and precisely those vertices are deleted by exhausting color $D$.

Old isolates have no surviving edge of any color, so none can be deleted in this step. The remaining $H$-vertices have positive $D$-degree. That degree is automatically at most $q-1$, because a $(q+1)$-subset already meets both $A$ and $B$. Hence the new family is exactly

$$
H'=\{I:|I|=q+1,\ 1\leq|I\cap A|,|I\cap B|,|I\cap D|\leq q-1\}.
$$

It is the rank-$p$ level of the three truncated Boolean factors times $2^T$. This product has the same ambient rank $N$, is complement-stable, and admits the same symmetric-chain argument. Thus $H'$ has a perfect double-cover matching and no isolate. The original $N$ isolates remain the complete isolated set.

For the third deletion, start with all $L$ subsets of size $q+1$ in $A\sqcup B\sqcup T$. Exclude the four classes with $A$-degree $0$ or $q$, or $B$-degree $0$ or $q$. Each has $q+2$ elements. The only nonempty pairwise overlaps are the cases $(a,b)=(0,q)$ and $(q,0)$, each of size two. There is no triple overlap. Therefore the third deletion has size

$$
L-4(q+2)+4=L-4q-4.
$$

The three deletions leave $M-3L+6q+8$ vertices, and removing the $N$ isolates gives

$$
|H'|=M-3L+3q+6.
$$

The generating-function count independently agrees:

$$
\begin{aligned}
[t^{q+1}]\bigl((1+t)^q-1-t^q\bigr)^3(1+t)^2
&=M-3\bigl(L+2q+2\bigr)\\
&\quad+3\bigl((q+2)+2(q+2)\bigr)-6\\
&=M-3L+3q+6.
\end{aligned}
$$

In particular, both two- and three-color prefixes plus their nonisolated covers reach exactly $M-N$ vertices. A separate nested agent independently audited this third-color argument and all count formulas and found no gap.

## Sector interpretation

The displayed sector size and degree formulas follow directly from independent choices within the three coordinate blocks:

$$
n_{a,b,z}=\binom qa\binom qb\binom{q+2}z,
$$

and the number of neighbors in sector $(a',b',z')$ is

$$
\binom{q-a}{a'}\binom{q-b}{b'}\binom{q+2-z}{z'}.
$$

Their nonzero conditions are precisely the source's three capacity inequalities. Every sector pair is therefore biregular. Averaging the constructed double-cover matching over the block permutation group preserves both unit marginals. Averaging with its transpose additionally makes the weights symmetric. This proves the stated sector transport feasibility; it does not introduce an exterior-sign assertion.

## Actual repeated-color cancellation

The six-vertex example works for every odd $q\geq3$ and is contained in the actual two-color remainder. Choose $X,Y$ with block intersection degrees $(q-1,1)$ and $(1,q-1)$, respectively, and write the remaining coordinates as $T_0\sqcup\{a,b,c\}$ with $|T_0|=q-1$.

The vertices $U_i=X\cup\{i\}$ and $V_i=Y\cup\{i\}$ belong to $H$. Vertices in one family intersect; across families, $U_i,V_j$ are disjoint exactly when $i\ne j$. Their induced graph is consequently $K_{3,3}$ minus its diagonal matching, namely a six-cycle. The edge $U_iV_j$ has color $T_0\cup\{k\}$, where $i,j,k$ are distinct. Each of the three colors occurs on two opposite cycle edges.

With coordinate order $T_0,X,Y,a,b,c$, the relevant wedge is

$$
(e_{T_0}e_k)(e_Xe_i)(e_Ye_j).
$$

Moving $e_k$ through the odd-degree block $e_X$ contributes $-1$. Moving the two singleton factors through $e_Y$ contributes $(-1)^{2q}=1$. Ordering the remaining singletons therefore gives sign $-\operatorname{sgn}(k,i,j)$. This yields exactly

$$
K=\begin{pmatrix}0&M_0\\M_0^{\mathsf T}&0\end{pmatrix},
\qquad
M_0=
\begin{pmatrix}
0&-z_c&z_b\\
z_c&0&-z_a\\
-z_b&z_a&0
\end{pmatrix}.
$$

The cross block is skew-symmetric of odd size, while the full exterior matrix is symmetric. Thus $\det K=-\det(M_0)^2=0$.

The explicit determinant expansion gives the same result. The induced six-cycle admits exactly two covers by three doubled edges and two oriented six-cycles. Every one has monomial $z_a^2z_b^2z_c^2$. Each doubled-edge cover has permutation sign $(-1)^3=-1$ and squared entry signs. The product of all six undirected edge signs is $-1$, while each six-cycle permutation also has sign $-1$. Its two orientations therefore each contribute $+1$. The complete coefficient is

$$
-1-1+1+1=0.
$$

This is polynomial cancellation of one shared monomial, not a numerical specialization. Row or column sign changes multiply all determinant terms by the same factor. Color sign changes affect every occurrence of the shared monomial identically. A coordinate reordering only changes these basis and color conventions, so it cannot remove the cancellation.

Fixing any permutation on vertices outside this sextet and summing the four internal covers likewise gives zero. Permutations using edges crossing the sextet boundary are not included in that cancellation; hence neither a particular global coefficient nor the full residual determinant is determined.

## Rank boundary

The two-volume form $C=e_A+e_B$ does witness injectivity of the incoming map $C\wedge(-):V\to\Lambda^{q+1}V$. Every coordinate vector has a nonzero output term, and the support sets of output monomials associated with distinct coordinate vectors are disjoint. Equality of a set $A\cup\{u\}$ and a set $B\cup\{v\}$ would require a $(q+1)$-set to contain the disjoint $2q$-set $A\cup B$, impossible for $q\geq3$. Thus the generic incoming rank is $N$.

The target $M-N$ is therefore the correct rank needed to remove the lower critical endpoint cohomology. But the graph cover does not certify such a determinant: its colors may repeat, and the verified six-cycle explicitly exhibits the resulting cancellation risk. The accepted conclusion is a uniform graph construction and a local algebraic obstruction to a naive sign argument. A uniform noncancellation mechanism, endpoint rank theorem, and full RC theorem remain unproved by these sources.
