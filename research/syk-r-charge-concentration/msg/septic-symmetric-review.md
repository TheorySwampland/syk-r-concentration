# Septic symmetric review

Date: 2026-10-06. Reviewer: Lacia (`pfaffian_review`). The unit entry, input guide, and fixed conjecture were read in full. This is a complete review of the new symmetric determinant proof, search algorithm, frozen quintic and septic certificates, and the frozen strong-septic assembly. Exhaustive replay was coordinated with the independent `symmetric_certificate_review` agent; it was not redundantly repeated. A separate mathematical proof review was delegated to `invariant_audit`.

## Verdict

**PASS for the full stated result.** Both certificates give nonzero principal determinants with exact monomial coefficient $+2$ in the stated exterior orientation. Their generic middle ranks are

$$
r_6(17,5)=12359,
\qquad r_8(23,7)=490291.
$$

The mandatory incoming ranks are respectively $17$ and $23$, not zero. After retaining these boundaries, the certificates give $h^6=h^{11}=0$ for the quintic benchmark and $h^8=h^{15}=0$ for the septic target.

Intersecting the septic endpoint open with the **already accepted closed GCW open at $N=23$** proves strong support $9\le p\le14$. One and two free spectator coordinates then prove generic GCW and the exact fixed RC statement at $N=24$ and $N=25$. The newly covered septic dimension is $24$; dimension $25$ was previously accepted by another construction. The accepted septic range is consequently every $7\le N\le25$.

The strong profile stated in [the assembly](septic-strong23-concentration.md) is correct:

$$
P_{23,7}(t)=571781(t^9+t^{14})
+1041348(t^{10}+t^{13})
+1309574(t^{11}+t^{12}).
$$

No correction is required to the frozen mathematical proof or assembly. Neither the new certificate nor the spectator argument proves concentration at $N=26$ or universal RC.

## Binding

All digests are SHA-256. The verdict applies to these exact bytes.

