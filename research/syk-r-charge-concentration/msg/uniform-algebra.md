# Uniform algebra route

The full all-dimensional RC/GCW problem remains open in this route. The useful output is a polynomial-coefficient obstruction: low coefficient-degree universal cycles cannot represent a hypothetical first degree-q defect. The combined proof is recorded in [Polynomial universal cycle](../work/polynomial-universal-cycle.md). The subsequently derived [Veronese bridge](../work/veronese-bridge.md) identifies a stronger previously known matching-complex vanishing range that subsumes these low-degree exclusions; that bridge is undergoing independent review. The elementary proofs and exact computation below remain consistency checks, without a literature-novelty claim. The exploration records the independent input and avoids conflating failed special forms with generic counterexamples.

## Scope

The route read `ENTRY.md`, `input/README.md`, and the entire fixed conjecture before examining the upstream proof inventory. Its initial question was whether an explicit exterior-algebra construction propagates GCW uniformly in odd q and dimension N. Only after deriving the elementary cone obstruction did it inspect the upstream result list for overlap.

## Pair extension

Let C be an odd q-form on V, let B be a (q−2)-form, and put C' = C + efB on V ⊕ ⟨e,f⟩. Multiplication by B induces maps

\[
b_p:H_C^p\longrightarrow H_C^{p+q-2}.
\]

The two single-auxiliary summands eE and fE retain the old differential, while E ⊕ efE is the cone of b. Hence

\[
h_{C'}^p=2h_C^{p-1}+\dim\ker b_p+\dim\operatorname{coker}b_{p-q}.
\]

If C already has its closed central window, the enlarged form has its own closed central window exactly when b is injective on the old lowest supported degree \(\ell=\lceil(N-q)/2\rceil\); the opposite endpoint condition is its top-wedge dual. This restricted criterion is not a uniform existence argument. The upstream `RESULTS.md` item 3 already treats the more general extension C + eA + fD + efB, retains its secondary operation, and proves an obstruction to the restricted cubic 6-to-8 step. The independent cone derivation therefore supplies agreement with the accepted reduction rather than a new concentration theorem.

Simple symplectic factorizations cannot close the induction. If C = D ∧ ω with D of odd degree q−2, the choice B = D preserves the nonzero class D in degree q−2 after extension. It falls strictly below the window once the enlarged dimension exceeds 3q−4. Likewise C = v ∧ ω^((q−1)/2) retains its degree-one class v, failing the window for N > q+2. These are failures of the factorized family only.

## Universal support lemma

Write

\[
R=\mathbb C[c_I:|I|=q],\qquad \mathcal C=\sum_{|I|=q}c_Ie_I.
\]

Let T ∈ R_d ⊗ Λ^p V be homogeneous of coefficient degree d and satisfy \(\mathcal C\wedge T=0\). Assume

\[
N\ge p+q+d.
\]

For every coefficient monomial M = \(\prod_{a=1}^d c_{I_a}\), every exterior basis component e_J of its coefficient T_M must contain at least one entire q-set I_a.

To prove this, suppose no I_a lies in J. Choose i_a ∈ I_a \ J for each a. There is a q-set L disjoint from J and all chosen i_a, since at most p+d indices are excluded. The coefficient of c_L M e_(J∪L) in \(\mathcal C\wedge T\) then has exactly one possible contribution, namely the e_L multiple of the e_J component of T_M. Every e_(I_a) contribution contains i_a outside J ∪ L, and L differs from every I_a. The isolated coefficient must vanish. Repeated coefficient factors introduce no multiplicity or extra contribution.

Two immediate consequences are useful.

* For p < q there is no nonzero universal cycle in coefficient degree d ≤ N−p−q.
* For p = q every such cycle has a diagonal expression \(T=\sum_I c_I f_I(c)e_I\), with \(\deg f_I=d-1\).

The second consequence reduces exactness to a graph statement. For each coefficient monomial M of degree d−1, the coefficient f_I[M] equals f_J[M] along every disjoint-pair edge I—J, except possibly when I ∪ J is also the union of two disjoint q-sets whose coefficient variables divide M. There are at most \(\binom{d-1}{2}\) exceptional neighbors at each vertex of the Kneser graph.

The root supplied an elementary robust-connectivity argument. Two Johnson-adjacent q-sets have \(\binom{N-q-1}{q}\) common Kneser neighbors. At most \(2\binom{d-1}{2}\) of those two-edge paths are deleted. Under N ≥ 2q+d and q ≥ 3,

\[
\binom{N-q-1}{q}> (d-1)(d-2),
\]

so every Johnson edge is still replaced by a surviving two-edge Kneser path. The Johnson graph is connected, and therefore every f_I[M] is independent of I. Consequently

\[
T=f(c)\mathcal C
\qquad\text{whenever }1\le d\le N-2q.
\]

Thus a hypothetical generic degree-q defect at the first dimension N=3q+1 has no polynomial representative of coefficient degree at most q+1. This does not exclude representatives of larger coefficient degree: a rational kernel vector can require a high-degree common denominator, and no adequate upper bound has been proved.

The graph formulation and final combined proof were developed jointly with the `generic_obstruction` route and the root. A fresh independent review is still needed before this is promoted to an accepted theorem.

## General degree obstruction

For p > q, the support lemma remains valid, but it no longer diagonalizes T. An exterior p-set J may contain several input q-sets, so division into expressions e_I ∧ β has nonunique overlapping representatives. Graph consistency of scalar coefficients therefore becomes a compatibility problem among exterior (p−q)-form coefficients. A later [direct quadratic proof](../work/quadratic-universal-cycle.md) resolves this gluing when q ≤ p < 2q and N ≥ p+q+2: single-support coefficients are glued by a union of connected Kneser graphs, after which all double-supported remainders vanish. It was submitted for uninvolved review.

An independently checked [finite multigrading computation](quadratic-check.md) proves coefficient-degree-two exactness for every p ≥ 0 when q=3 and N=p+5. There are only fifteen stabilized weight types after removing positive-weight coordinates. Each exact modular rank pair was computed once; in the largest strand the middle dimension 4620 equals the incoming rank 164 plus outgoing rank 4456. The stronger Veronese/Raicu range subsequently supplied by the parallel route subsumes this conclusion, so no further low-degree computation is planned.

A possible organizing device is the weight grading deg(c_I) = −1_I and deg(e_i) = +1_i. The universal differential preserves each weight. Its zero-weight strand at exterior degree p=dq is the augmented simplicial cochain complex of the q-uniform matching complex, after orienting a matching by the order of its odd q-blocks. General weights impose vertex capacities and lower occupancy thresholds; they are not ordinary matching complexes, and ordinary matching-complex connectivity cannot simply be imported for them. This is a formulation to investigate, not an established vanishing theorem.
