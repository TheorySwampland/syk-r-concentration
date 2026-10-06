# Higher septic critical Pfaffian

Date: 2026-10-06. The unit entry, input guide, and fixed conjecture were read in full. This investigation applies the Markdown style skill and extends the accepted [Pfaffian exhaustion method](critical-pfaffian.md) to the next septic critical degree. The [certificate](higher-critical-q7-certificate.json) and [generator](higher-critical.cpp) are frozen. Fresh independent replay is pending; this record initially states a candidate result.

## Candidate

For a generic septic form on $V=\mathbb C^{25}$, the certificate proposes

$$
\operatorname{rank}(C\wedge-:\Lambda^9V\longrightarrow\Lambda^{16}V)
=2042674,
\qquad h_C^9=h_C^{16}=1.
$$

The proposed rank reaches the largest even value compatible with the incoming $300$-dimensional image. This endpoint result, together with accepted lower-dimensional input and the separately reviewed rank-seven cone criterion, would imply new GCW and RC at dimensions $26$ and $27$. The complete application is recorded separately in [the concentration assembly](septic-second-boundary-concentration.md).

| Certificate quantity | Value |
| --- | ---: |
| $q,p,N$ | $7,9,25$ |
| Initial vertex count $\binom{25}{9}$ | $2042975$ |
| Ordered prefix color count | $4809$ |
| Prefix matched pair count | $1020369$ |
| Residual singleton-color graph vertex count | $2237$ |
| Residual singleton-color graph edge count | $11538$ |
| Residual isolated vertex count | $300$ |
| Ordinary tail matching pair count | $968$ |
| Omitted vertex count | $301$ |
| Proposed Pfaffian minor size | $2042674$ |

## Pfaffian coefficient

With $N=q+2p$ and odd $p=9$, the bilinear form

$$
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}
$$

on $\Lambda^pV$ is alternating. Its rank is the rank of multiplication by $C$ in degree $p$. In the increasing support basis, an entry indexed by two disjoint $p$-sets $a,b$ is $\pm c_S$, where $S=[N]\setminus(a\cup b)$ is a $q$-set. Entries at intersecting supports vanish. Every color $S$ is a matching, since the partner of $a$ is determined by $S$.

An ordered prefix exhausts all current edges of each selected color and removes their endpoints. If a step has $m$ edges, the exponent $m$ of its color in a Pfaffian term forces all those edges: they are all available edges of that color after the preceding steps. The selected principal minor retains every endpoint removed by the prefix. Therefore it contains all these forced pairs, and induction forces the entire prefix in any term with the recorded color exponents.

After the prefix, every residual graph edge has a different color. Each selected ordinary matching edge in the tail is then forced by its color. Consequently, on the principal submatrix obtained by omitting the recorded $301$ vertices, the prescribed monomial occurs in exactly one Pfaffian term. Its coefficient is $+1$ or $-1$, including the exterior multiplication signs, and cannot vanish. The resulting rank bound needs neither maximum-cardinality optimality of the tail matching nor a trusted search heuristic.

The tail uses only disjoint pairs. Odd cycles, which were valid for the previous symmetric determinant calculation, do not certify this alternating matrix.

## Incoming rank and parity

The incoming differential is

$$
C\wedge-:\Lambda^2V\longrightarrow\Lambda^9V.
$$

It is injective on a nonempty open set. One direct witness is $C=e_A+e_B+e_D$ for three pairwise disjoint seven-element supports. Every two-element support $J$ misses at least one of these three blocks, so $C\wedge e_J$ has a nonzero term. Supports from distinct inputs cannot coincide: within a fixed block the input is recovered by removing the block; across two distinct blocks equality would require a two-set to contain a seven-set. Thus the images of all $\binom{25}{2}=300$ basis vectors are linearly independent. Two disjoint volume terms alone would not suffice, since a pair meeting both blocks would lie in their common annihilator.

On the nonempty open set where the incoming map is injective, its image lies in the radical of $A_C$ because $C\wedge C=0$. Thus

$$
\operatorname{rank}A_C\leq2042975-300=2042675.
$$

An alternating matrix has even rank, so the upper bound improves to $2042674$. Intersect this open set with the nonvanishing Pfaffian open set. The certificate lower bound then gives exact rank $2042674$ and

$$
h_C^9=2042975-300-2042674=1.
$$

Top-wedge duality gives the equal endpoint $h_C^{16}=1$. This parity argument is an exact generic endpoint statement, not only an upper bound. These degrees lie inside the permitted closed GCW window and in the zero-index residue; their nonzero cohomology does not contradict RC.

## Search

The generator adapts the frozen symmetric experiment only as an implicit support-graph engine. It uses an ordinary augmenting-path blossom algorithm for the final graph. Its successful mode performs these steps:

1. Exhaust two disjoint seven-element colors.
2. Sample disjoint active pairs and exhaust their complementary colors until the active list reaches the cutoff.
3. Build the residual disjointness graph, group its edges by color, and repeatedly choose a minimum-positive-degree vertex incident to a repeated color. Choose an incident color of largest current multiplicity, with seeded random tie breaking, then exhaust that whole color.
4. Exhaust a singleton-color leaf edge immediately when encountered. This prevents a later color removal from abandoning its leaf vertex.
5. Once every remaining color is a singleton, use an ordinary general-graph matching to select disjoint pairs and emit the remaining omission set.

An intrusive degree bucket gives constant-time updates to the minimum-degree data structure and avoids storing repeated stale priority-queue entries. This changes tie order, not the meaning of the emitted certificate. Generator modes also preserve the earlier priority-queue trials, a failed third-disjoint-color prefix, and an experimental local isolation-cost rule. Only the successful mode above is used for the retained certificate.

The [search summary](higher-critical-search-summary.json) records all $22$ trials, source and certificate hashes, runtimes, and omission counts. The smallest-cutoff trial omitted $5307$ vertices. Larger cutoffs reduced this to $311$ before the bucket implementation and seed variation reached $301$. A third disjoint prefix color performed poorly, omitting $18191$ vertices at a $100000$ cutoff; it was not pursued. The local isolation-cost experiment did not improve its tested case.

The successful run used seed $4$, cutoff $160000$, and about $15.66$ seconds of generator time. The explicit tail began with $159941$ vertices and $60878131$ edges. The support-position array has $2^{25}$ 32-bit entries, about $128$ MiB. No dense exterior multiplication matrix was constructed. The prefix time limit is a sampling bound; explicit tail work is bounded by the chosen vertex cutoff and is not interrupted by that time limit.

This is one finite certificate, not a uniform guarantee for the color-exhaustion method or a proof of universal RC.

## Reproduction

```sh
clang++ -O3 -std=c++17 research/syk-r-charge-concentration/msg/higher-critical.cpp -o /tmp/higher-critical
/tmp/higher-critical 7 9 4 160000 60 <output.json> disjoint_mindegree_randomtie_leaf_bucket
```

Certificate masks use bit $i$ for coordinate $i+1$. `colors` and `counts` give the ordered exhaustion prefix; `tail_component` gives every ordinary tail matching edge as a two-entry list; `remaining` is the sorted omission set. The runtime field is provenance and is not part of the mathematical certificate. Fresh review is assigned to [the independent replay record](higher-critical-q7-review.md).
