module

public import SYK.MomentScale
public import Mathlib.Analysis.InnerProductSpace.Basic

/-!
# Potential gain from a two-outcome measurement

Test the disturbance of the vector of quadratic means just in the old mean
direction. This avoids an entrywise sum, which would lose a factor growing
with the ambient dimension.
-/

@[expose] public section

noncomputable section

open Filter Real
open scoped Topology InnerProductSpace

namespace SYK

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- Weighted variance contributed by one child in a unit test direction. -/
lemma projection_sq_div_le {p : ℝ} (hp : 0 < p) (x y b : H) (hb : ‖b‖ ≤ 1) :
    (p * (⟪b, y⟫_ℝ - ⟪b, x⟫_ℝ))^2 / p ≤ p * ‖x-y‖^2 := by
  have hh : ⟪b, y-x⟫_ℝ^2 ≤ ‖y-x‖^2 := by
    rw [sq_le_sq, abs_of_nonneg (norm_nonneg _)]
    exact (abs_real_inner_le_norm _ _).trans
      ((mul_le_mul_of_nonneg_right hb (norm_nonneg _)).trans_eq (one_mul _))
  rw [← inner_sub_right, div_le_iff₀ hp, mul_pow, norm_sub_rev x y]
  linarith only [mul_le_mul_of_nonneg_left hh (sq_nonneg p)]

