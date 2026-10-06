# Critical Pfaffian q9 probe

Date: 2026-10-06. This is a bounded computational search, with the unit entry and input guide read in full. The Markdown style skill is applied to this note.

## Resource and plan

At $q=9$, the graph has $\binom{27}{9}=4,686,825$ vertices, degree $\binom{18}{9}=48,620$, and $113,936,715,750$ edges. The graph stays implicit. A direct array indexed by 27-bit masks uses 512 MiB for mutable positions; the active vertex vector uses about 18 MiB. Installed physical memory is 24 GiB.

The search samples an active disjoint pair and exhausts its complementary color. A color is processed by whichever is smaller: scanning all active vertices, or enumerating the 24,310 unordered complementary pairs supported outside that color. Enumeration uses two precomputed 9-bit deposit tables. The approximate independent-survivor model predicts tens of thousands of colors before 10,000 survivors, and around 0.5–2 billion simple membership probes. This estimate is heuristic.

At 10,000 survivors, all residual disjoint edges are built explicitly, grouped by color. Repeated colors are exhausted in descending current multiplicity while incident counts are updated. Once every residual color occurs at most once, Boost's checked Edmonds maximum-cardinality matching supplies the final matching. Each chosen tail edge is recorded as a final singleton color. A one-seed initial run has a ten-minute prefix limit. A limit exit records the valid partial certificate instead of implying success.

The first selected color becomes an isolated surviving vertex. No analogous isolation claim is made for later selected colors: vertices removed in earlier stages can leave a surviving neighbor whose partner is already absent. Accordingly later colors are sampled without an active/inactive-color restriction.

## Reproduction

The source is [critical-pfaffian-q9.cpp](critical-pfaffian-q9.cpp). It uses the header-only Boost graph library, available in the local SageMath installation. Compile and run:

```sh
clang++ -O3 -std=c++17 -I/Applications/SageMath-10-9.app/Contents/Frameworks/Sage.framework/Versions/10.9/local/include research/syk-r-charge-concentration/msg/critical-pfaffian-q9.cpp -o /tmp/critical-pfaffian-q9
/tmp/critical-pfaffian-q9 9 0 10000 600 research/syk-r-charge-concentration/msg/critical-pfaffian-q9-certificate.json
```

The output gives ordered colors, positive exhaustion counts, omitted vertices, and explicit matching-tail edges. Bit $i$ denotes original coordinate $i+1$. An independent replay of every color is required before accepting a rank consequence. The generator verifies tail maximal cardinality, positive counts, distinct colors, and vertex accounting, but is not its own independent replay.

## Result

Seed zero with the 10,000-vertex tail cutoff completed in 2.10 seconds. Its 18,501-color sampled prefix left 9,999 vertices. Repeated-color exhaustion then left 3,255 vertices and 38,399 edges, all with distinct colors. This graph had three isolated vertices, and the checked maximum matching covered all 3,252 nonisolated vertices. The complete certificate has 21,600 colors and covers 4,686,822 of the 4,686,825 original vertices.

The preserved [certificate](critical-pfaffian-q9-certificate.json) therefore proposes a Pfaffian minor with a unique monomial of coefficient $\pm1$, of size 4,686,822. Conditional on independent replay of the ordered exhaustion counts, the generic endpoint cohomology satisfies $\dim H^9\leq2$. This is an endpoint rank bound, not a proof of the complete concentration conjecture. The parent investigation is arranging that replay separately.

Twenty additional seeds were tried with the same 10,000-vertex cutoff, with no smaller residual. Their omitted counts were

| Seed | Omitted count |
| ---: | ---: |
| 0 | 3 |
| 1 | 6023 |
| 2 | 373 |
| 3 | 167 |
| 4 | 897 |
| 5 | 2545 |
| 6 | 395 |
| 7 | 2165 |
| 8 | 309 |
| 9 | 247 |
| 10 | 417 |
| 11 | 313 |
| 12 | 437 |
| 13 | 5 |
| 14 | 339 |
| 15 | 5 |
| 16 | 295 |
| 17 | 855 |
| 18 | 2699 |
| 19 | 151 |
| 20 | 19 |

Seed zero with earlier explicit tail cutoffs 20,000 and 30,000 left 381 and 693 vertices respectively. Thus neither arbitrary color order nor earlier greedy tail elimination guarantees the favorable small residual. A one-vertex certificate was not found in this bounded search. The [search summary](critical-pfaffian-q9-search-summary.json) records runtime, color count, and SHA-256 hashes of the frozen source and accepted candidate certificate. Inferior trial certificates remain temporary and are not needed to replay the preserved witness.
