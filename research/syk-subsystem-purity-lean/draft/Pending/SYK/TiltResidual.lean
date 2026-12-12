module

public import SYK.Tilt
public import Mathlib.Analysis.InnerProductSpace.Adjoint
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Projected and transformed residuals

The trace on the right-hand side is written as the sum of squared row
norms. This keeps the statement applicable also to a restriction of an
operator to the remaining orthogonal complement. On a fixed subspace
the second-moment bound is its dimension times the scalar bound.
-/

@[expose] public section
noncomputable section

open MeasureTheory InnerProductSpace
open scoped RealInnerProductSpace

namespace SYK

variable {Ω E F : Type*} [MeasurableSpace Ω]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    {μ : Measure Ω} {g : Ω → E} {C : ℝ}

namespace ColumnSecondMoment

theorem linear_image [CompleteSpace E] [CompleteSpace F] (h : ColumnSecondMoment μ g C)
    {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ F) (L : E →L[ℝ] F) :
    Integrable (fun ω => ‖L (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖L (g ω)‖ ^ 2 ∂μ) ≤
        C * ∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖ ^ 2 := by
  have hi (i : ι) := h (ContinuousLinearMap.adjoint L (b i))
  simp only [ContinuousLinearMap.adjoint_inner_left] at hi
  have hw (ω : Ω) : ‖L (g ω)‖ ^ 2 = ∑ i, ⟪b i,L (g ω)⟫ ^ 2 :=
    (b.sum_sq_inner_right _).symm
  simp_rw [hw]
  refine ⟨integrable_finsetSum _ fun i _ => (hi i).1, ?_⟩
  rw [integral_finsetSum _ (fun i _ => (hi i).1), Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => (hi i).2

/-- An ambient orthogonal projection costs only its rank, including rank zero. -/
theorem projection (h : ColumnSecondMoment μ g C)
    (P : Submodule ℝ E) [FiniteDimensional ℝ P] :
    Integrable (fun ω => ‖P.starProjection (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖P.starProjection (g ω)‖ ^ 2 ∂μ) ≤ (Module.finrank ℝ P : ℝ) * C := by
  let b := stdOrthonormalBasis ℝ P
  have hw (ω : Ω) : ‖P.starProjection (g ω)‖ ^ 2 =
      ∑ i, ⟪(b i : E),g ω⟫ ^ 2 := by
    calc
      _ = ‖P.orthogonalProjectionOnto (g ω)‖ ^ 2 := rfl
      _ = ∑ i, ⟪b i,P.orthogonalProjectionOnto (g ω)⟫ ^ 2 :=
        (b.sum_sq_inner_right _).symm
      _ = _ := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left]
  have hi (i) := h (b i : E)
  simp_rw [hw]
  refine ⟨integrable_finsetSum _ fun i _ => (hi i).1, ?_⟩
  rw [integral_finsetSum _ (fun i _ => (hi i).1)]
  calc
    _ ≤ ∑ _i : Fin (Module.finrank ℝ P), C :=
      Finset.sum_le_sum fun i _ => (hi i).2.trans_eq (by
        have hu : ‖(b i : E)‖ = 1 := b.orthonormal.norm_eq_one i
        rw [hu, one_pow, mul_one])
    _ = _ := by simp

/-- A real-probability consequence of the projected estimate. -/
theorem projection_tail [IsFiniteMeasure μ] (h : ColumnSecondMoment μ g C)
    (P : Submodule ℝ E) [FiniteDimensional ℝ P] {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖P.starProjection (g ω)‖} ≤ (Module.finrank ℝ P : ℝ) * C / η ^ 2 := by
  obtain ⟨hi, hu⟩ := h.projection P
  have hb := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ fun ω => sq_nonneg ‖P.starProjection (g ω)‖) hi (η ^ 2)
  have hs : {ω | η < ‖P.starProjection (g ω)‖} ⊆
      {ω | η^2 ≤ ‖P.starProjection (g ω)‖^2} :=
    fun _ hω => pow_le_pow_left₀ hη.le (le_of_lt hω) 2
  refine (measureReal_mono hs).trans ?_
  rw [le_div_iff₀ (by positivity : 0 < η^2), mul_comm]
  exact hb.trans hu

theorem linear_image_tail [IsFiniteMeasure μ] [CompleteSpace E] [CompleteSpace F]
    (h : ColumnSecondMoment μ g C) {ι : Type*} [Fintype ι]
    (b : OrthonormalBasis ι ℝ F) (L : E →L[ℝ] F) {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖L (g ω)‖} ≤
      C * (∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖ ^ 2) / η ^ 2 := by
  obtain ⟨hi, hu⟩ := h.linear_image b L
  have hb := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ fun ω => sq_nonneg ‖L (g ω)‖) hi (η ^ 2)
  have hs : {ω | η < ‖L (g ω)‖} ⊆ {ω | η ^ 2 ≤ ‖L (g ω)‖^2} :=
    fun _ hω => pow_le_pow_left₀ hη.le (le_of_lt hω) 2
  refine (measureReal_mono hs).trans ?_
  rw [le_div_iff₀ (by positivity : 0 < η^2), mul_comm]
  exact hb.trans hu

end ColumnSecondMoment
end SYK
