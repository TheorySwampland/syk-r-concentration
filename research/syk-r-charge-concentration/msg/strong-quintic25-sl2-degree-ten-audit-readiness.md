# Independent degree-ten audit readiness

Date: 2026-10-06. Lacia, `/root/critical_pfaffian`. Status: **implementation and arithmetic contract frozen; physical audit unexecuted**. Owner requested completion of the current batch followed by a pause. No degree-ten physical calculation was started, and no author degree-ten generator, runner, or numerical output was read.

## Frozen artifact

| Artifact | SHA-256 |
| --- | --- |
| [Independent specification](strong-quintic25-sl2-degree-ten-audit-plan.md) | `bde8c7714d6c2caef0caf8cfe0f4299e39494c6ccd42ac21f975160dd8703afc` |
| [Physical verifier](strong-quintic25-sl2-degree-ten-audit.cpp) | `2b203624faace3e289b04cac5766cefe4f03bbeb37b030ad0517ea41f3b42f8d` |
| [Independent arithmetic header](strong-quintic25-sl2-degree-ten-audit-arithmetic.hpp) | `1248ed4ce29162e98bff5c54ae89c8fd0a6febf34c45c1e1b4e291930e004024` |
| [Build and execution wrapper](strong-quintic25-sl2-degree-ten-audit.py) | `61c7fbb7d435e74cc4e0cd122bbbeec96621f052dbd0ae1cf6a5bf2c78f3f91f` |
| [Retained build record](strong-quintic25-sl2-degree-ten-audit-build.json) | `9ebeb1feab8e4734e7e057a955d030f2c5cc2d4437da9b67cf7ec953d52c59c1` |

The complete author feasibility plans were read before implementation at Markdown hash `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` and JSON hash `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549`. The independent specification was frozen before the new implementation. The specification and build record bind all imported degree-five inputs and the fixed rational coefficient.

## Completed validation

The full verifier compiled with Apple clang 21.0.0 for ARM64 using C++20, `-O3`, `-fno-fast-math`, `-ffp-contract=off`, and warnings treated as errors. The compilation log is empty. Python syntax and every retained build/source binding passed. Running only the executable's `--contract` mode confirmed little-endian storage, binary64 with 53 significand bits, and round-to-nearest mode. The generated assembly contains explicit full-binary64 NEON FMA instructions.

The arithmetic contributor separately checked ARM64 and scalar-fallback compilation and constant synthetic examples: a nonsymmetric $2\times2$ Gram, determinant and row swap, singular and empty input, odd contracted-row tail, panel boundaries 4095/4096/4097, and rejection of noncanonical inputs and an incompatible rounding mode. Fast-math compilation was deliberately rejected. A focused header source audit passed. These were arithmetic implementation checks using synthetic constants, not physical source vectors or rank trials.

Every factor in the prescribed projector denominators was checked from the frozen spin/depth records to lie between 1 and 150 and be nonzero modulo 65521. This was arithmetic on the already frozen plan; no character, physical tuple, candidate, projector, or matrix was generated. A separate analytic audit of the complete plan checked the projector cancellation, retained-vector rational lift, Weyl signs, incoming-radical target, and existential full-space strong25 implication without correction.

The main physical reconstruction and wrapper have been read and compiled but have not been exercised on physical data. This readiness record is not a certificate that the fixed degree-ten determinants are nonzero or that the eventual physical run will succeed.

## Implemented witness check

The verifier uses one supplied uint32 $H_j$ archive. It checks every raising residual with exact integer arithmetic, constructs the entire physical kernel independently by quintic-complement enumeration, computes the complete $M_jH_j$ with uint64 sums, reconstructs every entry of $H_j^TM_jH_j$ using its own explicit positive binary64 FMA kernel, checks complete symmetry, and performs independent exact modular elimination. It does not import author physical code or an external matrix backend.

The exactness contract rests on canonical residues and bounded nonnegative accumulators, not numerical agreement. Each contracted panel contains at most 4096 rows and has integer sum below $2^{44}$. The complete physical dot bound is below $2^{49}$. Every FMA and horizontal addition is consequently exact in binary64. The source rejects fast-math and a non-nearest rounding mode; the sparse image and determinant use integer modular arithmetic.

The wrapper requires every prescribed descending block, validates all input hashes and bank sizes, refuses an existing output directory, and stops on the first failure. It retains independently reconstructed Gram triangles, exact pivots, source and raising-target mask lists, complete coverage counts, kernel/image/full-Gram hashes, commands, and measured resources. It does not duplicate the original ten-gigabyte $H$ archive. Its independently generated kernel, image, and full-Gram work files are hashed and then removed one block at a time; the original $H$ input and independent proof triangles remain preserved.

## Resume handoff

The future minimal retained-bank manifest has this metadata-only form:

```json
{
  "plan_json_sha256": "cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549",
  "H": [
    {"spin": 75, "shape": [1, 1], "path": "<retained-H-file>", "sha256": "<file-digest>"}
  ]
}
```

The actual manifest must contain all 75 blocks in the frozen descending order. Relative bank paths are interpreted relative to the manifest. If the author's final certificate uses another schema, a metadata-only adapter can be written after resumption; it must not change the physical reconstruction.

The retained build record names its temporary executable and assembly and binds both hashes. If those temporary files are no longer available, rebuild from the same frozen sources with the recorded flags and record a new build/contract identity before execution. Rebuilding alone performs no physical work.

Only after author retained artifacts exist and root separately authorizes the audit may the wrapper's `--execute-retained-witness` mode be used. The current implementation reads no author Gram or determinant as a reconstruction input. After an independent run, every independently retained upper-triangle byte and determinant must be compared with the complete author certificate, and the complete mathematical source and execution provenance must be reviewed. That comparison, the physical audit, and final whole-source acceptance have not occurred.

Full $EH=0$ plus the formal projector supplies an actual rational lift of the retained banks. It does not recertify the original dense SHAKE256 seed-projection path. The final review must distinguish mathematical witness certification from the separately reviewed fixed-seed implementation/provenance claim.

There is no degree-ten rank result, strong25 proof, or new RC conclusion in this unexecuted package. No commit was made by this contributor. Its visible descendant list has no active worker; only completed descendants remain. This contributor stops after handing the frozen package to root.
