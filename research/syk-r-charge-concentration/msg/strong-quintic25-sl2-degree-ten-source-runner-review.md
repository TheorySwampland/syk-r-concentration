# Degree-ten author runner source review

Date: 2026-10-07. Reviewer: Lacia, `/root/degree_ten_source_audit/runner`. Status: **source-only review complete; one definite final-summary write-error defect; no physical execution approved or performed**.

## Scope

This review read the unit [entry](../ENTRY.md), [input description](../input/README.md), and [pause checkpoint](../work/pause-checkpoint-20261006.md), then the complete author [Python runner](strong-quintic25-sl2-degree-ten.py), complete [C++ generator](strong-quintic25-sl2-degree-ten.cpp), [mathematical plan](strong-quintic25-sl2-degree-ten-plan.md), [declarative plan](strong-quintic25-sl2-degree-ten-plan.json), [contract](strong-quintic25-sl2-degree-ten-execution-contract.md), [contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json), [build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json), and [archive record](../work/strong-quintic25-sl2-degree-ten-build/archive-record.json). The focus is fixed-recipe provenance, dispatch, first-failure control flow, retained evidence, and build/archive binding. The separate projector/arithmetic review remains necessary.

Only source reading, JSON/source-literal comparisons, filesystem metadata, and SHA-256 checks were performed. No author or verifier executable was invoked; nothing was compiled; no synthetic suite, accepted certificate, exterior enumeration, seed stream, projection, physical matrix, or determinant was replayed. The frozen source and contract were not modified. The independent physical verifier was not contacted, and its implementation was not used as a premise of this review. The Markdown report follows the `style-markdown` skill.

The pause checkpoint distinguishes preparation from authorization. The parent's present source-review assignment authorizes this audit only. In particular, possession of the reviewed-contract hash is an execution guard, not physical-run permission.

## Finding

### R1: Final summary can lose a buffered write error

This is a concrete implementation defect in the retained-outcome contract. C++ `write_final` at lines 546–581 creates `generator-certificate.json` through `new_file`, which enables `badbit | failbit` exceptions at lines 94–99. It writes the summary but leaves scope without calling `out.close()` or `out.flush()`. A file-buffer failure that occurs only when the destructor flushes/closes the remaining bytes need not be propagated to the caller. The stream exception mask does not make an `ofstream` destructor a checked close operation.

Consequently, after all blocks finish, the path through lines 612–615 can return zero even if the final summary's last buffered bytes were not successfully written. The same defect affects the zero-determinant and exception summaries. This does not alter a computed determinant, but it can leave missing or truncated outcome evidence without the intended error exit. In contrast, every block's mask, H, Gram, and block JSON is explicitly closed at lines 475, 348, 506, and 542; the failed nonsymmetric Gram is also explicitly closed at line 500.

The minimal repair is an explicit checked `out.close()` at the end of `write_final`, before its caller can report success. Preserve the existing failure record if that close fails; do not overwrite or rerun a physical block. A source change requires new source/build/contract bindings before any future physical execution. No repair was applied to the frozen author source in this review.

This defect was independently identified by the parent reviewer while this runner audit was underway and then checked here against the complete C++ control flow. It is a source-level finding; no failing filesystem experiment was performed.

### R2: Wrapper success is an exit-code claim, not structural certificate acceptance

Python lines 450–454 assign `generator_success` solely from subprocess return code zero. `archive_index` at lines 377–415 rejects a missing success directory, symlinks, and an occupied reserved index filename, then hashes the ordinary files found recursively. It does not parse `generator-certificate.json` or any block record. The boolean `complete_generator_success` at line 402 therefore inherits the subprocess exit-code claim.

