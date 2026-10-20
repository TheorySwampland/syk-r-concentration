# Star-inverse restoration

The calculation restores the saved positive second-order forms for old χ111 → star χ91 and old χ1346 → star χ220. Both cases are closed, with zero generic cohomology upper bound. Every accepted case requires its complete spectator-kernel certificate and the four accepted invertible-star checks. A historical H2 rank or a small nonsingular minor does not close the calculation.

## Preparation

The frozen [adapter](nonic-star-inverse-restoration.py) has SHA-256 `fbb0fda70b8a2856a4cec26e4f9b5280a7adcd4085713e3f435ab538e52f8ce1`. The new [integer projection and comparison engine](nonic-star-inverse-integer-engine.cpp) has SHA-256 `18855ab1bc99714ba9467da8a18eeb6b3b17f5bc8a6ab2cef25cc33086e21316`. Both preparations compiled the five required executables and bound their complete source, header, toolchain and runtime-library provenance. Preparation read bounded metadata and basis files and only checked the sizes of retained large data.

| Case | Prepared manifest | Manifest SHA-256 | Required spectator completion |
| --- | --- | --- | --- |
| 111 | [Manifest](nonic-star-inverse-111-manifest.json), 1,968,597 bytes | `7d20461061ed45402bad9e0b7e30f36a283a81f39c95fa512dc1d3f27fba83f6` | `nonic-retained-singular-square-111-complete.json` |
| 1346 | [Manifest](nonic-star-inverse-1346-manifest.json), 1,968,635 bytes | `3f15cca7e93ee43f375644a5ea4a23bb1b5eeec028c50911c1a71ce96cc25399` | `nonic-retained-singular-square-1346-complete.json` |

Each numerical stage also rechecks the accepted B, X, Schur and full-Schur-factor report chain for star 91 or 220. The retained G, K, U, H2 and large factors are bound by the prepared manifest and authenticated by their numerical consumer. The physical basis order is the original W block followed by the original U block.

## Stage

From the research-unit directory, the sole numerical operator runs the following command separately for each stage, with `<case>` equal to `111` or `1346` and `<stage>` progressing through `project`, `solve`, `verify`, then `rank`:

```sh
uv run --no-project python work/nonic-star-inverse-restoration.py --case <case> --stage <stage>
```

| Stage | Required complete check | Output |
| --- | --- | --- |
| `project` | Every entry of saved \(U=G^{\mathsf T}K\) | `nonic-star-inverse-<case>-project-report.json` |
| `solve` | Retained B/X/D/S data and the full certified S factor generate a new physical Y | `nonic-star-inverse-<case>-solve-report.json`; candidate Y, z and projected RHS |
| `verify` | Every entry of \(A_\star Y-U\), every entry of positive \(U^{\mathsf T}Y\), alternation, and equality with the saved H2 | `nonic-star-inverse-<case>-verify-report.json`, including the saved-form comparison |
| `rank` | Full saved-H2 factorization followed by the complete independent integer factor identity | `nonic-star-inverse-<case>-rank-report.json` |

The solve report is only a candidate certificate. The verify report accepts the physical inverse form without changing its sign. The rank report accepts the exact even rank only after the full identity has passed. Every stage uses exclusive new output names. The two checks inside `verify` share one 300-second deadline; the factorization and integer identity inside `rank` also share one 300-second deadline.

## Budget

Every array must remain below 3 GiB and resident memory below 8 GiB. The following conservative byte bounds include a 2 GiB reserve.

| Case | Project | Solve | Verify | Rank |
| --- | ---: | ---: | ---: | ---: |
| 111 | 2,429,117,220 | 5,243,073,536 | 2,663,250,600 | 2,167,485,696 |
| 1346 | 3,057,971,328 | 6,351,864,704 | 3,921,556,224 | 2,193,177,344 |

## Disk guard

The frozen adapter's internal disk check includes a 1 GiB reserve. The campaign requires 16 GiB, so the sole operator applies an additional external guard before each numerical stage. The frozen source and prepared manifests are unchanged. For the stage's manifest value \(D_{\mathrm{manifest}}\), free size \(f\) and kernel width \(k\), the required free disk is

\[
D_{\mathrm{guard}}
=D_{\mathrm{manifest}}-1\operatorname{GiB}
+16\operatorname{GiB}+8fk+64\operatorname{MiB}.
\]

