# Undecic safe backend result

The separately named undecic rank and symmetric Schur entry points now use `FFPACK::_PLUQ_nonic_safe_st`, with the frozen overlap-safe S/T implementation. The original undecic source and closed nonic source remain unchanged. No undecic production preparation, construction, or rank has run.

## Implementation

* `undecic-pluq-safe-adapter.h` includes installed declarations before the thin translation unit aliases `PLUQ`, then calls the unique nine-argument local recursion with threshold 256. Compiled FFLAS arithmetic remains enabled.
* `undecic-wall-safe-rank-engine.cpp` and `undecic-wall-safe-schur-engine.cpp` include their frozen undecic implementation through that alias. Each completed PLUQ call emits a separate native trace, including entry identity, dimensions, rank, and recursive counters.
* `undecic-safe-backend.py` and the two separately named safe Python wrappers bind the build cache to the relevant source closure, compiler and flags, FFLAS/Givaro headers and libraries, macOS build, architecture, SDK, and Accelerate link stub. Build inputs are checked again before cache publication.
* Saved-factor solving requires a safe rank certificate with matching source, executable, trace, physical input, factor, permutation, and minor provenance. Schur reduction requires that solve chain and matching D coefficient and basis hashes. Old G2 rank and solve certificates were explicitly rejected by the same public validation functions used in execution.

The local recursion SHA256 is `0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31`. Its prior whole-B validation is recorded in [nonic-pluq-safe-full-certificate.json](nonic-pluq-safe-full-certificate.json), SHA256 `8f30b0f2d40a89c47e7d75324f1a76bf8114763d96defdb42b728a97a9f0e476`; this task did not recompute that certificate.

## Validation

Python syntax checks and both native builds passed. The single authorized invocation was:

```sh
uv run --no-project python work/undecic-safe-symmetric-fixture.py
```

It reused the existing G2 fixture and its original two-mask high-bit constructor check. The complete result, source hashes, command arguments, and artifact hashes are in [undecic-safe-symmetric-fixture/result.json](undecic-safe-symmetric-fixture/result.json), SHA256 `359739aa63d63a14346ddd7939ed213c8041725b2342b7d111264e148e386347`.

| Quantity | Result over the field of order 251 |
| --- | --- |
| Physical G2 wall | Dimension 21, rank 21, determinant 128 |
| Cross block B | Shape 6 by 15, rank 6, ordered pivot determinant 1 |
| Symmetric residual S | Dimension 9, rank 9, determinant 128 |
| Residual diagonal | Six nonzero entries retained |
| Factor order | Nontrivial permutation retained |
| Exact relation | `B_pivot X = B_free` and `S = N^T D N` checked |
| Physical minor | Original ordered physical minor determinant checked |
| High-bit constructor | `[[0,244],[244,0]]`, with ambient bit 34 present |

Exactly four tiny constructions, one B rank, one saved-factor solve, and one Schur rank ran. No high-bit rank ran. Both rank traces report one entered call, one completed call, one base case, and final depth zero. The tiny fixture therefore verifies entry routing and the symmetric contract; it does not exercise recursive S/T moves.

## Scope

This result validates the adapter and the existing tiny fixture. Production B still needs a full independent LU identity certificate, and production X and S need exact physical residual and Schur identity checks. A native PLUQ status or a nonzero reported pivot product alone is not promoted to accepted production evidence.
