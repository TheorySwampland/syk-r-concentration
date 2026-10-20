# Undecic campaign storage plan

Status: source-only storage contract for the nine proposed profiles `230`, `122`, `131`, `032`, `113`, `023`, `041`, `014`, and `005`. This document authorizes no numerical campaign, compression, restoration, retirement, large-file hash, or array read. Actual first-copy verification and type-140 PASS remain prerequisites for later root admission; their outcomes are not assumed here.

The [resource plan](undecic-star-resource-plan.json), SHA256 `3701b2ba7b53efe184cf18d6b1e336c7a642a07d782c5297b12aab5afe2f9f6f`, supplies the dimensions and conservative sparse support counts. The accounting below retains one literal coefficient copy per case and a complete saved S factor even when S has corank one. The existing [140 plan](undecic-pilot-140-plan.md) and [compression plan](undecic-retained-compression-plan.md) remain historical records.

## Boundary

The frozen [archive supervisor](undecic-retained-archive.py), SHA256 `07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716`, accepts exactly the eight B-factor, X, S, and S-factor artifacts from CLOSED050 and CLOSED221. Its [final first-copy plan](undecic-retained-archive-050-copy-plan-v2.json), SHA256 `7a4889552810e9ef7d946e0bdc3c9e58cabc55af59ea17648ad7af5f8cf8e326`, is a metadata snapshot. Neither source nor allowlist is extended by this design.

The first future archive trial is one root-launched 050 B-factor copy. The original remains present. The trial records a ratio for that particular B factor; it supplies no prediction for X, S, S factors, another case, or the whole campaign. A verified copy consumes additional space until a separately authorized future retirement actually releases physical storage.

A later archive adapter v2 must be a new source with a new source pin. It may accept explicitly pinned closed-case admission descriptors for 140 and the nine new profiles under the contract below. No v2 helper, adapter, or retirement operation is implemented by this document.

Numerical work, archive copy verification, and explicit restoration share the single-heavy-operation restriction. Each stage retains the existing 300-second deadline and 8-GiB resident-memory limit; numerical stages additionally retain the 3-GiB single-array limit. Metadata planning does not grant a batch launch.

## Raw quota

For a profile with B dimensions \(m\times n\), put \(f=n-m\), let \(b\) and \(d\) be the conservative B and D triplet byte bounds, and use

\[
\begin{aligned}
A &= 4mn+4mf+8f^2,\\
H &= b+d+16(m+n)+(4m+8n+16f)+233200,\\
N &= A+H,\\
E &= \max(10mn,10mf,10f^2).
\end{aligned}
\]

Here A contains B factor, X, S, and S factor. H contains sparse B/D, source/row/column basis files, B/X/S order arrays, and one coefficient binary. Coefficient JSON, incoming/minor witnesses, source/build receipts, logs, and other small output have a separate \(M=67108864\)-byte allowance per case. If that allowance is exceeded, stop and revise the budget before writing beyond it. The physical free reserve is \(R=17179869184\) bytes.

The conservative initial guard for a fresh case is \(F_{\mathrm{free}}\ge N+E+M+R\). It assumes the complete normal output and one complete failed residual coexist. All cases below have \(E=10mn\). Successful residual files are empty; the first incomplete or nonzero identity stops the campaign, so the campaign budget includes one failed residual, not one per case.

| Case | \(m,n,f\) | Four raw arrays A | Auxiliary H | Normal N | Largest failed residual E | Initial required free bytes |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 230 | 16085, 31463, 15378 | 4905613012 | 31301680 | 4936914692 | 5060823550 | 27244716290 |
| 122 | 16434, 32582, 16148 | 5289378512 | 28807536 | 5318186048 | 5354525880 | 27919689976 |
| 131 | 16292, 32242, 15950 | 5175796256 | 30033628 | 5205829884 | 5252866640 | 27705674572 |
| 032 | 16652, 33031, 16379 | 5437274408 | 29401368 | 5466675776 | 5500322120 | 28213975944 |
| 113 | 16872, 33130, 16258 | 5447677856 | 27530428 | 5475208284 | 5589693600 | 28311879932 |
| 023 | 16794, 33371, 16577 | 5553682280 | 27974196 | 5581656476 | 5604325740 | 28432960264 |
| 041 | 17685, 33999, 16314 | 5688314388 | 34962720 | 5723277108 | 6012723150 | 28982978306 |
| 014 | 17232, 33919, 16687 | 5715818120 | 26878608 | 5742696728 | 5844922080 | 28834596856 |
| 005 | 17856, 34444, 16588 | 5846203520 | 26797904 | 5873001424 | 6150320640 | 29270300112 |
| Total | Nine profiles | 49059758352 | 263688068 | 49323446420 | One maximum: 6150320640 | Campaign: 73257616020 |

