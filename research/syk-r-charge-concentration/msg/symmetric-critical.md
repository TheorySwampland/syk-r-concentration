# Symmetric critical determinant experiment

Date: 2026-10-06. The unit entry, input guide, and fixed conjecture were read in full. This investigation extends the [critical Pfaffian certificate](critical-pfaffian.md) to a symmetric exterior multiplication matrix. The Markdown style skill is applied. Independent certificate replay has passed; the separate full septic concentration assembly is under review.

## Result

The color-exhaustion method has a symmetric determinant extension: its residual graph can use both doubled edges and odd cycles. A degree-aware color selection found certificates reaching the exact expected rank at both tested parameters.

| Parameter | Matrix dimension | Prefix color count | Tail vertex count | Tail covered vertex count | Odd cycle count | Omitted vertex count | Certified rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $q=5,p=6,N=17$ | $12376$ | $189$ | $122$ | $105$ | $1$ | $17$ | $12359$ |
| $q=7,p=8,N=23$ | $490314$ | $2371$ | $862$ | $839$ | $1$ | $23$ | $490291$ |

The retained [quintic certificate](symmetric-critical-q5-certificate.json) and [septic certificate](symmetric-critical-q7-certificate.json) each give a principal determinant monomial with coefficient exactly $+2$. The [independent replay output](symmetric-critical-review.json) verifies every prefix exhaustion, all residual edge-color uniqueness, the exact omission sets, and the exterior signs. The quintic tail has 44 doubled edges and a 17-cycle; the septic tail has 389 doubled edges and a 61-cycle. In each case the omitted vertices are exactly the residual isolated vertices. The septic target is the endpoint rank needed for a new strong twenty-three-dimensional witness, rather than only the RC statement already accepted at that odd dimension.

## Matrix and coefficient

Put $N=q+2p$ with odd $q$ and positive even $p$. On $W=\Lambda^p\mathbb C^N$, define

$$
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}.
$$

This is symmetric, has zero diagonal in the support basis, and has a signed coefficient $\pm c_S$ in position $(a,b)$ precisely when $a,b$ are disjoint $p$-subsets and $S=[N]\setminus(a\cup b)$. Each color $S$ is a matching. The rank of $A_C$ is the rank of multiplication by $C$ in degree $p$.

An ordered prefix exhausts every current edge of each selected color and removes its endpoints. If the color has $m$ current edges, degree $2m$ in that color forces both directed entries of all its edges in a determinant term. They are therefore forced transpositions. After the prefix, every edge color in the residual graph is distinct. A vertex-disjoint union of doubled edges and odd cycles then has one prescribed determinant monomial of coefficient $\pm2^c$, where $c$ is the odd-cycle count.

The complete proof, including the exact sign, is in [symmetric-critical-proof.md](symmetric-critical-proof.md). It also proves that a maximum matching in the bipartite double cover gives maximum coverage by disjoint doubled edges and odd cycles. The search uses that matching only to find a cover; independent rank certification needs the explicit cover and its signs, not a trusted optimality claim.

## Search

The source is [symmetric-critical.cpp](symmetric-critical.cpp), adapted from the implicit graph engine of [critical-pfaffian-q9.cpp](critical-pfaffian-q9.cpp). It uses no dense matrix and no external graph dependency. Its steps are:

1. Exhaust two disjoint $q$-colors, then sample disjoint active pairs and exhaust their complementary colors until reaching the chosen cutoff.
2. Construct the residual disjointness graph explicitly and group its edges by color.
3. Repeatedly choose a smallest-degree active vertex incident to a repeated color, then choose a largest-current-multiplicity incident color, breaking ties by a seeded random priority. Exhaust that entire color. Vertices incident only to singleton colors need no further prefix elimination.
4. Once all remaining colors are singletons, find a maximum matching in the bipartite double cover with Hopcroft–Karp. Replace its directed paths and even cycles by doubled edges and retain odd cycles. Record every selected component.

The smallest-degree choice is the useful repair. Greedy largest-multiplicity selection had created extra isolated vertices and independent-set deficits: 862 preceding trials across several cutoffs and tie rules found a best omission of $20$ at $q=5$ and $43$ at $q=7$. The 12 degree-aware trials found the exact target after only two seeds in each disjoint-prefix experiment. Further short benchmark batches also reached the target without the disjoint prefix. These are finite successful instances, not a guarantee for the heuristic.

The [search summary](symmetric-critical-search-summary.json) records 874 trials, 24 batches, source and certificate hashes, and about 236 seconds of summed generator runtime. Earlier unsuccessful trials used incremental source versions; the final source retains their algorithmic modes. The search was bounded by small explicit tail graphs and short deterministic batches. It did not restart an unobserved process or use a giant dense elimination.

