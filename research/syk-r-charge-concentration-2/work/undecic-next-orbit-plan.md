# Undecic next-orbit plan

Status: source and metadata planning only. Type `221` is the selected next pilot; type `140` is the secondary information target. No type-221 preparation, physical construction, factorization, or numerical check was run for this note. There is no commitment to an eleven-case batch.

The coordinator has accepted the complete type-050 chain, including the physical Schur identity and independent residual factor identity: residual rank `13145`, wall rank `41585`, raw nullity `0`, residual determinant `32`, and wall determinant `128` modulo `251`. The [050 acceptance certificate](undecic-pilot-050-certificate.json) owns that result. Every rank candidate for the other eleven canonical types remains **unavailable**.

## Fixed input

All future cases use the same archived coefficient over `F_251`; there is no new coefficient draw and no other prime. Its binary SHA-256 is:

```text
fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9
```

The binary contains `23320` packed little-endian `<QH>` records, including `97` zero residues. Its original seed `202610200351211251` is historical provenance, not an instruction to regenerate the form. The durable source is the [archived 050 input](undecic-pilot-050-input/archive.json), including literal binary and JSON copies.

The new [221 preparation adapter](undecic-pilot-221-prepare.py) copies those bytes exactly and enumerates only the degree-twelve character pair `8768,12297` with the existing 17/18 meet-in-the-middle basis helper. It fixes coordinate `1`, ambient dimension `35`, source degree `12`, coefficient degree `11`, and prime `251`. Its selected source dimension is `48030`, split into `16227` rows and `31803` columns.

The adapter has one argument:

```sh
uv run --no-project python <unit>/work/undecic-pilot-221-prepare.py --output-prefix <unit>/tmp/undecic-pilot-221
```

This is a launcher handoff, not an instruction to execute preparation during this source-only task. The manifest remains compatible with `undecic-star-preparation-v1`. Its `coefficient_reuse` object records `mode="literal_copy"`, `no_random_draws=true`, both archived coefficient descriptors, the origin manifest, and historical seed/sampling metadata. The copied binary and JSON digests must equal their archive digests.

The actual adapter digest is `preparation_script_sha256` in the new manifest and `source_file.preparation_script`; the old helper is separately identified by `basis_helper_sha256` and `source_file.basis_helper`. The frozen constructor's flat `preparation_script_sha256` still identifies its historical helper. A case wrapper must use the embedded preparation manifest to identify the new adapter, and preserve both hashes.

## Selection

Write `m=dim W`, `n=dim U`, and `f=n-m`; `f` is the direct Schur dimension only if the actual B has full row rank. All sizes below are exact counts from the [resource record](undecic-star-resource-plan.json). The two work columns are predictions relative to accepted `050`, using dense arithmetic models

\[
F_B=m^2n-\frac{m^3}{3},
\qquad
F_S=\frac{2f^3}{3}.
\]

These ratios estimate candidate B and residual factor work. They are not measured times or rank evidence.

| Type | Coordinate | m | n | f | B bytes | S bytes | B work / 050 | S factor work / 050 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `221` | 1 | 16227 | 31803 | 15576 | 2064269124 | 970447104 | 1.52 | 1.66 |
| `140` | 1 | 17314 | 33221 | 15907 | 2300753576 | 1012130596 | 1.80 | 1.77 |
| `230` | 15 | 16085 | 31463 | 15378 | 2024329420 | 945931536 | 1.48 | 1.60 |
| `122` | 8 | 16434 | 32582 | 16148 | 2141810352 | 1043031616 | 1.60 | 1.85 |
| `131` | 8 | 16292 | 32242 | 15950 | 2101146656 | 1017610000 | 1.56 | 1.79 |
| `032` | 1 | 16652 | 33031 | 16379 | 2200128848 | 1073086564 | 1.67 | 1.93 |
| `113` | 1 | 16872 | 33130 | 16258 | 2235877440 | 1057290256 | 1.71 | 1.89 |
| `023` | 1 | 16794 | 33371 | 16577 | 2241730296 | 1099187716 | 1.71 | 2.01 |
| `041` | 1 | 17685 | 33999 | 16314 | 2405089260 | 1064586384 | 1.92 | 1.91 |
| `014` | 1 | 17232 | 33919 | 16687 | 2337968832 | 1113823876 | 1.83 | 2.05 |
| `005` | 0 | 17856 | 34444 | 16588 | 2460128256 | 1100646976 | 1.99 | 2.01 |

