module

public import SYK.RotationResidualGood
public import Mathlib.LinearAlgebra.Alternating.Curry
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Cost of removing the complementary projection (draft)

In a basis consisting of the tail directions and a complementary frame,
the projected estimate controls the complement-complement entries. Every
remaining row or column from the tail is a scalar multiple of a row or
column of the two-point form. Its squared length is at most one.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix ComplexOrder

namespace SYK

variable {n k : ℕ} {ι : Type*} [Fintype ι]

/-- Bessel in a form which does not require a Riesz representative. -/
theorem slot_linear_sum_sq_le_one (L : V n →ₗ[ℝ] ℝ) (hL : ∀ x, |L x| ≤ ‖x‖)
    {v : ι → V n} (hv : Orthonormal ℝ v) :
    ∑ i, (L (v i))^2 ≤ 1 := by
  let c := fun i => L (v i)
  let x := ∑ i, c i • v i
  have hx : ‖x‖ ^ 2 = ∑ i, c i ^ 2 := by
    rw [← real_inner_self_eq_norm_sq]
    simpa only [sq, starRingEnd_apply, star_trivial] using hv.inner_sum c c Finset.univ
  have he : L x = ∑ i, c i ^ 2 := by
    simp only [x, map_sum, map_smul, smul_eq_mul, c, sq]
  have hb := (le_abs_self (L x)).trans (hL x)
  rw [he, ← hx] at hb
  change ∑ i, c i ^ 2 ≤ 1
  rw [← hx]
  nlinarith only [hb, sq_nonneg (‖x‖ - 1)]

def twoFormAtLeft (ρ : SpinMat n) (x : V n) : V n →ₗ[ℝ] ℝ where
  toFun y := angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))
  map_add' y z := ((angularForm ρ 2).curryLeft x).map_vecCons_add _ y z
  map_smul' r y := ((angularForm ρ 2).curryLeft x).map_vecCons_smul _ r y

def twoFormAtRight (ρ : SpinMat n) (y : V n) : V n →ₗ[ℝ] ℝ where
  toFun x := angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))
  map_add' x z := (angularForm ρ 2).map_vecCons_add (Matrix.vecCons y 0) x z
  map_smul' r x := (angularForm ρ 2).map_vecCons_smul (Matrix.vecCons y 0) r x

theorem abs_twoForm_le (ρ : SpinMat n) (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    (x y : V n) :
    |angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))| ≤ ‖x‖ * ‖y‖ := by
  refine (abs_angularForm_le ρ hρ ht _).trans_eq ?_
  simp only [Fin.prod_univ_two, prependPair, Fin.cons_zero, Fin.cons_one]

theorem slotResidual_left_tail (ρ : SpinMat n) (K : Fin k → V n)
    (i : Fin k) (y : V n) :
    slotResidual ρ K (K i) y = -(angularForm ρ k K * twoFormAtLeft ρ (K i) y) := by
  have h : angularForm ρ (k + 2) (prependPair (K i) y K) = 0 := by
    apply (angularForm ρ (k + 2)).map_eq_zero_of_eq _ (i := 0) (j := i.succ.succ)
    · simp [prependPair]
    · exact (Fin.succ_ne_zero _).symm
  rw [slotResidual, h, zero_sub]
  rfl

theorem slotResidual_right_tail (ρ : SpinMat n) (K : Fin k → V n)
    (i : Fin k) (x : V n) :
    slotResidual ρ K x (K i) = -(angularForm ρ k K * twoFormAtRight ρ (K i) x) := by
  have h : angularForm ρ (k + 2) (prependPair x (K i) K) = 0 := by
    apply (angularForm ρ (k + 2)).map_eq_zero_of_eq _
      (i := Fin.succ (0 : Fin (k+1))) (j := i.succ.succ)
    · simp [prependPair]
    · exact (Fin.succ_injective _).ne (Fin.succ_ne_zero _).symm
  rw [slotResidual, h, zero_sub]
  rfl

