module

public import SYK.Block
public import SYK.AdaptiveCover
public import SYK.Rotation

/-!
# A finite list depending only on the small matrix pair

Use operator norms for the compact set. The dimension of the ambient SYK
sample and the rank of the conditional projection never enter this list.
-/

@[expose] public section

noncomputable section

open Module MeasureTheory Filter Set
open scoped InnerProductSpace

namespace SYK

abbrev SmallPair (m : ℕ) := (V m →L[ℝ] V m) × (V m →L[ℝ] V m)
abbrev BasisChoice (m : ℕ) := OrthonormalBasis (Fin (2*m)) ℝ (V m) × Finset (Fin (2*m))

variable {m : ℕ}

/-- Data are ordered as the skew operator L followed by the symmetric operator X. -/
def smallPairs (m : ℕ) (C : ℝ) : Set (SmallPair m) :=
  Metric.closedBall 0 C ∩
  {p | (∀ x y, ⟪p.1 x, y⟫_ℝ = -⟪x,p.1 y⟫_ℝ) ∧
       (∀ x y, ⟪p.2 x, y⟫_ℝ = ⟪x,p.2 y⟫_ℝ)}

theorem compact_smallPairs (m : ℕ) (C : ℝ) : IsCompact (smallPairs m C) := by
  have := FiniteDimensional.proper ℝ (SmallPair m)
  refine (isCompact_closedBall _ _).inter_right ?_
  rw [Set.setOf_and]
  apply IsClosed.inter
  · simp only [Set.setOf_forall]
    refine isClosed_iInter fun x => isClosed_iInter fun y => isClosed_eq ?_ ?_
    · exact (continuous_fst.clm_apply continuous_const).inner continuous_const
    · exact (continuous_const.inner (continuous_fst.clm_apply continuous_const)).neg
  · simp only [Set.setOf_forall]
    refine isClosed_iInter fun x => isClosed_iInter fun y => isClosed_eq ?_ ?_
    · exact (continuous_snd.clm_apply continuous_const).inner continuous_const
    · exact continuous_const.inner (continuous_snd.clm_apply continuous_const)

/-- Small loss term in (17), retaining the contribution from the projection. -/
def pairEntry (q : BasisChoice m) (p : SmallPair m) (i j : Fin (2*m)) : ℝ :=
  |⟪q.1 j,p.1 (q.1 i)⟫_ℝ| + |⟪q.1 i,p.2 (q.1 j)⟫_ℝ|

def blockTest (q : BasisChoice m) (z : Fin (2*m) × Fin (2*m)) (p : SmallPair m) : ℝ :=
  if z.2 ≠ z.1 ∧ (z.1 ∈ q.2 ↔ z.2 ∈ q.2) then pairEntry q p z.1 z.2 else 0

theorem continuous_blockTest (q : BasisChoice m) (z : Fin (2*m) × Fin (2*m)) :
    Continuous (blockTest q z) := by
  by_cases h : z.2 ≠ z.1 ∧ (z.1 ∈ q.2 ↔ z.2 ∈ q.2)
  · simp only [blockTest, ite_eq_left h, pairEntry]
    exact (continuous_const.inner (continuous_fst.clm_apply continuous_const)).abs.add
      (continuous_const.inner (continuous_snd.clm_apply continuous_const)).abs
  · simp only [blockTest, ite_eq_right h]
    exact continuous_const

theorem exists_zero_blockTest (C : ℝ) (p : SmallPair m) (hp : p ∈ smallPairs m C) :
    ∃ q : BasisChoice m, ∀ z, blockTest q z p = 0 := by
  have hd : finrank ℝ (V m) = 2*m :=
    (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*m))).trans (Fintype.card_fin _)
  obtain ⟨b, I, h⟩ := paired_basis hd p.1.toLinearMap p.2.toLinearMap hp.2.1 hp.2.2
  refine ⟨(b,I), ?_⟩
  rintro ⟨i,j⟩
  change (if j ≠ i ∧ (i ∈ I ↔ j ∈ I) then
    |⟪b j,p.1 (b i)⟫_ℝ| + |⟪b i,p.2 (b j)⟫_ℝ| else 0) = 0
  split
  · next hij =>
    have hl : ⟪b j,p.1 (b i)⟫_ℝ = 0 := (h _ _ hij.1 hij.2.symm).1
    have hx : ⟪b i,p.2 (b j)⟫_ℝ = 0 := (h _ _ hij.1.symm hij.2).2
    rw [hl, hx, abs_zero, add_zero]
  · rfl

theorem finite_block_choices (m : ℕ) (C : ℝ) {η : ℝ} (hη : 0 < η) :
    ∃ F : Finset (BasisChoice m), ∀ p ∈ smallPairs m C, ∃ q ∈ F,
      ∀ i j, j ≠ i → (i ∈ q.2 ↔ j ∈ q.2) → pairEntry q p i j < η := by
  obtain ⟨F, hF⟩ := compact_test_list _ (compact_smallPairs m C) blockTest
    continuous_blockTest (exists_zero_blockTest C) hη
  refine ⟨F, ?_⟩
  intro p hp
  obtain ⟨q, hq, htest⟩ := hF p hp
  refine ⟨q, hq, fun i j hij hgroup => ?_⟩
  have ht := (le_abs_self _).trans_lt (htest (i,j))
  simpa only [blockTest, ite_eq_left (show j ≠ i ∧ (i ∈ q.2 ↔ j ∈ q.2)
    from ⟨hij,hgroup⟩)] using ht

end SYK
