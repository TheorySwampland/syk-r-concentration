module

public import SYK.Haar
public import SYK.SphereFrame
public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.LinearAlgebra.Multilinear.Basic

/-!
# Last-column estimates for Haar frames

The argument works on any finite-dimensional real inner product space. In the
coordinate version only the columns in the support are frozen or tested. The
coefficient need only be bounded on orthonormal configurations there.
-/

@[expose] public section

noncomputable section
open MeasureTheory Submodule
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {Ω E : Type*} [MeasurableSpace Ω] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  {μ : Measure Ω} [IsProbabilityMeasure μ] {R : Ω → E ≃ₗᵢ[ℝ] E}

theorem haar_rightFrame (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] :
    RightFrame (orthogonalHaar E) (fun g ↦ g) := haar_rightFrame_map

theorem haar_radial (v : E) :
    RadialEvenMoment (orthogonalHaar E) (fun g ↦ g.symm v) :=
  (haar_rightFrame E).radial haar_measurable_apply v

theorem haar_measurable_direction (v : E) :
    Measurable (fun g : E ≃ₗᵢ[ℝ] E ↦ g.symm v) :=
  measurable_frame_symm_apply (R := fun g : E ≃ₗᵢ[ℝ] E ↦ g) haar_measurable_apply v

/-- Full rotation invariance of a Haar direction, suitable for differentiating
a test function along a one-parameter rotation. -/
theorem haar_direction_map (v : E) (T : E ≃ₗᵢ[ℝ] E) :
    (orthogonalHaar E).map (fun g ↦ T (g.symm v)) =
      (orthogonalHaar E).map (fun g ↦ g.symm v) := by
  let f := fun g : E ≃ₗᵢ[ℝ] E ↦ g.symm v
  have hf : Measurable f := haar_measurable_direction v
  change (orthogonalHaar E).map (f ∘ (· * T.symm)) = (orthogonalHaar E).map f
  rw [← Measure.map_map hf (measurable_mul_const T.symm), map_mul_right_eq_self]

/-- Test a bounded linear functional of a single column after fixing the
frame's values on the complementary subspace. -/
theorem frame_tail_of_last_linear (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) {K : Submodule ℝ E} {v : Kᗮ} (hv : ‖v‖ = 1)
    {f : (E → E) → ℝ} (hf : Measurable f) (hlin : LastLinear R v f)
    {x : ℝ} (hx : 0 < x) :
    μ.real {ω | x < |f (fun z ↦ R ω z)|} ≤
      2 * Real.exp (-(Module.finrank ℝ Kᗮ : ℝ) * x^2 / 2) :=
  frame_tail_of_auxiliary_sphere hr hR hv (orthogonalHaar Kᗮ) (fun g ↦ g.symm v)
    (measurable_frame_symm_apply (R := fun g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ ↦ g) haar_measurable_apply v)
    (fun g ↦ (g.symm.norm_map v).trans hv) (haar_radial v) hf hlin hx

omit [MeasurableSpace E] [BorelSpace E] in
/-- Riesz representation on the complement, with an exact unit bound.
No measurability is required of the sample-dependent representing vector. -/
theorem exists_unit_riesz (L : E →ₗ[ℝ] ℝ) (hL : ∀ y, ‖y‖ = 1 → |L y| ≤ 1) :
    ∃ b : E, ‖b‖ ≤ 1 ∧ ∀ y, L y = ⟪b, y⟫ := by
  let b := (InnerProductSpace.toDual ℝ E).symm L.toContinuousLinearMap
  have he (y : E) : L y = ⟪b, y⟫ :=
    (InnerProductSpace.toDual_symm_apply (𝕜 := ℝ) (x := y) (y := L.toContinuousLinearMap)).symm
  refine ⟨b, ?_, he⟩
  by_cases hb : b = 0
  · simp [hb]
  have hn := (norm_ne_zero_iff.mpr hb)
  have h := hL (‖b‖⁻¹ • b) (by
    rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_norm, inv_mul_cancel₀ hn])
  rwa [he, real_inner_smul_right, real_inner_self_eq_norm_sq, sq,
    inv_mul_cancel_left₀ hn, abs_norm] at h

section Support

variable {ι : Type*} {X : ι → E} {s : Finset ι} {i : ι}

