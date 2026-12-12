module

public import SYK.TiltPointwise
public import SYK.ColumnMoment
public import Mathlib.MeasureTheory.Measure.Tilted
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Uniform second-moment estimate under a quadratic tilt

Theorem `Form.residual_secondMoment` handles a single spherical fibre while
keeping the exact ambient speed and the original probability normalization.
Its hypotheses allow a positive semidefinite operator of arbitrary rank.
-/

@[expose] public section
noncomputable section

open MeasureTheory
open scoped RealInnerProductSpace

namespace SYK.Tilt

variable {E Ω : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] [MeasurableSpace Ω]
  {μ : Measure Ω} {U : Ω → E} {A k p N : ℝ}

/-- Deterministic denominator for the final normalized bound. -/
lemma cost_nonneg {d : ℝ} (hk : 0 ≤ k) (hd : d ≤ N+1) : 0 ≤ cost N d k := by
  have : 0 ≤ N+1-d := sub_nonneg.mpr hd
  unfold cost
  positivity

namespace Form

variable (Q : Form E)

/-- The exact tilted law on the original sample space. -/
def law (μ : Measure Ω) (U : Ω → E) (A p : ℝ) : Measure Ω :=
  μ.tilted (fun ω => p * Real.log (A * (1 + Q.q (U ω))))

/-- No null-measurability shortcut is needed for this normalization. -/
theorem law_probability [IsProbabilityMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hA : 0 < A) (p : ℝ) :
    IsProbabilityMeasure (Q.law μ U A p) :=
  isProbabilityMeasure_tilted
    (integrable_sphere hU hu (Q.weight_contDiff hA p).continuous)

/-- A bound valid before dividing by the integral of the weight. -/
theorem residual_weighted [IsFiniteMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hr : Spherical μ U)
    (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N) (hN : 0 ≤ N)
    (hd : (Module.finrank ℝ E : ℝ) ≤ N+1) (v : E) :
    N * (∫ ω, Q.weight A p (U ω) * ⟪v,Q.residual k (U ω)⟫^2 ∂μ) ≤
      (cost N (Module.finrank ℝ E) k * ‖v‖^2) * ∫ ω, Q.weight A p (U ω) ∂μ := by
  let F := Q.weight A p * Q.score k v
  let d : ℝ := Module.finrank ℝ E
  let G := fun x => fderiv ℝ F x (tangent v x) - (d - 1) * ⟪v,x⟫ * F x
  let c := cost N d k * ‖v‖ ^ 2
  have hF : ContDiff ℝ 1 F := (Q.weight_contDiff hA p).mul (Q.score_contDiff k v)
  have hG : Continuous G := by
    have ht : Continuous (tangent v) :=
      continuous_const.sub ((continuous_const.inner continuous_id).smul continuous_id)
    exact ((hF.continuous_fderiv one_ne_zero).clm_apply ht).sub
      ((continuous_const.mul (continuous_const.inner continuous_id)).mul hF.continuous)
  have hzero : (∫ ω, G (U ω) ∂μ) = 0 := sphere_stein hU hu hr v hF
  have hw := integrable_sphere (μ := μ) hU hu (Q.weight_contDiff hA p).continuous
  have hg := integrable_sphere (μ := μ) hU hu hG
  have hf : Continuous fun x => Q.weight A p x * ⟪v,Q.residual k x⟫^2 :=
    (Q.weight_contDiff hA p).continuous.mul
      ((continuous_const.inner (Q.residual_continuous hk)).pow 2)
  have hi := integrable_sphere (μ := μ) hU hu hf
  rw [← integral_const_mul]
  calc
    _ ≤ ∫ ω, c * Q.weight A p (U ω) - 2 * G (U ω) ∂μ :=
      integral_mono (hi.const_mul N) ((hw.const_mul c).sub (hg.const_mul 2))
        fun ω => Q.weighted_residual_pointwise hA hk hp hN hd v (hu ω)
    _ = _ := by
      rw [integral_sub (hw.const_mul c) (hg.const_mul 2), integral_const_mul,
        integral_const_mul, hzero, mul_zero, sub_zero]

/-- Residual second moment in every deterministic direction. For the purity
application, take `p = cN`, `k = 2c` and `dim E = N - 2m + 1`. -/
theorem residual_secondMoment [IsProbabilityMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hr : Spherical μ U)
    (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N) (hN : 0 < N)
    (hd : (Module.finrank ℝ E : ℝ) ≤ N+1) :
    ColumnSecondMoment (Q.law μ U A p) (fun ω => Q.residual k (U ω))
      (cost N (Module.finrank ℝ E) k / N) := by
  have hwi : Integrable (fun ω => Real.exp (p * Real.log (A * (1 + Q.q (U ω))))) μ :=
    integrable_sphere hU hu (Q.weight_contDiff hA p).continuous
  have hZ : 0 < ∫ ω, Q.weight A p (U ω) ∂μ := integral_exp_pos hwi
  intro v
  have hν := Q.law_probability (μ := μ) hU hu hA p
  have hf : Continuous fun x => ⟪v,Q.residual k x⟫^2 :=
    (continuous_const.inner (Q.residual_continuous hk)).pow 2
  refine ⟨integrable_sphere hU hu hf, ?_⟩
  rw [law, integral_tilted]
  simp only [smul_eq_mul, div_mul_eq_mul_div₀, integral_div]
  rw [div_le_div_iff₀ hZ hN, mul_comm _ N]
  exact Q.residual_weighted hU hu hr hA hk hp hN.le hd v

end Form
end SYK.Tilt
