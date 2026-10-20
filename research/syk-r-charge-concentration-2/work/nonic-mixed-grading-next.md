# Remaining mixed orbit plan

**Validation hold.** The [old-101 diagnostic](nonic-mixed-101-minor-diagnostic-result.md) disproves the historical selected minor and records a same-input inconsistency between exact sparse \(Bv=0\) and \(3949\) nonzero rows of \(Ux\) from the retained full float factor. The [overlapping-copy failure](nonic-pluq-overlap-result.md) has since been isolated and repaired. The [complete original-block certificate](nonic-pluq-safe-full-result.md) proves old-\(101\) rank \(17430\) and wall nullity \(744\) over \(\mathbb F_{251}\). Other numerical closures and kernel sizes in this continuation record remain **historical reported / provisional**, pending evidence restoration.

**Restored input.** Full physical solve, Schur, and kernel checks restore character \(27\) with raw nullity one and \(H^{11}=0\), and character \(24\) with complete raw kernel dimension \(879\); see the [current result](../output/RESULT.md). These input certificates alone release no mixed orbit. The final-stage input \(k_A=879\) is established over \(\mathbb F_{251}\); the subsequent coupling closures are recorded next.

**Current closure.** Both formerly unfinished orbits now have closed certificates: [compatible χ27](nonic-mixed-compatible-27-certified-result.md) has second-order rank \(742\) and \(h^{11}=0\), while [the χ24 first pairing](nonic-exact-first-pairing-result.md) has rank \(742\) and \(h^{11}\le131\), contributing at most \(262\) after weight two. The old-201 factor also passes its full identity, restoring \((OO,b=0)\) at zero. The [ordinary χ24 calculation](nonic-mixed-saved-product-24-result.md) also restores \(h^{11}\le1\) for \((0O,b=0)\), with weight 12. The [live ledger](nonic-mixed-restored-ledger.md) also accepts the restored \(OO,b=1\) and \(OO,b=2\) bounds from the invertible literal-91 and old-220 walls with their square partners. It now covers six orbits and 602 characters, contributing at most \(274\), while twelve historical zero bounds remain pending. Recovering those would make \(274\) a global bound and give raw kernel at most \(739\); neither is yet a global certificate. The older pending-stage descriptions below are retained as planning history.

The pre-hold totals were sixteen reported bounded orbits and \(1010\) characters, including fifteen reported zero orbits and \(998\) characters, with partial weighted upper sum \(12\). Those totals remain only in `historical_reported`; current accepted summaries are `null`, and no orbit has an active certified flag. This does not say the reported mathematical bounds are false. The hold may be narrowed if a specific affected path is isolated and its evidence is restored. The analytic transport, dimension, parity, and incoming information remains available.

## Conditional target and historical ledger

The objective is the weighted bound

$$
\sum_{\mathcal O}|\mathcal O|\,h_{\mathcal O}^{11}\le454,
\qquad
\dim\ker L_C^{11}\le465+454=919
$$

on a common generic open. Optimal rank in each orbit is unnecessary. Each finite orbit certificate gives a nonempty open in the selected coefficient family; their intersection is nonempty. The witnesses and their perturbation charges can differ before their whole-family transports.

The [machine-readable ledger](nonic-mixed-grading-ledger.json) now separates the preserved historical reports from accepted evidence. All current numerical upper bounds and accepted aggregate counts are `null` while the shared-backend scope is investigated. Its false certification flags mean “acceptance withheld,” not “mathematically disproved.” The [star record](nonic-mixed-grading-star.json) retains the same distinction.

The following numerical narrative is the pre-hold report. It is retained to make the computation sequence and proposed reuse traceable; none of its closure language currently asserts acceptance.

