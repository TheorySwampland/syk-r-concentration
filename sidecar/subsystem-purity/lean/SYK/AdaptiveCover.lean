module

public import SYK.Selection
public import Mathlib.Topology.Compactness.Compact
public import Mathlib.Topology.Order.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith

/-!
# Choosing the two blocks without choosing a measurable diagonalizer

A fixed compact set stores just the small matrices X and L from (8). For each
pair of matrices some rotation zeros all forbidden entries. Continuity of
those entries gives a finite list of rotations for any positive tolerance.
We can require the probabilistic tests to hold at all members of the list.
This avoids a Lipschitz estimate for the residual tests and for changing-rank
projections. No distribution or measurability of the compact data is needed.
-/

@[expose] public section

noncomputable section

open MeasureTheory Set Filter

namespace SYK

variable {P C Z : Type*} [TopologicalSpace P]

/-- A finite list works uniformly for the small matrix data. The choice is
independent of the large ambient dimension. -/
theorem compact_test_list [Finite Z] (K : Set P) (hk : IsCompact K)
    (test : C → Z → P → ℝ) (hcont : ∀ c z, Continuous (test c z))
    (hex : ∀ p ∈ K, ∃ c, ∀ z, test c z p = 0) {η : ℝ} (hη : 0 < η) :
    ∃ F : Finset C, ∀ p ∈ K, ∃ c ∈ F, ∀ z, |test c z p| < η := by
  let U : C → Set P := fun c => ⋂ z, {p | |test c z p| < η}
  have ho (c : C) : IsOpen (U c) :=
    isOpen_iInter_of_finite fun z => isOpen_lt (hcont c z).abs continuous_const
  have hs : K ⊆ ⋃ c, U c := by
    intro p hp
    obtain ⟨c, hc⟩ := hex p hp
    refine mem_iUnion.mpr ⟨c, mem_iInter.mpr fun z => ?_⟩
    change |test c z p| < η
    rw [hc z, abs_zero]
    exact hη
  obtain ⟨F, hF⟩ := hk.elim_finite_subcover U ho hs
  refine ⟨F, fun p hp => ?_⟩
  obtain ⟨c, hc⟩ := mem_iUnion.mp (hF hp)
  obtain ⟨hcf, hcu⟩ := mem_iUnion.mp hc
  exact ⟨c, hcf, mem_iInter.mp hcu⟩

/-- A pointwise choice after a finite intersection of good events. -/
theorem adaptive_good_event {Ω : Type*} [MeasurableSpace Ω]
    (ν : Measure Ω) [IsFiniteMeasure ν] (F : Finset C)
    (act : C → Ω → Ω) (hact : ∀ c, MeasurePreserving (act c) ν ν)
    (G : Set Ω) (hG : MeasurableSet G) (allowed : Ω → C → Prop)
    (hcover : ∀ ω, ∃ c ∈ F, allowed ω c) :
    ∃ A : Set Ω, MeasurableSet A ∧ ν.real Aᶜ ≤ (F.card : ℝ) * ν.real Gᶜ ∧
      ∀ ω ∈ A, ∃ c, allowed ω c ∧ act c ω ∈ G := by
  let bad : C → Set Ω := fun c => act c ⁻¹' Gᶜ
  let B := ⋃ c ∈ F, bad c
  have hm : MeasurableSet B :=
    MeasurableSet.biUnion F.countable_toSet fun c _ => (hact c).measurable hG.compl
  refine ⟨Bᶜ, hm.compl, ?_, ?_⟩
  · rw [compl_compl]
    refine (measureReal_biUnion_finset_le F bad).trans_eq ?_
    calc
      _ = ∑ _c ∈ F, ν.real Gᶜ :=
        Finset.sum_congr rfl fun c _ => (hact c).measureReal_preimage hG.compl.nullMeasurableSet
      _ = (F.card : ℝ) * ν.real Gᶜ := by rw [Finset.sum_const, nsmul_eq_mul]
  · intro ω hω
    obtain ⟨c, hc, hallow⟩ := hcover ω
    refine ⟨c, hallow, ?_⟩
    by_contra hn
    exact hω (mem_iUnion.mpr ⟨c, mem_iUnion.mpr ⟨hc, hn⟩⟩)

/-- Uniform probability version. The exceptional measure for the original
test is made small only after the compact list has been fixed. -/
theorem uniform_adaptive_event {ι : Type*} {l : Filter ι}
    {Ω X : ι → Type*} [∀ i, MeasurableSpace (Ω i)]
    (ν : ∀ i, X i → Measure (Ω i)) [∀ i x, IsFiniteMeasure (ν i x)]
    [Finite Z] (K : Set P) (hk : IsCompact K) (test : C → Z → P → ℝ)
    (hc : ∀ c z, Continuous (test c z)) (hz : ∀ p ∈ K, ∃ c, ∀ z, test c z p = 0)
    (data : ∀ i, X i → Ω i → P) (act : ∀ i, C → Ω i → Ω i)
    (hd : ∀ᶠ i in l, ∀ x ω, data i x ω ∈ K)
    (ha : ∀ᶠ i in l, ∀ x c, MeasurePreserving (act i c) (ν i x) (ν i x))
    (good : ∀ i, X i → Set (Ω i))
    (hg : ∀ ε : ℝ, 0 < ε → ∀ᶠ i in l, ∀ x, MeasurableSet (good i x) ∧
        (ν i x).real (good i x)ᶜ ≤ ε)
    {η δ : ℝ} (hη : 0 < η) (hδ : 0 < δ) :
    ∀ᶠ i in l, ∀ x, ∃ A : Set (Ω i), MeasurableSet A ∧ (ν i x).real Aᶜ ≤ δ ∧
      ∀ ω ∈ A, ∃ c, (∀ z, |test c z (data i x ω)| < η) ∧ act i c ω ∈ good i x := by
  obtain ⟨F, hF⟩ := compact_test_list K hk test hc hz hη
  have hdv : 0 < (F.card : ℝ) + 1 := by positivity
  filter_upwards [hd, ha, hg _ (div_pos hδ hdv)] with i hD hA hG
  intro x
  obtain ⟨A, hmeas, hbound, hvalid⟩ := adaptive_good_event (ν i x) F (act i) (hA x)
    (good i x) (hG x).1 (fun ω c => ∀ z, |test c z (data i x ω)| < η)
    (fun ω => hF _ (hD x ω))
  refine ⟨A, hmeas, hbound.trans ?_, hvalid⟩
  calc
    _ ≤ ((F.card : ℝ) + 1) * (δ / ((F.card : ℝ) + 1)) :=
      mul_le_mul (le_add_of_nonneg_right zero_le_one) (hG x).2 measureReal_nonneg hdv.le
    _ = δ := by field_simp

end SYK