theorem slotResidual_left_row {ρ : SpinMat n} (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) {v : ι → V n} (hv : Orthonormal ℝ v)
    (i : Fin k) :
    (∑ j, slotResidual ρ K (K i) (v j) ^ 2) ≤ 1 := by
  have hL : ∀ y, |twoFormAtLeft ρ (K i) y| ≤ ‖y‖ := fun y =>
    (abs_twoForm_le ρ hρ ht (K i) y).trans_eq (by rw [hK.1, one_mul])
  have ha : |angularForm ρ k K| ≤ 1 :=
    (abs_angularForm_le ρ hρ ht K).trans_eq (by simp [hK.1])
  have ha' : (angularForm ρ k K)^2 ≤ 1 := by
    simpa using pow_le_pow_left₀ (abs_nonneg _) ha 2
  simp only [slotResidual_left_tail, neg_sq, mul_pow, ← Finset.mul_sum]
  exact mul_le_one₀ ha' (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (slot_linear_sum_sq_le_one _ hL hv)

theorem slotResidual_right_column {ρ : SpinMat n} (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hK : Orthonormal ℝ K) {v : ι → V n} (hv : Orthonormal ℝ v)
    (i : Fin k) :
    (∑ j, slotResidual ρ K (v j) (K i) ^ 2) ≤ 1 := by
  have hL : ∀ y, |twoFormAtRight ρ (K i) y| ≤ ‖y‖ := fun y =>
    (abs_twoForm_le ρ hρ ht y (K i)).trans_eq (by rw [hK.1, mul_one])
  have ha : |angularForm ρ k K| ≤ 1 :=
    (abs_angularForm_le ρ hρ ht K).trans_eq (by simp [hK.1])
  have ha' : (angularForm ρ k K)^2 ≤ 1 := by
    simpa using pow_le_pow_left₀ (abs_nonneg _) ha 2
  simp only [slotResidual_right_tail, neg_sq, mul_pow, ← Finset.mul_sum]
  exact mul_le_one₀ ha' (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (slot_linear_sum_sq_le_one _ hL hv)

variable [LinearOrder ι]

/-- The projected estimate plus the exact price of the extra rows
and columns. A complete concatenated frame gives the full Frobenius norm. -/
theorem full_slotResidual_frob_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    {E : ι → V n} (hfull : Orthonormal ℝ (Sum.elim K E)) :
    ∑ i, ∑ j, slotResidual ρ.val K (Sum.elim K E i) (Sum.elim K E j) ^ 2 ≤
      2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2 * k := by
  have hK : Orthonormal ℝ K := hfull.comp Sum.inl Sum.inl_injective
  have hE : Orthonormal ℝ E := hfull.comp Sum.inr Sum.inr_injective
  have heo : ∀ i j, inner ℝ (E i) (K j) = 0 := fun i j =>
    hfull.2 (show Sum.inr i ≠ Sum.inl j by simp)
  let R := slotResidual ρ.val K
  have hll : ∑ i : Fin k, ∑ j, R (K i) (Sum.elim K E j) ^ 2 ≤ k := by
    refine (Finset.sum_le_sum fun i _ =>
      slotResidual_left_row ρ.property.1 ρ.property.2 hK hfull i).trans_eq ?_
    simp
  have hrl : ∑ i : ι, ∑ j, R (E i) (K j) ^ 2 ≤ k := by
    rw [Finset.sum_comm]
    refine (Finset.sum_le_sum fun j _ =>
      slotResidual_right_column ρ.property.1 ρ.property.2 hK hE j).trans_eq ?_
    simp
  have hrr := slotResidual_frob_of_good hn hg hk hK hE heo
  rw [Fintype.sum_sum_type]
  refine (add_le_add hll ?_).trans_eq (show (k : ℝ) + (k +
    2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ)))) = _ by ring)
  simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Finset.sum_add_distrib]
  exact add_le_add hrl hrr

end SYK
