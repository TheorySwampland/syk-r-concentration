# Specified square minor result

The originally prescribed ordered minors for B001, B011 and B021 are restored over F251. Each case used one sparse export, one safe S/T factorization of that prescribed minor, and one independent complete LU check. All 953,244,900 checked entries have zero residual. No alternative minor was searched and no numerical stage was replayed.

| Case | Literal character | Original B size | Certified prescribed minor rank | Determinant in prescribed order | Checked entry count | Complete B conclusion |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 001 | 1024 | 18,543 | 18,540 | 78 | 343,731,600 | Rank at least 18,540 |
| 011 | 1088 | 17,360 | 17,358 | 185 | 301,300,164 | Rank at least 17,358 |
| 021 | 1344 | 17,556 | 17,556 | 106 | 308,213,136 | Rank exactly 17,556 |

The terminal reports are [B001](nonic-specified-square-001-check-report.json), [B011](nonic-specified-square-011-check-report.json) and [B021](nonic-specified-square-021-check-report.json). Each has status `specified_original_ordered_minor_restored`, an independently certified full-rank selected minor, and an empty complete residual stream. The original-order determinants agree with the historical recorded values.

## Identity

The source selectors retain the exact order saved in the original rank metadata. The sparse exporter verifies every original coordinate and canonical residue, checks the complete original stream hash, and produces `M[i,j] = B[R[i],C[j]]`. The fresh factor permutations `P,Q` are local mathematical gather orders, separate from `R,C`.

The [B001](nonic-specified-square-001-check.json), [B011](nonic-specified-square-011-check.json) and [B021](nonic-specified-square-021-check.json) native certificates establish `B[R[P],C[Q]] = L U` at every entry. The checker uses direct binary64 multiplication of nonnegative integer operands followed by integer reduction modulo 251, without FFLAS or FFPACK arithmetic. The largest dot-product bound is 1,158,750,000, below the exact-integer limit of binary64. The checked factors have respectively 18,540, 17,358 and 17,556 nonzero U pivots; both local permutations are bijective. The checker authenticates each factor before and after the comparison and the sparse input during both CSR passes.

The reported prescribed-order determinant includes the signs of both local permutations. It therefore refers to `B[R,C]`, rather than to the possibly permuted pivot order. Each residual stream has zero bytes and SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Provenance

The [frozen adapter](nonic-specified-square-minor-restore.py) has SHA256 `5fef27f9e9138d9a44d7d6af15796a4291fb59c426c020cfcecbb23b829b652c`. The [run guide](nonic-specified-square-minor-restore-guide.md) records the exact commands, preparation hashes and resource plans. Preparation manifests for [001](nonic-specified-square-001-manifest.json), [011](nonic-specified-square-011-manifest.json) and [021](nonic-specified-square-021-manifest.json) bind the same C0 coefficient family, physical bases, original sparse B, saved source selectors, frozen native sources, accepted executable/build receipts, and runtime library identities.

The final report SHA256 values are:

* 001: `45a0f2b2d4abc9dc6b995c1a0085e8e44eb65b263352eb855f584d8320f33801`.
* 011: `ffbdefcdc57cc9cce20ea6c3a780f28766d137b0bd096d635476cc5f31e478bc`.
* 021: `b9d4f17d28e2677d78fd79a036741891b7ed8370e4d7f9d58cc8f0951aa9c804`.

Each final report links its export, single-factor, native-check and attempt receipts by path, byte count and SHA256. The accepted B201/B211/B221 artifacts and all frozen native sources remain unchanged.

## Resource

Wall times below are the parent wrapper's recorded subprocess durations. Peak RSS is the native process's recorded maximum; GiB means 2^30 bytes.

| Case | Export, s | Factor, s | Full check, s | Factor peak RSS, GiB | Check peak RSS, GiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 001 | 0.448 | 14.112 | 60.905 | 1.615 | 1.485 |
| 011 | 0.442 | 11.972 | 48.636 | 1.417 | 1.314 |
| 021 | 0.338 | 12.189 | 49.930 | 1.450 | 1.342 |

Every stage completed within 300 seconds, with all single arrays below 3 GiB and measured RSS below 8 GiB. Disk preflight separately retained a 16-GiB reserve.

## Scope

The specified minors prove complete-B rank lower bounds for 001 and 011; this batch supplies no matching complete-B upper bound. B021 is square and nonsingular in its entirety. For a spectator wall with off-diagonal blocks `B` and `-B^T`, the bounds correspond to raw kernel upper bounds 6, 4 and 0 in dimensions 37,086, 34,720 and 35,112. Subsequent incoming-image subtraction and mixed-family integration require their own bound evidence.

This batch does not certify an inverse action, a wall kernel basis, a mixed obstruction rank, or an orbit release. Those downstream conclusions belong to their separate aggregate records.