For the septic search, the mask-position array has $2^{23}$ 32-bit entries, about 32 MiB, and the original active list has 490314 entries, about 1.9 MiB. At a 20000-vertex cutoff, explicit edge construction tests at most 199990000 unordered pairs. The successful run finished in about 0.88 seconds on the available machine. These are local performance observations, not complexity guarantees.

## Disjoint prefix

For $p=q+1$ and $N=3q+2$, two disjoint initial colors $A,B$ account naturally for the obligatory $N$-dimensional kernel.

After exhausting $A$, every $p$-subset disjoint from $A$ has been removed. Thus the $N-q=2q+2$ vertices

$$
A\cup\{v\},\qquad v\notin A,
$$

are permanently isolated: all their possible neighbors were disjoint from $A$.

Now exhaust $B$, disjoint from $A$. Each vertex $B\cup\{a\}$ with $a\in A$ survives. If an active neighbor $J$ of this vertex remained after the first exhaustion, it would be disjoint from $B\cup\{a\}$ and intersect $A$. Its partner of color $B$ is $[N]\setminus(B\cup J)$, which contains $a$ and hence also intersects $A$. Both endpoints are still active before exhausting $B$, so that exhaustion removes $J$. Consequently all $q$ vertices $B\cup\{a\}$ become isolated as well.

The two displayed families are disjoint and total $3q+2=N$ vertices. The construction may create further isolated vertices later; the successful certificates show directly that no additional final omission was required in these two instances.

## Incoming rank and consequence

At both parameters $p=q+1$, the incoming differential is

$$
d_C:\Lambda^1V\longrightarrow\Lambda^{q+1}V.
$$

It is generically injective. One direct witness is $C=e_A+e_B$ for disjoint $q$-sets $A,B$. For $v\in A$, the basis vector $e_v$ maps to the nonzero support $B\cup\{v\}$; for $v\in B$, it maps to $A\cup\{v\}$; for a coordinate outside $A\cup B$, it maps to the sum of its two distinct supports. All supports used for different $v$ are distinct when $q>1$, so these images are linearly independent. Hence the incoming rank is $N$ on a nonempty open set.

The incoming image lies in the radical of $A_C$ because $C\wedge C=0$. The independently verified principal minor of size $\binom Np-N$ therefore proves

$$
\operatorname{rank}A_C=\binom Np-N,
\qquad h_C^p=0
$$

generically, by intersecting the two nonempty open sets. Duality also gives $h_C^{N-p}=0$.

For $q=7,N=23$, the upstream accepted GCW statement, together with these endpoint vanishings, places all cohomology in degrees $9$ through $14$. Adding one spectator coordinate preserves $C$ and gives

$$
H_{C,24}^j\simeq H_{C,23}^j\oplus e\wedge H_{C,23}^{j-1},
$$

so its support lies in degrees $9$ through $15$, inside the closed $q=7,N=24$ window. Semicontinuity then gives generic GCW and hence RC at $N=24$. The [complete assembly](septic-strong23-concentration.md) includes the accepted lower-degree source, exact cohomology polynomial, common-open argument, and the two-spectator consequence at $N=25$. The parent investigation is arranging a separate full review before adding that consequence to the canonical result.

At $q=5,N=17$, the same argument yields a strong endpoint witness and a spectator proof of the already accepted $N=18$ case. This benchmark is an alternative certificate rather than a new coverage claim.

Neither experiment proves the full all-dimensional RC conjecture or a uniform bound for this search method.

## Reproduction

The generator was compiled with Apple clang 21.0.0 on arm64. General invocation is

```sh
clang++ -O3 -std=c++17 research/syk-r-charge-concentration/msg/symmetric-critical.cpp -o /tmp/symmetric-critical
/tmp/symmetric-critical <q> <p> <seed> <cutoff> <seconds> <output.json> [mode]
```

The retained candidates use

```sh
/tmp/symmetric-critical 5 6 1 5000 60 /tmp/symmetric-critical-q5.json disjoint_mindegree_randomtie
/tmp/symmetric-critical 7 8 1 20000 60 /tmp/symmetric-critical-q7.json disjoint_mindegree_randomtie
```

Certificate masks use bit $i$ for coordinate $i+1$. `colors` and `counts` describe the entire ordered exhaustion prefix; `tail_component` gives each doubled edge as a two-entry list and each odd cycle in cyclic vertex order. `remaining` is the sorted omission set. The wall-clock runtime field is provenance and is not part of the mathematical certificate.
