# Retained B201 result

The [complete retained-factor check](nonic-retained-square-201-report.json) passes for literal old character 1033, type 201, over \(\mathbb F_{251}\). All **357,323,409** entries of the unchanged 18,903 × 18,903 sparse B satisfy the supplied LU identity, and its 18,903 pivot diagonal entries are nonzero. Thus B has rank **18,903**; no new PLUQ was run.

The [native certificate](nonic-retained-square-201-residual.json) records zero residual, peak resident memory 1,652,850,688 bytes, and the wrapper reports 68.80 seconds. The [new aggregate](nonic-square-201-wall-restoration.json) therefore restores the associated old off-diagonal alternating wall: dimension and rank **37,806**, raw nullity zero.

Together with the accepted χ27 wall, this supplies the previously missing partner for \((OO,b=0)\). The [existing zero-perturbation argument](nonic-mixed-chi27-result.md#zero-perturbation-orbit) gives rank at least \(42554+37806=80360\) in dimension \(80361\); the established incoming dimension is one. Consequently this orbit has generic \(H^{11}=0\), covering **36 characters**. Its restored acceptance is recorded in the [new live ledger](nonic-mixed-restored-ledger.json).

This integration does not recheck the old open-set, incoming or transport arguments. Historical ledgers remain unchanged. The B201 pass alone does not certify a saved inverse action or a mixed H2.
