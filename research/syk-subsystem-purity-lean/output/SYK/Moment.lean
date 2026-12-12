module

public import SYK.MomentTilted
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring

/-!
# From tilted concentration to the purity tail

The scale, sample space and law may all vary along an arbitrary filter. A backward
Chernoff bound at a tilt where a lower half-line has mass at least `1/2` controls
a secant of the logarithmic moment. The proof uses finitely many fixed tilts for
each error tolerance, so it needs no uniformity in the tilt parameter. The final
upper bound is stated as an exponential inequality, including zero tail mass.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory ProbabilityTheory Real
open scoped Topology

namespace SYK

section SingleLaw

variable {Ω : Type*} [MeasurableSpace Ω]

/-- The normalized tilt by `D^(c*N)` for positive bounded purity `D`. -/
def purityTilt (μ : Measure Ω) (D : Ω → ℝ) (N c : ℝ) : Measure Ω :=
  μ.tilted (fun ω ↦ c * N * log (D ω))

/-- Exponential integrability of the log-purity at every real parameter. -/
lemma integrable_exp_mul_log_of_Icc {μ : Measure Ω} [IsFiniteMeasure μ]
    {D : Ω → ℝ} {K : ℝ} (hD : Measurable D) (h : ∀ ω, D ω ∈ Set.Icc 1 K)
    (a : ℝ) : Integrable (fun ω ↦ exp (a * log (D ω))) μ := by
  refine Integrable.of_bound ((measurable_const.mul hD.log).exp.aestronglyMeasurable)
    (exp (|a| * log K)) (ae_of_all μ fun ω ↦ ?_)
  rw [Real.norm_eq_abs, abs_of_pos (exp_pos _), exp_le_exp]
  exact mul_le_mul (le_abs_self _) (log_le_log (lt_of_lt_of_le zero_lt_one (h ω).1) (h ω).2)
    (log_nonneg (h ω).1) (abs_nonneg _)

lemma isProbabilityMeasure_purityTilt (μ : Measure Ω) [IsProbabilityMeasure μ]
    {D : Ω → ℝ} {K : ℝ} (hD : Measurable D) (h : ∀ ω, D ω ∈ Set.Icc 1 K)
    (N c : ℝ) : IsProbabilityMeasure (purityTilt μ D N c) :=
  isProbabilityMeasure_tilted (integrable_exp_mul_log_of_Icc hD h (c * N))

/-- One backward step for the logarithmic moment. -/
theorem cgf_step_of_purityTilt (μ : Measure Ω) [IsProbabilityMeasure μ]
    {D : Ω → ℝ} {K : ℝ} (hD : Measurable D) (h : ∀ ω, D ω ∈ Set.Icc 1 K)
    {N a b z : ℝ} (hN : 0 ≤ N) (hab : a ≤ b)
    (hhalf : (purityTilt μ D N b).real {ω | exp z < D ω} ≤ 1/2) :
    cgf (fun ω ↦ log (D ω)) μ (b * N) ≤
      cgf (fun ω ↦ log (D ω)) μ (a * N) + N * (b - a) * z + log 2 := by
  let X := fun ω ↦ log (D ω)
  let ν := purityTilt μ D N b
  let : IsProbabilityMeasure ν := isProbabilityMeasure_purityTilt μ hD h N b
  have hlo : 1/2 ≤ ν.real {ω | X ω ≤ z} := by
    have heq : {ω | X ω ≤ z} = {ω | exp z < D ω}ᶜ := by
      ext ω
      simp only [Set.mem_ofPred_eq, Set.mem_compl_iff, not_lt]
      exact log_le_iff_le_exp (lt_of_lt_of_le zero_lt_one (h ω).1)
    rw [heq, probReal_compl_eq_one_sub (measurableSet_lt measurable_const hD)]
    change ν.real {ω | exp z < D ω} ≤ 1/2 at hhalf
    linarith
  have H : 1/2 ≤ exp (-(a*N-b*N) * z + cgf X ν (a*N-b*N)) :=
    hlo.trans (measure_le_le_exp_cgf (X := X) z
      (sub_nonpos.mpr (mul_le_mul_of_nonneg_right hab hN))
      (integrable_exp_mul_log_of_Icc hD h _))
  have hI (s : ℝ) : Integrable (fun ω ↦ exp (s * X ω)) μ :=
    integrable_exp_mul_log_of_Icc hD h s
  have eq : cgf X ν (a*N-b*N) = cgf X μ (a*N) - cgf X μ (b*N) := by
    change cgf X (μ.tilted (b*N * X ·)) _ = _
    rw [TauCeti.cgf_tilted_mul (s := a*N-b*N) (hI (b*N)) (hI _),
      show b*N + (a*N - b*N) = a*N by ring]
  rw [eq, ← log_le_iff_le_exp (by norm_num : (0:ℝ) < 1/2), one_div, log_inv] at H
  change cgf X μ (b*N) ≤ cgf X μ (a*N) + _ + _
  linarith only [H]

