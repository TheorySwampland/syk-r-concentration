# Nonic symmetric certificate review

Date: 2026-10-06. Independent exhaustive review of [the frozen nonic candidate](nonic-symmetric-q9-certificate.json), SHA-256 `603374399317b304b17d09c4f13a9dc30fa42031e3889295207465a8d4e6656a`. The unit entry and input guide had already been read in full. This review uses the [symmetric determinant argument](symmetric-critical-proof.md), with fresh computational replay and the incoming-map proof given below. No input, accepted symmetric artifact, or generator source was modified. No generator source was read or copied, and no dense matrix or numerical rank calculation was used.

## Verdict

The certificate passes. At $(N,q,p)=(29,9,10)$, it exhibits a principal minor of the actual exterior multiplication matrix of size $20029980$, with exact determinant monomial coefficient **$-4$**. Its entire residual graph has distinct edge colors, and its omitted set is exactly the set of $30$ residual isolated vertices. The tail therefore realizes an optimal double-cover matching on that residual graph.

Since the incoming map $d_C:\Lambda^1\mathbb C^{29}\to\Lambda^{10}\mathbb C^{29}$ has generic rank $29$, the certified rank gives

$$
h_C^{10}=h_C^{19}\leq20030010-29-20029980=1
$$

on a nonempty Zariski-open subset of the full coefficient space. It does **not** prove endpoint vanishing.

## Independent algorithm

The [C++ source](nonic-symmetric-review.cpp) adapts only this reviewer's earlier independent verifier. It indexes an active bitmap directly by coordinate masks, and maintains a list of immutable degree-$10$ coordinate masks. The list is compacted only by removing masks whose active bit has already been cleared; it does not use colex indices, mutable-position lookup, generator adjacency, or generator matching data.

For each prefix color $S$, the verifier exhausts all current edges of that color by one of two equivalent methods.

* While the live list is large, it enumerates every degree-$10$ subset $a$ of the $20$-coordinate complement that omits its largest coordinate, then sets $b=([29]\setminus S)\setminus a$. Exactly one endpoint of every unordered complementary pair omits that largest coordinate, so this examines all $\binom{19}{10}=92378$ unordered possibilities once. A table for each of three disjoint chunks of $7$, $6$, and $6$ local coordinates deposits the local bit mask into the actual coordinates. The tables change the encoding cost, not the enumerated set.
* Once the live list is smaller, it scans every mask in that list, skips deleted vertices and masks intersecting $S$, and forms the same complement $b$. The test $a<b$ chooses one orientation. Every current endpoint remains in the list, so this also exhausts the full current color class.

The active bitmap decides membership in both methods. Every stage's observed edge count must equal its frozen count. Endpoints are collected first and deleted only after the entire color class has been examined. Every selected prefix color must be a valid, previously unused degree-$9$ coordinate mask.

The verifier then checks that every tail component uses valid active degree-$10$ vertices, that the components are pairwise disjoint, and that each is a doubled edge or a simple odd cycle. Every edge, including each closing cycle edge, is checked against actual coordinate disjointness. Tail colors are reconstructed as coordinate complements and must be absent from the prefix. The exact omitted set must equal the residual set minus the tail support.

Finally, the verifier scans every unordered pair of residual vertices, reconstructs every actual exterior edge, and checks uniqueness of **all** residual edge colors. Thus the stronger global uniqueness property is established, not just distinctness among selected tail edges. It verifies that the omitted set is exactly the residual isolated set.

The prefix completed in approximately $16.6$ seconds on the review host, with progress printed every $1000$ stages. The independent replay performed $1823172208$ complement-pair inspections over $19736$ stages and $446203428$ live-list inspections over $11502$ stages. No existing verification was rerun.

## Reproduction

The [Python driver](nonic-symmetric-review.py) uses only the standard library and a C++17 compiler. It checks the frozen certificate hash, compiles the verifier into a temporary directory, passes the certificate's mathematical fields, and checks the corresponding reported counts. Run:

```sh
uv run python research/syk-r-charge-concentration/msg/nonic-symmetric-review.py
```

The [machine-readable output](nonic-symmetric-review.json) records source and driver hashes, exact counts, signs, coefficient, and omitted coordinate masks. The [digest manifest](nonic-symmetric-review.sha256) additionally freezes this report and the output. Search seed, elapsed search time, and heuristic description are metadata, not assertions verified by this replay. The generator hash is retained solely for provenance; the independent review does not rely on that implementation.

## Exact result

