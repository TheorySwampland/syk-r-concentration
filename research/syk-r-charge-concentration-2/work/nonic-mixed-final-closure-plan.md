# Final mixed closure plan

This is a metadata integration plan for the six rows that remained after the accepted 12-orbit, 992-character snapshot. It launches no numerical job and does not revisit the existing reduction, incoming, rank-open or whole-family transport proofs. Ordinary020 closed while this plan was being prepared and is now included in the [live ledger](nonic-mixed-restored-ledger.json), giving 13 accepted rows and 1001 characters. Every other conditional value below remains excluded until its actual reports close.

## Row dependency

| Mixed orbit | Weight | Required new endpoint | Already accepted partner | Conditional wall rank lower bound | Wall dimension | Incoming lower bound |
| --- | ---: | --- | --- | --- | ---: | ---: |
| 00,b0 | 1 | old000 B/X/S and specified S minor 10962 | old201 wall, rank 37806 | \(2(14095)+10962+37806=76958\) | 76968 | 10 |
| 00,b1 | 6 | ordinary010 complete physical kernel, saved U/Z/H2 and terminal minor 442 | old211 wall, rank 39124 | \(38754+39124+442=78320\) | 78330 | 10 |
| 00,b2 | 9 | ordinary020 aggregate, now closed | old221 wall, rank 40384 | \(39372+40384+1064=80820\) | 80824 | 4 |
| 11,b0 | 1 | original specified B001 minor, rank at least 18540 | χ27 wall, rank 42554 | \(42554+2(18540)=79634\) | 79641 | 7 |
| 11,b1 | 6 | original specified B011 minor, rank at least 17358 | χ91 wall, rank 43586 | \(43586+2(17358)=78302\) | 78306 | 4 |
| 11,b2 | 9 | original specified B021 minor, rank 17556 | old220 wall, rank 44564 | \(44564+2(17556)=79676\) | 79676 | 0 |

Each row's conditional raw-nullity bound equals its listed incoming lower bound, so each would give \(h^{11}=0\). The original B021 is square of size 17556 and the specified minor is the entire matrix; its incoming dimension is zero. B001 and B011 have sizes 18543 and 17360, respectively. Their specified minors establish full-B rank lower bounds, rather than exact ranks of the full B matrices.

## Endpoint

The old000 root chain is documented in [old000 source restoration](nonic-retained-star-000-check.md). Its actual final endpoint is `work/nonic-retained-star-000-minor-report.json`, with `physical_S_rank_lower_bound`; the inherited mixed aggregate must bind this endpoint and its new B/X/S provenance reports. No physical kernel is required. The planned new mixed file is `work/nonic-mixed-inherited-000-201-restoration.json`.

The three specified-square endpoints are:

* `work/nonic-specified-square-001-check-report.json`
* `work/nonic-specified-square-011-check-report.json`
* `work/nonic-specified-square-021-check-report.json`

Each accepted endpoint must establish `factor_identity_verified=true`, zero residuals and the actual `certified_selected_minor_rank`. A full specified minor additionally reports `status="specified_original_ordered_minor_restored"` and `specified_minor_full_rank=true`; a lower valid rank still supplies a usable bound. Its linked `native_result`, `preparation_manifest`, `export_report` and `factor_report` supply the closed evidence. The full-matrix lower-bound field is `full_B_rank_lower_bound`; a full-B exact-rank claim is used only if explicitly certified. The new mixed aggregates will be `work/nonic-mixed-inherited-27-001-restoration.json`, `work/nonic-mixed-inherited-91-011-restoration.json` and `work/nonic-mixed-inherited-220-021-restoration.json`.

For these four inherited rows, each new aggregate will record the actual dimension, wall rank lower bound, raw-nullity upper bound, generic incoming lower bound, orbit weight and accepted source hashes. It will reference the existing zero-perturbation, old-orbit open-intersection and whole-family transport argument in [the mixed route](nonic-mixed-grading-route.md), without repeating that argument. Individual old witness labels will not be asserted to form a literal quotient pair.

The ordinary-coupling owner supplies `work/nonic-mixed-saved-product-010-restoration.json` after its actual terminal closes. The already closed [ordinary020 aggregate](nonic-mixed-saved-product-020-restoration.json) is consumed as published. Each row is added to the live ledger only from its actual closed aggregate; announced targets are not entered.

The zero bounds in the table are expected targets, not acceptance requirements. With ordinary010 and ordinary020 closed, write \(\delta_{000}=10962-r_{S000}\), \(\delta_{001}=18540-r_{B001}\), \(\delta_{011}=17358-r_{B011}\), and \(\delta_{021}=17556-r_{B021}\) for any nonnegative shortfalls in the actual certified ranks. Their additional weighted cohomology allowance is
\[
\Delta=\delta_{000}+2\delta_{001}+12\delta_{011}+18\delta_{021}.
\]
The desired global result still closes whenever \(\Delta\le180\), because \(274+\Delta\le454\) and \(739+\Delta\le919\). A valid complete factor identity at lower rank is not a mathematical failure and does not trigger a new factorization or resampling. Actual aggregation always records the certified rank and resulting bound.

## Global record

Only after all 18 rows have accepted bounds will new files `work/nonic-mixed-global-closure.json` and `work/nonic-mixed-global-closure.md` be published. They will bind the final live-ledger hash and one immutable mixed aggregate per orbit, including each aggregate's byte count and SHA256. The already accepted \((OO,b=0)\) row currently links two old-root aggregates; a new minimal `work/nonic-mixed-inherited-27-201-restoration.json` will package that existing accepted consequence so the global record has 18 orbit leaves. This changes no old certificate and runs no proof or numerical check.

The global record will use the existing common irreducible coefficient family \(C_0+\gamma\), where the old charges are zero and 1033, together with the established whole-family transports. Each restored bound supplies a nonempty rank-open condition in that family. The finite intersection with the accepted incoming-open condition is nonempty. This is a generic existence argument; it does not claim that all retained numerical certificates use one unchanged coefficient tuple.

At completion, metadata arithmetic must give 18 orbits, 1024 characters, no missing bound, weighted incoming dimension 465 and weighted cohomology upper bound
\[
2(131)+12(1)=274.
\]
The raw-nullity upper bounds then sum to
\[
274+465=739.
\]
These are the expected totals when every remaining zero target is attained; otherwise the record uses the actual totals and compares them with 454 and 919. The 18 row dimensions must sum with weights to 84672315. If the actual raw bound is 739, the corresponding summed wall-rank lower bound is 84671576. Both sums will be recorded directly from the accepted rows, with their source hashes, rather than inferred from historical suspended rows. The compact Markdown record will state the common-family intersection and the actual inequalities, reference the accepted structural arguments, and distinguish the generic theorem from a fixed sampled coefficient. Existence in the common family supplies a nonempty rank-open condition in the full coefficient space. The main research owner intersects that open with the separate action open and derives the consequence for \(N=32\) using the accepted action bound 455.