The \(8fk\) term conservatively covers both the z and projected-RHS files at every stage; 64 MiB covers logs. The operator preserves a separate guard record for each stage, including the observed free disk and the applied threshold. Completion aggregation must bind these sidecars as operational evidence.

| Case | Project threshold | Solve threshold | Verify threshold | Rank threshold |
| --- | ---: | ---: | ---: | ---: |
| 111 | 17,465,890,976 | 17,330,876,096 | 17,467,253,792 | 17,330,876,096 |
| 1346 | 18,067,575,488 | 17,577,617,408 | 18,085,388,864 | 17,577,617,408 |

All thresholds are in bytes and are computed directly from the frozen manifest. This supplement changes the launch condition only.

## Closed case

The [case 111 completion record](nonic-star-inverse-111-complete.json), SHA-256 `c468496206cd5f61c401ad4d72a8baebdd530b98bdeea4fe3a9748aac2d33b1a`, closes the \((1O,b=1)\) orbit of weight 72. The [physical-form report](nonic-star-inverse-111-verify-report.json) certifies all 13,598,832 entries of \(A_{91}Y-U\) and equality of all 97,344 entries of the positive form \(U^{\mathsf T}Y\) with saved H2. The [terminal report](nonic-star-inverse-111-rank-report.json) certifies the complete \(312\times312\) factor identity and exact rank 312; its ordered pivot-minor determinant is \(119\bmod251\). Consequently, the generic mixed rank is at least \(79762+312=80074\), equal to the merged dimension, and the cohomology upper bound and weighted contribution are both zero.

The [case 1346 completion record](nonic-star-inverse-1346-complete.json), SHA-256 `0800333032abdcc29c222ed87f362f2e813481f0256a18a0b866f84884d964fd`, closes the \((1O,b=2)\) orbit of weight 108. The [physical-form report](nonic-star-inverse-1346-verify-report.json) certifies all 50,268,192 entries of \(A_{220}Y-U\) and equality of all 1,272,384 entries of the positive form \(U^{\mathsf T}Y\) with saved H2. The [terminal report](nonic-star-inverse-1346-rank-report.json) certifies the complete \(1128\times1128\) factor identity and exact rank 1128; its ordered pivot-minor determinant is \(208\bmod251\). Consequently, the generic mixed rank is at least \(81300+1128=82428\), equal to the merged dimension, and the cohomology upper bound and weighted contribution are both zero.

For each case, the [bounded closure adapter](nonic-star-inverse-close.py) checked the preparation, root gate, four numerical reports, six launch records, saved-form comparison, terminal candidate and all four campaign disk-guard sidecars. Combined reported numerical wall times are in seconds below.

| Case | Project | Solve | Verify | Rank | Largest sampled resident bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 111 | 1.81 | 7.80 | 1.77 | 1.46 | 3,071,721,472 |
| 1346 | 3.12 | 12.56 | 4.05 | 0.23 | 3,872,505,856 |

Closure read metadata and source only, launched no numerical work and made no ledger change.

## Promotion

The closure owner checks the bounded report chain and the four external disk-guard sidecars after `verify` and `rank` pass, then publishes a case completion record. This aggregation does not read large retained matrices or launch numerical work.

| Case | Orbit | Weight | Spectator dimension / old rank | Invertible star dimension | H2 size | Full physical residual entry count |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| 111 | \((1O,b=1)\) | 72 | 36,488 / 36,176 | 43,586 | \(312\times312\) | 13,598,832 |
| 1346 | \((1O,b=2)\) | 108 | 37,864 / 36,736 | 44,564 | \(1128\times1128\) | 50,268,192 |

For an accepted exact terminal rank \(q\), the existing second-order and generic-lifting argument gives

\[
\begin{array}{ll}
\text{case 111:}&
\operatorname{rank}A_{\mathrm{mixed}}\ge79762+q,\quad
h^{11}_{(1O,b=1)}\le312-q,\\[2mm]
\text{case 1346:}&
\operatorname{rank}A_{\mathrm{mixed}}\ge81300+q,\quad
h^{11}_{(1O,b=2)}\le1128-q.
\end{array}
\]

Both incoming dimensions are zero. Full rank \(q=312\) or \(q=1128\) therefore gives zero cohomology upper bound and zero weighted contribution for the corresponding orbit. These are generic bounds obtained from the closed finite-field certificate, not assertions about the nullity at a particular scalar parameter. The root owner controls ledger promotion.