| Quantity | Verified value |
| --- | ---: |
| Initial matrix size $\binom{29}{10}$ | 20030010 |
| Prefix stage count | 31238 |
| Exhausted prefix edge count $\sum_i m_i$ | 10011977 |
| Residual vertex count | 6056 |
| Residual edge count | 87639 |
| Tail doubled-edge count $d$ | 2940 |
| Tail odd-cycle count $c$ | 2 |
| Odd-cycle length | 135, 11 |
| Tail covered vertex count | 6026 |
| Exact omitted/isolated count | 30 |
| Certified principal minor size | 20029980 |
| Exact monomial coefficient | $-4$ |

Let

$$
A_{ab}=[C\wedge e_a\wedge e_b]_{e_1\wedge\cdots\wedge e_{29}}
=\sigma_{ab}c_{[29]\setminus(a\cup b)}
$$

for disjoint degree-$10$ coordinate sets $a,b$, with zero otherwise. The verifier computes the actual exterior sign from the inversion count of the concatenated increasing coordinate lists $(S,a,b)$, where $S=[29]\setminus(a\cup b)$. It also checks symmetry $\sigma_{ab}=\sigma_{ba}$ on every removed prefix edge and every selected tail edge.

The principal vertex set is the set of all degree-$10$ coordinate masks except the exact $30$ omissions recorded in the output. For its determinant, take the monomial whose prefix exponents are $2m_i$, whose doubled-edge color exponents are $2$, and whose odd-cycle edge exponents are $1$. Exhaustion forces all prefix transpositions. Residual color uniqueness forces the selected tail edge support. The two orientations of each odd cycle contribute equally, so the exact coefficient is

$$
(-1)^{\sum_i m_i+d}2^c
\prod_{K\text{ odd cycle}}\prod_{e\in K}\sigma_e
=(-1)^{10011977+2940}\,4\,(+1)(+1)=-4.
$$

Both odd-cycle edge-sign products were computed independently from their actual coordinate lists and equal $+1$. A separate static sign review agreed. The monomial's total degree is

$$
2(10011977)+2(2940)+135+11=20029980,
$$

equal to the certified minor size. Its nonzero integer coefficient proves that the minor is a nonzero polynomial over $\mathbb C$.

The tail covers all $6026$ nonisolated residual vertices. Orienting its cycles cyclically and its doubled edges in both directions produces a bipartite-double-cover matching of size $6026$. Since none of the $30$ isolated left-copy vertices can be matched, this attains the elementary upper bound $6056-30$ and proves optimality for the fixed residual graph. No claim of optimality over other exhaustion prefixes is made.

## Incoming map and generic intersection

Choose disjoint coordinate $9$-sets $A,B\subset[29]$ and set $C_0=e_A+e_B$. For $x=\sum_jx_je_j$, the coefficient of $A\cup\{j\}$ in $C_0\wedge x$, for each $j\notin A$, is $\pm x_j$. It receives no contribution from $e_B\wedge x$, because the disjoint $9$-set $B$ cannot fit into $A\cup\{j\}$. Thus $C_0\wedge x=0$ first forces all coefficients outside $A$ to vanish. The coefficients of $B\cup\{j\}$ for $j\in A$ then force the remaining coefficients to vanish. Consequently $d_{C_0}|_{\Lambda^1}$ is injective.

This proves that $r_1(C)=29$ on a nonempty Zariski-open subset. The nonzero determinant polynomial supplies another nonempty Zariski-open subset on which $r_{10}(C)\geq20029980$. These opens intersect because the full coefficient space $\Lambda^9\mathbb C^{29}$ is irreducible. Since $C\wedge C=0$, on their intersection

$$
0\leq h_C^{10}
=\binom{29}{10}-r_1(C)-r_{10}(C)
\leq1.
$$

Top-wedge duality gives the same bound at degree $19$. The sparse incoming-map witness is not claimed to realize the determinant; intersection of the two nonempty opens supplies simultaneous validity.

## Scope

The review proves the candidate rank lower bound and the generic endpoint bound $h_C^{10}=h_C^{19}\leq1$. It does not select between endpoint multiplicities $0$ and $1$. These endpoints lie in the zero-index residue at $(N,q)=(29,9)$, so this ingredient alone neither proves fixed-dimensional RC nor refutes it.

Any consequence at a neighboring dimension requires its additional exact-sequence or transfer argument and the remaining degree bounds. Those assembly steps are outside this replay's scope. No statement about all dimensions or all odd interaction orders follows solely from this certificate.