The total campaign requirement is \(49323446420+6150320640+9M+R=73257616020\) additional free bytes at an otherwise empty nine-case baseline. Existing files already reduce measured free space; they are not subtracted from the new output quota a second time. No compression saving is included in this raw requirement.

## Stage guard

An initial case guard does not replace fresh measurements before each stage. For the current stage require measured physical free bytes to cover its new normal output, its possible failed residual, M, and R. These are incremental writes; existing output is already reflected in physical free space.

| Stage | New normal output bytes | Possible failed residual bytes |
| --- | ---: | ---: |
| Literal copy and selected basis | \(233200+16(m+n)\) | 0 |
| B construction | \(b\) | 0 |
| B factor | \(4mn\) | 0 |
| Complete B identity and B order export | \(4m+4n\) | \(10mn\) |
| Saved-factor X solve | \(4mf\) | 0 |
| Complete X identity and actual column order | \(4n\) | \(10mf\) |
| D construction | \(d\) | 0 |
| S construction, saved S factor, and four S orders | \(8f^2+16f\) | 0 |
| Complete physical S identity | 0 | \(10f^2\) |
| Complete saved S-factor identity | 0 | \(10f^2\) |

If the runner splits a row into several stages, its reserved total must still cover the row and every retained intermediate. If an implementation adds any full-size temporary file, that file needs an explicit additional quota before admission. No matrix byte count is reduced using predicted rank, expected triangular storage, float reinterpretation, or a compression heuristic.

Any restore required before a stage is admitted separately and completes first. Re-measure physical free space afterward, then apply the numerical stage guard. Missing prerequisites never license reconstruction, an automatic retry, or a silent archive expansion.

## Catalog recognition

Large objects have the fixed root `tmp/retained-archive/object/` within the unit. Small immutable records have the fixed root `work/undecic-retained-archive/catalog/`. The original logical path is preserved in the accepted descriptor and remains the path passed to every frozen numerical helper.

The existing v1 copy contract is the implementation in `accepted_artifact`, `operation_copy`, `restore_receipt`, and `operation_restore` of the pinned supervisor. A generic runner may recognize a catalog entry through an explicitly pinned metadata descriptor; it must not trust an unpinned directory scan or an unbound `status` string. The relevant v1 fields are:

| Field | Required meaning |
| --- | --- |
| Receipt path, bytes, SHA256 | Exact immutable `*.verified.json` record under the catalog root |
| `schema_version`, `action`, `status` | `1`, `copy`, `verified_copy_original_retained` |
| `operation_id` | Immutable operation identity; a same-operation `*.failed.json` invalidates admission |
| `supervisor` | Exact source path, byte count, and frozen source SHA256 |
| `artifact.original` and `artifact.logical_alias` | Exact original logical path, immutable raw byte count and SHA256, with the original alias retained |
| `artifact.accepted_certificate`, `artifact.accepted_identity` | Pinned accepted summary and identity-report chain |
| `codec` | Executable path/version/bytes/SHA256 and actual standard-codec flags |
| `compression.input` | SHA256 and count equal to the accepted original descriptor |
| `independent_decompression.output` | Independently recovered SHA256 and count equal to that same accepted original descriptor |
| `compressed_object` | Final object path, byte count, and SHA256 |
| `independent_decompression.input` | SHA256 and count equal to the completed compressed-object descriptor |
| `compression.output` | SHA256 and count equal to the independently reread compressed object |

For v1 the codec pin is `/opt/homebrew/Cellar/zstd/1.5.7_1/bin/zstd`, 205776 bytes, SHA256 `aff8169fb421bb925fb16c44a7e0143fa2c7a941dc45cce76b15062a2ce54917`, version 1.5.7. Compression is raw-byte stdin with `--single-thread -3 --check -c --`; verification is a separate completed-object read through `--single-thread -d --check -c --`. No semantic field packing is permitted.

