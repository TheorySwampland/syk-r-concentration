# Critical Pfaffian q9 review

Date: 2026-10-06. Reviewer: Lacia. The unit entry, input guide, and fixed conjecture file were read in full. The Markdown style skill is applied. This review concerns the frozen seed-zero certificate only; it does not establish the full concentration conjecture.

## Verdict

**Accepted:** the [certificate](critical-pfaffian-q9-certificate.json) gives a principal Pfaffian with an integer coefficient equal to $\pm1$, of order $4,686,822$, for the middle multiplication matrix of a general nine-form on $\mathbb C^{27}$. Consequently, on a nonempty Zariski-open subset of the full parameter space,

$$
\operatorname{rank}(C\wedge-:\Lambda^9\mathbb C^{27}\longrightarrow\Lambda^{18}\mathbb C^{27})\geq4,686,822,
\qquad h_C^9=h_C^{18}\leq2.
$$

The certificate does not decide whether the generic endpoint multiplicity is zero or two. Its use in a one-dimensional extension requires a separate extension argument.

## Independent replay

The [standalone C++ verifier](critical-pfaffian-q9-review.cpp) was implemented without reading the generator source. The generator remains unread by this reviewer. It uses a direct active bitset, initially containing every nine-subset of a 27-element set. For each color $c$, it independently enumerates all partitions of its 18-element complement into two nine-subsets: fix the least complementary coordinate in the first subset and choose its other eight coordinates among the remaining seventeen. This visits exactly $\binom{17}{8}=24,310$ unordered candidate edges, including inactive candidates. It counts and deletes every pair whose endpoints are both active. Immediate deletion is equivalent to simultaneous deletion because a fixed-color graph is a matching.

The verifier checks every color mask, distinctness, positive expected counts, exact counts, exact final omitted set, and total vertex accounting. It also verifies the prefix survivor count and all 1,626 recorded tail-edge triples against the unique surviving edge of the corresponding color. Before the singleton matching tail begins, it constructs the entire residual disjointness graph to check that all its edge colors are distinct and that precisely three residual vertices are isolated. It performs no matrix-rank computation and does not assume a claimed maximum matching is correct.

The final [replay output](critical-pfaffian-q9-review.json) records:

| Quantity | Verified value |
| --- | ---: |
| Initial vertex count | 4,686,825 |
| Ordered distinct color count | 21,600 |
| Complement partitions checked | 525,096,000 |
| Deleted edge count | 2,343,411 |
| Singleton-tail vertex count | 3,255 |
| Singleton-tail edge count | 38,399 |
| Singleton-tail isolated vertex count | 3 |
| Explicit tail edges checked | 1,626 |
| Final omitted vertex count | 3 |

The omitted masks, in increasing order, are `15204758`, `34180124`, and `79767577`. Bit $i$ means coordinate $i+1$. Vertex accounting is $2(2,343,411)+3=4,686,825$. The explicit tail matches all 3,252 nonisolated tail vertices, which proves its maximum cardinality directly, independently of the generator's matching-library assertion.

Compile and reproduce from the repository root:

```sh
c++ -O3 -std=c++17 -Wall -Wextra -pedantic research/syk-r-charge-concentration/msg/critical-pfaffian-q9-review.cpp -o /tmp/critical-pfaffian-q9-review
/tmp/critical-pfaffian-q9-review research/syk-r-charge-concentration/msg/critical-pfaffian-q9-certificate.json
```

The completed replay exited successfully. Its final recorded runtime was 2.62915 seconds on the current machine. Intermediate replays preceded additions requested by the mathematical reviewer concerning tail metadata; those additions, rather than unchanged rechecking, motivated the final replay.

## Unit coefficient proof

Put $\mathcal V=\binom{[27]}9$. Choose the ordered exterior basis indexed by nine-subsets. The top-wedge pairing identifies the middle multiplication map with the skew-symmetric matrix

$$
B_C(A,B)=[e_A\wedge C\wedge e_B]_{e_1\wedge\cdots\wedge e_{27}}.
$$

The sign changes when $A$ and $B$ are exchanged because nine is odd. An entry vanishes if $A\cap B\neq\varnothing$; otherwise it is $\pm x_c$, where $c=[27]\setminus(A\cup B)$ and $x_c$ is the corresponding coefficient of $C$. These are the original physical coefficient variables, with no independent variable attached to each edge.

For any fixed color $c$ and vertex $A$, there is at most one incident edge of color $c$: it exists only if $A\cap c=\varnothing$, and its other endpoint is $[27]\setminus(A\cup c)$. Thus every color class is a matching.

Let $c_1,\ldots,c_k$ be the verified distinct ordered colors, and let $E_i$ be the complete set of color-$c_i$ edges surviving before stage $i$, of size $m_i>0$. The replay deletes precisely their endpoints. Let $T$ be the final omitted set and $S=\mathcal V\setminus T$. All edges in every $E_i$ have both endpoints in $S$, and $\bigcup_iE_i$ is a perfect matching of $S$.

Consider the monomial

$$
M(x)=\prod_{i=1}^k x_{c_i}^{m_i}
$$

in the principal Pfaffian $\operatorname{Pf}(B_C[S,S])$. Any contributing perfect matching has exactly $m_1$ edges of color $c_1$. The entire graph on $S$ has exactly the $m_1$ edges $E_1$ of that color: restricting away $T$ deletes none of them. Hence the perfect matching contains all of $E_1$. Removing their forced endpoints, its remaining color-$c_2$ edges lie in precisely the graph present at stage two, restricted away $T$. That graph has exactly $m_2$ such edges, all belonging to $E_2$, so they too are forced. Induction forces every $E_i$.

It follows that exactly one perfect matching contributes $M(x)$. Each edge entry has coefficient $\pm1$, and each matching term in the Pfaffian has coefficient $\pm1$. Therefore the coefficient of $M(x)$ is $\pm1$. Repeated occurrences of a physical color across edges cause no cancellation. The exact sign depends on the chosen support order and wedge convention and was not computed; its absolute value is established by the unique-term argument. A separate mathematical subreview confirmed this induction and its restriction-to-$S$ step.

## Cohomology consequence

Write $D=\binom{27}{9}=4,686,825$ and let $r$ denote the middle multiplication rank. The nonzero principal Pfaffian of size $D-3$ proves $r\geq D-3$ on its nonvanishing open set. This open set lies in the full affine coefficient space, not merely in a sparse specialization. For every nonzero $C$, the maps $\Lambda^0\to\Lambda^9$ and $\Lambda^{18}\to\Lambda^{27}$ both have rank one. The first assertion is immediate; the second follows from the perfect top-wedge pairing. Therefore

$$
h_C^9=h_C^{18}=D-r-1\leq2.
$$

Skew symmetry makes $r$ even, and $C\wedge C=0$ bounds it above by $D-1$. Thus the allowed generic endpoint values left by this certificate are precisely $0$ and $2$. In particular, an endpoint bound does not itself refute RC or GCW: degree nine is an allowed closed-window endpoint at $(N,q)=(27,9)$.

## Provenance

| Artifact | SHA-256 |
| --- | --- |
| Frozen certificate | `c8c8c4a3e2440d7ddc8be58efb601329955246e0f3bdd1114090e56d468d8868` |
| Independent verifier | `bfcefea38327d84a336ec3be0674b6554d0d06a39bb78acc24955f1467f19f6b` |
| Recorded replay output | `dd133e184afeea64f602b29108a3110cb4ddad7ee2efda9717f16b736d4e650d` |

The input certificate, generator, and input directory were not modified by this reviewer. No commit was made by this reviewer.
