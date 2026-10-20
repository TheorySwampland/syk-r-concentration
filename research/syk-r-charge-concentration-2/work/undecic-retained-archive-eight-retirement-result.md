# Undecic retained eight-retirement result

All eight explicitly authorized 050/221 raw paths were retired. Fresh stat checks find all eight originals absent and all eight compressed objects, their pending hard-link aliases, and the referenced small evidence present. The earlier eight-copy report remains an unchanged historical snapshot.

This report uses small receipt/source metadata and filesystem stats only. It reads or hashes no raw array or compressed object and performs no retirement, restore, compression, numerical stage, or process polling.

## Retirement

| Artifact | Nominal raw bytes unlinked | Compressed bytes preserved | Current original path |
| --- | ---: | ---: | --- |
| 050-B-factor | 1556521200 | 254126067 | Absent |
| 050-X | 747687600 | 247196463 | Absent |
| 050-S | 691164100 | 253826231 | Absent |
| 050-S-factor | 691164100 | 253010518 | Absent |
| 221-B-factor | 2064269124 | 354304229 | Absent |
| 221-X | 1011007008 | 332261691 | Absent |
| 221-S | 970447104 | 349528557 | Absent |
| 221-S-factor | 970447104 | 344130533 | Absent |
| **Total** | **8702707340** | **2388384289** | **8 of 8 absent** |

The exact set matches the root GO, the reviewed candidate, the closed eight-copy snapshot, the aggregate retirement receipt, and all eight per-member unlink records. The retirement receipt records a compressed-object hash check before each unlink; this summary checks those recorded bindings and current stats without repeating the data hashes. Pending aliases still share the published objects’ device and inode, so they are not additional objects.

## Physical capacity

| Observation | Free bytes |
| --- | ---: |
| Receipt: before unlink | 31322423296 |
| Receipt: after all raw descriptors closed | 39110434816 |
| Receipt: final resource sample | 39754207232 |
| Parent-reported return sample | 39762006016 |
| Fresh `df -k` available bytes | 38416568320 |
| Fresh `disk_usage` free bytes | 38416568320 |

The receipt’s immediate observed increase is **7788011520 bytes**, while the nominal logical payload unlinked is `8702707340` bytes. The difference is `914695820` bytes. Later free-space samples are distinct observations; filesystem accounting and concurrent activity can affect them. No nominal-equals-physical equality or single-cause attribution is assumed.

The fresh `df -k` sample completed at `2026-10-20T11:46:49.355289+00:00`. The separate `shutil.disk_usage(unit).free` sample at `2026-10-20T11:46:49.355306+00:00` is **38416568320 bytes** (`35.778217 GiB`) and is the baseline for the following bounds. Actual operation admission must resample free space.

## Bounded projection

| Comparison | Bytes | Snapshot result |
| --- | ---: | --- |
| Full 140 four-copy initial guard | 22876023176 | Signed margin `15540545144` |
| Full 140 compressed-output quota | 5695105416 | No compression-ratio assumption |
| Free after full quota plus receipt allowance | 32720414328 | Charges the full quota even if copying has already begun |
| Potential single-122 initial profile guard | 27919689976 | Current signed margin `10496878344` |
| 122 margin after full 140 quota and receipt allowance | 4800724352 | Fits this conservative comparison |

The 140 group guard is `5695105416` output quota + `1048576` receipt allowance + `17179869184` free reserve = `22876023176` bytes. Its existing raw originals are already in the live baseline and remain retained by this projection. The 122 guard comes directly from the pinned campaign profile. This comparison grants no 122 execution authorization; root controls any 140 copy launch separately.

## Source

| Pinned record/source | Bytes | SHA256 |
| --- | ---: | --- |
| [retirement_receipt](undecic-retained-archive/catalog/retire-050-221-eight-01.verified.json) | 36233 | `7ad3686837159ebc0f8f2e85a30365388116027791537254e144349f01b87698` |
| [root_go](undecic-retained-archive-v2-eight-root-go.json) | 8974 | `63264468337f4a6b589d7851882e074a5d94a80dd9a80c4175a479993191d5de` |
| [supervisor](undecic-retained-archive-v2.py) | 38295 | `90a2f34c9566837649f8aeb0513c9f37b9d58a7615fed6643ad705bea7e9bc34` |
| [frozen_v1](undecic-retained-archive.py) | 33855 | `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716` |
| [candidate](undecic-retained-archive-v2-eight-retirement-candidate.json) | 23535 | `f268f729484edd1401e9ac32775eecdb83ad732cd1971563422d5fc709fa7ace` |
| [preflight_receipt](undecic-retained-archive/catalog/retire-050-221-eight-01.preflight.json) | 28890 | `0f08947f18ec5683500705fcfb658dbeb878c648508fa1b793e01367895fb092` |
| [started_receipt](undecic-retained-archive/catalog/retire-050-221-eight-01.started.json) | 1351 | `ed3833a17c9ef1a159b8963a31a825e1d28c6919173076d3950f7dfb7cc99fee` |
| [eight_copy_result_json](undecic-retained-archive-eight-copy-result.json) | 55330 | `5d2c410e077b18e38c23694bbc1627b2db43e444cfdfca5fb839b11ee4560c5b` |
| [eight_copy_result_markdown](undecic-retained-archive-eight-copy-result.md) | 6175 | `d123f078ab87639a69428812fd4eade2d53657bc49279828dae2cad54dfd1b32` |
| [type140_copy_plan](undecic-retained-archive-v2-140-copy-plan.json) | 18035 | `b1e2da358304ba24e7abcb797b29ea28720963053e7c709001748cee0b95c5ed` |
| [campaign_profile](undecic-campaign-profile.json) | 46466 | `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648` |
| [storage_plan](undecic-campaign-storage-plan.md) | 19141 | `744ce80dab36e0ea59826f9fdedf14c1b7bea7a4821351728a1c03bf49c7241e` |
| [copy_queue](undecic-retained-archive-copy-queue.json) | 8167 | `a60ec784db1465c51b8fae142af6215777dd75cb69d9787a3ce832dac85e0ba4` |

The [JSON result](undecic-retained-archive-eight-retirement-result.json) is `59821` bytes, SHA256 `08c742ef81aa0ef472c6f3f081d3cddeace66fbc0206b26fd53a91d09b109940`. It contains all per-member copy/admission/intent/retired receipt pins, current stat observations, the raw `df` output, and exact projection values.
