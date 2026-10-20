# Old 101 selected-minor diagnostic

The full-\(B\) rank question is now resolved for this fixed input over \(\mathbb F_{251}\): the [authoritative repaired certificate](nonic-pluq-safe-full-certificate.json) proves rank \(17430\), left and right nullity \(372\), and consequently graded-wall kernel dimension \(744\). The [full repair result](nonic-pluq-safe-full-result.md) gives the complete identity-and-structure proof. The historical rank \(17445\) is incorrect. Kernel recovery has not yet been completed, and compatible coupling remains on hold. The diagnostic failures below remain valid historical evidence; original certificates and factors are unchanged.

The historical `101` certificate's selected \(17445\times17445\) minor is singular over \(\mathbb F_{251}\). A normalized nonzero vector has exact zero residual against the original sparse matrix, so the claimed determinant \(113\) for this selected minor is invalid. The same vector, extended by zero outside the selected columns, is also an exact full-\(B\) null vector. These findings establish dependence of the historical selected columns; they do **not** determine the rank of the full \(17802\times17802\) matrix \(B\).

## Evidence

The [historical certificate](nonic-finite-case-101-rank.json) reports \(\operatorname{rank}B=17445\) and supplies ordered row and column lists \(R,C\) with claimed \(\det B[R,C]=113\). The [diagnostic preparation](nonic-mixed-101-minor-diagnostic-manifest.json) extracts exactly \(M=B[R,C]\), preserving the original triplet order and duplicate-addition convention. The input coefficient, prime, selected indices, and frozen rank backend are unchanged.

One [frozen-backend factorization](nonic-mixed-101-minor-diagnostic-factor.json) of \(M\) reports rank \(17430\), with reported nullity \(15\), and retains its full factor. The [integer inspection](nonic-mixed-101-minor-diagnostic-null-inspect.json) takes the first free factor column, solves the retained upper system by integer modular back-substitution, and restores the supplied column order. Its vector \(v\) has \(6555\) nonzero entries and \(v_{17318}=1\), with zero-based indexing. A separate integer pass verifies \(Uz=0\). Direct integer accumulation from the **original** sparse \(B\) verifies
\[
v\ne0,\qquad Mv=0.
\]
All \(17445\) selected-row residuals vanish. This is a direct singularity witness; the argument does not require accepting the reported rank \(17430\) or all fifteen reported null directions.

The [full-column residual](nonic-mixed-101-minor-diagnostic-full-column-residual.json) extends \(v\) by zero on the complement of \(C\). Integer accumulation against the same original \(B\) gives zero on all \(17802\) rows:
\[
\widetilde v_C=v,\qquad \widetilde v_{C^c}=0,\qquad B\widetilde v=0.
\]
Thus the historical selected columns themselves are dependent, regardless of which rows are used.

## Full-factor inconsistency

A subsequent [same-input full-\(B\) factor capture](nonic-mixed-101-repair-rank.json) reports rank \(17445\) again and reproduces both historical selected-index lists exactly. It retains the full packed factor, raw LAPACK pivots, and decoded mathematical permutations. These reported values do not repair the disproved minor witness.

The [known-vector check](nonic-mixed-101-repair-known-vector-check.json) transports the already verified full-\(B\) null vector by the stated column convention \(x_i=\widetilde v_{q_i}\). Exact integer multiplication against the retained upper factor gives \(3949\) nonzero residual rows:
\[
B\widetilde v=0,\qquad Ux\ne0.
\]
Thus the retained upper factor and decoded column map are incompatible with the original \(B\) under the stated PLUQ contract. The cause has not been isolated. Kernel materialization was not launched from this factor; the raw permutations remain available for focused diagnosis.

## F64-storage capture

