# Degree-ten author source and contract review

Date: 2026-10-07. Reviewer: Lacia, `/root/degree_ten_source_audit`. Status: **complete initial source review; hold physical execution pending the specific implementation corrections below**. This report identifies the archived, unexecuted implementation by its original hashes. It neither authorizes its execution nor silently approves a later revision.

The fixed mathematical recipe, incoming multiplicities, candidate byte path, extremal projector, physical signs, positive binary64 arithmetic, modular determinant, and retained witness design pass this source review. The final-summary writer and runner do not yet meet the complete outcome and cleanup contract. No degree-ten physical candidate, determinant, rank, strong25 statement, or new RC dimension is established here.

## Finding

The following corrections are required before treating the author package as ready for the sole physical run. They do not require changing the coefficient, prime, seed, candidate list, projector, pairing, or block order.

| Finding | Source location in the frozen version | Consequence and correction |
| --- | --- | --- |
| Final summary lacks a checked close | `write_final`, C++ lines 546–581 | The exception-enabled stream writes `generator-certificate.json` but relies on its destructor for the last flush/close. A close-time buffered I/O failure can be swallowed, allowing `main` to return zero with truncated summary bytes. Add an explicit checked close before returning; preserve partial artifacts and let failure reach the nonzero exit path. |
| Complete success is inferred only from the subprocess exit | Python lines 377–415 and 450–454 | `archive_index` hashes whatever files exist without parsing summary/block JSON or checking expected file coverage and byte lengths. Together with the previous defect, it can mark an incomplete certificate `complete_generator_success=true` if later index writes succeed. Before complete-success status, validate the fixed 75-block summary, all block metadata, successful check flags, determinant/pivot fields, exact binary lengths, file set, and weighted rank total. This is structural acceptance, not another numerical verification. |
| SIGTERM of the wrapper can leave the generator running | Python lines 360–375 and 444–447 | Caught exceptions and `KeyboardInterrupt` terminate and reap the child group, but the wrapper has no SIGTERM handler and starts the child in a separate session. Default SIGTERM of the wrapper bypasses its Python cleanup. Add signal-aware cleanup that terminates and reaps the separately-sessioned child, retaining an interrupted outcome. No ordinary cleanup guarantee is possible for SIGKILL or machine failure. |
| Basis allocation metric omits outer vector metadata | `Basis::storage_bytes`, C++ lines 198–200 and 233 | The field omits the heap arrays of vector objects owned by `mask`, `up`, and `down`: `3*76*24=5472` requested bytes. Correct the measured-capacity counter. The contract's 310,878,640-byte basis table already includes them, so the stated phase estimates and all mathematical arithmetic remain unaffected. |

The first three items concern execution reliability; the last is a small reporting defect worth correcting in the same revision. Root read the complete author source and concurred with this disposition. The source remained frozen during this review.

Preflight rejection has a narrower scope than a claimed run. Contract/build/coefficient checks occur before creation of the canonical run record, so a preflight failure is printed to stderr and returns without consuming the physical-run namespace. The plan says to record a failed binding but does not prescribe a persistent receipt file or require a preflight failure to consume the sole physical run. Retaining the invocation's error output and describing this boundary accurately are sufficient; this review does not require a new receipt subsystem or physical-run guard on rejected preflight. No automatic retry occurs in that path.

The three focused reports provide additional detail: [arithmetic and storage](strong-quintic25-sl2-degree-ten-source-arithmetic-review.md), [projector, seed, and physical algebra](strong-quintic25-sl2-degree-ten-source-projector-review.md), and [runner and archive](strong-quintic25-sl2-degree-ten-source-runner-review.md). Their scope is source review, not independent physical certificate reconstruction.

## Scope and independence

The lead reviewer read `ENTRY.md` in full, `input/README.md`, the pause checkpoint, both complete degree-ten plans, both execution-contract files, all five production source files, all three synthetic source files, all three saved synthetic reports, the build/archive records, the accepted product recipe, and the complete accepted degree-five theorem/review. The relevant current canonical-result entries were checked to preserve the accepted scope. The accepted character and degree-five certificate files were read as retained metadata for every required dimension and incoming rank; their physical arithmetic was not replayed. `AGENTS2.md` was not read.

