# Retained archive source handoff

The standard lossless archive/restore supervisor and bounded first-copy plan are frozen. AST, CLI help, and metadata-only planning passed. Compression, decompression, raw-array reading, and raw-array hashing have not run. The first compressed-copy trial remains a separate parent-scheduled operation.

## Source

| File in `work/` | Bytes | SHA256 |
| --- | ---: | --- |
| `undecic-retained-archive.py` | 33855 | `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716` |
| `undecic-retained-archive-050-copy-plan-v2.json` | 4036 | `7a4889552810e9ef7d946e0bdc3c9e58cabc55af59ea17648ad7af5f8cf8e326` |

The earlier `undecic-retained-archive-050-copy-plan.json`, SHA256 `f91649dfb8c40f21f494ca4b8d79ba31cb742b13c894d083ae0d0570bb812cfe`, remains preserved. It references the earlier source and is superseded by `plan-v2`. The final implementation uses the requested aggregate resident-memory bound without imposing an unrelated virtual-address-space cap.

The [capacity plan](undecic-retained-compression-plan.md) now uses the parent-selected object path; its SHA256 is `56fe2a576bcfc9f04c2e54724865a5a60f0f46e09e76d3418ca705c2373e76b7`.

## Scope

The supervisor accepts exactly eight closed artifacts: B factor, X, S, and captured S factor for each of `050` and `221`. Immutable accepted aggregate certificates and their complete-identity reports bind every original logical path, byte count, and SHA256. Source, certificate, build, permutation, and residual files are outside this compression set.

Large objects go to `tmp/retained-archive/object/`. Small append-only catalog records go to `work/undecic-retained-archive/catalog/`. Frozen numerical wrappers keep their original input paths. Restore publishes the exact original bytes back to the original path before a future consumer runs.

The installed codec is the pinned Zstandard 1.5.7 executable. Compression uses standard raw-byte `.zst` frames, level 3, one thread, and the frame checksum. The supervisor also computes SHA256; it does not substitute a frame checksum for the accepted artifact hash.

## First copy

The first candidate is `050-B-factor`:

| Quantity | Value |
| --- | --- |
| Original | `tmp/undecic-pilot-050-B-factor.f32` |
| Original bytes | `1556521200` |
| Original SHA256 | `5a019ff6579bdde15c3967ec82ec66d467200f69b488c511f5ae46cf353bb8b9` |
| Compressed-output quota | `1623630064` bytes |
| Minimum physical free space before copy | `18804547824` bytes |
| Plan snapshot of free space | `49602146304` bytes |

Admission equals the output quota plus `16 GiB` free reserve and `1 MiB` receipt reserve. The quota is original bytes plus `64 MiB`; it is a stopping boundary, not a prediction of compressed size. Free space is measured again during the actual operation.

After the parent authorizes the single copy trial and the sole launcher has made the unit idle, run from the repository root:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-retained-archive.py copy \
    --artifact 050-B-factor \
    --operation-id copyonly-050-b-factor-01 \
    --expect-source-sha256 07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716 \
    --assert-unit-idle
```

The operation ID is exclusive and cannot be reused after either success or failure. The idle flag records the launcher's scheduling assertion. The supervisor also checks existing open file holders and takes advisory locks.

## Verification

The single `300`-second deadline covers metadata validation, input hashing, compression, independent decompression, publication, and receipt fsync. The supervisor monitors aggregate process RSS against `8 GiB`, enforces the output quota, and checks physical free space while writing.

1. Stream the original bytes into the compressor while computing their byte count and SHA256.
2. Require that input stream to match the immutable accepted original descriptor.
3. Fsync the completed pending compressed object.
4. Independently open that completed object and stream it through the decompressor. Hash and count both the compressed input and restored output.
5. Require the restored output to match the same immutable original descriptor and the compressed input to match the completed compression output.
6. Recheck original file identity and publish the verified compressed object with an atomic no-clobber hard link.
7. Write the exclusive verified catalog receipt. A failure preserves the original and all partial artifacts and records a separate failure receipt when possible.

The completed object retains its pending hard-link alias; the two names share one file allocation. The original remains present. A successful copy establishes byte preservation and a measured compressed size. It reclaims no raw-file space and admits no later campaign automatically.

## Restore

Restore requires an immutable verified copy receipt and its SHA256, a fresh operation ID, the current supervisor source pin, and an absent original logical path. It streams the compressed object to an exclusively created temporary neighbor of the original, verifies the compressed and raw hashes and counts, fsyncs, and publishes the original path atomically without overwriting another file. Its temporary hard-link alias remains retained.

The supervisor has no retirement, deletion, movement, or automatic retry operation. Retirement of a raw original remains separate from this source handoff and from the first copy trial.
