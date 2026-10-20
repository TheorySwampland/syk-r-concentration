# Undecic campaign source handoff

One explicit profile file, one shared preparer, and one shared stage runner now cover the nine remaining canonical types. Each selected profile passes explicitly through preparation, validation, resource accounting, paths, and stage execution. Existing 050, 221, 140, and archive-v1 sources remain frozen.

AST, help, metadata/profile checks, and one final shared build-only check passed. No remaining-case basis preparation, coefficient scan, matrix construction, factorization, solve, numerical fixture, or identity stage ran. Numerical admission still requires the actual first-copy and 140 outcomes, a fresh storage projection, and the parent's explicit case selection.

## Source

All paths below are relative to `work/`.

| File | Bytes | SHA256 |
| --- | ---: | --- |
| `undecic-campaign-profile.json` | 46466 | `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648` |
| `undecic-campaign-prepare.py` | 31087 | `40def97b1ed672999780aa2ce3f51befac9988de50c0a17ed03fb75b8515ea90` |
| `undecic-campaign-physical.py` | 32709 | `ce7684436589d1c244da9b759b62ce9156e0467939c5f49bb6c6feef64b75e38` |
| `undecic-campaign.py` | 54305 | `3fce5fdf07ba18ce4635fad5ea191c451d2a56c6bbb4308c85a9cef8f5bc670a` |
| `undecic-campaign-build-v2.json` | 747088 | `c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271` |
| `undecic-campaign-storage-plan.md` | 19141 | `744ce80dab36e0ea59826f9fdedf14c1b7bea7a4821351728a1c03bf49c7241e` |

The active receipt is `undecic-campaign-build-v2.json`. The first shared source-only `undecic-campaign-build.json`, SHA256 `e1538f4502a3a87032c6b295776cc7fbbe92c25dd5f523cf993a3c1075a75fe0`, remains preserved and superseded. Integration found and corrected a shadowed incoming-generator coordinate in the generic physical validator before any preparation. The final source and receipt include that correction.

## Profile

All cases use the unchanged durable 050 coefficient literal over \(\mathbb F_{251}\), with ambient dimension `35`, source degree `12`, and coefficient degree `11`. The common binary SHA256 is `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. The inherited seed is provenance; no new sampling occurs.

Each profile binds the exact old-character pair and corresponding basis dimensions, the star coordinate, incoming coordinate list, fixed output prefix, resource-plan orbit, sparse support bound, raw quota, and stage guard.

| Type | Character pair | Star coordinate | B dimension | Schur dimension | Incoming dimension | Normal raw bytes | Initial free bytes |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| 230 | 4672, 9 | 15 | 16085 × 31463 | 15378 | 0 | 4936914692 | 27244716290 |
| 122 | 9288, 13825 | 8 | 16434 × 32582 | 16148 | 0 | 5318186048 | 27919689976 |
| 131 | 8776, 12289 | 8 | 16292 × 32242 | 15950 | 0 | 5205829884 | 27705674572 |
| 032 | 9289, 13824 | 1 | 16652 × 33031 | 16379 | 0 | 5466675776 | 28213975944 |
| 113 | 9352, 14017 | 1 | 16872 × 33130 | 16258 | 0 | 5475208284 | 28311879932 |
| 023 | 9353, 14016 | 1 | 16794 × 33371 | 16577 | 0 | 5581656476 | 28432960264 |
| 041 | 8777, 12288 | 1 | 17685 × 33999 | 16314 | 1 | 5723277108 | 28982978306 |
| 014 | 9361, 14040 | 1 | 17232 × 33919 | 16687 | 0 | 5742696728 | 28834596856 |
| 005 | 9362, 14043 | 0 | 17856 × 34444 | 16588 | 0 | 5873001424 | 29270300112 |

Type 230 is the proposed first later case. It has the smallest B and Schur arrays of the remaining nine and exercises coordinate `15` in the shared path. Type 041 is the next incoming case of interest: its generator is \(e_{30}\), distinct from star coordinate `1`.

During actual 041 preparation, the first nonzero literal coefficient avoiding coordinate `30` supplies a nonzero coordinate of \(C\wedge e_{30}\). The wedge sign uses the number of coefficient coordinates greater than `30`. The physical validator independently reconstructs this witness from the retained literal and bases. Other profiles record no incoming witness. B/D coefficient-filter and zero-residue counts are derived from each actual selected coordinate rather than copied from the coordinate-1 pilot.

## Certificate

The runner preserves all four complete independent checks: B factor identity, \(B_PX=B_F\), physical Schur identity, and saved S factor identity. Every valid candidate is checked at its actual reported rank. A deficient B stops after its complete factor check. For full-row-rank B, the final report uses

\[
\operatorname{rank}Q=2m+\operatorname{rank}S,\qquad
\operatorname{nullity}Q=(n-m)-\operatorname{rank}S.
\]

Targets are full Schur rank for incoming dimension zero and corank one for 041. Targets are not acceptance assumptions. The actual incoming witness imposes only the proved lower bound on nullity; larger measured nullity remains reportable.

The ordered S minor uses the exact mathematical factorization-order prefixes. The lifted physical wall minor uses the actual B row order, B pivot columns, and selected free columns, separately on the row and column sides. The determinant multiplier is always

\[
(-1)^m\det(B_P)^2.
\]

No even-\(m\) shortcut, sorted-order substitution, common row/column selector assumption, or alternating-matrix parity assumption is used.

At the first `construct-b` admission, the runner writes a fresh `work/undecic-pilot-<case>-campaign-admission.json`. It binds the selected profile and shared build to the then-accepted 140 physical-S and S-factor gate certificates, native reports, launch/completion records, and pinned 140 build-v2/source closure. Later stages require exactly those same metadata hashes. This predecessor check does not reopen 140 raw arrays.

## Execution

The shared source-only build is already complete. Its command, for reference, takes no case:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-campaign.py \
    --build-only
```