The lead independently read all production source rather than treating the focused reports as a substitute. Three fresh helpers separately checked arithmetic/storage/threading, projector/seed/physical algebra, and runner/archive control flow. None contributed to the archived implementation. This team did not inspect or contact the independent physical verifier, and it did not use that verifier's source as an oracle. The independent reconstruction remains a separate later gate.

The only executed review helpers parsed already-existing source/JSON, performed integer arithmetic on frozen dimensions and constants, inspected file existence/size, and calculated SHA-256 hashes. No author runner was imported or invoked. No compiler, physical generator, verifier, synthetic suite, exterior tuple enumerator, SHAKE candidate stream, projected bank, rank trial, or accepted certificate replay was run. No author source, frozen plan/contract, accepted input, aggregate result, or other unit was edited by this review. No commit was made. The Markdown style skill was applied to the new review document.

## Imported coefficient and target

The accepted product chart specifies a rational invariant quintic basis by free coordinates `1333,1369,1376,1391,1393`, with pivot determinant 39434 modulo 65521. The all-ones tuple therefore defines one fixed nonzero rational $C$ over $\mathbb Z_{(65521)}$. Its accepted canonical reduced coefficient-vector hash is `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`; its 1,394 coordinates have 1,392 nonzero modular values. The modular support need not equal the rational support.

Python first binds the entire accepted input file by its frozen hash. In authorized execution mode only, `check_coefficient_import` parses its coefficient prefix and checks header, prime, count, mask size, weight, lexicographic order, canonical range, all five free coordinates, and the complete canonical coefficient hash. The C++ prefix reader repeats the structural checks and checks every reflected coefficient for Weyl invariance. It intentionally stops before the old degree-five material; it does not regenerate incoming columns. The direct executable's input path is not a replacement for the wrapper's hash binding. The intended run must use the reviewed wrapper and frozen files.

Every one of the 304 integer positions in the four C++ arrays was compared with retained accepted character data, the 75 plan rows, and all 50 accepted degree-five rank blocks. At spin zero the incoming rank is the accepted rank-four singlet minor; at spins $1,\ldots,48,50$ it is the accepted full source multiplicity. All other incoming entries vanish. Thus, for every $0\le j\le75$,

$$
b_j=m_{5,j}-\delta_{j0},\qquad n_j=m_{10,j}-b_j,\qquad w_j=\sum_{\ell\ge j}m_{10,\ell}.
$$

The comparisons pass, including the auxiliary spin 74 with raw dimension one and zero multiplicity/target. There are exactly 75 active spins, ordered $75,73,72,\ldots,0$. The checked totals are

$$
\sum_jb_j=1393,\qquad \sum_j(2j+1)b_j=53129,\qquad
\sum_jn_j=69529,\qquad \sum_j(2j+1)n_j=3215631.
$$

This checks existing metadata against the accepted theorem; it is not a new incoming rank computation. Oddness supplies the exact rational inclusion $C\wedge C\wedge\Lambda^5V=0$. No modular boundary-column replay is needed to establish that symbolic inclusion.

## Basis and candidate byte

`Basis::enumerate` recursively chooses increasing indices from zero through 24 and stops at ten choices. The pruning inequality uses the smallest possible remaining index sum; it cannot discard an admissible tuple. The traversal is lexicographic. Appending to the bank indexed by $j=120-\sum I$ therefore gives exactly the prescribed within-weight order. The minimum ten-index sum is 45, so the largest spin is 75. The source checks every bank size and every adjacent lexicographic comparison, including spin 74.

The dense mask index stores each tuple's local row number. It is shared across weights, but every subsequent lookup has a mathematically determined target weight: raising/lowering changes the sum by one; the complementary physical column has sum $120-j$. Thus no global weight offset is needed. All masks have 25 bits, all local indices fit uint32, and the source rejects missing indices.

The seed literal is exactly the 65 ASCII bytes

```text
syk-r-charge-concentration/strong-quintic25/p10-dense-v1/all-ones
```

`std::string(SEED)` excludes the C terminator; the source then explicitly appends one NUL byte, four low-to-high bytes of uint32 $j$, and four low-to-high bytes of uint32 $a$. Thus the SHAKE input has 74 bytes. Each candidate requests exactly $2w_j$ output bytes. Consecutive byte pairs are decoded as unsigned little-endian uint16, reduced modulo 65521, and stored as canonical integers. No locale, host-endian load, alternative seed, appended text, or extra terminator changes this recipe.

