# Undecic retained 140/230 retirement result

All eight explicitly authorized 140/230 raw paths were retired. Fresh stat checks find all eight originals absent and all eight compressed objects, their pending hard-link aliases, and the referenced small evidence present. The earlier 140/230 copy report remains an unchanged historical snapshot.

This report uses small receipt/source metadata and filesystem stats only. It reads or hashes no raw array or compressed object and performs no retirement, restore, compression, numerical stage, or process polling.

## Retirement

| Artifact | Nominal raw bytes unlinked | Compressed bytes preserved | Current original path |
| --- | ---: | ---: | --- |
| 140-B-factor | 2300753576 | 472660853 | Absent |
| 140-X | 1101655192 | 392839646 | Absent |
| 140-S | 1012130596 | 371720729 | Absent |
| 140-S-factor | 1012130596 | 371741053 | Absent |
| 230-B-factor | 2024329420 | 375822157 | Absent |
| 230-X | 989420520 | 330431472 | Absent |
| 230-S | 945931536 | 341495760 | Absent |
| 230-S-factor | 945931536 | 341039710 | Absent |
| **Total** | **10332282972** | **2997751380** | **8 of 8 absent** |

The exact set matches the root GO, the reviewed candidate, the closed copy snapshot, the aggregate retirement receipt, and all eight per-member unlink records. The receipt records a compressed-object hash check before each unlink; this summary checks those bindings and current stats without repeating data hashes. Pending aliases share the published objects’ device and inode, so they add no object payload. Current stat observations ran from `2026-10-20T11:58:42.671709+00:00` to `2026-10-20T11:58:42.678555+00:00`.

The receipt field `other_raw_members_preserved: false` means all eight requested set members were unlinked: the supervisor computes this field as `len(unlinked) != len(members)`. It does not claim that unnamed raw artifacts were deleted.

## Physical capacity

| Observation | Free bytes |
| --- | ---: |
| Receipt: before unlink | 31618293760 |
| Receipt: after all raw descriptors closed | 40453636096 |
| Receipt: final resource sample | 40545542144 |
| Parent-reported return sample | 40551297024 |
| Fresh `df -k` available bytes | 39972438016 |
| Fresh `disk_usage` free bytes | 39972438016 |

The receipt’s immediate observed increase is **8835342336 bytes**, while the nominal logical payload unlinked is `10332282972` bytes. Their difference is `1496940636` bytes. These are distinct observations; filesystem accounting and concurrent activity can affect free space. No nominal-equals-physical equality or single-cause attribution is assumed.

The fresh `df -k` sample completed at `2026-10-20T11:58:42.682643+00:00`. The separate `shutil.disk_usage(unit).free` sample at `2026-10-20T11:58:42.682709+00:00` is **39972438016 bytes** (`37.227234 GiB`) and is the baseline below. Root separately authorized single 131 before this snapshot; this report does not inspect or assert its execution state. Any 131 output already present is included in the live baseline. This timestamped observation is not a reservation, and actual stage admission must resample free space.

## Bounded projection

| Comparison | Bytes | Snapshot interpretation |
| --- | ---: | --- |
| Single-131 initial profile guard | 27705674572 | Signed margin `12266763444` |
| Full single-131 normal raw output | 5205829884 | Includes `1009744` preparation bytes |
| Metadata allowance | 67108864 | Charged in addition to normal raw output |
| Full normal output plus metadata | 5272938748 | No compression assumption |
| Projected free after full normal output and metadata | 34699499268 | Margin above free reserve `17519630084` |
| Largest single failed residual | 5252866640 | At most one complete failed residual |
| Full retained-case quota including metadata | 10525805388 | Normal output plus failed residual plus metadata |
| Projected free after full retained-case quota | 29446632628 | Margin above free reserve `12266763444` |

The initial guard is `5205829884 + 5252866640 + 67108864 + 17179869184 = 27705674572` bytes. These values come directly from `case.131.resource` and `common.limit` in the pinned campaign profile. The normal total is preparation plus the stage increments; the JSON includes every stage’s exact byte accounting. The profile also records a stage-aware initial bound of `24996832932` bytes, while this comparison uses the more conservative `27705674572`-byte initial guard.

The projection charges the full 131 output budget even if some 131 output already exists. It adds no nominal retirement gain to the observed baseline and assumes no future compression ratio. Root’s independent single-131 authorization remains separate from this capacity report.

## Source

| Pinned record/source | Bytes | SHA256 |
| --- | ---: | --- |
| [retirement_receipt](undecic-retained-archive/catalog/retire-140-230-eight-01.verified.json) | 36268 | `eaa2576a58f849192874aadfb55633627d99a547ad769fd2437a3d02097928ef` |
| [root_go](undecic-retained-archive-v2-140-230-root-go.json) | 8971 | `ddf638d04f9d5987e7df73ec6d0d46b9f76884e41b13ee8e44d33f27f9319cae` |
| [supervisor](undecic-retained-archive-v2.py) | 38295 | `90a2f34c9566837649f8aeb0513c9f37b9d58a7615fed6643ad705bea7e9bc34` |
| [frozen_v1](undecic-retained-archive.py) | 33855 | `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716` |
| [preflight_receipt](undecic-retained-archive/catalog/retire-140-230-eight-01.preflight.json) | 28922 | `c2c088cd2453ced0463977a1052bad1842e054bfce79b41febeb415ed0607d13` |
| [candidate](undecic-retained-archive-v2-140-230-retirement-candidate.json) | 23606 | `5426c3042da56b8fc89ff3486f6269dcddb20d45d7f17123eef1aab30f6beeea` |
| [started_receipt](undecic-retained-archive/catalog/retire-140-230-eight-01.started.json) | 1350 | `e04cb0e017e3715363ab99f3a4999204f24c5c4a599be7f0d32cba00901de8ee` |
| [eight_copy_result_json](undecic-retained-archive-140-230-copy-result.json) | 64212 | `aed6b6e0d557a7a09841728488a2339b7a96f5dff3656d6f93bbfd05d3ae6453` |
| [eight_copy_result_markdown](undecic-retained-archive-140-230-copy-result.md) | 5980 | `7224684546f91261403f3459b3b01ed307db054c625c9ca29b3cdf0bbba6df24` |
| [campaign_profile](undecic-campaign-profile.json) | 46466 | `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648` |
| [type140_copy_plan](undecic-retained-archive-v2-140-copy-plan.json) | 18035 | `b1e2da358304ba24e7abcb797b29ea28720963053e7c709001748cee0b95c5ed` |
| [type140_admission](undecic-retained-archive-v2-140-admission.json) | 11421 | `c9ed3a8a9e8b79115169b2e11afa6fe7163ccdeccef4a8ed16890aa7bfce7a7f` |
| [type230_copy_plan](undecic-retained-archive-v2-230-copy-plan.json) | 17940 | `b2af962b2df351940f560c76f14bf916314270bc3da77ac91f427a30f268a929` |
| [type230_admission](undecic-retained-archive-v2-230-admission.json) | 11420 | `c65601cac58b5b87e53f3880bd9f61c1714dfa05f21f18cfac149c5179fa1bb5` |
| [storage_plan](undecic-campaign-storage-plan.md) | 19141 | `744ce80dab36e0ea59826f9fdedf14c1b7bea7a4821351728a1c03bf49c7241e` |

The [JSON result](undecic-retained-archive-140-230-retirement-result.json) is `68611` bytes, SHA256 `251580099f1a9d47f892a18968382feb3048a544236ed33b0ceba0cd368d4b48`. It contains all per-member copy/admission/intent/retired receipt pins, current stat observations, the raw `df` output, and exact projection values.
