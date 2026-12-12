module

public import SYK.QuarticCrossing
public import SYK.QuarticWick
public import SYK.EmptyBandCore
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

/-!
# Fourth and sixth moments in the Atlas positive sector

The fourth moment has two noncrossing contractions and one crossing term.
The sixth moment uses a comparison with a sum of scalar Gaussians.
The original coupling normalization is kept in both computations.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory
open scoped Classical Matrix

namespace SYK

namespace Wick

variable {κ σ : Type*} [Fintype κ] [DecidableEq κ] [Fintype σ] [DecidableEq σ]

theorem trace_pow_integrable (A : κ → Matrix σ σ ℂ) (k : ℕ) :
    Integrable (fun x : κ → ℝ => (((∑ a, (x a : ℂ) • A a) ^ k).trace).re) (law κ) := by
  simp_rw [matrix_sum_pow, Matrix.trace_sum, Complex.re_sum, Matrix.trace_smul,
    smul_eq_mul, Complex.re_ofReal_mul]
  exact integrable_finsetSum _ fun f _ => (integrable_prod _ f).mul_const _

private def fourEquiv (κ : Type*) : (κ × κ × κ × κ) ≃ (Fin 4 → κ) where
  toFun t := ![t.1, t.2.1, t.2.2.1, t.2.2.2]
  invFun f := (f 0, f 1, f 2, f 3)
  left_inv := by rintro ⟨a,b,c,d⟩; rfl
  right_inv := by intro f; funext j; fin_cases j <;> rfl

private theorem fourEquiv_apply (a b c d : κ) :
    fourEquiv κ (a,b,c,d) = ![a,b,c,d] := rfl

private theorem prod_four (a b c d : κ) (x : κ → ℝ) :
    (∏ j : Fin 4, x (![a,b,c,d] j)) = x a * (x b * (x c * x d)) := by
  rw [Fin.prod_univ_succ, Fin.prod_univ_succ, Fin.prod_univ_succ, Fintype.prod_unique] <;> rfl

private theorem ordered_four (A : κ → Matrix σ σ ℂ) (a b c d : κ) :
    ordered A ![a,b,c,d] = A a * A b * A c * A d := by
  simp only [ordered, List.ofFn_succ, List.ofFn_zero, List.prod_cons,
    List.prod_nil, mul_one, mul_assoc] <;> rfl

private theorem switch_indicator (p q : Prop) [Decidable p] [Decidable q] (x : ℝ) :
    (if p then if q then 1 else 0 else 0) * x =
    (if q then if p then x else 0 else 0) := by
  by_cases hp : p <;> by_cases hq : q <;> simp [hp, hq]

private theorem retain_indicator (p q : Prop) [Decidable p] [Decidable q] (x : ℝ) :
    (if p then if q then 1 else 0 else 0) * x =
    (if p then if q then x else 0 else 0) := by
  by_cases hp : p <;> by_cases hq : q <;> simp [hp, hq]

private theorem four_weight (a b c d : κ) (x : ℝ) :
    (∫ y : κ → ℝ, y a * (y b * (y c * y d)) ∂law κ) * x =
      (if d = c then if b = a then x else 0 else 0) +
      (if d = b then if c = a then x else 0 else 0) +
      (if d = a then if c = b then x else 0 else 0) := by
  rw [integral_four, add_mul, add_mul,
    switch_indicator (b = a) (d = c), switch_indicator (c = a) (d = b),
    retain_indicator (d = a) (c = b)]

