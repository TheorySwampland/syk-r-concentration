module

public import SYK.PairFrame

/-!
# A single pair, without an angular error

In this case the skew image is already orthogonal to the first column. No
small-coordinate guard or loss in direction length is needed.
-/

@[expose] public section
noncomputable section

open MeasureTheory Submodule
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Pair

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- Fresh and frozen vectors make a measurable test on the full cylinder space. -/
theorem measurable_pair (J : E ≃ₗᵢ[ℝ] E) (u v : E) :
    Measurable fun L : E → E ↦ |⟪J (L u), L v⟫| := by
  simpa only [Real.norm_eq_abs, Function.comp_apply] using
    (Measurable.inner (𝕜 := ℝ) (J.continuous.measurable.comp (measurable_pi_apply (X := fun _ : E ↦ E) u))
      (measurable_pi_apply (X := fun _ : E ↦ E) v)).norm

/-- One-pair lower bound on every real space of even dimension at least four. -/
theorem one_pair {n : ℕ} (hn : 2 ≤ n) (hE : Module.finrank ℝ E = 2*n)
    (J : E ≃ₗᵢ[ℝ] E) (hJ : ∀ x, ⟪J x, x⟫ = 0)
    {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (huv : ⟪u, v⟫ = 0)
    {b t : ℝ} (hb : 0 < b) (hbt : b < t) (ht : t < 1) :
    (t^2-b^2)/2 * (1-t^2)^n ≤
      (orthogonalHaar E).real {R | b ≤ |⟪J (R u), R v⟫|} := by
  let K := ℝ ∙ u
  let x : Kᗮ := ⟨v, Submodule.mem_orthogonal_singleton_iff_inner_right.mpr huv⟩
  have hx : ‖x‖ = 1 := hv
  let P := (Set.univ : Set (E → E))
  let Q := {L : E → E | b ≤ |⟪J (L u), L v⟫|}
  have hQ : MeasurableSet Q := measurableSet_le measurable_const (measurable_pair J u v)
  have hdim := K.finrank_add_finrank_orthogonal
  have hk : Module.finrank ℝ K = 1 := finrank_span_singleton
    (norm_ne_zero_iff.mp (hu.trans_ne one_ne_zero))
  have hP : mass P = 1 := by simp [mass, P]
  change _ ≤ mass Q
  refine le_trans (b := ((t^2-b^2)/2 * (1-t^2)^n) * mass P) (by rw [hP, mul_one]) ?_
  refine gain (P := P) x MeasurableSet.univ hQ ?_
  intro R _
  have hor : R.symm (J (R u)) ∈ Kᗮ := by
    apply Submodule.mem_orthogonal_singleton_iff_inner_left.mpr
    exact (R.symm.inner_map_eq_flip (J (R u)) u).trans (hJ (R u))
  let w : Kᗮ := ⟨R.symm (J (R u)), hor⟩
  have hw : ‖w‖ = 1 := by
    change ‖R.symm (J (R u))‖ = 1
    simp only [LinearIsometryEquiv.norm_map, hu]
  refine (cap_mass (n := n) x hx (by omega) (by omega) hb hb hbt ht
    (w := w) (by rw [hw, mul_one])).trans (measureReal_mono ?_)
  intro S hS
  let y := S.symm x
  have hx' : columnReflection x y v = (y : E) :=
    columnReflection_send (v := x) (y := y) (S.symm.norm_map x).symm
  have hu' := columnReflection_fixed x y u (Submodule.mem_span_singleton_self u)
  change b ≤ |⟪J (R (columnReflection x y u)), R (columnReflection x y v)⟫|
  have he : ⟪w, y⟫ = ⟪J (R u), R (y : E)⟫ := R.symm.inner_map_eq_flip _ _
  rw [hu', hx', ← he]
  exact hS

end SYK.Pair
