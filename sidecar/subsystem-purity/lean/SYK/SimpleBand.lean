module

public import SYK.SimpleEven
public import SYK.Band

/-!
# Ordered events, positive-parity spectrum and the Atlas closed band

These identities are pointwise, including spectral collisions. For Borel
measurability the energy is the continuous ordered eigenvalue. No samplewise
choice of a normalized eigenvector enters an event.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Set MeasureTheory

namespace SYK

variable {m n : ℕ}

theorem orderedStates_subset_allStates (n : ℕ) (i : Fin (Fintype.card (EvenSpin n)))
    (J : Quartet n → ℝ) : orderedStates n i J ⊆ allStates n J :=
  fun _ hu => ⟨hu.1, hu.2.1, _, hu.2.2⟩

theorem allStates_eq_iUnion_orderedStates (n : ℕ) (J : Quartet n → ℝ) :
    allStates n J = ⋃ i, orderedStates n i J := by
  refine Subset.antisymm ?_ (iUnion_subset (fun i => orderedStates_subset_allStates n i J))
  rintro ψ ⟨hu,hp,E,he⟩
  obtain ⟨i,hi⟩ := exists_orderedEnergy_eq hu hp he
  exact mem_iUnion.mpr ⟨i,hu,hp,by rw [hi,he]⟩

theorem mem_bandStates_iff_ordered {J : Quartet n → ℝ} {ψ : Spin n → ℂ} :
    ψ ∈ bandStates n J ↔
      ∃ i, orderedEnergy n i J ∈ Icc (-1) 1 ∧ ψ ∈ orderedStates n i J := by
  constructor
  · rintro ⟨hu,hp,E,hE,he⟩
    obtain ⟨i,hi⟩ := exists_orderedEnergy_eq hu hp he
    exact ⟨i, hi.symm ▸ hE, hu, hp, by rw [hi, he]⟩
  · rintro ⟨i,hi,hu,hp,he⟩
    exact ⟨hu,hp,_,hi,he⟩

/-- The empty-band condition does not discard an eigenvalue on a closed endpoint. -/
theorem bandStates_nonempty_iff_ordered {J : Quartet n → ℝ} :
    (bandStates n J).Nonempty ↔ ∃ i, orderedEnergy n i J ∈ Icc (-1) 1 := by
  constructor
  · rintro ⟨ψ,hψ⟩
    obtain ⟨i,hi,_⟩ := mem_bandStates_iff_ordered.mp hψ
    exact ⟨i,hi⟩
  · rintro ⟨i,hi⟩
    obtain ⟨ψ,hψ⟩ := orderedStates_nonempty n i J
    exact ⟨ψ, mem_bandStates_iff_ordered.mpr ⟨i,hi,hψ⟩⟩

theorem measurableSet_exists_ordered_gt (i : Fin (Fintype.card (EvenSpin n)))
    {f : (Spin n → ℂ) → ℝ} (hf : Continuous f) (t : ℝ) :
    MeasurableSet {J | ∃ ψ ∈ orderedStates n i J, t < f ψ} := by
  have he : {J | ∃ ψ ∈ orderedStates n i J, t < f ψ} =
      {J | ∃ ψ ∈ allStates n J,
        (hamiltonian n J).mulVec ψ = (orderedEnergy n i J : ℂ) • ψ ∧ t < f ψ} := by
    ext J
    constructor
    · rintro ⟨ψ,hψ,hfψ⟩
      exact ⟨ψ, orderedStates_subset_allStates n i J hψ, hψ.2.2, hfψ⟩
    · rintro ⟨ψ,hψ,he,hfψ⟩
      exact ⟨ψ, ⟨hψ.1,hψ.2.1,he⟩, hfψ⟩
  rw [he]
  exact measurableSet_exists_eigen_gt (measurable_orderedEnergy n i) hf t

/-- The full-spectrum purity event is an exact finite union of the ordered
events for every sample and every dimension with a genuine subsystem. -/
theorem fullPurityBad_eq_iUnion_ordered (h : m < n) (r : ℝ) :
    fullPurityBad m n r =
      ⋃ i, {J | ∃ ψ ∈ orderedStates n i J, r < localPurity m n h.le ψ} := by
  ext J
  constructor
  · rintro ⟨_,ψ,hψ,hbad⟩
    rw [allStates_eq_iUnion_orderedStates] at hψ
    obtain ⟨i,hi⟩ := mem_iUnion.mp hψ
    exact mem_iUnion.mpr ⟨i,ψ,hi,hbad⟩
  · intro hJ
    obtain ⟨i,ψ,hi,hbad⟩ := mem_iUnion.mp hJ
    exact ⟨h,ψ,orderedStates_subset_allStates n i J hi,hbad⟩

/-- The full rank-one matrix forgets the eigenvector phase. -/
theorem vecMulVec_smul_phase {c : ℂ} (hc : ‖c‖ = 1) (ψ : Spin n → ℂ) :
    Matrix.vecMulVec (c • ψ) (star (c • ψ)) = Matrix.vecMulVec ψ (star ψ) := by
  have hu : c * star c = 1 := by
    rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq, hc, one_pow,
      Complex.ofReal_one]
  apply Matrix.ext
  intro x y
  simp only [Matrix.vecMulVec_apply, Pi.smul_apply, Pi.star_apply, smul_eq_mul, star_mul]
  calc
    (c * ψ x) * (star (ψ y) * star c) = (c * star c) * (ψ x * star (ψ y)) := by ac_rfl
    _ = _ := by rw [hu, one_mul]

theorem marginal_smul_phase (h : m ≤ n) {c : ℂ} (hc : ‖c‖ = 1) (ψ : Spin n → ℂ) :
    marginal m n h (c • ψ) = marginal m n h ψ := by
  rw [marginal_eq_reduceSpin, marginal_eq_reduceSpin, vecMulVec_smul_phase hc]

theorem defect_smul_phase (h : m ≤ n) {c : ℂ} (hc : ‖c‖ = 1) (ψ : Spin n → ℂ) :
    defect m n h (c • ψ) = defect m n h ψ := by
  unfold defect
  rw [marginal_smul_phase h hc]

theorem localPurity_smul_phase (h : m ≤ n) {c : ℂ} (hc : ‖c‖ = 1) (ψ : Spin n → ℂ) :
    localPurity m n h (c • ψ) = localPurity m n h ψ := by
  unfold localPurity
  rw [marginal_smul_phase h hc]

end SYK
