module

public import SYK.SphereBeta
public import SYK.SphereHaar
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-!
# A finite-dimensional spherical cap bound

For a squared coordinate with Beta(1/2,b) distribution, substitute
`t = (1-q)*u + q` on the upper interval. Since `t ≥ u`, the singular factor
`t^(-1/2)` decreases. The remaining factor and the Jacobian contribute
exactly `(1-q)^b`. This retains the logarithmic rate at fixed thresholds.
-/

@[expose] public section

noncomputable section
open MeasureTheory ProbabilityTheory Set
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

private lemma beta_compress_density {b q u : ℝ} (hb : 0 < b) (hq : 0 ≤ q) (h₁ : q < 1)
    (hu : u ∈ Ioo (0 : ℝ) 1) :
    (1-q) * betaPDFReal (1/2) b ((1-q)*u + q) ≤
      (1-q)^b * betaPDFReal (1/2) b u := by
  have hc := sub_pos.mpr h₁
  have hu₁ := sub_pos.mpr hu.2
  have htu : u ≤ (1-q)*u + q := by nlinarith [mul_nonneg hq hu₁.le]
  have ht : 0 < (1-q)*u + q ∧ (1-q)*u + q < 1 :=
    ⟨hu.1.trans_le htu, by nlinarith [mul_pos hc hu₁]⟩
  have hneg : ((1-q)*u + q) ^ ((1:ℝ)/2 - 1) ≤ u ^ ((1:ℝ)/2 - 1) :=
    Real.rpow_le_rpow_of_nonpos hu.1 htu (by norm_num)
  rw [betaPDFReal, ite_eq_left ht, betaPDFReal, ite_eq_left (show 0 < u ∧ u < 1 from hu),
    show 1 - ((1-q)*u + q) = (1-q)*(1-u) by ring, Real.mul_rpow hc.le hu₁.le]
  have hs : (1-q) * (1-q)^(b-1) = (1-q)^b := by
    rw [Real.rpow_sub_one hc.ne', mul_div_cancel₀ _ hc.ne']
  calc
    _ = (1-q)^b * ((1 / beta (1/2) b) * ((1-q)*u + q)^((1:ℝ)/2 - 1) *
        (1-u)^(b-1)) := by rw [← hs]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hneg
        (one_div_nonneg.mpr (beta_pos (by norm_num) hb).le))
        (Real.rpow_nonneg hu₁.le _)) (Real.rpow_nonneg hc.le _)

/-- Upper mass of a spherical-coordinate beta law, with no dimensional prefactor. -/
theorem beta_half_upper_mass {b q : ℝ} (hb : 0 < b) (hq : 0 ≤ q) (h₁ : q < 1) :
    (betaMeasure (1/2) b).real (Ioc q 1) ≤ (1-q)^b := by
  let p := betaPDFReal (1/2) b
  have ha : (0 : ℝ) < 1/2 := by norm_num
  have hm : (∫ u, p u) = 1 := sphere_beta_integral_one ha hb
  have hi : Integrable p volume := integrable_of_integral_eq_one hm
  have hn : ∀ u, 0 ≤ p u := sphere_beta_density_nonneg ha hb
  have hchange : (∫ t in Ioc q 1, p t) =
      ∫ u in Ioo (0 : ℝ) 1, (1-q) * p ((1-q)*u + q) := by
    have h := intervalIntegral.smul_integral_comp_mul_add (a := 0) (b := 1) p (1-q) q
    rw [mul_zero, zero_add, mul_one, sub_add_cancel, smul_eq_mul,
      intervalIntegral.integral_of_le zero_le_one, intervalIntegral.integral_of_le h₁.le,
      integral_Ioc_eq_integral_Ioo (x := (0 : ℝ)), ← integral_const_mul] at h
    exact h.symm
  rw [beta_region_mass ha hb measurableSet_Ioc, hchange]
  have hc : 0 ≤ (1-q)^b := Real.rpow_nonneg (sub_nonneg.mpr h₁.le) _
  calc
    _ ≤ ∫ u in Ioo (0 : ℝ) 1, (1-q)^b * p u := by
      refine integral_mono_of_nonneg
        (ae_of_all _ fun u ↦ mul_nonneg (sub_nonneg.mpr h₁.le) (hn _))
        ((hi.restrict).const_mul _) (ae_restrict_of_forall_mem measurableSet_Ioo ?_)
      exact fun _ hu ↦ beta_compress_density hb hq h₁ hu
    _ = (1-q)^b * (∫ u in Ioo (0 : ℝ) 1, p u) := integral_const_mul _ _
    _ ≤ (1-q)^b * (∫ u, p u) := mul_le_mul_of_nonneg_left
      (integral_mono_measure Measure.restrict_le_self (ae_of_all _ hn) hi) hc
    _ = _ := by rw [hm, mul_one]