The subsequent [f64-storage capture](nonic-mixed-101-double-rank.json) uses the same \(B\), coefficient, and prime \(251\), with `DOUBLE_TO_FLOAT_CROSSOVER=0` set in the caller. Its native source SHA256 is `17703b0eaad6801e011f815c1825551eb903be81a0c9570e5e3e323770b0c9dc`. It reports rank \(17438\), with reported nullity \(364\), and retains a `float64-le-row-major` factor of \(2535289632\) bytes. This differs from the float report and remains a reported value pending a valid factor or rank certificate.

The build configuration includes `-DFFLAS_COMPILED -DFFPACK_COMPILED`, which can dispatch PLUQ to an external compiled specialization and bypass local header definitions. Consequently, disabling the conversion macro in the caller does not establish that the linked implementation avoids float arithmetic: the compiled instantiation may still select float. The earlier characterization as a genuine all-double calculation, and the associated no-float assurance, are withdrawn. The original JSON, source, and factor are preserved unchanged; precision-routing audit continues separately.

The [f64-factor known-vector check](nonic-mixed-101-double-known-vector-check.json) uses the same \(6555\)-entry-support vector already proved to satisfy \(B\widetilde v=0\). Exact integer evaluation in the stored factor's decoded column coordinates gives \(3849\) nonzero entries of \(Ux\). Thus this f64-storage entry also returns an inconsistent factor; it does not establish a failure of an implementation known to use double arithmetic throughout. Kernel construction from this factor was stopped before launch. The exact physical-kernel residual checker is prepared but has not been executed on either failed full-factor route.

## Complete factor residual

The [deterministic full-factor check](nonic-mixed-101-double-residual.json) evaluates every one of the \(17802^2=316911204\) entries in
\[
LU-B[p,q]\pmod{251}
\]
for the retained f64 factor and its decoded permutations. It uses direct binary64 `cblas_dgemm`, without modular FFLAS calls or random projections. The integer dot-product bound is \(272468750<2^{53}\), so these bounded integer products and sums are exactly representable. The check finds \(90947\) nonzero residual entries and explicitly rejects the factorization identity. This exact residual conclusion is unaffected by uncertainty about the arithmetic route that produced the factor.

The first discrepancy is at factor coordinate \((62,7921)\), corresponding to original physical coordinate \((420,7084)\), all zero-based. The original \(B\) entry is \(155\), the product entry is \(0\), and the reported residual is \(0-155=96\pmod{251}\). Every nonzero residual is retained in the physical-coordinate triplet stream [double residual](../tmp/nonic-mixed-101-double-residual.bin). The input, factor, and permutation hashes are bound in the certificate, and the factor hash was checked before and after evaluation.

This supplies a complete entrywise failure of the stated factorization identity, beyond the earlier single-vector contradiction. It recomputes no rank and determines no replacement rank.

## Copy investigation

A source audit identified potentially overlapping block moves in installed `doApplyS` and `doApplyT`: floating entries use BLAS copy routines while permutation entries use scalar assignment. This is a source-level hypothesis, not an identified cause.

Exactly one [targeted `doApplyT` copy microcase](nonic-copy-overlap-micro.json) was run, in both float and double storage. Its length-\(256\) overlapping move from offset \(524\) to \(520\), with unit increments, produced zero mismatches in both formats. The source, complete inputs, expected outputs, actual outputs, and installed-header hashes are preserved. The case did not reproduce corruption; no header patch or bug claim followed from it. No factorization or rank computation was part of that microcase.

## Historical limit

The old determinant witness is disproved. At the end of this diagnostic batch, the full-\(B\) rank value \(17445\) was unresolved: selected-column dependence alone did not exclude a different independent set of that size. The later full-identity certificate linked above resolves the rank as \(17430\). The failed selected minor must not be used to construct the `101` kernel or close the pending \((1O,b=0)\) compatible calculation.

The research lead has placed all \(16\) numerical results using the shared float backend in provisional status and withdrawn the previously stated partial numerical bound. This records the current evidentiary status; the diagnostic does not establish that every reported rank is false.

