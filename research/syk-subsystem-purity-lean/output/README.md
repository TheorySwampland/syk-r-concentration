# Haar purity of a fermionic subsystem

This Lean package proves the sharp Haar tail exponent at fixed subsystem size and an upper bound for the full positive-parity SYK spectrum. It also proves a bound on the worst trace-norm defect in the actual closed central band and a vanishing result for subexponential invariant selections. The Atlas conjecture about vanishing defect throughout the band remains open here.

## Result

With $N=2n$, fix $m\ge1$ and $1<r<2^m$. For each input density matrix $\rho$, dephase between the two parity sectors, rotate by an independent Haar orthogonal frame and trace out all but the first $m$ spins. Write $D_\rho=2^m\operatorname{Tr}(\rho_{\rm local}^2)$. Then

$$
 \lim_{n\to\infty}\frac1{2n}\log\sup_\rho\Pr(D_\rho>r)
 =\frac m2\log(2-r^{1/m}).
$$

The supremum is over individual probabilities at each size. The positive-parity vacuum has the same exponent. For one mode the vacuum maximizes the probability at every finite size $n\ge1$. For $n\ge2$ the supremum equals the mass of $(r-1,\infty)$ under $\operatorname{Beta}(1/2,n-1)$ for every real threshold.

At the Atlas sizes $n=4(j+1)+1$, the upper exponent for the full positive-parity spectrum has an additional $(\log 2)/2$. The disorder consists of the original independent standard real Gaussians indexed by increasing quartets. The event ranges over every unit eigenvector at every energy, including complete degenerate eigenspheres. On the closed band $[-1,1]$ the probability of a worst trace-norm defect above

$$
 \sqrt{(2-2^{-1/m})^m-1}+\varepsilon
$$

tends to zero for every $\varepsilon>0$. The constant before $\varepsilon$ belongs to $(0,1)$. No sharpness for actual SYK eigenstates follows. The empty band incurs defect two. The separate selection theorem assigns zero to an empty selection.

## Use

```lean
import SYK

#check @SYK.haar_purity_extremum
#check @SYK.syk_full_spectrum_sup
#check @SYK.syk_central_band_bound
#check @SYK.syk_selected_growth
#print axioms SYK.syk_central_band_bound
```

| Source | Declarations and scope |
| --- | --- |
| [Result](SYK/Result.lean) | `haar_purity_extremum`, `vacuum_purity_rate`, `syk_full_spectrum_rate`, `syk_full_spectrum_purity`, `syk_central_band_bound`, `syk_central_band_constant` |
| [Physical](SYK/Physical.lean) | `haar_purity_trace_limit` uses any spin implementation. Its existence and the continuity of the resulting purity are proved. `syk_full_spectrum_sup` displays the exact matrix marginal and the eigenstate quantifiers. |
| [GoodTilt](SYK/GoodTilt.lean) and [VacuumLimit](SYK/VacuumLimit.lean) | `Tilt.haar_purity_upper` is uniform in the input. `vacuum_lower` supplies the matching lower exponent. |
| [PairBeta](SYK/PairBeta.lean) | `one_mode_sup_beta` gives the exact one-mode tail. |
| [Band](SYK/Band.lean), [EmptyBandLimit](SYK/EmptyBandLimit.lean) and [BandFinite](SYK/BandFinite.lean) | `measurable_worstDefect`, `empty_band_vanishes`, `syk_band_finite`, `one_mode_central_band` |
| [Selected](SYK/Selected.lean) | `syk_selected_tail` and `syk_selected_tendsto` for measurable selections invariant almost surely under each fixed proper rotation. |
| [SelectionGrowth](SYK/SelectionGrowth.lean) and [SelectionEndpoint](SYK/SelectionEndpoint.lean) | `syk_selected_growth`, `syk_selected_quantile` and `band_exceedance_iff_selection` give a size bound in probability, the finite quantile and the exact empty-band term. |

## Recovery

The complete build input is this directory, without `.lake`. The [manifest](lake-manifest.json) pins mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and its dependencies. Keep the [toolchain](lean-toolchain), manifest and Lake configuration together. The external cache, any local package overrides and the parent repository are unnecessary for an independent checkout. The source checksum file covers all included Lean files, configuration, licenses and both documents.

For an isolated machine with Git and elan, run the following in the package directory. Network access is needed for any missing toolchain, package or cache. The verification target includes the public module and the twenty declaration checks. The smaller `+SYK.SelectedAudit` target verifies the earlier selection result separately. On the shared research machine, follow the single-command queue in the [unit entry](../ENTRY.md).

```sh
shasum -a 256 -c SHA256SUMS
elan toolchain install leanprover/lean4:v4.37.0-rc1
LEAN_NUM_THREADS=1 lake exe cache get
LEAN_NUM_THREADS=1 lake build +SYK.DeliveryAudit
```

The actual incremental build of [DeliveryAudit](SYK/DeliveryAudit.lean) succeeded on Lean 4.37.0-rc1 with shared packages. Each declaration's transitive axioms were `propext`, `Classical.choice` and `Quot.sound`. The output contains linter and deprecation warnings. A cold rebuild on a separate machine has not been run. The surrounding unit includes the [original log](../work/audit/Delivery.log), the [type and axiom transcript](../work/audit/DeliveryAudit.txt), a [statement guide](../work/Result.md) and an [English proof](../work/Proof.en.md).

## Source and permission

The files [SYK](ResearchAtlas/Foundation/SYK.lean) and [Definition](ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) are unmodified copies of the Atlas definitions. The original challenge text is outside this package. The only comparison target concerns the full zero limit, so no Comparator certificate is claimed for these results. The private comparator dependency of the original package is unnecessary here.

See [Dependency](Dependency.md) for pinned versions, upstream adaptations and license files. The private model and local research material remain subject to Owner's permissions. The third-party licenses do not grant permission to publish the entire package.
