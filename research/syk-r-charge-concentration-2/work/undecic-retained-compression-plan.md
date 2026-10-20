# Retained artifact compression plan

Status: source-only plan, 2026-10-20. No compression, deletion, move, large-file hash, array read, or numerical rerun was performed. Inventory used certificate/resource JSON, filesystem metadata, and codec help/version output.

## Inventory

At 2026-10-20 10:40:21 UTC, filesystem free space was **55,149,477,888 bytes (51.362 GiB)**. This is a snapshot, not a launch allowance. Existing 050 and 221 certificates are closed and accepted; their large raw files remain under the unit's `tmp/` directory.

| Case | B factor | X | S | Captured S factor | Total bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 050 | 1,556,521,200 | 747,687,600 | 691,164,100 | 691,164,100 | 3,686,537,000 |
| 221 | 2,064,269,124 | 1,011,007,008 | 970,447,104 | 970,447,104 | 5,016,170,340 |
| Total | 3,620,790,324 | 1,758,694,608 | 1,661,611,204 | 1,661,611,204 | **8,702,707,340** |

Their logical paths are `tmp/undecic-pilot-<case>-B-factor.f32`, `-X.f32`, `-S.f32`, and `-S-capture.factor.f32`. Recorded allocated bytes for these eight files totaled 8,757,825,536; logical size and reclaimable filesystem space are not interchangeable.

The unit also contains older retained q9 factors, solves, Schur arrays, and diagnostic arrays. All files of at least 100 MB together occupied 60,835,140,776 logical bytes at inventory time. That is an inventory total, not an approved compression set: first identify each closed artifact's immutable expected SHA256 and dependency status. Do not infer duplicate content from equal dimensions or sizes.

Prioritize closed B factors by descending size, then closed X, S, and S factors. The confirmed q11 set above is the first candidate set. Leave source, certificate, build receipt, archive mapping, permutation, and empty residual files directly accessible; their sizes are small relative to the arrays.

## Capacity

The [twelve-case resource plan](undecic-star-resource-plan.json) totals 51,345,587,016 bytes before retaining a separate S factor. Adding every S factor and all complete B/X/S permutation arrays gives **63,541,501,464 bytes** of planned normal raw retention. This includes sparse B/D support-count bounds, binary coefficient data, and source/row/column masks. This accounting retains a physical coefficient copy for each case, adding 2,098,800 bytes compared with the shared-once accounting in the [140 plan](undecic-pilot-140-plan.md). Keep a separate 64-MiB allowance per remaining case for JSON, logs, input archives, and catalogue material: ten cases require 671,088,640 bytes. Enlarge it if actual output exceeds the allowance.

| Quantity | Bytes |
| --- | ---: |
| Remaining ten cases after 050 and 221 | 54,786,351,036 |
| Largest one failed complete residual, `10 × 17856 × 34444` | 6,150,320,640 |
| Required free reserve, 16 GiB | 17,179,869,184 |
| Metadata allowance, 64 MiB per remaining case | 671,088,640 |
| Required additional capacity with raw retention | **78,787,629,500** |
| Snapshot free space | 55,149,477,888 |
| Deficit | **23,638,151,612 (22.015 GiB)** |

A completed failed comparison stops the campaign; this budget allows one full failed residual, not multiple failures. It does not budget additional unrelated research.

Compressing only the current eight q11 arrays cannot close that deficit: their entire original size is only 8.703 GB. Either compact a larger eligible closed pool, compact future cases after closure, or obtain additional storage.

Let `r = compressed bytes / original bytes`, weighted across selected artifacts. Compressing only an existing pool of size `E` must save at least the deficit, so `r ≤ 1 − deficit/E` before allowing for temporary space. For example, an eligible existing 40-GB pool would require `r ≤ 0.4090`; eligibility and achieved ratio remain unmeasured.

For a rolling campaign that compresses all twelve cases' B factors, X, S, and S factors, total original size is 63,189,135,652 bytes. Of that, 8,702,707,340 bytes already exist; the remaining non-compressed normal data is 299,922,724 bytes. The following are capacity thresholds, not compression predictions:

| Model | Maximum weighted `r` | Required original/compressed ratio |
| --- | ---: | ---: |
| Final storage only, retaining the reserve and one failed residual | 0.6259 | 1.598 |
| Also retain one 2,527,237,120-byte compressed-output quota | 0.5859 | 1.707 |
| Also retain the largest complete raw case, 5,873,001,424 bytes | **0.4930** | **2.028** |

