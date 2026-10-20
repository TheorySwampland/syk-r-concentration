# Conditional nonic wall consequence

Date: 2026-10-20. Author: Lacia research team.

Status: conditional consequence of accepted results in this unit and the inherited coverage table. This note neither supplies the missing full-wall certificate nor rechecks those inputs.

The numerical mixed-wall ledger is now on a [backend-validation hold](nonic-mixed-101-minor-diagnostic-result.md). Its historical reported bounds do not currently establish the premise below; the conditional action-theorem implication is unchanged.

If the selected family supplies a generic degree-eleven cohomology bound \(h^{11}(31)\le454\), the strictly new full RC parameter is \((q,N)=(9,32)\). The resulting one-spectator case \(N=33\) is already covered by the inherited theorem. The accepted propagation does not automatically give any larger even dimension.

## Wall implication

The [nonic action theorem](higher-layer-route.md#an-unconditional-nonic-action-bound), also contained in the [every-parity correction theorem](unified-correction-route.md), gives action rank at least \(455\) for each nonzero degree-eleven cohomology class on one full coefficient open in \(\Lambda^9\mathbb C^{31}\). Its lower-gap premise is supplied by the accepted RC result at \(N=30\). The generic incoming space has dimension \(\binom{31}{2}=465\).

A completed family certificate with raw wall kernel at most \(919=465+454\) defines a nonempty rank open in the full coefficient space. It intersects the action and incoming-injection opens. On that intersection, the actual wall cohomology has dimension at most \(454\). The accepted projective-incidence argument therefore supplies \(\gamma\in\Lambda^8\mathbb C^{31}\) for which the one-variable coefficient

\[
C=\beta+x\gamma
\]

has \(H_C^{11}=0\). The lower gap and the one-variable cone also give \(H_C^j=0\) for \(j\le10\). Top-wedge duality gives the upper gap, so the complete support at \(N=32\) lies in \([12,20]\), exactly its allowed nonic window. Euler indices then give the full RC multiplicities.

Separate orbit witnesses suffice for the premise only after every orbit has a certified bound whose weighted sum is at most \(454\), and all their rank opens are in the same selected coefficient family. That common-open argument is recorded in the [mixed-orbit ledger note](nonic-mixed-grading-next.md#global-ledger). Partial orbit closure alone does not establish the premise.

## Propagation scope

The inherited spectator identity is

\[
H_{\beta}(V\oplus X)
\cong H_{\beta}(V)\otimes\Lambda^\bullet X.
\]

It preserves a complete fixed lower gap, as stated in the inherited [lower-gap bootstrap](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md). Thus the resulting coefficient on \(32\) variables implies generic \(H_C^j=0\) for all \(j\le11\) in every dimension \(N\ge32\). It does not increase the cutoff \(11\) as \(N\) increases. Moreover, the accepted \(N=33\) coefficient already gives this same fixed gap for all \(N\ge33\), so that tail is not new either.

For one spectator, the support becomes \([12,21]\), which is exactly the allowed window at \(N=33\). For two spectators, the same construction only gives \([12,22]\); the required window at \(N=34\) is \([13,21]\). In particular, full RC at \(N=34\) requires the additional vanishing \(H^{12}=0\), which the degree-eleven wall certificate does not provide. The inherited propagation statement already distinguishes fixed lower-degree vanishing from full RC in larger dimensions; see [scaled propagation, inherited gap](scaled-star-propagation.md#inherited-low-degree-gap).

Conditionally knowing RC at \(N=32\) does make the lower-gap premise available for the next action theorem at \((q,p,n)=(9,12,33)\). Its permitted star degree is \(r=2\), giving primary action rank \(\binom{15}{2}=105\). An action lower bound alone does not bound \(h^{12}(33)\): a new wall upper bound or a new vanishing argument is still needed. No iteration to all larger even \(N\) is licensed.

The inherited auxiliary-extension results also require strong odd-dimensional seeds together with specified powers of one quadratic acting injectively on their cohomology. The [nonic depth inheritance theorem](../../syk-r-charge-concentration/msg/nonic-seed-bridge.md) explicitly requires an independently strong target. An even-dimensional RC coefficient at \(N=32\), and its spectator extension at \(N=33\), supply no such new strong seed or quadratic-depth hypothesis. Those extension results therefore give no additional automatic even-dimensional consequence here.

## Coverage change

The [accepted upstream table](upstream-synthesis.md#main-result) currently covers

\[
q=9,\qquad
9\le N\le31,\quad
N\in\{33,35,37,39,41,43\}.
\]

If the full wall bound is completed, the deduced coverage becomes

\[
q=9,\qquad
9\le N\le33,\quad
N\in\{35,37,39,41,43\},
\]

and the first uncovered nonic dimension becomes \(34\). Thus \(N=32\) is the sole strictly new parameter in this implication. No new interaction order and no universal RC theorem follows.
