# Recursive PLUQ trace result

This closed diagnostic batch locates the **minimal observed failing call** at `root.1`: an \(8901\times8901\) recursive PLUQ call on the unchanged old `101` input over \(\mathbb F_{251}\). Two exact probe residuals are nonzero. This establishes a factor inconsistency in that observed call; it supplies no full-\(B\) rank, identified faulty operator, or repair. The preceding matrix-level evidence is recorded in the [101 diagnostic](nonic-mixed-101-minor-diagnostic-result.md).

## Entry route

The [v1 result](nonic-pluq-trace.json) has zero entered calls, zero completed calls, and no probe evaluations. Its public PLUQ entry resolved to an external compiled specialization, bypassing the local overlay. Its “completed no failure” status is therefore invalid as trace evidence. The [v1 manifest](nonic-pluq-trace-manifest.json), [engine](nonic-pluq-trace-engine.cpp), and [overlay](nonic-pluq-trace-overlay/ffpack_pluq.inl) remain preserved.

V2 calls the uniquely named local recursion `FFPACK::_PLUQ_nonic_trace_v2` directly. The [four-by-four smoke result](nonic-pluq-trace-v2-smoke.json) confirms one entered and completed basecase, active instrumentation, and two passing probes on a matrix of independently evident rank three. The [v2 engine](nonic-pluq-trace-v2-engine.cpp), [overlay](nonic-pluq-trace-v2-overlay/ffpack_pluq.inl), [wrapper](nonic-pluq-trace-v2.py), and [manifest](nonic-pluq-trace-v2-manifest.json) bind this execution route and its dependencies.

Both full-input attempts use the same physical \(B\), SHA256 `8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0`. V2 forces local PLUQ recursion while retaining installed compiled FFLAS arithmetic interfaces; its route differs from the original external compiled PLUQ entry. The separate [static routing audit](nonic-compiled-double-routing-audit.json) records the external specialization mechanism and the surviving small-prime float-conversion branch in the prior f64-entry route. It does not establish which branch every dynamic subcall took.

## Observed call

The [v2 trace result](nonic-pluq-trace-v2.json) records:

| Quantity | Observation |
| --- | --- |
| Call | ID \(1\), parent \(0\), path `root.1` |
| Dimension | \(8901\times8901\) |
| Reported rank | \(7986\), not certified |
| Depth and basecase threshold | \(1\) and \(256\) |
| Source stride and saved stride | \(17802\) and \(8901\) |
| Nonzero exact residual count | Probe \(0\): \(6646\); probe \(1\): \(6640\) |
| Entered / completed / failed call | \(350/348/1\) |
| Basecase call / maximum depth | \(262/7\) |

Each call retains its input before elimination and compares its exact integer input action with the returned factor action, including the full permutations. The first failed child stops ancestor computation. The \(348\) completed descendant calls passed only the two fixed probes; these observations do not certify their factorizations or establish that they contain no error. Hence “minimal observed failing call” describes the probe traversal, not a proven smallest defective operation.

The trace took \(18.984\) s and reported peak resident storage \(3053830144\) bytes, approximately \(3.054\) GB. Operator-level diagnosis remains outside this completed batch.

## Artifact

The failed call's packed input and factor each contain \(8901^2\) float32 entries, totaling \(316911204\) bytes per file. The trace JSON also binds both raw permutation arrays, decoded orders, probes, input actions, factor actions, and full exact residual vectors.

| Fixed artifact | SHA256 |
| --- | --- |
| [V2 trace result](nonic-pluq-trace-v2.json) | `eaaa41ee8c4fa5fcbf2dcc9467615e12bcfb78417999d8626d6de79284aa73b2` |
| [V2 preparation manifest](nonic-pluq-trace-v2-manifest.json) | `f9ecb0f9c066e7efa63dac6ebde5332fc7961e76ed934add8de41e3d3556cb23` |
| [Failed-call input](../tmp/nonic-pluq-trace-v2-call000001-input.f32) | `386c9e2ef360ccdf1c6707aefea1d6d387a06b24c7498436281078097ed7392b` |
| [Failed-call factor](../tmp/nonic-pluq-trace-v2-call000001-factor.f32) | `72c2e9411f3dd8c0f63bbedbceb100bf5a53ad1cdb1af5b8ea958c28a3ce45fd` |
| [Probe-zero residual](../tmp/nonic-pluq-trace-v2-call000001-residual0.u16) | `0cd5fbb3f8a723acd9ff193309920a6eb6598d57b4ff687f0add83b979996e62` |
| [Probe-one residual](../tmp/nonic-pluq-trace-v2-call000001-residual1.u16) | `acb4983cf633445ecb786d51f8a151bc9eee961aa654708668897a2fbd5bbefd` |
| [Static routing audit](nonic-compiled-double-routing-audit.json) | `de29fed76b18d0143418bf8f0bb2066a47c9608d1cacb87c4abc5ad8a2a017d0` |

Original JSON, source, and numerical artifacts remain unchanged. The observed inconsistency remains pending independent review.
