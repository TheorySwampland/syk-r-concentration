# Higher critical q7 review

Date: 2026-10-06. Reviewer: Lacia. The unit entry, input guide, and fixed conjecture were read in full. The Markdown style skill is applied. This review certifies the degree-nine endpoint calculation at $(N,q)=(25,7)$; it does not prove universal RC.

## Verdict

**Accepted.** The [frozen certificate](higher-critical-q7-certificate.json) proves that a principal Pfaffian of order $2,042,674$ in the degree-nine multiplication pairing has an integer coefficient equal to $\pm1$. Consequently, for a general seven-form $C$ on $\mathbb C^{25}$,

$$
\operatorname{rank}(C\wedge-:\Lambda^9\mathbb C^{25}\longrightarrow\Lambda^{16}\mathbb C^{25})=2,042,674,
\qquad h_C^9=h_C^{16}=1.
$$

The exact generic rank and cohomology require the elementary incoming-rank witness and skew parity proved below, in addition to the certificate. Degrees nine and sixteen are the closed-window endpoints in the zero-index residue. Their nonzero cohomology is compatible with RC and GCW.

## Independent replay

The [standalone verifier](higher-critical-q7-review.cpp) was written without inspecting the generator `higher-critical.cpp`; the earlier q9 verifier was used as a reference. The generator remains unread by this reviewer. The verifier explicitly distinguishes coefficient colors of weight $q=7$ from basis vertices of weight $p=9$, with $n=2p+q=25$.

It initializes a bitset with every nine-subset of $[25]$. For each prefix color $c$, it enumerates all unordered partitions of the 18-coordinate complement $[25]\setminus c$ into two nine-subsets, independently of which vertices are active. The first part contains the least complementary coordinate and eight of the other seventeen coordinates. Thus each color checks exactly $\binom{17}{8}=24,310$ candidate edges. Both endpoints are deleted whenever both are active. A fixed color class is a matching, so immediate deletion yields exactly the same result as simultaneous deletion.

All 4,809 colors are valid, distinct seven-subsets; all claimed counts are positive and match exhaustive replay. The verifier checks the intermediate survivor count after the first 465 colors, constructs the complete residual disjointness graph after the whole prefix, verifies that every residual edge has a different color, and verifies that no prefix color remains. Each recorded tail component must contain exactly two valid nine-subsets, be a disjointness edge, and have both endpoints still present when consumed. This checks both tail legality and pairwise disjointness. Finally, the surviving set must equal the certificate's exact 301 omitted masks, including uniqueness and weight checks.

The [recorded output](higher-critical-q7-review.json) reports:

| Quantity | Verified value |
| --- | ---: |
| Initial nine-subset count | 2,042,975 |
| Distinct prefix color count | 4,809 |
| Complement partitions examined | 116,906,790 |
| Prefix matching edge count | 1,020,369 |
| Residual vertex count | 2,237 |
| Residual disjointness edge count | 11,538 |
| Residual isolated vertex count | 300 |
| Ordinary tail matching edge count | 968 |
| Total selected edge count | 1,021,337 |
| Final omitted vertex count | 301 |
| Principal Pfaffian order | 2,042,674 |

The residual graph has 1,937 nonisolated vertices, so every matching has at most $\lfloor1,937/2\rfloor=968$ edges. The explicit tail attains this bound. This proves its maximum cardinality directly, without trusting the generator's matching routine. Maximality is not needed for the nonzero-coefficient implication; the verified cardinality and unique-color condition are sufficient.

The proof-relevant counts and the intermediate survivor count were checked. The generator's earlier diagnostic `tail_start_edge_count` was not recomputed and is not used anywhere in this proof.

Compile and replay from the repository root:

```sh
c++ -O3 -std=c++17 -Wall -Wextra -pedantic research/syk-r-charge-concentration/msg/higher-critical-q7-review.cpp -o /tmp/higher-critical-q7-review
/tmp/higher-critical-q7-review research/syk-r-charge-concentration/msg/higher-critical-q7-certificate.json
```

Compilation succeeded with the displayed warning flags, and the replay exited successfully. Its recorded runtime was 0.552592 seconds on the current machine. No dense matrix was constructed.

## Coefficient proof

Let $\mathcal V=\binom{[25]}9$, and write $x_c$ for the actual seven-form coefficient indexed by a seven-subset $c$. Top-wedge pairing identifies the degree-nine multiplication map with the matrix

$$
B_C(A,B)=[e_A\wedge C\wedge e_B]_{e_1\wedge\cdots\wedge e_{25}},
\qquad A,B\in\mathcal V.
$$

