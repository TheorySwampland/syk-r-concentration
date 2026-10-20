# Specified square minor restoration

The source and three preparation manifests are frozen. Numerical execution is authorized for the sole parent operator, in its existing queue. No export, factorization or residual check had run when this guide was written.

## Binding

The [adapter](nonic-specified-square-minor-restore.py) has SHA256 `5fef27f9e9138d9a44d7d6af15796a4291fb59c426c020cfcecbb23b829b652c`. It reuses the frozen sparse selected-minor exporter, accepted safe S/T factor executable, and independent exact LU checker. The manifests bind those sources, executable hashes, immutable build and acceptance receipts, runtime library hashes, and system library UUIDs. Preparation read bounded metadata and source/cache artifacts; matrix, basis and coefficient binaries were only statted.

| Case | Original B size | Prescribed minor size | Complete LU entry count | Preparation manifest SHA256 |
| --- | ---: | ---: | ---: | --- |
| 001 | 18,543 | 18,540 | 343,731,600 | `4a665a64d6eaf5149785065d6f67b1181ef419e950aa2b4363813e18d767491e` |
| 011 | 17,360 | 17,358 | 301,300,164 | `5a7369a12f86a104ed33b84e5b6fa51108c02d980b309db4cfb27557aef82992` |
| 021 | 17,556 | 17,556 | 308,213,136 | `f5e90d05bedc88471e073442ebc87affaf7c3e946b430d7c81a0d864acc7716a` |

The prepared records are [001](nonic-specified-square-001-manifest.json), [011](nonic-specified-square-011-manifest.json), and [021](nonic-specified-square-021-manifest.json). Do not repeat `prepare`.

## Execution

From the repository root, substitute one authorized case, `001`, `011`, or `021`, for `<case>`, and run these stages sequentially:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-specified-square-minor-restore.py --case <case> --stage export
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-specified-square-minor-restore.py --case <case> --stage factor
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-specified-square-minor-restore.py --case <case> --stage check
```

Each stage uses the shared heavy-work lock and creates an exclusive attempt receipt before launching its worker. Existing attempt or output files block repetition. A completed lower-rank factor candidate still receives its one complete LU check; the adapter performs no search for another minor. A failed or interrupted stage remains frozen for diagnosis.

`export` verifies every original sparse coordinate and residue, hashes the entire original stream, and restricts it to the saved ordered selectors. For `M[i,j] = B[R[i],C[j]]`, the new factor uses separate local mathematical permutations `P,Q`. The independent checker establishes `B[R[P],C[Q]] = L U` over F251 by checking every selected-minor entry. It hashes the factor before and after checking and verifies the sparse input in both CSR passes.

## Resource

Each numerical stage has a 300-second limit, a 3-GiB single-array cap, and an 8-GiB measured-RSS cap. The checker has a 1-GiB workspace allowance; the frozen factor engine conservatively reserves 2 GiB. The disk reserve is separately 16 GiB.

| Case | Largest factor array, bytes | Planned factor peak, GiB | Planned check peak, GiB | Required free disk before export, GiB |
| --- | ---: | ---: | ---: | ---: |
| 001 | 1,374,926,400 | 3.931 | 2.480 | 20.562 |
| 011 | 1,205,200,656 | 3.694 | 2.310 | 20.008 |
| 021 | 1,232,852,544 | 3.732 | 2.337 | 20.097 |

Disk estimates include the selected sparse stream, new factor and orders, worst-case complete nonzero residual stream, 64 MiB of metadata allowance, and the reserve. Free space is checked again before each stage.

## Result

Each case writes `work/nonic-specified-square-<case>-check-report.json`. Only `specified_original_ordered_minor_restored`, together with the bound native report, certifies that the prescribed minor has its full target rank. Other terminal outcomes are `specified_original_minor_rank_below_target`, `specified_original_minor_factor_identity_failed`, or a stage-execution failure.

Success supplies only a full-B rank lower bound for 001 and 011. For 021, the selectors cover the entire original square B, so success certifies its full rank. The report applies both local permutation signs to recover the determinant in the prescribed original selector order. Agreement with the historical determinant is recorded separately.

Residual stream coordinates `(i,j)` refer to the selected minor; their original B coordinates are `(R[i],C[j])`. The report binds both selectors and maps the first mismatch records explicitly.

After all three cases terminate, the result note will summarize the bound reports, exact ranks or failure limits, determinant conventions, entry counts, execution times and measured resources. This batch does not establish an inverse action, wall kernel, downstream obstruction rank, or orbit release.
