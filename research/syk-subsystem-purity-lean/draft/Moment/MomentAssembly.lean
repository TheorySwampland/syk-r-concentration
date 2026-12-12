module

public import SYK.MomentQuadraticTail
public import SYK.ResidualCutoff
public import SYK.Consequence

/-!
# Combining the remaining good-frame condition with the Atlas consequences

This draft assumes the high-probability event for the residual tests. The
lower construction enters only the equality of angular rates. Empty-band
decay enters only the final threshold for the full Atlas band.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real ResearchAtlas.Foundation.SYK
open ResearchAtlas.Atlas0063SykStrongSubsystemEth
open scoped Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Quadratic

/-- Simultaneous geometric tests, restricted to the low-variance states. -/
def GoodResidual (m : ℕ) : Prop :=
  UniformResidualFrames (n := fun n : ℕ ↦ n) (G := fun n ↦ {ρ // Good n ρ})
    frameLaw (fun n ρ ↦ samplePurity m n ρ.val) (fun _ ρ ↦ ρ.val.val)
    majoranaScale m atTop

theorem goodTilt_of_residual {m : ℕ} (hframe : GoodResidual m) : GoodTilt m := by
  refine uniform_tilted_cutoff_of_residual_frames
    (n := fun n : ℕ ↦ n) (G := fun n ↦ {ρ // Good n ρ})
    frameLaw (fun n ρ ↦ samplePurity m n ρ.val) (fun _ ρ ↦ ρ.val.val)
    majoranaScale m (fun _ ρ ↦ ρ.val.property) ?_ hframe
  exact Eventually.of_forall fun n ρ ↦
    ⟨(continuous_samplePurity m n ρ.val).measurable, samplePurity_mem_Icc m n ρ.val⟩

theorem haar_upper_of_goodResidual {m : ℕ} (hm : 1 ≤ m) (hf : GoodResidual m) :
    HaarUpper m :=
  uniform_purity_tail_of_good_tilt m hm (goodTilt_of_residual hf)

theorem haar_extremum_of_goodResidual {m : ℕ} (hm : 1 ≤ m)
    (hf : GoodResidual m) (hl : HaarLower m) : HaarExtremum m :=
  haar_extremum_of_bounds hm (haar_upper_of_goodResidual hm hf) hl

theorem spectrum_of_goodResidual {m : ℕ} (hm : 1 ≤ m) (hf : GoodResidual m) :
    FullSpectrumRate m :=
  syk_spectrum_of_haar (haar_upper_of_goodResidual hm hf)

theorem central_band_of_goodResidual {m : ℕ} (hm : 1 ≤ m)
    (hf : GoodResidual m) (he : EmptyBandVanishes) {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j ↦ couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J > defectCut m + ε}) atTop (𝓝 0) :=
  central_band_of_spectrum_rate hm (spectrum_of_goodResidual hm hf) he hε

end SYK.Quadratic