This matrix is skew-symmetric: exchanging the two degree-nine inputs contributes $(-1)^{9^2+2\cdot9\cdot7}=-1$. Its entry is zero when $A\cap B\ne\varnothing$; otherwise it is $\pm x_{[25]\setminus(A\cup B)}$. For each color $c$ and vertex $A$, there is at most one incident edge of color $c$, namely the edge to $[25]\setminus(A\cup c)$ when $A\cap c=\varnothing$. Every color class is therefore a matching.

Let $E_i$ be the entire surviving matching of prefix color $c_i$ at stage $i$, and let $m_i=|E_i|$. Let $F$ be the recorded ordinary tail matching, let $T$ be the final omitted set, and put $S=\mathcal V\setminus T$. The verified deletion process shows that the disjoint union of all $E_i$ and $F$ is a perfect matching of $S$.

Consider the monomial

$$
M(x)=\prod_{i=1}^{4809}x_{c_i}^{m_i}\prod_{e\in F}x_{c(e)}
$$

in $\operatorname{Pf}(B_C[S,S])$. No tail color is a prefix color, and the tail colors are mutually distinct, as verified in the full residual graph.

A perfect matching contributing $M$ must contain every edge of $E_1$: the full initial graph has precisely $m_1$ edges of color $c_1$, and all their endpoints belong to $S$. Restricting away the omitted vertices deletes none of these edges. After removing these forced endpoints, the same argument forces all edges of $E_2$, and induction forces the entire prefix. At each stage, the graph on the remaining chosen vertices is the replay's active graph restricted away $T$, and every selected edge retains both endpoints.

After the prefix is forced, each selected tail color occurs exactly once in the entire residual graph, so its edge is also forced. Exactly one perfect matching contributes $M$. Each nonzero matrix entry has coefficient $\pm1$, and every Pfaffian matching term has sign $\pm1$. The coefficient of $M$ is therefore $\pm1$. Its exact sign was not computed and is unnecessary. This is an ordinary Pfaffian proof; no determinant cycle correction, auxiliary edge variable, or characteristic-two argument is used.

Thus the principal Pfaffian is a nonzero polynomial in the full affine coefficient space $\Lambda^7\mathbb C^{25}$. Its nonvanishing locus is a nonempty Zariski-open set, and the corresponding principal determinant is its nonzero square. On that locus, the middle multiplication rank is at least $|S|=2,042,674$.

## Incoming rank and parity

The incoming map $C\wedge-:\Lambda^2\mathbb C^{25}\to\Lambda^9\mathbb C^{25}$ has generic rank $\binom{25}{2}=300$. An explicit injective witness is

$$
C=e_{1}\wedge\cdots\wedge e_7
 +e_8\wedge\cdots\wedge e_{14}
 +e_{15}\wedge\cdots\wedge e_{21}.
$$

For each basis two-subset $J$, at least one of the three disjoint seven-coordinate blocks misses $J$, giving a nonzero output term. The output supports for two different $J$ cannot coincide within the same block, because removing that block recovers $J$. They also cannot coincide across different blocks: an output of degree nine cannot contain two disjoint seven-coordinate blocks. Hence these 300 images have pairwise disjoint supports and are linearly independent. Injectivity is a nonempty open condition on the full coefficient space.

Intersect that open set with the certified Pfaffian open set. Write $D=\binom{25}{9}=2,042,975$ and $r_9=\operatorname{rank}B_C$. Since $C\wedge C=0$, the 300-dimensional incoming image lies in the kernel of the middle differential, so

$$
r_9\le D-300=2,042,675.
$$

Skew symmetry forces $r_9$ to be even, strengthening the bound to $r_9\le2,042,674$. The Pfaffian gives the reverse inequality. The two nonempty open sets intersect because the coefficient space is an irreducible affine space. Therefore, generically,

$$
r_9=2,042,674,
\qquad h_C^9=D-300-r_9=1,
\qquad h_C^{16}=1
$$

by top-wedge duality. The degree-nine residue has degrees $2,9,16,23$ and Euler index $300-2,042,975+2,042,975-300=0$. The conclusion refines the allowed endpoint multiplicity; applying it to any higher-dimensional extension requires a separate argument.

A separate mathematical subreview independently confirmed the forcing argument, its restriction away $T$, the three-block incoming witness, and the parity deduction.

## Provenance

| Artifact | SHA-256 |
| --- | --- |
| Frozen certificate | `265ef24a241f6010770fa8305f56c0c43d4de87e1bac7810640300f4f2583478` |
| Independent verifier | `a015176b506d7b823cf867c9d6de9c9ffe9f9b9d0550a95ea81b0603e0a6c007` |
| Recorded replay output | `e4b26eb6a68e34d1d5f6ea8f6c235d9e6a73c596f0f8e4783214f8f1a6a5c6cb` |

The certificate and input directory were not modified. This reviewer made no commit.