Full-\(B\) rank and kernel repair were pending when this diagnostic batch closed. The rank repair is now certified separately; physical kernel recovery remains pending. The completed captures recorded here comprise one selected-minor factorization and two full-\(B\) captures, one float-storage entry and one f64-storage entry with the conversion macro disabled in its caller, with no padding change, new coefficient sample, or overwrite of historical evidence. The cause was unresolved at this stage; subsequent localization and repair are linked from the new full result. The exact-null-vector and factor-inconsistency conclusions remain pending independent review.

The completed factor captures and their fixed-factor checks form the recorded diagnostic batch. Subsequent residual-distribution, precision-routing, and source-trace investigations continue separately. The first trace attempt entered no instrumented calls and produced no probe evidence; its invalid trace result is preserved and supplies no local trace validation.

## Artifact

| Artifact | SHA256 |
| --- | --- |
| Historical `101` rank certificate | `36642f54041141e98bec08ff6068cc7cf6ff8917b9334fb828d46745d39df5ce` |
| Original sparse \(B\) | `8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0` |
| Extracted \(M\) triplet stream | `b7b7c49d3b19bc8c004401f740bd524136393079ac226375f27c3f6ac0c8deed` |
| Retained selected-minor factor | `2c63d72d5b8ab563b42517e46da6a868922460131aac44259537a3bce11dacca` |
| Exact null vector, uint16-le | `45dffad092eba0cd76d6fefcbd6ef5945c7e38be6dc0e979dd222673e2228a95` |
| Integer selected-minor inspection | `8c4180161a59e83a2469c49b29170a47080888a942bf673437f25375f4560949` |
| Integer full-\(B\) column residual | `f38652d3dcae1092fa4b1bfcfa84acf82c6d0d4052ce1e41ea6f28a4f9ad4f59` |
| Same-input full-\(B\) factor certificate | `4e93a26692e8b59ac58f6c073f5cfd3d80c1858b6d253200efcc571f30de7e70` |
| Retained full-\(B\) factor | `0533e699dbf9248d88d90b1f3de349fa9a99093736902b11478329cf11b0d0f2` |
| Known-vector upper-factor check | `09dccd9ec6a6929828d7fb0617c93248540cf1fb035f490e6f8973cf7c140a3a` |
| F64-storage full-\(B\) factor certificate | `70e926820cebe5a7392e2043eefff4623724cd5a447115972715a8f10c4dcd34` |
| Retained f64 factor | `0cca8bffdc1f626dfee7d33e216365c234f9a1994cc55b135129dc96f9e7c7b6` |
| F64-factor known-vector check | `d5dbb6eaa2dc03fb06f50295bd280a2c932cf7425a2b88df7efb763d9c2f32ba` |
| Complete f64 factor residual certificate | `81e7dd97a035b6175ba743a34b49b31d007ab64cda08c083f63b1dfd9faa08a8` |
| Complete nonzero residual stream | `eeff4c5c5f462ee2ffbe11d5556e2d3e986f37b11859677318b7f1018b762428` |
| Single copy microcase report | `929481a18dd104f7dce60c51d2faaac89586a25a12af0cc36c41991a5d891c92` |

The [factor stage](nonic-mixed-101-minor-diagnostic-factor-stage.json) took \(13.72\) s and reported peak resident storage \(1537785856\) bytes. The [inspection stage](nonic-mixed-101-minor-diagnostic-inspect.json) took \(1.64\) s and reported \(1226014720\) bytes; its integer solve and selected-row residual took \(0.266\) s and \(0.0134\) s. The full-column residual took \(0.284\) s. Source hashes, ordered index hashes, full permutations, vector entries, and residual entries are retained in the linked certificates.

The subsequent full-\(B\) capture took \(13.33\) s and reported peak resident storage \(1627848704\) bytes. Its known-vector upper-factor check took \(0.405\) s.

The f64-storage capture took \(23.461\) s and reported peak resident storage \(4203200512\) bytes. Its known-vector upper-factor check took \(0.495\) s.

The complete factor-residual check took \(54.502\) s and reported peak resident storage \(2740486144\) bytes. The copy microcase took \(0.524\) s.
