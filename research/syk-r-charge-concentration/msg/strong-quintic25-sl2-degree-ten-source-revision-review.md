# Degree-ten implementation revision review

Date: 2026-10-07. Reviewer: Lacia, `/root/degree_ten_source_audit`. Status: **PASS for the four changed production routines and the final refreshed source/contract/build binding**. This is a bounded follow-up to the [complete original source review](strong-quintic25-sl2-degree-ten-source-review.md), SHA-256 `ffa1837f882bf6d2bac79e5ab89b982aafe9888bc780196290cffa4fade39f99`. The original report remains frozen and continues to supply the complete mathematical, seed, projector, physical-sign, arithmetic, and resource audit.

## Scope

The reviewer read the complete production diff against commit `cef56cd156577145856dcaaeaa86d887218689bf`, every changed function and its surrounding dispatch/cleanup, both focused synthetic sources and reports, and the revised execution-contract/build record. The review is confined to the four agreed implementation corrections: checked final-summary close, structural archive acceptance, SIGTERM child cleanup, and outer-vector allocation accounting. No additional reviewer was delegated. No production or synthetic program was run, compiled, imported, or replayed by this reviewer; only source/document reading and metadata hash checks were performed. The independent physical verifier was neither read nor contacted.

The fixed mathematical plan and all numerical paths are unchanged. No physical degree-ten candidate, tuple bank, matrix, determinant, or rank was generated during this review. The author reports one authorized build-only compilation after its focused synthetic tests; that build is provenance, not a physical witness.

## Correction

| Original finding | Revised behavior | Review result |
| --- | --- | --- |
| Unchecked final-summary close | `write_final` calls `out.close()` while the stream's failbit/badbit exception mask is active. | Pass. A closing failure reaches the existing nonzero failure path; partial files are preserved. |
| Exit zero implied complete success | `validate_archive_structure` validates the complete fixed success archive, or the completed descending prefix ending at the first zero determinant, before the corresponding status is assigned. | Pass. Missing, truncated, extra, or inconsistent required evidence does not become `generator_success`. |
| Wrapper SIGTERM bypassed child cleanup | A deferred SIGTERM handler records the request without asynchronously raising during `Popen`; checks occur before launch, after ownership of the returned child handle, and during output monitoring. The existing exception/finally path terminates the child's process group and waits for the owned child. | Pass for the actual thread-only C++ child. This is not general supervision of detached or resistant descendant processes. |
| Missing 5,472-byte basis metadata | A new helper sums the actual capacities of the outer `mask`, `up`, and `down` vector arrays using their element types. `Basis::storage_bytes` includes it once. | Pass. Requested metadata is 5,472 bytes; retained capacity rather than current element count is measured. |

The C++ diff has no other functional change. The Python changes add the structural gate and deferred signal scope, route the existing claimed-run body through them, and record their outcomes. Candidate bytes, projected vectors, physical multiplication, exact Gram arithmetic, determinant elimination, block order, and stop/no-retry behavior remain the versions already audited in full.

## Structural gate

The gate receives the already hash-bound plan and contract. It checks the fixed prime, coefficient tuple, 75-spin order, and bound cost totals. It then parses the final summary and requires the appropriate success or zero-stop status, recipe/backend identity, exact block list and order, last spin/phase, required rank, and valid resource counters.

Every completed block must match its raw dimension, source/incoming multiplicity, quotient rank, candidate count, and all three required successful consistency flags. Exact type checks prevent integer one from masquerading as boolean true. A successful determinant is canonical and nonzero, with full pivot lengths and valid ordered row transpositions; its signed pivot product must equal the recorded determinant. The final zero block has determinant zero, a valid first-zero column, exactly that many prior pivots, and `rank_certified:null`. Prior prefix blocks must have succeeded.

Sparse support counts, scalar updates, sparse-image/Gram operation counts, time and RSS fields, and their summary totals are checked against the bound dimensions or valid bounds. The source's exact projector scalar count is $n_j\sum_{t=j}^{75}w_t$; the validator includes raw spin 74 explicitly, so it does not omit that intermediate space. The basis and CSR capacity checks use lower bounds consistent with `reserve`, allowing legitimate allocation capacity above the request.

For success, the directory must contain exactly the 300 per-block files plus the final summary, with no symlink or non-file entry. The three binary lengths are $4w_j$, $4w_jn_j$, and $2n_j(n_j+1)$, respectively. Their total must equal the bound 10,306,269,172 bytes. Candidate and weighted-rank totals must agree with the bound plan. A zero-determinant archive must contain exactly its completed descending prefix. Runtime-error archives may contain partial files and remain preserved without being labelled structurally complete.

These are metadata, length, and internal-consistency checks. They do not read physical binary entries or establish their numerical truth. The unchanged independent complete EH/Gram/determinant reconstruction and rational-lift review remain mandatory before mathematical acceptance.

## Signal boundary

The new handler only stores the requested signal. It therefore cannot raise between OS child creation and assignment of the `Popen` handle. Once the handle is owned, a check enters the ordinary cleanup, which sends SIGTERM to the separately-sessioned child group, waits up to ten seconds, and escalates to SIGKILL if the owned child remains live. The parent then reaps that child and records an interrupted outcome. During streaming, a one-second selector interval bounds ordinary polling delay. Signal handling remains installed through cleanup and is restored afterward.

The actual generator creates C++ threads and no child processes. Waiting for its process therefore suffices for this authorized lifecycle scope. The focused tests also cover a cooperative fake grandchild, but neither this review nor the revised contract claims generic descendant supervision. The tests do not cover every late finalization signal window, and no cleanup promise is made for SIGKILL or machine failure. Those limitations do not reopen the original defect of a live owned generator surviving wrapper SIGTERM during launch or monitoring.

