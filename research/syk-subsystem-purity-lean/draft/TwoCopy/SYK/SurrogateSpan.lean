module

public import SYK.ColumnSurrogate
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Data.Fintype.Option
public import Mathlib.Data.Fintype.Sum

/-!
# A conditional subspace containing every surrogate

When only direction `i` varies, the predictor lies in the span of the
other columns and the original Riesz vectors for slot `i`. Each Riesz
vector used by the surrogate is constant or a linear image of this span.
All generators below are fixed before the fresh column is sampled.
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

open Finset Function Module

variable {m n : ℕ}

abbrev HeldIndex (m : ℕ) := Fin (2*m) ⊕ Finset (Fin (2*m))

abbrev SurrogateIndex (m : ℕ) :=
  HeldIndex m ⊕ Fin (2*m) × Finset (Fin (2*m)) × Option (HeldIndex m)

/-- A dimension bound depending only on the fixed number of modes. -/
def surrogateRank (m : ℕ) : ℕ := Fintype.card (SurrogateIndex m)

theorem surrogateRank_eq (m : ℕ) :
    surrogateRank m = (2*m + 2^(2*m)) +
      (2*m) * (2^(2*m) * ((2*m + 2^(2*m)) + 1)) := by
  simp only [surrogateRank, SurrogateIndex, HeldIndex, Fintype.card_sum, Fintype.card_prod,
    Fintype.card_option, Fintype.card_finset, Fintype.card_fin]

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) (i : Fin (2*m))

/-- In the first summand the unused position is filled by the zero vector. -/
def heldGen : HeldIndex m → V n
  | .inl l => if l = i then 0 else v l
  | .inr s => colRep ρ v i s

def heldSpan := Submodule.span ℝ (Set.range (heldGen ρ v i))

/-- The `none` index supplies the constant terms of the affine family. -/
def surrogateGen : SurrogateIndex m → V n
  | .inl a => heldGen ρ v i a
  | .inr (j, s, none) => colRep ρ v j s
  | .inr (j, s, some a) => colRep ρ (update v i (heldGen ρ v i a)) j s

def surrogateSpan := Submodule.span ℝ (Set.range (surrogateGen ρ v i))

theorem finrank_surrogateSpan :
    finrank ℝ (surrogateSpan ρ v i) ≤ surrogateRank m :=
  finrank_range_le_card (R := ℝ) (surrogateGen ρ v i)

theorem heldGen_mem (a : HeldIndex m) : heldGen ρ v i a ∈ heldSpan ρ v i :=
  Submodule.subset_span ⟨a, rfl⟩

theorem heldColumn_mem {l : Fin (2*m)} (hli : l ≠ i) : v l ∈ heldSpan ρ v i := by
  simpa only [heldGen, ite_eq_right hli] using heldGen_mem ρ v i (.inl l)

theorem heldSpan_le_surrogateSpan : heldSpan ρ v i ≤ surrogateSpan ρ v i := by
  refine Submodule.span_le.mpr ?_
  rintro _ ⟨a, rfl⟩
  exact Submodule.subset_span ⟨.inl a, rfl⟩

theorem colPred_update_mem (k : ℝ) (x : V n) :
    colPred ρ (update v i x) k i ∈ heldSpan ρ v i := by
  unfold colPred colGr removeOthers colH
  refine Submodule.smul_mem _ _ (Submodule.sub_mem _ ?_ ?_)
  · refine Submodule.sum_mem _ fun s _ => Submodule.smul_mem _ _ ?_
    rw [colRep_update]
    exact heldGen_mem ρ v i (.inr s.val)
  · refine Submodule.sum_mem _ fun l hl => Submodule.smul_mem _ _ ?_
    have hli := (mem_erase.mp hl).1
    rw [update_of_ne hli]
    exact heldColumn_mem ρ v i hli

theorem colRep_mem_surrogateSpan {j : Fin (2*m)} (hij : i ≠ j)
    (s : Finset (Fin (2*m))) {y : V n} (hy : y ∈ heldSpan ρ v i) :
    colRep ρ (update v i y) j s ∈ surrogateSpan ρ v i := by
  by_cases hi : i ∈ s
  · obtain ⟨T, hT⟩ := colRep_linear_at ρ v hij hi
    have hle : heldSpan ρ v i ≤ (surrogateSpan ρ v i).comap T := by
      refine Submodule.span_le.mpr ?_
      rintro _ ⟨a, rfl⟩
      change T (heldGen ρ v i a) ∈ surrogateSpan ρ v i
      rw [← hT]
      exact Submodule.subset_span ⟨.inr (j, s, some a), rfl⟩
    rw [hT]
    exact hle hy
  · rw [colRep_constant_at ρ v hij hi]
    exact Submodule.subset_span ⟨.inr (j, s, none), rfl⟩

/-- This holds even for nonorthogonal input tuples. In particular the
subspace does not depend on the new direction `x`. -/
theorem colSurrogate_update_mem {j : Fin (2*m)} (hij : i ≠ j)
    (k : ℝ) (x : V n) :
    colSurrogate ρ (update v i x) k i j ∈ surrogateSpan ρ v i := by
  have hy := colPred_update_mem ρ v i k x
  unfold colSurrogate colTrial
  simp only [update_idem]
  refine Submodule.smul_mem _ _ (Submodule.sub_mem _ ?_ ?_)
  · refine Submodule.sum_mem _ fun s _ => Submodule.smul_mem _ _ ?_
    exact colRep_mem_surrogateSpan ρ v i hij s.val hy
  · refine Submodule.sum_mem _ fun l _ => Submodule.smul_mem _ _ ?_
    apply heldSpan_le_surrogateSpan ρ v i
    by_cases hli : l = i
    · subst l
      rw [update_self]
      exact hy
    · rw [update_of_ne hli]
      exact heldColumn_mem ρ v i hli

theorem colSurrogateClip_update_mem {j : Fin (2*m)} (hij : i ≠ j)
    (k : ℝ) (x : V n) :
    colSurrogateClip ρ (update v i x) k i j ∈ surrogateSpan ρ v i :=
  clipColumn_mem _ (colSurrogate_update_mem ρ v i hij k x)

end SYK.Tilt
