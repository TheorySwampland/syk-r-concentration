module

public import SYK.TwoCopy
import Mathlib.Tactic.Ring

/-!
# Replacing arguments of ordered Majorana coefficients

The multilinearity needed here is over the reals. Since each direction
occurs at most once, no anticommutator correction appears in the difference
at a single argument. The difference is a complex number.
-/

@[expose] public section

noncomputable section

namespace SYK

open Finset
open scoped Matrix ComplexOrder

variable {ι n E : Type*} [LinearOrder ι] [Fintype n] [DecidableEq n]

private theorem ordered_prod_sub_at {R : Type*} [Ring R] (f g u : ι → R)
    (i : ι) (hu : u i = f i - g i)
    (hfg : ∀ j, j ≠ i → f j = g j) (huf : ∀ j, j ≠ i → u j = f j)
    (l : List ι) (hn : l.Nodup) (hi : i ∈ l) :
    (l.map f).prod - (l.map g).prod = (l.map u).prod := by
  induction l with
  | nil => simp at hi
  | cons j l ih =>
    obtain ⟨hj, hl⟩ := List.nodup_cons.mp hn
    rw [List.map_cons, List.map_cons, List.map_cons, List.prod_cons, List.prod_cons, List.prod_cons]
    by_cases e : j = i
    · subst j
      have h1 : l.map f = l.map g := List.map_congr_left fun j' hj' =>
        hfg j' (fun eq => hj (eq ▸ hj'))
      have h2 : l.map u = l.map f := List.map_congr_left fun j' hj' =>
        huf j' (fun eq => hj (eq ▸ hj'))
      rw [h2, h1, ← sub_mul, hu]
    · have hil : i ∈ l := (List.mem_cons.mp hi).resolve_left (Ne.symm e)
      rw [huf j e, hfg j e, ← mul_sub, ih hl hil]

/-- An ordered word depends only on the directions in its support. -/
theorem rawFrameCoeff_congr (ρ : Matrix n n ℂ) {f g : ι → Matrix n n ℂ}
    {s : Finset ι} (h : ∀ j ∈ s, f j = g j) :
    rawFrameCoeff ρ f s = rawFrameCoeff ρ g s := by
  have hm : (s.sort (· ≤ ·)).map f = (s.sort (· ≤ ·)).map g :=
    List.map_congr_left fun j hj => h j (Finset.mem_sort _ |>.mp hj)
  unfold rawFrameCoeff
  rw [hm]

/-- Single-argument difference formula before specialization to directions. -/
theorem rawFrameCoeff_sub_at (ρ : Matrix n n ℂ) {f g u : ι → Matrix n n ℂ}
    {s : Finset ι} {i : ι} (hi : i ∈ s) (hu : u i = f i - g i)
    (hfg : ∀ j, j ≠ i → f j = g j) (huf : ∀ j, j ≠ i → u j = f j) :
    rawFrameCoeff ρ f s - rawFrameCoeff ρ g s = rawFrameCoeff ρ u s := by
  have hs := ordered_prod_sub_at f g u i hu hfg huf (s.sort (· ≤ ·))
    (s.sort_nodup _) ((Finset.mem_sort _).mpr hi)
  by_cases he : Even s.card
  · unfold rawFrameCoeff
    rw [ite_eq_left he, ite_eq_left he, ite_eq_left he, ← mul_sub, ← Matrix.trace_sub,
      ← Matrix.mul_sub, hs]
  · simp [rawFrameCoeff, he]

/-- Keep the old columns outside `J` and take the new ones on `J`. -/
def changeColumns (v b : ι → E) (J : Finset ι) (j : ι) : E :=
  if j ∈ J then b j else v j

@[simp] lemma changeColumns_empty (v b : ι → E) : changeColumns v b ∅ = v := by
  ext i
  simp [changeColumns]

lemma changeColumns_at {v b : ι → E} {J : Finset ι} {i : ι} (hi : i ∈ J) :
    changeColumns v b J i = b i := ite_eq_left hi

lemma changeColumns_outside {v b : ι → E} {J : Finset ι} {i : ι} (hi : i ∉ J) :
    changeColumns v b J i = v i := ite_eq_right hi

lemma changeColumns_insert_eq {v b : ι → E} {J : Finset ι} {i j : ι} (hji : j ≠ i) :
    changeColumns v b (insert i J) j = changeColumns v b J j := by
  simp [changeColumns, hji]

/-- Sum of the single-column errors for all previous replacement histories. -/
theorem column_telescope (F : Finset ι → ℂ) (I : Finset ι) {ε : ℝ}
    (hstep : ∀ i ∈ I, ∀ J ⊆ I, i ∉ J → ‖F J - F (insert i J)‖ ≤ ε) :
    ‖F ∅ - F I‖ ≤ (I.card : ℝ) * ε := by
  induction I using Finset.induction_on with
  | empty => simp
  | @insert i I hi ih =>
    have hsub : I ⊆ insert i I := subset_insert _ _
    have hleft := ih (fun j hj J hJ hjJ => hstep j (hsub hj) J (hJ.trans hsub) hjJ)
    have hright := hstep i (mem_insert_self _ _) I hsub hi
    calc
      _ = ‖(F ∅ - F I) + (F I - F (insert i I))‖ := by rw [sub_add_sub_cancel]
      _ ≤ _ := (norm_add_le _ _).trans (add_le_add hleft hright)
      _ = ((insert i I).card : ℝ) * ε := by
        rw [card_insert_of_notMem hi, Nat.cast_add, Nat.cast_one, add_mul, one_mul]

variable [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Use an unalternated ordered word as the single-column test function. -/
theorem rawFrameCoeff_change_insert (ρ : Matrix n n ℂ) (β : E →ₗ[ℝ] Matrix n n ℂ)
    (v b : ι → E) {J s : Finset ι} {i : ι} (hi : i ∈ s) (hiJ : i ∉ J) :
    rawFrameCoeff ρ (β ∘ changeColumns v b J) s -
      rawFrameCoeff ρ (β ∘ changeColumns v b (insert i J)) s =
        rawFrameCoeff ρ (β ∘ Function.update (changeColumns v b J) i (v i - b i)) s := by
  refine rawFrameCoeff_sub_at ρ hi ?_ ?_ ?_
  · simp only [Function.comp_apply, Function.update_self, changeColumns_outside hiJ,
      changeColumns_at (mem_insert_self _ _), map_sub]
  · intro j hj
    rw [Function.comp_apply, Function.comp_apply, changeColumns_insert_eq hj]
  · intro j hj
    rw [Function.comp_apply, Function.comp_apply, Function.update_of_ne hj]

variable [Fintype ι]

/-- Crude, dimension-free product estimate. The ambient matrix size does
not enter, and the constant depends on the number of tested columns only. -/
theorem rawFrameCoeff_norm_prod (ρ : Matrix n n ℂ) (β : E →ₗ[ℝ] Matrix n n ℂ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    (v : ι → E) (s : Finset ι) :
    ‖rawFrameCoeff ρ (β ∘ v) s‖ ≤ ∏ i ∈ s, ‖v i‖ :=
  norm_rawFrameCoeff_le ρ (β ∘ v) (fun i => ‖v i‖) hρ hρ₁
    (fun _ => norm_nonneg _) (fun i => hβ (v i)) s

end SYK