The completed old-\(020\), character-\(91\), old-\(111\), and \(0O,b=2\) stages retain their earlier conclusions. The actual character-\(344\) and character-\(1345\) kernels close \(01,b=2\): the [first-order pairing](nonic-mixed-two-kernel-344-residual.json) has rank \(1128\), leaving dimension \(696\), and the [second-order residual form](nonic-mixed-two-kernel-344-coupling.json) has rank \(696\). The full physical rank lower bound is \(40784+36736+2256+696=80472\). The [character-\(1346\) coupling](nonic-mixed-second-order-1346-coupling.json) has second-order rank \(1128/1128\), giving full merged rank \(82428\) for \(1O,b=2\). The [character-\(88\) one-sided coupling](nonic-mixed-second-order-88-coupling.json) has rank \(1398/1400\), leaving the two actual incoming dimensions in \(0O,b=1\). Its [two-kernel pairing](nonic-mixed-two-kernel-88-residual.json) with old \(111\) has rank \(312\), and the [residual form](nonic-mixed-two-kernel-88-coupling.json) has rank \(1086/1088\), again leaving exactly two incoming dimensions in \(01,b=1\). The [character-\(27\) result](nonic-mixed-chi27-result.md) has raw kernel one and actual incoming rank one; generic open intersection with old \(201\) and \(001\) closes another \(37\) characters.

The [character-\(24\) coupling](nonic-mixed-second-order-24-coupling.json) reported second-order rank \(872/879\), formal raw nullity at most seven, and actual incoming rank six. It consequently reported \(H^{11}\le1\) and weighted contribution at most \(12\) for \(0O,b=0\). The historical bounded count was sixteen orbits and \(1010\) characters. The partial sum \(12\) was never a global upper bound and is now provisional even as a partial upper bound.

The old-\(101\) selected-minor claim and historical raw-nullity value \(714\) are superseded by the repaired exact rank. Its certified wall nullity is \(744\); the [physical kernel basis](nonic-mixed-compatible-27-row-kernel.json) has now passed [complete integer annihilation and coordinate-independence checks](nonic-mixed-101-certified-residual.json). This single-block certificate does not restore any mixed orbit bound. The broader hold also suspends the other shared-backend numerical inputs.

Ordinary parity forces only fourteen total cohomology dimensions, leaving \(440\) dimensions of weighted allowance above that floor. Every increase above an orbit's parity minimum is even. Thus two extra cohomology dimensions cost \(2|\mathcal O|\), not two globally. Examples of valid stopping budgets, conditional on the other orbits attaining their stated bounds, are:

* Before \(OO,b=1\) was closed, leaving \(h=2\) there would have cost \(432\), giving total at most \(14+432=446\). That allowance is now unnecessary because its certified bound is zero.
* The original plan allowed \(h=2\) on each of \(0O,b=2\) and \(1O,b=2\), costing \(432\). Both are now closed, so that reservation is unnecessary.
* Leaving \(h=77\) on \(01,b=0\) costs \(152\) above its parity floor. The original plan reserved the remaining \(288\) for \(h=2\) on each of \(0O,b=1\) and \(1O,b=1\); both are now closed, so that reservation is unnecessary.

These are historical conditional budget examples, not accepted ranks. Restoring the affected numerical evidence precedes any new accepted weighted aggregation.

For the last \(01,b=0\) stage, use the corrected \(744\)-dimensional old-\(101\) kernel. The following algebraic budget remains conditional on restoring every other supporting numerical premise. Write \(k_A\) for a valid raw-kernel bound at literal character \(24\), and \(T\) for a valid first-order pairing rank with that old-\(101\) kernel. Its two incoming directions give \(T\le742\); full column rank is not a valid target. If every other orbit has \(H=0\) except \(0O,b=0\) with \(H=1\), the conditional global upper bound is

$$
12+2(k_A+744-2T-8)=2k_A+1484-4T.
$$