/-- The exact conditional gain term of angular.md, including the denominator
`1-μ²`. A disturbance of size `ε` in the old mean direction costs at most `2ε`.
The directional identities have been multiplied by the branch probabilities. -/
theorem measurement_mean_gain (x y z b : H) {p V ε : ℝ} (hb : ‖b‖ ≤ 1)
    (hp : 0 < p) (hp' : p < 1) (hμ : p = (1 + ⟪b, x⟫_ℝ)/2)
    (hy : p * (⟪b, y⟫_ℝ - ⟪b, x⟫_ℝ) = V / 2)
    (hz : (1-p) * (⟪b, z⟫_ℝ - ⟪b, x⟫_ℝ) = -V / 2)
    (herr : ⟪x, x⟫_ℝ - (p * ⟪x, y⟫_ℝ + (1-p) * ⟪x, z⟫_ℝ) ≤ ε) :
    ‖x‖^2 + V^2 / (1 - ⟪b, x⟫_ℝ^2) ≤ p * ‖y‖^2 + (1-p) * ‖z‖^2 + 2 * ε := by
  have hq := sub_pos.mpr hp'
  have a := projection_sq_div_le hp x y b hb
  have c := projection_sq_div_le hq x z b hb
  rw [hy, norm_sub_sq_real] at a
  rw [hz, norm_sub_sq_real] at c
  rw [real_inner_self_eq_norm_sq] at herr
  have hden : 1 - ⟪b, x⟫_ℝ^2 = 4 * p * (1-p) := by rw [hμ]; ring
  have hgain : V^2 / (1 - ⟪b, x⟫_ℝ^2) = (V/2)^2/p + (-V/2)^2/(1-p) := by
    rw [hden]
    field_simp
    ring
  rw [hgain]
  linarith only [a, c, herr]

/-- Sufficient one-step hypotheses for a gain of `δ²/2`. -/
theorem measurement_gain_half (x y z b : H) {p V ε δ : ℝ}
    (hx : ‖x‖^2 ≤ 1/2) (hb : ‖b‖ ≤ 1)
    (hp : 0 < p) (hp' : p < 1) (hμ : p = (1 + ⟪b, x⟫_ℝ)/2)
    (hy : p * (⟪b, y⟫_ℝ - ⟪b, x⟫_ℝ) = V / 2)
    (hz : (1-p) * (⟪b, z⟫_ℝ - ⟪b, x⟫_ℝ) = -V / 2)
    (herr : ∀ u : H, ‖u‖ ≤ 1 →
      |⟪u, x⟫_ℝ - (p * ⟪u, y⟫_ℝ + (1-p) * ⟪u, z⟫_ℝ)| ≤ ε)
    (hδ : 0 ≤ δ) (hV : δ ≤ V) (hsmall : 2*ε ≤ δ^2/2) :
    ‖x‖^2 + δ^2/2 ≤ p * ‖y‖^2 + (1-p) * ‖z‖^2 := by
  have hx1 : ‖x‖ ≤ 1 := by nlinarith only [hx]
  have h := measurement_mean_gain x y z b hb hp hp' hμ hy hz
    ((le_abs_self _).trans (herr x hx1))
  have hden : 0 < 1 - ⟪b, x⟫_ℝ^2 := by
    rw [show 1 - ⟪b, x⟫_ℝ^2 = 4 * p * (1-p) by rw [hμ]; ring]
    exact mul_pos (mul_pos (by norm_num) hp) (sub_pos.mpr hp')
  have hl : V^2 ≤ V^2 / (1 - ⟪b, x⟫_ℝ^2) := by
    rw [le_div_iff₀ hden]
    exact (mul_le_mul_of_nonneg_left (sub_le_self 1 (sq_nonneg _)) (sq_nonneg V)).trans_eq
      (mul_one _)
  linarith only [h, hl, hsmall, pow_le_pow_left₀ hδ hV 2]

/-- Data extracted from the measurement of a quadratic observable. This is a
condition on a single bad state, not a recursive choice of a witness tree. -/
def MeasurementStep {X Ω κ : Type*} (x : X) (M : X → H)
    (F : X → Ω → κ → ℝ) (δ ε ξ : ℝ) : Prop :=
  ∃ (y z : X) (b : H) (p V : ℝ),
    ‖b‖ ≤ 1 ∧ 0 < p ∧ p < 1 ∧ p = (1 + ⟪b, M x⟫_ℝ)/2 ∧ δ ≤ V ∧
    p * (⟪b, M y⟫_ℝ - ⟪b, M x⟫_ℝ) = V / 2 ∧
    (1-p) * (⟪b, M z⟫_ℝ - ⟪b, M x⟫_ℝ) = -V / 2 ∧
    (∀ u : H, ‖u‖ ≤ 1 →
      |⟪u, M x⟫_ℝ - (p * ⟪u, M y⟫_ℝ + (1-p) * ⟪u, M z⟫_ℝ)| ≤ ε) ∧
    ∀ ω j, |F x ω j - (p * F y ω j + (1-p) * F z ω j)| ≤ ξ

/-- From a simultaneous disturbance estimate on quadratic means and fixed-degree
coefficients to the single-step assumptions of the purity-cover theorem. -/
theorem puritySplit_of_measurement {X Ω κ : Type*} [Fintype κ]
    (D : X → Ω → ℝ) (Good : X → Prop) (M : X → H) (F : X → Ω → κ → ℝ)
    {δ ε ξ : ℝ} {m : ℕ}
    (hD : ∀ x ω, D x ω = ∑ j, F x ω j ^ 2)
    (hbound : ∀ x ω, D x ω ≤ (2:ℝ)^m) (hF : ∀ x ω j, |F x ω j| ≤ 1)
    (hM : ∀ x, ‖M x‖^2 ≤ 1/2) (hδ : 0 ≤ δ) (hξ : 0 ≤ ξ)
    (hsmall : 2*ε ≤ δ^2/2) (hstep : ∀ x, ¬ Good x → MeasurementStep x M F δ ε ξ) :
    PuritySplit D Good (fun x ↦ ‖M x‖^2) ((2:ℝ)^m) (1/2) (δ^2/2)
      (2 * (Fintype.card κ:ℝ) * ξ) := by
  refine ⟨by positivity, by positivity, by positivity,
    fun x ↦ ⟨sq_nonneg _, hM x⟩, hbound, ?_⟩
  intro x hx
  obtain ⟨y,z,b,p,V,hb,hp,hp',hμ,hV,hy,hz,herr,hcoeff⟩ := hstep x hx
  refine ⟨p,y,z,hp.le,hp'.le,
    measurement_gain_half _ _ _ _ (hM x) hb hp hp' hμ hy hz herr hδ hV hsmall, ?_⟩
  intro ω
  rw [hD x, hD y, hD z]
  exact purity_split_of_coefficients (F x ω) (F y ω) (F z ω) hp.le hp'.le
    (hF x ω) (hcoeff ω)

end SYK
