# Ordered coefficient matching

This note gives an actual exterior-multiplication rank certificate from a combinatorial matching procedure. The coefficient signs and the reuse of each coefficient on its complete support are retained. The certificate can be checked without building a physical multiplication matrix.

## Matching theorem

Let $B_1,\ldots,B_m$ be matrices on a finite coordinate set $V$, over a field of characteristic zero, either all symmetric or all alternating. Suppose that the nonzero off-diagonal support of each $B_i$ is a matching, every supported $2\times2$ block is nonsingular, and every diagonal entry is zero. Different matrices may have different matchings. Process the matrices in the indicated order. At step $i$, remove every pair in the support of $B_i$ whose two endpoints are still present. Let $M\subset V$ be the set of removed vertices.

**Theorem.** The principal minor on $M$ of

\[
B(c)=\sum_{i=1}^m c_iB_i
\]

is a nonzero polynomial in the actual shared coefficients $c_i$. Consequently the generic rank of $B(c)$ is at least $|M|$.

The assertion uses a whole matching for each coefficient. It does not replace one coefficient by independent entries on its different edges.

**Proof.** Set

\[
a_i=1-2^{-i},\qquad c_i=t^{a_i},
\]

and work over a Puiseux-series field. All exponents are rational, so one change of variable turns this into a polynomial one-parameter coefficient family. The key identity is

\[
2a_{i+1}-a_i=1.
\tag{1}
\]

Immediately before step $i$, inductively the Schur complement on the remaining vertices is

\[
S_i=\left.\sum_{j\ge i}t^{a_j}B_j\right|_{V_i}+R_i,
\qquad \operatorname{val}(R_i)\ge1.
\tag{2}
\]

Here the valuation condition holds entrywise. Every earlier-color edge has disappeared: if both of its endpoints were still present at its step, the algorithm would have removed them. Initially (2) holds with $R_1=0$.

Let $P_i$ be the vertices paired at step $i$ and $Q_i=V_i\setminus P_i$. On $P_i$, the leading pivot block is

\[
A_i=t^{a_i}(D_i+\text{terms of positive valuation}),
\]

where $D_i$ is a direct sum of the nonsingular signed $2\times2$ blocks of $B_i$. Thus $A_i$ is invertible and every entry of $A_i^{-1}$ has valuation at least $-a_i$.

There is no color-$i$ edge between $P_i$ and $Q_i$, because the color-$i$ support is a matching. For $i<m$, the off-diagonal block $F_i$ between these sets therefore has valuation at least $a_{i+1}$. The Schur return satisfies

\[
\operatorname{val}(F_i^{\mathsf T}A_i^{-1}F_i)
\ge 2a_{i+1}-a_i=1,
\]

with the corresponding signed transpose in the alternating convention. At the final color, $F_m$ has valuation at least $1$, so the same return has valuation at least $2-a_m>1$. These estimates also hold if some step removes no vertices. They establish (2) at every successive step.

Apply the same elimination to the principal submatrix on $M$. The greedy procedure selects exactly the same paired sets: deleting the vertices never selected in the full procedure does not change any selected pair. Every pivot block is invertible, and after the last selected pair the principal submatrix is exhausted. Its determinant is therefore nonzero over the Puiseux-series field. It follows that the original principal-minor polynomial is nonzero. This proves the theorem.

Only the strict separation between the original coefficient scales, all below $1$, and the Schur returns, all at least $1$, is used. The equality in (1) causes no cancellation with a subsequent original coefficient.

**Rectangular version.** Suppose instead that each matrix $A_i$ is rectangular and has at most one nonzero entry in each row and each column. At each color, select every edge between a still-present row and a still-present column, then remove its row and column. If this selects $k$ edges in total, the corresponding $k\times k$ minor of $\sum_i c_iA_i$ is nonzero. The same proof applies: each pivot is a nonsingular diagonal matrix after separately permuting its rows and columns; both cross blocks have valuation at least $a_{i+1}$; their Schur product has valuation at least $1$. Multiplication by any fixed exterior monomial is a partial signed permutation between the source and target monomial bases, so this version applies to every exterior multiplication block, without a middle-degree restriction.

## Exterior application

Let $q\ge3$ be odd, let $p\ge q$, and let $n=2p+q$. There is no parity restriction on $p$. Index the standard basis of $\Lambda^p\mathbb C^n$ by $p$-subsets $X\subset[n]$, and fix a top-volume form. For