Thus \(T\ge\lceil(k_A+515)/2\rceil\) suffices for the target \(454\), once those premises are established. Substituting the restored value \(k_A=879\) gives the conditional threshold \(697\); rank \(742\) would give total upper bound \(274\). The residual cohomology bound in this substitution is \(1615-2T\). These formulas replace the former \(714\)-dimensional planning values \(1585-2T\) and \(682\); no coupling rank or accepted ledger entry follows from the corrected arithmetic. Existing manifests and snapshots containing the old dimensions remain historical evidence and must not be consumed by the repaired run.

## Historical literal pair

All character integers below refer to the unchanged original coordinate basis and the same stored physical \(C_0\). The perturbation has old charge \(\eta=\chi_A+\chi_D\). Each \(\eta\) has nonzero components in both full Fano regions and spectator component one, so one common coordinate permutation transports the entire construction into the selected \(1033\) family.

The last column is the analytic incoming-plus-parity minimum, included for orientation. It is not a mandatory per-orbit target. “Complete” and “bounded” in the first column describe historical reports only; every numerical row is presently on validation hold.

| Priority | Mixed orbit | Weight | Literal \(\chi_A\) | Literal \(\chi_D\) | \(\eta\) | Incoming | Minimum raw |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complete | \(00,b=2\) | 9 | 320, old \(020\) | 1353, old \(221\) | 1033 | 4 | 4 |
| Complete | \(OO,b=1\) | 216 | 91, old \(210\) | 1097, old \(211\) | 1042 | 0 | 0 |
| Complete | \(11,b=1\) | 6 | 91, old \(210\) | 1088, old \(011\) | 1051 | 4 | 4 |
| Complete | \(1O,b=1\) | 72 | 91, old \(210\) | 1089, old \(111\) | 1050 | 0 | 0 |
| Complete | \(0O,b=2\) | 108 | 344, old \(120\) | 1353, old \(221\) | 1041 | 0 | 0 |
| Complete | \(1O,b=2\) | 108 | 329, old \(220\) | 1346, old \(121\) | 1035 | 0 | 0 |
| Complete | \(0O,b=1\) | 72 | 88, old \(110\) | 1097, old \(211\) | 1041 | 2 | 2 |
| Complete | \(01,b=2\) | 18 | 344, old \(120\) | 1345, old \(121\) | 1049 | 0 | 0 |
| Complete | \(01,b=1\) | 12 | 88, old \(110\) | 1089, old \(111\) | 1049 | 2 | 2 |
| Complete | \(OO,b=0\) | 36 | 27, old \(200\) | 1033, old \(201\) | 1042 | 1 | 1 |
| Complete | \(11,b=0\) | 1 | 27, old \(200\) | 1024, old \(001\) | 1051 | 7 | 7 |
| 7 | \(1O,b=0\) | 12 | 27, old \(200\) | 1025, old \(101\) | 1050 | 3 | 3 |
| Bounded \(H\le1\) | \(0O,b=0\) | 12 | 24, old \(100\) | 1033, old \(201\) | 1041 | 6 | 7 |
| 8 | \(01,b=0\) | 2 | 24, old \(100\) | 1025, old \(101\) | 1049 | 8 | 9 |

The [exact partner record](nonic-mixed-grading-next.json) includes source dimensions, component characters, all thirty-one coordinate images of the common transport, its top-orientation sign, and the resulting canonical \(1033\) pair. The [executable](nonic-mixed-grading-next.py) performs only character and dimension arithmetic.

The historical raw-nullity records of the canonical spectator-one partners are \(6,4,0,714,312,1128,0,0,0\) for \(001,011,021,101,111,121,201,211,221\), respectively. All these numerical values are currently withheld from accepted upper-bound propagation. Character \(1346\) is distinct from the saved old \(121\) representative \(1345\); its report used its own literal factor and kernel, a provenance distinction that remains relevant during restoration.

## Historical shared old block

The shared old block selected after \(00,b=2\) was reported complete with:

$$
\chi_A=91=(3,3,1,0,0),
\qquad \dim A=43586,\quad \dim E^2_{\chi_A}=0.
$$

