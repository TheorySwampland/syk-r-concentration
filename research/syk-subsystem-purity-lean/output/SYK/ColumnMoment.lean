module

public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith

/-!
# Second moments of real and complex tests on a random column
-/

@[expose] public section

noncomputable section

namespace SYK

open MeasureTheory InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {Ω : Type*} [MeasurableSpace Ω]

/-- A bound on the uncentered residual second moment in every deterministic
direction. The residual distribution need not be rotation invariant. -/
def ColumnSecondMoment (μ : Measure Ω) (g : Ω → E) (κ : ℝ) : Prop :=
  ∀ a : E, Integrable (fun ω => (inner ℝ a (g ω)) ^ 2) μ ∧
    ∫ ω, (inner ℝ a (g ω)) ^ 2 ∂μ ≤ κ * ‖a‖ ^ 2

variable [CompleteSpace E]

theorem ColumnSecondMoment.real_test {μ : Measure Ω} {g : Ω → E}
    {κ M : ℝ} (h : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ)
    (L : E →L[ℝ] ℝ) (hL : ‖L‖ ≤ M) :
    Integrable (fun ω => L (g ω) ^ 2) μ ∧ ∫ ω, L (g ω) ^ 2 ∂μ ≤ κ * M ^ 2 := by
  have ha := h ((toDual ℝ E).symm L)
  simp only [toDual_symm_apply, LinearIsometryEquiv.norm_map] at ha
  exact ⟨ha.1, ha.2.trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (norm_nonneg _) hL 2) hκ)⟩

theorem ColumnSecondMoment.complex_test {μ : Measure Ω} {g : Ω → E}
    {κ M : ℝ} (h : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ)
    (L : E →L[ℝ] ℂ) (hL : ‖L‖ ≤ M) :
    Integrable (fun ω => ‖L (g ω)‖ ^ 2) μ ∧
      ∫ ω, ‖L (g ω)‖ ^ 2 ∂μ ≤ 2 * κ * M ^ 2 := by
  have hM := (norm_nonneg L).trans hL
  have hr := h.real_test hκ (M := M) (Complex.reCLM.comp L)
    (ContinuousLinearMap.opNorm_le_bound _ hM fun x =>
      (Complex.abs_re_le_norm _).trans (L.le_of_opNorm_le hL x))
  have hi := h.real_test hκ (M := M) (Complex.imCLM.comp L)
    (ContinuousLinearMap.opNorm_le_bound _ hM fun x =>
      (Complex.abs_im_le_norm _).trans (L.le_of_opNorm_le hL x))
  simp only [ContinuousLinearMap.comp_apply, Complex.reCLM_apply, Complex.imCLM_apply] at hr hi
  have he (x : E) : ‖L x‖ ^ 2 = (L x).re ^ 2 + (L x).im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply, sq, sq]
  simp_rw [he]
  refine ⟨hr.1.add hi.1, ?_⟩
  rw [integral_add hr.1 hi.1]
  linarith [hr.2, hi.2]

end SYK
