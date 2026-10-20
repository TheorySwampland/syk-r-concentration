# Restored mixed ledger

This is the explanation of the [new live ledger](nonic-mixed-restored-ledger.json). The [historical ledger](nonic-mixed-grading-ledger.json) remains unchanged and suspended. Accepted bounds below come from the newly closed certificate chains.

Currently **six orbits, covering 602 characters**, have closed accepted bounds: \((OO,b=0,1,2)\) and \((1O,b=0)\) have generic \(h^{11}=0\), \((01,b=0)\) has \(h^{11}\le131\), and \((0O,b=0)\) has \(h^{11}\le1\). Their accepted weighted contribution is at most **274**. The other 12 orbits, covering 422 characters, have no bound entered here, so the global bound remains unset.

## Accepted closure

The [restored old-201 wall](nonic-square-201-wall-restoration.json) and [accepted χ27 wall](nonic-chi27-wall-restoration.json) supply the two rank witnesses in the [existing zero-perturbation proof](nonic-mixed-chi27-result.md#zero-perturbation-orbit). Their merged rank lower bound is 80360 in dimension 80361, leaving raw nullity at most one. The established generic incoming dimension is one, so \(h^{11}=0\); the existing whole-family transport gives orbit weight 36. No open-set, Hall, incoming or transport proof was repeated.

The new [closed first-pairing aggregate](nonic-exact-first-pairing-result.json) supplies \((01,b=0)\): first-order rank 742 gives generic wall rank at least 75830 in dimension 75969, raw nullity at most 139, and incoming rank at least eight. Thus \(h^{11}\le131\); weight two gives contribution at most 262. This uses the certified 879- and 744-column physical kernels, with the [existing lift and transport argument](nonic-exact-first-pairing-result.md).

The [closed compatible-form aggregate](nonic-mixed-compatible-27-restoration.json) supplies \((1O,b=0)\): second-order rank 742 gives generic wall rank at least 78156 in dimension 78159, raw nullity at most three, and incoming rank three. Hence \(h^{11}=0\), of weight 12. Its [closed result](nonic-mixed-compatible-27-certified-result.md) uses the new 744- and one-column physical kernels and the accepted full physical and factor residual gates.

The [closed saved-product aggregate](nonic-mixed-saved-product-24-restoration.json) supplies \((0O,b=0)\): the actual source identities \(U=G^{\mathsf T}K\), \(BZ=U_W\), and \(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\), together with the certified 872-dimensional terminal minor, give generic wall rank at least 78164 in dimension 78171. Raw nullity is at most seven and the established incoming rank is six, so \(h^{11}\le1\); weight 12 gives contribution at most 12. The [closed result](nonic-mixed-saved-product-24-result.md) certifies a lower bound 872 for the second-order rank, without claiming its exact rank.

The [closed old220/221 aggregate](nonic-mixed-inherited-220-221-restoration.json) supplies \((OO,b=2)\): the restored star wall has rank 44564 and the restored square wall has rank \(2(20192)=40384\). The inherited zero-perturbation argument gives full rank 84948, so \(h^{11}=0\) for its 324 characters. The [closed old210/211 aggregate](nonic-mixed-inherited-91-211-restoration.json) similarly combines the literal χ91 star witness of rank 43586 with the square-wall rank \(2(19562)=39124\), yielding full rank 82710 and \(h^{11}=0\) for the 216 characters of \((OO,b=1)\). These aggregates reuse the established old-orbit open-intersection and whole-family transport arguments; they do not assert that the individual witness labels form a literal quotient pair.

## Orbit status

“Pending restoration” identifies one of the remaining 12 historical zero-bound rows; it is not an accepted upper bound.

| Orbit | Weight | Accepted \(h^{11}\) upper bound | Status |
| --- | ---: | ---: | --- |
| 00,b0 | 1 | — | Pending restoration |
| 00,b1 | 6 | — | Pending restoration |
| 00,b2 | 9 | — | Pending restoration |
| 01,b0 | 2 | 131 | Accepted new first-pairing bound |
| 01,b1 | 12 | — | Pending restoration |
| 01,b2 | 18 | — | Pending restoration |
| 0O,b0 | 12 | 1 | Accepted restored bound |
| 0O,b1 | 72 | — | Pending restoration |
| 0O,b2 | 108 | — | Pending restoration |
| 11,b0 | 1 | — | Partner 001 restoration pending |
| 11,b1 | 6 | — | Pending restoration |
| 11,b2 | 9 | — | Pending restoration |
| 1O,b0 | 12 | 0 | Accepted new compatible-form bound |
| 1O,b1 | 72 | — | Pending restoration |
| 1O,b2 | 108 | — | Pending restoration |
| OO,b0 | 36 | 0 | Accepted restored bound |
| OO,b1 | 216 | 0 | Accepted restored bound |
| OO,b2 | 324 | 0 | Accepted restored bound |

The remaining 12 historical zero-bound rows have not been restored. The accepted contribution 274 includes the newly certified contribution 12 from \((0O,b=0)\); it does not assume any pending row vanishes. A global bound of 274 remains conditional on restoring all 12 remaining zero bounds.

## Update rule

Each row is upgraded only when the parent closes its actual certificate chain and its aggregate is linked. The summary sums accepted rows only, with an unset global bound whenever any row remains unbounded in this ledger. Historical reports and pending announcements are never included in that sum.

The [minimal restoration plan](nonic-mixed-restoration-plan.md) specifies the remaining shared dependencies. This ledger is reporting integration only; it launches no numerical job and changes no historical artifact.
