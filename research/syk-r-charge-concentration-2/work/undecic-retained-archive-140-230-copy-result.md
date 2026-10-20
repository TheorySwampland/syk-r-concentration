# Undecic 140/230 retained-copy result

All eight actual v2 copies for 140 and 230 are closed and agree with their explicit copy plans, admission descriptors, and pinned archive sources. Every raw original remains present with the fingerprint recorded after copying. **These copies reclaimed zero raw bytes.**

This is a metadata/stat summary for exact retirement-candidate review. It reads or hashes no large array or compressed object, executes no codec or numerical work, and performs no process polling.

## Copy

| Artifact and verified receipt | Raw bytes retained | Compressed bytes | Compressed/raw | Raw/compressed |
| --- | ---: | ---: | ---: | ---: |
| [140-B-factor](undecic-retained-archive/catalog/copyonly-140-b-factor-01.verified.json) | 2300753576 | 472660853 | 0.205437409 | 4.867662641 |
| [140-X](undecic-retained-archive/catalog/copyonly-140-x-01.verified.json) | 1101655192 | 392839646 | 0.356590382 | 2.804338114 |
| [140-S](undecic-retained-archive/catalog/copyonly-140-s-01.verified.json) | 1012130596 | 371720729 | 0.367265579 | 2.722825275 |
| [140-S-factor](undecic-retained-archive/catalog/copyonly-140-s-factor-01.verified.json) | 1012130596 | 371741053 | 0.367285659 | 2.722676411 |
| [230-B-factor](undecic-retained-archive/catalog/copyonly-230-b-factor-01.verified.json) | 2024329420 | 375822157 | 0.185652668 | 5.386402537 |
| [230-X](undecic-retained-archive/catalog/copyonly-230-x-01.verified.json) | 989420520 | 330431472 | 0.333964644 | 2.994328942 |
| [230-S](undecic-retained-archive/catalog/copyonly-230-s-01.verified.json) | 945931536 | 341495760 | 0.361015303 | 2.769965683 |
| [230-S-factor](undecic-retained-archive/catalog/copyonly-230-s-factor-01.verified.json) | 945931536 | 341039710 | 0.360533186 | 2.773669776 |
| **140 subtotal** | **5426669960** | **1608962281** | **0.296491641** | **3.372776369** |
| **230 subtotal** | **4905613012** | **1388789099** | **0.283102050** | **3.532295160** |
| **Eight-object total** | **10332282972** | **2997751380** | **0.290134464** | **3.446677747** |

Ratios apply only to these exact objects. The displayed decimals are rounded; the [JSON result](undecic-retained-archive-140-230-copy-result.json) records exact fractions in both directions. No ratio is extrapolated to another case.

All eight receipts record zero codec exits, matching raw SHA256/counts for compression input and independent decompression output, and matching compressed SHA256/counts for write and independent read. Original before/after fingerprints are equal, and current stats match the recorded after-fingerprints. Current stats establish presence and fingerprint agreement; they do not repeat content-hash verification.

The eight originals plus eight unique compressed objects retain `13330034352` logical payload bytes. All eight pending aliases share their published objects’ device and inode and add no distinct object payload. Accepted certificate and identity metadata remain present at their recorded lengths.

## Capacity snapshot

This snapshot was taken **during parent-authorized 122 execution**, not at an idle or post-122 boundary. The `df -k` observation completed at `2026-10-20T11:52:36.927428+00:00` with `31634853888` available bytes. A separate `shutil.disk_usage(unit).free` sample at `2026-10-20T11:52:36.927462+00:00` reported **31634853888 bytes** (`29.462254 GiB`).

122 output can change available space during and after these samples. Existing raw originals and archive objects already consume space in this baseline. No nominal retirement gain has been added, and this live snapshot is not a reservation or an admission decision.

## Source

| Pinned metadata/source | Bytes | SHA256 |
| --- | ---: | --- |
| [supervisor_v2](undecic-retained-archive-v2.py) | 38295 | `90a2f34c9566837649f8aeb0513c9f37b9d58a7615fed6643ad705bea7e9bc34` |
| [frozen_v1](undecic-retained-archive.py) | 33855 | `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716` |
| [type140_copy_plan](undecic-retained-archive-v2-140-copy-plan.json) | 18035 | `b1e2da358304ba24e7abcb797b29ea28720963053e7c709001748cee0b95c5ed` |
| [type140_group_preflight](undecic-retained-archive-v2-140-copy-group-preflight.json) | 297 | `30e83cfad4f8af5aef386cb6f99fb680fc209b6bcae05f12b3aaae1b5dcfe8d8` |
| [type230_copy_plan](undecic-retained-archive-v2-230-copy-plan.json) | 17940 | `b2af962b2df351940f560c76f14bf916314270bc3da77ac91f427a30f268a929` |
| [type230_group_preflight](undecic-retained-archive-v2-230-copy-group-preflight.json) | 297 | `ca400bbb0327802f6ead4fbb8df88d7d59434abab3000f9a0902b8697987a381` |
| [campaign_profile](undecic-campaign-profile.json) | 46466 | `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648` |
| [storage_plan](undecic-campaign-storage-plan.md) | 19141 | `744ce80dab36e0ea59826f9fdedf14c1b7bea7a4821351728a1c03bf49c7241e` |
| [type122_preparation_run](undecic-pilot-122-preparation-run.json) | 1187 | `16961bd8321d79f8995e54478acca9c7b49e0b5549bb89c24cff69c825c997b6` |
| [type122_input_archive](undecic-pilot-122-input/archive.json) | 3012 | `427bba065277cd5b39c8c4cb367b3b5b9fe01a8cdea02ad019a4b722dae18cd1` |
| [type140_admission](undecic-retained-archive-v2-140-admission.json) | 11421 | `c9ed3a8a9e8b79115169b2e11afa6fe7163ccdeccef4a8ed16890aa7bfce7a7f` |
| [type230_admission](undecic-retained-archive-v2-230-admission.json) | 11420 | `c65601cac58b5b87e53f3880bd9f61c1714dfa05f21f18cfac149c5179fa1bb5` |

The complete JSON summary is `64212` bytes, SHA256 `aed6b6e0d557a7a09841728488a2339b7a96f5dff3656d6f93bbfd05d3ae6453`. It pins all eight verified and started receipts and records their exact ratios, original/object descriptors, preserved aliases, accepted metadata references, and current stat observations.

## Boundary

The exact retirement candidate is authored separately. This report performs and authorizes no retirement or later numerical case. Any later action remains subject to root’s exact-set review and fresh operation-specific checks.
