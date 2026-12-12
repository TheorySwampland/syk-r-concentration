module

public import SYK.SphereHaar
public import Mathlib.Analysis.Normed.Module.Normalize

/-!
# Stochastic comparison with a full-length spherical coordinate

Compare two observables of an independent random frame by resampling one
column. A unit Riesz vector on every section gives an exact dominating law.
The vectors and the aligning rotations need not be measurable functions of
the initial sample.
-/

@[expose] public section

noncomputable section

open MeasureTheory Submodule NormedSpace
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- Uniform spherical coordinates are stochastically increasing in the length
of the testing vector. No restriction on the threshold is needed. -/
theorem haar_coordinate_domination (v b c : E) (hb : ‖b‖ ≤ 1) (hc : ‖c‖ = 1) (r : ℝ) :
    (orthogonalHaar E).real {S | r < 1 + ⟪b, S.symm v⟫ ^ 2} ≤
      (orthogonalHaar E).real {S | r < 1 + ⟪c, S.symm v⟫ ^ 2} := by
  obtain ⟨T, hT⟩ : ∃ T : E ≃ₗᵢ[ℝ] E, b = ‖b‖ • T c := by
    by_cases hz : b = 0
    · exact ⟨1, by simp [hz]⟩
    · let T := (ℝ ∙ (c - normalize b))ᗮ.reflection
      have he : T c = normalize b := reflection_sub (hc.trans (norm_normalize hz).symm)
      exact ⟨T, by rw [he, norm_smul_normalize]⟩
  let A : Set (E ≃ₗᵢ[ℝ] E) := {S | r < 1 + ⟪c, S.symm v⟫ ^ 2}
  have hA : MeasurableSet A :=
    measurableSet_lt measurable_const
      (measurable_const.add (((haar_measurable_direction v).const_inner (𝕜 := ℝ) (c := c)).pow_const 2))
  refine le_trans (b := (orthogonalHaar E).real ((· * T) ⁻¹' A)) (measureReal_mono ?_)
    ((measurePreserving_mul_right (orthogonalHaar E) T).measureReal_preimage hA.nullMeasurableSet).le
  intro S hS
  change r < 1 + ⟪b, S.symm v⟫ ^ 2 at hS
  change r < 1 + ⟪c, T.symm (S.symm v)⟫ ^ 2
  rw [← T.inner_map_eq_flip]
  apply hS.trans_le
  apply add_le_add_right
  conv_lhs => rw [hT, real_inner_smul_left, mul_pow]
  exact mul_le_of_le_one_left (sq_nonneg _) (pow_le_one₀ (norm_nonneg b) hb)

/-- A sample-specific contraction of a fresh column is dominated by the
same column tested against any unit vector determined by the fixed columns. -/
theorem haar_last_linear_domination {K : Submodule ℝ E} {v : Kᗮ} (_hv : ‖v‖ = 1)
    {f g : (E → E) → ℝ} (hf : Measurable f) (hg : Measurable g)
    (hlin : LastLinear (fun R : E ≃ₗᵢ[ℝ] E => R) v f)
    (hunit : ∀ R : E ≃ₗᵢ[ℝ] E, ∃ c : Kᗮ, ‖c‖ = 1 ∧
      ∀ T : E ≃ₗᵢ[ℝ] E, (∀ z ∈ K, T z = z) → ∀ y : Kᗮ, T v = (y : E) →
        g (fun z => R (T z)) = ⟪c, y⟫)
    (r : ℝ) :
    (orthogonalHaar E).real {R | r < 1 + f (fun z => R z) ^ 2} ≤
      (orthogonalHaar E).real {R | r < 1 + g (fun z => R z) ^ 2} := by
  let μ := orthogonalHaar E
  let ν := orthogonalHaar Kᗮ
  let T : (Kᗮ ≃ₗᵢ[ℝ] Kᗮ) → E ≃ₗᵢ[ℝ] E := fun S => columnReflection v (S.symm v)
  have hT : ∀ z, Measurable fun S => T S z :=
    measurable_columnReflection v (haar_measurable_direction v)
  let A := {L : E → E | r < 1 + f L ^ 2}
  let B := {L : E → E | r < 1 + g L ^ 2}
  have hA : MeasurableSet A := measurableSet_lt measurable_const
    (measurable_const.add (hf.pow_const 2))
  have hB : MeasurableSet B := measurableSet_lt measurable_const
    (measurable_const.add (hg.pow_const 2))
  have hL := measurable_frame_prod (R := fun R : E ≃ₗᵢ[ℝ] E => R) (T := T) haar_measurable_apply hT
  have hm : Measurable fun R : E ≃ₗᵢ[ℝ] E =>
      ν.real {S | (fun z => R (T S z)) ∈ B} :=
    (measurable_measure_prodMk_left (ν := ν) (hL hB)).ennreal_toReal
  have hi : Integrable (fun R : E ≃ₗᵢ[ℝ] E =>
      ν.real {S | (fun z => R (T S z)) ∈ B}) μ := by
    apply Integrable.of_bound hm.aestronglyMeasurable 1
    filter_upwards with R
    rw [Real.norm_of_nonneg measureReal_nonneg]
    exact measureReal_le_one
  change μ.real {R | (fun z => R z) ∈ A} ≤ μ.real {R | (fun z => R z) ∈ B}
  rw [(haar_rightFrame E).independent_sections haar_measurable_apply ν hT hA,
    (haar_rightFrame E).independent_sections haar_measurable_apply ν hT hB]
  refine integral_mono_of_nonneg (ae_of_all _ fun _ => measureReal_nonneg) hi ?_
  filter_upwards with R
  obtain ⟨b, hb, hb'⟩ := hlin R
  obtain ⟨c, hc, hc'⟩ := hunit R
  have hfix (S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ) := columnReflection_fixed v (S.symm v)
  have hsend (S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ) : T S v = ↑(S.symm v) :=
    columnReflection_send ((S.symm.norm_map v).symm)
  have ea : {S | (fun z => R (T S z)) ∈ A} = {S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ | r < 1 + ⟪b, S.symm v⟫ ^ 2} := by
    ext S
    change r < 1 + f (fun z => R (T S z)) ^ 2 ↔ r < 1 + ⟪b, S.symm v⟫ ^ 2
    rw [hb' (T S) (hfix S) (S.symm v) (hsend S)]
  have eb : {S | (fun z => R (T S z)) ∈ B} = {S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ | r < 1 + ⟪c, S.symm v⟫ ^ 2} := by
    ext S
    change r < 1 + g (fun z => R (T S z)) ^ 2 ↔ r < 1 + ⟪c, S.symm v⟫ ^ 2
    rw [hc' (T S) (hfix S) (S.symm v) (hsend S)]
  rw [ea, eb]
  exact haar_coordinate_domination v b c hb hc r

end SYK
