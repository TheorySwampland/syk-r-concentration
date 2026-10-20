# Restored mixed ledger

This is the explanation of the [new live ledger](nonic-mixed-restored-ledger.json). The [historical ledger](nonic-mixed-grading-ledger.json) remains unchanged and suspended. Accepted bounds below come from the newly closed certificate chains.

All **eighteen orbits, covering 1024 characters**, have closed accepted bounds: sixteen rows have generic \(h^{11}=0\), \((01,b=0)\) has \(h^{11}\le131\), and \((0O,b=0)\) has \(h^{11}\le1\). The accepted global bound is **274**. The weighted wall-rank lower bound is 84671576 in dimension 84672315, giving raw nullity at most 739; the generic incoming rank is 465. The [global closure](nonic-mixed-global-closure.md) binds all 18 orbit aggregates and the common-family implication.

## Accepted closure

The [closed χ27/201 aggregate](nonic-mixed-inherited-27-201-restoration.json) packages the [restored old-201 wall](nonic-square-201-wall-restoration.json) and [accepted χ27 wall](nonic-chi27-wall-restoration.json), which supply the two rank witnesses in the [existing zero-perturbation proof](nonic-mixed-chi27-result.md#zero-perturbation-orbit). Their merged rank lower bound is 80360 in dimension 80361, leaving raw nullity at most one. The established generic incoming dimension is one, so \(h^{11}=0\); the existing whole-family transport gives orbit weight 36. No open-set, Hall, incoming or transport proof was repeated.

The new [closed first-pairing aggregate](nonic-exact-first-pairing-result.json) supplies \((01,b=0)\): first-order rank 742 gives generic wall rank at least 75830 in dimension 75969, raw nullity at most 139, and incoming rank at least eight. Thus \(h^{11}\le131\); weight two gives contribution at most 262. This uses the certified 879- and 744-column physical kernels, with the [existing lift and transport argument](nonic-exact-first-pairing-result.md).

The [closed compatible-form aggregate](nonic-mixed-compatible-27-restoration.json) supplies \((1O,b=0)\): second-order rank 742 gives generic wall rank at least 78156 in dimension 78159, raw nullity at most three, and incoming rank three. Hence \(h^{11}=0\), of weight 12. Its [closed result](nonic-mixed-compatible-27-certified-result.md) uses the new 744- and one-column physical kernels and the accepted full physical and factor residual gates.

The [closed saved-product aggregate](nonic-mixed-saved-product-24-restoration.json) supplies \((0O,b=0)\): the actual source identities \(U=G^{\mathsf T}K\), \(BZ=U_W\), and \(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\), together with the certified 872-dimensional terminal minor, give generic wall rank at least 78164 in dimension 78171. Raw nullity is at most seven and the established incoming rank is six, so \(h^{11}\le1\); weight 12 gives contribution at most 12. The [closed result](nonic-mixed-saved-product-24-result.md) certifies a lower bound 872 for the second-order rank, without claiming its exact rank.

The [closed old220/221 aggregate](nonic-mixed-inherited-220-221-restoration.json) supplies \((OO,b=2)\): the restored star wall has rank 44564 and the restored square wall has rank \(2(20192)=40384\). The inherited zero-perturbation argument gives full rank 84948, so \(h^{11}=0\) for its 324 characters. The [closed old210/211 aggregate](nonic-mixed-inherited-91-211-restoration.json) similarly combines the literal χ91 star witness of rank 43586 with the square-wall rank \(2(19562)=39124\), yielding full rank 82710 and \(h^{11}=0\) for the 216 characters of \((OO,b=1)\). These aggregates reuse the established old-orbit open-intersection and whole-family transport arguments; they do not assert that the individual witness labels form a literal quotient pair.

The [closed ordinary χ344 aggregate](nonic-mixed-saved-product-344-restoration.json) supplies \((0O,b=2)\): its certified 1824-column physical kernel, the restored old221 partner, the exact saved U/Z/H2 identities and the full 1824-dimensional terminal identity give rank \(40784+40384+1824=82992\) in dimension 82992. The incoming dimension is zero, so \(h^{11}=0\) for all 108 characters. The [closed result](nonic-mixed-saved-product-344-result.md) reuses the existing reduction and whole-family transport.

The [closed two-kernel χ344 aggregate](nonic-mixed-two-kernel-restoration-344-restoration.json) supplies \((01,b=2)\). It uses the actual χ1345 partner kernel, the certified first-order rank 1128, a complete 696-dimensional residual kernel and the terminal v2 minor of rank at least 696. Thus the generic wall rank is at least \(40784+36736+2(1128)+696=80472\), its full dimension. The incoming dimension is zero, so \(h^{11}=0\) for its 18 characters. The [closed result](nonic-mixed-two-kernel-restoration-344-result.md) binds all seven product gates and the actual terminal identity.

The [closed inverse111 aggregate](nonic-star-inverse-111-complete.json) supplies \((1O,b=1)\), of weight 72: the exact physical inverse action, equality with the saved form, and full terminal identity certify second-order rank 312, giving total rank \(36176+43586+312=80074\). The [closed inverse1346 aggregate](nonic-star-inverse-1346-complete.json) supplies \((1O,b=2)\), of weight 108: its corresponding second-order rank is 1128, giving total rank \(36736+44564+1128=82428\). Both totals equal their merged wall dimensions and both incoming dimensions are zero, so both rows have \(h^{11}=0\). The [restoration guide](nonic-star-inverse-restoration.md) records the physical solve and existing generic family implication.

The [closed two-kernel χ88 aggregate](nonic-mixed-two-kernel-restoration-88-restoration.json) supplies \((01,b=1)\), of weight 12. Its actual χ1089 partner kernel, first-order rank 312, complete 1088-dimensional residual kernel, and terminal v2 rank lower bound 1086 give generic wall rank at least \(40124+36176+2(312)+1086=78010\) in dimension 78012. The established incoming rank two removes the remaining raw nullity bound, giving \(h^{11}=0\). The [closed result](nonic-mixed-two-kernel-restoration-88-result.md) binds the seven product gates and the 1086-dimensional terminal identity.

The [closed ordinary χ88 aggregate](nonic-mixed-saved-product-88-restoration.json) supplies \((0O,b=1)\), of weight 72. Its complete physical kernel, old211 partner, saved U/Z/H2 identities and terminal minor rank lower bound 1398 give generic wall rank at least \(40124+39124+1398=80646\) in dimension 80648. The existing incoming rank two gives \(h^{11}=0\). The [closed result](nonic-mixed-saved-product-88-result.md) certifies the specified minor without claiming an exact rank for the full 1400-dimensional form.

The [closed ordinary020 aggregate](nonic-mixed-saved-product-020-restoration.json) supplies \((00,b=2)\), of weight nine. Its literal χ320 physical kernel, old221 partner, saved U/Z/H2 identities and terminal minor rank lower bound 1064 give generic wall rank at least \(39372+40384+1064=80820\) in dimension 80824. The existing incoming rank four gives \(h^{11}=0\). The [closed result](nonic-mixed-saved-product-020-result.md) supplies the actual 1064-dimensional terminal identity.

The [closed ordinary010 aggregate](nonic-mixed-saved-product-010-restoration.json) supplies \((00,b=1)\), of weight six. The literal χ64 wall, old211 partner and certified terminal minor give rank at least \(38754+39124+442=78320\) in dimension 78330. The existing incoming rank ten gives \(h^{11}=0\).

The [closed χ27/B001 aggregate](nonic-mixed-inherited-27-001-restoration.json) supplies \((11,b=0)\), of weight one: the actual B001 minor gives rank \(B001\ge18540\), so the merged wall has rank at least \(42554+2(18540)=79634\) in dimension 79641. The existing generic incoming rank seven gives \(h^{11}=0\). The [closed χ91/B011 aggregate](nonic-mixed-inherited-91-011-restoration.json) similarly gives rank at least \(43586+2(17358)=78302\) in dimension 78306; incoming rank four gives \(h^{11}=0\) for the six characters of \((11,b=1)\). These use full-B rank lower bounds from the actual specified minors, without asserting exact full-B ranks.

The [closed old220/B021 aggregate](nonic-mixed-inherited-220-021-restoration.json) supplies \((11,b=2)\), of weight nine. The actual specified B021 minor is the entire 17556-dimensional square block and is nonsingular, giving merged wall rank \(44564+2(17556)=79676\), its full dimension. Incoming is zero, so \(h^{11}=0\).

The [closed old000/201 aggregate](nonic-mixed-inherited-000-201-restoration.json) supplies \((00,b=0)\), of weight one. The actual B/X/S identities and specified physical S minor certify old000 rank at least \(2(14095)+10962=39152\). With the accepted old201 wall of rank 37806, the merged rank is at least 76958 in dimension 76968. The established generic incoming rank ten gives \(h^{11}=0\). The aggregate binds all four complete residual reports, without claiming an exact rank for the full S matrix.

## Orbit status

Every row now has a closed accepted bound.

| Orbit | Weight | Accepted \(h^{11}\) upper bound | Status |
| --- | ---: | ---: | --- |
| 00,b0 | 1 | 0 | Accepted restored bound |
| 00,b1 | 6 | 0 | Accepted restored bound |
| 00,b2 | 9 | 0 | Accepted restored bound |
| 01,b0 | 2 | 131 | Accepted new first-pairing bound |
| 01,b1 | 12 | 0 | Accepted restored bound |
| 01,b2 | 18 | 0 | Accepted restored bound |
| 0O,b0 | 12 | 1 | Accepted restored bound |
| 0O,b1 | 72 | 0 | Accepted restored bound |
| 0O,b2 | 108 | 0 | Accepted restored bound |
| 11,b0 | 1 | 0 | Accepted restored bound |
| 11,b1 | 6 | 0 | Accepted restored bound |
| 11,b2 | 9 | 0 | Accepted restored bound |
| 1O,b0 | 12 | 0 | Accepted new compatible-form bound |
| 1O,b1 | 72 | 0 | Accepted restored bound |
| 1O,b2 | 108 | 0 | Accepted restored bound |
| OO,b0 | 36 | 0 | Accepted restored bound |
| OO,b1 | 216 | 0 | Accepted restored bound |
| OO,b2 | 324 | 0 | Accepted restored bound |

The accepted weighted cohomology bound is \(2(131)+12(1)=274\), below the target 454. The raw-nullity bound is \(274+465=739\), below the target 919. All terms come from the closed rows above.

## Update rule

Each row is upgraded only when the parent closes its actual certificate chain and its aggregate is linked. The summary sums accepted rows only, with an unset global bound whenever any row remains unbounded in this ledger. Historical reports and pending announcements are never included in that sum.

The [minimal restoration plan](nonic-mixed-restoration-plan.md) and [final closure plan](nonic-mixed-final-closure-plan.md) preserve the earlier dependency snapshots. This ledger is reporting integration only; it launches no numerical job and changes no historical artifact.