After a future explicit case admission, prepare only that case. For the proposed 230 case, from the repository root:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-campaign-prepare.py \
    --case 230 \
    --output-prefix "$PWD/research/syk-r-charge-concentration-2/tmp/undecic-pilot-230"
```

Retain stdout in a fresh `work/undecic-pilot-230-preparation-run.json`. The sole launcher samples the initial disk guard and enforces the preparation resource limits.

Each numerical invocation names exactly one case and one stage:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-campaign.py \
    --case 230 \
    --stage <stage>
```

The stage order is `construct-b`, `factor-b`, `check-b`, `solve`, `check-x`, `construct-d`, `capture-s`, `check-s`, and `check-s-factor`. Each complete PASS is required before advancing. The runner has no automatic case progression or retry. The other eight labels use their own fixed profile prefix; this command template is not a batch authorization.

## Storage

The runner enforces the fixed `3 GiB` array, `8 GiB` RSS, `300`-second stage, and per-case future-output/free-space guards. Its largest planned array is `2460128256` bytes; its largest reserve-inclusive Schur estimate is `6774002624` bytes. The inherited `55 GiB` cumulative raw cap is external campaign storage policy, together with explicit case selection and archival admission.

Remaining-nine normal raw retention is `49323446420` bytes. With one worst failed residual, nine metadata allowances, and the `16 GiB` free reserve, the complete uncompressed continuation needs `73257616020` bytes beyond its post-copy/post-140 baseline. A single measured B-factor compression ratio does not determine the compressed size of the remaining arrays.

The [storage plan](undecic-campaign-storage-plan.md) defines the certified compressed-at-rest path. The current frozen archive supervisor still accepts only its original eight closed 050/221 arrays. A future new v2 admission descriptor must bind each additional case's actual complete PASS evidence, source/profile closure, exact logical path, raw SHA256/count, and verified copy receipt.

Current-case frozen engines require the original raw paths. This runner stops when those paths are missing; archive recognition and explicit restoration remain external operations. A catalog entry never silently substitutes for a raw dependency. Retirement requires a separate explicit parent GO for the exact closed artifact set and is not implemented by this source handoff.
