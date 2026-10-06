# Septic third-critical bounded trial

Date: 2026-10-06. Status: the single authorized candidate failed the prescribed omission threshold. No additional seed, enlarged search, dense matrix, or accepted-certificate replay was run. This note records an unsuccessful construction attempt, not a new rank or concentration result.

## Outcome

The proposed critical parameters were

\[
(q,p,N)=(7,10,27),\qquad
M=\binom{27}{10}=8,436,285,\qquad
\binom{27}{3}=2,925.
\]

The prescribed stopping threshold was at most \(2,932\) omitted vertices; \(2,925\) was the ideal incoming-dimension target. The [retained candidate](septic-third-critical-certificate.json) instead omits \(28,319\) vertices. It therefore does not meet the requested threshold for the subsequent dimension-28 assembly.

| Quantity | Recorded value |
| --- | ---: |
| Trial count | \(1\) |
| Seed | \(0\) |
| Random-prefix cutoff | \(100,000\) |
| Prefix time budget | \(120\) seconds |
| Sampled prefix colors, including three initial colors | \(4,611\) |
| Explicit tail vertices | \(99,969\) |
| Explicit tail edges | \(4,568,754\) |
| Complete exhaustion colors | \(16,225\) |
| Complete exhaustion edges | \(4,203,711\) |
| Singleton-color tail vertices | \(28,863\) |
| Singleton-color tail edges | \(1,166\) |
| Final isolated vertices | \(28,252\) |
| Retained doubled edges | \(272\) |
| Retained odd cycles | \(0\) |
| Tail covered vertices | \(544\) |
| Omitted nonisolated vertices | \(67\) |
| Total omitted vertices | \(28,319\) |
| Candidate principal size | \(8,407,966\) |
| Generator time in the JSON | \(7.65364\) seconds |
| Process wall time | \(8.67\) seconds |
| Maximum resident set size | \(267,059,200\) bytes |

The generator's final stderr time was \(7.65699\) seconds; the JSON time was recorded immediately before serialization finished. The [search summary](septic-third-critical-search-summary.json) retains both mathematical metadata and the source/candidate hashes.

The source performs internal vertex accounting, color uniqueness, and singleton-tail checks. The unsuccessful candidate has not received an independent exhaustive replay. Under the existing determinant-certificate criterion, its entirely doubled-edge cover proposes a coefficient \(-1\), since \(8,407,966/2=4,203,983\) is odd. That conditional calculation is not promoted into an independently accepted rank claim.

## Source and resource bound

The [new source](septic-third-critical.cpp) copies the algorithm of the frozen [compact-index nonic generator](nonic-symmetric.cpp), changing only its opening comments. It already supports arbitrary odd \(q\), even \(p\), and \(N=q+2p\le30\).

The active list and compact position array use about \(67.5\) MB together for these parameters. No \(M\times M\) matrix is stored. The explicit graph is constructed only after the active set reaches the cutoff. The observed tail and memory use were smaller than in the earlier successful nonic trial, so runtime and storage were not the limiting issue here.

The initial mode exhausts three disjoint colors, then uses the previously implemented random prefix, minimum-degree repeated-color choice, singleton-leaf handling, degree buckets, and seeded tie order. The final singleton-color graph uses the existing bipartite-double-cover matching extraction. Although the required ideal principal size is even and a pure doubled-edge cover can suffice, no new blossom implementation was introduced for this trial.

The complete invocation was:

~~~sh
clang++ -O3 -std=c++17 research/syk-r-charge-concentration/msg/septic-third-critical.cpp -o /tmp/septic-third-critical
/usr/bin/time -l /tmp/septic-third-critical 7 10 0 100000 120 research/syk-r-charge-concentration/msg/septic-third-critical-certificate.json disjoint_triple_mindegree_randomtie_leaf_bucket
~~~

No second candidate was run after the miss.

## Three-color prefix

Let the disjoint seven-coordinate sets be

\[
A=\{1,\ldots,7\},\qquad
B=\{8,\ldots,14\},\qquad
D=\{15,\ldots,21\},
\]

with six remaining coordinates. Their masks are \(127,16256,2080768\). A color-\(S\) edge joins complementary ten-subsets in \(S^c\); every such color graph is a matching.

After the three successive exhaustions, the permanently isolated vertices form exactly these disjoint families:

* \(A\cup T\), with \(T\subset A^c\), \(|T|=3\): \(\binom{20}{3}=1140\).
* \(B\cup T\), with \(T\subset B^c\), \(|T|=3\), \(T\cap A\ne\varnothing\): \(\binom{20}{3}-\binom{13}{3}=854\).
* \(D\cup T\), with \(T\subset D^c\), \(|T|=3\), \(T\cap A\ne\varnothing\), \(T\cap B\ne\varnothing\): \(\binom{20}{3}-2\binom{13}{3}+\binom63=588\).

The first family is isolated immediately because every possible neighbor is disjoint from \(A\) and was removed. For the second and third families, a surviving possible neighbor has a current-color mate intersecting every previously exhausted block, so the relevant exhaustion removes that neighbor.

The other surviving vertices meet each of \(A,B,D\) without containing any whole block. Such a vertex has an active disjoint neighbor: choose one unused coordinate from each block, then seven additional coordinates in its seventeen-coordinate complement. This neighbor also meets each block and contains no entire block, so it survives. Thus there are no further isolated vertices immediately after these three stages.

The exact initial isolate count is therefore

\[
1140+854+588=2582=\binom{27}{3}-7^3.
\tag{1}
\]

The edge counts are

\[
\frac12\binom{20}{10}=92378,\qquad
92378-\binom{13}{3}=92092,\qquad
92378-2\binom{13}{3}+\binom63=91826.
\tag{2}
\]

For the third count, exclude partitions that put all of \(A\) or all of \(B\) on one endpoint and then restore the partitions placing the two whole blocks on opposite endpoints.

These formulas have an exterior-algebra interpretation. Put

\[
C_0=\operatorname{vol}_A+\operatorname{vol}_B+\operatorname{vol}_D.
\]

In multiplication \(C_0\wedge-:\Lambda^3V\to\Lambda^{10}V\), distinct nonzero coordinate columns have disjoint supports: a ten-set cannot contain two distinct seven-blocks. A three-set gives a zero column exactly when it meets all three blocks, hence consists of one coordinate from each. Therefore

\[
\ker(C_0\wedge-)=
\langle a\wedge b\wedge d:a\in A,\ b\in B,\ d\in D\rangle,
\qquad \dim\ker=343,
\]

and the rank is \(2582\). This describes the special three-volume coefficient; it does not identify it with the generic incoming rank.

The three edge counts and exact isolate classification were independently checked symbolically by a separate algebraic contributor. A direct set check against the retained JSON also confirmed that all \(2582\) prescribed masks belong to its final omission set. This component check does not replay the subsequent \(16,222\) exhaustion colors.

## Boundary of the failed trial

The initial three-color prefix accounts for only \(2582\) isolated vertices. The later heuristic stages finish with \(28,252\) isolates, an additional \(25,670\); another \(67\) nonisolated vertices are omitted. Thus replacing the final tail extraction alone cannot reach the requested \(2932\) threshold on this recorded residual graph.

The failure belongs to this one ordered color-elimination candidate. It proves no upper bound on the generic exterior rank, no impossibility of another certificate, and no obstruction to RC. The prescribed dimension-28 consequence remains unestablished by this branch.
