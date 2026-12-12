module

public import SYK.Marginal
public import Mathlib.Topology.Maps.Proper.Basic
public import Mathlib.Topology.Order.Compact
public import Mathlib.MeasureTheory.Constructions.BorelSpace.Order
public import Mathlib.Analysis.Normed.Module.FiniteDimension

/-!
# Quantification over the whole closed central band

The graph argument retains *all* normalized positive-parity eigenvectors
of a degenerate eigenvalue. It does not require almost-sure simplicity.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Set
open scoped BigOperators

namespace SYK

variable {m n : ℕ}

/-- Projecting an existential quantifier restricted to a compact set preserves closedness. -/
theorem isClosed_exists_compact {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
    {K : Set Y} (hK : IsCompact K) {P : X → Y → Prop}
    (hP : IsClosed {p : X × Y | P p.1 p.2}) : IsClosed {x | ∃ y ∈ K, P x y} := by
  let : CompactSpace K := isCompact_iff_compactSpace.mp hK
  have hclosed : IsClosed {p : X × K | P p.1 p.2.val} :=
    hP.preimage (continuous_fst.prodMk (continuous_subtypeVal.comp continuous_snd))
  have heq : Prod.fst '' {p : X × K | P p.1 p.2.val} = {x | ∃ y ∈ K, P x y} := by
    ext x
    constructor
    · rintro ⟨⟨u, y⟩, hp, rfl⟩
      exact ⟨y, y.property, hp⟩
    · rintro ⟨y, hy, hp⟩
      exact ⟨(x, ⟨y, hy⟩), hp, rfl⟩
  rw [← heq]
  exact isClosedMap_fst_of_compactSpace _ hclosed

/-- The product space of coupling coordinates has its ordinary finite product topology. -/
theorem continuous_atlas_hamiltonian (n : ℕ) : Continuous (hamiltonian n) := by
  classical
  let V : Quartet n → Matrix (Spin n) (Spin n) ℂ := fun a ↦
    majorana n (a.val 0) * majorana n (a.val 1) *
      majorana n (a.val 2) * majorana n (a.val 3)
  have hc : Continuous (fun J : Quartet n → ℝ ↦
      ∑ a : Quartet n, (J a : ℂ) • V a) :=
    continuous_finsetSum _ fun a _ ↦
      (Complex.continuous_ofReal.comp (continuous_apply a)).smul (continuous_const (y := V a))
  exact (continuous_const (X := Quartet n → ℝ)
    (y := -(Real.sqrt ((2*n).choose 4 : ℝ))⁻¹)).smul hc

/-- A unit vector in the Atlas normalization lies in the compact sup-norm ball. -/
theorem normalized_mem_closedBall {ψ : Spin n → ℂ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1) :
    ψ ∈ Metric.closedBall (0 : Spin n → ℂ) 1 := by
  rw [Metric.mem_closedBall, dist_zero_right, pi_norm_le_iff_of_nonneg zero_le_one]
  intro w
  rw [← sq_le_one_iff₀ (norm_nonneg _), Complex.sq_norm, ← hψ]
  exact Finset.single_le_sum (f := fun u ↦ Complex.normSq (ψ u))
    (fun _ _ ↦ Complex.normSq_nonneg _) (Finset.mem_univ w)

/-- All positive-parity unit eigenvectors with arbitrary real energy, including
every vector in a degenerate eigenspace. -/
def allStates (n : ℕ) (J : Quartet n → ℝ) : Set (Spin n → ℂ) :=
  {ψ | (∑ w, Complex.normSq (ψ w)) = 1 ∧
    (∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) ∧
    ∃ E : ℝ, (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ}

/-- The unrestricted purity event in (25). The finite initial segment with
too few spins is excluded here, as distinct from the Atlas worst-defect convention. -/
def fullPurityBad (m n : ℕ) (r : ℝ) : Set (Quartet n → ℝ) :=
  {J | ∃ h : m < n, ∃ ψ ∈ allStates n J, localPurity m n h.le ψ > r}

/-- For a normalized eigenvector the energy is recovered without a choice of phase. -/
def energyMean (n : ℕ) (J : Quartet n → ℝ) (ψ : Spin n → ℂ) : ℝ :=
  (∑ w, (hamiltonian n J).mulVec ψ w * star (ψ w)).re

theorem continuous_energyMean (n : ℕ) :
    Continuous (fun p : (Quartet n → ℝ) × (Spin n → ℂ) ↦ energyMean n p.1 p.2) := by
  have hm := ((continuous_atlas_hamiltonian n).comp
    (continuous_fst (Y := Spin n → ℂ))).matrix_mulVec continuous_snd
  exact Complex.continuous_re.comp (continuous_finsetSum _ fun w _ ↦
    ((continuous_apply w).comp hm).mul ((continuous_apply w).comp continuous_snd).star)

theorem energyMean_eq {J : Quartet n → ℝ} {ψ : Spin n → ℂ} {E : ℝ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1)
    (hE : (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ) :
    energyMean n J ψ = E := by
  rw [energyMean, hE]
  simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, Complex.star_def, Complex.mul_conj,
    ← Finset.mul_sum, ← Complex.ofReal_sum, hψ, Complex.ofReal_one, mul_one, Complex.ofReal_re]

theorem mem_allStates_iff (J : Quartet n → ℝ) (ψ : Spin n → ℂ) :
    ψ ∈ allStates n J ↔
      (∑ w, Complex.normSq (ψ w)) = 1 ∧
      (∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) ∧
      (hamiltonian n J).mulVec ψ = (energyMean n J ψ : ℂ) • ψ := by
  constructor
  · rintro ⟨hn, hp, E, he⟩
    exact ⟨hn, hp, by rw [energyMean_eq hn he, he]⟩
  · rintro ⟨hn, hp, he⟩
    exact ⟨hn, hp, _, he⟩

theorem mem_bandStates_iff (J : Quartet n → ℝ) (ψ : Spin n → ℂ) :
    ψ ∈ bandStates n J ↔ ψ ∈ allStates n J ∧ energyMean n J ψ ∈ Set.Icc (-1 : ℝ) 1 := by
  constructor
  · rintro ⟨hn, hp, E, hE, he⟩
    exact ⟨⟨hn, hp, E, he⟩, by rwa [energyMean_eq hn he]⟩
  · rintro ⟨hs, hE⟩
    obtain ⟨hn, hp, he⟩ := (mem_allStates_iff J ψ).mp hs
    exact ⟨hn, hp, _, hE, he⟩

theorem bandStates_subset_allStates (n : ℕ) (J : Quartet n → ℝ) :
    bandStates n J ⊆ allStates n J :=
  fun ψ hp ↦ ((mem_bandStates_iff J ψ).mp hp).1

/-- This closed graph ranges over the full spectrum, with no energy cutoff. -/
theorem isClosed_allGraph (n : ℕ) :
    IsClosed {p : (Quartet n → ℝ) × (Spin n → ℂ) | p.2 ∈ allStates n p.1} := by
  simp_rw [mem_allStates_iff]
  rw [Set.ofPred_and, Set.ofPred_and, Set.ofPred_forall]
  refine IsClosed.inter (isClosed_eq ?_ continuous_const) (IsClosed.inter ?_ ?_)
  · exact continuous_finsetSum _ fun w _ ↦ Complex.continuous_normSq.comp
      ((continuous_apply w).comp continuous_snd)
  · exact isClosed_iInter fun w ↦ isClosed_eq
      (continuous_const.mul ((continuous_apply w).comp continuous_snd))
      ((continuous_apply w).comp continuous_snd)
  · exact isClosed_eq (((continuous_atlas_hamiltonian n).comp continuous_fst).matrix_mulVec
      continuous_snd) ((Complex.continuous_ofReal.comp (continuous_energyMean n)).smul
      continuous_snd)

/-- The original closed interval includes both endpoints. -/
theorem isClosed_bandGraph (n : ℕ) :
    IsClosed {p : (Quartet n → ℝ) × (Spin n → ℂ) | p.2 ∈ bandStates n p.1} := by
  simp_rw [mem_bandStates_iff]
  exact (isClosed_allGraph n).inter (isClosed_Icc.preimage (continuous_energyMean n))

theorem isCompact_allStates (n : ℕ) (J : Quartet n → ℝ) : IsCompact (allStates n J) :=
  (isCompact_closedBall (0 : Spin n → ℂ) 1).of_isClosed_subset
    ((isClosed_allGraph n).preimage (continuous_const.prodMk continuous_id))
    fun _ hψ ↦ normalized_mem_closedBall hψ.1

theorem isCompact_bandStates (n : ℕ) (J : Quartet n → ℝ) : IsCompact (bandStates n J) :=
  (isCompact_closedBall (0 : Spin n → ℂ) 1).of_isClosed_subset
    ((isClosed_bandGraph n).preimage (continuous_const.prodMk continuous_id))
    fun _ hψ ↦ normalized_mem_closedBall hψ.1

private theorem isClosed_exists_state {X : Type*} [TopologicalSpace X]
    {S : X → Set (Spin n → ℂ)} (hS : IsClosed {p : X × (Spin n → ℂ) | p.2 ∈ S p.1})
    (hn : ∀ J, ∀ ψ ∈ S J, (∑ w, Complex.normSq (ψ w)) = 1)
    {K : Set (Spin n → ℂ)} (hK : IsClosed K) :
    IsClosed {J | ∃ ψ ∈ S J, ψ ∈ K} := by
  have hc : IsClosed {J | ∃ ψ ∈ Metric.closedBall (0 : Spin n → ℂ) 1,
      ψ ∈ S J ∧ ψ ∈ K} :=
    isClosed_exists_compact (P := fun J ψ ↦ ψ ∈ S J ∧ ψ ∈ K) (isCompact_closedBall _ _)
      (hS.inter (hK.preimage continuous_snd))
  have heq : {J | ∃ ψ ∈ Metric.closedBall (0 : Spin n → ℂ) 1,
      ψ ∈ S J ∧ ψ ∈ K} = {J | ∃ ψ ∈ S J, ψ ∈ K} := by
    ext J
    constructor
    · rintro ⟨ψ, _, hp, hψ⟩
      exact ⟨ψ, hp, hψ⟩
    · rintro ⟨ψ, hp, hψ⟩
      exact ⟨ψ, normalized_mem_closedBall (hn J ψ hp), hp, hψ⟩
  rwa [heq] at hc

/-- Closed extra constraints on the state are allowed before projecting to the disorder. -/
theorem isClosed_exists_band (n : ℕ) {K : Set (Spin n → ℂ)} (hK : IsClosed K) :
    IsClosed {J | ∃ ψ ∈ bandStates n J, ψ ∈ K} :=
  isClosed_exists_state (S := bandStates n) (isClosed_bandGraph n) (fun _ _ hp ↦ hp.1) hK

theorem isClosed_exists_all (n : ℕ) {K : Set (Spin n → ℂ)} (hK : IsClosed K) :
    IsClosed {J | ∃ ψ ∈ allStates n J, ψ ∈ K} :=
  isClosed_exists_state (S := allStates n) (isClosed_allGraph n) (fun _ _ hp ↦ hp.1) hK

theorem isClosed_band_nonempty (n : ℕ) :
    IsClosed {J | (bandStates n J).Nonempty} := by
  simpa only [Set.mem_univ, and_true, Set.nonempty_def] using
    (isClosed_exists_band n (K := Set.univ) isClosed_univ)

theorem measurableSet_empty_band (n : ℕ) :
    MeasurableSet {J | ¬(bandStates n J).Nonempty} :=
  (isClosed_band_nonempty n).measurableSet.compl

/-- Strict exceedance is a countable union of projected closed superlevels. -/
private theorem measurableSet_exists_state_gt {X : Type*} [TopologicalSpace X]
    [MeasurableSpace X] [OpensMeasurableSpace X] {S : X → Set (Spin n → ℂ)}
    (hc : ∀ {K : Set (Spin n → ℂ)}, IsClosed K → IsClosed {J | ∃ ψ ∈ S J, ψ ∈ K})
    {f : (Spin n → ℂ) → ℝ} (hf : Continuous f) (t : ℝ) :
    MeasurableSet {J | ∃ ψ ∈ S J, t < f ψ} := by
  have heq : {J | ∃ ψ ∈ S J, t < f ψ} =
      ⋃ q : {q : ℚ // t < (q : ℝ)}, {J | ∃ ψ ∈ S J, (q.val : ℝ) ≤ f ψ} := by
    ext J
    constructor
    · rintro ⟨ψ, hψ, hp⟩
      obtain ⟨q, htq, hq⟩ := exists_rat_btwn hp
      exact mem_iUnion.mpr ⟨⟨q, htq⟩, ψ, hψ, hq.le⟩
    · intro h
      obtain ⟨q, ψ, hψ, hp⟩ := mem_iUnion.mp h
      exact ⟨ψ, hψ, q.property.trans_le hp⟩
  rw [heq]
  exact MeasurableSet.iUnion fun q ↦
    (hc (K := {ψ | (q.val : ℝ) ≤ f ψ})
      (isClosed_le continuous_const hf)).measurableSet

theorem measurableSet_exists_band_gt {f : (Spin n → ℂ) → ℝ} (hf : Continuous f) (t : ℝ) :
    MeasurableSet {J | ∃ ψ ∈ bandStates n J, t < f ψ} :=
  measurableSet_exists_state_gt (S := bandStates n) (isClosed_exists_band n) hf t

theorem measurableSet_exists_all_gt {f : (Spin n → ℂ) → ℝ} (hf : Continuous f) (t : ℝ) :
    MeasurableSet {J | ∃ ψ ∈ allStates n J, t < f ψ} :=
  measurableSet_exists_state_gt (S := allStates n) (isClosed_exists_all n) hf t

/-- Test all eigenstates at *any* measurable real energy. We first project over the
compact set of possible spin vectors in `(J, E, ψ)`, then pull the resulting
Borel subset of `(J, E)` back along `J ↦ (J, level J)`. -/
theorem measurableSet_exists_eigen_gt {level : (Quartet n → ℝ) → ℝ} (hlevel : Measurable level)
    {f : (Spin n → ℂ) → ℝ} (hf : Continuous f) (t : ℝ) :
    MeasurableSet {J | ∃ ψ ∈ allStates n J,
      (hamiltonian n J).mulVec ψ = (level J : ℂ) • ψ ∧ t < f ψ} := by
  let S : ((Quartet n → ℝ) × ℝ) → Set (Spin n → ℂ) := fun q ↦
    {ψ | ψ ∈ allStates n q.1 ∧ (hamiltonian n q.1).mulVec ψ = (q.2 : ℂ) • ψ}
  have hg : IsClosed {p : ((Quartet n → ℝ) × ℝ) × (Spin n → ℂ) | p.2 ∈ S p.1} :=
    ((isClosed_allGraph n).preimage
      ((continuous_fst.comp continuous_fst).prodMk continuous_snd)).inter
        (isClosed_eq (((continuous_atlas_hamiltonian n).comp
          (continuous_fst.comp continuous_fst)).matrix_mulVec continuous_snd)
          ((Complex.continuous_ofReal.comp (continuous_snd.comp continuous_fst)).smul
            continuous_snd))
  have hbad : MeasurableSet {q | ∃ ψ ∈ S q, t < f ψ} :=
    measurableSet_exists_state_gt (S := S)
      (fun hK ↦ isClosed_exists_state (S := S) hg (fun _ _ hp ↦ hp.1.1) hK) hf t
  have hpre := hbad.preimage (measurable_id.prodMk hlevel)
  have heq : (fun J ↦ (J, level J)) ⁻¹' {q | ∃ ψ ∈ S q, t < f ψ} =
      {J | ∃ ψ ∈ allStates n J,
        (hamiltonian n J).mulVec ψ = (level J : ℂ) • ψ ∧ t < f ψ} := by
    ext J
    constructor
    · rintro ⟨ψ, ⟨hs, he⟩, hx⟩
      exact ⟨ψ, hs, he, hx⟩
    · rintro ⟨ψ, hs, he, hx⟩
      exact ⟨ψ, ⟨hs, he⟩, hx⟩
  rw [← heq]
  exact hpre

/-- Full-spectrum strict exceedance is equivalent to the supremum formulation
on a nonempty spectrum, with no restriction to a chosen eigenbasis. -/
theorem mem_fullPurityBad_iff_lt_sSup (h : m < n) {J : Quartet n → ℝ}
    (hne : (allStates n J).Nonempty) (r : ℝ) :
    J ∈ fullPurityBad m n r ↔
      r < sSup ((localPurity m n h.le) '' allStates n J) := by
  rw [lt_csSup_iff ((isCompact_allStates n J).image
    (continuous_localPurity h.le)).bddAbove (hne.image _), Set.exists_mem_image]
  exact ⟨fun ⟨_, hp⟩ ↦ hp, fun hp ↦ ⟨h, hp⟩⟩

theorem measurableSet_fullPurityBad (m n : ℕ) (r : ℝ) :
    MeasurableSet (fullPurityBad m n r) := by
  by_cases h : m < n
  · have heq : fullPurityBad m n r =
        {J | ∃ ψ ∈ allStates n J, r < localPurity m n h.le ψ} := by
      ext J
      exact ⟨fun ⟨_, hp⟩ ↦ hp, fun hp ↦ ⟨h, hp⟩⟩
    rw [heq]
    exact measurableSet_exists_all_gt (continuous_localPurity h.le) r
  · have heq : fullPurityBad m n r = ∅ := by
      ext J
      exact ⟨fun ⟨hm, _⟩ ↦ (h hm).elim, fun hj ↦ False.elim hj⟩
    rw [heq]
    exact MeasurableSet.empty

/-- Compactness shows that the Atlas supremum is attained whenever the band is nonempty. -/
theorem exists_worstDefect (h : m < n) {J : Quartet n → ℝ}
    (hne : (bandStates n J).Nonempty) :
    ∃ ψ ∈ bandStates n J, defect m n h.le ψ = worstDefect m n J := by
  classical
  rw [worstDefect, dite_eq_left h, ite_eq_left hne]
  exact ((isCompact_bandStates n J).image (continuous_defect h.le)).sSup_mem (hne.image _)

/-- Exact event decomposition with the original empty-band value, including `t = 2`. -/
theorem lt_worstDefect_iff (h : m < n) (J : Quartet n → ℝ) (t : ℝ) :
    t < worstDefect m n J ↔ (¬(bandStates n J).Nonempty ∧ t < 2) ∨
      ∃ ψ ∈ bandStates n J, t < defect m n h.le ψ := by
  classical
  rw [worstDefect, dite_eq_left h]
  by_cases hne : (bandStates n J).Nonempty
  · rw [ite_eq_left hne, lt_csSup_iff ((isCompact_bandStates n J).image
      (continuous_defect h.le)).bddAbove (hne.image _)]
    simp only [hne, not_true_eq_false, false_and, false_or, Set.exists_mem_image]
  · rw [ite_eq_right hne, or_iff_left (by rintro ⟨ψ, hψ, -⟩; exact hne ⟨ψ, hψ⟩), and_iff_right hne]

theorem measurable_worstDefect (m n : ℕ) : Measurable (worstDefect m n) := by
  by_cases h : m < n
  · refine measurable_of_Ioi fun t ↦ ?_
    change MeasurableSet {J | t < worstDefect m n J}
    simp_rw [lt_worstDefect_iff h]
    exact ((measurableSet_empty_band n).inter (MeasurableSet.const (t < 2))).union
      (measurableSet_exists_band_gt (continuous_defect h.le) t)
  · have heq : worstDefect m n = fun _ ↦ (2 : ℝ) := by
      funext J
      rw [worstDefect, dite_eq_right h]
    rw [heq]
    exact measurable_const

/-- A trace-norm exceedance forces a purity exceedance unless the band is empty. -/
theorem band_bad_subset (h : m < n) {t r : ℝ} (ht : 0 ≤ t) (hr : r ≤ t ^ 2 + 1) :
    {J | worstDefect m n J > t} ⊆
      {J | ¬(bandStates n J).Nonempty} ∪
      {J | ∃ ψ ∈ bandStates n J, localPurity m n h.le ψ > r} := by
  intro J hJ
  rcases (lt_worstDefect_iff h J t).mp hJ with ⟨he, -⟩ | ⟨ψ, hψ, hx⟩
  · exact Or.inl he
  · refine Or.inr ⟨ψ, hψ, hr.trans_lt ?_⟩
    exact (lt_sub_iff_add_lt.mp ((sq_lt_sq₀ ht (ht.trans hx.le)).mpr hx |>.trans_le
      (defect_sq_le_localPurity_sub_one h.le hψ.1)))

/-- Event inclusion for the full spectrum. Empty bands remain charged separately. -/
theorem band_bad_subset_full (h : m < n) {t r : ℝ} (ht : 0 ≤ t) (hr : r ≤ t ^ 2 + 1) :
    {J | worstDefect m n J > t} ⊆
      {J | ¬(bandStates n J).Nonempty} ∪ fullPurityBad m n r := by
  intro J hJ
  rcases band_bad_subset h ht hr hJ with he | ⟨ψ, hψ, hx⟩
  · exact Or.inl he
  · exact Or.inr ⟨h, ψ, bandStates_subset_allStates n J hψ, hx⟩

open Matrix
open scoped ComplexOrder MatrixOrder

/-- For any trace-one positive matrix, the unnormalized purity is at most one. -/
theorem trace_sq_le_one_of_density {ι : Type*} [Fintype ι] [DecidableEq ι] {A : Matrix ι ι ℂ}
    (hA : A.PosSemidef) (htr : A.trace = 1) : (A * A).trace.re ≤ 1 := by
  have hsum : ∑ i, hA.1.eigenvalues i = 1 := by
    simpa only [Complex.re_sum, RCLike.ofReal_eq_complex_ofReal, Complex.ofReal_re, Complex.one_re]
      using congrArg Complex.re (hA.1.trace_eq_sum_eigenvalues.symm.trans htr)
  have heq : (A * A).trace.re = ∑ i, hA.1.eigenvalues i ^ 2 := by
    conv_lhs =>
      rw [hA.1.spectral_theorem, ← map_mul, diagonal_mul_diagonal, Unitary.conjStarAlgAut_apply,
        trace_mul_cycle, Unitary.coe_star_mul_self, one_mul, trace_diagonal]
    simp only [Function.comp_apply, Complex.re_sum, RCLike.ofReal_eq_complex_ofReal,
      ← Complex.ofReal_mul, Complex.ofReal_re, sq]
  rw [heq]
  refine le_trans (Finset.sum_le_sum ?_) hsum.le
  intro i hi
  have hnonneg := hA.eigenvalues_nonneg i
  have hle : hA.1.eigenvalues i ≤ 1 :=
    (Finset.single_le_sum (f := hA.1.eigenvalues) (fun j _ ↦ hA.eigenvalues_nonneg j) hi).trans
      hsum.le
  rw [sq]
  exact mul_le_of_le_one_right hnonneg hle

/-- The fixed normalization in the purity manuscript, including the endpoints. -/
theorem normalizedPurity_mem_Icc {ρ : Matrix (Spin m) (Spin m) ℂ}
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    (2 : ℝ)^m * (ρ * ρ).trace.re ∈ Set.Icc 1 ((2 : ℝ)^m) :=
  ⟨sub_nonneg.mp ((sq_nonneg _).trans (centered_traceNorm_sq_le hρ.isHermitian htr)),
    mul_le_of_le_one_right (pow_nonneg zero_le_two _) (trace_sq_le_one_of_density hρ htr)⟩

theorem localPurity_mem_Icc (h : m ≤ n) {ψ : Spin n → ℂ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1) :
    localPurity m n h ψ ∈ Set.Icc 1 ((2 : ℝ)^m) :=
  normalizedPurity_mem_Icc (posSemidef_marginal h ψ)
    (by rw [trace_marginal, hψ, Complex.ofReal_one])

end SYK
