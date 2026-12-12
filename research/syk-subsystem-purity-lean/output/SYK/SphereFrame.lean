module

public import SYK.Sphere
public import Mathlib.Analysis.InnerProductSpace.Projection.Reflection
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
public import Mathlib.MeasureTheory.Integral.Prod

/-!
# Right invariance and replacement of a column

Only point evaluations of a sampled isometry need to be measurable. Rotations of
the fresh column are implemented by a single ambient reflection, with value the
identity when source and destination coincide. All columns in the given subspace
are fixed. Fubini is applied to this jointly measurable map, never to a choice of
a representing vector for the observable.
-/

@[expose] public section

noncomputable section
open MeasureTheory Submodule
open scoped RealInnerProductSpace ENNReal

namespace SYK

variable {Ω Ξ E : Type*} [MeasurableSpace Ω] [MeasurableSpace Ξ]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E]

/-- A sampled orthogonal frame is right invariant as a law on point evaluations. -/
def RightFrame (μ : Measure Ω) (R : Ω → E ≃ₗᵢ[ℝ] E) : Prop :=
  ∀ T : E ≃ₗᵢ[ℝ] E,
    μ.map (fun ω x ↦ R ω (T x)) = μ.map (fun ω x ↦ R ω x)

/-- Pointwise measurability suffices even when the input varies with the sample. -/
theorem measurable_frame_apply {R : Ω → E ≃ₗᵢ[ℝ] E}
    (hR : ∀ z, Measurable fun ω ↦ R ω z) {u : Ω → E} (hu : Measurable u) :
    Measurable (fun ω ↦ R ω (u ω)) := by
  let b := stdOrthonormalBasis ℝ E
  have he (ω : Ω) : R ω (u ω) = ∑ i, ⟪b i, u ω⟫ • R ω (b i) := by
    conv_lhs => rw [← b.sum_repr' (u ω), map_sum]
    simp_rw [map_smul]
  simp_rw [he]
  exact Finset.measurable_fun_sum _ fun i _ ↦
    (Measurable.const_inner (c := b i) (𝕜 := ℝ) hu).smul (hR (b i))

/-- Inverse evaluations require no separate random inverse hypothesis. -/
theorem measurable_frame_symm_apply {R : Ω → E ≃ₗᵢ[ℝ] E}
    (hR : ∀ z, Measurable fun ω ↦ R ω z) (v : E) :
    Measurable (fun ω ↦ (R ω).symm v) := by
  let b := stdOrthonormalBasis ℝ E
  have he (ω : Ω) : (R ω).symm v = ∑ i, ⟪R ω (b i), v⟫ • b i := by
    simp_rw [LinearIsometryEquiv.inner_map_eq_flip]
    exact (b.sum_repr' _).symm
  simp_rw [he]
  exact Finset.measurable_fun_sum _ fun i _ ↦
    (Measurable.inner_const (c := v) (𝕜 := ℝ) (hR (b i))).smul measurable_const

variable {μ : Measure Ω} {R : Ω → E ≃ₗᵢ[ℝ] E}

/-- The inverse image of a fixed vector under a right invariant frame has
isotropic even moments. This argument does not require a sphere density. -/
theorem RightFrame.radial (hr : RightFrame μ R) (hR : ∀ x, Measurable fun ω ↦ R ω x)
    (v : E) : RadialEvenMoment μ (fun ω ↦ (R ω).symm v) := by
  intro x y hxy k
  let T : E ≃ₗᵢ[ℝ] E := (ℝ ∙ (x-y))ᗮ.reflection
  let g : (E → E) → ℝ := fun L ↦ ⟪L x, v⟫ ^ (2*k)
  have hT : T x = y := Submodule.reflection_sub hxy
  have hg : Measurable g := by unfold g; fun_prop
  have hm : Measurable (fun ω z ↦ R ω z) := Measurable.of_eval hR
  have hmT : Measurable (fun ω z ↦ R ω (T z)) := Measurable.of_eval fun z ↦ hR (T z)
  have he := congrArg (fun law ↦ ∫ L, g L ∂law) (hr T)
  simp only [integral_map hmT.aemeasurable hg.aestronglyMeasurable,
    integral_map hm.aemeasurable hg.aestronglyMeasurable, g, hT,
    LinearIsometryEquiv.inner_map_eq_flip] at he
  exact he.symm

section MatchedFrame

variable [IsProbabilityMeasure μ] {ν : Measure Ξ} [IsProbabilityMeasure ν]
  {T : Ξ → E ≃ₗᵢ[ℝ] E}

theorem measurable_frame_prod (hR : ∀ z, Measurable fun ω ↦ R ω z)
    (hT : ∀ z, Measurable fun ξ ↦ T ξ z) :
    Measurable (fun p : Ω × Ξ ↦ fun z ↦ R p.1 (T p.2 z)) := by
  refine Measurable.of_eval fun z ↦ ?_
  exact measurable_frame_apply (R := fun p : Ω × Ξ ↦ R p.1)
    (fun w ↦ (hR w).comp measurable_fst) ((hT z).comp measurable_snd)

/-- Independent random right multiplication leaves the complete cylinder law unchanged. -/
theorem RightFrame.independent_map (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) (ν : Measure Ξ) [IsProbabilityMeasure ν]
    (hT : ∀ z, Measurable fun ξ ↦ T ξ z) :
    (μ.prod ν).map (fun p : Ω × Ξ ↦ fun z ↦ R p.1 (T p.2 z)) =
      μ.map (fun ω z ↦ R ω z) := by
  let L := fun p : Ω × Ξ ↦ fun z ↦ R p.1 (T p.2 z)
  have hm : Measurable L := measurable_frame_prod hR hT
  have hmR : Measurable (fun ω z ↦ R ω z) := Measurable.of_eval hR
  ext A hA
  have hpre (ξ : Ξ) :
      μ ((fun ω ↦ (ω, ξ)) ⁻¹' (L ⁻¹' A)) = μ ((fun ω z ↦ R ω z) ⁻¹' A) := by
    have hξ : Measurable (fun ω z ↦ R ω (T ξ z)) := Measurable.of_eval fun z ↦ hR _
    rw [← Measure.map_apply hmR hA, ← hr (T ξ), Measure.map_apply hξ hA]
    rfl
  rw [Measure.map_apply hm hA, Measure.map_apply hmR hA, Measure.prod_apply_symm (hm hA)]
  simp only [hpre, lintegral_const, measure_univ, mul_one]

/-- Integral form, for instance with a bounded measurable tilt. -/
theorem RightFrame.independent_integral (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) (ν : Measure Ξ) [IsProbabilityMeasure ν]
    (hT : ∀ z, Measurable fun ξ ↦ T ξ z)
    {g : (E → E) → ℝ} (hg : Measurable g)
    (hi : Integrable (fun ω ↦ g (fun z ↦ R ω z)) μ) :
    (∫ ω, g (fun z ↦ R ω z) ∂μ) = ∫ ω, ∫ ξ, g (fun z ↦ R ω (T ξ z)) ∂ν ∂μ := by
  let L := fun p : Ω × Ξ ↦ fun z ↦ R p.1 (T p.2 z)
  have hm : Measurable L := measurable_frame_prod hR hT
  have hmR : Measurable (fun ω z ↦ R ω z) := Measurable.of_eval hR
  have hl : (μ.prod ν).map L = μ.map (fun ω z ↦ R ω z) := hr.independent_map hR ν hT
  have hg' : Integrable g ((μ.prod ν).map L) := by
    rw [hl]
    exact (integrable_map_measure hg.aestronglyMeasurable hmR.aemeasurable).mpr hi
  rw [← integral_map hmR.aemeasurable hg.aestronglyMeasurable, ← hl,
    integral_map hm.aemeasurable hg.aestronglyMeasurable]
  exact integral_prod _ (hg'.comp_measurable hm)

/-- The section formula in real probability, with no regular conditional
probability kernel or measurable choice of bases. -/
theorem RightFrame.independent_sections (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) (ν : Measure Ξ) [IsProbabilityMeasure ν]
    (hT : ∀ z, Measurable fun ξ ↦ T ξ z) {A : Set (E → E)} (hA : MeasurableSet A) :
    μ.real {ω | (fun z ↦ R ω z) ∈ A} =
      ∫ ω, ν.real {ξ | (fun z ↦ R ω (T ξ z)) ∈ A} ∂μ := by
  let L := fun p : Ω × Ξ ↦ fun z ↦ R p.1 (T p.2 z)
  have hm : Measurable L := measurable_frame_prod hR hT
  have hmR : Measurable (fun ω z ↦ R ω z) := Measurable.of_eval hR
  have hl : (μ.prod ν).map L = μ.map (fun ω z ↦ R ω z) := hr.independent_map hR ν hT
  change (μ ((fun ω z ↦ R ω z) ⁻¹' A)).toReal =
    ∫ ω, (ν (Prod.mk ω ⁻¹' (L ⁻¹' A))).toReal ∂μ
  rw [← Measure.map_apply hmR hA, ← hl, Measure.map_apply hm hA, Measure.prod_apply (hm hA),
    integral_toReal (measurable_measure_prodMk_left (ν := ν) (hm hA)).aemeasurable
      (ae_of_all _ fun _ ↦ measure_lt_top _ _)]

end MatchedFrame

/-- A measurable replacement map on the *whole* ambient space, fixing the
previous directions in `K`. The zero difference causes no singularity. -/
def columnReflection {K : Submodule ℝ E} (v y : Kᗮ) : E ≃ₗᵢ[ℝ] E :=
  (ℝ ∙ ((v : E) - (y : E)))ᗮ.reflection

section Reflection

variable {K : Submodule ℝ E}

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem columnReflection_fixed (v y : Kᗮ) (z : E) (hz : z ∈ K) :
    columnReflection v y z = z := by
  apply Submodule.reflection_mem_subspace_eq_self
  rw [Submodule.mem_orthogonal_singleton_iff_inner_left, inner_sub_right,
    Submodule.inner_right_of_mem_orthogonal hz v.property,
    Submodule.inner_right_of_mem_orthogonal hz y.property, sub_self]

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem columnReflection_send {v y : Kᗮ} (h : ‖v‖ = ‖y‖) :
    columnReflection v y v = (y : E) :=
  Submodule.reflection_sub (show ‖(v : E)‖ = ‖(y : E)‖ from h)

theorem measurable_columnReflection (v : Kᗮ) {Y : Ξ → Kᗮ}
    (hY : Measurable Y) (z : E) : Measurable fun ξ ↦ columnReflection v (Y ξ) z := by
  simp only [columnReflection, Submodule.reflection_orthogonal_apply,
    Submodule.reflection_singleton_apply, RCLike.ofReal_real_eq_id, id_eq, two_smul]
  fun_prop

/-- The last direction is tested by a linear functional of norm at most one,
after freezing the original frame on `K`. Only pointwise existence of its
representing vector is needed. -/
def LastLinear (R : Ω → E ≃ₗᵢ[ℝ] E) (v : Kᗮ) (f : (E → E) → ℝ) : Prop :=
  ∀ ω, ∃ b : Kᗮ, ‖b‖ ≤ 1 ∧ ∀ T : E ≃ₗᵢ[ℝ] E, (∀ z ∈ K, T z = z) →
    ∀ y : Kᗮ, T v = (y : E) → f (fun x ↦ R ω (T x)) = ⟪b, y⟫

/-- Gaussian-scale bound with a prescribed auxiliary sphere draw. -/
theorem frame_tail_of_auxiliary_sphere [IsProbabilityMeasure μ]
    (hr : RightFrame μ R) (hR : ∀ z, Measurable fun ω ↦ R ω z)
    {v : Kᗮ} (hv : ‖v‖ = 1)
    (ν : Measure Ξ) [IsProbabilityMeasure ν] (Y : Ξ → Kᗮ)
    (hY : Measurable Y) (hu : ∀ ξ, ‖Y ξ‖ = 1) (hy : RadialEvenMoment ν Y)
    {f : (E → E) → ℝ} (hf : Measurable f) (hlin : LastLinear R v f)
    {x : ℝ} (hx : 0 < x) :
    μ.real {ω | x < |f (fun z ↦ R ω z)|} ≤
      2 * Real.exp (-(Module.finrank ℝ Kᗮ : ℝ) * x^2 / 2) := by
  let A : Set (E → E) := {L | x < |f L|}
  have hA : MeasurableSet A := measurableSet_lt measurable_const (continuous_abs.measurable.comp hf)
  have hd : 1 ≤ Module.finrank ℝ Kᗮ := by
    have hv0 : v ≠ 0 := by intro h; simp [h] at hv
    have : Nontrivial Kᗮ := ⟨v, 0, hv0⟩
    exact Module.finrank_pos
  let T : Ξ → E ≃ₗᵢ[ℝ] E := fun ξ ↦ columnReflection v (Y ξ)
  have hT : ∀ z, Measurable fun ξ ↦ T ξ z := measurable_columnReflection v hY
  let c := 2 * Real.exp (-(Module.finrank ℝ Kᗮ : ℝ) * x^2 / 2)
  change μ.real {ω | (fun z ↦ R ω z) ∈ A} ≤ c
  rw [hr.independent_sections hR ν hT hA]
  refine le_trans (b := ∫ _ : Ω, c ∂μ) ?_ (by simp)
  refine integral_mono_of_nonneg (ae_of_all μ fun _ ↦ measureReal_nonneg)
    (integrable_const _) (ae_of_all μ fun ω ↦ ?_)
  obtain ⟨b, hb, he⟩ := hlin ω
  have heq : {ξ | (fun z ↦ R ω (T ξ z)) ∈ A} = {ξ | x < |⟪b, Y ξ⟫|} := by
    ext ξ
    change x < |f (fun z ↦ R ω (T ξ z))| ↔ x < |⟪b, Y ξ⟫|
    rw [he (T ξ) (columnReflection_fixed v (Y ξ)) (Y ξ)
      (columnReflection_send (hv.trans (hu ξ).symm))]
  change ν.real {ξ | (fun z ↦ R ω (T ξ z)) ∈ A} ≤ c
  rw [heq]
  exact sphere_tail ν Y hY hu hy hd hb hx

end Reflection
end SYK