The SHAKE header's 24 round constants, lane indexing $x+5y$, theta parity, rho rotations, pi destination, chi update, iota, 136-byte rate, `0x1f` suffix, final `0x80`, little-endian lane absorption, and successive squeeze blocks agree with SHAKE256. The retained synthetic report covers generic known-answer, rate-boundary, and multi-block cases; it was read and hash-bound, not rerun. The focused projector/seed report separately checks the primary SHAKE specification.

`make_highest` visits precisely $a=0,\ldots,n_j-1$ once, grouped into batches of at most 16. Column batching does not alter the input bytes or projector. The in-memory $H$ bank is row-major, while its archive is written one complete column at a time in the fixed candidate order. There is no reserve candidate bank, candidate rejection loop, rank-dependent replacement, coordinate scan, alternate coefficient/prime, or automatic fallback.

## Projector

For a target tuple containing $k$, its raising predecessor replaces $k$ by $k+1$ and has coefficient $k+1$. Its lowering predecessor replaces $k$ by $k-1$ and has coefficient $25-k$. A surviving adjacent replacement cannot cross another index, so its exterior sorting sign is positive. Collision terms are skipped. These caches are the actual exterior derivations of $Ee_i=ie_{i-1}$ and $Fe_i=(24-i)e_{i+1}$, not arbitrary sparse maps selected only to pass an $EH$ check.

The header sets $a_0=1$ and implements

$$
a_k=-\frac{a_{k-1}}{k(2j+k+1)}\pmod{65521}.
$$

This is exactly $(-1)^k/[k!(2j+2)_k]$. For $1\le k\le75-j$, every individual denominator factor is at most 150, and the pair product is at most 5700. Hence every denominator is a unit at the fixed prime. The accepted coefficient-chart denominators are also units. The upward chain and backward Horner descent compute $\sum_k a_kF^kE^kv$ in the stated operator order. No transposition or factorial normalization is missing.

On weight $j$, the identity

$$
EF^kE^k=F^kE^{k+1}+k(2j+k+1)F^{k-1}E^k
$$

gives cancellation of successive coefficients and $EP_j=0$. The maximum-spin cutoff gives $E^{76-j}=0$, and $P_j$ fixes every vector in $\ker E$. These are identities over $\mathbb Z_{(65521)}$ for the actual exterior representation. They also justify the rational lift of independently checked retained highest vectors without invoking modular semisimplicity.

Each gather row has at most ten terms of coefficient at most 24, and canonical residues give the exact uint32 bound $10\cdot24\cdot65520=15724800$. Scalar multiplication and the subsequent addition use uint64 before reduction. Intermediate arrays retain the correct absolute-weight and batch strides. The two downward accumulators are large enough for every level; inactive trailing entries are never addressed by the validated gathers. The final complete $EH$ check reuses the spare array. At spin 75, the absent higher weight makes this check vacuous for the correct mathematical reason.

## Physical pairing

For a degree-ten tuple $J$ of weight $j$,

$$
We_J=(-1)^{\sum J+45}e_{\rho(J)}=(-1)^{j+1}e_{\rho(J)}.
$$

For disjoint quintic $S$ and ten-tuple $I$, the remaining ten-tuple $R$ is uniquely the complement of $S\cup I$, and $J=\rho(R)$ has the same weight as $I$. Sorting $S,I,R$ to the top coordinate contributes

$$
\operatorname{inv}(S,I)+\operatorname{inv}(S\cup I,R)
=\operatorname{inv}(S,I)+(75-j)\pmod2.
$$

The Weyl exponent $j+1$ cancels the second term. Thus the C++ coefficient sign $(-1)^{\operatorname{inv}(S,I)}$ is the literal sign of $\operatorname{top}(C\wedge e_I\wedge We_J)$. A matrix entry has one complementary quintic support, not a sum of unrelated supports. Zero modular coefficients may be skipped because only the exact reduction is needed.

CSR columns are sorted/coalesced, reduced, and checked against the proved 273-entry row bound. Every stored transpose coefficient is checked by a full row lookup, so raw symmetry is exhaustive. Analytically, the ordinary top pairing on two even degree-ten factors is symmetric, and $W^2=1$, $\det W=1$, $WC=C$ imply symmetry after the Weyl twist. On each rational irreducible summand, a highest vector pairs nontrivially with its Weyl lowest vector. Consequently the highest-weight radical is exactly the kernel of multiplication by $C$ on that multiplicity space.

