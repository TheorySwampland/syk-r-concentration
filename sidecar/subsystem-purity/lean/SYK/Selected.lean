module

public import SYK.Orbit
public import SYK.SphereCoefficient

/-!
# The invariant selection theorem for the Atlas ensemble

Levels are in nonincreasing order, with multiplicities. The observable
takes the supremum over all the unit vectors having a selected energy.
In particular it does not choose eigenvector phases. Including zero in
the set under the supremum implements the empty-selection convention.
-/

@[expose] public section

noncomputable section

open Matrix MeasureTheory Filter Real Set
open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology Matrix ComplexOrder

namespace SYK

variable {m n : ℕ}

def selectedStates (S : Disorder n → Finset (Level n)) (J : Disorder n) :
    Set (Spin n → ℂ) :=
  {ψ | ∃ i ∈ S J, ψ ∈ orderedStates n i J}

def selectedDefect (m n : ℕ) (S : Disorder n → Finset (Level n)) (J : Disorder n) : ℝ :=
  if h : m < n then sSup (insert 0 (defect m n h.le '' selectedStates S J)) else 0

theorem selectedDefect_empty (m n : ℕ) (S : Disorder n → Finset (Level n))
    (J : Disorder n) (h : S J = ∅) : selectedDefect m n S J = 0 := by
  simp [selectedDefect, selectedStates, h]

theorem selectedDefect_gt_iff (h : m < n) (S : Disorder n → Finset (Level n))
    (J : Disorder n) (t : ℝ) :
    t < selectedDefect m n S J ↔ t < 0 ∨
      ∃ i ∈ S J, ∃ ψ ∈ orderedStates n i J, t < defect m n h.le ψ := by
  have sub : selectedStates S J ⊆ allStates n J := by
    rintro ψ ⟨i, _, hi⟩
    exact orderedStates_subset_allStates n i J hi
  have hb : BddAbove (defect m n h.le '' selectedStates S J) :=
    (((isCompact_allStates n J).image (continuous_defect h.le)).bddAbove).mono
      (Set.image_mono sub)
  rw [selectedDefect, dite_eq_left h, lt_csSup_iff (hb.insert 0) (Set.insert_nonempty _ _)]
  constructor
  · rintro ⟨x, rfl | ⟨ψ, ⟨i, hi, hψ⟩, rfl⟩, hx⟩
    · exact .inl hx
    · exact .inr ⟨i, hi, ψ, hψ, hx⟩
  · rintro (ht | ⟨i, hi, ψ, hψ, hx⟩)
    · exact ⟨0, Set.mem_insert _ _, ht⟩
    · exact ⟨_, .inr ⟨ψ, ⟨i, hi, hψ⟩, rfl⟩, hx⟩

theorem measurable_selectedDefect (m n : ℕ) {S : Disorder n → Finset (Level n)}
    (hs : MeasurableSelection S) : Measurable (selectedDefect m n S) := by
  by_cases h : m < n
  · refine measurable_of_Ioi fun t => ?_
    change MeasurableSet {J | t < selectedDefect m n S J}
    simp_rw [selectedDefect_gt_iff h]
    exact (MeasurableSet.const (t < 0)).union
      (measurableSet_selectedEvent hs (fun i =>
        measurableSet_exists_ordered_gt i (continuous_defect h.le) t))
  · unfold selectedDefect
    simp only [dite_eq_right h]
    exact measurable_const

