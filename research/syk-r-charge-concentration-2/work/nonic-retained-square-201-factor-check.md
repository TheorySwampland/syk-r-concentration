# Retained B201 factor

The new [adapter](nonic-retained-square-201-factor-check.py) checks the retained literal old-character 1033 cross block of type 201. It uses the unchanged [sparse LU oracle](nonic-pluq-safe-full-residual-engine.cpp) and the frozen [build helper](nonic-retained-star-factor-check.py); it does not modify the 27/24 adapters or run a new PLUQ.

## Input

The 18,903 × 18,903 sparse B is the original `tmp/nonic-finite-case-201-cross-block.bin`, with 1,581,486 packed `<IIH>` records and expected SHA256 `f7d57897d79d557a3d850993a7fd3713ecb0c7769d22968e4e03049adc4ad30c`.

The retained 1,429,293,636-byte binary32 factor is `tmp/nonic-mixed-second-order-24-factor.f32`, expected SHA256 `653c7d3129552756413f0570fe8980e9bfc976d1c44ba6752b03fb88c788801f`. Its complete mathematical row and column orders come from [the factor metadata](nonic-mixed-second-order-24-factor.json), bound to [the original B metadata](nonic-finite-case-201-rank.json). No raw LAPACK swap arrays are needed.

The native job checks every one of the **357,323,409** entries of B[P,Q] = LU and the 18,903 nonzero U diagonal entries. A pass certifies rank 18,903 for B and hence invertibility of its 37,806-dimensional off-diagonal alternating wall. It does not certify any saved inverse action or H2, and it does not release a mixed ledger row itself.

## Budget

| Resource | Bytes |
| --- | ---: |
| Mapped factor | 1,429,293,636 |
| L panel | 38,713,344 |
| U tile | 154,853,376 |
| Product tile | 2,097,152 |
| Sparse CSR entries | 9,488,916 |
| Index allowance | 10,808,192 |
| Planned base | 1,645,254,616 |
| Base plus 1-GiB reserve | 2,718,996,440 |

The native limit is 300 seconds, measured RSS below 8 GiB and each array below 3 GiB. Canonical binary64 dot products are bounded by 18,903 × 250² = 1,181,437,500 < 2⁵³.

A successful residual file is empty. The complete worst-case failure residual can contain 3,573,234,090 bytes; fresh P/Q files add 151,224 bytes. The adapter budgets another 64 MiB for text/build outputs and retains 16 GiB free, so its run preflight requires **20,820,363,362 bytes free**. It creates no new rank factor.

## Invocation

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-square-201-factor-check.py --stage prepare
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-square-201-factor-check.py --stage run
```

Preparation reads bounded JSON, stats the two large retained files, and builds a provenance-bound cache. It neither hashes large binary contents nor starts the native job. The native job performs the required hashes. Source, compiler, flags, header closure, SDK stubs and runtime library identity are bound, including this new adapter as a separate cache input.

Outputs use prefix `work/nonic-retained-square-201-`: `manifest.json`, `residual.json`, and `report.json`; fresh order, residual and log files use the same prefix under `tmp/`. Do not repeat preparation once the manifest exists.

Completed mathematical failure exits zero with failed verification fields, so the caller must require report status `retained_B_factor_identity_verified`, `rank=18903` and `nonzero_residual_count=0`. An encoding, hash, shape or resource error is incomplete. Existing inputs, ledger and proofs remain unchanged.
