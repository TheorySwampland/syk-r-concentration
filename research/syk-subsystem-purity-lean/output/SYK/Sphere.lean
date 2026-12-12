/-
Adapted in part from Google DeepMind PaperLib 6fbdced1be1cb1154052f19f5ca64052e32dc819,
Probability/Concentration/SphericalProjection.lean (Apache-2.0, see license/PaperLib).
The factorial calculation and integral-series comparison are changed to use the
intrinsic moment recursion and cosh, without any hypothesis on odd moments.
-/
module

public import SYK.SphereMoment
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
public import Mathlib.MeasureTheory.Function.SpecialFunctions.Basic

/-!
# Sharp sub-Gaussian sphere-coordinate estimate

The bound retains the dimension in the exponent. The coefficient vector may
depend on all data kept fixed before the fresh sphere draw.
-/

@[expose] public section

noncomputable section
open MeasureTheory
open scoped RealInnerProductSpace

namespace SYK

variable {Ω E : Type*} [MeasurableSpace Ω] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  (μ : Measure Ω) [IsProbabilityMeasure μ] (U : Ω → E)
  (hU : Measurable U) (hunit : ∀ ω, ‖U ω‖ = 1) (hinv : RadialEvenMoment μ U)

section
include hU hunit hinv

/-- All even moments are bounded by those of a centered normal with variance `1/d`. -/
theorem sphere_moment_le (hd : 1 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ ≤ 1) (k : ℕ) :
    (∫ ω, ⟪v, U ω⟫ ^ (2*k) ∂μ) ≤
      ((2*k).factorial : ℝ) / (2^k * (k.factorial : ℝ) * (Module.finrank ℝ E : ℝ)^k) := by
  let d := Module.finrank ℝ E
  have hd' : 0 < (d : ℝ) := Nat.cast_pos.mpr hd
  let i : Fin d := ⟨0, hd⟩
  let u := stdOrthonormalBasis ℝ E i
  have hu : ‖u‖ = 1 := (stdOrthonormalBasis ℝ E).orthonormal.norm_eq_one i
  have hn (r : ℕ) : 0 ≤ ∫ ω, ⟪u, U ω⟫ ^ (2*r) ∂μ :=
    integral_nonneg fun _ ↦ by rw [pow_mul]; positivity
  rw [sphere_moment_rescale μ U hinv hu, real_inner_self_eq_norm_sq, ← pow_mul]
  refine (mul_le_of_le_one_left (hn k) (pow_le_one₀ (norm_nonneg v) hv)).trans ?_
  induction k with
  | zero => simp
  | succ k ih =>
    have hstep : (∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ) =
        (2*(k:ℝ)+1) / (2*(k:ℝ)+d) * (∫ ω, ⟪u, U ω⟫ ^ (2*k) ∂μ) := by
      rw [div_mul_eq_mul_div, eq_div_iff (by positivity), mul_comm]
      exact sphere_moment_recurrence μ U hU hunit hinv hu k
    rw [hstep]
    have hfrac : (2*(k:ℝ)+1) / (2*(k:ℝ)+d) ≤ (2*(k:ℝ)+1) / d :=
      div_le_div_of_nonneg_left (by positivity) hd' (le_add_of_nonneg_left (by positivity))
    refine (mul_le_mul hfrac ih (hn k) (by positivity)).trans_eq ?_
    have hfac2 : ((2 * (k + 1)).factorial : ℝ) =
        (2 * (k : ℝ) + 2) * (2 * (k : ℝ) + 1) * ((2 * k).factorial : ℝ) := by
      rw [show 2 * (k + 1) = (2 * k + 1) + 1 by omega,
        Nat.factorial_succ, Nat.factorial_succ]
      push_cast
      ring
    have hfack : ((k + 1).factorial : ℝ) = ((k : ℝ) + 1) * (k.factorial : ℝ) := by
      rw [Nat.factorial_succ]
      push_cast
      ring
    have hk : 0 < (k.factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos k)
    change _ = _ / (_ * _ * (d : ℝ) ^ (k+1))
    rw [hfac2, hfack, pow_succ, pow_succ]
    field_simp
    ring

