module

public import SYK.EmptyBandCore
public import SYK.GaussianTrace
public import SYK.QuarticTrace

/-! # Sharp mean-square bound for the normalized second moment -/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory
open scoped Classical

namespace SYK

/-- Exactly `2/M` for the mean-square deviation, where `M = (2n choose 4)`. -/
theorem evenMoment_second_l2 {n : ℕ} (hn : 8 < 2*n) :
    Integrable (fun J ↦ (evenMoment n 2 J - 1)^2) (couplingLaw n) ∧
      (∫ J, (evenMoment n 2 J - 1)^2 ∂couplingLaw n) = 2 / ((2*n).choose 4 : ℝ) := by
  let w : Quartet n → ℝ := fun _ ↦ ((2*n).choose 4 : ℝ)⁻¹
  have hM : ((2*n).choose 4 : ℝ) ≠ 0 :=
    (Nat.cast_pos.mpr (Nat.choose_pos (show 4 ≤ 2*n by omega))).ne'
  have he : (fun J ↦ (evenMoment n 2 J - 1)^2) =
      (fun J ↦ Gauss.diagQuad w J ^ 2) := by
    funext J
    rw [evenMoment, evenHamiltonian_second hn, Gauss.diagQuad]
    dsimp only [w]
    rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const,
      Finset.card_univ, card_quartet, nsmul_eq_mul, mul_one, mul_sub,
      inv_mul_cancel₀ hM, div_eq_mul_inv, mul_comm]
  rw [he]
  refine ⟨((Gauss.diagQuad_moments w).pow 2).integrable, ?_⟩
  change (∫ J, Gauss.diagQuad w J ^ 2 ∂Gauss.law (Quartet n)) = _
  rw [Gauss.integral_sq_diagQuad]
  dsimp only [w]
  rw [Finset.sum_const, Finset.card_univ, card_quartet, nsmul_eq_mul]
  field_simp

theorem evenMoment_second_bound {n : ℕ} (hn : 8 < 2*n) :
    MeanSquareBound (couplingLaw n) (evenMoment n 2) 1 (2 / ((2*n).choose 4 : ℝ)) :=
  ⟨(evenMoment_second_l2 hn).1, (evenMoment_second_l2 hn).2.le⟩

end SYK