There is no wrapper check of the expected 75 block names or order, the required 301 generator files, any binary size, JSON parseability, per-block dimensions, canonical determinant/pivot fields, successful check flags, or the final weighted rank. Hashing an empty, truncated, omitted, or inconsistent file only identifies those bytes; it does not establish that the prescribed evidence is present. R1 supplies a concrete route by which successful numerical control flow may leave defective summary bytes that this wrapper does not detect, provided the subsequent wrapper archive writes themselves succeed. A persistent filesystem-full condition may instead make those later writes fail; this review does not claim that every final-close error becomes a false wrapper success.

The contract explicitly reserves mathematical acceptance for a later complete independent reconstruction and whole-source review. Thus the absence of mathematical verification in the author runner is not itself a defect. Its structural validation scope is nevertheless narrower than the name `complete_generator_success` might suggest. An eventual zero return and certificate index must be interpreted as an author process outcome plus a hash inventory, not as a self-validating complete certificate.

Required structural acceptance before the wrapper records complete success:

* Parse the final summary, require the fixed prime/tuple/seed/backend/batch and successful status, and require exactly the prescribed descending block list with no duplicate or omitted spin.
* Parse all 75 block records and compare their spin, raw dimension, source/incoming multiplicity, quotient rank, candidate count, determinant range, certified rank, pivot lengths/ranges, and declared check outcomes against the frozen plan.
* Require each block's three binary files with exact sizes `4*w_j`, `4*w_j*n_j`, and `4*n_j*(n_j+1)/2`; require the successful manifest's 300 block files plus final summary. The wrapper itself adds the index afterward.
* Recompute metadata totals from the plan and records: 75 blocks, 69,529 candidates, and weighted rank 3,215,631. Validate that a failure archive is a descending prefix and never reinterpret a zero determinant as a matrix-rank claim.

These checks inspect retained metadata and byte lengths. They would not replace independent full EH/Gram/determinant verification or establish the original SHAKE projection solely from retained H.

### R3: Preflight reporting scope needs explicit documentation

`execute_fixed_recipe` checks existing paths, verifies the contract/build/input binding, and parses the accepted coefficient prefix at lines 419–421. The durable run record is created only at line 437 and the log only at line 442. A hash, platform, missing-binary, or coefficient-import failure therefore propagates to the outer error printer at lines 514–519 without creating the canonical run record. No physical work starts, which is correct, and no automatic retry occurs. This path reports the rejection through stderr and the command exit status; it is outside the later subprocess-outcome preservation logic and does not claim the one-run record.

The plan's line 352 says to record the first failed required binding, but it does not prescribe a separate durable preflight receipt or require rejection to consume the fixed physical-run namespace. Stderr and the retained tool/command outcome can satisfy that reporting scope. Narrow the contract wording to distinguish preflight rejection reporting from preservation of claimed-run/subprocess outcomes. No independent receipt subsystem or earlier creation of the physical-run record is required. R3 is a scope/documentation clarification, not an unresolved retention blocker or evidence of an unauthorized alternative candidate or automatic retry.

### R4: SIGTERM of the wrapper alone is not a child-stop guarantee

The child is launched with `start_new_session=True` at Python lines 444–447. Python exceptions and `KeyboardInterrupt` enter the cleanup at lines 461–472, which sends SIGTERM to the child process group, waits up to ten seconds, and sends SIGKILL if needed. The runner installs no handler for SIGTERM delivered to itself. Ordinary default SIGTERM termination bypasses its Python exception/finally path, and the child is in a separate session/process group. Therefore an operator who sends SIGTERM only to the wrapper can leave the physical generator running with a stale `running` record.

This is an operational limitation, not a discovered numerical continuation after a failed determinant. The correct stop procedure must observe and terminate the actual child process group, or a later runner revision must implement signal-aware cleanup. A missing wrapper process or stale JSON alone must not be treated as proof that the generator stopped. SIGKILL or machine failure can never promise ordinary cleanup; this report makes no such guarantee.

## Fixed recipe and stop behavior

Within the intended wrapper invocation and frozen-source assumption, the fixed recipe has no adaptive search or retry path.

