module

public import SYK.TiltPair
public import SYK.ParsevalPair

/-!
# Identifying the skew term of purity (17)

Deleting the two distinct letters identifies the contributing active
supports with all even suffixes disjoint from those letters. The opposite
reindexing inserts the column tested by the Riesz vector last.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK Finset
open scoped Matrix

namespace SYK.Tilt

variable {m n : ℕ}

/-- The aggregate signed coefficient has order `j,i`, including on the diagonal. -/
theorem colL_eq_contractionL (ρ : SpinMat n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    colL ρ v j (pairScale ρ v i j) = contractionL ρ (gamma ∘ v) j i := by
  by_cases hij : i = j
  · subst i
    simp [colL, pairScale, contractionL]
  let A := univ.filter (fun s : Active j => i ∈ s.val)
  let B := univ.filter (fun t : Finset (Fin (2*m)) => i ∉ t ∧ j ∉ t ∧ Even t.card)
  let f := fun s : Active j => colCoeff ρ v s.val * pairScale ρ v i j s
  let g := fun t : Finset (Fin (2*m)) =>
    pairCoeff ρ (gamma ∘ v) j i t * frameCoeff ρ (gamma ∘ v) t
  have ha : ∑ s ∈ A, f s = colL ρ v j (pairScale ρ v i j) := by
    change ∑ s ∈ A, f s = ∑ s, f s
    unfold A
    refine sum_filter_of_ne fun s _ hs => ?_
    by_contra hi
    exact hs (by simp [f, pairScale, hi])
  have hb : ∑ t ∈ B, g t = contractionL ρ (gamma ∘ v) j i := by
    unfold B
    change ∑ t ∈ univ.filter (fun t : Finset (Fin (2*m)) => i ∉ t ∧ j ∉ t ∧ Even t.card),
      g t = ∑ t, g t
    refine sum_filter_of_ne fun t _ ht => ?_
    refine ⟨?_,?_,?_⟩
    · intro hi
      exact ht (by simp [g, pairCoeff, orderedCoeff, hi])
    · intro hj
      exact ht (by simp [g, pairCoeff, orderedCoeff, hj])
    · by_contra he
      exact ht (by simp [g, frameCoeff_of_not_even _ _ he])
  have recover (s : Active j) (hs : s ∈ A) :
      insert j (insert i ((s.val.erase j).erase i)) = s.val := by
    have hi : i ∈ s.val.erase j := mem_erase.mpr ⟨hij, (mem_filter.mp hs).2⟩
    rw [insert_erase hi, insert_erase s.property.1]
  rw [← ha, ← hb]
  refine sum_bij (fun s _ => (s.val.erase j).erase i) ?_ ?_ ?_ ?_
  · intro s hs
    have he := s.property.2
    rw [pairCard i j s ⟨(mem_filter.mp hs).2,hij⟩] at he
    exact mem_filter.mpr ⟨mem_univ _, notMem_erase _ _,
      fun h => notMem_erase _ _ (mem_erase.mp h).2, (Nat.even_add.mp he).mpr even_two⟩
  · intro s hs t ht hst
    apply Subtype.ext
    exact (recover s hs).symm.trans
      ((congrArg (fun u : Finset (Fin (2*m)) => insert j (insert i u)) hst).trans (recover t ht))
  · intro t ht
    obtain ⟨hi,hj,he⟩ := (mem_filter.mp ht).2
    have hj' : j ∉ insert i t := by simp [hij.symm,hj]
    have he' : Even (insert j (insert i t)).card := by
      rw [card_insert_of_notMem hj', card_insert_of_notMem hi]
      exact he.add even_two
    let s : Active j := ⟨insert j (insert i t), mem_insert_self _ _, he'⟩
    have hs : i ∈ s.val := mem_insert_of_mem (mem_insert_self _ _)
    refine ⟨s, mem_filter.mpr ⟨mem_univ _,hs⟩, ?_⟩
    change ((insert j (insert i t)).erase j).erase i = t
    rw [erase_insert hj', erase_insert hi]
  · intro s hs
    exact pairScale_product ρ hv i j s (mem_filter.mp hs).2 hij

end SYK.Tilt
