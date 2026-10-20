# Undecic pilot 221 execution plan

The single type-221 source path is ready. Source parsing, help and build-only checks passed; the four generic identity validators also accepted the existing 050 native report schemas using only JSON, file sizes and small permutation/residual files. No type-221 preparation, construction or numerical stage has run. Numerical execution belongs to the sole launcher after the coordinator's go-ahead.

## Fixed input

Use the exact archived 050 coefficient over \(\mathbb F_{251}\), with binary SHA256 `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. The preparation adapter reads the durable archive, copies the binary and JSON bytes exactly, and calls no random-number function. The original seed is retained only as coefficient provenance.

The fixed parameters are ambient dimension 35, source degree 12, coefficient degree 11, coordinate 1, and old-character pair `8768,12297`. They give

\[
B\in\mathbb F_{251}^{16227\times31803},
\qquad f=15576,
\qquad \dim Q=48030.
\]

The Schur dimension \(f\) requires independently certified full row rank of B. All 221 ranks remain unknown. If B is deficient, its valid candidate still receives a complete independent identity check; the accepted deficient rank then stops the direct-star sequence before solving.

## Source

| Closed file | SHA256 |
| --- | --- |
| [Literal preparation adapter](undecic-pilot-221-prepare.py) | `610a9f9fa6fd6f9f91b58f593ce61a4d2b0c6088084cefa90dccd5912d79dcc6` |
| [Explicit stage wrapper](undecic-pilot-case.py) | `f7e3c1554d67eb7fb763c85eb9429f7bde3c3654d6672650143dbea3de9c78d9` |
| [Physical chain validator](undecic-case-physical.py) | `96a101bd6a6217f2707d9e859fe1829fff79be681225df020c19469d5456d08d` |
| [Complete identity validator](undecic-case-identity.py) | `9901cd6eb7a0f7eaa34141fc3d3c8157c2af4a36ae7238a6ae1a50607b509936` |
| [Immutable build receipt](undecic-pilot-221-build.json) | `41bcb754cf99ca3b36025965b4b3ae73a69f8b911dc26f5ae79cbc7129cd66b8` |
| [Next-orbit resource plan](undecic-next-orbit-plan.md) | `fc45eedd1f93bd6f80d1d0a8879b0e0786f73dd4023be6f054c243346cbf2bc8` |

The 664,349-byte build receipt contains the common source/toolchain evidence once. New gate records reference it and their predecessors by path and SHA256. Frozen 050 sources and reports are unchanged. The wrapper enables only case `221`; type `140` remains a later planning target.

## Launch

Run from the repository root, with the same single-heavy-job policy and established thread settings:

```sh
export TMPDIR=/tmp
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=4
U="$PWD/research/syk-r-charge-concentration-2"
W="$U/work"

uv run --no-project python "$W/undecic-pilot-221-prepare.py" \
  --output-prefix "$U/tmp/undecic-pilot-221"
```

Retain the preparation's JSON stdout in a fresh `work/undecic-pilot-221-preparation-run.json` through the launcher. The new manifest is the preparation completion marker. Existing output files block another preparation attempt.

Each following command selects exactly one stage. The launcher inspects its completion before invoking the next command; this list is not an automatic batch:

```sh
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage construct-b
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage factor-b
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage check-b
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage solve
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage check-x
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage construct-d
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage capture-s
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage check-s
uv run --no-project python "$W/undecic-pilot-case.py" --case 221 --stage check-s-factor
```

Every numerical stage reserves an exclusive launch marker and refuses retries or overwrites. Each native check compares all entries. The Schur factor is captured during its original candidate factorization. Physical wall rank and determinant are accepted only after the physical Schur and saved-factor checks both pass. Since \(m=16227\) is odd, the determinant multiplier is \(-\det(B_P)^2\), rather than 050's positive square.

## Resource

The fixed limits remain 300 seconds per stage, 8 GiB resident memory and 3 GiB per array. The initial conservative free-space guard is **27,454,084,526 bytes**, including all planned new raw artifacts, at most one complete failed residual, 64 MiB for metadata and a 16-GiB free reserve. Later stages resample free space and check their remaining outputs. Existing accepted evidence is preserved.

The [resource plan](undecic-next-orbit-plan.md) gives per-stage increments and explicitly labeled time predictions. It also shows that retaining all eleven remaining cases would need 83,898,840,032 additional free bytes under the same policy, exceeding the recorded snapshot by 21.59 GiB. This handoff therefore covers only 221 and authorizes no other case, deletion, movement or compression.
