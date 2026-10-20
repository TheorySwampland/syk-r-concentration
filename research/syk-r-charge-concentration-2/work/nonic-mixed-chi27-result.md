# Mixed result using literal character 27

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The literal χ27 calculation establishes rank \(42554\) in dimension \(42555\), with raw nullity one and actual incoming rank one. The zero-perturbation raw-rank witnesses, together with the established generic incoming injection, close the mixed orbits \((OO,b=0)\), of weight \(36\), and \((11,b=0)\), of weight \(1\). Their generic \(H^{11}\) and weighted cohomology bounds are zero, closing \(37\) characters in total. This result is complete and remains pending independent review. The separate \((1O,b=0)\) compatible calculation is [pending](nonic-mixed-compatible-27-result.md); it is not needed for the two closures recorded here.

## Physical calculation

The [B rank](nonic-mixed-chi27-rank.json), [saved-factor solve](nonic-mixed-chi27-solve.json), and [physical Schur certificate](nonic-mixed-chi27-schur.json) give
\[
B_{27}\in\mathbb F_{251}^{15580\times26975},\qquad
\operatorname{rank}B_{27}=15580,\qquad
\operatorname{rank}S_{27}=11394\ \text{in dimension }11395,
\]
\[
\dim A_{27}=42555,\qquad
\operatorname{rank}A_{27}=2(15580)+11394=42554,\qquad
\dim\ker A_{27}=1.
\]
The ordered B and Schur minors have determinants \(156\) and \(132\pmod{251}\), respectively. The [retained physical kernel](nonic-mixed-chi27-kernel.json) has shape \(42555\times1\), in the original W-then-U basis.

The [actual incoming certificate](nonic-mixed-incoming-27.json) constructs \(V_{27}=C_0\wedge E^2_{27}\) and proves rank one, with minor determinant \(28\pmod{251}\). Thus the single old kernel direction is an actual boundary, and \(H^{11}_{27}=0\).

## Zero-perturbation orbit

At \(\gamma=0\), the two old blocks form a direct sum. Combining the χ27 result with the already closed old partners gives:

| Mixed orbit | Partner | Merged dimension | Rank lower bound | Raw nullity | Generic incoming rank | Weight |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| \((OO,b=0)\) | χ1033, old `201` | 80361 | \(42554+37806=80360\) | 1 | 1 | 36 |
| \((11,b=0)\) | χ1024, old `001` | 79641 | \(42554+37080=79634\) | 7 | \(1+6=7\) | 1 |

The partner raw-rank evidence is retained in the [201 certificate](nonic-finite-case-201-rank.json) and [001 certificate](nonic-finite-case-001-rank.json). The χ27 incoming rank one is certified at the actual \(C_0\). The table's incoming contribution six for old `001` uses the already proved generic incoming injection in the old family; no actual-\(C_0\) rank-six certificate is asserted here. The nonzero raw-rank minors define nonempty open subsets, and these intersect the already established old-family generic incoming-injection open subset. On that intersection the raw-nullity bounds equal the incoming ranks, so generic cohomology vanishes in both mixed orbits. No perturbation stream or compatible projected-form result is required to establish these two bounds.

## Artifact

| Artifact | SHA256 |
| --- | --- |
| χ27 Schur certificate | `5337b88ab2f263b8c04392d11c5c85515939ab3a2f71b2490831ce802060999f` |
| χ27 physical K | `4ed6b28571a29d708ea796382b6e4cfb0dd5c6cbf407f45d5682702330466466` |
| Actual χ27 incoming certificate | `98efaeb256b866818606ec29f23d3fc6a50ab3c95e1a5ad45e5ab2a8c6a2b634` |

Recorded wrapper times were \(16.61\) s for B factorization, \(7.16\) s for its solve, \(16.20\) s for Schur, and \(7.24\) s for physical K. The actual incoming calculation took \(0.062\) s. Closed predecessor records remain unchanged; this note adds no numerical check or rerun.