The [new physical factorization](nonic-mixed-chi91-schur.json) at this literal character has full rank \(43586\), with residual rank \(11430\), and supports \(294\) characters across \(OO,b=1\), \(1O,b=1\), and \(11,b=1\). Its star is zero-based coordinate \(21\), of old charge \(256\), with sizes

$$
B:\ 16078\times27508,\qquad
\dim S=11430,\qquad
4\dim B=1769094496\text{ bytes}.
$$

The coordinate stays fixed when the full-region character labels are changed, so these are the exact star counts at literal character \(91\). The preparation uses the original charge list, degree \(11\), character \(91\), and the split at bit \(1\ll21\), with the saved \(C_0\) coefficient binary unchanged. The canonical old `210` character \(73\) was not substituted or rerun.

Its raw nullity zero closes \(OO,b=1\) with the full old \(211\) partner, and closes \(11,b=1\) with old \(011\), whose raw nullity four equals the new incoming dimension. The completed \(1O,b=1\) coupling uses a second-order form on the literal old \(111\) kernel, of dimension \(312\), against this invertible \(210\) block. The general old star/Schur inverse gives rank \(312/312\), so all \(294\) characters served by this shared block are now closed. Its actual charge-\(1050\) perturbation and the entire witness are transported back to the selected family with the common permutation recorded below.

The subsequent historical reuse groups were as follows. Their numerical values and completion statements remain provisional under the shared-backend hold.

* Literal \(120\) at \(344\) has rank \(40784\) and kernel dimension \(1824\). Its \(0O,b=2\) coupling is complete, and its \(01,b=2\) two-kernel stage is now complete with first-order rank \(1128\) and residual second-order rank \(696\). Both served orbits are closed.
* The completed \(1O,b=2\) stage reuses the actual full old \(220\) block at \(329\) and the new literal old \(121\) kernel at \(1346\). The general old star/Schur inverse gives second-order rank \(1128\), closing all \(108\) served characters.
* Literal \(110\) at \(88\) now has physical rank \(40124\) and kernel dimension \(1400\). It closes \(0O,b=1\) with the retained \(211\) solve factor and closes \(01,b=1\) with old \(111\); both served orbits are complete.
* Literal \(200\) at \(27\) now has physical rank \(42554/42555\), raw nullity one, and actual incoming rank one. It closes the \(37\) characters in \(OO,b=0\) and \(11,b=0\) by generic open intersection. Its remaining \(1O,b=0\) compatible calculation is pending; no bound for those twelve characters is inferred from the historical old-\(101\) kernel.
* Literal \(100\) at \(24\) now has rank \(39486/40365\) and kernel dimension \(879\). Its \(0O,b=0\) coupling has certified \(H\le1\). The remaining two-character \(01,b=0\) orbit may retain a substantial certified defect within the stated global budget.

The old-type preferred float32 B sizes for \(100,110,120,200,210\) are \(1509627744,1605606912,1697762560,1681082000,1769094496\) bytes. These analytic storage sizes fit the existing per-array cap. The reports gave a full-rank \(210\) block and kernel dimensions \(1824,1400,879,1\) for \(120,110,100,200\), respectively; those numerical claims now await evidence restoration.

## One common transport

Define linear permutations of the seven full-region labels by

$$
\begin{aligned}
T&:\ (1,2,3,4,5,6,7)\mapsto(3,1,2,4,7,5,6),\\
U=T^{-1}&:\ (1,2,3,4,5,6,7)\mapsto(2,3,1,4,6,7,5).
\end{aligned}
$$

Both are even coordinate permutations. The remaining seventeen coordinates are fixed unless the two entire full regions are exchanged.