* Python has two mutually exclusive modes; default mode is build-only. Build-only hashes imported bytes and compiles without parsing C or invoking the generator. Execution requires the exact lowercase SHA-256 argument, Darwin arm64, current source/input/plan/build matches, an executable bound binary, and the accepted C coefficient hash. Execution mode never rebuilds automatically.
* The Python preflight binds the entire accepted degree-five input byte file, then parses only its accepted coefficient prefix. It checks magic, prime, count, valid weight-zero five-subsets in lexicographic order, canonical coefficients, the complete coefficient-vector hash, and the five prescribed free coordinates. It intentionally does not reconstruct accepted incoming images.
* The C++ arrays `WEIGHT`, `MULTIPLICITY`, `INCOMING`, and `TARGET` match every one of the declarative plan's 75 block rows. Its auxiliary spin 74 values are respectively 1, 0, 0, and 0, so that raw space remains available while no quotient block is generated there. Metadata sums give 69,529 candidates and weighted rank 3,215,631.
* `candidate_bytes` at C++ lines 306–313 appends precisely one NUL, little-endian uint32 spin, and little-endian uint32 candidate number to the fixed ASCII seed and requests `2*w` SHAKE bytes. `make_highest` at lines 315–350 traverses candidate indices `0..n_j-1` once in batches of at most 16, applies the projector, and archives each projected column in candidate order. There is no coordinate scan, reserve bank, coefficient sweep, or retry branch.
* The main loop at C++ lines 604–611 descends from 75 to 0, skips only zero `TARGET`, and returns 10 immediately after recording the first zero determinant. Its message correctly says no later block was generated. The exact elimination returns determinant zero and the first zero pivot column, with `rank_certified=null`; it does not label that pivot column as the matrix rank.
* A failed required C++ check throws and leaves the loop for the outer failure handler. Partial files already created remain on disk. The sparse-worker exception path joins started workers before rethrowing; source review of the separate backend remains outside this runner finding.

All positive-weight mask banks and raising/lowering caches are constructed before the first block, as the contract specifies. This is not generation of a later block's candidate bank. Within the failed block, already completed candidate batches may exist before a later Gram/determinant failure. No subsequent spin's candidates are generated after that failure.

The raw C++ executable is not a stand-alone enforcement substitute for the Python wrapper. It accepts an explicit input path and new artifact-directory path; its input checks are structural and do not reproduce the Python SHA-256 binding. An operator could bypass the wrapper by manually invoking the binary. The audited fixed run must use the bound wrapper and preserve the frozen sources/inputs during preflight and execution. CLI flags are procedural guards, not a security boundary against a caller who deliberately substitutes files or bypasses the interface.

## Retained evidence and failure preservation

For each completed block, normal C++ control flow writes four files: raw masks, column-major H, upper-triangular Gram in increasing row/column order, and a JSON block record containing exact pivots, determinant, dimensions, check flags, work counters, elapsed time, and peak RSS. The Gram is written before elimination, so it retains the unmodified matrix entries. H is written before the physical-kernel/Gram phases. The C++ final summary references completed block records and sums their weighted successful targets. A first zero determinant appears in the completed prefix with its complete Gram and zero outcome. An exception midway through a block leaves its partial files, while the final completed-block list excludes that unfinished block.

The intended full success archive has 300 per-block files plus one final summary, followed by the Python index. Its three binary-file families total 10,306,269,172 bytes before JSON/log overhead, matching the contract. Candidate identity is recoverable from spin, column position, fixed recipe, and plan hash; no extra candidate selection is hidden in the archive schema. The accepted incoming multiplicities and rational-lift recipe are bound by the plan and imported-source hashes. These are sufficient identifiers for a later complete witness reconstruction if every required file is actually present and independently validated.

