# Nonic symmetric determinant experiment

Date: 2026-10-06. The unit entry, input guide, and fixed conjecture were read. The Markdown style skill is applied. This bounded experiment extends the independently accepted symmetric determinant method to $(q,p,N)=(9,10,29)$. Its frozen candidate is awaiting independent replay.

## Candidate

The first nonic trial met the prescribed omission threshold $38$, so the search stopped. The [frozen certificate](nonic-symmetric-q9-certificate.json) omits 30 of the $\binom{29}{10}=20030010$ vertices and proposes a principal determinant of size $20029980$. Its prescribed monomial has coefficient $\pm4$, subject to independent verification of the actual exterior signs and exhaustive counts.

| Quantity | Value |
| --- | ---: |
| Sampled prefix color count | 19286 |
| Explicit graph cutoff | 100000 |
| Explicit graph edge count | 18874734 |
| Complete exhaustion prefix color count | 31238 |
| Complete prefix edge count | 10011977 |
| Distinct-color residual vertex count | 6056 |
| Distinct-color residual edge count | 87639 |
| Tail covered vertex count | 6026 |
| Tail doubled-edge count | 2940 |
| Odd-cycle lengths | 135 and 11 |
| Omitted vertex count | 30 |
| Generator elapsed time | 16.1 seconds |
| Maximum resident set size | 1315340288 bytes |

Generic incoming multiplication in degree one has rank 29. The proposed minor would therefore give generic $h^{10}(29,9)\le1$. The [reviewed second-boundary criterion](septic-second-boundary-criterion.md), with its [fresh review](septic-second-boundary-criterion-review.md), needs only $h^{10}(29,9)\le9$ to prove GCW/RC in dimensions 30 and 31. No claim of strong endpoint vanishing at dimension 29 is made.

## Resource decision

A direct position array indexed by every 29-bit mask would use 2 GiB. The new [source](nonic-symmetric.cpp) instead indexes positions only by the $20030010$ actual ten-subsets, using 80120040 bytes. For a support with increasing zero-based coordinates $b_1<\cdots<b_{10}$, its colex rank is

$$
\operatorname{ind}(b_1,\ldots,b_{10})=\sum_{i=1}^{10}\binom{b_i}{i}.
$$

Split the mask into 15 low bits and 14 high bits. A low-part table and 11 high-part tables, indexed by the low-part population count, evaluate this sum with two table lookups and one population count. These tables use less than 1 MiB. Initial enumeration checks the rank against the running counter for **every** ten-subset. Mutable vertex deletion otherwise retains the original swap-with-last behavior, so the new indexing does not change the random sampling semantics.

Before the nonic run, the compact-index implementation reproduced every mathematical field of the accepted quintic certificate: ordered colors, counts, exact omission set, and tail components. This targeted benchmark checked the new indexing and integration; the accepted certificate was not exhaustively replayed again.

The run constructed only a 100000-vertex residual graph. Its peak resident memory was about 1.23 GiB, well below the initial direct-array design plus graph overhead. The prefix had a 120-second budget and progress reporting; the actual complete process took about 16 seconds. There was one live search process and one nonic seed. No large dense exterior matrix was formed.

## Algorithm

The source is a new file; accepted [symmetric-critical.cpp](symmetric-critical.cpp) and [higher-critical.cpp](higher-critical.cpp) were read but not modified. It combines:

* The symmetric determinant tail from the accepted quintic/septic search.
* The minimum-degree color choice, intrusive degree buckets, and singleton-leaf repair from the higher septic search.
* Compact colex indexing for the large nonic vertex set.

Two disjoint nine-colors are exhausted first. As proved in the [symmetric experiment](symmetric-critical.md), this leaves 29 permanently isolated vertices corresponding to the mandatory incoming kernel. The remaining sampled prefix exhausts complementary colors of randomly chosen disjoint active pairs until the cutoff.

In the explicit graph, the smallest current positive-degree vertex is chosen. Among its incident repeated colors, the largest multiplicity wins, with seeded random tie priorities. If the vertex has degree one, its sole edge is exhausted even when its color is already a singleton. Intrusive degree buckets update immediately when an edge disappears, avoiding the large stale-entry heap of earlier variants.

When every residual color is unique, Hopcroft–Karp finds a maximum matching in the bipartite double cover. Its directed paths and even cycles are replaced by doubled edges; odd cycles are retained. The [proved determinant coefficient identity](symmetric-critical-proof.md) applies to the explicit final cover. Optimality of the search matching is not needed for a rank certificate; the retained cover and the full color conditions are the proof objects.

## Reproduction and binding

General invocation:

```sh
clang++ -O3 -std=c++17 research/syk-r-charge-concentration/msg/nonic-symmetric.cpp -o /tmp/nonic-symmetric
/tmp/nonic-symmetric <q> <p> <seed> <cutoff> <seconds> <output.json> [mode]
```

The successful run was:

```sh
/usr/bin/time -l /tmp/nonic-symmetric 9 10 0 100000 120 /tmp/nonic-symmetric-q9.json disjoint_mindegree_randomtie_leaf_bucket
```

It used Apple clang 21.0.0 on arm64. Certificate masks use bit $i$ for coordinate $i+1$. The fields `colors` and `counts` describe the complete ordered exhaustion prefix; `tail_component` gives doubled edges or cyclically ordered odd cycles; `remaining` is the exact sorted omission set. Runtime metadata is not part of the mathematical certificate.

Frozen SHA-256 bindings:

* Generator: `44843e4c3a3395686b82c7ccde0930fa4cedf18235900d31664b4bcdf3d6a546`.
* Certificate: `603374399317b304b17d09c4f13a9dc30fa42031e3889295207465a8d4e6656a`.

The [search summary](nonic-symmetric-search-summary.json) preserves the stopping threshold, single-trial provenance, hashes, runtime, and memory observation. No unsuccessful nonic trial was suppressed: this branch had only the successful first trial. The search intentionally did not pursue a stronger 29-vertex omission after reaching the prescribed target.

## Remaining review

An independent verifier must replay every current-color exhaustion, reconstruct the complete final residual graph, verify all color uniqueness and tail components, compare the exact omission set, and compute the determinant signs directly from exterior coordinate order. The generic incoming-rank intersection and the [dimension 30–31 assembly](nonic-second-boundary.md) then require a separate complete proof audit. Until those reviews pass, the proposed rank and new concentration range remain candidates.