## Exact arithmetic and worker

The selected implementation uses explicit AArch64 binary64 FMA, not packaged BLAS. Darwin arm64, NEON, four workers, binary64 radix/precision, no fast-math, and round-to-nearest are fixed by source/build checks. The build flags are `-O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror -fno-fast-math -ffp-contract=off -pthread`. Explicit `vfmaq_f64` and the scalar `std::fma` tail retain their specified fused semantics.

The sparse image begins at positive zero and sums at most 273 nonnegative canonical products. Its bound is

$$
273\cdot65520^2=1171953619200<2^{41}.
$$

The source converts each exact integer result to int64 and applies integer remainder before storing $F$. The Gram inputs are therefore canonical again; the backend independently checks every input entry. Its full dot bound is

$$
70922\cdot65520^2=304458954508800<2^{49}<2^{53}.
$$

Every product and positive partial sum is exactly representable, including partial sums continued across row panels. There are no subtractive intermediates, reduced-precision dispatches, approximate determinant decisions, or unbounded unreduced inputs. Range/integrality/symmetry checks supplement this source proof; they are not offered as its substitute.

The 4-by-8 microkernel computes the intended $H$-column/$F$-column pairs. Packing fits its allocated 128-by-256 buffers. Ragged tiles use private zero-padded 32-double arrays and copy back only valid cells. Four workers own disjoint 128-row output tiles; read-only inputs and private packing/tail buffers eliminate data races. Sparse-action workers likewise own disjoint output rows, with atomic progress/cancellation and a mutex-protected exception pointer. Only worker zero emits phase progress. Both launch-failure paths join started threads before propagating failure. In-flight work in the same block may finish while threads are joined; no later block can begin after the exception.

Exact forward elimination uses the first available nonzero pivot row, canonical uint32 entries, uint64 products, modular inversion, and swap parity. Previous columns of active rows are already zero, so swapping only the trailing part is equivalent to a full row swap. The retained ordered pivot transpositions and values determine the determinant. A zero pivot column certifies determinant zero; the code correctly stores `rank_certified:null` rather than misidentifying that column index as the matrix rank.

## Storage and archive

Static arithmetic on every frozen dimension reproduces the operation and storage figures. No tuple or bank was constructed to obtain them.

| Quantity | Checked value |
| --- | ---: |
| All nonnegative-weight masks, including spin 74 | 1,669,841 |
| Retained active-block masks | 1,669,840 |
| Retained H entries | 2,516,169,063 |
| Retained Gram upper-triangle entries | 58,728,390 |
| H archive bytes | 10,064,676,252 |
| Gram archive bytes | 234,913,560 |
| Mask archive bytes | 6,679,360 |
| Complete planned binary archive bytes | 10,306,269,172 |
| Logical Gram multiply-accumulates | 4,579,760,435,623 |
| Implemented Gram lane multiply-accumulates, including zero padding | 4,591,561,192,864 |
| Exact forward-elimination trailing-entry bound | 74,172,009,649 |
| Basis/index/operator requested payload | 310,878,640 bytes |
| Maximum batch-16 upward-chain payload | 106,869,824 bytes |
| Maximum two-accumulator payload | 9,078,016 bytes |
| Peak projection-phase requested payload, spin 13 | 836,782,804 bytes |
| Peak Gram-call requested payload, spin 13 | 3,270,450,660 bytes |
| Peak full conversion-phase requested payload, spin 13 | 3,285,909,608 bytes |

The full conversion phase has $24w_jn_j+12n_j^2$ bytes of dense arrays, plus basis and CSR. There is no full int64 Gram copy. Backend packing exists during the preceding Gram call, when uint32 Gram storage has not yet been allocated, so adding both lifetimes simultaneously would overcount. The contract's phase maximum is correct. The source explicitly releases large physical banks before elimination. The projector chain/accumulators have already been destroyed before kernel/Gram assembly.

