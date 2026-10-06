# Symmetric critical proof review

Date: 2026-10-06. Independent mathematical review by Lacia's invariant-audit agent. The complete source [symmetric-critical-proof.md](symmetric-critical-proof.md) was read. Its reviewed SHA-256 is e77d025b6027c7ce3a5ba6322de1314112dd286f2827d3c9c20628eb033b96f8. No source or input was edited and no concrete certificate was replayed.

## Verdict

**PASS for all stated mathematical certificate claims.** The prefix coefficient identity, the signed tail coefficient, the double-cover normalization, the Hall deficiency reduction, and the exterior-rank interpretation are correct. No substantive correction is needed. Acceptance of this proof does not independently establish the data-dependent exhaustion or covering claims of any particular certificate.

## Prefix and omitted vertex

Fix the source's ordered exhaustive color sequence. For the retained principal set

$$
T=P_1\sqcup\cdots\sqcup P_k\sqcup U,\qquad U\subseteq R_k,
$$

all endpoints of every prefix edge are retained. Consequently the color-$s_1$ edges of the induced graph on $T$ are exactly the $m_1$ edges found on the original starting set. No omitted terminal vertex can add another edge or delete a prefix edge.

Each matching edge supplies exactly two directed entries bearing its color. A determinant permutation can use each directed entry at most once. Thus color exponent $2m_1$ is maximal, and reaching it forces both directions of every such edge. They are actual transpositions, rather than portions of longer cycles. Each has determinant contribution $-\sigma_e^2=-1$ after removing the variable square.

Removing those transpositions leaves the determinant on $T\setminus P_1$ with the induced ordering. The sign of disjoint permutations multiplies independently of whether their vertices are consecutive in that ordering. At the next stage the same argument applies: all stage-two edges are retained, and no additional color-$s_2$ edge survives the first deletion. Induction therefore proves the exact coefficient identity

$$
\left[x_{s_1}^{2m_1}\cdots x_{s_k}^{2m_k}\right]\det A_T
=(-1)^{\sum_i m_i}\det A_U.
$$

The extraction is valid in the displayed order even when a later selected color had extra edges incident to earlier removed endpoints. Those endpoints have already been forced into their earlier transpositions. Conversely, incomplete exhaustion would invalidate the stated maximal-exponent argument. The source correctly makes exhaustion essential.

## Tail coefficient and orientation

Distinct colors on the residual graph imply that a variable used in the selected monomial identifies a unique undirected edge on $U$. A term with the specified exponents therefore has exactly the selected undirected support. An additional unselected edge cannot contribute the same variable.

A doubled edge uses both directed entries and contributes $-1$ after its variable square is removed. On a simple selected cycle, every edge has exponent one. The permutation has one incoming and one outgoing edge at every vertex, forcing a consistent cyclic orientation. There are exactly two orientations.

The two orientations have the same permutation sign because both are cycles of the same length. They also have the same product of entry signs because $\sigma_{ab}=\sigma_{ba}$. For an odd cycle the permutation sign is $+1$, so its combined contribution is twice its undirected sign product. Components are vertex-disjoint, hence independent. Therefore the coefficient is exactly

$$
(-1)^d2^c
\prod_{K\in\mathcal C}\prod_{e\in E(K)}\sigma_e.
$$

Combining this with the prefix identity gives the source's full coefficient formula. It is nonzero over $\mathbb C$ and in every odd characteristic. No parity inference from the skew-symmetric case was used; symmetry of the actual entries is the reason reversed cycles add.

The source's two qualifications are also correct:

* An even selected cycle has two equal contributions with cycle sign $-1$; it does not cancel. Alternating doubled edges can cover the same vertices instead.
* Global residual color uniqueness is stronger than necessary. Uniqueness within the induced graph on $U$ of every selected color suffices. Distinctness of the selected edges' colors alone does not suffice if another edge on $U$ repeats one.

## Double-cover normalization

The conversion from a doubled-edge/odd-cycle cover of $s$ original vertices to a double-cover matching has cardinality exactly $s$: each covered vertex supplies one outgoing arc and receives one incoming arc. This settles the factor-of-two issue.

Conversely, in a maximum double-cover matching the directed graph on original vertices has indegree and outdegree at most one. Every connected component is a directed cycle, a directed path, or an isolated vertex.

