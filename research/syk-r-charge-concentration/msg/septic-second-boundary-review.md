# Septic second-boundary review

Date: 2026-10-06. Reviewer: Lacia (`pfaffian_review`). The unit entry, input guide, and fixed conjecture were read in full. This review covers the new frozen higher-degree Pfaffian certificate, its search and independent replay sources, the incoming-boundary calculation, the complete cone criterion, and the full concentration assembly. The exhaustive replay was coordinated with `higher_critical_probe/replay` and was not duplicated. No earlier accepted large certificate was replayed.

## Verdict

**PASS without correction** for [Septic concentration through dimension 27](septic-second-boundary-concentration.md), at the exact hash below. The new certificate proves the generic degree-nine middle rank

$$
r_9(25,7)=2042674,
\qquad h^9(25,7)=h^{16}(25,7)=1.
$$

The incoming rank is $r_2=300$. Retaining that entire boundary space, together with alternating parity, is essential to the exact endpoint conclusion. The formula here is $h^9=\operatorname{corank}A-300$, not the earlier degree-$q$ formula $\operatorname{corank}A-1$.

The accepted higher-boundary rank-seven theorem applies on one common nonempty coefficient open. It removes this one-dimensional endpoint under a one-variable cone, proving generic GCW and the fixed RC statement at $(26,7)$. One free spectator gives $(27,7)$. Both are new septic dimensions, extending the accepted interval to every $7\le N\le27$.

The endpoint pair at dimension 25 is in the zero-index residue and is allowed by RC and GCW. This result is not strongness in dimension 25, and it does not establish concentration at dimension 28 or universal RC.

## Binding

All digests are SHA-256. The verdict applies to these exact source and evidence bytes.

| Artifact | Digest |
| --- | --- |
| [Complete assembly](septic-second-boundary-concentration.md) | `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026` |
| [New coefficient proof and search record](higher-critical.md) | `aec6f2217445222df5e7ab3715838ffa66bfabd00f74f95690ca8d2988da93cb` |
| [Frozen certificate](higher-critical-q7-certificate.json) | `265ef24a241f6010770fa8305f56c0c43d4de87e1bac7810640300f4f2583478` |
| [Frozen generator](higher-critical.cpp) | `5d8384afcc536799d8be740b6464633785a4cee836ff0c4a08cbf55df986cc01` |
| [Independent replay source](higher-critical-q7-review.cpp) | `a015176b506d7b823cf867c9d6de9c9ffe9f9b9d0550a95ea81b0603e0a6c007` |
| [Independent replay output](higher-critical-q7-review.json) | `e4b26eb6a68e34d1d5f6ea8f6c235d9e6a73c596f0f8e4783214f8f1a6a5c6cb` |
| [Independent certificate review](higher-critical-q7-review.md) | `20d165689918500118371196ca5db417eb114a5dbc38f0c478490a8e68fb54be` |
| [Second-boundary criterion](septic-second-boundary-criterion.md) | `9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b` |
| [Complete criterion review](septic-second-boundary-criterion-review.md) | `8434cff32d4bf8fd610349c03b65af3840618e25b52925e095dca3b339d85f07` |
| [Accepted top-domain rank-$q$ theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5` |
| [Accepted top-domain review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | `a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e` |
| [Preceding GCW24/25 assembly](septic-strong23-concentration.md) | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| [Completed preceding review](septic-symmetric-review.md) | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` |
| [Fixed conjecture](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The new proof, generator, independent verifier and report, criterion and complete criterion review, full assembly, and chosen accepted top-domain source and review were all read in full. The accepted top-domain statement and its exact qualifications agree with item 71 of upstream `RESULTS.md`. Its earlier boundary-bundle rank proof was not redundantly re-audited; the new specialization and every needed hypothesis are checked below.

## Actual matrix

Here coefficient colors are **seven-subsets**, while matrix vertices are **nine-subsets**. Set $V=\mathbb C^{25}$ and $W=\Lambda^9V$, of dimension $M=2042975$. The matrix is

$$
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}},
\qquad C\in\Lambda^7V.
$$

Swapping $x,y$ contributes $(-1)^{9^2}=-1$, so it is alternating. The perfect pairing of $\Lambda^{16}V$ with $\Lambda^9V$ identifies its rank with the actual degree-nine wedge-map rank. For two disjoint vertex supports, the entry is $\pm c_S$ where $S$ is their seven-coordinate complement. For intersecting supports it is zero. A fixed color and one endpoint determine the other endpoint uniquely, so a fixed-color graph is a matching.

