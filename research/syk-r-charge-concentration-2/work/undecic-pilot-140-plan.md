# Undecic pilot 140 source plan

Status: source and metadata planning only. The accepted 050 and 221 chains have wall ranks `41585` and `48030`, raw nullity zero, and determinants `128` and `46` over \(\mathbb F_{251}\). Type `140` is the next proposed single-case target. This note performs no type-140 basis enumeration, preparation, matrix construction, factorization, solve, or identity check. It does not authorize a ten-case batch.

The case constants and support bounds below come from the existing [census](undecic-five-fano-census.json) and [resource plan](undecic-star-resource-plan.json). The completed pilot evidence is recorded in the [050 certificate](undecic-pilot-050-certificate.json) and [221 certificate](undecic-pilot-221-certificate.json). Existing sources, archived inputs, and reports remain unchanged.

## Fixed input

Use the same literal coefficient as 050 and 221, over \(\mathbb F_{251}\), in ambient dimension `35`, coefficient degree `11`, and source degree `12`. Its durable source is [the 050 input archive](undecic-pilot-050-input/archive.json).

| Archived item | SHA256 |
| --- | --- |
| `coefficient.bin` | `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9` |
| `coefficient.json` | `4725b0f551f7319f6ba0bc37acc74d9915d132dd0317188bb4a22c355832a93a` |
| `manifest.json` | `2ed9fb4190d52c3f24a50d27396cd73f1f1c9a9015ef0ee390d1479f616bfb06` |
| `archive.json` | `c3a407181537e457070d878e4547832928d028deb735effe251d1490f9462aad` |

The coefficient binary has `23320` ten-byte records, occupies `233200` bytes, and includes `97` zero residues. The historical seed `202610200351211251` is provenance only. Any future preparation must copy and hash the archived binary and JSON bytes exactly; it must make no random draw.

## Fixed case

| Quantity | Type 140 value |
| --- | --- |
| Orbit type and multiplicity | `(1,4,0)`, multiplicity `5` |
| Old characters | `[0,1,1,1,1]` and `[1,0,0,0,0]` |
| Encoded character pair | `4680,1` |
| Old source dimensions | `25001` and `25534` |
| Merged source and target dimension | `50535` |
| Incoming degree-one dimension | `1` |
| Selected star coordinate, zero based | `1` |
| Star row dimension \(m\) | `17314` |
| Star column dimension \(n\) | `33221` |
| Schur dimension \(f=n-m\), conditional on full row rank of B | `15907` |

The census's unconstrained minimum is coordinate `0`, giving `15456` rows and `35079` columns. The resource plan explicitly overrides that choice to coordinate `1`: coordinate `0` carries the incoming degree-one generator and gives the known incoming-coordinate obstruction to full row rank of B. The safer `17314 × 33221` star is the fixed choice for this plan.

The target is B rank `17314`, Schur rank `15906`, wall rank `50534`, and raw nullity `1`. These are desired outcomes, not measured ranks. The incoming vector \(C\wedge e_0\) is a small literal preparation witness and structural explanation: one archived nonzero coefficient whose support avoids \(e_0\) proves it is nonzero, and odd degree of C over \(\mathbb F_{251}\) gives \(C\wedge C=0\) algebraically. The complete Schur and saved-factor identities already establish exact rank and corank; no additional full-wall incoming-vector numerical gate is required.

For a full-row-rank B and a complete Schur identity,

\[
\operatorname{rank}Q=2m+\operatorname{rank}S.
\]

The full wall determinant is expected to be zero. The useful nonvanishing witness is an ordered `15906 × 15906` Schur minor, lifted to an ordered wall minor of size `50534`. Its block determinant multiplier is \((-1)^m\det(B_P)^2=\det(B_P)^2\), since `17314` is even. The exact pivot orders, minor sign, and nonzero pivot product must be bound in the future certificate. No alternating-matrix parity assumption is used.

## Source boundary

The immutable [221 preparation adapter](undecic-pilot-221-prepare.py), SHA256 `610a9f9fa6fd6f9f91b58f593ce61a4d2b0c6088084cefa90dccd5912d79dcc6`, supplies the literal-reuse design. A future new `undecic-pilot-140-prepare.py` can keep its pinned basis helper, archive checks, stable source partition, collision refusal, and manifest completion marker while fixing only the case-specific constants to the table above. The new adapter should expose only `--output-prefix`, use a fresh prefix under the unit's `tmp/`, and retain distinct provenance for the historical basis helper and the actual new adapter.