Type `221` gives the best immediate information/cost tradeoff: it adds both zero-character and O-character regions to the `050` baseline. Its modeled B factor cost is only about 3% above the cheapest remaining type `230`, and its residual factor cost is about 4% above it. Type `230` is the cheaper fallback if runtime or allocation headroom becomes tight.

Type `140` is the secondary target because it is the cheaper of the two incoming-dimension-one cases. Its desired generic raw nullity is one, rather than zero. Its selected coordinate avoids the known incoming-coordinate left-kernel obstruction. Type `041` probes the other incoming case and has odd `m`, so its determinant lift uses the minus sign in `(-1)^m`.

After those probes, `122` and `113` extend the number of O regions at moderate cost. The large `014` and `005` cases test the four- and five-O regimes. Their larger orbit multiplicities measure generic orbit coverage, not an established rank of every orbit member for the unchanged literal coefficient. No remaining case has a rank candidate or acceptance certificate.

## Runtime prediction

The 050 calibration supplied by the coordinator is: candidate B rank work `12.09796587` seconds; complete B factor check `55.14786825` seconds; saved-factor solve `4.724855333` seconds; complete X check `4.137434333` seconds; Schur construction `13.720799664` seconds; candidate S rank work `5.884807208` seconds; physical S check `36.629448333` seconds; and independent S factor check `22.555085709` seconds. The candidate arithmetic timings exclude load overhead. Checker totals include their recorded native preparation.

For `221`, the following are **predictions**, not measurements:

| Stage | Work model | Relative to 050 | Predicted seconds |
| --- | --- | ---: | ---: |
| B candidate factor | `m²n-m³/3` | 1.52 | 18.4 |
| Complete B factor identity | `m²n` | 1.51 | 83.5 |
| Saved-factor solve | `m²f` | 1.54 | 7.3 |
| Complete X identity | `B support bound × f` | 1.62 | 6.7 |
| Schur construction | `mf²` | 1.60 | 22.0 |
| S candidate factor | `f³` | 1.66 | 9.8 |
| Physical Schur identity | `mf²` | 1.60 | 58.7 |
| Complete S factor identity | `f³` | 1.66 | 37.5 |

The X estimate uses the support upper bound before zero coefficients and pivot restriction, so it is only a rough throughput model. Across all eleven remaining cases, these models predict complete B checks of approximately 81–109 seconds, physical S checks of 57–73 seconds, and independent S factor checks of 36–46 seconds. No time cap is increased on the strength of these estimates. Every stage remains limited to 300 seconds.

All planned B, X, Y, and S arrays remain below 3 GiB. The largest B is `2460128256` bytes; the largest S is `1113823876` bytes. The reserve-inclusive planned Schur peak ranges from `6230467024` to `6774002624` bytes, below the 8-GiB runtime cap. The 221 planned Schur peak is `6297635728` bytes. These reserve calculations are planning estimates; the runtime RSS check remains mandatory.

## Incremental disk budget

The next table gives type-221 incremental raw storage from an empty new case prefix. It includes the exact copied coefficient binary, all three basis files, conservative sparse B/D bounds, B factor, X, S, retained S factor, and explicit B/X/S permutation arrays. JSON, logs, and temporary order metadata receive a separate 64-MiB allowance.

The retention rule is to stop on the first incomplete or nonzero identity check. Successful residual streams are empty. At most one complete failed residual stream is retained; no dense zero residual matrix is written.

