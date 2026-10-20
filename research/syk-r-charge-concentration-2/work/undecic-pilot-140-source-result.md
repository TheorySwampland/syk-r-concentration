# Undecic pilot 140 source handoff

The fixed type-140 preparation, physical validator, and stage runner are implemented and frozen. AST, help, and source-only build checks passed. Type-140 preparation, matrix construction, factorization, solve, and identity checks have not run. Numerical launch remains with the parent heavy-work scheduler after its current q9 queue.

## Source

All paths below are relative to this `work/` directory.

| File | Bytes | SHA256 |
| --- | ---: | --- |
| `undecic-pilot-140-prepare.py` | 25813 | `d54e7094fb107ecc4046a451e4d437235e512a3d43c1c0503cea8de11b648193` |
| `undecic-pilot-140-physical.py` | 26071 | `d0e0a6c1e79d25f40f481b9a8e12aca2d9bbbe6f156417894c289dc3a877518b` |
| `undecic-pilot-140.py` | 46533 | `94bcbad03746ec51579ff0456d162ee7f0d740c532382554a51948ed476d2148` |
| `undecic-pilot-140-build-v2.json` | 667260 | `603dd26f4254807bb3f4b92efec15854c2dfeea0510f409258c4d20df1056097` |

The runner uses the final `build-v2.json` receipt. The earlier `undecic-pilot-140-build.json` is preserved as a superseded source-only build, SHA256 `3a585bc488b5d02eec19aa2e1f4b2e44ea4fe530bab083a7e001b829ffdeb6b4`; it was never used for a numerical stage. The final build adds the incoming-witness consistency bound and binds the exact new sources, accepted 221 predecessor gates, resource plan, frozen numerical backends, executable identities, and toolchain material.

The accepted [140 plan](undecic-pilot-140-plan.md), SHA256 `e17f91d6162152f2544f5c1d800dd5897fab65f992ed18a1c26b88c42a9125d0`, remains the dimension and resource reference. Existing 050 and 221 source and evidence remain frozen.

## Fixed case

The field is \(\mathbb F_{251}\), ambient dimension is `35`, source degree is `12`, coefficient degree is `11`, character pair is `[4680,1]`, and the star split uses coordinate `1`. The dimensions are

\[
m=17314,\qquad n=33221,\qquad h=n-m=15907,\qquad m+n=50535.
\]

Preparation copies the durable 050 coefficient binary and JSON exactly. Their SHA256 values remain `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9` and `4725b0f551f7319f6ba0bc37acc74d9915d132dd0317188bb4a22c355832a93a`. The inherited seed records provenance; preparation makes no random draw.

During actual preparation, the first nonzero archived coefficient avoiding coordinate `0` supplies a literal nonzero coordinate of \(C\wedge e_0\). The manifest records its support, coefficient, wedge sign, resulting support and residue, character, and source/split-basis position. The physical validator recomputes that small witness from the retained literal and bases. Since \(\deg C=11\) and the characteristic is odd, \(C\wedge C=0\); hence this nonzero incoming vector lies in the physical wall kernel.

The desired ranks are B `17314`, S `15906`, and wall `50534`, with raw nullity `1`. These values are targets. Every complete factor identity certifies the actual candidate rank. A deficient B is checked once and then stops the star chain. For full-row-rank B, the final accepted report uses

\[
\operatorname{rank}Q=2m+\operatorname{rank}S,\qquad
\operatorname{nullity}Q=h-\operatorname{rank}S.
\]

The independently established incoming witness requires nullity at least `1`. A larger measured nullity is retained and reported. No additional full-wall incoming-vector numerical check is required.

## Ordered minor

After the physical Schur identity and complete saved-S-factor identity both pass, the runner binds the S minor to the first `r` entries of the captured mathematical row and column orders. It preserves their exact order and allows different row and column selections.

Let `W` be the actual B row order, `P` its pivot column order, and `F` its free column order from the saved solve. For the independently checked S minor rows `I` and columns `J`, the ordered physical wall minor uses `(W,P,F[I])` and `(W,P,F[J])`, expressed in the original row-then-column wall basis. Its determinant is

\[
\det Q[(W,P,F[I]),(W,P,F[J])]
=(-1)^m\det B[W,P]^2\det S[I,J].
\]

Here `m` is even. The runner checks these exact index arrays and the determinant against the captured candidate, using the independent B and S pivot products. It records a nonzero ordered minor even when the full wall determinant is zero.

## Execution

Run from the repository root. Preparation is a separate future operation:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-pilot-140-prepare.py \
    --output-prefix "$PWD/research/syk-r-charge-concentration-2/tmp/undecic-pilot-140"
```

Retain its stdout in a fresh `work/undecic-pilot-140-preparation-run.json`. The sole launcher must enforce the preparation resource limits and sample free disk before starting.

The stage runner executes exactly one named stage:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/undecic-pilot-140.py \
    --stage <stage>
```

Use this order, advancing only after each complete stage passes:

1. `construct-b`
2. `factor-b`
3. `check-b`
4. `solve`
5. `check-x`
6. `construct-d`
7. `capture-s`
8. `check-s`
9. `check-s-factor`

The four independent complete checks are B factor identity, \(B_PX=B_F\), physical Schur identity, and saved S factor identity. Existing launch markers, partial outputs, or failures stop the corresponding stage. The runner does not retry or resample.

## Resource

Each numerical stage retains the `300`-second, `8 GiB` resident-memory, and `3 GiB` single-array limits. The conservative initial free-space guard is `28461766604` bytes. Every stage resamples free space and reserves the remaining normal output, one possible failed residual, `64 MiB` metadata, and `16 GiB` free reserve.

The largest array is B at `2300753576` bytes. Planned X is `1101655192` bytes, S and its factor are each `1012130596` bytes, and the reserve-inclusive Schur memory estimate is `6523068196` bytes. Normal retained raw output is `5462904616` bytes. These are plan values, not type-140 runtime observations.
