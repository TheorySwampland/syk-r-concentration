# Undecic retained eight-copy result

All eight v1 copy receipts are closed and consistent with their explicit source and queue bindings. This metadata summary confirms that every raw original remains present. **Raw space reclaimed is zero.** The original one-copy result is preserved.

This summary reads small JSON/source documents and stats the original, compressed-object, and pending-alias paths. It does not read or rehash an array or compressed object, run a codec, repeat a numerical gate, or retire a raw file. Current stat agreement is not a new content-hash verification.

## Receipt

For every receipt, the recorded compression input and independent decompression output have the same SHA256 and byte count as the accepted raw descriptor. The recorded compressed write and independent compressed read likewise match the published object descriptor. Both codec exits are zero; original before/after fingerprints are equal; current original stats match the recorded after-fingerprint. All eight pending aliases share their published object’s device and inode.

Each exact compression ratio is the displayed compressed byte count divided by the displayed raw byte count. The decimal ratios below are rounded; the [JSON result](undecic-retained-archive-eight-copy-result.json) records both directions as exact fractions.

| Artifact and verified receipt | Raw bytes | Compressed bytes | Compressed/raw | Raw/compressed |
| --- | ---: | ---: | ---: | ---: |
| [050-B-factor](undecic-retained-archive/catalog/copyonly-050-b-factor-01.verified.json) | 1556521200 | 254126067 | 0.163265407 | 6.124996221 |
| [050-X](undecic-retained-archive/catalog/copyonly-050-x-01.verified.json) | 747687600 | 247196463 | 0.330614635 | 3.024669491 |
| [050-S](undecic-retained-archive/catalog/copyonly-050-s-01.verified.json) | 691164100 | 253826231 | 0.367244524 | 2.722981377 |
| [050-S-factor](undecic-retained-archive/catalog/copyonly-050-s-factor-01.verified.json) | 691164100 | 253010518 | 0.366064322 | 2.731760345 |
| [221-B-factor](undecic-retained-archive/catalog/copyonly-221-b-factor-01.verified.json) | 2064269124 | 354304229 | 0.171636646 | 5.826261600 |
| [221-X](undecic-retained-archive/catalog/copyonly-221-x-01.verified.json) | 1011007008 | 332261691 | 0.328644301 | 3.042803415 |
| [221-S](undecic-retained-archive/catalog/copyonly-221-s-01.verified.json) | 970447104 | 349528557 | 0.360172703 | 2.776445828 |
| [221-S-factor](undecic-retained-archive/catalog/copyonly-221-s-factor-01.verified.json) | 970447104 | 344130533 | 0.354610294 | 2.819997097 |
| **Total: eight exact objects** | **8702707340** | **2388384289** | **0.274441527** | **3.643763435** |

The eight originals and eight unique compressed objects retain `11091091629` logical payload bytes together. Eight retained pending names are hard-link aliases and add zero distinct object payload bytes. The observed ratios apply only to these eight objects; they are not extrapolated to future arrays.

## Capacity

A fresh `shutil.disk_usage(unit).free` observation at `2026-10-20T11:34:50.115204+00:00` gives **F0 = 36291149824 bytes** (`33.798767 GiB`). Existing originals, objects, and 140 output already consume space in this baseline. The 230 preparation manifest was absent at this observation. Shared free space must be sampled again at actual stage admission.

| Bound | Bytes | Consequence at this snapshot |
| --- | ---: | --- |
| Single 230 conservative initial guard | 27244716290 | Fits; signed margin `9046433534` |
| Single 230 normal raw plus 64-MiB metadata | 5004023556 | Projected free after this bound: `31287126268` |
| Entire remaining-nine raw guard | 73257616020 | Shortfall `36966466196` |
| Conditional future compressed budget before extra restore | 3718802940 | `C <= F0 - 32572346884 - T_extra` |

The 230 initial guard already includes normal raw `4936914692`, one possible full failed residual `5060823550`, metadata `67108864`, and the 16-GiB free reserve `17179869184`. The residual allowance is not an additional uncounted future charge. The normal-output projection assumes no failed residual; a failure still consumes its reserved bound and stops progression.

The conditional rolling bound is a planning inequality, not admitted capacity or a compression forecast. It assumes relevant raw retirements have been separately authorized and completed. No retirement is authorized here, and all eight originals remain. Unknown future compressed sizes and any additional retained raw or transitive restore remain explicit costs.

## Source

| Pinned metadata/source | Bytes | SHA256 |
| --- | ---: | --- |
| [supervisor](undecic-retained-archive.py) | 33855 | `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716` |
| [copy_queue](undecic-retained-archive-copy-queue.json) | 8167 | `a60ec784db1465c51b8fae142af6215777dd75cb69d9787a3ce832dac85e0ba4` |
| [storage_plan](undecic-campaign-storage-plan.md) | 19141 | `744ce80dab36e0ea59826f9fdedf14c1b7bea7a4821351728a1c03bf49c7241e` |
| [first_copy_plan](undecic-retained-archive-050-copy-plan-v2.json) | 4036 | `7a4889552810e9ef7d946e0bdc3c9e58cabc55af59ea17648ad7af5f8cf8e326` |
| [campaign_profile](undecic-campaign-profile.json) | 46466 | `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648` |
| [previous_one_copy_result_json](undecic-retained-archive-050-copy-result.json) | 5336 | `4b871ef61fc8ccaaec74d2d5fd1778d62533c2b91f95e2a17a6acedccd7928e7` |
| [previous_one_copy_result_markdown](undecic-retained-archive-050-copy-result.md) | 3159 | `9f1418c39bc469f8a55e2e59468501dc15228632e918f19ccf3bc37ada4445c3` |

The complete JSON summary is `55330` bytes with SHA256 `5d2c410e077b18e38c23694bbc1627b2db43e444cfdfca5fb839b11ee4560c5b`. It pins all eight verified receipts and their started records, preserves the accepted identity/certificate references, and records the current stat observations and exact ratio fractions.

## Scope

Root authorization names only the next single case **230**, after the seven queued copies are closed. It does not authorize the other eight remaining numerical cases or any raw retirement. This report launches no operation and supplies no batch admission.
