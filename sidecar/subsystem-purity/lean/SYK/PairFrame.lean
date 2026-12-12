module

public import SYK.SphereFrame
public import SYK.Haar
public import SYK.SphereBeta
public import Mathlib.Analysis.Normed.Module.Normalize
public import Mathlib.MeasureTheory.Measure.Real

/-!
# Lower bounds from one fresh column of a Haar frame

The bound for the first column of a pair imposes finitely many small-coordinate
conditions. For its partner, a cap in a projected direction has the required
exponential mass. Both tests use independent right multiplication and retain
all the original conditions on the frozen columns.
-/

@[expose] public section

noncomputable section

open MeasureTheory Submodule NormedSpace
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Pair

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

private lemma right_frame :
    RightFrame (orthogonalHaar E) (fun R ↦ R) := haar_rightFrame_map

private lemma radial (v : E) :
    RadialEvenMoment (orthogonalHaar E) (fun S ↦ S.symm v) :=
  right_frame.radial haar_measurable_apply v

/-- Real probability of a cylinder event written in terms of point evaluations. -/
def mass (P : Set (E → E)) : ℝ :=
  (orthogonalHaar E).real {R | (fun z ↦ R z) ∈ P}

/-- Apply a uniform lower bound on resampled sections. The test direction on
each section may be chosen independently of all other sections. -/
theorem gain {K : Submodule ℝ E} (v : Kᗮ)
    {P Q : Set (E → E)} (hP : MeasurableSet P) (hQ : MeasurableSet Q) {c : ℝ}
    (h : ∀ R : E ≃ₗᵢ[ℝ] E, (fun z ↦ R z) ∈ P →
      c ≤ (orthogonalHaar Kᗮ).real
        {S | (fun z ↦ R (columnReflection v (S.symm v) z)) ∈ Q}) :
    c * mass P ≤ mass Q := by
  let T : (Kᗮ ≃ₗᵢ[ℝ] Kᗮ) → E ≃ₗᵢ[ℝ] E := fun S ↦ columnReflection v (S.symm v)
  have ht : ∀ z, Measurable fun S ↦ T S z := measurable_columnReflection v
    (measurable_frame_symm_apply (R := fun S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ ↦ S) haar_measurable_apply v)
  let L : (E ≃ₗᵢ[ℝ] E) × (Kᗮ ≃ₗᵢ[ℝ] Kᗮ) → E → E :=
    fun p z ↦ p.1 (T p.2 z)
  have hL : Measurable L :=
    measurable_frame_prod (R := fun R : E ≃ₗᵢ[ℝ] E ↦ R) haar_measurable_apply ht
  let f := fun R : E ≃ₗᵢ[ℝ] E ↦
    (orthogonalHaar Kᗮ).real {S | (fun z ↦ R (T S z)) ∈ Q}
  have hm : Measurable f :=
    (measurable_measure_prodMk_left (ν := orthogonalHaar Kᗮ) (hL hQ)).ennreal_toReal
  have hi : Integrable f (orthogonalHaar E) :=
    Integrable.of_bound hm.aestronglyMeasurable 1 <| ae_of_all _ fun R ↦ by
      rw [Real.norm_of_nonneg (show 0 ≤ f R from measureReal_nonneg)]
      exact measureReal_le_one
  let A : Set (E ≃ₗᵢ[ℝ] E) := {R | (fun z ↦ R z) ∈ P}
  have hA : MeasurableSet A :=
    (show Measurable fun R : E ≃ₗᵢ[ℝ] E ↦ fun z ↦ R z from
      Measurable.of_eval fun z ↦ haar_measurable_apply z) hP
  have hbound : ∀ R, A.indicator (fun _ ↦ c) R ≤ f R := by
    intro R
    by_cases hr : R ∈ A
    · rw [Set.indicator_of_mem hr]
      exact h R hr
    · rw [Set.indicator_of_notMem hr]
      exact measureReal_nonneg
  calc
    c * mass P = ∫ R, A.indicator (fun _ ↦ c) R ∂orthogonalHaar E := by
      simpa only [mass, A, smul_eq_mul, mul_comm] using
        (integral_indicator_const (μ := orthogonalHaar E) c hA).symm
    _ ≤ ∫ R, f R ∂orthogonalHaar E :=
      integral_mono ((integrable_const _).indicator hA) hi hbound
    _ = mass Q := ((right_frame (E := E)).independent_sections haar_measurable_apply
      (orthogonalHaar Kᗮ) ht hQ).symm

variable {ι : Type*}

