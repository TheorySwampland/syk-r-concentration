# Retained archive v2 handoff

Status: implementation and bounded metadata verification only. No copy, decompression, restoration, compressed-object hash, raw-array read/hash, or retirement was run by this implementation task. Actual retirement remains on hold until root reviews the frozen source and an exact verified set and supplies a separate GO.

The new [v2 adapter](undecic-retained-archive-v2.py) is 38295 bytes, SHA256 `90a2f34c9566837649f8aeb0513c9f37b9d58a7615fed6643ad705bea7e9bc34`. It loads the verified bytes of [frozen v1](undecic-retained-archive.py), 33855 bytes, SHA256 `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716`, and calls its stream, resource guard, copy, and restore functions with explicit arguments. It changes no v1 global or file.

## Admission

`schema`, `admit`, `plan`, and `retirement-plan` are metadata/stat operations. Metadata reads have an 8-MiB per-file bound and exclude array and compressed-object paths. The metadata checks completed for CLOSED050, CLOSED221, and the actual [140 aggregate](undecic-pilot-140-certificate.json), SHA256 `c600e5f15655f1d9d8b3e369bd4966d1abc92ebb4ce8cd5a7c4b93ea854552e5`. The 140 check ran once and verified the final build/source closure, Markdown profile, all four actual PASS gates/native identities, and their derived original descriptors. AST parsing and command help passed. No fixture, compression benchmark, or additional review task ran.

050/221 use the exact frozen-v1 accepted summary authority and its embedded source/build evidence. 140 uses the actual accepted aggregate, final build receipt `603dd26f4254807bb3f4b92efec15854c2dfeea0510f409258c4d20df1056097`, and Markdown profile `e17f91d6162152f2544f5c1d800dd5897fab65f992ed18a1c26b88c42a9125d0`. The remaining nine cases use the campaign build receipt `c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271` and profile `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648`; admission requires their future actual accepted terminal/gate/native records. No future raw hash is invented.

Commands below are examples from the unit directory; supplying an output path creates a new exclusive small JSON file:

```sh
uv run python work/undecic-retained-archive-v2.py schema

uv run python work/undecic-retained-archive-v2.py admit \
  --case <closed-case> --terminal-sha256 <accepted-terminal-sha256> \
  --output work/undecic-retained-archive-v2-<case>-admission.json

uv run python work/undecic-retained-archive-v2.py plan \
  --admission <admission-path> --admission-sha256 <admission-sha256>
```

Admission documents are deterministic and source-pinned. Every subsequent operation verifies the supplied admission pin and reconstructs its complete closed-case contract. A source/profile/build change needs new explicitly reviewed source and admission evidence. Existing v1 verified-copy receipts remain accepted for their exact original descriptors.

## Copy and restore

The explicit `copy` and `restore` commands take `--admission`, `--admission-sha256`, `--artifact <case-kind>`, `--operation-id <unused-id>`, `--expect-source-sha256 <v2-source-sha256>`, and `--assert-unit-idle`. Restore additionally takes `--receipt <verified-copy-path>` and `--receipt-sha256 <verified-copy-sha256>`. These commands are separate heavy operations, never automatic dependencies of a numerical launch.

The inherited copy/restore contract retains the whole-stage 300-second deadline, monitored aggregate 8-GiB RSS, 16-GiB physical free reserve plus 1-MiB receipt reserve, bounded streaming, exclusive pending files and receipts, no retry, and original-byte SHA/count comparisons against accepted metadata. Compression output is capped at raw bytes plus 64 MiB. Objects remain under `tmp/retained-archive/object/`; catalogs remain under `work/undecic-retained-archive/catalog/`. Restore refuses an existing original and publishes the verified temporary raw file at the exact original logical path without clobbering. Pending aliases and all compressed objects are retained.

## Retirement

`schema` prints the exact root-GO JSON structure. Root must name the operation, current v2 source descriptor, every member's admission descriptor, original descriptor, artifact key, and verified-copy receipt descriptor. The manifest must explicitly state `verify_compressed_sha256_before_unlink: true` and `authorization: "PERMANENT_UNLINK_EXACT_VERIFIED_RAW_SET"`. Its exact SHA256 is a separate command argument. The manifest itself is not an automatic trigger.

```sh
uv run python work/undecic-retained-archive-v2.py retirement-plan \
  --root-go <exact-set-go-path> --root-go-sha256 <exact-set-go-sha256>
```

This command reads metadata and stat only. It verifies the named descriptors and unchanged original fingerprints but does not hash any compressed object or unlink anything.

Only a separate root-authorized invocation may execute the following operation:

```sh
uv run python work/undecic-retained-archive-v2.py retire \
  --root-go <exact-set-go-path> --root-go-sha256 <exact-set-go-sha256> \
  --operation-id <same-unused-operation-id-as-root-go> \
  --expect-source-sha256 90a2f34c9566837649f8aeb0513c9f37b9d58a7615fed6643ad705bea7e9bc34 \
  --assert-unit-idle \
  --confirm-permanent-raw-unlink PERMANENT_UNLINK_EXACT_VERIFIED_RAW_SET
```

The whole set shares one 300-second/8-GiB stage and the v1 supervisor lock. Before any unlink, the adapter verifies every closure/copy pin, exact `UNIT/tmp/undecic-pilot-<case>-<artifact>` path, unchanged raw fingerprint from the successful copy, and absence of other open holders. It holds raw descriptors under exclusive advisory locks and compressed objects under shared locks. It rehashes all current compressed objects against the verified-copy SHA256/count, then rechecks the complete set and publishes a durable preflight receipt.

For each member it publishes an exclusive intent receipt, checks the exact raw directory entry again, and unlinks only that basename using an open fixed `UNIT/tmp` directory descriptor. The one unlink call is inside the retirement path. Handled signals are masked only around unlink plus the in-memory success ledger, so an interrupted operation names every successfully unlinked member. A per-member durable receipt follows. Changed fingerprints refuse retirement; there is no automatic raw rehash, resampling, rollback, restoration, or retry.

Raw descriptors are closed after their unlink and before measuring physical free space. The final observation follows closure of all raw descriptors; partial-failure cleanup also closes every stage descriptor before recording free space and names the exact successful subset. Objects, partial aliases, accepted certificates, source/build metadata, copy/restore evidence, and operation receipts are never deleted.

Retirement is permanent unlink of the explicitly authorized original links. A same-volume Trash move would preserve their allocated storage, so it would not meet the capacity purpose. Other hard links, clones, or snapshots can still prevent reclamation; the receipt records observed physical-free change and nominal unlinked bytes separately and claims no equality between them. A restored raw file whose fingerprint differs from the original copy is not eligible through that stale copy fingerprint.