Python refuses any existing canonical artifact directory, run record, or run log, including a broken symlink. It checks twice before claiming the run; `RUN_RECORD.open("x")` then prevents two ordinary wrapper executions from both claiming that fixed path. After that claim, failure does not remove the record, log, or artifact. There is no output override, resume option, automatic deletion, retry loop, alternate prime/seed/degree, or fallback method. Hashing and index errors change the final status to `runner_error`. These guards are sound for serialized ordinary invocations; they do not promise transactional protection against concurrent manual modification of frozen paths.

Before launch and after its completion, the record retains the bound command, build/source/input/plan identity, subprocess outcome, and elapsed time. The live log captures the C++ block progress and peak RSS; the runner has a 20-second heartbeat independent of newline delivery. The index excludes its own bytes by design and is hashed by the external run record; the external run record also binds the log. The scope warnings in R1–R4 limit claims of complete retention.

## Binding and archive observation

The metadata-only check found all 12 entries in `source_sha256`, all eight entries in `input_sha256`, and both frozen-plan hashes equal to the current bytes: **22 of 22 bindings match**. Validation reports are included among those source bindings; their bytes were checked, but their synthetic tests were not rerun. The build-record hash also matches the contract. The principal identities are:

| Artifact | SHA-256 |
| --- | --- |
| Author Python runner | `047a9159c06e6809d5ded787b4ea4d5f7ce827e94c284db687761ab7cf126166` |
| Author C++ generator | `21199d5a909ff05e7bc41d453d903b1043f84814737d9431a02899b2afa5e8ac` |
| Plan Markdown | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| Plan JSON | `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549` |
| Contract Markdown | `8417c37854f67be433880d4f0dc4ec5a4b9ebbec0c41e5d29dc58baa1b7f5e22` |
| Contract JSON | `c1fc806d51e62f22a89f0fdea3f8f15f412e106d9eb8a56d0532daf97ee2d309` |
| Build record | `77f01b934a49f88cc864031de8d0aabb26b0da33ebcfde0ff1cc7edf3e656246` |
| Archive record | `7337a800afcffc3effd53bf1c98ab53482dd3cc967e0bd2bb032ad7b7126987c` |
| Archived 123,960-byte executable | `0ea338116115cb86b48c4e65083e7cc53a58592ce396dc45df35bf626452da25` |

The canonical `work/strong-quintic25-sl2-degree-ten-build/generator` path is absent and is not a symlink. The archive record's temporary path exists as an ordinary file and matches both its recorded size/hash and the contract's binary hash. The three canonical execution paths (`-artifact`, `-run.json`, and `-run.log`) are absent and not symlinks. These observations are current filesystem metadata, not a claim to have executed the recorded binary or an independent proof of its historical nonexecution.

The runner intentionally does not follow `archive-record.json`. As currently archived, execution would fail when hashing the absent canonical executable, before any physical process is launched. Restoring the exact matching executable to the canonical path would satisfy that particular binding; changing source or rebuilding requires reviewing and refreshing the affected build and contract identity. The current matching archive is therefore useful provenance, not an implicit authorization or silent executable fallback. This audit neither restored nor rebuilt it.

## Review disposition

The fixed candidate list, imported byte bindings, descending block order, first-zero exit, and absence of automatic retry agree with the frozen plan at source level. The checked archived build identity is current. Root's review requires correcting the `write_final` close-error defect, adding wrapper structural certificate acceptance, and implementing SIGTERM cleanup before execution approval under a newly reviewed source/contract identity. R3 requires only wording that distinguishes preflight rejection reporting from claimed-run/subprocess outcome preservation; it requires no receipt subsystem and is not a retention blocker. This report revision changes no author source or binding.

No physical degree-ten witness exists as a result of this review, and no determinant, degree-ten rank, strong25 claim, or new concentration theorem is established. Independent arithmetic review, any later explicit execution authorization, complete physical witness reconstruction, and whole-source mathematical/provenance acceptance remain separate steps.