/-- A bounded number of tests on a fresh column each costs an exponentially
small failure probability. The tests can be arbitrarily dependent. -/
theorem small_coordinates (s : Finset ι) (w : ι → E)
    (hw : ∀ i ∈ s, ‖w i‖ ≤ 1) (v : E) (hv : ‖v‖ = 1)
    (hd : 1 ≤ Module.finrank ℝ E) {δ : ℝ} (hδ : 0 < δ) :
    1 - s.card * (2 * Real.exp (-(Module.finrank ℝ E : ℝ) * δ^2/2)) ≤
      (orthogonalHaar E).real {S | ∀ i ∈ s, |⟪w i, S.symm v⟫| ≤ δ} := by
  let A : ι → Set (E ≃ₗᵢ[ℝ] E) := fun i ↦ {S | δ < |⟪w i, S.symm v⟫|}
  let B : Set (E ≃ₗᵢ[ℝ] E) := {S | ∀ i ∈ s, |⟪w i, S.symm v⟫| ≤ δ}
  have hS : Measurable fun S : E ≃ₗᵢ[ℝ] E ↦ S.symm v :=
    measurable_frame_symm_apply (R := fun S : E ≃ₗᵢ[ℝ] E ↦ S) haar_measurable_apply v
  have hu : (Set.univ : Set (E ≃ₗᵢ[ℝ] E)) ⊆ (⋃ i ∈ s, A i) ∪ B := by
    intro S _
    by_cases h : ∀ i ∈ s, |⟪w i, S.symm v⟫| ≤ δ
    · exact Or.inr h
    · push Not at h
      obtain ⟨i, hi, he⟩ := h
      exact Or.inl (Set.mem_iUnion₂.mpr ⟨i, hi, he⟩)
  have hbad : (orthogonalHaar E).real (⋃ i ∈ s, A i) ≤
      (s.card : ℝ) * (2 * Real.exp (-(Module.finrank ℝ E : ℝ) * δ^2/2)) := by
    refine (measureReal_biUnion_finset_le s A).trans ?_
    rw [← nsmul_eq_mul, ← Finset.sum_const]
    exact Finset.sum_le_sum fun i hi ↦ sphere_tail (orthogonalHaar E) _ hS
      (fun S ↦ (S.symm.norm_map v).trans hv) (radial v) hd (hw i hi) hδ
  have hle := (measureReal_mono (μ := orthogonalHaar E) hu).trans (measureReal_union_le _ _)
  rw [probReal_univ] at hle
  change _ ≤ (orthogonalHaar E).real B
  linarith only [hbad, hle]

/-- Interval mass for a projected vector of length at least `b/a`. Using an
ambient upper bound for the dimension weakens the interval lower bound. -/
theorem cap_mass (v : E) (hv : ‖v‖ = 1) {n : ℕ} (hd : 3 ≤ Module.finrank ℝ E)
    (hd' : Module.finrank ℝ E ≤ 2 * n) {b a t : ℝ} (hb : 0 < b) (ha : 0 < a)
    (hat : a < t) (ht : t < 1) {w : E} (hw : b ≤ a * ‖w‖) :
    (t^2-a^2)/2 * (1-t^2)^n ≤ (orthogonalHaar E).real {S | b ≤ |⟪w, S.symm v⟫|} := by
  have hw0 : w ≠ 0 := by
    intro h
    rw [h, norm_zero, mul_zero] at hw
    exact hb.not_ge hw
  have hS : Measurable fun S : E ≃ₗᵢ[ℝ] E ↦ S.symm v :=
    measurable_frame_symm_apply (R := fun S : E ≃ₗᵢ[ℝ] E ↦ S) haar_measurable_apply v
  have hmass := sphere_interval_mass (orthogonalHaar E) _ hS
    (fun S ↦ (S.symm.norm_map v).trans hv) (radial v) hd
    (NormedSpace.norm_normalize hw0) ha.le hat ht
  have hdℝ : (Module.finrank ℝ E : ℝ) ≤ 2 * n := by exact_mod_cast hd'
  have hcmp := Real.rpow_le_rpow_of_exponent_ge
    (show 0 < 1-t^2 by nlinarith) (sub_le_self _ (sq_nonneg t))
    (show (Module.finrank ℝ E : ℝ)/2 ≤ (n : ℝ) by linarith)
  rw [Real.rpow_natCast] at hcmp
  refine (mul_le_mul_of_nonneg_left hcmp (show 0 ≤ (t^2-a^2)/2 by nlinarith)).trans
    (hmass.trans (measureReal_mono ?_))
  intro S hS'
  have hs : a < |⟪normalize w, S.symm v⟫| := hS'.1
  change b ≤ |⟪w, S.symm v⟫|
  calc
    b ≤ a * ‖w‖ := hw
    _ ≤ |⟪normalize w, S.symm v⟫| * ‖w‖ := mul_le_mul_of_nonneg_right hs.le (norm_nonneg _)
    _ = |⟪w, S.symm v⟫| := by
      rw [mul_comm, ← abs_norm w, ← abs_mul, ← real_inner_smul_left,
        NormedSpace.norm_smul_normalize]

end SYK.Pair
