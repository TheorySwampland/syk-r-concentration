module

public import SYK.TiltQuadratic
public import Mathlib.Analysis.InnerProductSpace.LinearMap
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Data.Nat.Choose.Sum
public import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# From coefficient rows to a positive contraction on one column

A bound on the sum of squares on the unit sphere suffices. The construction
does not assume that the rows are independent or that their span has a fixed
dimension. It also covers the zero vector space and a zero operator.
-/

@[expose] public section

noncomputable section

open InnerProductSpace
open scoped RealInnerProductSpace

namespace SYK.Tilt

private theorem oddPowerCount {α : Type*} (u : Finset α) (hu : u.Nonempty) :
    (u.powerset.filter fun t => ¬ Even t.card).card = 2 ^ (u.card - 1) := by
  have ha := Finset.sum_powerset_neg_one_pow_card_of_nonempty hu
  have hw (s : Finset α) :
      (-1 : ℤ) ^ s.card = 1 - 2 * (if ¬ Even s.card then 1 else 0) := by
    by_cases h : Even s.card
    · rw [h.neg_one_pow, ite_eq_right (not_not.mpr h)]
      norm_num
    · rw [(Nat.not_even_iff_odd.mp h).neg_one_pow, ite_eq_left h]
      norm_num
  simp_rw [hw] at ha
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_boole, Finset.sum_const,
    Finset.card_powerset, nsmul_eq_mul, mul_one] at ha
  have he : (2 : ℕ)^u.card = 2 ^ (u.card - 1) * 2 := by
    rw [← pow_succ, Nat.sub_add_cancel (Finset.card_pos.mpr hu)]
  rw [he, Nat.cast_mul, Nat.cast_ofNat] at ha
  omega

/-- Exact row count for the sum in the definition of `Mᵢ` in purity (3). -/
theorem cardContainingEven {m : ℕ} (hm : 1 ≤ m) (i : Fin (2*m)) :
    Fintype.card {s : Finset (Fin (2*m)) // i ∈ s ∧ Even s.card} = 2 ^ (2*m-2) := by
  let u := (Finset.univ : Finset (Fin (2*m))).erase i
  have hc : u.card = 2*m - 1 := by
    rw [show u = Finset.univ.erase i from rfl, Finset.card_erase_of_mem (Finset.mem_univ _),
      Finset.card_univ, Fintype.card_fin]
  have hu : u.Nonempty := Finset.card_pos.mp (by omega)
  rw [Fintype.card_subtype]
  calc
    _ = (u.powerset.filter fun t => ¬ Even t.card).card := by
      refine Finset.card_bij' (fun s _ => s.erase i) (fun t _ => insert i t) ?_ ?_ ?_ ?_
      · intro s hs
        obtain ⟨his, he⟩ := (Finset.mem_filter.mp hs).2
        refine Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr ?_, Nat.even_add_one.mp ?_⟩
        · exact Finset.subset_erase.mpr ⟨Finset.subset_univ _, Finset.notMem_erase _ _⟩
        · rw [Finset.card_erase_add_one his]
          exact he
      · intro t ht
        obtain ⟨ht, hn⟩ := Finset.mem_filter.mp ht
        have hi : i ∉ t := (Finset.subset_erase.mp (Finset.mem_powerset.mp ht)).2
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.mem_insert_self _ _, ?_⟩
        rw [Finset.card_insert_of_notMem hi, Nat.even_add_one]
        exact hn
      · intro s hs
        exact Finset.insert_erase (Finset.mem_filter.mp hs).2.1
      · intro t ht
        have ht' : t ⊆ u := Finset.mem_powerset.mp (Finset.mem_filter.mp ht).1
        exact Finset.erase_insert (Finset.subset_erase.mp ht').2
    _ = _ := by rw [oddPowerCount u hu, hc, Nat.sub_sub]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {ι : Type*} [Fintype ι]

/-- The unnormalized Gram sum. -/
def rowGram (b : ι → E) : E →L[ℝ] E := ∑ i, rankOne ℝ (b i) (b i)

theorem rowGram_apply (b : ι → E) (x : E) :
    rowGram b x = ∑ i, ⟪b i,x⟫ • b i := by
  simp only [rowGram, _root_.sum_apply, rankOne_apply]

theorem rowGram_inner (b : ι → E) (x y : E) :
    ⟪rowGram b x,y⟫ = ∑ i, ⟪b i,x⟫ * ⟪b i,y⟫ := by
  rw [rowGram_apply, sum_inner]
  exact Finset.sum_congr rfl fun i _ => real_inner_smul_left _ _ _

theorem rowGram_q (b : ι → E) (x : E) :
    ⟪x,rowGram b x⟫ = ∑ i, ⟪b i,x⟫ ^ 2 := by
  rw [real_inner_comm, rowGram_inner]
  simp only [sq]

/-- Test against the normalized image and use scalar Cauchy–Schwarz. -/
theorem rowGram_norm_sq_le (b : ι → E) (A : ℝ) (hA : 0 < A)
    (hb : ∀ x : E, ‖x‖ = 1 → ∑ i, ⟪b i,x⟫ ^ 2 ≤ A) (x : E) :
    ‖rowGram b x‖^2 ≤ (∑ i, ⟪b i,x⟫ ^ 2) * A := by
  by_cases hx : rowGram b x = 0
  · rw [hx, norm_zero, zero_pow (by decide : (2 : ℕ) ≠ 0)]
    exact mul_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _) hA.le
  let u : E := ‖rowGram b x‖⁻¹ • rowGram b x
  have hu : ‖u‖ = 1 := by
    rw [show u = ‖rowGram b x‖⁻¹ • rowGram b x from rfl, norm_smul, Real.norm_eq_abs,
      abs_of_nonneg (inv_nonneg.mpr (norm_nonneg _)), inv_mul_cancel₀ (norm_ne_zero_iff.mpr hx)]
  have ht : ‖rowGram b x‖ = ∑ i, ⟪b i,x⟫ * ⟪b i,u⟫ := by
    rw [← rowGram_inner, show u = ‖rowGram b x‖⁻¹ • rowGram b x from rfl,
      real_inner_smul_right, real_inner_self_eq_norm_sq, sq, ← mul_assoc,
      inv_mul_cancel₀ (norm_ne_zero_iff.mpr hx), one_mul]
  rw [ht]
  exact (Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => ⟪b i,x⟫) (fun i => ⟪b i,u⟫)).trans
    (mul_le_mul_of_nonneg_left (hb u hu) (Finset.sum_nonneg fun _ _ => sq_nonneg _))

