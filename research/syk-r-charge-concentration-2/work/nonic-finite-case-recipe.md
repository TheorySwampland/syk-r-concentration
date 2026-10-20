# Nonic finite case recipe

The [single-case preparer](nonic-finite-case-prepare.py) reuses the saved physical coefficient tuple, chooses the `preferred` coordinate in the [census](nonic-finite-star-census.json), writes exact bases under `work/`, and writes the sparse cross block under `tmp/`. It performs no rank calculation.

From the research-unit root, prepare one authorized case with:

```sh
uv run --no-project python work/nonic-finite-case-prepare.py --case <abs>
```

Here \(a,b\in\{0,1,2\}\) count nonzero full and partial local characters, and \(s\in\{0,1\}\) is the spectator character. An explicit `--coordinate <v>` overrides the preferred coordinate. Existing case outputs are refused rather than overwritten; the completed character-\(329\), coordinate-zero job is also protected.

The resulting `work/nonic-finite-case-<abs>-manifest.json` records source dimensions, matrix dimensions, the expected incoming deficiency, all basis and coefficient hashes, the constructor source hash, and the sparse-stream hash. Preserve the exact preparation-source version named there if the generalized preparer is later changed.

For a spectator-value-one case, both halves are isotropic. Use one square cross-block rank and recover the full wall rank as twice that rank. Incoming alone contributes cross-block nullities \(3,2,1\) for cases \(001,011,101\), respectively, and zero for the other six such cases. Subsequent computations found additional deficiencies in cases \(101,111,121\); the incoming-only values are not sufficient generic rank predictions.

For a spectator-value-zero case, use the selected admissible star, retain the native factors, and use the star/Schur identity only after full row rank is established. The historical case \(220\) remains at coordinate \(0\), with its existing rank and factors.

Rank jobs use [the native wrapper](nonic-wall-rank-engine.py), taking dimensions and digest flags from the prepared manifest:

```sh
uv run --no-project python work/nonic-wall-rank-engine.py \
    --rows <rows> --cols <columns> --prime 251 \
    --input tmp/nonic-finite-case-<abs>-cross-block.bin \
    --output work/nonic-finite-case-<abs>-rank.json \
    --timeout-seconds <authorized-limit> \
    --seed 202610213111485251 \
    --source-sha256 <constructor-hash> \
    --coefficient-sha256 <coefficient-json-hash> \
    --row-basis-sha256 <row-basis-hash> \
    --column-basis-sha256 <column-basis-hash>
```

For a star/Schur case, also supply `--factor-output tmp/nonic-finite-case-<abs>-factor.f32`. Keep only one heavy numerical job active at a time and poll its original live handle to completion.

The authorized remaining-case batch was subsequently stopped by the root after large unexpected deficiencies. All nine spectator-one cases are complete; among the spectator-zero cases, \(000\), \(010\), and the historical \(220\) are complete, while \(020\) has only its full-row-rank cross block and retained factors. The [partial aggregate](nonic-finite-batch.json) records the exact state. No further numerical stages or retries are currently authorized.

The generalized batch driver now checks `tmp/nonic-finite-batch.stop` before every stage. Creating that file lets an already-running numerical child finish and prevents the next stage from starting. The historical driver used for the stopped batch is separately preserved as [a snapshot](nonic-finite-batch-run-snapshot.py). Its original live session is terminal; do not restart it.