Metadata recognition may verify small receipt/source/identity hashes and stat the raw/object paths. It does not rehash a large array or object, prove that an old object has not changed, or satisfy a numerical raw-file prerequisite. Actual restoration independently hashes the compressed input and recovered raw stream against the pinned receipt and original descriptor.

The runner reports one of the following availability states for every declared dependency:

* `raw_present`: the exact regular-file path exists and its stat length matches the immutable raw length. The frozen stage performs its required raw identity checks; stat alone is not a new byte-identity claim.
* `restore_required`: the raw path is absent and a pinned verified archive mapping is recognized. Stop dependent numerical admission and require a separately authorized restore operation.
* `unavailable`: the raw path and acceptable mapping are both absent.
* `conflict`: a path is a symlink, has a wrong length, has conflicting descriptors, or has a failed/untrusted catalog record. Stop without overwriting any file.

Do not replace an original argument with a `.zst` path, rewrite a frozen certificate, or unpack automatically. Existing matching originals are used as raw prerequisites; v1 restoration refuses any existing original path. Metadata-only proof that 140 or another predecessor passed does not require restoring its old arrays. If a particular frozen helper actually traverses earlier raw dependencies, the caller must declare that transitive set and restore it explicitly before that helper is admitted.

## V2 admission

The future v2 adapter must accept a descriptor only when its exact path, byte count, and SHA256 are explicitly supplied by the root-authorized launcher. Unknown future raw hashes must remain absent from source-only profiles. They are extracted only after actual full case closure from the immutable accepted output chain.

The following is a schema contract, not a populated admission record:

| Descriptor field | Admission condition |
| --- | --- |
| `schema_version`, `status` | New version `2`; `closed_case_archive_admission` |
| `case_id`, `profile` | One named approved profile; exact profile source/metadata descriptor and frozen case constants |
| `source_closure` | Exact source-closure/build receipt descriptor, binding the real runner/preparer, frozen helper source, executable, and profile pins |
| `terminal_certificate` | Exact accepted complete-case certificate descriptor, produced after all required gates |
| `accepted_gate.B`, `.X`, `.physical_S`, `.S_factor` | Each exact accepted gate certificate and actual PASS native identity descriptor, with its successful stage/launch receipt and no failure |
| `artifact` | Explicit entries drawn only from `B-factor`, `X`, `S`, `S-factor` for that closed case |
| Each artifact's `original` | Exact profile-declared regular-file path beneath this unit's `tmp/`, byte count, and SHA256 taken from its accepted identity/capture binding |
| Each artifact's `identity_binding` | Pinned source document and approved schema field locating that artifact descriptor; no arbitrary expression or fallback search |
| Each artifact's `logical_alias` | Includes its unchanged original logical path; no substituted canonical path |
| `admission_scope` | Copy eligibility for these exact closed artifacts only; no numerical replay, retirement, or later-case admission |

V2 checks exact profile dimensions and \(4mn\), \(4mf\), \(4f^2\), \(4f^2\) lengths, agreement among all references to the same original, accepted full-row B rank, complete B/X/physical-S/saved-factor identity gates, and the case's actual terminal rank/nullity and ordered-minor interpretation. It follows the pinned schema's acceptance conditions; a filename, apparent full rank, candidate factorization, zero-sized residual alone, or planning estimate is insufficient. For 140 and 041, the full-size S-factor file remains bound even though the accepted rank is expected to be \(f-1\).

All source/build and terminal identity evidence must remain directly accessible as small immutable metadata. A new copy receipt records the v2 source pin and exact admission descriptor pin in addition to the full original/object/codec/input/round-trip fields above. A restore binds both the verified copy receipt and the same original descriptor. Any change of accepted bytes, source closure, profile path, or code creates a new immutable descriptor and receipt; it never edits a previous record or broadens v1's allowlist.

V2 retains exclusive output creation, a durable no-retry operation marker, bounded streaming buffers, one whole-stage 300-second deadline including both hashes and publication, monitored 8-GiB aggregate RSS, 16-GiB physical free reserve, a small receipt reserve, and an output quota of raw bytes plus 64 MiB. Codec failure, hash/count mismatch, timeout, output collision, or reserve failure preserves the original and every partial output. A failed operation requires fresh explicit root direction; it does not retry itself.

## Storage transition

The intended future state sequence is `RAW_CLOSED → COPY_PENDING → VERIFIED_BOTH → ARCHIVE_AT_REST → RESTORE_PENDING → RESTORED_BOTH`. Any failed stage retains its preceding usable representation and partial output and records failure.

