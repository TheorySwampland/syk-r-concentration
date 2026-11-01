# The full rank-three shadow floor

Date: 2026-11-01. Status: a complete integration of the cited uniform actual-net theorems, pending independent review. Every nonzero generic raw second-compound source of coefficient rank three has quadratic body shadow at least eight. Its full scalar projection vanishes. This is not a theorem about all higher coefficient ranks, eta cohomology, or RC.

## One full source and one net

Fix odd $q=2h+1\ge9$, put $r=h+1$, and use the actual exterior body $Z=E_{2r}\otimes H_2$. Let $\dim U=q$ and let $\Omega$ range over the irreducible affine space of three alternating matrices on $U$. Retain

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z.
$$

For a source tensor $a$, let $\mathcal S(a)$ be its full body coefficient span and put

$$
t(a)=\dim\mathcal S(a),\qquad
\sigma(a)=\dim S_2\mathcal S(a),
$$

where $S_2$ is the six-dimensional quadratic space in the three actual body two-forms. Both quantities refer to the full tensor, before any channel projection.

## The three complete projection statements

The source has even exterior degree, so its body decomposition has exactly the scalar label $b=0$, the label $b=2$, and the higher even labels $b\ge4$. All physical depths and complete symplectic multiplicity spaces are retained.

* The [scalar rank-three theorem](scalar-three-chain.md), using [the other scalar raising types](scalar-raising-type.md), gives a nonempty actual-net open on which every raw source with $t(a)\le3$ has zero scalar projection. It imposes no shadow bound. Its proof includes every coefficient-rank degeneration. The smallest scalar depths use their separately established complete generic injections.
* The [label-two small-shadow theorem](label-two-small-shadow-closure.md) gives a nonempty actual-net open on which every raw source with $t(a)\le3$ and $\sigma(a)\le7$ has zero entire $b=2$ projection. The positive depths use the complete [body classification](body-label-two-three-space.md), [hook equation](label-two-hook-obstruction.md), and actual three-chain rows. Depth zero uses its accepted complete generic injection, not the resonant fixed spin witness.
* The [higher-label theorem](higher-label-three-space.md), including the [label-four actual boundary](higher-label-actual-chain.md), gives the same exclusion for the entire $b\ge4$ projection. Its null-window argument is used only in its valid range; the label-four boundary is resolved by explicit actual rows.

Each statement is proved by proper projection of a closed projective incidence, so it supplies an open in the space of the three original alternating matrices. Different parts may use different witnesses. Their finite intersection is nonempty because that parameter space is irreducible. At every net in the intersection, all statements hold for the same full source. Projection followed by an arbitrary multiplicity functional cannot increase $t$ or $\sigma$; the cited results retain those possible rank drops.

## Combined conclusion

**Theorem.** For every odd $q\ge9$, one nonempty actual-net open satisfies

$$
\boxed{K_\Omega a=0,\quad t(a)\le3,\quad\sigma(a)\le7
\quad\Longrightarrow\quad a=0.}
\tag{1}
$$

Indeed, all three exhaustive body projections vanish by the preceding section. Intersecting with the [complete rank-two exclusion](positive-label-rank-two.md) gives the combined source restriction

$$
\boxed{
0\ne a\in\ker K_\Omega
\quad\Longrightarrow\quad
t(a)\ge3,
\qquad
t(a)=3\Longrightarrow
\bigl(\operatorname{pr}_{b=0}a=0,\ \sigma(a)\ge8\bigr).
}
\tag{2}
$$

For coefficient rank at least four, the inherited all-rank shadow floor of six remains the available unconditional floor. Equation (1) must not be promoted to an all-rank shadow-eight theorem.

## Exact auxiliary consequence

For $t(a)=3$, let $K\subset\Lambda^2U$ be its three-dimensional auxiliary coefficient span. The [actual response interface](eta-higher-rank.md) retains

$$
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,
\qquad
\operatorname{im}m_{\mathcal S(a)}^*\subseteq\ker C_K.
$$

Writing $c(K)=\operatorname{rank}C_K$, dimension counting in this exact inclusion gives $c(K)+\sigma(a)\le18$. Therefore

$$
\boxed{t(a)=3,\quad 0\ne a\in\ker K_\Omega
\quad\Longrightarrow\quad c(K)\le10.}
\tag{3}
$$

This is a condition on the response of the entire auxiliary three-space. Every auxiliary two-plane it contains consequently also has response at most ten. The response-twelve sextic and balanced response-eleven/shadow-seven cases are now absent on this common generic open; their exact cokernel identities remain useful independently and on exceptional nets.

The new target is the actual low-response three-space locus $c(K)\le10$, with its correlated body multiplication and possible larger shadow. Neither the existence nor the exclusion of such actual raw sources is established here. A rooted auxiliary two-plane of response ten does not by itself supply a three-space with the same response.

## Eta and the original problem

The improved [eta evaluation bound](eta-rank-three-shadow.md) applies to every remaining coefficient span of rank at least three. The [rank-space limitation](eta-rank-space.md) still prevents deriving an incidence conclusion from minimum rank alone. The required upper bound on actual coefficient-span-image dimensions remains missing.

Full eta does not preserve these body projections. The already established cubic-primitive reduction is still needed before applying this raw theorem, and every incoming image, eta boundary, spectator contribution, and primitive repair remains in the cohomological problem. Even a complete second-compound result would leave the higher corrected differential and all-dimension induction. The first uniform missing group is still $H_C^{q+1}$ at $N=3q+3$, and generic RC is unresolved.
