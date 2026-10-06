# Symmetric critical certificate review

Date: 2026-10-06. Independent review of the frozen [quintic certificate](symmetric-critical-q5-certificate.json), [septic certificate](symmetric-critical-q7-certificate.json), and [determinant proof](symmetric-critical-proof.md). The unit entry, input guide, and fixed conjecture definition were read. No input was modified, no search-generator code was copied or read, and no dense matrix or numerical rank computation was used.

## Verdict

Both certificates pass independent exhaustive replay. They exhibit principal minors with exact determinant monomial coefficient $+2$, of sizes $12359$ for $(N,q,p)=(17,5,6)$ and $490291$ for $(23,7,8)$. Together with the independent incoming-map argument below, they prove generic endpoint vanishing

$$
h_C^6=h_C^{11}=0\quad(N,q)=(17,5),
\qquad
h_C^8=h_C^{15}=0\quad(N,q)=(23,7).
$$

The entire residual graph has distinct edge colors in both cases. The certified tail covers every nonisolated residual vertex, so the claimed double-cover matching cardinality is also optimal for that residual graph. No mathematical gap was found in the determinant argument or these endpoint conclusions.

## Replay method

The independent [C++ verifier](symmetric-critical-review.cpp) uses immutable coordinate bit masks and an active-membership array indexed directly by those masks. It enumerates all $p$-subsets of $[N]$ initially. At every prefix stage with color $S$, it separately enumerates every $p$-subset $a$ of $[N]\setminus S$, forms its unique complement $b=([N]\setminus S)\setminus a$, and considers the unordered pair exactly once by requiring $a<b$ numerically. It collects **all** pairs whose endpoints are currently active, checks the frozen count, and deletes their endpoints only after completing that stage's enumeration. This procedure does not use the search program's mutable position or neighborhood update mechanism.

After replaying the prefix, it checks every listed tail vertex, every component edge including the closing edge, pairwise component disjointness, and the requirement that a component is either a doubled edge or a simple odd cycle. It compares the exact omitted set to the residual set minus the tail support. Finally it scans every unordered pair of residual vertices, reconstructs every actual exterior edge and its color, and verifies uniqueness of **all** residual edge colors. It also verifies that no exhausted prefix color survives and that the omitted set is exactly the set of residual isolated vertices.

The [Python driver](symmetric-critical-review.py) uses only the standard library to decode JSON, compile the independent verifier in a temporary directory, pass the mathematical certificate fields, and compare the relevant claimed counts. Search seed, elapsed time, and heuristic mode are not mathematical assertions and are not replayed. Run:

```sh
uv run python research/syk-r-charge-concentration/msg/symmetric-critical-review.py
```

The [machine-readable output](symmetric-critical-review.json) records the certificate, source, and driver SHA-256 hashes, exact omitted masks, and all attained counts. The [digest manifest](symmetric-critical-review.sha256) also freezes this note and the output.

## Exact result

| Quantity | Quintic | Septic |
| --- | ---: | ---: |
| $(N,q,p)$ | $(17,5,6)$ | $(23,7,8)$ |
| Initial vertex count $\binom Np$ | 12376 | 490314 |
| Prefix stage count | 189 | 2371 |
| Candidate unordered complement pairs inspected | 87318 | 15257385 |
| Exhausted prefix edge count $\sum_i m_i$ | 6127 | 244726 |
| Residual vertex count | 122 | 862 |
| Residual edge count | 260 | 5183 |
| Tail doubled-edge count $d$ | 44 | 389 |
| Odd-cycle length | 17 | 61 |
| Tail covered vertex count | 105 | 839 |
| Exact omitted/isolated count | 17 | 23 |
| Certified principal minor size | 12359 | 490291 |

The matrix is

$$
A_{ab}=[C\wedge e_a\wedge e_b]_{e_1\wedge\cdots\wedge e_N}
=\sigma_{ab}c_{[N]\setminus(a\cup b)}
$$

for disjoint $a,b$, and zero otherwise. The verifier computes $\sigma_{ab}$ by counting inversions in the concatenated ordered coordinate lists $(S,a,b)$, where $S=[N]\setminus(a\cup b)$. It checks $\sigma_{ab}=\sigma_{ba}$ on every prefix edge actually removed and every tail edge. No sign is inferred from the search output.

For the monomial specified by prefix exponents $2m_i$, doubled-edge exponents $2$, and odd-cycle edge exponents $1$, the coefficient is

$$
(-1)^{\sum_i m_i+d}\,2\,
\prod_{e\text{ in the unique odd cycle}}\sigma_e.
$$

