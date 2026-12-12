module

public import SYK.TraceVariance
public import SYK.QuarticCrossing

/-!
# Applying the fourth-trace variance identity to the actual SYK block
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory Matrix
open scoped Classical BigOperators

namespace SYK

variable {n : ℕ}

def scaledQuartic (a : Quartet n) : Matrix (EvenSpin n) (EvenSpin n) ℂ :=
  (Real.sqrt ((2*n).choose 4 : ℝ))⁻¹ • evenQuartic a

theorem lin_scaledQuartic (J : Quartet n → ℝ) :
    Gauss.lin scaledQuartic J = evenHamiltonian n J := by
  rw [Gauss.lin, evenHamiltonian_quartic, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rw [scaledQuartic, smul_comm]
  congr 1
  ext a b
  simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]

theorem quartic_eq_evenMoment (n : ℕ) :
    Gauss.quartic (scaledQuartic (n := n)) = evenMoment n 4 := by
  funext J
  rw [Gauss.quartic, lin_scaledQuartic]
  rfl

theorem sixth_eq_evenMoment (n : ℕ) :
    Gauss.sixth (scaledQuartic (n := n)) = evenMoment n 6 := by
  funext J
  rw [Gauss.sixth, lin_scaledQuartic]
  rfl

theorem scaledQuartic_product (a b : Quartet n) :
    scaledQuartic a * scaledQuartic b =
      ((2*n).choose 4 : ℝ)⁻¹ • (evenQuartic a * evenQuartic b) := by
  rw [scaledQuartic, scaledQuartic, Matrix.smul_mul, Matrix.mul_smul, smul_smul,
    ← pow_two, inv_pow, Real.sq_sqrt (by positivity)]

theorem scaledQuartic_trace (hn : 8 < 2*n) (a b : Quartet n) :
    Gauss.tr (scaledQuartic a * scaledQuartic b) =
      if a = b then ((2*n).choose 4 : ℝ)⁻¹ else 0 := by
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  rw [scaledQuartic_product, Gauss.tr_smul, Gauss.tr, evenQuartic_orthogonal hn]
  by_cases h : a = b
  · simp only [ite_eq_left h, Complex.natCast_re, div_self hd, mul_one]
  · simp only [ite_eq_right h, Complex.zero_re, zero_div, mul_zero]

theorem scaledQuartic_crossing (a b : Quartet n) :
    scaledQuartic a * scaledQuartic b * scaledQuartic a =
      (((2*n).choose 4 : ℝ)⁻¹ * crossingSign a b) • scaledQuartic b := by
  have heq : evenQuartic a * evenQuartic b * evenQuartic a =
      crossingSign a b • evenQuartic b := by
    unfold crossingSign
    split
    · next h ↦ rw [h, mul_assoc, evenQuartic_sq, mul_one, one_smul]
    · next h ↦
        rw [(evenQuartic_comm_or_neg a b).resolve_left h, neg_mul, mul_assoc,
          evenQuartic_sq, mul_one, neg_one_smul]
  rw [scaledQuartic_product, Matrix.smul_mul, scaledQuartic, scaledQuartic,
    Matrix.mul_smul, heq, smul_comm _ (crossingSign a b), smul_smul]

/-- A direct strengthened bound. The analytic input is the
sixth-moment estimate for the actual Gaussian law. -/
theorem evenMoment_four_l2_of_sixth (hn : 8 < 2*n)
    (h₆ : (∫ J, evenMoment n 6 J ∂couplingLaw n) ≤ 15) :
    MeanSquareBound (couplingLaw n) (evenMoment n 4)
      (∫ J, evenMoment n 4 J ∂couplingLaw n) (138 / ((2*n).choose 4 : ℝ)) := by
  let k := ((2*n).choose 4 : ℝ)⁻¹
  let s : Quartet n → Quartet n → ℝ := fun a b ↦ k * crossingSign a b
  have hM : 0 < ((2*n).choose 4 : ℝ) := Nat.cast_pos.mpr
    (Nat.choose_pos (by omega : 4 ≤ 2*n))
  have hk : 0 < k := inv_pos.mpr hM
  have hcard : (Fintype.card (Quartet n) : ℝ) * k = 1 := by
    rw [card_quartet]
    exact mul_inv_cancel₀ hM.ne'
  have hA (a : Quartet n) : (scaledQuartic a).IsHermitian :=
    (evenQuartic_hermitian a).smul (show IsSelfAdjoint
      (Real.sqrt ((2*n).choose 4 : ℝ))⁻¹ from rfl)
  have hs (a : Quartet n) : scaledQuartic a * scaledQuartic a = k • 1 := by
    rw [scaledQuartic_product, evenQuartic_sq]
  have hsign (a b : Quartet n) : |s a b| ≤ k := by
    unfold s crossingSign
    split <;> simp [abs_of_pos hk]
  have h₆' : (∫ x, Gauss.sixth scaledQuartic x ∂Gauss.law (Quartet n)) ≤ 15 := by
    rw [sixth_eq_evenMoment]
    exact h₆
  have h := Gauss.quartic_variance (A := scaledQuartic) (s := s) hk hcard hA
    (scaledQuartic_trace hn) hs scaledQuartic_crossing hsign h₆'
  rw [quartic_eq_evenMoment] at h
  rw [div_eq_mul_inv]
  exact h

end SYK