/-- Span of the directions indexed by a finite support. -/
def columnSpan (X : ι → E) (s : Finset ι) : Submodule ℝ E :=
  Submodule.span ℝ (Set.range (fun j : s ↦ X j))

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem columnSpan_mem (X : ι → E) (hi : i ∈ s) : X i ∈ columnSpan X s :=
  subset_span (Set.mem_range.mpr ⟨⟨i, hi⟩, rfl⟩)

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem columnSpan_orthogonal (hX : Orthonormal ℝ X) (hi : i ∉ s) :
    X i ∈ (columnSpan X s)ᗮ := by
  have hsub : columnSpan X s ≤ (ℝ ∙ X i)ᗮ := by
    apply Submodule.span_le.mpr
    rintro _ ⟨j, rfl⟩
    exact Submodule.mem_orthogonal_singleton_iff_inner_right.mpr
      (hX.2 (show i ≠ j.val from fun h ↦ hi (h.symm ▸ j.property)))
  exact fun _ hz ↦ Submodule.mem_orthogonal_singleton_iff_inner_left.mp (hsub hz)

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem columnSpan_finrank (hX : Orthonormal ℝ X) (s : Finset ι) :
    Module.finrank ℝ (columnSpan X s) = s.card := by
  exact (finrank_span_eq_card ((hX.comp (fun j : s ↦ j.val)
    Subtype.val_injective).linearIndependent)).trans (Fintype.card_coe s)

variable [DecidableEq ι]

omit [MeasurableSpace E] [BorelSpace E] in
theorem columnSpan_dim (hX : Orthonormal ℝ X) (hi : i ∈ s) :
    (Module.finrank ℝ (columnSpan X (s.erase i))ᗮ : ℝ) =
      (Module.finrank ℝ E : ℝ) - s.card + 1 := by
  have h := (columnSpan X (s.erase i)).finrank_add_finrank_orthogonal
  rw [columnSpan_finrank hX, Finset.card_erase_of_mem hi] at h
  have hp : 0 < s.card := Finset.card_pos.mpr ⟨i, hi⟩
  have hn : Module.finrank ℝ (columnSpan X (s.erase i))ᗮ + s.card =
      Module.finrank ℝ E + 1 := by omega
  have hh : (Module.finrank ℝ (columnSpan X (s.erase i))ᗮ : ℝ) + s.card =
      (Module.finrank ℝ E : ℝ) + 1 := by exact_mod_cast hn
  linarith

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem column_update_orthonormal (hX : Orthonormal ℝ X) {y : E}
    (hy : y ∈ (columnSpan X (s.erase i))ᗮ) (hy₁ : ‖y‖ = 1) :
    Orthonormal ℝ (fun j : s ↦ Function.update X i y j) := by
  have hp (j : s) (hj : j.val ≠ i) : X j ∈ columnSpan X (s.erase i) :=
    columnSpan_mem X (Finset.mem_erase.mpr ⟨hj, j.property⟩)
  constructor
  · intro j
    change ‖Function.update X i y j.val‖ = 1
    by_cases hj : j.val = i
    · rw [hj, Function.update_self, hy₁]
    · rw [Function.update_of_ne hj, hX.1]
  · intro j k hjk
    change ⟪Function.update X i y j.val, Function.update X i y k.val⟫ = 0
    have hne : j.val ≠ k.val := fun h ↦ hjk (Subtype.ext h)
    by_cases hj : j.val = i
    · have hk : k.val ≠ i := fun h ↦ hne (hj.trans h.symm)
      rw [Function.update_of_ne hk, hj, Function.update_self]
      exact Submodule.inner_left_of_mem_orthogonal (hp k hk) hy
    · rw [Function.update_of_ne hj]
      by_cases hk : k.val = i
      · rw [hk, Function.update_self]
        exact Submodule.inner_right_of_mem_orthogonal (hp j hj) hy
      · rw [Function.update_of_ne hk]
        exact hX.2 hne

