# Degree-ten implementation revision

The four execution defects identified in the [whole source review](strong-quintic25-sl2-degree-ten-source-review.md) are corrected. The focused synthetic checks and the single authorized build-only rebuild passed. This package remains **UNEXECUTED READY**: the generator executable has never been invoked, and no physical degree-ten tuple, candidate, bank, matrix, or rank was generated. The frozen mathematical plan, coefficient, prime, dense seed, candidate count, spin order, and no-retry rule are unchanged.

## Correction

* The generator explicitly closes its final summary stream while exceptions remain observable. A genuine close failure now propagates instead of being swallowed by the stream destructor; existing or partial output is preserved.
* The runner records success only after checking all75 block records, required check flags, dimensions, determinant/pivot metadata, operation totals, the exact301-file archive, and each binary file length. A zero determinant requires a structurally complete descending prefix. These checks do not read physical binary entries or replace an independent mathematical verification.
* The runner defers SIGTERM across process launch until it owns the child handle, then terminates and reaps its separately-sessioned generator. The actual generator creates threads only. No general descendant supervisor was added.
* The basis allocation counter includes the actual capacities of the three outer vector arrays. Their requested dynamic metadata payload is5,472bytes; the prior contract's array-payload estimate already included those bytes.

Preflight rejection remains outside the claimed physical-run namespace: it reports failure to the caller without requiring a durable canonical receipt. Once a run is claimed, the runner attempts to retain its log, subprocess result, and artifacts; preservation depends on successful I/O. This clarifies the existing boundary without adding a receipt system or retry path.

## Validation

The [focused C++ report](strong-quintic25-sl2-degree-ten-revision-synthetic.json) covers six capacity-accounting cases and a genuine fclose EBADF failure, including the destructor-only negative control. The corrected close throws and preserves the output. The report discloses the unsuccessful earlier harness configurations; none changed the production calculation or invoked its entry point.

The [focused runner report](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.json) records53 artificial structural cases and two SIGTERM cases. Both interruptions exited143, retained the interrupted record, log, and partial artifact, and reaped the owned child; the cooperative fake group disappeared without watchdog cleanup. One signal was delivered before Popen returned, directly exercising the assignment window. All fixture dimensions and binary contents were tiny placeholders. Signal-ignoring or detached descendants and late signals after child reaping are outside this test claim.

The corrected generator compiled once with the unchanged compiler flags and warnings treated as errors. Its new executable SHA-256 is `7111720739fb63c81607939489d9f931c49d6eb47809e16c32e2b9a3f93173af`. The runner and its focused test passed AST syntax checks. The contract's18 source bindings,8 accepted input bindings, build record, and binary digest were checked without invoking execution mode. The fixed artifact directory, run record, and run log are absent. Original backend, SHAKE, projector, and accepted physical certificate checks were not replayed.

## Provenance

The [revision history](strong-quintic25-sl2-degree-ten-revision-history.json) preserves the original source/contract/build hashes, original build record, archived executable identity, and Git commit `cef56cd156577145856dcaaeaa86d887218689bf`. Only the two production files, two contract files, and build record were revised; the history, focused-test artifacts, and this handoff are new. The unchanged headers and mathematical plan remain bound by the contract. No aggregate result, input, independent physical verifier, or commit was modified by this revision task.

| Artifact | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| [strong-quintic25-sl2-degree-ten.cpp](strong-quintic25-sl2-degree-ten.cpp) | 632 | 32343 | `1384e4bdee01297de903dbe3d2b7e6e98b4e7beca93414f2e152dadc44189558` |
| [strong-quintic25-sl2-degree-ten.py](strong-quintic25-sl2-degree-ten.py) | 772 | 35433 | `144b85aa5bd7d97a7ab4d0f47813289acfa28695b0698a3298d11ec907f054f2` |
| [strong-quintic25-sl2-degree-ten-execution-contract.md](strong-quintic25-sl2-degree-ten-execution-contract.md) | 73 | 12530 | `71bb5fc378f9ac6b01472ccbb33723bbf91a46c2ee8e396348c9de0a43e089cf` |
| [strong-quintic25-sl2-degree-ten-execution-contract.json](strong-quintic25-sl2-degree-ten-execution-contract.json) | 142 | 9345 | `f601c90a74ee250cec3c3e5c0291d69cdfcce30487610f65c502f2c72acb4279` |
| [strong-quintic25-sl2-degree-ten-revision-history.json](strong-quintic25-sl2-degree-ten-revision-history.json) | 89 | 5597 | `f4e7fb28c28f5064fe00c93318608a55a3d816c61a202b31bf7a87e2b357f721` |
| [strong-quintic25-sl2-degree-ten-revision-synthetic.cpp](strong-quintic25-sl2-degree-ten-revision-synthetic.cpp) | 232 | 11339 | `0890330d612359ab99278778d5cc9fc97a0a3ea5e0bbd6b3403f3c6cb0081bd9` |
| [strong-quintic25-sl2-degree-ten-revision-synthetic.json](strong-quintic25-sl2-degree-ten-revision-synthetic.json) | 91 | 4233 | `602bd47367e4f0c5db0250beb72e0c474e3e62694dbeb2f85582fbcd88bac60e` |
| [strong-quintic25-sl2-degree-ten-runner-revision-synthetic.py](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.py) | 467 | 22826 | `3902af694af06eb15d513ce344ae99b723be363c2a20b09c11d1c246c572cf57` |
| [strong-quintic25-sl2-degree-ten-runner-revision-synthetic.json](strong-quintic25-sl2-degree-ten-runner-revision-synthetic.json) | 388 | 12608 | `c049577c8d7c0be00cd5a104626f1ba4e0040c70d681ad93136f7568302a2d7d` |
| [build-record.json](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) | 61 | 3219 | `dfc7d5fe7612e47dd7a7e081782c2c0d4ed244486d96cafa8bf454f35f853bcd` |

## Execution boundary

The [contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json) has SHA-256 `f601c90a74ee250cec3c3e5c0291d69cdfcce30487610f65c502f2c72acb4279`. This digest binds the completed implementation revision, not physical authorization. The independent bounded review uses the accepted whole-source audit and the final changed routines; it is a separate record. Root owns archival and any later decision to authorize the sole physical run. No physical rank result, strong25 theorem, or new RC range is claimed here.