The last row deliberately allows both an active restored case and a pending compressed object. Its output quota is the largest q11 raw artifact, 2,460,128,256 bytes, plus 64 MiB; it is an enforced quota, not a theorem about compressed size. Exceeding the quota would stop that compression attempt with the original retained.

## Codec

Installed tools include Zstandard 1.5.7, XZ 5.8.4, gzip, zip, and tar. Use independent standard `.zst` objects initially, with fixed level 3, a single thread, and the frame checksum enabled. Zstandard preserves source files by default and supports streamed decompression; its checksum test does not supply the certificate's SHA256 comparison. [Official CLI manual](https://github.com/facebook/zstd/blob/dev/programs/zstd.1.md)

The proposed compressor argument vector is `zstd --single-thread -3 --check -c -- <original-path>`, with stdout directed by a supervised runner to an exclusively created pending object. The verifier argument vector is `zstd -d -c --check -- <pending-object>`, with stdout consumed by an incremental SHA256-and-byte-count verifier. Record the exact executable, version, arguments, exit codes, duration, and measured peak memory. No command here has been executed.

Use raw-byte compression only. Do not reinterpret float32 as smaller integers, change entry order, normalize residues, discard triangular storage, or replace a factor with a regeneration recipe. The required result is the same original byte sequence, not merely the same finite-field matrix.

No compression ratio has been measured. A heuristic of about `log2(251) ≈ 7.97` bits per residue neither proves the raw files' entropy nor establishes an achievable standard-codec size. Do not admit later work using that heuristic.

## Verification protocol

1. Select a closed artifact and bind its exact logical original path, byte count, and SHA256 to the immutable certificate or manifest that already records it. Resolve existing small-file archive mappings without rewriting those records. Confirm the artifact has no active writer or required current consumer.
2. Reserve an exclusive durable operation marker and a pending compressed-object path. Record inode/device/size/mtime metadata. Preserve the original. Supervise compression with bounded buffers and the existing 300-second/8-GiB process envelope; prohibit unbounded retries and concurrent numerical work.
3. During the authorized compression pass, compute the raw-byte SHA256 and count and require equality with the immutable descriptor. Require successful compressor completion. Independently decompress the stored pending object into a streaming hash/count sink, checking codec completion and requiring the same original SHA256 and byte count. This verification needs no second full uncompressed disk file.
4. Compute and record the compressed object's own SHA256 and byte count. Flush the object and directory; publish under an exclusive final name only after both comparisons pass. Any mismatch, timeout, interrupted write, or quota failure preserves the original and records failure.
5. Publish a new immutable catalogue record outside the existing certificates. Retire the exact verified original path only after explicit root GO; this plan provides no execution or retirement authorization. Keep the compressed object and verification record. Re-measure filesystem free space afterward; a rename, same-volume Trash move, hard link, clone, or retained snapshot must not be counted as reclaimed capacity.

Suggested layout keeps large objects under `tmp/retained-archive/object/<original-sha256>.zst` within the research unit and small durable catalogue records under `work/undecic-retained-archive/catalog/<original-sha256>.json`. A catalogue entry records all logical aliases, original descriptor and certificate reference, actual object path and descriptor, codec invocation, compression input hash/count, independent decompressed hash/count, verification status, and restoration state. State changes use new append-only receipts; existing certificates and catalogue records are not overwritten.

## Admission and restoration

Before each future compaction, reserve the compressed-output quota while the original still exists. Streaming verification adds only bounded buffers and small logs; writing a full restored verification copy would additionally require the original length and is unnecessary for the SHA256 round trip.

Before any raw retirement, use the **measured** object size to calculate prospective savings and compare the remaining campaign requirement with the current free-space guard. A verified archive can still be too large to help; successful round-trip verification is not a capacity admission. After retirement, use measured filesystem free space, not nominal file sizes, for the next admission decision. Retaining both raw and compressed forms verifies an archive but does not solve the capacity deficit.

Frozen wrappers inspect, hash, or map raw files at their recorded original paths. A `.zst` file cannot transparently substitute for one. Before using a closed case again, restore every required transitive raw dependency and small archived input at its exact logical path. A single checker may traverse earlier B/solve/S provenance, so budget the complete raw case when the narrower dependency set has not been established.

Restoration creates an exclusive temporary raw file beside the target, streams decompression while hashing/counting, verifies the immutable original SHA256 and length, flushes, and publishes without overwriting an existing target. An already-present matching raw file is reusable; a conflicting target stops restoration. Preserve the compressed object throughout. This reproduces the bytes required by the frozen certificate chain without changing that chain or claiming any new rank result.