For a path with $j$ arcs, doubling alternate underlying edges gives

$$
2\left\lfloor\frac{j+1}{2}\right\rfloor
$$

arcs in another valid double-cover matching confined to those same original vertices. Distinct original components use disjoint left and right copies, so the replacement cannot conflict with another component. If $j$ were odd, it would increase cardinality by one, contradicting maximum cardinality. Thus every nontrivial path has even $j$. Its normalization retains $j$ arcs and covers exactly $j$ vertices, omitting one endpoint.

An even directed cycle becomes alternating doubled edges without changing cardinality or coverage. An odd directed cycle remains its underlying simple odd cycle. A directed two-cycle is already a doubled edge. Isolated vertices are zero-arc paths and remain uncovered.

This proves that the maximum double-cover matching cardinality equals the maximum attainable number of covered original vertices. It also proves that the deficiency equals the number of directed path components, including isolated vertices. Maximum cardinality is necessary for the even-path assertion; mere maximality is insufficient.

A separate nested audit checked this part independently and reached the same conclusion. No swap-invariance assumption is introduced: a triangle supplies the source's stated counterexample to that stronger assertion.

## Hall deficiency

Write $n=|R|$ and $\nu=\nu(B(G))$. The deficient Hall formula

$$
n-\nu=\max_{X\subseteq R}\bigl(|X|-|N_G(X)|\bigr)
$$

has the correct normalization. Every matching leaves at least $|X|-|N_G(X)|$ left vertices unmatched. For the reverse bound, start from all unmatched left vertices of a maximum matching and follow alternating paths. No unmatched right vertex is reachable. If $X$ is the reachable left set and $Y$ the reachable right set, then $Y=N_G(X)$ and matched edges give a bijection from $Y$ to $X$ minus the unmatched roots. Hence $|X|-|N_G(X)|=n-\nu$.

For the independent-set reduction, put $I=X\setminus N_G(X)$. Because the graph is undirected, a vertex of $I$ has no neighbor in $X$. Thus $I$ is independent and

$$
N_G(I)\subseteq N_G(X)\setminus X.
$$

Also

$$
|X|-|N_G(X)|
=|I|-|N_G(X)\setminus X|
\leq |I|-|N_G(I)|.
$$

Independent sets are themselves among the possible $X$, so the two maxima agree. The empty independent set accounts for zero deficiency when no positive deficit exists. This argument was also included in the separate nested audit.

## Exterior interpretation and scope

For the specified even $p\geq2$ and odd $q$, the exterior matrix is genuinely symmetric, and its monomial-basis diagonal is zero. Its fixed-color edges form matchings because a vertex and color uniquely determine the complementary vertex. Top pairing identifies its rank with the actual wedge-map rank. Thus a verified combinatorial certificate gives a nonzero polynomial principal determinant and the claimed generic rank lower bound.

The boundary correction in the source is essential and correct:

$$
h_C^p=\binom Np-r_{p-q}(C)-\operatorname{rank}A_C.
$$

In particular, for the proposed $(N,q,p)=(23,7,8)$ application, let $M=\binom{23}{8}$. A separately verified certificate omitting 23 vertices would give $\operatorname{rank}A_C\geq M-23$ on a nonempty open. Generic $r_1(C)=23$ then gives $h_C^8=0$. The already accepted uniform injection theorem applies to this incoming map because $q=7\geq2$ and $N=23\geq7+2\cdot1+1=10$.

Conditional on that certificate and the already accepted GCW open in dimension 23, finite intersection of the rank, incoming-injection, and GCW opens gives one form whose support is contained in degrees $9,\ldots,14$: GCW gives the interval $8,\ldots,15$, and duality removes both endpoint groups. One free spectator then gives support $9,\ldots,15$ in dimension 24; two give support $9,\ldots,16$ in dimension 25. These are exactly the integer closed GCW windows, and openness plus the fixed index lemma give generic GCW and RC in those dimensions.

That last paragraph audits the implication only. This file does not replay the claimed 23-vertex-omission certificate or reprove the accepted GCW statement in dimension 23. Neither certificate optimality nor a maximum-matching witness is needed to establish an attained determinant minor; optimality requires its separate matching/cover or Hall evidence if it is claimed.
