# Septic degree-ten preflight review

Date: 2026-10-08. Reviewer: Lacia, `/root/ballot_generic_multiplier`. Verdict: **PASS for the complete frozen mathematical plan, physical implementation, and corrected launcher before execution**. This review does not certify a critical determinant or degree-ten exactness. No physical matrix, candidate calculation, or old certificate was executed or replayed by this review team.

The reviewer read the complete plan, main program, both new headers, reused SHAKE header, synthetic harness and report, final launcher, fixed-candidate proof, feasibility note, accepted incoming reconstruction and its whole review, and accepted common seed bridge and its whole review. The earlier quintic proof was read as background only. Independent component reviewers `/root/ballot_generic_multiplier/level_inverse` and `/root/ballot_generic_multiplier/generic_matching` separately checked the mathematics and static code/arithmetic and returned PASS. Neither wrote the physical implementation. The whole-review author additionally wrote and ran the bounded mock-only launcher test described below. The Markdown style skill is applied.

## Frozen binding

All thirteen direct input bindings in the final launcher were checked against the current files. The launcher itself and the additional review evidence are bound here. Paths are relative to this file unless otherwise shown.

| Material | SHA-256 |
| --- | --- |
| [Complete plan](strong-septic27-sl2-degree-ten-plan.md) | `6fb2429488b2ccd7b086b76d50b7504609af12b5f34a6b4096b0c5b884513585` |
| [Physical main](strong-septic27-sl2-degree-ten.cpp) | `a45f0bd60c4b1b937ed60b0c99537bee91800e3dd09f368b237de7279c052070` |
| [Binary64 backend](strong-septic27-sl2-degree-ten-backend.hpp) | `262e5608db217008c8c00b1664fbe0b9fe861817145449530022bfa50c6eb505` |
| [Projector](strong-septic27-sl2-degree-ten-projector.hpp) | `86bffe5c247eef5f5da29157affca9eb9467c00150dfc7033dde9ec1ed940f68` |
| [Read-only SHAKE header](strong-quintic25-sl2-degree-ten-shake.hpp) | `ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210` |
| [Final launcher](strong-septic27-sl2-degree-ten-run.py) | `c31c8f77427d990fd8a9dd2a0408f4802a7a792520b2bfd4a38d8ce36e503115` |
| [Compiled physical executable](../work/strong-septic27-sl2-degree-ten-build/generator) | `9e379d1c962673db68d27a658cad0824be9b7597064b1c38bd8f0e94ae794542` |
| [Header synthetic harness](strong-septic27-sl2-degree-ten-backend-test.cpp) | `4f049bb61104f8125d6bcc29ec1ab4104710ff4da7ad38ca8fff77be7b0fedb3` |
| [Header synthetic report](strong-septic27-sl2-degree-ten-backend-test.md) | `8f285bb584ede2d3fe95eb335b9dc5de887701827c7035edae3163b5a5b34a61` |
| [Fixed rational coefficient definition](strong-septic27-sl2-candidate.md) | `fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b` |
| [Exact coefficient input](strong-septic27-sl2-candidate-artifact/coefficient.txt) | `95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798` |
| [Accepted incoming proof](strong-septic27-sl2-incoming-independent.md) | `a694bb823da70aa6510bc7880e5adf162c8d52b325d48ce50006942fda5ebf6f` |
| [Accepted incoming whole review](strong-septic27-sl2-incoming-independent-review.md) | `bca6d22905eb30ead4a73dd9965a4a94d252737cf82d6c8dd0d8d66c205803fd` |
| [Incoming independent report](strong-septic27-sl2-incoming-independent-artifact/report.json) | `6941036c1636ab36c559b30577876e976a47e313163a301de5306d5d670278c7` |
| [Mock-only launcher harness](strong-septic27-sl2-degree-ten-launcher-synthetic.py) | `8b0eebcd3e0b007ca56c257e3e8f50c4bcd2861e455f312e49071aa1705f14a2` |
| [Mock-only launcher result](strong-septic27-sl2-degree-ten-launcher-synthetic.json) | `3793e481b438d2537021d99d0a899a23e2764a6f76d2a6f21f75cfd0b620b566` |
| [Accepted common seed bridge](common-degree-ten-seed-bridge.md) | `1d9a9843a5e2a7f7c9bfd4c2a339ff0e0bc62e1824c45c612de3f6133315fb00` |
| [Common bridge whole review](common-degree-ten-seed-bridge-review.md) | `baf819992847733eb59d4b13d96c2a566d3dadb3bdaa57c4b1f3c20234cc1cba` |