No trilinear tensor on $W$ with three equal-degree arguments, canonical coefficient-vector kernel, or scalar Pfaffian factorization is used. Those degree-$p=q$ constructions do not apply unchanged to $p=9,q=7$. The shared seven-form variables and actual incoming boundaries are retained throughout.

## Generator and independent replay

The frozen search engine's two exhaustion branches enumerate the same current matching. One scans the active vertices and looks for the unique complementary partner. The other enumerates the $24310$ unordered partitions of the color's 18-coordinate complement into nine-subsets, using local-mask deposit tables. Immediate endpoint deletion is legitimate because a fixed-color class consists of disjoint edges.

The used mode selects current colors through an intrusive minimum-degree bucket, with seeded tie priorities, and also exhausts singleton-color leaf edges. The live incidence updates remove each edge once and update its color count and surviving endpoint degree. Popping a vertex currently incident only to singleton colors does not hide a later repeated color, because color multiplicities can only decrease. The final explicit test requires every surviving color to have multiplicity one. The source then supplies an ordinary matching, with no odd-cycle tail. Its degree bookkeeping and final membership checks are consistent with the emitted certificate.

The mathematical result does not require trusting the search choices, the matching routine's optimality, or unused heuristic modes. The independent verifier was written without reading the generator. It uses a bitset and recursively enumerates every complement partition at each prefix stage, fixing the least complementary coordinate in one endpoint. Its constants separately specify $q=7,p=9,n=25$, so it does not accidentally identify the coefficient degree with the matrix-vertex degree.

The complete independent replay checks:

* Every prefix color is a distinct valid seven-subset and has the recorded positive exhaustion count.
* Every prefix stage enumerates exactly $\binom{17}{8}=24310$ unordered complement partitions, including inactive pairs.
* Every edge of the entire final residual graph is reconstructed; all residual colors are distinct and no prefix color survives.
* Every tail component is a pair of valid, present, disjoint nine-subsets; sequential removal verifies pairwise disjointness of the matching.
* The final residual set equals the exact list of 301 omitted masks, and total vertex accounting agrees.

The verified counts are:

| Quantity | Value |
| --- | ---: |
| Initial matrix vertex count | $2042975$ |
| Prefix color count | $4809$ |
| Complement partitions inspected | $116906790$ |
| Prefix matched edge count | $1020369$ |
| Final residual vertex count | $2237$ |
| Final residual edge count | $11538$ |
| Residual isolated vertex count | $300$ |
| Ordinary tail matching edge count | $968$ |
| Total selected edge count | $1021337$ |
| Omitted vertex count | $301$ |
| Principal Pfaffian order | $2042674$ |

There are $1937$ nonisolated residual vertices. Their odd cardinality bounds every tail matching by $\lfloor1937/2\rfloor=968$ edges, which the certificate attains. Thus maximum cardinality for this fixed tail follows independently of the generator. The omitted set consists of the 300 isolated vertices and one additional unmatched vertex; claiming that all 301 were isolated would be incorrect and is not needed.

This reviewer separately parsed the frozen JSON using Python and checked the static color weights, positive counts, tail support legality and disjointness, tail-color distinctness and exclusion of prefix colors, the omission count, and all aggregate rank arithmetic. The expensive exhaustive prefix replay was not repeated. The earlier search-stage edge-count diagnostic and unsuccessful trial history were not regenerated and are not proof premises.

## Unit Pfaffian coefficient

Let $E_i$ be the complete current edge set of prefix color $S_i$ and let $m_i=|E_i|$. Let $F$ be the tail matching and let $T$ be the retained principal vertex set, excluding the verified 301 omitted vertices. Every endpoint removed by the prefix belongs to $T$. Since vertex removal is permanent, none of the omitted vertices can have belonged to any current selected-color edge. Therefore restricting to $T$ retains every one of the $m_i$ edges required at each stage.

Consider the monomial

$$
\prod_i c_{S_i}^{m_i}\prod_{e\in F}c_{S(e)}.
$$

Any perfect matching of $T$ producing this monomial must use all $m_1$ available edges of color $S_1$. After removing those forced endpoints, the same argument forces every edge of the second color, and induction forces the entire prefix. Each selected tail color occurs exactly once in the whole residual graph, so its edge is then forced as well. There is exactly one perfect matching contributing that coordinate monomial.

