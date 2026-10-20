# Retained 050 B-factor copy result

The single authorized copy-only trial passed. The original remains unchanged and present. Standard Zstandard compression produced `254126067` bytes from `1556521200` original bytes: compressed/raw ratio **0.1632654069**, or **6.124996×** original/compressed.

The [verified receipt](undecic-retained-archive/catalog/copyonly-050-b-factor-01.verified.json), SHA256 `3d7afe0596463284b4ba2944360d645968a2462abf37a7ddc6ec0b8a1ea17e05`, binds the actual operation. The [bounded result record](undecic-retained-archive-050-copy-result.json), SHA256 `4b871ef61fc8ccaaec74d2d5fd1778d62533c2b91f95e2a17a6acedccd7928e7`, records its evidence and conditional storage arithmetic.

## Verification

| Item | Measured result |
| --- | --- |
| Operation | `copyonly-050-b-factor-01` |
| Original SHA256 | `5a019ff6579bdde15c3967ec82ec66d467200f69b488c511f5ae46cf353bb8b9` |
| Compressed SHA256 | `89f4f355dd54027cb03c916128783432cde06b357be3b1e8a7ed56279afeb938` |
| Compression | `4.029492` seconds |
| Independent completed-object decompression | `1.443571` seconds |
| Whole recorded stage | `5.759624` seconds |
| Peak sampled aggregate RSS | `43417600` bytes |
| Minimum recorded physical free space | `44516392960` bytes |

The compressor's original input and the independent decompressor's recovered output both matched the accepted original SHA256 and byte count. The compressed write and independent completed-object read also matched exactly. Both codec processes exited successfully; the original before/after fingerprint was identical.

The compressed object and retained pending alias are hard links to one file. The summary inspected small receipts and filesystem metadata; it did not rehash or reread either large file. No raw file was retired, so measured raw space reclaimed is **zero**. The nominal raw-minus-compressed difference, `1302395133` bytes, is not a realized capacity gain.

## Bounded projection

The copy receipt recorded `44516397056` free bytes before type-140 execution. Subtracting the type-140 normal raw bound, its `64 MiB` metadata allowance, and a `1 MiB` copy-receipt allowance gives a conditional post-140 free-space projection of `38985335000` bytes. This arithmetic assumes no other writes and does not assume a type-140 rank outcome.

The complete uncompressed remaining-nine guard is `73257616020` bytes. Against that conditional projection, the shortfall is `34272281020` bytes. The first proposed 230 case has a smaller initial guard of `27244716290` bytes, but actual admission requires a fresh measurement and the parent's case-specific GO after 140 closes.

Under the separately documented rolling-archive model, the same provisional baseline leaves at most `6412988116` bytes for the 36 future compressed arrays before any additional restoration reserve. Their sizes are unmeasured. This single B-factor ratio is not extrapolated to those objects.

The [storage plan](undecic-campaign-storage-plan.md) remains the admission contract. A fresh post-140 capacity observation is still required. No other copy, remaining-nine numerical case, or raw retirement is authorized by this result.
