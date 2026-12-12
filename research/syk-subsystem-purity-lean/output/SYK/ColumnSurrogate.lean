module

public import SYK.TiltColumn
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# The conditional column substitution of purity (17)

Only the inputs of the Riesz vectors and the columns in the projection
are replaced. All scalar coefficients are those of the original frame.
The projection contributes the term with the off-diagonal entry of X.
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

open Finset Function
open scoped RealInnerProductSpace

variable {m n : ℕ}

def colAlpha (ρ : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ) (j : Fin (2*m)) : ℝ :=
  k / (colMass ρ v + k * colVar ρ v j)

def colX (ρ : SpinMat n) (v : Fin (2*m) → V n) (i j : Fin (2*m)) : ℝ :=
  ⟪v i, colH ρ v j⟫

def colError (ρ : SpinMat n) (v : Fin (2*m) → V n) (k : ℝ) (i : Fin (2*m)) : V n :=
  v i - colPred ρ v k i

/-- The Riesz vector for slot `j` is varied in slot `i`, interpreted as
zero variation for a word that does not contain `i`. -/
def colSlot (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (i j : Fin (2*m)) (s : Finset (Fin (2*m))) (x : V n) : V n :=
  if i ∈ s then colRep ρ (update v i x) j s else 0

def colTrial (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (k : ℝ) (i j : Fin (2*m)) (y : V n) : V n :=
  colAlpha ρ v k j •
    ((∑ s : Active j, colCoeff ρ v s.val • colRep ρ (update v i y) j s.val) -
      ∑ l ∈ univ.erase j, colX ρ v l j • update v i y l)

def colSurrogate (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (k : ℝ) (i j : Fin (2*m)) : V n :=
  colTrial ρ v k i j (colPred ρ v k i)

/-- A bounded measurable replacement. On the good event the true
predictors have norm at most two, so this cutoff never increases
their distance to the surrogate. -/
def clipColumn (x : V n) : V n := if ‖x‖ ≤ 4 then x else 0

def colSurrogateClip (ρ : SpinMat n) (v : Fin (2*m) → V n)
    (k : ℝ) (i j : Fin (2*m)) : V n :=
  clipColumn (colSurrogate ρ v k i j)

theorem norm_clipColumn_le (x : V n) : ‖clipColumn x‖ ≤ 4 := by
  unfold clipColumn
  split
  · assumption
  · rw [norm_zero]
    norm_num

theorem clipColumn_mem (K : Submodule ℝ (V n)) {x : V n} (hx : x ∈ K) :
    clipColumn x ∈ K := by
  unfold clipColumn
  split
  · exact hx
  · exact K.zero_mem

theorem norm_sub_clipColumn_le {b : V n} (hb : ‖b‖ ≤ 2) (x : V n) :
    ‖b - clipColumn x‖ ≤ ‖b - x‖ := by
  unfold clipColumn
  split
  · exact le_rfl
  · rename_i h
    rw [sub_zero]
    have ht : ‖x‖ ≤ ‖b - x‖ + ‖b‖ := by
      rw [norm_sub_rev]
      simpa only [sub_add_cancel] using norm_add_le (x-b) b
    linarith

variable (ρ : SpinMat n) (v : Fin (2*m) → V n) {i j : Fin (2*m)}

theorem colRep_constant_at (hij : i ≠ j) {s : Finset (Fin (2*m))} (hi : i ∉ s) (y : V n) :
    colRep ρ (update v i y) j s = colRep ρ v j s := by
  by_cases hj : j ∈ s
  · simp only [colRep, ite_eq_left hj]
    refine sum_congr rfl fun a _ => ?_
    have hne : ∀ l, s.orderEmbOfFin rfl l ≠ i :=
      fun l he => hi (he ▸ s.orderEmbOfFin_mem rfl l)
    rw [update_comm hij]
    simp only [colCoeff, update_comp_eq_of_forall_ne _ y hne]
  · simp [colRep, hj]

theorem colRep_linear_at (hij : i ≠ j) {s : Finset (Fin (2*m))} (hi : i ∈ s) :
    ∃ T : V n →ₗ[ℝ] V n, ∀ y : V n, colRep ρ (update v i y) j s = T y := by
  by_cases hj : j ∈ s
  · let e := stdOrthonormalBasis ℝ (V n)
    choose f hf using fun a => colCoeff_linear ρ (update v j (e a)) i hi
    refine ⟨∑ a, (f a).smulRight (e a), ?_⟩
    intro y
    simp only [colRep, ite_eq_left hj, LinearMap.sum_apply, LinearMap.smulRight_apply]
    refine sum_congr rfl fun a _ => ?_
    rw [update_comm hij, hf a y]
  · exact ⟨0, fun y => by simp [colRep, hj]⟩

theorem colSlot_linear (hij : i ≠ j) (s : Finset (Fin (2*m))) :
    ∃ T : V n →ₗ[ℝ] V n, ∀ y, colSlot ρ v i j s y = T y := by
  by_cases hi : i ∈ s
  · simpa only [colSlot, ite_eq_left hi] using colRep_linear_at ρ v hij hi
  · exact ⟨0, fun y => by simp [colSlot, hi]⟩

theorem colRep_sub_update (hij : i ≠ j) (s : Finset (Fin (2*m))) (y : V n) :
    colRep ρ v j s - colRep ρ (update v i y) j s = colSlot ρ v i j s (v i - y) := by
  by_cases hi : i ∈ s
  · obtain ⟨T, hT⟩ := colRep_linear_at ρ v hij hi
    have hv := hT (v i)
    rw [update_eq_self] at hv
    rw [colSlot, ite_eq_left hi, hv, hT y, hT (v i - y), map_sub]
  · rw [colSlot, ite_eq_right hi, colRep_constant_at ρ v hij hi, sub_self]

@[simp] theorem colTrial_self (k : ℝ) (i j : Fin (2*m)) :
    colTrial ρ v k i j (v i) = colPred ρ v k j := by
  unfold colTrial
  simp only [update_eq_self]
  rfl

/-- The unsubtracted variation, with the full projection contribution. -/
theorem colPred_sub_trial (k : ℝ) (hij : i ≠ j) (y : V n) :
    colPred ρ v k j - colTrial ρ v k i j y =
      colAlpha ρ v k j •
        ((∑ s : Active j, colCoeff ρ v s.val • colSlot ρ v i j s.val (v i - y)) -
          colX ρ v i j • (v i - y)) := by
  have hp : (∑ l ∈ univ.erase j, colX ρ v l j • v l) -
      (∑ l ∈ univ.erase j, colX ρ v l j • update v i y l) =
        colX ρ v i j • (v i - y) := by
    rw [← sum_sub_distrib, sum_eq_single_of_mem i (mem_erase.mpr ⟨hij, mem_univ _⟩)]
    · rw [update_self, smul_sub]
    · intro l _ hli
      rw [update_of_ne hli, sub_self]
  rw [← colTrial_self ρ v k i j]
  unfold colTrial
  simp only [update_eq_self]
  rw [← smul_sub, sub_sub_sub_comm, hp, ← sum_sub_distrib]
  simp_rw [← smul_sub, colRep_sub_update ρ v hij]

/-- Formula (17) with a chosen scalar coefficient and a common bilinear
part. Writing the remainder explicitly makes its normalization auditable. -/
theorem colPred_sub_surrogate (k : ℝ) (hij : i ≠ j) (ℓ : Active j → ℝ)
    (Γ : V n → V n) :
    let g := colError ρ v k i
    let L := ∑ s : Active j, colCoeff ρ v s.val * ℓ s
    colPred ρ v k j - colSurrogate ρ v k i j =
      colAlpha ρ v k j •
        (L • Γ g - colX ρ v i j • g +
          ∑ s : Active j, colCoeff ρ v s.val •
            (colSlot ρ v i j s.val g - ℓ s • Γ g)) := by
  dsimp only
  rw [colSurrogate, colPred_sub_trial ρ v k hij]
  unfold colError
  congr 1
  simp only [smul_sub, smul_smul, sum_sub_distrib, sum_smul]
  abel

end SYK.Tilt