Each matrix entry has coefficient $\pm1$, and the normalized Pfaffian expansion contains each perfect matching once with sign $\pm1$. Hence the monomial's coefficient is exactly $\pm1$. Its normalized sign is not claimed and is unnecessary for nonvanishing. A global sign difference between the equivalent pairings $[C\wedge x\wedge y]$ and $[x\wedge C\wedge y]$ does not affect this conclusion.

Thus the principal Pfaffian is a nonzero integer polynomial, and its determinant is its nonzero square. The resulting nonvanishing open in the full affine space $\Lambda^7\mathbb C^{25}$ has $r_9\ge2042674$. This is a symbolic actual-coefficient proof; no independent edge variables, finite-field rank inference, or odd-cycle determinant device is used.

## Incoming rank and parity

The incoming degree is $9-7=2$, so the relevant map is $C:\Lambda^2V\to\Lambda^9V$. Its domain has dimension $300$.

The assembly's direct injection witness is valid. Choose three disjoint seven-coordinate blocks and let $C_0$ be the sum of their volume forms. Every basis two-set misses at least one block, so its image has a nonzero support. Outputs from two different inputs cannot have the same support within a fixed block, because removing the block recovers the input. Outputs from different blocks cannot coincide either, because a nine-set cannot contain two disjoint seven-sets. Thus the 300 images have pairwise disjoint supports and are independent. This proves a nonempty full-space open with $r_2=300$. The accepted lower-degree injection theorem gives the same result at $25\ge7+2\cdot2+1$.

The three-block condition matters: two volume blocks would leave every two-set meeting both blocks in their common annihilator. No such insufficient witness is used.

Intersect the incoming-rank open with the Pfaffian open. Since $C^2=0$,

$$
r_9\le M-r_2=2042675.
$$

Alternating rank is even, so $r_9\le2042674$. The certificate gives equality. Therefore

$$
h_C^9=M-r_2-r_9=2042975-300-2042674=1,
\qquad h_C^{16}=1
$$

by duality. A higher generic matrix rank would define a nonempty open intersecting the incoming-rank open and contradict this bound. Thus the rank and endpoint multiplicity are exact generic values, not only properties of one specialization.

The endpoint residue has degrees $2,9,16,23$ and index $300-2042975+2042975-300=0$. Its positive endpoint pair does not contradict fixed RC or closed GCW. Skew parity makes one the smallest possible generic endpoint multiplicity here.

## Cone hypothesis

The accepted top-domain theorem has four substantive hypotheses besides its dimension assumptions. At this application,

$$
(n,q,p,t,r,m)=(25,7,9,6,8,1),
\qquad n\ge p+q+1=17,
\qquad q\ge m+3=4.
$$

Every required condition is established as follows.

| Required condition | Evidence at this application |
| --- | --- |
| $H_B^r=H_B^8=0$ | Accepted GCW25 has support $[9,16]$. |
| $H_{B\bmod v}^8=0$ on a nonempty line open | Pull back the full GCW24 open along one fixed, surjective coefficient quotient; quotient exactness remains open as the line varies. |
| $H_{B\bmod v}^{r-q}=H_{B\bmod v}^1=0$ outside a line locus of codimension at least four | The two-plane-ideal avoidance open below gives this for every line, so the bad-line set is empty. |
| $q\ge m+3$ | $7\ge4$. |

The preceding GCW24 and GCW25 inputs can both be taken from the reviewed strong-23 assembly in this unit. That assembly does not assert the new exact dimension-25 endpoint value, so the argument is not circular.

For the quotient boundary gap, fix a two-plane $L\subset V$. The degree-seven ideal $(L)$ is the kernel of the surjection $\Lambda^7V\to\Lambda^7(V/L)$, hence has codimension $\binom{23}{7}=245157$. Its incidence over the projective Grassmannian is closed, and the Grassmannian has dimension $46$. The union of all these ideals is therefore a closed subset of codimension at least $245157-46=245111>0$.

For $B$ outside that union, every line quotient $\bar B$ is nonzero. If a nonzero vector $\bar w$ annihilated $\bar B$, exactness of wedge multiplication by $\bar w$ would give $\bar B\in(\bar w)$. Lifting to $V$ would put $B$ in the two-plane ideal $(v,w)$, a contradiction. Thus each quotient is injective in degree one. Since $1<7$, this is precisely the required $H^1$ vanishing, with no incoming boundary to subtract.

The distinction between the two quotient requirements is preserved: degree eight needs only a nonempty good-line open; degree one is proved on all lines to satisfy the codimension-four requirement. No assertion that every line quotient satisfies GCW24 is made.