Preflight rejection still precedes the canonical run claim. It reports to the caller without creating a physical-run receipt or consuming the fixed namespace, as agreed in the original review. No new retry or resume route is introduced.

## Focused evidence

The C++ synthetic harness includes the revised translation unit with its physical `main` renamed and never called. It directly exercises only `write_final` and the metadata helper. Its six allocation cases distinguish capacity from size, growth, clear, and release. The close probe uses an injected test-only Darwin interposer to produce genuine `fclose` failure with `EBADF`. The destructor-only negative control swallows the same failure; the revised production close propagates `ios_base::failure` while preserving the artifact. Normal JSON output and refusal to overwrite an existing summary also pass. Earlier unsuccessful harness-hook attempts are disclosed in the report and did not invoke the physical entry point or change the production recipe.

The runner harness imports definitions without invoking either production CLI mode. It redirects output into temporary directories and supplies tiny artificial metadata/placeholder bytes. Its 53 structural cases include full 301-file success, missing/truncated/extra output, malformed or mistyped JSON fields, determinant/pivot inconsistencies, counter errors, and a valid or malformed zero prefix. The fixture dimensions and contents are deliberately not physical data.

Two named fake-process tests send SIGTERM only to the wrapper: during streaming, and inside a `Popen` interceptor after OS child creation but before returning the handle. Both report exit 143, interrupted status, child termination and `waitpid` evidence of reaping, restored handler, preserved log/partial artifact, and no complete-success index. The fake child does not forward SIGTERM to its cooperative grandchild; the runner's group signal supplies that delivery. No watchdog cleanup was needed for either passing case. These saved tests cover the changed failure mechanisms; they do not justify replaying the unchanged numerical suites.

## Binding

After the author's final freeze, read-only metadata checks independently matched all 18 source bindings, eight accepted-input bindings, both unchanged plan hashes, the rebuilt executable, and the saved build record. The focused reports bind their final test sources. The build record names the same Apple clang 21 compiler and unchanged flags, binds the revised five production sources, and records `built_without_generator_invocation` with `generator_invoked:false`. The canonical rebuilt executable is an ordinary executable file of 124,312 bytes. The fixed physical artifact directory, run record, and run log are absent, including symlinks. The reviewer's checks did not invoke the runner or executable.

The final contract explicitly limits signal cleanup to launch/monitoring of the actual thread-only generator, clarifies preflight versus claimed-run outcome retention, and preserves independent mathematical verification. Its internal approval field remains pending because this separate review supplies the resulting assessment; no contract mutation is needed to manufacture its own approval. The original contract/build identities remain in the frozen history and Git commit.

| Artifact | SHA-256 |
| --- | --- |
| [Contract Markdown](strong-quintic25-sl2-degree-ten-execution-contract.md) | `71bb5fc378f9ac6b01472ccbb33723bbf91a46c2ee8e396348c9de0a43e089cf` |
| [Contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json) | `f601c90a74ee250cec3c3e5c0291d69cdfcce30487610f65c502f2c72acb4279` |
| [Build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) | `dfc7d5fe7612e47dd7a7e081782c2c0d4ed244486d96cafa8bf454f35f853bcd` |
| Rebuilt, uninvoked executable | `7111720739fb63c81607939489d9f931c49d6eb47809e16c32e2b9a3f93173af` |
| [Revision history](strong-quintic25-sl2-degree-ten-revision-history.json) | `f4e7fb28c28f5064fe00c93318608a55a3d816c61a202b31bf7a87e2b357f721` |
| [Author handoff](strong-quintic25-sl2-degree-ten-revision-handoff.md) | `2b260b9c9a0badfd510dc6fbcbec8a27fcce47c8869185915198dfb1facaaa8e` |

The production and focused evidence identities are:

| Artifact | SHA-256 |
| --- | --- |
| [Revised generator](strong-quintic25-sl2-degree-ten.cpp) | `1384e4bdee01297de903dbe3d2b7e6e98b4e7beca93414f2e152dadc44189558` |
| [Revised runner](strong-quintic25-sl2-degree-ten.py) | `144b85aa5bd7d97a7ab4d0f47813289acfa28695b0698a3298d11ec907f054f2` |
| [C++ focused source](strong-quintic25-sl2-degree-ten-revision-synthetic.cpp) | `0890330d612359ab99278778d5cc9fc97a0a3ea5e0bbd6b3403f3c6cb0081bd9` |
| [C++ focused report](strong-quintic25-sl2-degree-ten-revision-synthetic.json) | `602bd47367e4f0c5db0250beb72e0c474e3e62694dbeb2f85582fbcd88bac60e` |
| [Runner focused source](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.py) | `3902af694af06eb15d513ce344ae99b723be363c2a20b09c11d1c246c572cf57` |
| [Runner focused report](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.json) | `c049577c8d7c0be00cd5a104626f1ba4e0040c70d681ad93136f7568302a2d7d` |

## Decision

The four production corrections and final source/contract/build binding pass. Together with the original whole-source audit, they close all four implementation findings for the stated execution scope. Root can now decide whether to authorize the sole fixed physical run at contract digest `f601c90a74ee250cec3c3e5c0291d69cdfcce30487610f65c502f2c72acb4279`. This is an execution-readiness finding, not permission to launch or acceptance of a degree-ten rank. No physical or mathematical conclusion has been added by these implementation fixes.