/-- The cosh transform avoids making any assumption about the odd moments. -/
theorem sphere_cosh_le (hd : 1 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ ≤ 1) (t : ℝ) :
    (∫ ω, Real.cosh (t * ⟪v, U ω⟫) ∂μ) ≤
      Real.exp (t^2 / (2 * (Module.finrank ℝ E : ℝ))) := by
  let d := Module.finrank ℝ E
  let F (k : ℕ) (ω : Ω) := (t * ⟪v, U ω⟫) ^ (2*k) / ((2*k).factorial : ℝ)
  have hF (k : ℕ) : Integrable (F k) μ := by
    refine Integrable.of_bound (by unfold F; fun_prop)
      (|t| ^ (2*k) / ((2*k).factorial : ℝ)) (ae_of_all μ fun ω ↦ ?_)
    have hb : |⟪v, U ω⟫| ≤ 1 :=
      (abs_real_inner_le_norm _ _).trans (by rw [hunit, mul_one]; exact hv)
    simp only [F, Real.norm_eq_abs, abs_div, abs_pow, abs_mul, Nat.abs_cast]
    exact div_le_div_of_nonneg_right
      (pow_le_pow_left₀ (by positivity) (mul_le_of_le_one_right (abs_nonneg _) hb) _)
      (Nat.cast_nonneg _)
  let G (k : ℕ) := (t^2 / (2 * (d : ℝ)))^k / k.factorial
  have hd' : 0 < (d : ℝ) := Nat.cast_pos.mpr hd
  have hG (k : ℕ) : (∫ ω, F k ω ∂μ) ≤ G k := by
    simp only [F, mul_pow, integral_div, integral_const_mul, G]
    have hpow : 0 ≤ t ^ (2*k) := by rw [pow_mul]; positivity
    refine (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
      (sphere_moment_le μ U hU hunit hinv hd hv k) hpow)
      (Nat.cast_nonneg _)).trans_eq ?_
    have hfac : 0 < ((2*k).factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
    have hk : 0 < (k.factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
    change _ * (_ / (_ * _ * (d : ℝ)^k)) / _ = _
    rw [pow_mul, div_pow, mul_pow]
    field_simp
  have hsum : Summable fun k ↦ ∫ ω, ‖F k ω‖ ∂μ := by
    refine Summable.of_nonneg_of_le (fun _ ↦ integral_nonneg fun _ ↦ norm_nonneg _)
      (fun k ↦ ?_) (Real.summable_pow_div_factorial (t^2 / (2 * (d : ℝ))))
    have hp (ω) : 0 ≤ F k ω := by unfold F; rw [pow_mul]; positivity
    simpa only [fun ω ↦ Real.norm_of_nonneg (hp ω)] using hG k
  simp_rw [Real.cosh_eq_tsum]
  rw [← integral_tsum_of_summable_integral_norm hF hsum]
  calc
    _ ≤ ∑' k, G k :=
      (hasSum_integral_of_summable_integral_norm hF hsum).summable.tsum_le_tsum hG
        (Real.summable_pow_div_factorial _)
    _ = _ := by
      rw [Real.exp_eq_exp_ℝ]
      exact (congr_fun NormedSpace.exp_eq_tsum_div _).symm

/-- A dimension-exact two-sided tail bound, including coefficient vectors shorter than one. -/
theorem sphere_tail (hd : 1 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ ≤ 1)
    {x : ℝ} (hx : 0 < x) :
    μ.real {ω | x < |⟪v, U ω⟫|} ≤
      2 * Real.exp (-(Module.finrank ℝ E : ℝ) * x^2 / 2) := by
  let d := (Module.finrank ℝ E : ℝ)
  have hd' : 0 < d := Nat.cast_pos.mpr hd
  let t := d * x
  have ht : 0 < t := mul_pos hd' hx
  let f := fun ω ↦ Real.cosh (t * ⟪v, U ω⟫)
  have hf : Integrable f μ := by
    refine Integrable.of_bound (by unfold f; fun_prop) (Real.cosh t) (ae_of_all μ fun ω ↦ ?_)
    rw [Real.norm_of_nonneg (Real.cosh_pos _).le, Real.cosh_le_cosh, abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _)
      ((abs_real_inner_le_norm _ _).trans (by rw [hunit, mul_one]; exact hv))
  have hsub : {ω | x < |⟪v, U ω⟫|} ⊆ {ω | Real.exp (t*x) / 2 ≤ f ω} := by
    intro ω hω
    change x < |⟪v, U ω⟫| at hω
    refine le_trans (b := Real.cosh (t*x)) ?_ ?_
    · rw [Real.cosh_eq]
      exact div_le_div_of_nonneg_right (le_add_of_nonneg_right (Real.exp_pos _).le) two_pos.le
    · change Real.cosh (t*x) ≤ Real.cosh (t * ⟪v, U ω⟫)
      rw [Real.cosh_le_cosh, abs_mul t x, abs_mul t ⟪v, U ω⟫, abs_of_pos hx]
      exact mul_le_mul_of_nonneg_left hω.le (abs_nonneg _)
  have hh := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ (fun ω ↦ (Real.cosh_pos (t * ⟪v, U ω⟫)).le)) hf (Real.exp (t*x)/2)
  calc
    _ ≤ μ.real {ω | Real.exp (t*x) / 2 ≤ f ω} := measureReal_mono hsub
    _ ≤ Real.exp (t^2 / (2*d)) / (Real.exp (t*x) / 2) := by
      apply (le_div_iff₀ (by positivity)).2
      rw [mul_comm]
      exact hh.trans (sphere_cosh_le μ U hU hunit hinv hd hv t)
    _ = _ := by
      rw [div_div_eq_mul_div, mul_comm _ (2 : ℝ), mul_div_assoc, ← Real.exp_sub]
      congr 2
      change t^2 / (2*d) - t*x = -d*x^2/2
      unfold t
      field_simp
      ring

end
end SYK
