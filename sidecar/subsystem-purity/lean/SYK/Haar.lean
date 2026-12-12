module

public import TauCeti.Analysis.Normed.Operator.LinearIsometryEquiv.Topology
public import TauCeti.Analysis.Normed.Operator.LinearIsometryEquiv.Compact
public import Mathlib.MeasureTheory.Measure.Haar.Unique
public import Mathlib.Analysis.InnerProductSpace.NormDet
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

/-!
# The law of a random orthogonal frame

The sample space is the full orthogonal group with its operator norm topology
and normalized Haar probability. A fixed reflection on the unused coordinates
corrects orientation when transferring a frame to a spin action. The correction
does not require a measurable choice of lift.
-/

@[expose] public section

noncomputable section

open MeasureTheory Set
open scoped TauCeti.LinearIsometryEquivOperatorNorm InnerProductSpace

namespace SYK

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E]

namespace Haar

scoped instance compact : CompactSpace (E ≃ₗᵢ[ℝ] E) := by
  refine ⟨?_⟩
  rw [LinearIsometryEquiv.isEmbedding_toContinuousLinearMap.isCompact_iff, Set.image_univ]
  exact TauCeti.LinearIsometryEquiv.isCompact_range_toContinuousLinearMap

scoped instance secondCountable : SecondCountableTopology (E ≃ₗᵢ[ℝ] E) := by
  have := FiniteDimensional.proper ℝ (E →L[ℝ] E)
  exact LinearIsometryEquiv.isEmbedding_toContinuousLinearMap.secondCountableTopology

scoped instance measurableSpace : MeasurableSpace (E ≃ₗᵢ[ℝ] E) := borel _
scoped instance borelSpace : BorelSpace (E ≃ₗᵢ[ℝ] E) := ⟨rfl⟩

end Haar

open scoped Haar

variable (E) in
/-- Probability Haar measure on the real orthogonal group. -/
def orthogonalHaar : Measure (E ≃ₗᵢ[ℝ] E) :=
  Measure.haarMeasure ⊤

instance : IsProbabilityMeasure (orthogonalHaar E) := by
  constructor
  simpa only [orthogonalHaar, TopologicalSpace.PositiveCompacts.coe_top] using
    (Measure.haarMeasure_self (K₀ := (⊤ : TopologicalSpace.PositiveCompacts (E ≃ₗᵢ[ℝ] E))))

instance : (orthogonalHaar E).IsHaarMeasure := by
  unfold orthogonalHaar
  infer_instance

instance : (orthogonalHaar E).IsMulRightInvariant where
  map_mul_right_eq_self _T := Measure.isHaarMeasure_eq_of_isProbabilityMeasure _ _

theorem haar_measurable_apply [MeasurableSpace E] [BorelSpace E] (v : E) :
    Measurable fun g : E ≃ₗᵢ[ℝ] E => g v :=
  (LinearIsometryEquiv.continuous_operatorNorm_iff_apply.mp continuous_id v).measurable

/-- Right invariance on the entire cylinder σ-algebra of vector-valued maps. -/
theorem haar_rightFrame_map [MeasurableSpace E] [BorelSpace E] (T : E ≃ₗᵢ[ℝ] E) :
    (orthogonalHaar E).map (fun ω x => ω (T x)) =
      (orthogonalHaar E).map (fun ω x => ω x) := by
  let eval : (E ≃ₗᵢ[ℝ] E) → E → E := fun ω x => ω x
  have hm : Measurable eval := Measurable.of_eval (fun x => haar_measurable_apply x)
  change (orthogonalHaar E).map (eval ∘ (· * T)) = (orthogonalHaar E).map eval
  rw [← Measure.map_map hm (measurable_mul_const T), map_mul_right_eq_self]

/-- Flip an unused column if needed. The construction is defined on all of O(E). -/
def oriented (u : E) (R : E ≃ₗᵢ[ℝ] E) : E ≃ₗᵢ[ℝ] E :=
  if LinearMap.det R.toLinearMap = 1 then R else R * (ℝ ∙ u)ᗮ.reflection

omit [FiniteDimensional ℝ E] in
theorem oriented_apply_of_inner_eq_zero (u v : E) (huv : inner ℝ u v = 0)
    (R : E ≃ₗᵢ[ℝ] E) : oriented u R v = R v := by
  have hmem : v ∈ (ℝ ∙ u)ᗮ := Submodule.mem_orthogonal_singleton_iff_inner_right.mpr huv
  unfold oriented
  split
  · rfl
  · change R ((ℝ ∙ u)ᗮ.reflection v) = R v
    exact congrArg R (Submodule.reflection_mem_subspace_eq_self hmem)

theorem det_oriented {u : E} (hu : u ≠ 0) (R : E ≃ₗᵢ[ℝ] E) :
    LinearMap.det (oriented u R).toLinearMap = 1 := by
  have habs : |LinearMap.det R.toLinearMap| = 1 := by
    rw [← LinearMap.normDet_eq_abs_det]
    exact R.toLinearIsometry.normDet_eq_one
  unfold oriented
  split
  · assumption
  · next h =>
    have hn := ((abs_eq (zero_le_one' ℝ)).mp habs).resolve_left h
    change LinearMap.det (R.toLinearMap * (ℝ ∙ u)ᗮ.reflection.toLinearMap) = 1
    rw [map_mul, hn, Submodule.det_reflection, Submodule.orthogonal_orthogonal, finrank_span_singleton hu]
    simp

omit [FiniteDimensional ℝ E] in
theorem measurable_oriented (u : E) : Measurable (oriented u) := by
  have hd : Continuous fun R : E ≃ₗᵢ[ℝ] E => LinearMap.det R.toLinearMap :=
    ContinuousLinearMap.continuous_det.comp
      LinearIsometryEquiv.isEmbedding_toContinuousLinearMap.continuous
  exact Measurable.ite (measurableSet_eq_fun hd.measurable measurable_const)
    measurable_id (measurable_mul_const _)

end SYK