These are requested payloads, not implementation-independent promises about allocator slack or RSS. The contract excludes small coefficient vectors, fixed stack objects, stream/runtime buffers, thread stacks, and allocator overhead. C++ `reserve` can allocate capacity beyond its request; actual capacities and peak RSS must be observed in a future run. The 5,472-byte basis counter correction is needed for the stated measured-capacity scope. No present free-memory, disk-availability, throughput, or completion-time claim was inferred from the old machine observation.

Normal completed blocks retain mask, H, Gram triangle, and block JSON, for 300 block files, followed by `generator-certificate.json`. The runner adds its reserved index afterward. The H archive is complete and column-major; the Gram triangle uses increasing row then column. Both are native uint32 only after compile-time little-endian/size checks. The Gram is saved before destructive elimination. Candidate identity is spin plus column number; the index binds the fixed recipe and rational projector. Block records retain all dimensions, incoming targets, determinant/pivot data, consistency flags, work counters, elapsed time, and RSS.

At the first zero determinant, the main loop writes that completed failed block and stops before generating later candidates. An exception leaves completed and partial files intact; no cleanup deletes them. Raw basis/operator construction happens before the spin loop as explicitly planned. It is not a later spin's candidate-bank construction. A nonsymmetric Gram retains its full diagnostic matrix. The defects listed above limit outcome reliability until repaired, but no hidden retry or change of mathematical recipe was found.

## Runner guard and provenance

The default mode is build-only. Execution is a distinct flag plus exact reviewed contract digest; the flag is a procedural guard, not authorization. Execution checks all current source/input/plan/build identities, platform, canonical executable, and accepted coefficient hash; it never rebuilds automatically. Both early and prelaunch existing-path checks reject the canonical artifact, run record, or log, including symlinks. Exclusive creation of the run record prevents ordinary concurrent wrappers from both claiming the fixed run. No output override, resume, automatic deletion, or retry exists.

The nonblocking byte reader and 20-second heartbeat do not depend on receiving complete lines. Caught exceptions terminate the child group and preserve partial artifacts; SIGTERM needs the correction already identified. After exit, the index binds every discovered artifact hash, source/input/plan identity, build/binary identity, recipe, and lift. The external run record binds the index and log. The required structural gate should verify completeness before assigning complete-success status, without recomputing EH, Gram entries, or determinants.

All 12 contract source bindings, eight accepted-input bindings, and two plan bindings match current bytes. The build-record hash matches the contract. The canonical executable path is absent; the archive record's temporary path is present as an ordinary 123,960-byte file with exactly the recorded binary hash. The canonical artifact directory, run record, and log are absent and are not symlinks. This is a present metadata observation, not independent proof of every historical action.

The archived executable was not restored or invoked. Restoring it would only address the missing-path guard; the current source defects still require a deliberate revision. Any source revision requires refreshed build/source/contract bindings and a new reviewed identity before physical execution. The original identities below remain the permanent subject of this initial review.

## Source binding

SHA-256 values were computed from the current frozen files during this review. They identify the reviewed version and are not execution-approval tokens.

