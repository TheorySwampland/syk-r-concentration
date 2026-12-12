/-
The lemmas on nonnegativity, support and density transfer below adapt
TauCeti/Probability/Distributions/Beta/Basic.lean at
e0c9948c9a026d0ec4127fb1b9869c43aac2c83c.
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Released under Apache 2.0 license as described in license/TauCeti.
Authors of the source: Codex

We replace the Gamma and Dirichlet dependencies of the sphere-coordinate
derivation by the radial moment identity and the bounded moment problem.
-/
module

public import SYK.SphereMoment
public import Mathlib.Probability.Distributions.Beta
public import Mathlib.Probability.Moments.ComplexMGF
public import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-!
# Squared projection law and interval lower bound

This argument computes the *law* of the squared coordinate on the original
probability space. No choice of a direction on the complement of other columns
has to be measurable across all such complements.
-/

@[expose] public section

noncomputable section
open MeasureTheory ProbabilityTheory Set
open scoped RealInnerProductSpace ENNReal

namespace SYK

section BoundedMoment
variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
  {X : Ω → ℝ}

private lemma complexMGF_moment_series (hX : Measurable X)
    (hX1 : ∀ᵐ ω ∂μ, |X ω| ≤ 1) (z : ℂ) :
    complexMGF X μ z =
    ∑' n : ℕ, (z^n * ((∫ ω, X ω ^ n ∂μ : ℝ) : ℂ)) / (n.factorial : ℂ) := by
  let F (n : ℕ) (ω : Ω) := (z * X ω)^n / (n.factorial : ℂ)
  have hF (n : ℕ) : ∀ᵐ ω ∂μ, ‖F n ω‖ ≤ ‖z‖^n / n.factorial := by
    filter_upwards [hX1] with ω hω
    simp only [F, norm_div, norm_pow, norm_mul, Complex.norm_real, Real.norm_eq_abs,
      Complex.norm_natCast]
    exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (by positivity)
      (mul_le_of_le_one_right (norm_nonneg _) hω) n) (Nat.cast_nonneg _)
  have hi (n : ℕ) : Integrable (F n) μ :=
    Integrable.of_bound (by unfold F; fun_prop) _ (hF n)
  have hs : Summable fun n ↦ ∫ ω, ‖F n ω‖ ∂μ := by
    refine Summable.of_nonneg_of_le (fun _ ↦ integral_nonneg fun _ ↦ norm_nonneg _)
      (fun n ↦ ?_) (Real.summable_pow_div_factorial ‖z‖)
    exact (integral_mono_ae (hi n).norm (integrable_const _) (hF n)).trans_eq (by simp)
  have he (ω : Ω) : Complex.exp (z * X ω) = ∑' n, F n ω := by
    rw [Complex.exp_eq_exp_ℂ]
    exact congr_fun NormedSpace.exp_eq_tsum_div _
  simp_rw [complexMGF, he]
  rw [← integral_tsum_of_summable_integral_norm hi hs]
  apply tsum_congr
  intro n
  simp only [F, mul_pow, integral_div, integral_const_mul, ← Complex.ofReal_pow,
    integral_complex_ofReal]

