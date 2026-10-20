# Undecic pilot 050 plan

This note was prepared as a source-only handoff. The first phase is now authorized for the sole heavy-job launcher: fixed-seed preparation, physical B construction, safe candidate factorization, and the complete independent B check. Execution belongs to the pilot reports; this branch does not launch production. X, D, S, and any twelve-case batch remain outside the current authorization.

The [safe adapter fixture](undecic-safe-backend-result.md) is accepted. Production acceptance additionally requires complete B/LU equality, the physical B-kernel identity for X, the physical Schur identity, and an independently checked residual factor. Native rank reports remain candidates until their corresponding checks pass.

## Parameter

| Quantity | Value |
| --- | --- |
| Orbit type and old characters | `050`, encoded characters `4681,0` |
| Ambient, source degree, coefficient degree | `35,12,11` |
| Coordinate, zero based | `1` |
| Field and seed | `251`, `202610200351211251` |
| Physical wall dimension | `41585` |
| B shape | `14220` by `27365` |
| Residual dimension, conditional on full row rank | `13145` |
| Literal coefficient record count, including zeros | `23320` |

Every native stage retains the 300-second limit, 8-GiB process cap, and 3-GiB single-array cap. Stages run sequentially. Every valid B factor candidate, including a deficient one, receives one full independent identity check. A certified deficient B then stops the direct-star sequence; malformed or failed native output stops before certification. Completed artifacts are preserved.

## Preparation and B candidate

Run from the repository root. The prefix `A` holds literal inputs and raw arrays inside the research unit's `tmp`; `J` holds durable reports in `work`.

```sh
set -euo pipefail
export TMPDIR=/tmp
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=4

U="$PWD/research/syk-r-charge-concentration-2"
W="$U/work"
A="$U/tmp/undecic-pilot-050"
J="$W/undecic-pilot-050"

uv run --no-project python "$W/undecic-star-prepare.py" \
  --type 050 --coordinate 1 --prime 251 \
  --seed 202610200351211251 --output-prefix "$A"

uv run --no-project python "$W/undecic-wall-stream.py" \
  --mode B --ambient 35 --source-degree 12 --coefficient-degree 11 \
  --coordinate 1 --prime 251 \
  --row-basis "$A-row-mask.bin" --column-basis "$A-column-mask.bin" \
  --coeff "$A-coefficient.bin" --prepare-manifest "$A-manifest.json" \
  --output "$A-B.bin" --report "$J-B-construction.json"

jget() {
  uv run --no-project python -c \
    'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$1" "$2"
}

COEFF_SHA=$(jget "$J-B-construction.json" coefficient_sha256)
ROW_SHA=$(jget "$J-B-construction.json" row_basis_sha256)
COL_SHA=$(jget "$J-B-construction.json" column_basis_sha256)
CTOR_SHA=$(jget "$J-B-construction.json" constructor_cpp_sha256)

uv run --no-project python "$W/undecic-wall-safe-rank-engine.py" \
  --rows 14220 --cols 27365 --prime 251 \
  --input "$A-B.bin" --output "$J-B-rank.json" \
  --factor-output "$A-B-factor.f32" \
  --seed 202610200351211251 --source-sha256 "$CTOR_SHA" \
  --coefficient-sha256 "$COEFF_SHA" \
  --row-basis-sha256 "$ROW_SHA" --column-basis-sha256 "$COL_SHA"
```

`coefficient_sha256` is the digest of the literal coefficient **binary**, not the coefficient JSON. This differs from some historical nonic certificate conventions.

## Independent B gate

The existing [full rectangular checker](nonic-pluq-safe-full-residual-engine.cpp) already accepts this shape and float32 factors. It reconstructs unit-lower L and upper U, checks every entry of the permuted physical sparse B against LU, verifies balanced integral factor entries and both permutations, and checks every claimed nonzero U pivot. Its direct binary64 dot bound is at most `14220*250*250 = 888750000`, below `2^53`. It does not call FFLAS or FFPACK.

For the actual pilot, use the completed durable wrapper once, after the existing safe rank candidate finishes:

```sh
uv run --no-project python "$W/undecic-pilot-050.py" --stage check
```