/-- Divide the operator by the constant part of the column purity. Its
image lies in a space of dimension at most the number of coefficient rows. -/
theorem exists_gramForm (b : ι → E) (A : ℝ) (hA : 0 < A)
    (hb : ∀ x : E, ‖x‖ = 1 → ∑ i, ⟪b i,x⟫ ^ 2 ≤ A) :
    ∃ Q : Form E, (∀ x, A • Q.M x = ∑ i, ⟪b i,x⟫ • b i) ∧
      (∀ x, A * Q.q x = ∑ i, ⟪b i,x⟫ ^ 2) ∧
      (∃ P : Submodule ℝ E, (∀ x, Q.M x ∈ P) ∧ Module.finrank ℝ P ≤ Fintype.card ι) := by
  let Q : Form E := {
    M := A⁻¹ • rowGram b
    symm := by
      intro x y
      change ⟪A⁻¹ • rowGram b x,y⟫ = ⟪x,A⁻¹ • rowGram b y⟫
      rw [real_inner_smul_left, real_inner_smul_right, real_inner_comm (rowGram b y) x,
        rowGram_inner, rowGram_inner]
      exact congrArg (A⁻¹ * ·) (Finset.sum_congr rfl fun _ _ => mul_comm _ _)
    sq_le := by
      intro x
      change ‖A⁻¹ • rowGram b x‖ ^ 2 ≤ ⟪x,A⁻¹ • rowGram b x⟫
      rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, real_inner_smul_right, rowGram_q]
      calc
        _ ≤ (A⁻¹)^2 * ((∑ i, ⟪b i,x⟫ ^ 2) * A) :=
          mul_le_mul_of_nonneg_left (rowGram_norm_sq_le b A hA hb x) (sq_nonneg _)
        _ = _ := by field_simp }
  have he (x : E) : A • Q.M x = rowGram b x := smul_inv_smul₀ hA.ne' _
  refine ⟨Q, fun x => (he x).trans (rowGram_apply b x), ?_, ?_⟩
  · intro x
    rw [Form.q, ← real_inner_smul_right, he, rowGram_q]
  · let P := Submodule.span ℝ (Set.range b)
    refine ⟨P, ?_, finrank_range_le_card (R := ℝ) b⟩
    intro x
    change A⁻¹ • rowGram b x ∈ P
    rw [rowGram_apply]
    exact P.smul_mem _ (P.sum_mem fun i _ => P.smul_mem _ (Submodule.subset_span
      (Set.mem_range_self i)))

end SYK.Tilt