Root reported that the frozen main compiled successfully without warnings under the exact command in the plan. This reviewer checked the resulting executable digest and did not invoke it. The launcher records that command and working directory, its own digest, and the supplied digest of this final review, in addition to the thirteen fixed bindings. It checks the complete binding again after execution. This review's own hash is supplied externally to avoid a circular self-hash.

## Mathematical check

The coefficient is the rational invariant $C=P_{7,0}v$ over $R=\mathbb Z_{(65521)}$, with the prescribed integer SHAKE seed. The accepted incoming package proves injectivity of $C:\Lambda^3V\to\Lambda^{10}V$ for that same rational coefficient, not merely for some invariant residue array. Its complete proof and review were read; its physical certificate was imported without replay. Thus $I_C=C\Lambda^3V$ has dimension $2925$ and is contained in the next kernel by $C^2=0$.

The pairing $A_C(x,y)=[Cxy]_{\mathrm{top}}$ on degree ten is symmetric and has radical exactly the outgoing kernel. For the stated Weyl element, $W^2=1$, $\det W=1$, and $WC=C$. On a ten-tuple of weight $j$, the Weyl sign is $(-1)^{j+1}$. For disjoint supports in the pairing, the sorting exponent is $\operatorname{inv}(S,I)+85-j$. Their sum differs from $\operatorname{inv}(S,I)$ by the even integer $86$. Therefore the implementation's literal entry is exactly

\[
M_j(I,J)=(-1)^{\operatorname{inv}(S,I)}C_S.
\]

The complement and reflection in `make_kernel` preserve weight: the computed $J$ has index sum $130-j$. Each matrix entry uses its unique actual complementary coefficient. All transpose entries are checked, rather than only a sample.

The raising and lowering cache coefficients are the actual adjacent-index derivations. Allowed moves cross no occupied index. The projector coefficient recurrence is

\[
a_k=-a_{k-1}/\bigl(k(2j+k+1)\bigr),
\]

which gives the stated rational extremal projector. Its denominator factors are at most $170$, hence units in $R$. The Horner evaluation and complete $EH=0$ check implement this formula, including the raw spin-84 bank and the vacuous outgoing check at spin 85. No modular semisimplicity is required.

Every retained highest bank has a rational lift: apply $P_j$ to its canonical integer lift and use $P_j|_{\ker E}=1$ after reduction. The fixed rational coefficient itself must retain its original projected definition. The reviewed implementation and launch provenance separately bind the prescribed SHAKE candidate list; the highest equation alone would not prove compliance with that list.

For each spin, a nonsingular order-$n_j$ Gram gives $n_j$ independent rational highest images. The actual incoming radical bounds this multiplicity rank above by $m_{10,j}-m_{3,j}=n_j$. Summing the characteristic-zero irreducible dimensions gives

\[
\operatorname{rank}(C:\Lambda^{10}V\to\Lambda^{17}V)
=\sum_j(2j+1)n_j=8433360=8436285-2925,
\]

and hence $H_C^{10}=0$, conditional on all required Gram certificates passing. A quotient chart or a preselected complement is not assumed. A zero selected Gram proves only failure of this certificate, not a physical rank defect.

The conditional strong27 and septic RC40 consequences in the plan agree with the accepted common bridge at its exact scope. The full coefficient-space open may move away from the invariant witness. No additional lower vanishing or auxiliary action on the original fixed $C$ is inferred.

## Implementation check

Small integer arithmetic on the literal arrays verified all 86 relations $m_j=w_j-w_{j+1}$ and $n_j=m_j-b_j$, the weighted dimensions, and the 85 active spins. Spin 84 is skipped only as a Gram target. The maxima are $w_0=165821$ and $n_{21}=4976$.

The row bound $\binom{17}{6}/7=1768$ is valid. The largest CSR capacity is $293171528$ entries, below $2^{32}$. Mask shifts, tuple sums, raw indices, CSR offsets, and local loop bounds are within their stated integer widths. Aggregate work and storage counts use 64-bit arithmetic.