/-- A general fourth-order contraction for a noncommuting matrix-valued sum. -/
theorem trace_four_pairing (A : κ → Matrix σ σ ℂ) :
    (∫ x : κ → ℝ, (((∑ a, (x a : ℂ) • A a) ^ 4).trace).re ∂law κ) =
      ∑ a, ∑ b, ((A a * A a * A b * A b).trace.re +
        (A a * A b * A a * A b).trace.re + (A a * A b * A b * A a).trace.re) := by
  rw [trace_pow_integral, ← (fourEquiv κ).sum_comp]
  simp only [Fintype.sum_prod_type, fourEquiv_apply, prod_four, ordered_four, four_weight,
    Finset.sum_add_distrib, Fintype.sum_ite_eq', Finset.sum_ite_irrel, Finset.sum_const_zero]

end Wick

variable {n : ℕ}

/-- Keep the exact signed matrix ensemble in the positive sector.
No choice of eigenvectors is used in this identity. -/
theorem evenMoment_unscale (n p : ℕ) (J : Quartet n → ℝ) :
    evenMoment n (2 * p) J = (((2 * n).choose 4 : ℝ) ^ p)⁻¹ *
      (((∑ a : Quartet n, (J a : ℂ) • evenQuartic a) ^ (2 * p)).trace).re /
        Fintype.card (EvenSpin n) := by
  rw [evenMoment, evenHamiltonian_quartic, smul_pow, Matrix.trace_smul,
    Complex.smul_re, smul_eq_mul, pow_mul, inv_pow, Real.sq_sqrt (by positivity), inv_pow]

theorem evenMoment_integrable (n k : ℕ) : Integrable (evenMoment n k) (couplingLaw n) := by
  have h := Wick.trace_pow_integrable (evenQuartic (n := n)) k
  have h' := (h.const_mul ((Real.sqrt ((2*n).choose 4 : ℝ))⁻¹ ^ k)).div_const
    (Fintype.card (EvenSpin n) : ℝ)
  unfold couplingLaw
  refine h'.congr (Filter.Eventually.of_forall fun J => ?_)
  rw [evenMoment, evenHamiltonian_quartic, smul_pow, Matrix.trace_smul,
    Complex.smul_re, smul_eq_mul]

theorem integral_evenMoment_unscale (n p : ℕ) :
    (∫ J, evenMoment n (2 * p) J ∂couplingLaw n) =
      (((2 * n).choose 4 : ℝ) ^ p)⁻¹ *
      (∫ J : Quartet n → ℝ,
        (((∑ a, (J a : ℂ) • evenQuartic a) ^ (2 * p)).trace).re ∂Wick.law (Quartet n)) /
        Fintype.card (EvenSpin n) := by
  simp_rw [evenMoment_unscale]
  rw [integral_div, integral_const_mul] <;> rfl

private theorem unscaled_fourth (n : ℕ) :
    (∫ J : Quartet n → ℝ,
        (((∑ a, (J a : ℂ) • evenQuartic a) ^ 4).trace).re ∂Wick.law (Quartet n)) =
      (2 * ((2 * n).choose 4 : ℝ) ^ 2 + ∑ a : Quartet n, ∑ b, crossingSign a b) *
        Fintype.card (EvenSpin n) := by
  have hd (a b : Quartet n) :
      (evenQuartic a * evenQuartic a * evenQuartic b * evenQuartic b).trace.re =
        (Fintype.card (EvenSpin n) : ℝ) := by
    rw [evenQuartic_sq, one_mul, evenQuartic_sq, Matrix.trace_one, Complex.natCast_re]
  have he (a b : Quartet n) :
      (evenQuartic a * evenQuartic b * evenQuartic b * evenQuartic a).trace.re =
        (Fintype.card (EvenSpin n) : ℝ) := by
    rw [mul_assoc _ (evenQuartic b) (evenQuartic b), evenQuartic_sq, mul_one,
      evenQuartic_sq, Matrix.trace_one, Complex.natCast_re]
  rw [Wick.trace_four_pairing]
  simp only [hd, he, trace_evenQuartic_cross, Finset.sum_add_distrib, ← Finset.sum_mul,
    Finset.sum_const, nsmul_eq_mul, Finset.card_univ, card_quartet]
  ring

/-- Exact fourth trace moment including the contribution of every crossing. -/
theorem evenMoment_four_formula (hn : 8 < 2 * n) :
    (∫ J, evenMoment n 4 J ∂couplingLaw n) =
      2 + (∑ a : Quartet n, ∑ b, crossingSign a b) / ((2 * n).choose 4 : ℝ)^2 := by
  have hM : ((2 * n).choose 4 : ℝ) ≠ 0 :=
    (Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))).ne'
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  rw [integral_evenMoment_unscale n 2, unscaled_fourth]
  field_simp <;> ring

theorem evenMoment_four_bounds (hn : 8 < 2 * n) :
    3 - 32 / ((2 * n : ℕ) : ℝ) ≤ (∫ J, evenMoment n 4 J ∂couplingLaw n) ∧
      (∫ J, evenMoment n 4 J ∂couplingLaw n) ≤ 3 := by
  have hM : 0 < ((2 * n).choose 4 : ℝ) :=
    Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))
  have hM' := pow_pos hM 2
  have h₁ := sum_crossingSign_lower (show 0 < 2*n by omega)
  have h₂ := sum_crossingSign_upper n
  rw [evenMoment_four_formula hn]
  constructor
  · rw [← sub_le_iff_le_add', le_div_iff₀ hM']
    linarith only [h₁]
  · rw [← le_sub_iff_add_le', div_le_iff₀ hM']
    linarith only [h₂]

/-- A convenient finite threshold for the empty-band estimate. -/
theorem evenMoment_four_lower (hn : 64 ≤ 2 * n) :
    (5 : ℝ) / 2 ≤ ∫ J, evenMoment n 4 J ∂couplingLaw n := by
  refine le_trans ?_ (evenMoment_four_bounds (n := n) (by omega)).1
  have hn' : (64 : ℝ) ≤ ((2 * n : ℕ) : ℝ) := by exact_mod_cast hn
  have hh : (32 : ℝ) / ((2 * n : ℕ) : ℝ) ≤ 1 / 2 := by
    rw [div_le_iff₀ (by linarith only [hn'])]
    linarith only [hn']
  linarith only [hh]

/-- At most fifteen pairings after spectral normalization. -/
theorem evenMoment_six_upper (hn : 8 < 2 * n) :
    (∫ J, evenMoment n 6 J ∂couplingLaw n) ≤ 15 := by
  have hM : ((2 * n).choose 4 : ℝ) ≠ 0 :=
    (Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))).ne'
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  have hu (a : Quartet n) : (evenQuartic a)ᴴ * evenQuartic a = 1 := by
    rw [(evenQuartic_hermitian a).eq, evenQuartic_sq]
  have h := Wick.trace_pow_integral_le (evenQuartic (n := n)) hu 6
  rw [Wick.integral_sum_six, card_quartet] at h
  rw [integral_evenMoment_unscale n 3]
  refine (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left h (by positivity)) (Nat.cast_nonneg _)).trans ?_
  field_simp <;> exact le_rfl

end SYK
