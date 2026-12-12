module

public import SYK.PairOneVacuum
public import SYK.VacuumMaximum

/-!
# Exact finite-size probability in one mode

After fixing one column, the vacuum covariance with its partner is a
coordinate of the uniform real sphere of dimension `2*n-2` in the
`2*n-1` dimensional complement. Squaring gives the beta parameter
`(1/2,n-1)`. No restriction on the threshold is needed.
-/

@[expose] public section

noncomputable section

open MeasureTheory ProbabilityTheory Submodule Set
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

/-- Square of a skew pairing under orthogonal Haar measure, evaluated on
any Borel set. The complex structure is fixed before drawing the frame. -/
theorem Pair.skew_square_law {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
    {n : ℕ} (hn : 2 ≤ n) (hE : Module.finrank ℝ E = 2*n)
    (J : E ≃ₗᵢ[ℝ] E) (hJ : ∀ x, ⟪J x, x⟫ = 0)
    {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (huv : ⟪u, v⟫ = 0)
    {A : Set ℝ} (hA : MeasurableSet A) :
    (orthogonalHaar E).real {R | ⟪J (R u), R v⟫^2 ∈ A} =
      (betaMeasure (1/2) ((n:ℝ)-1)).real A := by
  let K := ℝ ∙ u
  let x : Kᗮ := ⟨v, Submodule.mem_orthogonal_singleton_iff_inner_right.mpr huv⟩
  have hx : ‖x‖ = 1 := hv
  have hdim := K.finrank_add_finrank_orthogonal
  have hk : Module.finrank ℝ K = 1 := finrank_span_singleton
    (norm_ne_zero_iff.mp (hu.trans_ne one_ne_zero))
  have hd : 2 ≤ Module.finrank ℝ Kᗮ := by omega
  have hdimℝ : ((Module.finrank ℝ Kᗮ : ℝ)-1)/2 = (n:ℝ)-1 := by
    have h : 1 + (Module.finrank ℝ Kᗮ : ℝ) = 2*(n:ℝ) := by
      exact_mod_cast (show 1 + Module.finrank ℝ Kᗮ = 2*n by omega)
    linarith
  let Q := {L : E → E | ⟪J (L u), L v⟫^2 ∈ A}
  have hq : Measurable (fun L : E → E ↦ ⟪J (L u), L v⟫) :=
    Measurable.inner (𝕜 := ℝ) (J.continuous.measurable.comp (measurable_pi_apply (X := fun _ : E => E) u))
      (measurable_pi_apply (X := fun _ : E => E) v)
  have hQ : MeasurableSet Q := (hq.pow_const 2) hA
  let T : (Kᗮ ≃ₗᵢ[ℝ] Kᗮ) → E ≃ₗᵢ[ℝ] E := fun S ↦ columnReflection x (S.symm x)
  have hT : ∀ z, Measurable fun S ↦ T S z :=
    measurable_columnReflection x (haar_measurable_direction x)
  have hsec (R : E ≃ₗᵢ[ℝ] E) :
      (orthogonalHaar Kᗮ).real {S | (fun z ↦ R (T S z)) ∈ Q} =
        (betaMeasure (1/2) ((n:ℝ)-1)).real A := by
    have hor : R.symm (J (R u)) ∈ Kᗮ := by
      apply Submodule.mem_orthogonal_singleton_iff_inner_left.mpr
      exact (R.symm.inner_map_eq_flip (J (R u)) u).trans (hJ (R u))
    let w : Kᗮ := ⟨R.symm (J (R u)), hor⟩
    have hw : ‖w‖ = 1 := by
      change ‖R.symm (J (R u))‖ = 1
      simp only [LinearIsometryEquiv.norm_map, hu]
    have hbeta := sphere_inner_sq_law (orthogonalHaar Kᗮ) _
      (haar_measurable_direction x) (fun S ↦ (S.symm.norm_map x).trans hx)
      (haar_radial x) hd hw
    rw [hdimℝ] at hbeta
    have he : {S | (fun z ↦ R (T S z)) ∈ Q} =
        (fun S : Kᗮ ≃ₗᵢ[ℝ] Kᗮ ↦ ⟪w, S.symm x⟫^2) ⁻¹' A := by
      ext S
      have hfix : T S u = u :=
        columnReflection_fixed x (S.symm x) u (Submodule.mem_span_singleton_self u)
      have hsend : T S v = (S.symm x : E) :=
        columnReflection_send (v := x) (y := S.symm x) (S.symm.norm_map x).symm
      have heq : ⟪w, S.symm x⟫ = ⟪J (R u), R (S.symm x : E)⟫ :=
        R.symm.inner_map_eq_flip _ _
      change ⟪J (R (T S u)), R (T S v)⟫^2 ∈ A ↔ ⟪w, S.symm x⟫^2 ∈ A
      rw [hfix, hsend, heq]
    rw [he, ← hbeta]
    simp only [Measure.real, Measure.map_apply
      (((haar_measurable_direction x).const_inner (𝕜 := ℝ) (c := w)).pow_const 2) hA]
  change (orthogonalHaar E).real {R | (fun z ↦ R z) ∈ Q} = _
  rw [(haar_rightFrame E).independent_sections haar_measurable_apply (orthogonalHaar Kᗮ) hT hQ]
  simp_rw [hsec]
  simp

/-- Probability of the one-mode vacuum event for the actual Atlas prefix. -/
theorem vacuum_one_tail_beta {n : ℕ} (hn : 2 ≤ n) (r : ℝ) :
    (frameLaw n).real {R | r < samplePurity 1 n (Pair.vacuumState n) R} =
      (betaMeasure (1/2) ((n:ℝ)-1)).real (Set.Ioi (r-1)) := by
  have h : 1 ≤ n := by omega
  let X : Fin 2 → V n := Pair.input h
  have hx : Orthonormal ℝ X := Pair.input_orthonormal h
  have hs := Pair.skew_square_law hn (Pair.input_dimension n) (vacuumDirection n)
    vacuumDirection_orthogonal (hx.1 0) (hx.1 1) (hx.2 (by decide : (0 : Fin 2) ≠ 1))
    (A := Set.Ioi (r-1)) measurableSet_Ioi
  refine Eq.trans ?_ hs
  apply congrArg ((frameLaw n).real)
  ext R
  change r < samplePurity 1 n (Pair.vacuumState n) R ↔
    r-1 < ⟪vacuumDirection n (R (X 0)), R (X 1)⟫^2
  have hD : samplePurity 1 n (Pair.vacuumState n) R =
      1 + ⟪vacuumDirection n (R (X 0)), R (X 1)⟫^2 :=
    (Pair.vacuum_formula h R).trans
      (vacuum_one_purity (fun i ↦ R (X i)) (hx.comp_linearIsometryEquiv R))
  rw [hD]
  constructor <;> intro hf <;> linarith only [hf]

/-- The entire worst one-mode tail over arbitrary mixed inputs, exactly at
finite size. This supremum is outside the Haar probability. -/
theorem one_mode_sup_beta {n : ℕ} (hn : 2 ≤ n) (r : ℝ) :
    supPurityProbability (frameLaw n) (samplePurity 1 n) r =
      (betaMeasure (1/2) ((n:ℝ)-1)).real (Set.Ioi (r-1)) := by
  have h : 1 ≤ n := by omega
  rw [vacuum_attains_one_purity n h r]
  simpa only [samplePurity_of_le h, Pair.vacuumState] using vacuum_one_tail_beta hn r

end SYK
