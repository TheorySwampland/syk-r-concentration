module

public import SYK.RawWord
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
# Simultaneous replacements within one group of directions

A deterministic version of the telescoping step in (19)–(22), using
complex, unalternated words. The estimates are independent of the spinor
dimension. All choices of earlier columns are quantified before a sample
dependent partition is used.
-/

@[expose] public section

noncomputable section

namespace SYK

open Finset
open scoped Matrix ComplexOrder

variable {ι n E : Type*} [LinearOrder ι] [Fintype ι] [Fintype n] [DecidableEq n]
variable [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- One input is small and every other one is bounded. -/
theorem rawFrameCoeff_norm_of_small_column (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C η : ℝ} (hC : 1 ≤ C) {s : Finset ι} {i : ι} (hi : i ∈ s)
    (u : ι → E) (hu : ‖u i‖ ≤ η) (hrest : ∀ j, j ≠ i → ‖u j‖ ≤ C) :
    ‖rawFrameCoeff ρ (β ∘ u) s‖ ≤ C ^ Fintype.card ι * η := by
  refine (rawFrameCoeff_norm_prod ρ β hρ hρ₁ hβ u s).trans ?_
  rw [← prod_erase_mul s (fun j => ‖u j‖) hi]
  refine mul_le_mul ?_ hu (norm_nonneg _) (pow_nonneg (zero_le_one.trans hC) _)
  calc
    _ ≤ ∏ _ ∈ s.erase i, C :=
      prod_le_prod₀ (fun _ _ => norm_nonneg _) (fun j hj => hrest j (mem_erase.mp hj).1)
    _ = C ^ (s.erase i).card := prod_const _
    _ ≤ _ := pow_le_pow_right₀ hC (card_le_univ _)

/-- A uniform finite-dimensional Lipschitz estimate for every ordered word. -/
theorem rawFrameCoeff_change_le (ρ : Matrix n n ℂ) (β : E →ₗ[ℝ] Matrix n n ℂ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C η : ℝ} (hC : 1 ≤ C) (hη : 0 ≤ η) (v b : ι → E)
    (hv : ∀ j, ‖v j‖ ≤ C) (hb : ∀ j, ‖b j‖ ≤ C)
    (he : ∀ j, ‖v j - b j‖ ≤ η) (s : Finset ι) :
    ‖rawFrameCoeff ρ (β ∘ v) s - rawFrameCoeff ρ (β ∘ b) s‖ ≤
      (Fintype.card ι : ℝ) * (C ^ Fintype.card ι * η) := by
  have hf : changeColumns v b univ = b := by
    funext i
    simp [changeColumns]
  suffices h :
      ‖rawFrameCoeff ρ (β ∘ changeColumns v b ∅) s -
        rawFrameCoeff ρ (β ∘ changeColumns v b univ) s‖ ≤
          ((univ : Finset ι).card : ℝ) * (C ^ Fintype.card ι * η) by
    simpa only [hf, changeColumns_empty, card_univ] using h
  refine column_telescope (fun J => rawFrameCoeff ρ (β ∘ changeColumns v b J) s) univ ?_
  intro i _ J _ hiJ
  by_cases hi : i ∈ s
  · rw [rawFrameCoeff_change_insert ρ β v b hi hiJ]
    refine rawFrameCoeff_norm_of_small_column ρ β hρ hρ₁ hβ hC hi _ ?_ ?_
    · rw [Function.update_self]
      exact he i
    · intro j hji
      rw [Function.update_of_ne hji]
      by_cases hj : j ∈ J
      · rw [changeColumns_at hj]
        exact hb j
      · rw [changeColumns_outside hj]
        exact hv j
  · have heq : rawFrameCoeff ρ (β ∘ changeColumns v b J) s =
        rawFrameCoeff ρ (β ∘ changeColumns v b (insert i J)) s := by
      refine rawFrameCoeff_congr ρ fun j hj => ?_
      have hji : j ≠ i := fun h => hi (h ▸ hj)
      rw [Function.comp_apply, Function.comp_apply, changeColumns_insert_eq hji]
    rw [heq, sub_self, norm_zero]
    exact mul_nonneg (pow_nonneg (zero_le_one.trans hC) _) hη

/-- Residual in position `i`. Earlier positions in `J` use the surrogate
columns `r`, computed without the residual at `i`. -/
def residualColumns (v b r : ι → E) (i : ι) (J : Finset ι) : ι → E :=
  Function.update (changeColumns v r J) i (v i - b i)

/-- Error scale for a group of at most `d` replacements with tests and
column mismatches each bounded by `η`. -/
def replacementError (d : ℕ) (C η : ℝ) : ℝ :=
  (d : ℝ) * ((d : ℝ) * (C ^ d * η) + η)

lemma replacementError_nonneg (d : ℕ) {C η : ℝ} (hC : 1 ≤ C) (hη : 0 ≤ η) :
    0 ≤ replacementError d C η := by
  have h₀ : 0 ≤ C := zero_le_one.trans hC
  unfold replacementError
  positivity

/-- Deterministic implication of the conditional tests (19) and the
same-group estimate from (17). No independence between residuals is used.
All `p i j` are allowed to depend on the other inputs and on the conditioned
projection in column `i`. -/
theorem rawFrameCoeff_group_replace (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C η : ℝ} (hC : 1 ≤ C) (hη : 0 ≤ η)
    (v b : ι → E) (p : ι → ι → E) (I : Finset ι)
    (hv : ∀ j, ‖v j‖ ≤ C) (hb : ∀ j ∈ I, ‖b j‖ ≤ C)
    (hg : ∀ j ∈ I, ‖v j - b j‖ ≤ C)
    (hp : ∀ i ∈ I, ∀ j ∈ I, j ≠ i → ‖p i j‖ ≤ C)
    (he : ∀ i ∈ I, ∀ j ∈ I, j ≠ i → ‖b j - p i j‖ ≤ η)
    (s : Finset ι)
    (ht : ∀ i ∈ I, i ∈ s → ∀ J ⊆ I ∩ s, i ∉ J →
      ‖rawFrameCoeff ρ (β ∘ residualColumns v b (p i) i J) s‖ ≤ η) :
    ‖rawFrameCoeff ρ (β ∘ changeColumns v b I) s - rawFrameCoeff ρ (β ∘ v) s‖ ≤
      replacementError (Fintype.card ι) C η := by
  let F (J : Finset ι) := rawFrameCoeff ρ (β ∘ changeColumns v b J) s
  let K : ℝ := (Fintype.card ι : ℝ) * (C ^ Fintype.card ι * η)
  have hC₀ : 0 ≤ C := zero_le_one.trans hC
  have hK : 0 ≤ K := by unfold K; positivity
  have hstep : ∀ i ∈ I ∩ s, ∀ J ⊆ I ∩ s, i ∉ J → ‖F J - F (insert i J)‖ ≤ K + η := by
    intro i hi J hJ hiJ
    obtain ⟨hiI, his⟩ := mem_inter.mp hi
    let u := residualColumns v b b i J
    let w := residualColumns v b (p i) i J
    have hu : ∀ j, ‖u j‖ ≤ C := by
      intro j
      by_cases hji : j = i
      · subst j
        simpa [u, residualColumns] using hg i hiI
      · dsimp only [u, residualColumns]
        rw [Function.update_of_ne hji]
        by_cases hj : j ∈ J
        · rw [changeColumns_at hj]
          exact hb j (mem_inter.mp (hJ hj)).1
        · rw [changeColumns_outside hj]
          exact hv j
    have hw : ∀ j, ‖w j‖ ≤ C := by
      intro j
      by_cases hji : j = i
      · subst j
        simpa [w, residualColumns] using hg i hiI
      · dsimp only [w, residualColumns]
        rw [Function.update_of_ne hji]
        by_cases hj : j ∈ J
        · rw [changeColumns_at hj]
          exact hp i hiI j (mem_inter.mp (hJ hj)).1 hji
        · rw [changeColumns_outside hj]
          exact hv j
    have huw : ∀ j, ‖u j - w j‖ ≤ η := by
      intro j
      by_cases hji : j = i
      · subst j
        simpa [u, w, residualColumns] using hη
      · dsimp only [u, w, residualColumns]
        rw [Function.update_of_ne hji, Function.update_of_ne hji]
        by_cases hj : j ∈ J
        · rw [changeColumns_at hj, changeColumns_at hj]
          exact he i hiI j (mem_inter.mp (hJ hj)).1 hji
        · rw [changeColumns_outside hj, changeColumns_outside hj, sub_self, norm_zero]
          exact hη
    have htest := ht i hiI his J hJ hiJ
    have hdiff := rawFrameCoeff_change_le ρ β hρ hρ₁ hβ hC hη u w hu hw huw s
    dsimp only [F]
    rw [rawFrameCoeff_change_insert ρ β v b his hiJ]
    change ‖rawFrameCoeff ρ (β ∘ u) s‖ ≤ K + η
    calc
      _ = ‖(rawFrameCoeff ρ (β ∘ u) s - rawFrameCoeff ρ (β ∘ w) s) +
          rawFrameCoeff ρ (β ∘ w) s‖ := by rw [sub_add_cancel]
      _ ≤ _ := (norm_add_le _ _).trans (add_le_add hdiff htest)
  have hfinal : rawFrameCoeff ρ (β ∘ changeColumns v b I) s = F (I ∩ s) := by
    refine rawFrameCoeff_congr ρ fun j hj => ?_
    simp [changeColumns, hj]
  have hfirst : rawFrameCoeff ρ (β ∘ v) s = F ∅ := by simp [F]
  rw [hfinal, hfirst, norm_sub_rev]
  refine (column_telescope F (I ∩ s) hstep).trans ?_
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_univ _)) (add_nonneg hK hη)

end SYK