\[
C=\sum_{|I|=q}c_Ie_I,
\]

the square top-wedge pairing

\[
B_C(\alpha,\beta)=
\operatorname{vol}^{-1}(\alpha\wedge C\wedge\beta)
\]

represents multiplication $C:\Lambda^p\to\Lambda^{p+q}$ after top-wedge duality. Its symmetry sign is $(-1)^p$. For a fixed $q$-subset $I$, its nonzero entries pair exactly

\[
X\subset I^c,\quad |X|=p,
\qquad
X\longleftrightarrow I^c\setminus X.
\tag{3}
\]

Each pair has its actual exterior sign, and every supported $2\times2$ block is nonsingular. Thus the matching theorem applies without a sign simplification, both when $p$ is even and the physical pairing is symmetric, and when $p$ is odd and it is alternating. The same argument also works for $p<q$; the stated range isolates the wall applications with a nonzero incoming degree.

For any ordering of the $q$-subsets, process (3) and delete every pair whose vertices are both present. If $u$ vertices remain, then

\[
\dim\ker\bigl(C:\Lambda^p\mathbb C^n
\longrightarrow\Lambda^{p+q}\mathbb C^n\bigr)\le u
\tag{4}
\]

on a nonempty open in the full coefficient space. The corresponding polynomial coefficient family is explicit: for $m$ processed colors, substitute

\[
c_{I_i}=s^{\,2^m-2^{m-i}}.
\tag{5}
\]

Colors which remove no vertices can be omitted, preserving the result of the matching procedure. Formula (5) proves existence and nonvanishing; its enormous integer exponents are not intended as a numerical evaluation method.

At the odd wall $p=q+1$, $n=3q+2$, a matching remainder satisfying

\[
u\le (3q+2)+S_r(q),
\qquad
S_r(q)=\binom{q+r+2}{r},
\tag{6}
\]

would meet the sufficient raw-corank target in the [unified star theorem](unified-star-route.md), when that theorem's hypotheses on $q,r$ hold. Hence the present construction converts the missing physical upper bound into a concrete combinatorial sufficient condition.

The matching theorem supplies a sufficient condition only. A large matching remainder is not a lower bound for the true physical kernel: Schur returns at valuation at least $1$ may provide substantial additional rank.

## Higher-degree target

Write $p=q+t$, so the balanced dimension is $n=3q+2t$ and the actual incoming map is

\[
C:\Lambda^t\mathbb C^n\longrightarrow\Lambda^{q+t}\mathbb C^n.
\]

The matching theorem remains valid in this range without changing the coefficient colors or ignoring the incoming image. The incoming dimension and the required action estimate must be supplied for the chosen $t$; the disjoint-color preprocessing below identifies the incoming contribution when its stated hypotheses hold.

The first uncovered nonic RC dimension is $N=32$. Its current matching target is

\[
(q,p,n)=(9,11,31),\qquad
\dim\Lambda^{11}\mathbb C^{31}=84672315.
\]

The [higher-correction theorem](unified-correction-route.md) supplies action rank $455$ here. The generic incoming map from $\Lambda^2\mathbb C^{31}$ is injective, with dimension $465$. Hence a color order leaving at most $465+455=920$ vertices would provide the sufficient actual wall bound. Since $p=11$ is odd, the physical pairing is alternating on an odd-dimensional space. Both its raw corank and every greedy matching remainder are odd, so the effective target is

\[
u\le919.
\tag{8}
\]

An order meeting (8) would therefore establish the previously uncovered nonic RC case $N=32$. No such order has been constructed. The degree-ten nonic target $(q,p,n)=(9,10,29)$ with remainder at most $393$ instead addresses $N=30$, which is already covered; the two targets are distinct.

There is an elementary incoming-injection witness compatible with a three-color start. Choose three disjoint $q$-subsets $A_1,A_2,A_3$ and set

\[
C_0=e_{A_1}+e_{A_2}+e_{A_3}.
\]

For $t\le2$ and $q\ge3$, every degree-$t$ monomial avoids at least one $A_i$. Its product with that $e_{A_i}$ is nonzero and cannot arise from another block term: its support has size $q+t<2q$, too small to contain two disjoint $q$-blocks. Within one block term the source support is uniquely recovered by removing $A_i$. Thus $C_0:\Lambda^t\to\Lambda^{q+t}$ is injective. At $(q,n)=(9,31)$ this supplies the incoming rank $465$ and motivates starting with three disjoint colors. It does not supply a bound for the outgoing degree-eleven kernel.