/-- Uniqueness for real random variables bounded in absolute value by one. -/
theorem unit_moment_map_eq {Ω' : Type*} [MeasurableSpace Ω'] {ν : Measure Ω'}
    [IsProbabilityMeasure ν] {Y : Ω' → ℝ}
    (hX : Measurable X) (hX1 : ∀ᵐ ω ∂μ, |X ω| ≤ 1)
    (hY : Measurable Y) (hY1 : ∀ᵐ ω ∂ν, |Y ω| ≤ 1)
    (hm : ∀ n : ℕ, (∫ ω, X ω ^ n ∂μ) = ∫ ω, Y ω ^ n ∂ν) :
    μ.map X = ν.map Y := by
  refine Measure.ext_of_complexMGF_eq hX.aemeasurable hY.aemeasurable ?_
  funext z
  simp_rw [complexMGF_moment_series hX hX1, complexMGF_moment_series hY hY1, hm]
end BoundedMoment

section Beta
variable {a b : ℝ}

lemma sphere_beta_density_nonneg (ha : 0 < a) (hb : 0 < b) (x : ℝ) :
    0 ≤ betaPDFReal a b x := by
  rw [betaPDFReal]
  split_ifs with hx
  · exact mul_nonneg (mul_nonneg (one_div_nonneg.mpr (beta_pos ha hb).le)
      (Real.rpow_nonneg hx.1.le _)) (Real.rpow_nonneg (sub_nonneg.mpr hx.2.le) _)
  · exact le_rfl

private lemma beta_unit_ae (a b : ℝ) : ∀ᵐ x ∂betaMeasure a b, |x| ≤ 1 := by
  have hp : betaPDF a b = ENNReal.ofReal ∘ betaPDFReal a b := rfl
  rw [betaMeasure, hp, ae_withDensity_iff
    (ENNReal.measurable_ofReal.comp (measurable_betaPDFReal a b))]
  refine ae_of_all _ fun x hx ↦ ?_
  have hx₀ : 0 < x := by
    by_contra! h
    exact hx (betaPDF_eq_zero_of_nonpos h)
  have hx₁ : x < 1 := by
    by_contra! h
    exact hx (betaPDF_eq_zero_of_one_le h)
  rw [abs_of_pos hx₀]
  exact hx₁.le

private lemma beta_integral (ha : 0 < a) (hb : 0 < b) (g : ℝ → ℝ) :
    (∫ x, g x ∂betaMeasure a b) = ∫ x, betaPDFReal a b x * g x := by
  rw [betaMeasure, integral_withDensity_eq_integral_toReal_smul
    (show Measurable (betaPDF a b) from
      ENNReal.measurable_ofReal.comp (measurable_betaPDFReal a b))
    (ae_of_all _ (fun _ ↦ ENNReal.ofReal_lt_top))]
  simp_rw [betaPDF, ENNReal.toReal_ofReal (sphere_beta_density_nonneg ha hb _), smul_eq_mul]

lemma sphere_beta_integral_one (ha : 0 < a) (hb : 0 < b) :
    (∫ x, betaPDFReal a b x) = 1 := by
  have := isProbabilityMeasureBeta ha hb
  simpa using (beta_integral ha hb (fun _ ↦ 1)).symm

/-- A measurable region under the normalized beta law, evaluated using
the real-valued density. -/
theorem beta_region_mass (ha : 0 < a) (hb : 0 < b) {s : Set ℝ} (hs : MeasurableSet s) :
    (betaMeasure a b).real s = ∫ x in s, betaPDFReal a b x := by
  rw [← integral_indicator_one hs, beta_integral ha hb, ← integral_indicator hs]
  refine integral_congr_ae (ae_of_all _ fun x ↦ ?_)
  by_cases hx : x ∈ s <;> simp [hx]

private lemma beta_moment_mul (ha : 0 < a) (hb : 0 < b) (n : ℕ) :
    beta a b * (∫ x, x ^ n ∂betaMeasure a b) = beta (a + n) b := by
  have han : 0 < a + n := by positivity
  rw [beta_integral ha hb, ← integral_const_mul]
  calc
    _ = ∫ x, beta (a+n) b * betaPDFReal (a+n) b x := by
      refine integral_congr_ae (ae_of_all _ fun x ↦ ?_)
      simp only [betaPDFReal]
      split_ifs with hx
      · rw [show a + (n : ℝ) - 1 = a - 1 + n by ring,
          Real.rpow_add hx.1, Real.rpow_natCast]
        field_simp [(beta_pos ha hb).ne', (beta_pos han hb).ne']
      · ring
    _ = _ := by rw [integral_const_mul, sphere_beta_integral_one han hb, mul_one]

private lemma beta_shift (ha : 0 < a) (hb : 0 < b) :
    (a+b) * beta (a+1) b = a * beta a b := by
  rw [beta, beta, show a+1+b = a+b+1 by ring,
    Real.Gamma_add_one ha.ne', Real.Gamma_add_one (add_pos ha hb).ne']
  field_simp [(Real.Gamma_pos_of_pos (add_pos ha hb)).ne']

private lemma beta_moment_step (ha : 0 < a) (hb : 0 < b) (n : ℕ) :
    ((a+n)+b) * (∫ x, x ^ (n+1) ∂betaMeasure a b) =
      (a+n) * (∫ x, x ^ n ∂betaMeasure a b) := by
  apply mul_left_cancel₀ (beta_pos ha hb).ne'
  rw [mul_left_comm, beta_moment_mul ha hb, mul_left_comm (beta a b),
    beta_moment_mul ha hb, Nat.cast_add, Nat.cast_one, ← add_assoc]
  exact beta_shift (by positivity) hb

private lemma beta_mass_kernel (ha : 0 < a) (hb : 0 < b) :
    (∫ x, beta a b * betaPDFReal a b x) = beta a b := by
  rw [integral_const_mul, sphere_beta_integral_one ha hb, mul_one]

private lemma beta_half_le_two (hb : 1 ≤ b) : beta (1/2) b ≤ 2 := by
  have ha : (0 : ℝ) < 1/2 := by norm_num
  have hb' : 0 < b := lt_of_lt_of_le zero_lt_one hb
  have h2 : beta (1/2) 1 = 2 := by
    rw [beta, Real.Gamma_one, Real.Gamma_add_one ha.ne']
    field_simp [(Real.Gamma_pos_of_pos ha).ne']
  conv_rhs => rw [← h2]
  rw [← beta_mass_kernel ha hb', ← beta_mass_kernel ha zero_lt_one]
  refine integral_mono ((integrable_of_integral_eq_one (sphere_beta_integral_one ha hb')).const_mul _)
    ((integrable_of_integral_eq_one (sphere_beta_integral_one ha zero_lt_one)).const_mul _) ?_
  intro x
  simp only [betaPDFReal]
  split_ifs with hx
  · rw [sub_self, Real.rpow_zero, mul_one, ← mul_assoc, ← mul_assoc, ← mul_assoc,
      mul_one_div_cancel (beta_pos ha hb').ne', mul_one_div_cancel (beta_pos ha zero_lt_one).ne',
      one_mul]
    exact mul_le_of_le_one_right (Real.rpow_nonneg hx.1.le _)
      (Real.rpow_le_one (sub_nonneg.mpr hx.2.le) (sub_le_self _ hx.1.le) (sub_nonneg.mpr hb))
  · simp

private lemma beta_half_interval {d l r : ℝ} (hd : 3 ≤ d) (hl : 0 ≤ l) (hlr : l < r)
    (hr : r < 1) :
    (r-l)/2 * (1-r) ^ (d/2) ≤ (betaMeasure (1/2) ((d-1)/2)).real (Ioo l r) := by
  let b := (d-1)/2
  have hb : 1 ≤ b := by unfold b; linarith
  have hb' : 0 < b := by linarith
  have ha : (0 : ℝ) < 1/2 := by norm_num
  have := isProbabilityMeasureBeta ha hb'
  let C := (1/2) * (1-r) ^ (d/2)
  have hc : 0 ≤ C := mul_nonneg ha.le (Real.rpow_nonneg (sub_nonneg.mpr hr.le) _)
  have hp : ENNReal.ofReal C * volume (Ioo l r) ≤ betaMeasure (1/2) b (Ioo l r) := by
    rw [← setLIntegral_const, betaMeasure, withDensity_apply _ measurableSet_Ioo]
    refine setLIntegral_mono' measurableSet_Ioo fun x hx ↦ ?_
    have hx₀ := lt_of_le_of_lt hl hx.1
    have hx₁ := hx.2.trans hr
    rw [betaPDF_of_pos_lt_one hx₀ hx₁]
    apply ENNReal.ofReal_le_ofReal
    refine mul_le_mul ?_ ?_ (Real.rpow_nonneg (sub_nonneg.mpr hr.le) _) ?_
    · refine (one_div_le_one_div_of_le (beta_pos ha hb') (beta_half_le_two hb)).trans ?_
      exact le_mul_of_one_le_right (one_div_nonneg.mpr (beta_pos ha hb').le)
        (Real.one_le_rpow_of_pos_of_le_one_of_nonpos hx₀ hx₁.le (by norm_num))
    · exact (Real.rpow_le_rpow_of_exponent_ge (sub_pos.mpr hr)
        (sub_le_self _ (hl.trans hlr.le)) (by unfold b; linarith : b - 1 ≤ d / 2)).trans
        (Real.rpow_le_rpow (sub_nonneg.mpr hr.le)
          (sub_le_sub_left hx.2.le _) (sub_nonneg.mpr hb))
    · exact mul_nonneg (one_div_nonneg.mpr (beta_pos ha hb').le)
        (Real.rpow_nonneg hx₀.le _)
  have h := ENNReal.toReal_mono (measure_ne_top _ _) hp
  rw [ENNReal.toReal_mul, ENNReal.toReal_ofReal hc, Real.volume_Ioo,
    ENNReal.toReal_ofReal (sub_nonneg.mpr hlr.le)] at h
  change _ ≤ (betaMeasure (1/2) b (Ioo l r)).toReal
  refine le_trans (le_of_eq ?_) h
  unfold C
  ring

end Beta

variable {Ω E : Type*} [MeasurableSpace Ω] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  (μ : Measure Ω) [IsProbabilityMeasure μ] (U : Ω → E)
  (hU : Measurable U) (hunit : ∀ ω, ‖U ω‖ = 1) (hinv : RadialEvenMoment μ U)

include hU hunit hinv

/-- The squared coordinate is Beta distributed with parameters 1/2 and (d−1)/2. -/
theorem sphere_inner_sq_law (hd : 2 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ = 1) :
    μ.map (fun ω ↦ ⟪v, U ω⟫ ^ 2) =
      betaMeasure (1/2) (((Module.finrank ℝ E : ℝ)-1)/2) := by
  let d := (Module.finrank ℝ E : ℝ)
  let b := (d-1)/2
  have hd' : 2 ≤ d := by unfold d; exact_mod_cast hd
  have hb : 0 < b := by unfold b; linarith
  have ha : (0 : ℝ) < 1/2 := by norm_num
  have := isProbabilityMeasureBeta ha hb
  let ν := betaMeasure (1/2) b
  change _ = ν
  conv_rhs => rw [← Measure.map_id (μ := ν)]
  refine unit_moment_map_eq (by fun_prop) (ae_of_all μ fun ω ↦ ?_) measurable_id
    (beta_unit_ae _ _) ?_
  · rw [abs_pow]
    exact pow_le_one₀ (abs_nonneg _)
      (by simpa [hv, hunit] using abs_real_inner_le_norm v (U ω))
  intro n
  simp only [id_eq, ← pow_mul]
  induction n with
  | zero =>
    have hν : IsProbabilityMeasure ν := isProbabilityMeasureBeta ha hb
    simp only [Nat.mul_zero, pow_zero, integral_const, probReal_univ]
  | succ k ih =>
    have hm := sphere_moment_recurrence μ U hU hunit hinv hv k
    rw [ih] at hm
    have hn := beta_moment_step ha hb k
    apply mul_left_cancel₀ (show 2 * (k:ℝ) + d ≠ 0 by linarith [(Nat.cast_nonneg k : (0:ℝ) ≤ k)])
    rw [show 2 * (k:ℝ) + d = 2 * (k:ℝ) + (Module.finrank ℝ E : ℝ) by rfl, hm]
    change (2 * (k:ℝ) + 1) * (∫ x, x ^ k ∂betaMeasure (1/2) b) =
      (2 * (k:ℝ) + d) * (∫ x, x ^ (k+1) ∂betaMeasure (1/2) b)
    rw [show 2 * (k:ℝ) + d = 2 * (1/2 + k + b) by unfold b; ring, mul_assoc, hn]
    ring

/-- A uniform lower bound with the sharp exponential cost as the interval shrinks. -/
theorem sphere_interval_mass (hd : 3 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ = 1)
    {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) (hb : b < 1) :
    (b^2 - a^2)/2 * (1-b^2) ^ ((Module.finrank ℝ E : ℝ)/2) ≤
      μ.real {ω | a < |⟪v, U ω⟫| ∧ |⟪v, U ω⟫| < b} := by
  have hb' : 0 < b := ha.trans_lt hab
  have h := beta_half_interval (d := Module.finrank ℝ E)
    (by exact_mod_cast hd) (sq_nonneg a)
    (by nlinarith : a^2 < b^2) (by nlinarith : b^2 < 1)
  rw [← sphere_inner_sq_law μ U hU hunit hinv (by omega) hv, Measure.real,
    Measure.map_apply (by fun_prop) measurableSet_Ioo] at h
  refine h.trans (measureReal_mono (μ := μ) ?_)
  intro ω hω
  change a^2 < ⟪v, U ω⟫ ^ 2 ∧ ⟪v, U ω⟫ ^ 2 < b^2 at hω
  change a < |⟪v, U ω⟫| ∧ |⟪v, U ω⟫| < b
  rw [← sq_abs ⟪v, U ω⟫] at hω
  exact ⟨lt_of_pow_lt_pow_left₀ 2 (abs_nonneg _) hω.1,
    lt_of_pow_lt_pow_left₀ 2 hb'.le hω.2⟩

end SYK