For the quintic certificate the prefix sign is $-1$, the doubled-edge sign is $+1$, and the odd-cycle edge-sign product is $-1$, giving $+2$. For the septic certificate these three signs are $+1,-1,-1$, again giving $+2$. The total monomial degrees are respectively $12359$ and $490291$, agreeing with the principal minor sizes. A separate static tail-sign review also obtained $+2$ in both cases.

The two certificate hashes at review are:

* Quintic: `f97470314c1152c33f30b85fccff0c64516d441ec61e0ddcbcd2ef50b8a33508`.
* Septic: `71a61e42a1baa0c941116a4aab67d10d7111552ca5066ddfa5a8cebd1195f8fb`.

## Determinant argument

The supplied proof's prefix extraction is valid. A current color class is a matching, so the largest possible exponent is twice its number of edges. Reaching this exponent forces both directed entries of every edge and therefore forces all corresponding permutation transpositions. Each contributes $-\sigma_{ab}\sigma_{ba}=-1$. Removing those transpositions leaves exactly the determinant on the residual principal support, and iteration gives the prefix sign.

For the final tail, uniqueness of its used edge colors on the induced support forces the exact chosen undirected edge support. Each doubled edge forces one transposition. Each odd cycle has precisely two orientations, with equal edge-sign product and positive permutation sign, giving twice that product. The replay established the stronger hypothesis of uniqueness on the entire residual graph. Selected-edge color distinctness alone would not suffice; that weaker condition was not used.

The supplied double-cover normalization proof is also valid: a maximum bipartite-double-cover matching decomposes into directed paths and cycles; an odd-length path could be improved and therefore cannot occur. Alternating doubled edges replace even-length paths and even cycles while preserving matching cardinality, and odd cycles remain. For these particular certificates, matching optimality also follows without invoking the normalization theorem: the tail supplies a matching of size $|R|-|I|$, where $I$ is the exactly verified residual isolated set, and no matching can use any isolated vertex on the left.

## Incoming map

For every $q>1$ and $N\geq2q$, choose disjoint coordinate $q$-sets $A,B$ and put

$$
C_0=e_A+e_B.
$$

Then $d_{C_0}:\Lambda^1V\to\Lambda^{q+1}V$ is injective. Indeed, if $x=\sum_jx_je_j$, then for each $j\notin A$, the coefficient of the support $A\cup\{j\}$ in $C_0\wedge x$ is $\pm x_j$. It cannot receive a contribution from the $e_B$ term, because the disjoint $q$-set $B$ cannot fit inside $A\cup\{j\}$ when $q>1$. Thus $C_0\wedge x=0$ forces every $x_j=0$ outside $A$. For $j\in A$, the coefficient of $B\cup\{j\}$ then forces $x_j=0$ as well. Hence $x=0$.

This applies to both reviewed parameters, and proves that the incoming map has rank $N$ on a nonempty Zariski-open set of the full coefficient space. Since $p=q+1$ in both certificates, this is exactly $r_{p-q}=r_1$.

Each certified determinant is a nonzero polynomial, so its nonvanishing locus is another nonempty Zariski-open set. The coefficient space $\Lambda^q\mathbb C^N$ is irreducible, and these opens therefore intersect. On the intersection, oddness of $q$ gives $d_C^2=0$ and consequently

$$
N+\operatorname{rank}A_C\leq\binom Np.
$$

The minor supplies the reverse inequality $\operatorname{rank}A_C\geq\binom Np-N$. Equality holds, and

$$
h_C^p=\binom Np-r_1(C)-\operatorname{rank}A_C=0.
$$

Top-wedge duality gives the opposite endpoint vanishing. The sparse form $C_0$ is only an incoming-rank witness; there is no claim that it itself realizes the large determinant. The nonempty-open intersection is the step that places both assertions at the same generic coefficient.

## Scope

These are rigorous generic endpoint results at two fixed dimensions. The endpoints $p=(N-q)/2$ and $N-p=(N+q)/2$ lie in the zero-index residue, which fixed-dimensional RC does not constrain. The certificates alone do not prove fixed-dimensional RC, do not establish central-window exactness at other degrees, and do not solve the all-$N$, all-odd-$q$ conjecture.

A consequence in a neighboring dimension requires its separate cohomology extension argument and the other necessary degree bounds at the starting dimension. In particular, extending the septic endpoint result to $N=24$ requires the accepted generic central-window input at $N=23$ or an independently established replacement. This review verifies the endpoint ingredient without assuming that additional input.
