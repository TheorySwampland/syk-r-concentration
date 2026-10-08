# Interrupted degree-ten evidence retention

Date: 2026-10-08. Lacia, research lead. The degree-ten calculation is incomplete because of resource and thermal limits. Owner reported CPU temperature near 100°C during spin 11 and asked to pause if the marginal benefit was limited; root stopped the calculation during spin 10. Owner subsequently authorized removal of all generated matrices, vector banks, and related binary artifacts, including their Git history. Only fixed inputs, source, reviews, and lightweight execution records remain. This is not an accepted degree-ten certificate, and no machine temperature measurement is claimed by this record.

## Stop record

The sole run started at `2026-10-08T01:21:49.270130+00:00`. Root sent an interrupt to the bound Python launcher, whose reviewed cleanup terminated its physical child. The [launcher failure record](strong-septic27-sl2-degree-ten-artifact/launcher-failure.json) records `KeyboardInterrupt`, child return code `-15`, and elapsed time `6272.35925387498` seconds. The launcher session exited with code `130`. A subsequent process check found neither launcher PID 2449 nor child PID 2450 present.

This was an intentional operational interruption. No zero determinant or mathematical rank defect was reported. The former execution log ended after the spin-10 Gram symmetry and complete-archive check; no spin-10 determinant record was written. The log has now been removed, with its original path, size, and SHA-256 preserved in the [deletion manifest](../work/evidence-cleanup-20261008/deletion-manifest.json).

All 15 frozen source, coefficient, premise, review, launcher, and executable bindings still matched when root preserved this archive. This small-file check did not rerun physical arithmetic.

## Historical artifact

The unchanged [partial retention index](strong-septic27-sl2-degree-ten-artifact/partial-retention.json), SHA-256 `05be92c7a84fcb44cc880f9cbd6f9e338fc309b6bc4f464205c87479ad0f0793`, records the paths and sizes present at interruption, completed and unfinished spin lists, metadata/log hashes, and the preservation limits at that time. It is a historical inventory, not a current file-availability manifest.

* Completed determinant records: 74, covering spins 85 and 83 down through 11. Each original record reported the required order and a nonzero determinant modulo 65521. The per-spin JSON and pivot arrays have now been removed; the artifact summary preserves their archival record. These are author results without independent physical reconstruction.
* Original highest-vector banks: 75, covering those spins and spin 10, formerly totaling **44,589,478,952 bytes**. All have been deleted.
* Complete Gram upper triangles: 75, formerly totaling **1,123,757,712 bytes**. All have been deleted, including the spin-10 triangle that had no completed determinant record.
* Raw tuple masks: 75, formerly totaling **10,785,340 bytes**. All have been deleted. The interruption record and bound start record remain; the completed per-spin JSON, pivot arrays, and full log do not.

No completed all-bank SHA-256 manifest exists: interruption occurred before the launcher's final hashing stage. Root deliberately did not scan the 44.6 GB bank during thermal shutdown. The index marks those binary SHA-256 fields as absent rather than inventing hashes. The cleanup does not retroactively supply a completed hash manifest or certify those banks.

## Current storage

The [deletion manifest](../work/storage-cleanup-20261008/deletion-manifest.json) and [cleanup report](../work/storage-cleanup-20261008/report.json) record the removal of the generated banks, matrices, masks, native executables, assembly, and debug bundles, together with related Git history. Owner subsequently requested that available upstream evidence be cited upstream and the remaining generated artifacts be cleaned. The [second cleanup report](../work/evidence-cleanup-20261008/report.json) and [artifact summary](../work/evidence-cleanup-20261008/artifact-summary.json) record removal of the per-spin JSON, pivot arrays, execution/build logs, and duplicate generated `coefficient.u32le` vector. The reviewed incoming calculation's generated arrays were also removed. Its accepted rank-2925 conclusion is unchanged; the fixed [coefficient text](strong-septic27-sl2-candidate-artifact/coefficient.txt), defining recipe, source, review, and lightweight incoming report remain.

Source code, retained fixed inputs, build records, and manifests remain byte-identical. Some Markdown upstream links now point to the pinned upstream revision; the second cleanup report records that link migration and its hash-change ledger. Earlier hashes identify the files before those link edits. Artifact paths and retention statements describe the historical execution; this record and the cleanup reports supersede their claims about current storage. Lightweight plan, build, test, run, comparison, and acceptance records remain. They are historical summaries, not substitute matrix archives for replay. There is no usable highest-vector bank or matrix archive for resuming the partial degree-ten computation.

## Unfinished requirement

Determinants for spins 10 through 0 remain uncertified. There is no terminal `generator-certificate.json`, no successful `execution.json`, no `FULL_PASS` highest-bank handoff, and no independent physical reconstruction. Root did not run the prepared handoff producer because its all-85-block success prerequisite is false.

The target rank 8,433,360, $H_C^{10}=0$, strong septic27, and the conditional new septic dimensions 40, 42, 43, 45 remain unaccepted. The full RC conjecture remains unresolved.

The [independent package](strong-septic27-sl2-degree-ten-independent-plan.md), its source, and its historical preflight/build evidence remain preserved. The author launcher has no resume mode, and deletion of the original banks removes the possibility of continuing from those stored arrays. Any future physical attempt would require explicit resumption authorization, a resource reassessment, regeneration under an appropriate reviewed execution plan, and newly bound builds. The existing partial records cannot supply a successful handoff. There is no automatic retry, continuation, or duplicate calculation during the pause.