omit [MeasurableSpace Ω] [MeasurableSpace E] [BorelSpace E] in
/-- The coordinates in the support other than the varying one determine the
subspace on which the last-column representation lives. -/
theorem lastLinear_of_component (R : Ω → E ≃ₗᵢ[ℝ] E)
    (hX : Orthonormal ℝ X) (_hi : i ∈ s) {G : (ι → E) → ℝ}
    (hsupp : ∀ a b, (∀ j ∈ s, a j = b j) → G a = G b)
    (hL : ∀ a, ∃ L : E →ₗ[ℝ] ℝ, ∀ y, G (Function.update a i y) = L y)
    (hbound : ∀ a, (∀ j, ‖a j‖ = 1) → Orthonormal ℝ (fun j : s ↦ a j) → |G a| ≤ 1) :
    LastLinear R (K := columnSpan X (s.erase i))
      ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i s)⟩
      (fun L ↦ G (fun j ↦ L (X j))) := by
  let K := columnSpan X (s.erase i)
  let v : Kᗮ := ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i s)⟩
  let f : (E → E) → ℝ := fun L ↦ G (fun j ↦ L (X j))
  have hlin : LastLinear R v f := by
    intro ω
    let a := fun j ↦ R ω (X j)
    obtain ⟨L, he⟩ := hL a
    let L' : Kᗮ →ₗ[ℝ] ℝ := L.comp ((R ω).toLinearMap.comp Kᗮ.subtype)
    have hL' (y : Kᗮ) (hy : ‖y‖ = 1) : |L' y| ≤ 1 := by
      have hh : Function.update a i (R ω y) = (R ω) ∘ Function.update X i (y : E) := by
        funext j
        by_cases hj : j = i <;> simp [hj, a]
      change |L (R ω y)| ≤ 1
      rw [← he, hh]
      refine hbound _ (fun j ↦ ?_) ?_
      · rw [Function.comp_apply, (R ω).norm_map]
        by_cases hj : j = i
        · rw [hj, Function.update_self]
          exact hy
        · rw [Function.update_of_ne hj, hX.1]
      · exact (column_update_orthonormal hX y.property hy).comp_linearIsometryEquiv (R ω)
    obtain ⟨b, hb, hb'⟩ := exists_unit_riesz L' hL'
    refine ⟨b, hb, fun T hT y hy ↦ ?_⟩
    rw [← hb']
    change G (fun j ↦ R ω (T (X j))) = L (R ω y)
    rw [← he]
    apply hsupp
    intro j hj
    by_cases hji : j = i
    · rw [hji, Function.update_self, show T (X i) = (y : E) from hy]
    · rw [Function.update_of_ne hji, hT (X j) (columnSpan_mem X (Finset.mem_erase.mpr ⟨hji,hj⟩))]
  exact hlin

/-- A measurable observable of selected columns, linear in one of them.
The bound on its size is required only on orthonormal configurations of the
support. The remaining columns are arbitrary unit vectors. -/
theorem frame_tail_of_component (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z)
    (hX : Orthonormal ℝ X) (hi : i ∈ s)
    {G : (ι → E) → ℝ} (hG : Measurable G)
    (hsupp : ∀ a b, (∀ j ∈ s, a j = b j) → G a = G b)
    (hL : ∀ a, ∃ L : E →ₗ[ℝ] ℝ, ∀ y, G (Function.update a i y) = L y)
    (hbound : ∀ a, (∀ j, ‖a j‖ = 1) → Orthonormal ℝ (fun j : s ↦ a j) → |G a| ≤ 1)
    {x : ℝ} (hx : 0 < x) :
    μ.real {ω | x < |G (fun j ↦ R ω (X j))|} ≤
      2 * Real.exp (-(((Module.finrank ℝ E : ℝ) - s.card + 1) * x^2) / 2) := by
  let K := columnSpan X (s.erase i)
  let v : Kᗮ := ⟨X i, columnSpan_orthogonal hX (Finset.notMem_erase i s)⟩
  have hv : ‖v‖ = 1 := hX.1 i
  let f : (E → E) → ℝ := fun L ↦ G (fun j ↦ L (X j))
  have hf : Measurable f := hG.comp (Measurable.of_eval fun j ↦ measurable_pi_apply (X j))
  have hlin : LastLinear R v f := lastLinear_of_component R hX hi hsupp hL hbound
  have h := frame_tail_of_last_linear hr hR hv hf hlin hx
  rw [show (Module.finrank ℝ Kᗮ : ℝ) = _ from columnSpan_dim hX hi, neg_mul] at h
  exact h

/-- In particular every bounded real multilinear observable of a nonempty
orthonormal frame has the selected-state tail constant. -/
theorem frame_multilinear_tail [Fintype ι] (hr : RightFrame μ R)
    (hR : ∀ z, Measurable fun ω ↦ R ω z) (hX : Orthonormal ℝ X) (i : ι)
    (G : (ι → E) →ₘₗ[ℝ] ℝ) (hG : Measurable G)
    (hbound : ∀ a, Orthonormal ℝ a → |G a| ≤ 1)
    {x : ℝ} (hx : 0 < x) :
    μ.real {ω | x < |G (fun j ↦ R ω (X j))|} ≤
      2 * Real.exp (-(((Module.finrank ℝ E : ℝ) - Fintype.card ι + 1) * x^2) / 2) := by
  have hb (a : ι → E) (_ha : ∀ j, ‖a j‖ = 1)
      (ho : Orthonormal ℝ (fun j : (Finset.univ : Finset ι) ↦ a j)) : |G a| ≤ 1 := by
    let t : ι → (Finset.univ : Finset ι) := fun j ↦ ⟨j, Finset.mem_univ _⟩
    exact hbound a (ho.comp t (fun _ _ h ↦ congrArg Subtype.val h))
  simpa only [Finset.card_univ] using
    frame_tail_of_component hr hR hX (Finset.mem_univ i) hG
      (fun a b h ↦ congrArg G (funext fun j ↦ h j (Finset.mem_univ _)))
      (fun a ↦ ⟨G.toLinearMap a i, fun _ ↦ rfl⟩) hb hx

end Support
end SYK
