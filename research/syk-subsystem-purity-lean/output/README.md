# Haar purity of a fermionic subsystem

This is a partial formalization associated with Atlas 63. The two files under `ResearchAtlas` are unmodified. The problem's challenge declaration is outside the project. The code uses Lean 4.37.0-rc1 and mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.

## Recovery

Use an isolated copy of this directory. Install the toolchain with elan. The committed Lake manifest pins mathlib and its dependencies. In a fresh copy prepare the mathlib cache, then build the intended module. In the shared research workspace use the single-command wrapper in [the unit entry](../ENTRY.md) instead. The private local package overrides and build products are disposable.

```sh
lake exe cache get
LEAN_NUM_THREADS=1 lake build +SYK.SelectedAudit
```

The audit modules contain `#check @...` and `#print axioms` commands. Consult [the state file](../work/STATE.md) for which targets have actually passed. A pre-existing private comparator dependency of the original Atlas package is unused by the two copied modules and is omitted from this package. No code depends on the original directory structure.

## Source

* [Atlas](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas) supplies the original model and observable. Its private sources remain subject to Owner's permissions.
* [mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) provides the main proof library. See the [license](license/mathlib).
* [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/Normed/Operator/LinearIsometryEquiv) provides the operator-norm topology and compactness of the orthogonal group. Both files in this subdirectory are unmodified. See the [license](license/TauCeti).
* The [source note](../work/Upstream.md) identifies the other selected upstream sources and the scope of reuse.

## Theorem guide

| Import | Main declaration | Scope |
| --- | --- | --- |
| `SYK.Selected` | `SYK.syk_selected_tail`, `SYK.syk_selected_tendsto` | Actual Atlas couplings, random invariant selections, all unit vectors at selected energies. |
| `SYK.Purity` | `SYK.rotatedPurity_eq_trace` | Parity average followed by the reduction to the first modes after rotation. |
| `SYK.Consequence` | `SYK.fullPurityBad_le_worstAngular` | Finite full-spectrum union bound with the exact sector dimension. |
| `SYK.LogSpectrum` | `SYK.FullSpectrumRate.limsup` | Upper estimate converted to the extended-real limit superior, allowing zero probabilities. |
| `SYK.PairOneRate` | `SYK.one_mode_haar_rate`, `SYK.one_mode_spectrum_finite` | Sharp rate for one mode and a finite-size bound for the full spectrum. |
| `SYK.VacuumLimit` | `SYK.vacuum_lower` | Matching lower exponent at arbitrary fixed mode count for the all-zero positive-parity vacuum. |
| `SYK.QuarticMoment` | `SYK.evenMoment_four_bounds`, `SYK.evenMoment_six_upper` | Spectral moments of the positive-parity block, using the original normalization and sign. |
| `SYK.EmptyBandLimit` | `SYK.empty_band_vanishes` | The probability that the actual closed band is empty tends to zero. |
| `SYK.BandFinite` | `SYK.syk_band_finite`, `SYK.one_mode_central_band` | Explicit penalty for the empty band and unconditional one-mode threshold. |

The density matrix is fixed before a fresh Haar sample. The angular supremum may choose a different state in each dimension. The disorder variables are the unaltered increasing quartets, with no auxiliary randomization in the final SYK probabilities. An empty selection has defect zero. An empty central band has defect two. The positive constant in the band bound does not give the Atlas zero-limit assertion.
