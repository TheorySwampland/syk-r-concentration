# Restored mixed ledger

This is the explanation of the [new live ledger](nonic-mixed-restored-ledger.json). The [historical ledger](nonic-mixed-grading-ledger.json) remains unchanged and suspended; its reported weighted bound 12 is **not an accepted bound in this ledger**.

Currently **three orbits, covering 50 characters**, have closed accepted bounds: \((OO,b=0)\) and \((1O,b=0)\) have generic \(h^{11}=0\), and \((01,b=0)\) has \(h^{11}\le131\). Their accepted weighted contribution is at most **262**. The other 15 orbits, covering 974 characters, have no bound entered here, so the global bound remains unset.

## Accepted closure

The [restored old-201 wall](nonic-square-201-wall-restoration.json) and [accepted χ27 wall](nonic-chi27-wall-restoration.json) supply the two rank witnesses in the [existing zero-perturbation proof](nonic-mixed-chi27-result.md#zero-perturbation-orbit). Their merged rank lower bound is 80360 in dimension 80361, leaving raw nullity at most one. The established generic incoming dimension is one, so \(h^{11}=0\); the existing whole-family transport gives orbit weight 36. No open-set, Hall, incoming or transport proof was repeated.

The new [closed first-pairing aggregate](nonic-exact-first-pairing-result.json) supplies \((01,b=0)\): first-order rank 742 gives generic wall rank at least 75830 in dimension 75969, raw nullity at most 139, and incoming rank at least eight. Thus \(h^{11}\le131\); weight two gives contribution at most 262. This uses the certified 879- and 744-column physical kernels, with the [existing lift and transport argument](nonic-exact-first-pairing-result.md).

The [closed compatible-form aggregate](nonic-mixed-compatible-27-restoration.json) supplies \((1O,b=0)\): second-order rank 742 gives generic wall rank at least 78156 in dimension 78159, raw nullity at most three, and incoming rank three. Hence \(h^{11}=0\), of weight 12. Its [closed result](nonic-mixed-compatible-27-certified-result.md) uses the new 744- and one-column physical kernels and the accepted full physical and factor residual gates.

## Orbit status

“Pending restoration” identifies one of the remaining 15 historical bounded rows; it is not an accepted upper bound.

| Orbit | Weight | Accepted \(h^{11}\) upper bound | Status |
| --- | ---: | ---: | --- |
| 00,b0 | 1 | — | Pending restoration |
| 00,b1 | 6 | — | Pending restoration |
| 00,b2 | 9 | — | Pending restoration |
| 01,b0 | 2 | 131 | Accepted new first-pairing bound |
| 01,b1 | 12 | — | Pending restoration |
| 01,b2 | 18 | — | Pending restoration |
| 0O,b0 | 12 | — | U/Z/H2 source accepted; 872-minor pending |
| 0O,b1 | 72 | — | Pending restoration |
| 0O,b2 | 108 | — | Pending restoration |
| 11,b0 | 1 | — | Partner 001 restoration pending |
| 11,b1 | 6 | — | Pending restoration |
| 11,b2 | 9 | — | Pending restoration |
| 1O,b0 | 12 | 0 | Accepted new compatible-form bound |
| 1O,b1 | 72 | — | Pending restoration |
| 1O,b2 | 108 | — | Pending restoration |
| OO,b0 | 36 | 0 | Accepted restored bound |
| OO,b1 | 216 | — | Pending restoration |
| OO,b2 | 324 | — | Pending restoration |

The remaining 15 historical bounded rows have not been restored, so their old reported contribution 12 is not added to 262. In particular, the accepted U/Z/H2 source identities for \((0O,b=0)\) do not replace its still-pending 872-dimensional terminal minor. The number 274 remains conditional on restoring all of those historical bounds.

## Update rule

Each row is upgraded only when the parent closes its actual certificate chain and its aggregate is linked. The summary sums accepted rows only, with an unset global bound whenever any row remains unbounded in this ledger. Historical reports and pending announcements are never included in that sum.

The [minimal restoration plan](nonic-mixed-restoration-plan.md) specifies the remaining shared dependencies. This ledger is reporting integration only; it launches no numerical job and changes no historical artifact.
