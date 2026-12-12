module

public import SYK.PairOne
public import SYK.SphereHaar

/-!
# The two moves in the vacuum lower bound

The first move retains all previous columns and keeps the new even column
nearly orthogonal to their skew images. The second one freezes this longer
prefix and takes a spherical cap. A projection is taken only after fixing the
frame on that prefix.
-/

@[expose] public section
noncomputable section

open MeasureTheory Submodule
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Pair

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
    {X : ι → E} {s : Finset ι} {P : Set (E → E)}

omit [MeasurableSpace E] [BorelSpace E] in
/-- The projection onto a frozen span costs at most the sum of coordinate
bounds. In particular there is no dependence on the ambient dimension. -/
theorem projection_loss (hx : Orthonormal ℝ X) (s : Finset ι)
    {w : E} (hw : ‖w‖ = 1) {δ : ℝ} (hc : ∀ i ∈ s, |⟪w, X i⟫| ≤ δ) :
    1 - (s.card : ℝ) * δ ≤ ‖(columnSpan X s)ᗮ.orthogonalProjectionOnto w‖ := by
  classical
  have he : columnSpan X s = Submodule.span ℝ (s.image X : Set E) := by
    rw [columnSpan, Finset.coe_image, Set.image_eq_range]
    rfl
  let K := columnSpan X s
  have hnorm : ‖K.starProjection w‖ ≤ (s.card : ℝ) * δ := by
    change ‖K.orthogonalProjectionOnto w‖ ≤ _
    unfold K
    rw [show ‖(columnSpan X s).orthogonalProjectionOnto w‖ =
      ‖(Submodule.span ℝ (s.image X : Set E)).orthogonalProjectionOnto w‖ from
        congrArg (fun U : Submodule ℝ E ↦ ‖U.orthogonalProjectionOnto w‖) he,
      (OrthonormalBasis.span hx s).orthogonalProjectionOnto_apply_eq_sum]
    refine (norm_sum_le _ _).trans ?_
    calc
      _ ≤ ∑ _i : s, δ := Finset.sum_le_sum fun i _ ↦ by
        rw [norm_smul, Real.norm_eq_abs, OrthonormalBasis.span_apply,
          (OrthonormalBasis.span hx s).orthonormal.norm_eq_one, mul_one, real_inner_comm]
        exact hc i i.property
      _ = _ := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_coe, nsmul_eq_mul]
  change 1 - (s.card : ℝ) * δ ≤ ‖Kᗮ.starProjection w‖
  rw [Submodule.starProjection_orthogonal_val]
  have htri := norm_sub_norm_le w (K.starProjection w)
  rw [hw] at htri
  exact (sub_le_sub_left hnorm _).trans htri

/-- A cylinder event depending only on the indicated columns. -/
def Uses (X : ι → E) (s : Finset ι) (P : Set (E → E)) : Prop :=
  ∀ A B : E → E, (∀ i ∈ s, B (X i) = A (X i)) → A ∈ P → B ∈ P

/-- The small-coordinate constraints used to preserve the length of the projected
skew image. -/
def guard (X : ι → E) (J : E ≃ₗᵢ[ℝ] E) (s : Finset ι) (i : ι) (δ : ℝ) :
    Set (E → E) :=
  {L | ∀ j ∈ s, |⟪J (L (X i)), L (X j)⟫| ≤ δ}

/-- A large covariance within a pair, with the sign free. -/
def hit (X : ι → E) (J : E ≃ₗᵢ[ℝ] E) (i j : ι) (b : ℝ) : Set (E → E) :=
  {L | b ≤ |⟪J (L (X i)), L (X j)⟫|}

theorem measurable_guard (X : ι → E) (J : E ≃ₗᵢ[ℝ] E) (s : Finset ι) (i : ι) (δ : ℝ) :
    MeasurableSet (guard X J s i δ) := by
  have he : guard X J s i δ = ⋂ j : s, {L : E → E | |⟪J (L (X i)), L (X j)⟫| ≤ δ} := by
    ext L
    exact ⟨fun h ↦ Set.mem_iInter.mpr (fun j ↦ h j j.property),
      fun h j hj ↦ Set.mem_iInter.mp h ⟨j, hj⟩⟩
  rw [he]
  exact MeasurableSet.iInter fun j ↦ measurableSet_le
    (measurable_pair J (X i) (X j)) measurable_const

theorem measurable_hit (X : ι → E) (J : E ≃ₗᵢ[ℝ] E) (i j : ι) (b : ℝ) :
    MeasurableSet (hit X J i j b) :=
  measurableSet_le measurable_const (measurable_pair J (X i) (X j))