| Artifact | Digest |
| --- | --- |
| [Strong-septic assembly](septic-strong23-concentration.md) | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| [Symmetric determinant proof](symmetric-critical-proof.md) | `e77d025b6027c7ce3a5ba6322de1314112dd286f2827d3c9c20628eb033b96f8` |
| [Search source](symmetric-critical.cpp) | `d277d0fa3f9b59bb022132e0f013026d3375271b11508f6ec95d3172c552d4ab` |
| [Quintic certificate](symmetric-critical-q5-certificate.json) | `f97470314c1152c33f30b85fccff0c64516d441ec61e0ddcbcd2ef50b8a33508` |
| [Septic certificate](symmetric-critical-q7-certificate.json) | `71a61e42a1baa0c941116a4aab67d10d7111552ca5066ddfa5a8cebd1195f8fb` |
| [Independent C++ verifier](symmetric-critical-review.cpp) | `9423318dcd461e40061dd93df1da55d2ea90dead7a8e92bab3ac843f8d802e53` |
| [Independent Python driver](symmetric-critical-review.py) | `2a4faa1d90e5c5d21e91d0d83588d49ea1d284addcc4dec1e831d09e6ba5e7a8` |
| [Independent replay output](symmetric-critical-review.json) | `1bb64d7140575f4cfaf7357e44cc7e070b171348370ac9de41d34def5b8e8d0c` |
| [Independent certificate review](symmetric-critical-review.md) | `4638757571ad5c74704b75ab118b6bef7b7fd4785fec2c759b1c9a4e2f3d1873` |
| [Independent proof review](symmetric-critical-proof-review.md) | `e0b676e0f25aef41d95ca02cab79365575adb5f5ff16e8350fcef7fa1f0c7082` |
| [Accepted septic GCW23 source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure.md) | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| [Accepted scaling review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure-scaling-fresh-review.md) | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| [Accepted intersection review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-intersection-fresh-review.md) | `eb94e68d29f0cc1fe82dba66e8afcc9f4772c1c3f8452afb554cb933530c13d0` |
| [Fixed conjecture](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The accepted GCW23 source was read in full. Its precise full-space conclusion and review bindings agree with item 147 of upstream `RESULTS.md`. This imports only support in $[8,15]$ and does not assume vanishing of either endpoint. Its earlier analytic rank proof was not rerun. The independent replay source, driver, output, and report were read in full before accepting their coverage.

## Matrix and determinant

For odd $q$, positive even $p$, and $N=q+2p$, define

$$
A_C(x,y)=[C\wedge x\wedge y]_{e_1\wedge\cdots\wedge e_N},
\qquad x,y\in\Lambda^p\mathbb C^N.
$$

The sign from swapping the two arguments is $(-1)^{p^2}=+1$. Hence the matrix is genuinely symmetric. In the increasing-support monomial basis it has zero diagonal because each positive-degree monomial repeats its coordinates when wedged with itself. For disjoint supports $a,b$, its entry is $\sigma_{ab}c_S$, where $S=[N]\setminus(a\cup b)$ and $\sigma_{ab}=\sigma_{ba}=\pm1$; otherwise it is zero. There is no factorial normalization in these entries. The top pairing identifies its rank with the actual degree-$p$ wedge-map rank.

For a fixed color $S$, an endpoint determines its unique possible opposite endpoint. Thus each color class is a matching. Suppose an exhaustive stage has $m$ available edges of one color. On the retained principal vertex set, the greatest possible exponent of this color in a determinant permutation term is $2m$. Reaching that exponent requires both directed entries of every edge, so all $m$ transpositions are forced. Each contributes $-\sigma_{ab}\sigma_{ba}=-1$. Removing their rows and columns gives the exact coefficient-extraction identity in the supplied proof.

The final omitted vertices do not invalidate this argument. Every prefix edge's endpoints belong to the retained principal set. The independent replay checks that the declared omitted vertices survive the whole prefix. Therefore no available edge of a selected color has been lost by restricting to the final principal set. After earlier transpositions have been removed, the same observation applies at the next stage. Extra edges of later colors touching earlier deleted vertices no longer contribute. This proves the full iterated prefix extraction, not merely a heuristic leading-term selection.

In the residual tail, uniqueness of every edge color on the **entire residual graph** makes the prescribed monomial identify the exact selected undirected edge set, even if selected cycles have unselected chords. Each doubled edge forces a transposition. A simple cycle whose edge variables each have exponent one permits exactly two consistent directed orientations. They have equal entry-sign product because the matrix is symmetric. An odd cycle also has positive permutation sign in both orientations. Thus its two terms add rather than cancel.

For prefix edge total $m$, tail doubled-edge count $d$, and odd-cycle set $\mathcal C$, the coefficient is precisely

$$
(-1)^{m+d}2^{|\mathcal C|}
\prod_{K\in\mathcal C}\prod_{e\in E(K)}\sigma_e.
$$

The proof does not replace repeated physical coefficients by independent edge variables. It is a determinant proof over $\mathbb Z$, and the resulting nonzero polynomial over $\mathbb C$ supplies the generic rank bound. The alternating/Pfaffian odd-cycle cancellation mechanism is inapplicable here.

## Graph normalization

The abstract double-cover statement in the proof is correct. A union of doubled edges and odd cycles covering $s$ original vertices gives a bipartite-double-cover matching with exactly $s$ edges. Conversely, matched arcs have indegree and outdegree at most one and decompose into vertex-disjoint directed paths and cycles. A path with an odd number $j$ of arcs could be replaced by doubled alternate edges with $j+1$ arcs; it therefore cannot occur in a maximum matching. Every even-length path can be normalized while retaining its $j$ arcs and covering $j$ vertices. Even cycles become doubled alternate edges, and odd cycles are retained. Hence the maximum matching cardinality equals the maximum number of covered original vertices.

This argument does not assume invariance under swapping the left and right copies. It requires maximum cardinality, rather than mere maximality. The source's deficient Hall formula and its reduction to independent sets are also correct: for $I=X\setminus N(X)$, one has $I$ independent, $N(I)\subseteq N(X)\setminus X$, and $|X|-|N(X)|\le|I|-|N(I)|$.

For the two concrete certificates, no matching-library optimality premise is needed. The independent replay proves that the tail covers every nonisolated vertex and that the exact omitted set is the isolated set. No double-cover matching can use those isolated left vertices, so the displayed cover already meets an exact upper bound.

## Search and replay

The search source's two exhaustion branches are sound. Scanning active vertices uses the uniquely determined complementary neighbor; deletions cannot create a new available edge. Its alternate branch enumerates one endpoint from every complementary pair by excluding the greatest complementary coordinate and uses deposit tables to recover the actual coordinate mask. Fixed-color edges are disjoint, so the in-place deletion is equivalent to simultaneous removal.

The explicit residual graph and incident-edge updates preserve exact live color counts. In the minimum-degree mode, discarding a surviving vertex currently incident only to singleton colors is safe: color multiplicities can only decrease, so that vertex cannot later acquire a repeated incident color. Removing a chosen color removes all of its current edges, and the final explicit check requires every surviving group to have size one.

The double-cover augmenting-path code maintains a matching and increases its cardinality on each successful augmentation. Its breadth-first reachability detects the presence of an augmenting path; termination therefore gives a maximum matching. The component extraction handles paired opposite arcs as doubled edges, replaces paths and even cycles by doubled alternate edges, and retains odd cycles. Its coverage check is consistent with the abstract normalization. More importantly, the retained components are independently validated, so correctness of the new rank result does not rely on these search details.

The independent verifier was written without reading or copying the generator. It enumerates all complementary $p$-subsets at every stage, keeps immutable coordinate masks, gathers the complete current color class, and only then removes its endpoints. It checks all color sizes, distinctness, positive exact exhaustion counts, and absence of duplicated endpoints. After the prefix it verifies the full residual graph, including unselected edges, all tail component edges and closing edges, component disjointness, oddness, exact omissions, and absence of reused prefix colors. The C++ source and Python conversion driver cover all mathematical fields; omitted search-runtime and seed fields are provenance only.

The complete independent result is:

| Quantity | Quintic benchmark | Septic target |
| --- | ---: | ---: |
| $(N,q,p)$ | $(17,5,6)$ | $(23,7,8)$ |
| Matrix dimension | $12376$ | $490314$ |
| Prefix color count | $189$ | $2371$ |
| Exhausted prefix edge count | $6127$ | $244726$ |
| Residual vertex count | $122$ | $862$ |
| Residual edge count, all colors distinct | $260$ | $5183$ |
| Tail doubled-edge count | $44$ | $389$ |
| Unique odd-cycle length | $17$ | $61$ |
| Tail covered vertex count | $105$ | $839$ |
| Omitted/isolated vertex count | $17$ | $23$ |
| Principal minor size | $12359$ | $490291$ |
| Exact determinant monomial coefficient | $+2$ | $+2$ |

This reviewer independently parsed both JSON records and checked all tail support masks, pairwise endpoint disjointness, closed-cycle edges, color validity, selected-color distinctness, exclusion of prefix colors, and the sign from direct inversions in the concatenated coordinate word $(S,a,b)$. The odd-cycle edge-sign product is $-1$ in each case. Consequently

$$
(-1)^{6127+44}\,2(-1)=+2,
\qquad
(-1)^{244726+389}\,2(-1)=+2,
$$

in agreement with the separate exhaustive verifier. This static sign computation did not repeat its exhaustive prefix replay.

Both omission sets also equal the explicit isolated families generated by the first two disjoint colors $A,B$:

$$
\{A\cup\{v\}:v\notin A\}
\ \sqcup\
\{B\cup\{a\}:a\in A\}.
$$

Their cardinality is $(N-q)+q=N$. The proof that the first two exhaustions isolate these vertices is correct: the first removes every $p$-subset disjoint from $A$; for a neighbor of $B\cup\{a\}$ surviving the first step, its color-$B$ partner also intersects $A$ and survives until the second step. That step removes the neighbor. This observation explains the omission but is not a substitute for the independently verified determinant.

## Incoming boundary

At both parameters $p=q+1$, the incoming map is exactly $d_C:\Lambda^1V\to\Lambda^{q+1}V$. Choose disjoint $q$-sets $A,B$ and take $C_0=e_A+e_B$. In the image of a coordinate vector outside $A$, the support $A\cup\{v\}$ detects its coefficient uniquely: the disjoint set $B$ cannot fit inside that $(q+1)$-set for $q>1$. The supports $B\cup\{v\}$ similarly detect the remaining coordinates in $A$. Thus this map is injective and has rank $N$ at one actual form.

It follows that $r_1(C)=N$ on a nonempty open. The certified determinant gives another nonempty open with $r_p(C)\ge\binom Np-N$. They intersect in the irreducible full coefficient space. Since $q$ is odd, $C^2=0$, so on the intersection

$$
r_1(C)+r_p(C)\le\binom Np.
$$

The two inequalities force equality and give

$$
h_C^p=\binom Np-r_1(C)-r_p(C)=0.
$$

In particular, the septic matrix rank is the odd integer $490291$. Symmetric matrices permit odd rank, so there is no skew-parity obstruction. The lower kernel is the full 23-dimensional incoming image, not just the scalar boundary line that occurs at degree $q$. Duality gives $h_C^{15}=0$ and, equivalently, the complementary boundary rank is $r_{15}=r_1=23$.

The sparse incoming-rank witness is used solely to establish its open set. No assertion is made that it realizes the large determinant simultaneously.

## Strong septic assembly

The imported accepted theorem supplies a nonempty open $U_{\mathrm{old}}\subset\Lambda^7\mathbb C^{23}$ with support contained in $[8,15]$. It controls every degree below eight and its dual, including degree seven **with its existing boundary line retained**; it does not assert injectivity of multiplication in degree seven. Its acceptance is recorded in item 147 and is bound to the source and two reviews listed above.

Intersect $U_{\mathrm{old}}$ with the determinant and incoming-rank opens. Their intersection is nonempty. On it, the new argument kills degrees eight and fifteen, and the old theorem kills every degree outside $[8,15]$. Hence all cohomology is supported in $[9,14]$, proving an actual strong 23-dimensional witness and a full coefficient-space generic strong open.

The six remaining degrees occupy distinct nonzero-index residues. An independent exact binomial-index calculation gives

$$
(h^9,h^{10},h^{11},h^{12},h^{13},h^{14})
=(571781,1041348,1309574,1309574,1041348,571781).
$$

This verifies the stated profile. The zero-index residue has endpoints eight and fifteen, both now zero. The profile uses no additional generic-rank hypothesis.

## Spectator consequence

Choose one strong $C$ in the common open. Adding one unused generator $e$ gives the literal exterior-complex decomposition

$$
H_{C,24}^j\cong H_{C,23}^j\oplus e\wedge H_{C,23}^{j-1}.
$$

Its support lies in $[9,15]$, precisely the integer points of the required closed GCW interval $[8.5,15.5]$. Adding two unused generators gives the old cohomology tensored with their exterior algebra, so support lies in $[9,16]$, precisely the required closed interval at $(N,q)=(25,7)$.

These are actual witnesses lying in spectator subspaces. For each forbidden degree, cohomology vanishing is open in the **full** coefficient space because $h_C^j=\binom Nj-r_{j-7}(C)-r_j(C)$ is upper semicontinuous. The finite intersections of those opens contain the corresponding witnesses and are therefore nonempty and dense. Thus the construction proves generic GCW, not merely a statement confined to the spectator family.

The fixed baseline's index lemma and Euler characteristic then give exactly RC in every nonzero-index residue at both dimensions. At $N=25$, the endpoints nine and sixteen belong to the zero-index residue; no generic endpoint multiplicity there is being inferred from the spectator witness. The separate previously accepted $N=25$ construction is unnecessary to this proof.

At $N=26$, degree nine becomes a new required vanishing. The present strong-23 result and repeated spectators alone do not establish it. The complete all-$N$, all-odd-$q$ goal therefore remains open.

## Scope of acceptance

The [independent proof review](symmetric-critical-proof-review.md) accepts the complete abstract coefficient and matching argument. The [independent certificate review](symmetric-critical-review.md) establishes all data-dependent conditions and signed coefficients without reading the generator. This report checks both sources, the new assembly, its exact incoming boundaries and generic intersections, the imported GCW23 scope, and the resulting fixed-conjecture quantifiers. Failed search history and elapsed-time claims were not regenerated and are not premises of any accepted mathematical conclusion.
