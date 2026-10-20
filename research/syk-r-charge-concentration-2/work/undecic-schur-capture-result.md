# Undecic Schur capture source result

The separately named capture entry is ready and compiled. One future symmetric Schur job will retain both the original S and its completed safe PLUQ factor. No second factorization is needed. No capture fixture or undecic numerical stage was run during this source task.

## Implementation

* `undecic-pluq-schur-capture-adapter.h` calls the closed `FFPACK::PLUQ_undecic_safe_st` once, validates the completed float32 factor, then writes the packed factor, complete raw LAPACK P/Q, and complete decoded mathematical row/column orders. All five raw files and the final completion JSON use exclusive creation.
* `undecic-wall-safe-capture-schur-engine.cpp` includes the original frozen Schur source through the new capture entry. The original program still writes S before its one in-place PLUQ.
* `undecic-schur-capture-backend.py` and `undecic-wall-safe-capture-schur-engine.py` extend the source-bound cache without changing the closed parent cache. They validate every captured artifact and digest, compare raw and decoded permutations, match the native trace and ordered minor, and retain the exact solve/D provenance.
* Reports mark the numerical rank and physical-wall quantities as candidates. Independent physical Schur and complete S/LU checks remain required.

| Source | SHA256 |
| --- | --- |
| Capture adapter | `47893a608e4d96ee460ff085d06235908524d0cb107fffed3a6ab89fcde69716` |
| Thin native entry | `e472915f33def7ef84e50c6ba7e58714532f9f557da2aadc9f231414f215244e` |
| Capture Python helper | `2d2af8321397515fdfa5c2b499ca00a7799115b55ee3486290efabea67864481` |
| Capture Python wrapper | `66a913a678ecfde1b1ff7b6c547990be13bf84b261a2f85c7454eb526528d28f` |

Build-only, Python syntax, and help checks passed. The compiled executable is `/tmp/undecic-wall-safe-capture-schur-engine-cfa5b49732ea7d4d57b2`. The closed safe adapter, original undecic implementation, and earlier fixture are unchanged.

## Future launch

For the fixed pilot, after the accepted B, actual saved X, exact physical X identity, and same-coefficient D are available, the proposed single S command is:

```sh
uv run --no-project python "$W/undecic-wall-safe-capture-schur-engine.py" \
  --solve-certificate "$J-solve.json" \
  --d-input "$A-D.bin" --d-certificate "$J-D-construction.json" \
  --matrix-output "$A-S.f32" --output "$J-schur.json" \
  --capture-prefix "$A-S-capture"
```

Here `W=<unit>/work`, `J=<unit>/work/undecic-pilot-050`, and `A=<unit>/tmp/undecic-pilot-050`. This source task does not authorize that numerical launch.

The capture suffixes are `.factor.f32`, `.row-lapack.u32`, `.column-lapack.u32`, `.row-order.u32`, `.column-order.u32`, and `.capture.json`. The main report exposes both `factorization` with complete orders and `factor_capture` with the artifact paths and hashes; `matrix` remains the original S.

## Independent gate

The physical S gate must compare every entry of \(S=N^{\mathsf T}DN\), with the actual solve layout \(N=[-X;I]\), against the saved matrix. A new thin gate can adopt the existing X-only certificate and call the frozen star-provenance native engine's `--stage schur`, avoiding a repeated X check.

The existing `nonic-pluq-safe-dense-residual-engine.cpp` accepts the captured factor directly. Set all four shape arguments `--rows`, `--cols`, `--input-rows`, and `--input-cols` to 13145; set `--rank` to the captured candidate rank. Use original `S.f32` as `--input`, the captured `.factor.f32` as `--factor-input`, and the captured full mathematical order files as `--row-order` and `--column-order`. Supply every recorded SHA256. Omit source-selection options because this is the complete S. The check must cover all 172,791,025 entries with zero residual and verify every claimed U pivot.

The existing compiled dense checker is recorded by `nonic-retained-schur-minor-27-manifest.json` under `binary.residual`, SHA256 `dc84f226e136061a789e5e3494b9dc306ae2f3e2431a89948208e09c3fae5b38`; its source SHA256 is `b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e`. Only the generic checker is reused, not the fixed-case nonic runner.

## Resource

For \(h=13145\), capture adds one 691,164,100-byte factor and four 52,580-byte permutation files, plus small JSON records. It streams the existing factor and allocates only linear-size permutation buffers; the 64-MiB miscellaneous allowance already covers these additional buffers. The original S computation's dense base remains 2,186,539,300 bytes, with planned reserve-inclusive peak 5,486,959,988 bytes.

The 300-second, 8-GiB process, 3-GiB array, and one-heavy-job limits remain unchanged. The pilot's existing conservative 24,846,511,688-byte disk preflight includes the extra S factor and a worst-case complete failed residual stream; the small order and JSON files fit its 64-MiB allowance.