/-- A fresh column can be nearly orthogonal to a bounded family of prescribed
directions, uniformly over all previous columns. -/
theorem add_guard (hx : Orthonormal ℝ X) (J : E ≃ₗᵢ[ℝ] E) {i : ι}
    (hi : i ∉ s) (hP : MeasurableSet P) (hu : Uses X s P)
    {δ : ℝ} (hδ : 0 < δ)
    (hd : 1 ≤ Module.finrank ℝ (columnSpan X s)ᗮ)
    (hcost : s.card * (2 * Real.exp (-(Module.finrank ℝ (columnSpan X s)ᗮ : ℝ) *
      δ^2 / 2)) ≤ 1 / 2) :
    1 / 2 * mass P ≤ mass (P ∩ guard X J s i δ) := by
  let K := columnSpan X s
  let v : Kᗮ := ⟨X i, columnSpan_orthogonal hx hi⟩
  have hv : ‖v‖ = 1 := hx.1 i
  refine gain v hP (hP.inter (measurable_guard _ _ _ _ _)) ?_
  intro R hR
  let w := fun j ↦ Kᗮ.orthogonalProjectionOnto (R.symm (J.symm (R (X j))))
  have hw (j) (_ : j ∈ s) : ‖w j‖ ≤ 1 := by
    refine (Kᗮ.norm_orthogonalProjectionOnto_apply_le (R.symm (J.symm (R (X j))))).trans_eq ?_
    simp only [LinearIsometryEquiv.norm_map, hx.1]
  have hprob := small_coordinates s w hw v hv hd hδ
  refine (le_trans (by linarith only [hcost] :
    1 / 2 ≤ 1 - (s.card : ℝ) * (2 * Real.exp (-(Module.finrank ℝ (columnSpan X s)ᗮ : ℝ)
      * δ^2 / 2))) hprob).trans (measureReal_mono ?_)
  intro S hS
  let y := S.symm v
  let T := columnReflection v y
  have he (j) (hj : j ∈ s) : T (X j) = X j :=
    columnReflection_fixed v y _ (columnSpan_mem X hj)
  have hnew : T (X i) = (y : E) :=
    columnReflection_send (v := v) (y := y) (S.symm.norm_map v).symm
  refine ⟨hu (fun x ↦ R x) (fun x ↦ R (T x)) (fun j hj ↦ congrArg R (he j hj)) hR, ?_⟩
  intro j hj
  change |⟪J (R (T (X i))), R (T (X j))⟫| ≤ δ
  have hh : ⟪w j, y⟫ = ⟪R.symm (J.symm (R (X j))), (y : E)⟫ :=
    Submodule.inner_orthogonalProjectionOnto_eq_of_mem_right (K := Kᗮ) y _
  rw [hnew, he j hj, J.inner_map_eq_flip, R.inner_map_eq_flip, real_inner_comm, ← hh]
  exact hS j hj

/-- In a section with a controlled projection, requiring a large coordinate
costs the same exponential rate as on an unconditioned sphere. -/
theorem add_hit (hx : Orthonormal ℝ X) (J : E ≃ₗᵢ[ℝ] E) {i j : ι}
    (hi : i ∈ s) (hj : j ∉ s) (hP : MeasurableSet P) (hu : Uses X s P)
    {δ b a t : ℝ} (hb : 0 < b) (ha : 0 < a) (hat : a < t) (ht : t < 1)
    (hbound : b ≤ a * (1 - (s.card : ℝ)*δ))
    (hguard : ∀ R : E ≃ₗᵢ[ℝ] E, (fun z ↦ R z) ∈ P →
      ∀ l ∈ s, |⟪J (R (X i)), R (X l)⟫| ≤ δ)
    {n : ℕ} (hd : 3 ≤ Module.finrank ℝ (columnSpan X s)ᗮ)
    (hd' : Module.finrank ℝ (columnSpan X s)ᗮ ≤ 2*n) :
    ((t^2-a^2)/2 * (1-t^2)^n) * mass P ≤ mass (P ∩ hit X J i j b) := by
  let K := columnSpan X s
  let v : Kᗮ := ⟨X j, columnSpan_orthogonal hx hj⟩
  have hv : ‖v‖ = 1 := hx.1 j
  refine gain v hP (hP.inter (measurable_hit _ _ _ _ _)) ?_
  intro R hR
  let w₀ := R.symm (J (R (X i)))
  let w := Kᗮ.orthogonalProjectionOnto w₀
  have hw₀ : ‖w₀‖ = 1 := by simp only [w₀, LinearIsometryEquiv.norm_map, hx.1]
  have hiw (z : E) : ⟪w₀, z⟫ = ⟪J (R (X i)), R z⟫ := R.symm.inner_map_eq_flip _ _
  have hw : b ≤ a * ‖w‖ := by
    refine hbound.trans (mul_le_mul_of_nonneg_left (projection_loss hx s hw₀ ?_) ha.le)
    intro l hl
    rw [hiw]
    exact hguard R hR l hl
  refine (cap_mass v hv hd hd' hb ha hat ht hw).trans (measureReal_mono ?_)
  intro S hS
  let y := S.symm v
  let T := columnReflection v y
  have he (l) (hl : l ∈ s) : T (X l) = X l :=
    columnReflection_fixed v y _ (columnSpan_mem X hl)
  have hnew : T (X j) = (y : E) :=
    columnReflection_send (v := v) (y := y) (S.symm.norm_map v).symm
  refine ⟨hu (fun x ↦ R x) (fun x ↦ R (T x)) (fun l hl ↦ congrArg R (he l hl)) hR, ?_⟩
  have hh : ⟪w, y⟫ = ⟪w₀, (y : E)⟫ :=
    Submodule.inner_orthogonalProjectionOnto_eq_of_mem_right (K := Kᗮ) y w₀
  change b ≤ |⟪J (R (T (X i))), R (T (X j))⟫|
  rw [he i hi, hnew, ← hiw, ← hh]
  exact hS

end SYK.Pair