Canonical residues make every sparse dot a nonnegative integer at most $7589794867200$, and every full Gram dot at most $711848062598400<2^{50}$. Every partial sum is bounded by its full dot. The explicit ordinary binary64 FMA paths are therefore exact, including packed-panel accumulation and padded tails. The sparse image is reduced before the Gram multiplication. The four workers own disjoint output rows; their scratch spaces are separate. No tolerance or floating determinant is used.

Projector gathers are bounded by $17035200$, safely uint32. Modular products use uint64. The two-buffer descent dimensions, denominator recurrence, complete input checks, and final highest checks are consistent. Elimination records actual row pivots, accounts for row-swap signs, and stops at the first zero pivot without treating its position as a rank.

The code frees `Hu` after its complete archive write and conversion to `Hd`, before allocating `Fd`; no unused uint32 image bank remains. The independently reproduced dominant owned-array estimate is $12491624112$ bytes, or $11.633731529$ GiB, at spin 13. The basis/cache term is $992768772$ bytes and the separate maximal projector workspace is $296494888$ bytes. This count is distinct from process RSS and excludes the small runtime, allocator, and other-process overhead stated in the plan.

The complete archive payload is

\[
56166271292+1211584932+17204208=57395060432\text{ bytes}.
\]

Highest banks are archived column by column although their working arrays are row-major. Gram triangles are retained by increasing row and then increasing column at or above the diagonal, before destructive elimination. Masks, pivot records, partial evidence on failure, and the terminal generator record are retained. The program fixes its seed, prime, coefficient, counts, and descending spin order and stops before generating a later spin after a zero determinant.

## Synthetic check

The complete fresh header harness and report were read. Both native and portable output streams and all four empty build/run diagnostic logs were inspected. The two executable digests and two output-stream digests match the report. Each variant passed 24 complete Gram cases, 532163 entry comparisons against an independent uint64 reference, and 19 backend rejection cases. The abstract-module projector checks passed 3936 calls, ten additional calls with zero spaces extended through weight 85, and 16 invalid-input cases. These synthetic executions were performed by the header author and were not rerun by this review team.

The tests cover tile and panel boundaries, zero and odd tails, all workers, maximum contracted length, canonical-residue limits, input aliasing, gather coefficient 26, the enlarged weight cutoff, and denominator rejection. Their role is implementation validation; they provide no physical determinant or throughput evidence.

## Launcher correction

The first launcher version had no cleanup around a running child when streaming, logging, or console output failed or was interrupted. It could also omit terminal failure provenance after a post-run binding or hashing error. This was reported before acceptance and corrected by the root author. The final bound version catches `BaseException`, terminates and waits for a live child, uses a bounded kill-and-wait fallback after timeout, records cleanup failure if necessary, closes stdout, preserves the start lock and partial log, and attempts a distinct terminal failure record. It retains the child PID. JSON scalar lines no longer cause an unchecked `.get` call.

The corrected launcher enforces the coefficient digest and the accepted same-coefficient incoming proof/review/report, rather than relying solely on the C++ reader's structural checks. It refuses existing run destinations and requires at least 64 GiB free disk. It preserves exit status, hashes all retained files after execution, and records partial hashing progress on failure. No alternate seed, candidate, or automatic retry path exists.

The reviewer ran the bound mock-only harness with `uv run python`. It imports a temporary copy of the frozen launcher, replaces `Popen` with a fake process object before calling `main`, and substitutes only temporary dummy bindings and metadata. It starts no real subprocess and reads no physical coefficient or matrix. All 17 cases passed: normal success, zero-determinant stop, six prelaunch refusal cases, spawn failure, stdout failure, interruption, retained-log failure, console failure, terminate timeout with kill fallback, recorded cleanup failure, post-run binding change, and partial artifact-hash failure. The checks verify child cleanup calls, PID retention, terminal records, partial logs, and preservation of the no-retry start lock.

An initial harness-only assertion encountered Darwin's `/tmp` versus `/private/tmp` normalization before any mocked launch. Resolving the temporary root corrected that test setup. The frozen launcher was unchanged by this correction. The retained final report binds the final harness and launcher hashes.

## Disposition

No remaining blocking mathematical, arithmetic, indexing, retention, or launcher defect was found in the bound package. This PASS completes the requested pre-run review of one prescribed critical calculation. The physical result is still unknown. Acceptance of degree-ten exactness, strong septic27, or the conditional RC extension still requires a successful critical certificate and complete independent physical reconstruction with whole-proof review. No aggregate result or accepted quintic file was changed by this review.