No adapter is implemented by this note. Existing 221 source cannot be edited to enable 140. Before any numerical launch, new source must provide the 140 case profile and the nullity-one and ordered-minor report interpretation, record the small literal incoming witness, and retain the complete B, X, physical Schur, and saved-factor identity gates as numerical acceptance. The existing dimension-driven factor checker already supports deficient rank. Adapting the previous nonsingular wall determinant report requires the 140 profile and minor-order interpretation, not a new rank algorithm.

## Memory

The unchanged limits are `300` seconds per stage, `8 GiB` resident memory, and `3 GiB` per array. All byte counts use four-byte native field entries.

| Object | Planned bytes |
| --- | ---: |
| B or its retained factor, \(4mn\) | 2300753576 |
| X, \(4mf\) | 1101655192 |
| S or its retained factor, \(4f^2\) | 1012130596 |
| Schur base arrays, \(2X+S\) | 3215440980 |
| B sparse support bound, `1852596` ten-byte records | 18525960 |
| D sparse support bound, both halves, `1607740` ten-byte records | 16077400 |
| D native entries, twelve bytes each | 19292880 |
| Schur base, D native entries, 3-GiB workspace, and 64-MiB miscellaneous reserve | 6523068196 |

The reserve-inclusive Schur estimate is about `6.075 GiB`. Sparse support counts are maxima before zero coefficients are removed. The workspace reserve is a planning allowance, not a proved library allocation bound; runtime resident-memory enforcement is still required. The largest observed Schur resident memory was `2764947456` bytes for 050 and `3678552064` bytes for 221.

## Time prediction

These are measured 050 and 221 timings followed by predictions for 140. Each prediction scales each completed pilot separately by the stated model, then takes the interval between those two extrapolations. This is a calibration range, not a statistical confidence interval.

| Stage | Measured 050 seconds | Measured 221 seconds | Predicted 140 seconds | Scaling model |
| --- | ---: | ---: | ---: | --- |
| B candidate factorization | 12.098 | 19.996 | 21.76–23.68 | \(m^2n-m^3/3\) |
| Complete B identity | 55.148 | 95.288 | 99.25–113.32 | \(m^2n\) |
| Saved-factor X solve | 4.725 | 8.836 | 8.48–10.27 | \(m^2f\) |
| Complete X identity | 4.137 | 7.524 | 8.65–9.71 | B support bound times \(f\) |
| Schur construction | 13.721 | 22.464 | 24.46–25.00 | \(mf^2\) |
| Schur candidate factorization | 5.885 | 10.088 | 10.43–10.74 | \(f^3\) |
| Complete physical Schur identity | 36.629 | 60.732 | 65.31–67.58 | \(mf^2\) |
| Complete saved Schur factor identity | 22.555 | 43.773 | 39.97–46.62 | \(f^3\) |

Measurements come from each pilot's `B-rank.json` (`rank_seconds`), `B-factor-identity.json`, `solve.json` (`solve_seconds`), `X-identity.json`, `schur.json`, `S-schur-identity.json`, and `S-factor-identity.json`. Identity entries use `total_seconds`. Schur construction sums `sparse_product_seconds`, `gemm_seconds`, and `symmetrize_and_write_seconds`; it excludes factorization and loading. The measured complete solve runtimes were `7.529` and `13.061` seconds, so the solve row is specifically the native solve operation.

The support model for X is approximate because the actual pivot restriction and zero coefficients affect work. The candidate models assume full row rank of B and near-full Schur rank; changing the latter from full rank to corank one is negligible in this estimate. Preparation, sparse construction, loading, manifest work, and launch overhead are not modeled by these rows. The estimates justify no increase in the `300`-second cap and no prediction is a type-140 observation.

## Disk guard

The table starts with an empty new case prefix. It includes the copied coefficient, all three basis files, the conservative sparse support bounds, B factor, X, S, saved S factor, and B/X/S order arrays. Four S arrays are retained: raw LAPACK row/column permutations and mathematical row/column gather orders. Incoming-vector, minor-order, JSON, log, and small temporary metadata are covered by a separate `64 MiB` allowance.