It adopts the existing candidate, verifies the literal preparation and constructor chain, pins the checker and factor provenance, reserves an exclusive launch marker, and supervises one complete check at 300 seconds and 8 GiB. It writes `-B-check-launch.json`, `-B-check-stage.json`, and the final `-B-certificate.json`. Its source SHA256 is `c97c8299b6bdf57afd17b045be43fc7a5509a2463031215b99ab51828afbf232`.

The dispatch below is the earlier reviewable native command template. Its output paths coincide with the durable wrapper's paths, so it is retained as an interface explanation and is not a second launch.

```sh
uv run --no-project python - "$W" "$A" "$J" <<'PY'
import hashlib, json, pathlib, struct, subprocess, sys
w, a, j = map(pathlib.Path, sys.argv[1:])
def load(p):
    return json.loads(pathlib.Path(p).read_bytes())
def sha(p):
    with pathlib.Path(p).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()
rank = load(str(j) + "-B-rank.json")
assert rank["safe_backend_contract"] == "undecic-unique-pluq-safe-st-v1"
assert (rank["rows"], rank["cols"], rank["prime"]) == (14220, 27365, 251)
manifest = load(w / "nonic-pluq-safe-full-manifest.json")
binary = manifest["binary"]["residual"]
assert sha(binary["path"]) == binary["sha256"]
source = manifest["code"]["residual"]
assert sha(source["path"]) == source["sha256"]
order = {}
for name in ("row_order", "column_order"):
    path = pathlib.Path(str(a) + "-" + name.replace("_", "-") + ".u32")
    with path.open("xb") as f:
        for value in rank["factorization"][name]:
            f.write(struct.pack("<I", value))
    order[name] = (str(path), sha(path))
out = str(j) + "-B-factor-identity.json"
command = [
    binary["path"], "--rows", "14220", "--cols", "27365",
    "--rank", str(rank["rank"]), "--prime", "251",
    "--factor-input", rank["factorization"]["path"],
    "--factor-format", "float32-le-row-major",
    "--factor-sha256", rank["factorization"]["sha256"],
    "--input", str(a) + "-B.bin", "--input-sha256", rank["input_sha256"],
    "--row-order", order["row_order"][0],
    "--row-order-sha256", order["row_order"][1],
    "--column-order", order["column_order"][0],
    "--column-order-sha256", order["column_order"][1],
    "--row-panel", "256", "--column-tile", "1024",
    "--residual-output", str(a) + "-B-factor-residual.bin", "--output", out,
]
subprocess.run(command, check=True, timeout=300)
check = load(out)
assert check["status"] == "exact_factor_identity_verified"
assert check["checked_entries"] == 389130300
assert check["nonzero_residual_count"] == 0
assert check["nonzero_u_diagonal_count"] == rank["rank"]
assert check["permutation_bijective"] is True
assert check["normalized_residue_valid"] is True
assert rank["rank"] == 14220, "Stop: the direct star requires full row rank."
print(out)
PY
```

The durable wrapper binds the checker report and residual digest to the safe rank JSON, construction report, input hash, factor hash, explicit permutation hashes, checker source/binary hash, command, and runtime limit. The earlier template alone does not publish that enclosing certificate. Neither invocation uses the historical fixed-case `nonic-pluq-safe-full.py` runner.

## Conditional solve and Schur candidate

Only after the independent B gate passes with full row rank:

```sh
uv run --no-project python "$W/undecic-wall-safe-rank-engine.py" \
  --solve-certificate "$J-B-rank.json" \
  --kernel-output "$A-X.f32" --output "$J-solve.json"

uv run --no-project python "$W/undecic-wall-stream.py" \
  --mode D --ambient 35 --source-degree 12 --coefficient-degree 11 \
  --coordinate 1 --prime 251 \
  --row-basis "$A-column-mask.bin" --column-basis "$A-column-mask.bin" \
  --coeff "$A-coefficient.bin" --prepare-manifest "$A-manifest.json" \
  --output "$A-D.bin" --report "$J-D-construction.json"

uv run --no-project python "$W/undecic-wall-safe-schur-engine.py" \
  --solve-certificate "$J-solve.json" \
  --d-input "$A-D.bin" --d-certificate "$J-D-construction.json" \
  --matrix-output "$A-S.f32" --output "$J-schur.json"
```

These commands currently produce the saved X and a candidate S/rank. The separately authorized shared star-provenance implementation provides independent acceptance after the candidate files exist. Its selected CLI is:

```sh
uv run --no-project python "$W/nonic-star-provenance.py" \
  --spec "$J-provenance-spec.json" --stage prepare
uv run --no-project python "$W/nonic-star-provenance.py" \
  --spec "$J-provenance-spec.json" --stage x
uv run --no-project python "$W/nonic-star-provenance.py" \
  --spec "$J-provenance-spec.json" --stage schur
```

The shared source is now frozen; its [interface note](nonic-star-provenance.md) records the implementation. Its generic spec has `schema_version: 1`, a fresh `name`, `symmetry: "symmetric"`, and five actual JSON paths: `rank_certificate`, `solve_certificate`, `schur_certificate`, `d_certificate`, and `b_identity_certificate`. For this last field, use the full native `-B-factor-identity.json`, whose exact-check flags are consumed by the oracle; the enclosing `-B-certificate.json` remains the pilot's acceptance record. The wrapper derives B/X/D/S descriptors and dimensions from those reports. It reads `solve.kernel_column_order`, pins the actual pivot and free-column orders used by X, then binds S to that actual free-coordinate order and the solve certificate hash. The `prepare` stage is only possible after those metadata files exist; it creates no new coordinate array. The oracle must pass the complete X residual before proceeding to its Schur residual stage. None of these post-B stages is authorized by the current first-phase instruction.

Let `order = solve.kernel_column_order`, mapping X's pivot positions followed by its actual free positions to original U indices, and let `N=[-X;I]` in that order. The safe wrapper explicitly checks this order against the parent factor; the oracle must still read and pin the actual solve layout. The exact acceptance obligations are:

* Check all `14220*13145 = 186921900` entries of physical `B_pivot X-B_free`; bind the solve to the independently checked B factor and unchanged physical input.
* Check D uses the same coefficient binary and both basis hashes equal B's column-basis hash. D is full symmetric sparse `<IIH>`, with both off-diagonal entries present. Check D closure and symmetry.
* Form column tiles of `W=D N` using physical D, reduce every intermediate to canonical residues, then compare every entry of `N^T W = -X^T W_P+W_R` with retained S. Check all `13145^2 = 172791025` entries, including the diagonal. With canonical inputs, the largest dense dot bound is `27365*250*250 = 1710312500 < 2^53`. Tiled direct binary64 arithmetic or bounded integer arithmetic avoids dependence on the PLUQ implementation.
* Preserve complete nonzero residual triplets and their hashes; require zero residual counts. Both stages must record input/certificate hashes, order, exact checked-entry counts, arithmetic bounds, source/binary identity, and resource limits.

## Residual rank gate

The current Schur program saves S **before** in-place PLUQ and retains only its ordered minor metadata afterward. It does not retain the residual factor. Thus a verified Schur identity alone does not certify the reported residual rank.

The minimal continuation is a new, separately named Schur entry that captures the completed factor and both complete permutations after the unique safe PLUQ call, plus a dense-float32 input mode for the independent LU checker. Neither change requires modifying the frozen original undecic source or the now-closed adapter. The checker then compares all `172791025` physical S entries against the candidate LU and checks its pivot diagonal. The physical wall rank is accepted as `28440 + rank(S)` only after both identities and both rank certificates pass.

An alternative using current rank interfaces is to convert the retained integral S to dense uint16, run the safe rank wrapper with `--format dense-u16 --factor-output`, and independently check that factor. It costs another full residual factorization and is not the preferred first pilot plan.

## Disk gate

The baseline pilot raw retention is `3017066540` bytes: literal binary inputs, sparse B/D, B factor, X, and S. A retained residual factor adds `691164100` bytes. The largest possible single complete nonzero residual stream is the B checker output, `3891303000` bytes; X and S failure streams are smaller. With zero successful residual streams, immediate stop on the first failing gate, 64 MiB for metadata, and a 16-GiB free reserve, a conservative pilot-only preflight is:

```text
3017066540 + 691164100 + 3891303000 + 67108864 + 17179869184
= 24846511688 bytes
```

No numerical dependency uses the old all-twelve-case disk threshold. This pilot allowance does not authorize an all-orbit run. If the chosen oracle instead retains dense zero residual matrices or other additional arrays, add their exact byte count before launch. The planned Schur dense base remains `2186539300` bytes and its reserve-inclusive peak remains `5486959988` bytes.