| Transition | Required evidence and action |
| --- | --- |
| `RAW_CLOSED → COPY_PENDING` | Pinned closed-case admission, fresh quota/reserve check while the original remains, idle unit, no open writer/consumer, exclusive operation marker and output |
| `COPY_PENDING → VERIFIED_BOTH` | Original input hash/count and independent completed-object round trip match the immutable accepted original; compressed SHA/count match; durable object and verified receipt published without clobbering |
| `VERIFIED_BOTH → ARCHIVE_AT_REST` | A future separate root GO names the exact closed artifact set and verified copy/admission pins; the unit is idle, no active consumer holds the exact raw paths, the originals still match the verified identity/fingerprint, and a separately authorized retirement operation publishes an append-only receipt |
| `ARCHIVE_AT_REST → RESTORE_PENDING` | Explicit restore authorization, exact pinned copy/admission mapping, absent original, and enough physical space for the complete required transitive raw set plus reserve |
| `RESTORE_PENDING → RESTORED_BOTH` | Stream decompression to an exclusive temporary file beside the original; verify compressed and raw SHA/count, fsync, and atomically publish at the original logical path without clobbering |

There is no retirement implementation or operation in the present scope. Successful copy verification, an attractive ratio, or a future-case launch request is not retirement authorization. Future root GO must identify each raw path and immutable descriptor, its successful copy receipt, and the closed-set scope; stale or changed fingerprints stop that transition and require new explicit direction. The future procedure must preserve all compressed objects, accepted certificates, source/build evidence, copy/restore/retirement receipts, and partial/failure evidence.

The current no-clobber publication uses a hard link and retains its pending alias. Those aliases share storage and must not be counted as extra reclaimed bytes. A same-volume Trash move, rename, hard link, clone, or snapshot retention is not proof that physical space was released. After any later authorized retirement, record newly measured physical free space; use that observation for subsequent admission. Never report nominal raw byte count as realized capacity gain.

## Measured capacity

After the first 050 copy has a successful verified receipt and 140 has actual accepted closure, create a new immutable capacity observation from small receipts, metadata/stat, and newly measured physical free space. Record the first object's original/compressed sizes and observed ratio, retained original presence, partial/pending aliases, type-140 normal output, other retained partial output, and the exact baseline time. No all-nine GO follows from the source plan alone.

For an uncompressed nine-case continuation, compare this fresh baseline with the additional requirement `73257616020` bytes above. Existing original and compressed files are already included in measured occupancy. If later approved retirement changes available space, replace the capacity observation with a new immutable observation after that action.

For a conditional rolling archive model, define \(C\) as the sum of actual compressed sizes of the 36 future large arrays, \(T_{\mathrm{extra}}\) as any additional transitive restoration reserve outside the active remaining case, and \(F_0\) as measured free bytes at the chosen post-copy/post-140 baseline. A conservative envelope is

\[
\begin{aligned}
C&+263688068 &&\text{nine-case auxiliary retention}\\
&+603979776 &&\text{nine metadata allowances}\\
&+5846203520 &&\text{largest active case's four raw arrays}\\
&+2527237120 &&\text{one pending compressed-output quota}\\
&+1048576 &&\text{one active archive receipt reserve}\\
&+6150320640 &&\text{one largest failed residual}\\
&+17179869184 &&\text{physical free reserve}\\
&+T_{\mathrm{extra}}\le F_0.
\end{aligned}
\]

Thus the conditional measured compressed-size budget is \(C\le F_0-32572346884-T_{\mathrm{extra}}\). This is a sufficient conservative planning inequality, not a compression forecast or a reservation of the whole filesystem. It assumes all earlier relevant raw retirements have separately been authorized and completed. Any raw original retained in addition to the one active case requires its actual additional occupied space in this model. Each copy and each restore still needs its fresh operation-specific guard.

Before compressed sizes are known, the enforced per-object quota supplies only the bound \(C\le49059758352+36(67108864)=51475677456\). Substituting that bound gives `84048024340` bytes plus \(T_{\mathrm{extra}}\), which promises no space saving. Do not replace this unknown total with the first B-factor ratio. Subsequent measured receipts may refine a capacity observation for their exact objects; unmeasured objects retain conservative quota bounds. If the case or campaign does not fit, stop at the boundary with all evidence retained and seek a new concrete root decision.