variable {Ω E : Type*} [MeasurableSpace Ω] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- Sharp-exponent estimate for an arbitrary coefficient vector in the unit ball. -/
theorem sphere_sq_tail (U : Ω → E) (hU : Measurable U)
    (hunit : ∀ ω, ‖U ω‖ = 1) (hinv : RadialEvenMoment μ U)
    (hd : 2 ≤ Module.finrank ℝ E) {v : E} (hv : ‖v‖ ≤ 1) {q : ℝ}
    (hq : 0 ≤ q) (h₁ : q < 1) :
    μ.real {ω | q < ⟪v, U ω⟫^2} ≤ (1-q)^(((Module.finrank ℝ E : ℝ)-1)/2) := by
  by_cases h0 : v = 0
  · have he : {ω | q < ⟪v, U ω⟫^2} = ∅ := by
      ext ω
      simp [h0, hq.not_gt]
    rw [he, measureReal_empty]
    exact Real.rpow_nonneg (sub_nonneg.mpr h₁.le) _
  let w := ‖v‖⁻¹ • v
  have hn := norm_ne_zero_iff.mpr h0
  have hw : ‖w‖ = 1 := by
    rw [show w = ‖v‖⁻¹ • v by rfl, norm_smul, Real.norm_eq_abs, abs_inv, abs_norm,
      inv_mul_cancel₀ hn]
  have eqv : ‖v‖ • w = v := smul_inv_smul₀ hn v
  have hd' : 2 ≤ (Module.finrank ℝ E : ℝ) := by exact_mod_cast hd
  have H := beta_half_upper_mass
    (b := ((Module.finrank ℝ E : ℝ)-1)/2) (by linarith) hq h₁
  rw [← sphere_inner_sq_law μ U hU hunit hinv hd hw, Measure.real,
    Measure.map_apply (by fun_prop) measurableSet_Ioc] at H
  refine le_trans (b := μ.real ((fun ω ↦ ⟪w, U ω⟫^2) ⁻¹' Ioc q 1)) ?_ H
  refine measureReal_mono ?_ (measure_ne_top _ _)
  intro ω hω
  change q < ⟪v, U ω⟫^2 at hω
  change q < ⟪w, U ω⟫^2 ∧ ⟪w, U ω⟫^2 ≤ 1
  constructor
  · refine hω.trans_le ?_
    conv_lhs => rw [← eqv, real_inner_smul_left, mul_pow]
    exact mul_le_of_le_one_left (sq_nonneg _) (pow_le_one₀ (norm_nonneg _) hv)
  · rw [← sq_abs]
    exact pow_le_one₀ (abs_nonneg _) (by simpa [hw, hunit] using abs_real_inner_le_norm w (U ω))

/-- Fresh last column under the original Haar law, with the precise spherical-cap cost. -/
theorem frame_sq_tail_of_last_linear {R : Ω → E ≃ₗᵢ[ℝ] E} (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) {K : Submodule ℝ E} {v : Kᗮ} (hv : ‖v‖ = 1)
    (hd : 2 ≤ Module.finrank ℝ Kᗮ)
    {f : (E → E) → ℝ} (hf : Measurable f) (hlin : LastLinear R v f)
    {q : ℝ} (hq : 0 ≤ q) (h₁ : q < 1) :
    μ.real {ω | q < f (fun z ↦ R ω z)^2} ≤
      (1-q)^(((Module.finrank ℝ Kᗮ : ℝ)-1)/2) := by
  let A : Set (E → E) := {L | q < f L ^ 2}
  have hA : MeasurableSet A := measurableSet_lt measurable_const (hf.pow_const 2)
  let T : (Kᗮ ≃ₗᵢ[ℝ] Kᗮ) → E ≃ₗᵢ[ℝ] E := fun g ↦ columnReflection v (g.symm v)
  have hT : ∀ z, Measurable fun g ↦ T g z :=
    measurable_columnReflection v (haar_measurable_direction v)
  let c := (1-q)^(((Module.finrank ℝ Kᗮ : ℝ)-1)/2)
  change μ.real {ω | (fun z ↦ R ω z) ∈ A} ≤ c
  rw [hr.independent_sections hR (orthogonalHaar Kᗮ) hT hA]
  refine le_trans (b := ∫ _ : Ω, c ∂μ) ?_ (by simp)
  refine integral_mono_of_nonneg (ae_of_all μ fun _ ↦ measureReal_nonneg)
    (integrable_const _) (ae_of_all μ fun ω ↦ ?_)
  obtain ⟨b, hb, he⟩ := hlin ω
  have heq : {g | (fun z ↦ R ω (T g z)) ∈ A} =
      {g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ | q < ⟪b, g.symm v⟫^2} := by
    ext g
    change q < f (fun z ↦ R ω (T g z))^2 ↔ q < ⟪b, g.symm v⟫^2
    rw [he (T g) (columnReflection_fixed v (g.symm v)) (g.symm v)
      (columnReflection_send (g.symm.norm_map v).symm)]
  change (orthogonalHaar Kᗮ).real {g | (fun z ↦ R ω (T g z)) ∈ A} ≤ c
  rw [heq]
  exact sphere_sq_tail (μ := orthogonalHaar Kᗮ) (fun g ↦ g.symm v)
    (haar_measurable_direction v) (fun g ↦ (g.symm.norm_map v).trans hv)
    (haar_radial v) hd hb hq h₁

/-- A sharpened last-column tail for a multilinear component of any degree.
The complement has positive dimension beyond the tested column. -/
theorem frame_sq_tail_of_component {R : Ω → E ≃ₗᵢ[ℝ] E}
    {ι : Type*} [DecidableEq ι] {X : ι → E} {s : Finset ι} {i : ι}
    (hr : RightFrame μ R) (hR : ∀ z, Measurable fun ω ↦ R ω z)
    (hX : Orthonormal ℝ X) (hi : i ∈ s) (hd : s.card < Module.finrank ℝ E)
    {G : (ι → E) → ℝ} (hG : Measurable G)
    (hsupp : ∀ a b, (∀ j ∈ s, a j = b j) → G a = G b)
    (hL : ∀ a, ∃ L : E →ₗ[ℝ] ℝ, ∀ y, G (Function.update a i y) = L y)
    (hbound : ∀ a, (∀ j, ‖a j‖ = 1) → Orthonormal ℝ (fun j : s ↦ a j) → |G a| ≤ 1)
    {q : ℝ} (hq : 0 ≤ q) (h₁ : q < 1) :
    μ.real {ω | q < G (fun j ↦ R ω (X j))^2} ≤
      (1-q)^(((Module.finrank ℝ E : ℝ) - s.card)/2) := by
  let K := columnSpan X (s.erase i)
  let v : Kᗮ := ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i s)⟩
  have hv : ‖v‖ = 1 := hX.1 i
  have hk : 2 ≤ Module.finrank ℝ Kᗮ := by
    have h := K.finrank_add_finrank_orthogonal
    rw [show Module.finrank ℝ K = _ from columnSpan_finrank hX (s.erase i),
      Finset.card_erase_of_mem hi] at h
    have hp := Finset.card_pos.mpr (show s.Nonempty from ⟨i, hi⟩)
    omega
  let f : (E → E) → ℝ := fun L ↦ G (fun j ↦ L (X j))
  have hf : Measurable f := hG.comp (Measurable.of_eval fun j ↦ measurable_pi_apply (X j))
  have hlin : LastLinear R v f := lastLinear_of_component R hX hi hsupp hL hbound
  have h := frame_sq_tail_of_last_linear hr hR hv hk hf hlin hq h₁
  rw [show (Module.finrank ℝ Kᗮ : ℝ) = _ from columnSpan_dim hX hi, add_sub_cancel_right] at h
  exact h

end SYK