Stop on the first incomplete or nonzero identity check. Successful residual streams have zero bytes. At most one complete failed residual stream is retained, with ten bytes per possible nonzero entry; no dense zero residual is written.

| Stage | New normal bytes | Cumulative normal bytes | Possible failed residual bytes | Minimum free bytes before this stage |
| --- | ---: | ---: | ---: | ---: |
| Literal copy and selected basis | 1041760 | 1041760 | 0 | 17248019808 |
| B construction | 18525960 | 19567720 | 0 | 17265504008 |
| B factor | 2300753576 | 2320321296 | 0 | 19547731624 |
| B identity, including row/column order | 202140 | 2320523436 | 5751883940 | 22999064128 |
| Saved-factor solve X | 1101655192 | 3422178628 | 0 | 18348633240 |
| X identity, including actual P/F order | 132884 | 3422311512 | 2754137980 | 20001248912 |
| D construction | 16077400 | 3438388912 | 0 | 17263055448 |
| S and saved S factor, including four orders | 2024515704 | 5462904616 | 0 | 19271493752 |
| Physical Schur identity | 0 | 5462904616 | 2530326490 | 19777304538 |
| Saved S factor identity | 0 | 5462904616 | 2530326490 | 19777304538 |

Each last-column value equals that stage's new normal output plus its possible failed residual, `67108864` metadata bytes, and `17179869184` bytes of free reserve. It is checked against newly sampled filesystem free space before that stage. It covers that stage; the initial guard below covers the whole planned case.

The maximum stage-end raw footprint is the B check with a full failed residual: `8072407376` bytes. A launcher with exact sequential accounting could use the initial stage-aware requirement

```text
 8072407376 maximum stage-end raw footprint
+  67108864 metadata allowance
+17179869184 free reserve
=25319385424 bytes
```

Use the simpler conservative initial guard until such accounting is implemented:

```text
 5462904616 complete normal raw retention
+5751883940 largest possible failed residual
+  67108864 metadata allowance
+17179869184 free reserve
=28461766604 bytes
```

This is additional free space needed for 140. Accepted existing artifacts already reduce the reported free space and must be preserved.

## Remaining campaign

A read-only filesystem snapshot at `2026-10-20 10:38:29 UTC` recorded `55172632576` free bytes, or about `51.384 GiB`. The one-case conservative guard fits that snapshot. Shared free space must be sampled again before any launch.

After the accepted 050 and 221 cases, the remaining ten cases require the following raw storage under complete retention:

| Component | Remaining ten bytes |
| --- | ---: |
| B factor | 22448962936 |
| X | 10982814336 |
| S | 10527325520 |
| S factor | 10527325520 |
| B triplet | 144016620 |
| D triplet | 139641160 |
| Full source and row/column basis | 8009888 |
| B, X, and S order arrays | 5923056 |
| Shared coefficient binary, once | 233200 |
| **Normal raw retention** | **54784252236** |

Basis storage is \(16(m+n)\) bytes per case. Order storage is \(4m+8n+16f\) bytes per case. This table counts the common coefficient once; if each future adapter materializes a copy, nine additional copies add `2098800` bytes. Coefficient JSON copies fit within each case's metadata allowance.

The largest possible failed residual across these ten cases is still the type-005 B residual, `6150320640` bytes. Stopping at the first failed identity requires only one such stream across the proposed sequence:

```text
 54784252236 normal raw retention
+ 6150320640 one worst failed residual
+  671088640 ten 64-MiB metadata allowances
+17179869184 free reserve
=78785530700 bytes required
```

The shortfall against the snapshot is `23612898124` bytes, about `21.991 GiB`, before optional additional coefficient copies. Even normal raw retention alone would leave only `388380340` bytes of the snapshot, far below the reserve. Total raw retention for all twelve cases, including the two accepted cases, is approximately `63538936264` bytes and exceeds the earlier `55 GiB` cumulative undecic output cap.

Therefore 140 can be considered as a single case after its source and certificate path are ready. The ten-case retained campaign does not fit the present disk plan. This note performs no deletion, movement, compression, rerun, prime change, or coefficient change.