## Disjoint-color preprocessing

The precise protected-family statement extends to higher incoming degree if enough disjoint colors are used. Suppose

\[
p=q+t<2q,\qquad t<r\le p,\qquad rq\le n=2p+q,
\]

and choose disjoint $q$-subsets $A_1,\ldots,A_r$. After processing these colors in order, the surviving vertices split into

\[
\mathcal P=
\left\{A_j\cup S:
 |S|=t,\ S\cap A_j=\varnothing,\
 S\cap A_i\ne\varnothing\ \text{for every }i<j\right\}
\tag{9}
\]

and

\[
\mathcal K=
\left\{X:|X|=p,\
 1\le |X\cap A_i|\le q-1\ \text{for every }1\le i\le r\right\}.
\tag{10}
\]

Exactly the vertices of $\mathcal P$ are isolated in the surviving disjointness graph, and

\[
|\mathcal P|=\binom nt,\qquad
|\mathcal K|=[z^p]\bigl((1+z)^q-1-z^q\bigr)^r(1+z)^{n-rq}.
\tag{11}
\]

**Proof.** Induct on the processed color number $j$. The inductive surviving family consists of previously protected isolated vertices and the vertices meeting each earlier block in between $1$ and $q-1$ coordinates.

Among this latter family, any vertex $X$ avoiding $A_j$ is paired under color $A_j$ with $A_j^c\setminus X$. On each earlier block $A_i$, this partner has occupancy $q-|X\cap A_i|$, which also lies between $1$ and $q-1$. Thus both vertices are still present and both are removed. Every vertex containing $A_j$ survives, as it is not eligible for color $A_j$; it has the form $A_j\cup S$ in (9). Any surviving vertex disjoint from it would avoid $A_j$. It could not be previously protected, since the new vertex meets every earlier block. It therefore would have belonged to the part just removed. Hence the new protected vertex is isolated. The vertices with occupancy between $1$ and $q-1$ on $A_j$ form the next core. This proves (9) and (10).

Every $t$-subset $S$ avoids at least one of the $r$ blocks, because $t<r$ and the blocks are disjoint. Assigning $S$ to its first avoided block partitions all $t$-subsets exactly as in (9). Different assignments produce different protected source vertices: a source of size $p<2q$ cannot contain two disjoint full $q$-blocks. Hence $|\mathcal P|=\binom nt$. The generating-function formula counts (10) block by block.

Finally, for any $X\in\mathcal K$, the available coordinates in each $A_i\setminus X$ number between $1$ and $q-1$. Choose one from each block, then complete to a $p$-subset inside $X^c$. This is possible because $p\ge r$ and $|X^c|=n-p\ge p$. Any completion automatically has at most $q-1$ coordinates in each block, since that is the entire available capacity there. It gives a core vertex disjoint from $X$. Thus no core vertex is isolated, completing the proof.

At the genuine nonic target $(q,p,n)=(9,11,31)$, the first three disjoint colors therefore leave exactly $465$ permanently isolated vertices and the core

\[
[z^{11}]\bigl((1+z)^9-1-z^9\bigr)^3(1+z)^4.
\]

To reach (8), a continuation must leave at most $454$ additional vertices in this core. The preprocessing statement identifies the incoming contribution exactly; it does not construct that continuation.

## Combinatorial constraint

After all colors have been processed, the remaining $p$-subsets form an intersecting family. If two remaining subsets were disjoint, their unique complement color $I=[n]\setminus(X\cup Y)$ would have removed them. This gives no small bound by itself: large intersecting families exist.

For the remainder of this section, specialize to $p=q+1$ and $n=3q+2$. The generic incoming space $C\mathbb C^n$ has dimension $n$ and lies in the physical kernel. For completeness, incoming injectivity has the elementary witness $C=e_A+e_B$ for two disjoint $q$-subsets $A,B$: the terms $e_Ae_v$ for $v\notin A$ and $e_Be_a$ for $a\in A$ give distinct leading supports for all $n$ incoming basis vectors. Therefore every complete greedy color order must leave at least $n$ vertices. Since every step removes an even number, its remainder also has the parity of $\binom n{q+1}$. In particular, for $q=3$ and $q=5$, every order leaves at least $12$ and $18$ vertices respectively.

