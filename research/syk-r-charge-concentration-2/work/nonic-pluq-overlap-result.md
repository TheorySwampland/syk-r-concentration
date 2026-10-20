# PLUQ overlapping-copy localization

This closed batch reproduces an incorrect overlapping `FFLAS::fassign` on actual row \(62\) of the failing PLUQ call. The copy changes an expected value \(-96\) to \(0\) at column \(7921\). This localizes the observed row error to a specific copy step; no repair or replacement rank is claimed. The shared numerical results remain provisional.

## Operator localization

The [operator trace](nonic-pluq-operator-trace.json) replays the fixed \(8901\times8901\) child from the [recursive trace](nonic-pluq-trace-result.md), preserving its \(8901\times17802\) allocation and original stride \(17802\). The [manifest](nonic-pluq-operator-trace-manifest.json) binds the saved input, [engine](nonic-pluq-operator-engine.cpp), [overlay](nonic-pluq-operator-overlay/ffpack_pluq.inl), and arithmetic/permutation instrumentation.

The first observed failing operator is ID \(28\), `PermApplyT+MatrixApplyT`. Its permutation indices agree exactly with the reference, while its matrix has \(4396\) entrywise mismatches. The first is row \(62\), column \(7921\): expected \(-96\), actual \(0\), with the intended source at pre-operator column \(7985\). The entire matrix after this operator has SHA256 `72c2e9411f3dd8c0f63bbedbceb100bf5a53ad1cdb1af5b8ea958c28a3ce45fd`, exactly the saved failed factor from the recursive trace.

The preceding six GEMM and five TRSM operators had zero residual on two fixed probes each. Those observations do not certify their full outputs. Other completed index and copy operators were checked entrywise. The trace stopped at the observed failure after \(29\) operators; it took \(13.121\) s with peak resident storage \(2136866816\) bytes.

## Negative microcase

The [earlier same-shape microcase](nonic-copy-overlap-actual-micro.json), using [distinct position-label input](nonic-copy-overlap-actual-micro.cpp), produced zero matrix and padding mismatches. Its row-base alignment was not captured. That negative observation uses different data and does not exclude the subsequent actual-row failure or isolate alignment as its cause. No additional shape or alignment sweep is part of this batch.

## Actual-row failure

The [actual-row microcase](nonic-copy-actual-row-micro.json), implemented in [its preserved source](nonic-copy-actual-row-micro.cpp), extracts row \(62\) from the operator's saved matrix before the failure. It recreates row-base alignment \(48\bmod64\), uses the original stride, and compares every step bitwise against immutable-source copy references.

| Quantity | Observation |
| --- | --- |
| First failing step | \(4\), `FFLAS::fassign<ModularBalanced<float>>` |
| Copy | `row[5108:7986] ← row[5172:8050]` |
| Length / left shift / overlap | \(2878/64/2814\) float elements |
| Source and destination increments | Both \(1\) |
| Source and destination address modulo \(64\) | Both \(0\) |
| Row mismatch | Exactly one, column \(7921\): expected \(-96\), actual \(0\) |
| Temporary / padding mismatch | \(0/0\) |

Steps \(1\)–\(3\) passed; execution stopped immediately after step \(4\), so step \(5\) was not run. The original internal temporary alignment is unknown, but the reproduced first failure occurs in the row-to-row overlapping copy, with the temporary and padding unchanged. The microcase took \(0.535\) s and performed no factorization or rank computation.

Complete source and destination operands, row states, temporary states, expected results, pointer alignments, and hashes are retained in the microcase certificate. The observation establishes unsafe overlapping use of this `fassign` path on the captured operands. A direct `cblas_scopy` call was not separately tested; this batch makes no broader BLAS defect claim or assertion that every matrix mismatch has the same cause.

## Evidence boundary

The [precision-routing audit](nonic-compiled-double-routing-audit.json) and earlier [101 diagnostic](nonic-mixed-101-minor-diagnostic-result.md) remain relevant: storage precision alone does not establish the arithmetic route of linked compiled specializations. The present copy evidence does not restore any full-\(B\) rank or release the hold on the \(16\) shared numerical results. Repair and its validation are subsequent work. No original JSON, source, factor, or earlier frozen note was changed for this record.

## Artifact

| Fixed artifact | SHA256 |
| --- | --- |
| Operator trace | `6dd903a267f6bc3c6a659dedaaecd0005871072b7f7e381b05bff7321e972e1f` |
| Operator matrix before failure | `00889aa714d55a5c9b956a0ebda77d8a6e127425b5d273947ccc69a9c82a43ec` |
| Same-shape negative microcase | `01b1c8793140e286457ccd6d16bfaf90041638695f0f4fbf3fb62797f4da916c` |
| Actual-row microcase | `4f51e5fe7e9678fa2475545bab5f2fe1973c26be789dfcc827f362611d87ccd6` |
| Original actual row | `9e755e9ca49c422473a292fa81042e19965b7bd04e61d0b738cda189e4647ffc` |
| Row immediately before step \(4\) | `a3f2df1f9d54cfddf234fc203807236652115050a59b4c3ff1903ac77cc82463` |
| Row after step \(4\) | `46d201506cc51a1ebb30baaea406cad7273e653d071dc8071787ece1471a555b` |
| Expected row after step \(4\) | `c8d6f8e6adf9866fb1efb332399512bcd5ad3aca3ca060afaeae1940e79c528e` |

These localization conclusions remain pending independent review.
