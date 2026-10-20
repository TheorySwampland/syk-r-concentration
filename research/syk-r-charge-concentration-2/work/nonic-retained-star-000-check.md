# Old000 source restoration

The new [legacy-star adapter](nonic-retained-legacy-star-check.py) and [old000 spec](nonic-retained-star-000-spec.json) prepare three independent gates for the retained physical star. The [preparation manifest](nonic-retained-star-000-manifest.json) has been created by metadata inspection and compilation only. No numerical gate or large-input hash was run during preparation.

## Input

The old physical wall has dimension 39162. Its cross block \(B\) has shape \(14095\times25067\); the actual solve coefficient \(X\) has shape \(14095\times10972\), and the saved Schur matrix \(S\) has shape \(10972\times10972\). The adapter binds the original rank, solve, Schur, preparation and physical-provenance records, preserving the original coefficient and basis descriptors. The physical D schema is read directly from the old000 provenance record. No placeholder B certificate is used.

The actual \([P,F]\) order comes from `solve.kernel_column_order`; this order fixes X rows, X columns and both S axes. The B factor's mathematical gather orders are separately recorded. The frozen all-entry checkers validate the retained bytes during numerical execution.

| Gate | Identity | Entry count | Planned peak bytes | Minimum actual free disk bytes |
| --- | --- | ---: | ---: | ---: |
| B | \(B[P_B,Q_B]=LU\) | 353319365 | 2655647564 | 20780328346 |
| X | \(B[:,P]X=B[:,F]\) | 154650340 | 1870290432 | 18793581716 |
| S | \(S=N^{\mathsf T}DN\), with \(N=[-X;I]\) in the actual solve order | 120384784 | 2582820848 | 18450825888 |

Each numerical gate has a separate 300-second limit, an 8 GiB measured resident cap and a 3 GiB single-array cap. Every disk bound includes the complete possible mismatch stream, new order files, 64 MiB for metadata and logs, and a 16 GiB free-space reserve. Preparation observed 55156088832 free bytes; each gate checks current free space again before launch. Mathematical failure preserves a failed report and complete residual stream; it does not trigger a replacement factorization.

## Execution

Preparation is already complete. Run these commands in order from the repository root after the parent's numerical scheduling decision:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-legacy-star-check.py --spec work/nonic-retained-star-000-spec.json --stage b
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-legacy-star-check.py --spec work/nonic-retained-star-000-spec.json --stage x
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-legacy-star-check.py --spec work/nonic-retained-star-000-spec.json --stage schur
```

All outputs use the fresh `nonic-retained-star-000` prefix. Each later gate requires the complete preceding certificate chain and the same preparation manifest. Native source, wrappers, compiler-resolved headers, SDK library stubs, loaded runtime-library UUIDs, cached executable and build receipt are bound. The B and provenance executables link only Accelerate, libc++ and libSystem; neither executable links FFLAS/FFPACK.

## Specified minor

The separate [minor adapter](nonic-retained-star-000-minor-check.py) uses the original 10962 rows and columns in `nonic-finite-case-000-schur-rank.json.minor`, preserving their respective orders. The original row and column sets agree, but their orders differ. The historical determinant 158 is not assumed.

No retained factor for this minor was found. A new float32 factor requires exactly 480661776 bytes. One safe factorization of the specified minor is followed by its complete \(10962^2=120165444\)-entry factor identity. Any valid candidate, including a deficient one, must pass that identity before its rank is accepted. The terminal adapter requires the new S-provenance report; it supplies a lower bound for the saved physical S rank and does not construct a kernel.

The [minor preparation manifest](nonic-retained-star-000-minor-manifest.json) is also complete without a numerical run. Its planned peak is 3475603528 bytes and its minimum current free-disk requirement is 18929557352 bytes, including the 16 GiB reserve. After the S gate passes, run the two separate 300-second stages:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-000-minor-check.py --stage factor
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-000-minor-check.py --stage check
```

The terminal output is `work/nonic-retained-star-000-minor-report.json`. It records the accepted rank lower bound only after the complete factor identity passes. Persistent launch records prevent accidental repetition of either numerical stage.

If the specified minor is certified nonsingular, the existing star reduction gives physical wall rank at least \(2(14095)+10962=39152\), hence raw nullity at most ten. The existing generic incoming-open argument can then remove those ten dimensions. This document does not release a wall or mixed-orbit claim before the numerical gates close.
