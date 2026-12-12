module

public import SYK.MomentQuadraticState

/-!
# One remaining input for the uniform upper tail

The input is the scalar tilted concentration statement (9) only for the
low-variance states. The reduction to these states is proved in this chain.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Quadratic

/-- Uniform concentration under the tilt restricted to states satisfying (2). -/
def GoodTilt (m : ℕ) : Prop :=
  UniformTiltedPurityCutoff (G := fun n ↦ {ρ // Good n ρ}) frameLaw
    (fun n ρ ↦ samplePurity m n ρ.1) (fun n ↦ 2*(n:ℝ)) m atTop

theorem uniform_purity_tail_of_good_tilt (m : ℕ) (hm : 0 < m) (htilt : GoodTilt m) :
    UniformPurityTail frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ)) m atTop := by
  have hN : Tendsto (fun n : ℕ ↦ 2 * (n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  refine purity_tail_of_variance_split frameLaw (samplePurity m) Good potential m hm
    (K := stepConstant m) hN ?_ ?_ htilt
  · exact Eventually.of_forall fun n ρ ↦
      ⟨(continuous_samplePurity m n ρ).measurable, samplePurity_mem_Icc m n ρ⟩
  · have hsize := ((tendsto_rpow_atTop (by norm_num : (0:ℝ) < 1/4)).comp hN).eventually_ge_atTop 48
    filter_upwards [eventually_ge_atTop m,hsize] with n hmn hn
    exact purity_split hmn (hm.trans_le hmn) hn

/-- At each size the supremum runs over the actual density matrices. This
sandwich excludes zero probabilities eventually whenever the witness lower
bound has been supplied. -/
theorem angular_probability_bounds (m : ℕ) (hm : 0 < m) (htilt : GoodTilt m)
    {r : ℝ} (hr : 1 < r) (hr' : r < (2:ℝ)^m)
    (hlow : PurityWitnessLower frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ))
      m atTop (r ^ (1/(m:ℝ)))) :
    ∀ δ : ℝ, 0 < δ → ∀ᶠ n : ℕ in atTop,
      supPurityProbability (frameLaw n) (samplePurity m n) r ∈
        Set.Icc (exp (2*(n:ℝ) * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) - δ)))
          (exp (2*(n:ℝ) * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) + δ))) :=
  supPurityProbability_bounds_rpow frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ)) m hm
    (tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num))
    (uniform_purity_tail_of_good_tilt m hm htilt) hr hr' hlow

end SYK.Quadratic