This incoming-space constraint is algebraic. The matching theorem proves that it applies to every combinatorial color order, even before a coefficient is evaluated.

There is also a direct combinatorial version when the first two colors $A,B$ are disjoint. After these two rounds, the following $n$ surviving vertices are isolated permanently:

\[
\{A\cup\{v\}:v\notin A\}
\ \cup\
\{B\cup\{a\}:a\in A\}.
\tag{7}
\]

Every potential partner of $A\cup\{v\}$ avoids $A$ and was removed in the first round. A potential partner $Y$ of $B\cup\{a\}$ either avoids $A$, or meets a proper subset of $A$ while avoiding $B$. In the latter case its partner under color $B$ contains $a$, so both endpoints met $A$ and were removed in the second round.

Write the remaining $q+2$ coordinates as $T$. Every other vertex left after these rounds meets both $A$ and $B$, with each intersection of size at most $q-1$. Such a vertex has a surviving disjoint partner: choose at least one coordinate from each of $A\setminus X$ and $B\setminus X$, and complete to size $q+1$ inside $X^c$. The remaining capacities always suffice. Hence (7) is exactly the isolated family at this stage. The nonisolated graph has

\[
\binom{3q+2}{q+1}
-2\binom{2q+2}{q+1}-q+2
\]

vertices. A color order which saturates this graph up to its parity would attain the best possible bound of this matching method. No such uniform construction is presently proved.

## Finite certificate

The [program](colored-matching-experiment.py) and [record](colored-matching-experiment.json) give exact ordered-color certificates. They allocate color-edge lists and alive-vertex masks, not exterior multiplication matrices.

| $q$ | $n$ | Source dimension | Active color | Matched pair | Raw kernel upper bound |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 11 | 330 | 20 | 159 | 12 |
| 5 | 17 | 12376 | 382 | 6176 | 24 |

For each certificate the verifier reconstructs every selected pair, verifies the prescribed round counts, checks that the terminal family is pairwise intersecting, and checks the SHA-256 digest of the complete ordered pair list. Thus the theorem yields actual principal minors of sizes $318$ and $12352$, respectively. The cubic order attains the parity-adjusted incoming lower bound of this matching method. Neither parameter extends the established RC coverage.

The bounded septic probe processes $5000$ distinct random colors on $490314$ source vertices without allocating the full color-edge array. It leaves $13522$ vertices. A subsequent native completion enumerates the $91415481$ pairs of these survivors and finds $108329$ disjoint edges in $34074$ colors. Processing those remaining colors in lexicographic order removes $2072$ additional pairs and leaves a terminal family of exactly $9378$ vertices. Thus the complete order proves

\[
\operatorname{rank}\bigl(C:\Lambda^8\mathbb C^{23}
\longrightarrow\Lambda^{15}\mathbb C^{23}\bigr)\ge480936,
\qquad
\dim\ker C\le9378.
\]

This remains much larger than the current sufficient raw target $78$. It is the result of one specified order, not a lower bound for achievable matching remainders or for the physical kernel.

The terminal [wrapper](colored-matching-terminal.py), [native source](colored-matching-terminal.cpp), and [record](colored-matching-terminal.json) preserve all $5000$ prefix colors, all $3947$ active colors with their pair counts, the final vertex list, and digests. Default replay uses the stored exact prefix, independently of future random-generator behavior. A final scan verifies that all $43968753$ pairs of terminal vertices intersect. The native graph processing took $0.084$ seconds in the recorded run; the edge vector reserved $12$ MB and the prefix lookup used $32$ MiB. No physical matrix was constructed.

The exact certificate is reproduced by

```sh
uv run research/syk-r-charge-concentration-2/work/colored-matching-experiment.py
```

The bounded septic probe is reproduced by appending `--probe-q7`.

The full terminal septic certificate is replayed by

```sh
uv run research/syk-r-charge-concentration-2/work/colored-matching-terminal.py
```

## Remaining question

The argument provides an actual upper-bound mechanism, with no independent-entry replacement or unchecked symbolic determinant. Its unresolved part is the construction of a sufficiently efficient color order. The small searches do not prove a general residual estimate, and the terminal septic order does not approach (6). The higher-degree preprocessing identifies the exact $465$-vertex incoming contribution at the genuine nonic target (8), but no continuation meeting that target is known. No previously uncovered RC parameter is asserted here.