/-- Selected-subsystem manuscript (6). The size and the rotation-invariance
conditions are almost sure, with the quantifier on the rotation outside a.e. -/
theorem syk_selected_tail (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {k : ℕ} (hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ k)
    {ε : ℝ} (hε : 0 < ε) :
    (couplingLaw (spinCount j)).real
        {J | selectedDefect m (spinCount j) S J > ε} ≤
      2 * (K m : ℝ) * k * exp (-((speed j - 2 * m + 1) * ε ^ 2) / (2 * K m)) := by
  let B := fun i : Level (spinCount j) =>
    {J | ∃ ψ ∈ orderedStates (spinCount j) i J, ε < defect m (spinCount j) h.le ψ}
  have he : {J | selectedDefect m (spinCount j) S J > ε} = selectedEvent S B := by
    ext J
    exact (selectedDefect_gt_iff h S J ε).trans (or_iff_right hε.not_gt)
  rw [he]
  refine selected_finite_tail (n := spinCount j) _ (frameLaw (spinCount j)) (turn h)
    (measurable_turn h) (measurePreserving_turn h) S hs (hi.turn h) B
    (fun i => measurableSet_exists_ordered_gt i (continuous_defect h.le) ε) hm hk hε ?_
  filter_upwards [ae_simple_spinCount j] with J hj
  intro i _
  obtain ⟨ψ, hψ⟩ := orderedStates_nonempty _ i J
  let ρ := vectorDensity ψ hψ.1
  refine ⟨fun R s => frameCoeff ρ.val (rotatedPrefix h.le R) s, ?_,
    rotatedPrefix_tail h.le ρ.val ρ.property.1 ρ.property.2⟩
  rintro R ⟨φ, hφ, hx⟩
  have hsq : ε ^ 2 < defect m (spinCount j) h.le φ ^ 2 :=
    pow_lt_pow_left₀ hx hε.le (by decide : 2 ≠ 0)
  refine hsq.trans_le ((defect_sq_le_sum_frameCoeff_sq h.le hφ.1 hφ.2.1).trans_eq ?_)
  exact Finset.sum_congr rfl fun s _ => congrArg (fun a : ℝ => a ^ 2)
    (ordered_frameCoeff_turn h hj hψ R hφ s)

/-- Uniform convergence in probability on every invariant subexponential
family, with no condition on the energies of the selected states. -/
theorem syk_selected_tendsto (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (k : ℕ → ℕ) (hk : ∀ j, ∀ᵐ J ∂couplingLaw (spinCount j), (S j J).card ≤ k j)
    (hg : SubexponentialSize k) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J > ε}) atTop (𝓝 0) := by
  apply (ENNReal.tendsto_toReal_zero_iff (fun j => measure_ne_top _ _)).mp
  refine selected_limit hm hε hg (fun _ => ENNReal.toReal_nonneg) ?_
  filter_upwards [spinCount_tendsto.eventually (eventually_gt_atTop m)] with j hj
  refine (syk_selected_tail j hm hj (S j) (hs j) (hi j) (hk j) hε).trans_eq ?_
  unfold singleBound speed
  ring

/-- A deterministic index is a special case even if it lies outside the central band. -/
theorem syk_index_tail (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (i : Level (spinCount j)) {ε : ℝ} (hε : 0 < ε) :
    (couplingLaw (spinCount j)).real
        {J | ∃ ψ ∈ orderedStates (spinCount j) i J, ε < defect m (spinCount j) h.le ψ} ≤
      singleBound m (spinCount j) ε := by
  let S : Disorder (spinCount j) → Finset (Level (spinCount j)) := fun _ => {i}
  have hs : MeasurableSelection S := fun a => MeasurableSet.const (a ∈ ({i} : Finset _))
  have hi : RotationInvariant S := fun _ _ => Eventually.of_forall (fun _ => rfl)
  have hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ 1 :=
    Eventually.of_forall fun _ => (Finset.card_singleton _).le
  have hb := syk_selected_tail j hm h S hs hi hk hε
  have he : {J | selectedDefect m (spinCount j) S J > ε} =
      {J | ∃ ψ ∈ orderedStates (spinCount j) i J, ε < defect m (spinCount j) h.le ψ} := by
    ext J
    simp [selectedDefect_gt_iff h, S, hε.not_gt]
  rw [he, Nat.cast_one, mul_one] at hb
  exact hb

end SYK