| Artifact | SHA-256 |
| --- | --- |
| [Generator](strong-quintic25-sl2-degree-ten.cpp) | `21199d5a909ff05e7bc41d453d903b1043f84814737d9431a02899b2afa5e8ac` |
| [Runner](strong-quintic25-sl2-degree-ten.py) | `047a9159c06e6809d5ded787b4ea4d5f7ce827e94c284db687761ab7cf126166` |
| [Backend](strong-quintic25-sl2-degree-ten-backend.hpp) | `c12a5f64f41e1330bbd3e4973edfec25e4f46e3c13b12eae2665a756f9311cea` |
| [Projector](strong-quintic25-sl2-degree-ten-projector.hpp) | `59e4d3eeb71953bb1d16fd9c736b4cd04705307fd113b3aad06452571f5d1936` |
| [SHAKE](strong-quintic25-sl2-degree-ten-shake.hpp) | `ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210` |
| [Plan Markdown](strong-quintic25-sl2-degree-ten-plan.md) | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| [Plan JSON](strong-quintic25-sl2-degree-ten-plan.json) | `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549` |
| [Contract Markdown](strong-quintic25-sl2-degree-ten-execution-contract.md) | `8417c37854f67be433880d4f0dc4ec5a4b9ebbec0c41e5d29dc58baa1b7f5e22` |
| [Contract JSON](strong-quintic25-sl2-degree-ten-execution-contract.json) | `c1fc806d51e62f22a89f0fdea3f8f15f412e106d9eb8a56d0532daf97ee2d309` |
| [Build record](../work/strong-quintic25-sl2-degree-ten-build/build-record.json) | `77f01b934a49f88cc864031de8d0aabb26b0da33ebcfde0ff1cc7edf3e656246` |
| [Archive record](../work/strong-quintic25-sl2-degree-ten-build/archive-record.json) | `7337a800afcffc3effd53bf1c98ab53482dd3cc967e0bd2bb032ad7b7126987c` |
| Archived executable | `0ea338116115cb86b48c4e65083e7cc53a58592ce396dc45df35bf626452da25` |
| [Backend synthetic source](strong-quintic25-sl2-degree-ten-backend-synthetic.cpp) | `0fe40e809a7d8cf93c18a30c9bbcecf72b7d2ce10adca9acfca80e9d300ca394` |
| [Backend synthetic report](strong-quintic25-sl2-degree-ten-backend-synthetic-result.json) | `0960262e350fa4e4f7dc77eca1728fccf4fe5617d5fe1e5b6037074155c1e892` |
| [SHAKE synthetic source](strong-quintic25-sl2-degree-ten-shake-synthetic.cpp) | `1f67371ddacb64232bd42853b97e6b6dd2a3a89b0202f83c691c4f3fe0b61e5d` |
| [SHAKE synthetic report](strong-quintic25-sl2-degree-ten-shake-synthetic.json) | `d3283a97a9f7f4176dad1e5913327432b078e1c04e0b73ce99b784c991b8e34f` |
| [Projector synthetic source](strong-quintic25-sl2-degree-ten-projector-synthetic.cpp) | `0ea1047d8304419010260a09d78a0624c915ed218d3fdb74fbfc306392a1e145` |
| [Projector synthetic report](strong-quintic25-sl2-degree-ten-projector-synthetic.json) | `721afe81f750a67b6ca72958eccec5e0059ef1437c88f3230cf2eee60fe33494` |
| [Accepted character metadata](strong-quintic25-sl2-character-count.json) | `9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99` |
| [Accepted product recipe](strong-quintic25-sl2-product-plan.json) | `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72` |
| [Degree-five theorem](strong-quintic25-sl2-degree-five.md) | `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522` |
| [Degree-five review](strong-quintic25-sl2-degree-five-review.md) | `37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d` |
| [Degree-five certificate](strong-quintic25-sl2-degree-five-certificate.json) | `1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c` |
| [Accepted coefficient input](strong-quintic25-sl2-degree-five-input.txt) | `df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59` |
| [Accepted full-space GCW25 source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md) | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` |
| [Accepted full-space GCW25 review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` |

The saved synthetic reports attest 24 backend cases with 532,163 integer-reference entries and 19 rejected-contract cases, 219 generic SHAKE comparisons per saved build, and 1,920 abstract-module projector calls plus 16 malformed-input checks per saved build. Their complete sources/reports were read and hash-bound. These historical synthetic results do not test the newly identified final-summary/runner failure paths, and this review did not repeat them. A later correction should validate its own changed failure paths with focused nonphysical tests, then freeze its new build and contract; it should not silently reuse the old executable identity.

## Acceptance boundary

After source correction and a separately authorized fixed run, a nonzero determinant in every block would supply the lower rank bound $n_j$. The accepted incoming image lies in the rational radical and supplies the opposite bound. Because every relevant denominator is a unit, the modular witness lifts and proves $H_C^{10}=0$ only after complete certificate reconstruction and review.

The retained-witness shortcut remains valid: independently check every entry of $EH=0$, take the canonical integer representative $\widetilde H$, and use $P_j\widetilde H$ as a rational lift reducing to the archived bank. Reconstruct every physical Gram entry and determinant. That validates the full witness without rerunning every original seed-projection chain. It does not by itself prove $H=P_jv$ for the original SHAKE candidates. This source/provenance review addresses that deterministic-generation path conditionally on the actual bound execution; no execution provenance exists yet.

The resulting vanishing open is in the full quintic coefficient space. Its intersection with the accepted full-space GCW25 open, followed by duality, would prove existential strong25, possibly at a different coefficient. It would not automatically establish degrees six through nine for the invariant all-ones $C$. The universal RC conjecture remains open, and this audit is implementation progress only.