| Stage | New normal raw bytes | Cumulative normal raw bytes | Possible failed residual bytes |
| --- | ---: | ---: | ---: |
| Literal copy and selected basis | 1001680 | 1001680 | 0 |
| B construction | 14659540 | 15661220 | 0 |
| B factor | 2064269124 | 2079930344 | 0 |
| B identity, including row/column orders | 192120 | 2080122464 | 5160672810 |
| Saved-factor solve X | 1011007008 | 3091129472 | 0 |
| X identity, including actual P/F order | 127212 | 3091256684 | 2527517520 |
| D construction | 14033560 | 3105290244 | 0 |
| S and retained S factor, including four factor order arrays | 1941143424 | 5046433668 | 0 |
| Physical Schur identity | 0 | 5046433668 | 2426117760 |
| S factor identity | 0 | 5046433668 | 2426117760 |

The largest possible stage-end raw footprint is `7472551428` bytes. Adding 64 MiB for text and 16 GiB of free reserve gives a minimum incremental stage-aware preflight of:

```text
7472551428 + 67108864 + 17179869184 = 24719529476 bytes
```

The simpler conservative guard, consistent with the original pilot's complete-retention-plus-largest-failure accounting, is:

```text
5046433668 + 5160672810 + 67108864 + 17179869184 = 27454084526 bytes
```

Use the conservative guard for the one-case launcher unless its exact stage accounting is implemented. These are additional-free-space requirements for the new case. Existing accepted artifacts already reduce the filesystem's reported free space and must not be counted as free capacity.

## Cumulative retention

A read-only `df -k` snapshot at approximately `2026-10-20 10:13 UTC` reported `59298516` KiB, or `60721680384` bytes (`56.551472` GiB), available on the research filesystem. Free space is shared with other work and must be sampled again before any actual launch.

The remaining eleven cases require the following raw retention, using every conservative B/D support bound and retaining every residual factor:

| Raw component | Remaining eleven bytes |
| --- | ---: |
| B factor | 24513232060 |
| X | 11993821344 |
| S | 11497772624 |
| S factor | 11497772624 |
| B triplet | 158676160 |
| D triplet | 153674720 |
| Full source and row/column basis | 8778368 |
| B, X, and S order arrays | 6491604 |
| Shared coefficient binary, once | 233200 |
| **Normal raw retention** | **59830452704** |

The basis contribution is `16(m+n)` bytes per case. The retained permutation contribution is `4m+8n+16f` bytes per case: B row and column orders, the actual solve P/F order, and four S arrays comprising raw LAPACK row/column permutations and mathematical row/column gather orders. A Schur identity checker reuses the X order. Temporary copies and the existing 050 capture archive's duplicate order metadata fit within the text allowance.

The table counts the common coefficient binary once, as requested. The current 221 adapter materializes one byte-identical copy. If future adapters also materialize separate copies, add `233200` bytes for each additional copy beyond the first; ten extra copies add only `2332000` bytes, but should still be recorded. Coefficient JSON copies are covered by the text allowance.

One worst failed full residual, across the entire future sequence rather than one per case, is the `005` B check: `6150320640` bytes. Reserving 64 MiB of text per new case and one 16-GiB free reserve gives:

```text
59830452704 normal raw
+ 6150320640 one worst failed residual
+  738197504 eleven 64-MiB text allowances
+17179869184 free reserve
=83898840032 bytes required
```

This exceeds the free-space snapshot by `23177159648` bytes (`21.585412` GiB). Even the normal new raw retention alone is `55.721451` GiB, leaving less than 1 GiB of the observed free space. Full raw retention of all twelve cases, including already accepted 050, is approximately `63538936264` bytes (`59.175` GiB), above the earlier 55-GiB cumulative undecic output cap.

Therefore the remaining eleven cases do not fit the current disk plan. No deletion, movement, or compression was performed. Future planning may examine standard lossless compression of closed accepted artifacts, with the original uncompressed SHA-256 retained and verified after decompression. No compression ratio is assumed, and no archive operation is authorized by this note.

## Launch gate

Type `221` remains a single-case handoff. Its preparation and numerical sequence awaits the coordinator's go-ahead; subsequent authorized stages then proceed through their dependency gates. The launcher requires unchanged literal coefficient/archive provenance, the fixed dimensions and coordinate, a fresh prefix, and a passing disk guard. It must retain the accepted 050 chain, preserve completed artifacts on a stop, and accept ranks only after complete independent identities. A failed or timed-out stage does not trigger a coefficient change, prime change, deletion, or automatic rerun.