* For \(\eta=1041=(1,2,0,0,1)\), apply \(I\) to the first full region and \(T\) to the second. The literal pairs \(24\leftrightarrow1033\), \(88\leftrightarrow1097\), \(344\leftrightarrow1353\) become canonical \(0O\) pairs \(16\leftrightarrow1049\), \(80\leftrightarrow1113\), \(336\leftrightarrow1369\).
* For \(\eta=1042=(2,2,0,0,1)\), apply \((T,T)\). This realizes \(OO\) from the new \(200/210\) blocks.
* For \(\eta=1050=(2,3,0,0,1)\), apply \((T,U)\), then exchange the full regions. This realizes \(1O\).
* For \(\eta=1051=(3,3,0,0,1)\), apply \((U,U)\). This realizes \(11\).
* For \(\eta=1049=(1,3,0,0,1)\), apply \((I,U)\). This realizes \(01\) using the same literal \(100/110/120\) blocks as the \(0O\) rows.
* For \(\eta=1035=(3,1,0,0,1)\), apply \((U,I)\), then exchange the full regions. This realizes \(1O,b=2\) while retaining literal old \(220\) character \(329\).

Every listed map sends its perturbation charge to \(1033\). It must be applied to the **whole** \(C_0+\gamma\), both physical bases, and all exterior monomial signs. The full-region exchange has top-orientation sign \(-1\); this is harmless for rank but must be accounted for in any literal matrix identity. Separate transports chosen independently for the two old blocks are invalid.

## Analytic first-order limitation and historical substitution

Write \(r_{1b0}\) for an actual old spectator-zero raw kernel dimension. For the zero-character full Fano region, let

$$
A(t)=1+7t^3+7t^4+t^7,
\qquad
R_b(t)=M(t)P_1(t)^bP_0(t)^{2-b}(1+t+t^2+t^3),
$$

using the earlier full and projected character polynomials. The local isotropic subspace \(A^3\oplus A^7\) gives

$$
r_{1b0}\ge7[t^8]R_b+[t^4]R_b-[t^{11}]R_b-7[t^7]R_b.
$$

The raw lower bounds below come from the analytic local degree cut and are retained. The saved-partner nullities and the residual estimates that use them are historical numerical substitutions on validation hold:

| \(b\) | Old \(1b0\) raw lower bound | Its incoming dimension | Saved old \(1b1\) raw nullity | Its incoming dimension | Best possible generic \(H\) remaining after first order alone |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 795 | 6 | 714 | 2 | At least 77 |
| 1 | 1396 | 2 | 312 | 0 | At least 1082 |
| 2 | 1824 | 0 | 1128 | 0 | At least 696 |

The pre-hold character-\(344\) report attained the listed \(b=2\) raw lower bound \(1824\), with first-order rank \(1128\), residual dimension \(696\), and second-order rank \(696\). These numerical statements remain provisional; the analytic degree-cut inequality does not certify them.

For \(b=1\), the report gave character-\(88\) raw kernel dimension \(1400\), first-order rank \(312\), residual dimension \(1088\), and second-order rank \(1086\). Their upper-bound implication is likewise held.

Indeed, on the incoming-injection open, let \(h_A,h_D\) be the two old cohomology dimensions. The first induced pairing has rank at most \(\min(h_A,h_D)\), leaving at least \(|h_A-h_D|\). This algebraic inequality is unaffected. The historical old-partner upper bounds, including \(712=714-2\) for \(101\), are not currently accepted; therefore numerical residual conclusions using them remain conditional historical estimates, not current ledger bounds.

The historical production sequence used first-order cohomology pairings in the \(01\) orbits and compatible higher-order forms in other orbits. Its claims that particular old partners are invertible or incoming-only depend on numerical rank evidence now on hold. The conditional reduction mechanisms remain available once their premises are restored.

After evidence restoration, a valid first-order rank and compatible regular-part solves can support the higher-order mechanism developed in the structural route. A rank shortfall would not by itself refute the mixed family. Any accepted remainder must be charged to the global ledger; no current historical remainder is promoted to an accepted bound here.