/-- Chernoff's bound with a power threshold in the original variable. -/
theorem purity_tail_le_exp_cgf (μ : Measure Ω) [IsProbabilityMeasure μ]
    {D : Ω → ℝ} {K : ℝ} (hD : Measurable D) (h : ∀ ω, D ω ∈ Set.Icc 1 K)
    {b t : ℝ} (hb : 0 ≤ b) (ht : 0 < t) (m : ℕ) :
    μ.real {ω | t^m < D ω} ≤
      exp (-b * ((m:ℝ) * log t) + cgf (fun ω ↦ log (D ω)) μ b) := by
  refine le_trans (measureReal_mono ?_)
    (measure_ge_le_exp_cgf (X := fun ω ↦ log (D ω)) ((m:ℝ)*log t) hb
      (integrable_exp_mul_log_of_Icc hD h b))
  intro ω hω
  change (m:ℝ) * log t ≤ log (D ω)
  rw [← log_pow]
  exact log_le_log (pow_pos ht m) (le_of_lt hω)

end SingleLaw

namespace PurityMoment

/-- Chernoff parameter for the threshold `t^m`. -/
def tilt (t : ℝ) : ℝ := t / (2 * (2 - t))

/-- Primitive of the limiting slope, expressed in the threshold variable. -/
def envelope (m : ℕ) (t : ℝ) : ℝ :=
  tilt t * ((m:ℝ) * log t) + (m:ℝ) / 2 * log (2-t)

lemma tilt_pos {t : ℝ} (ht : 1 ≤ t) (ht' : t < 2) : 0 < tilt t :=
  div_pos (lt_of_lt_of_le zero_lt_one ht) (mul_pos zero_lt_two (sub_pos.mpr ht'))

lemma tilt_lt {s t : ℝ} (hst : s < t) (ht : t < 2) : tilt s < tilt t := by
  unfold tilt
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

lemma tilt_inverse {t : ℝ} (ht : 1 ≤ t) (ht' : t < 2) :
    max 1 (4 * tilt t / (1 + 2 * tilt t)) = t := by
  have he : 4 * tilt t / (1 + 2 * tilt t) = t := by
    have hp := tilt_pos ht ht'
    rw [div_eq_iff (by positivity)]
    unfold tilt
    have hh : 0 < 2 - t := sub_pos.mpr ht'
    field_simp
    ring
  rw [he, max_eq_right ht]

/-- The tangent at the left endpoint lies below the envelope. The two
`1 - x⁻¹ ≤ log x` bounds cancel exactly at the optimizing parameter. -/
lemma envelope_step (m : ℕ) {s t : ℝ} (hs : 1 ≤ s) (hst : s < t) (ht : t < 2) :
    envelope m s + (tilt t - tilt s) * ((m:ℝ) * log s) ≤ envelope m t := by
  have hs₀ : 0 < s := lt_of_lt_of_le zero_lt_one hs
  have ht₀ : 0 < t := hs₀.trans hst
  have hs₂ : 0 < 2-s := sub_pos.mpr (hst.trans ht)
  have ht₂ : 0 < 2-t := sub_pos.mpr ht
  have h₁ := one_sub_inv_le_log_of_pos (div_pos ht₀ hs₀)
  have h₂ := one_sub_inv_le_log_of_pos (div_pos ht₂ hs₂)
  rw [log_div ht₀.ne' hs₀.ne'] at h₁
  rw [log_div ht₂.ne' hs₂.ne'] at h₂
  have cancel : tilt t * (1 - (t/s)⁻¹) + (1 - ((2-t)/(2-s))⁻¹) / 2 = 0 := by
    unfold tilt
    rw [inv_div, inv_div]
    field_simp
    ring
  have aux : 0 ≤ tilt t * (log t - log s) + (log (2-t) - log (2-s))/2 := by
    rw [← cancel]
    exact add_le_add (mul_le_mul_of_nonneg_left h₁ (tilt_pos (hs.trans hst.le) ht).le)
      (div_le_div_of_nonneg_right h₂ zero_le_two)
  unfold envelope
  linarith only [mul_nonneg (Nat.cast_nonneg (α := ℝ) m) aux]

/-- Above 1 the logarithm has Lipschitz constant 1. -/
lemma log_step {s t : ℝ} (hs : 1 ≤ s) (hst : s < t) :
    log t - log s ≤ t - s := by
  have hs₀ : 0 < s := lt_of_lt_of_le zero_lt_one hs
  have ht₀ : 0 < t := hs₀.trans hst
  rw [← log_div ht₀.ne' hs₀.ne']
  refine (log_le_sub_one_of_pos (div_pos ht₀ hs₀)).trans ?_
  rw [sub_le_iff_le_add, div_le_iff₀ hs₀]
  nlinarith [mul_nonneg (sub_nonneg.mpr hst.le) (sub_nonneg.mpr hs)]

end PurityMoment

end SYK
