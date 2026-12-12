module

public import SYK.TiltPurity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# One-column estimates under the actual tilted Haar frame law

Each bound applies to an arbitrary mixed state. The basis may be a
deterministic member of a finite net. The frozen operators need only be
constant within the section, with the varying column omitted. The proof
does not posit a common conditional independence of the residuals.
-/

@[expose] public section
noncomputable section

open MeasureTheory InnerProductSpace ResearchAtlas.Foundation.SYK
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

theorem ColumnSecondMoment.isometry {Ω E F : Type*} [MeasurableSpace Ω]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {μ : Measure Ω} {g : Ω → E} {C : ℝ}
    (h : ColumnSecondMoment μ g C) (hC : 0 ≤ C) (T : E →ₗᵢ[ℝ] F) :
    ColumnSecondMoment μ (fun ω => T (g ω)) C := by
  intro v
  let L := (toDual ℝ F v).comp T.toContinuousLinearMap
  have hL : ‖L‖ ≤ ‖v‖ := by
    refine ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _) fun x => ?_
    change ‖⟪v,T x⟫‖ ≤ _
    rw [Real.norm_eq_abs]
    exact (abs_real_inner_le_norm _ _).trans_eq (by rw [T.norm_map])
  simpa only [L, ContinuousLinearMap.comp_apply, toDual_apply_apply] using h.real_test hC L hL

namespace Tilt

variable {m n : ℕ} {X : Fin (2*m) → V n} {i : Fin (2*m)}
    {R : Frame n} {ρ : Density n} {c δ : ℝ}

/-- The ambient residual in the manuscript. -/
def colResidual (ρ : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ)
    (i : Fin (2*m)) := v i - colPred ρ v k i

lemma measurable_colResidual (ρ : Density n) (k : ℝ) (i : Fin (2*m)) :
    Measurable fun v : Fin (2*m) → V n => colResidual ρ.val v k i :=
  (measurable_pi_apply i).sub (measurable_colPred _ i ρ.property.1 ρ.property.2 k)

lemma Fibre.residual_eq (B : Fibre X i ρ R) (x : (frozen X i)ᗮ) (k : ℝ) :
    colResidual ρ.val (insertColumn X i R x) k i = R (B.Q.residual k x) := by
  rw [colResidual, B.pred_eq, insertColumn, Function.update_self, Form.residual,
    Submodule.coe_sub, map_sub]

private lemma size_pos (hm : 1 ≤ m) (hmn : m ≤ n) : 0 < 2 * (n : ℝ) :=
  mul_pos zero_lt_two (Nat.cast_pos.mpr (hm.trans hmn))

private lemma dimension_le (hX : Orthonormal ℝ X) (i : Fin (2*m)) :
    (Module.finrank ℝ (frozen X i)ᗮ : ℝ) ≤ 2*n+1 := by
  rw [frozen_dim X i hX]
  linarith [Nat.cast_nonneg (α := ℝ) m]

/-- Each frozen frame has a residual with uniformly small second moments
in the full ambient `V n`. This is the input for adaptive, bounded-rank tests. -/
theorem Fibre.residual_moment (B : Fibre X i ρ R) (hm : 1 ≤ m)
    (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) :
    ColumnSecondMoment (B.law hX c) (fun g =>
      colResidual ρ.val (insertColumn X i R (draw X i hX g)) (2*c) i) (columnCost m n c) := by
  have h := B.Q.residual_secondMoment (μ := orthogonalHaar (frozen X i)ᗮ)
    (U := draw X i hX) (haar_measurable_direction (fresh X i hX))
    (draw_unit X i hX) (haar_direction_map (fresh X i hX)) B.Apos
    (show 0 ≤ 2*c by positivity) (show 2*(c*(2*(n:ℝ))) = 2*c*(2*n) by ring)
    (size_pos hm hmn) (dimension_le hX i)
  rw [cost_frozen X i hX c] at h
  simp_rw [B.residual_eq]
  exact h.isometry (columnCost_nonneg hc)
    (R.toLinearIsometry.comp (frozen X i)ᗮ.subtypeₗᵢ)

/-- Finite-`n` version of (15) on the entire Haar frame, at one arbitrary
column index, with original purity tilt exponent `2cn`. -/
theorem colPred_cutoff_tail (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) (hδ : 0 < δ) :
    (frameTilt X ρ c).real
      {R | cutoff (2*c) + δ + δ^2 < ‖colPred ρ.val (R ∘ X) (2*c) i‖^2} ≤
      (2:ℝ) ^ (2*m-2) * columnCost m n c / (δ^2 / (1+2*c))^2 := by
  let S : Set (Fin (2*m) → V n) :=
    {v | cutoff (2*c) + δ + δ^2 < ‖colPred ρ.val v (2*c) i‖^2}
  have hs : MeasurableSet S := measurableSet_lt measurable_const
    ((measurable_colPred _ i ρ.property.1 ρ.property.2 (2*c)).norm.pow_const 2)
  refine tilted_column_event X i ρ hm hmn hX c hs ?_
  intro R B
  have h := B.Q.predictor_tail (μ := orthogonalHaar (frozen X i)ᗮ)
    (U := draw X i hX) (haar_measurable_direction (fresh X i hX))
    (draw_unit X i hX) (haar_direction_map (fresh X i hX)) B.Apos
    (show 0 ≤ 2*c by positivity) (show 2*(c*(2*(n:ℝ))) = 2*c*(2*n) by ring)
    (size_pos hm hmn) (dimension_le hX i) B.P B.image hδ
  rw [cost_frozen X i hX c] at h
  have hrank : (Module.finrank ℝ B.P : ℝ) ≤ (2:ℝ) ^ (2*m-2) := by exact_mod_cast B.rank
  simp only [S, Set.mem_ofPred_eq, B.pred_eq, R.norm_map, Submodule.norm_coe]
  exact h.trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_right hrank (columnCost_nonneg hc)) (sq_nonneg _))

/-- The section estimate (16) for a matrix-valued function of the
unchanged columns. The squared Frobenius norm can be supplied as the
sum of squared row norms in any orthonormal basis. -/
theorem column_operator_tail
    (X : Fin (2*m) → V n) (i : Fin (2*m)) (ρ : Density n)
    (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X) (hc : 0 ≤ c) (hδ : 0 < δ)
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ F)
    (L : (Fin (2*m) → V n) → V n →L[ℝ] F)
    (hL : MeasurableSet {v | δ < ‖L v (colResidual ρ.val v (2*c) i)‖})
    (hfixed : ∀ v x, L (Function.update v i x) = L v)
    {B₂ : ℝ} (hHS : ∀ v, Orthonormal ℝ v →
      ∑ j, ‖ContinuousLinearMap.adjoint (L v) (b j)‖^2 ≤ B₂) :
    (frameTilt X ρ c).real
      {R | δ < ‖L (R ∘ X) (colResidual ρ.val (R ∘ X) (2*c) i)‖} ≤
      columnCost m n c * B₂ / δ^2 := by
  refine tilted_column_event X i ρ hm hmn hX c hL ?_
  intro R B
  have hν := B.probability hX c
  have ht := (B.residual_moment hm hmn hX hc).linear_image_tail b (L (R ∘ X)) hδ
  have he (x : (frozen X i)ᗮ) : L (insertColumn X i R x) = L (R ∘ X) :=
    hfixed _ _
  simp only [Set.mem_ofPred_eq, he]
  exact ht.trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left (hHS _ (hX.comp_linearIsometryEquiv R))
      (columnCost_nonneg hc)) (sq_nonneg _))

end Tilt
end SYK