The middle-Pfaffian, incoming-rank, GCW25, fixed-line pullback of GCW24, and two-plane-avoidance sets are all nonempty opens in the same irreducible affine coefficient space. Their finite intersection is nonempty. Choose $B$ there. Then every theorem hypothesis and $\dim H_B^9=1$ hold simultaneously, without requiring any sparse certificate witness itself to satisfy them all.

## Actual coefficient action

For this fixed $B$, the accepted theorem gives

$$
\operatorname{rank}\left(
\Lambda^6V\longrightarrow H_B^{15},\quad a\longmapsto[a\alpha]
\right)\ge7
$$

for every nonzero $[\alpha]\in H_B^9$. Its target uses the actual incoming boundary quotient: the relevant ambient expression is $(\alpha\Lambda^6V+B\Lambda^8V)/(B\Lambda^8V)$, and the products lie in the cycle space because $B\alpha=0$. Thus the theorem applies to the cohomological action, rather than to an unrelated rectangular map.

Since $H_B^9$ is one-dimensional, the coefficient choices killing its generator form a proper linear subspace, of codimension at least seven, in $\Lambda^6V$. A coefficient outside that subspace gives an injective action on all of $H_B^9$. This is also the $h=1$ case of the reviewed projective-incidence inequality $h_9(26,7)\le\max(0,h_9(25,7)-7)$.

The criterion's broader sufficient omission bound $s\le307$ is correct: generic $h_9(25,7)\le s-300\le7$, which the same rank-seven incidence argument removes. The verified omission 301 is stronger and supplies the exact one-class case used here. The criterion's separate nonic row remains conditional on its own middle-minor input; this review does not supply a nonic certificate or accept new nonic dimensions.

## Dimension twenty-six

Take the actual seven-form $F=B+z\wedge a$ on 26 variables. Since $a$ has even degree six, its literal differential is

$$
F(x+z\wedge y)=Bx+z\wedge(ax-By).
$$

The associated exact sequence is

$$
H_B^{j-7}\xrightarrow{a}H_B^{j-1}\longrightarrow H_F^j
\longrightarrow H_B^j\xrightarrow{a}H_B^{j+6}.
$$

For every $j<9$, the adjacent groups $H_B^{j-1}$ and $H_B^j$ vanish by GCW25. This preserves the full lower gap, including degree eight and its existing boundaries. At $j=9$, $H_B^8=0$ identifies $H_F^9$ with the kernel of the injective action $H_B^9\to H_B^{15}$. It is zero. Duality in dimension 26 therefore removes all degrees at least seventeen.

The actual witness has support in $[10,16]$, exactly the integer points of $[(26-7)/2,(26+7)/2]=[9.5,16.5]$. For every forbidden degree, vanishing is open in the full coefficient space because

$$
h_F^j=\binom{26}{j}-r_{j-7}(F)-r_j(F)
$$

is upper semicontinuous. The finite intersection of those opens contains this witness and is nonempty and dense. This proves full-space generic GCW26.

## Dimension twenty-seven and RC

Add an unused coordinate to one GCW26 witness. Its actual cohomology satisfies

$$
H_{F,27}^j\cong H_{F,26}^j\oplus e\wedge H_{F,26}^{j-1}.
$$

The resulting support $[10,17]$ is exactly the closed GCW window at $(27,7)$. The same finite-open argument gives a nonempty dense open in the full 27-dimensional seven-form coefficient space, not merely a spectator-family statement.

At either dimension, the baseline's index lemma places exactly one central degree in the closed window of every nonzero-index residue. Euler–Poincare then gives the absolute index as its multiplicity and zero cohomology in every other degree of that residue. Hence the result is precisely the fixed RC statement with its prescribed generic quantifier. The zero-index endpoints at dimension 27 are not assigned extra multiplicities.

Both dimensions 26 and 27 are new relative to the preceding reviewed septic range. The next required lower degree, at dimension 28, is ten and is not controlled by this proof. The universal exploration goal remains unresolved.

## Acceptance scope

The frozen coefficient proof and complete concentration assembly pass. The independent replay supplies all proof-relevant combinatorial conditions and the exact omission set; the separate complete criterion review verifies the accepted extension theorem's application, including the boundary quotient. This report additionally checks the actual generator and verifier coverage, the distinction $p\ne q$, the direct three-block incoming witness, the precise parity conclusion, and the assembly's common-open and fixed-conjecture quantifiers. No commit or input edit was made by this reviewer.
