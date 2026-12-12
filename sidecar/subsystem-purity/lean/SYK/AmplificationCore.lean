module

public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Stability of the two-copy argument

The test columns in the two mixtures need not be orthogonal. Both ordered
complex coefficients must be close to the same real coefficient. These are
precisely the pointwise estimates needed from a replacement argument with
complex ordered words in place of alternating forms.
-/

@[expose] public section

noncomputable section

namespace SYK

open Finset

/-- Uniform error estimate for a product of two approximate coefficients. -/
theorem sq_le_re_mul_add_error {x δ : ℝ} {z w : ℂ} (hx : |x| ≤ 1)
    (hz : ‖z - (x : ℂ)‖ ≤ δ) (hw : ‖w - (x : ℂ)‖ ≤ δ) :
    x ^ 2 ≤ (z * w).re + δ * (2 + δ) := by
  have hx' : ‖(x : ℂ)‖ ≤ 1 := by simpa using hx
  have hδ : 0 ≤ δ := (norm_nonneg _).trans hz
  have hzn : ‖z‖ ≤ 1 + δ := by
    calc
      ‖z‖ = ‖(x : ℂ) + (z - (x : ℂ))‖ := by congr 1; ring
      _ ≤ ‖(x : ℂ)‖ + ‖z - (x : ℂ)‖ := norm_add_le _ _
      _ ≤ 1 + δ := add_le_add hx' hz
  have he : (x : ℂ) * (x : ℂ) - z * w =
      ((x : ℂ) - z) * (x : ℂ) + z * ((x : ℂ) - w) := by ring
  suffices x ^ 2 - (z * w).re ≤ δ * (2 + δ) by linarith
  calc
    _ = ((x : ℂ) * (x : ℂ) - z * w).re := by simp [Complex.mul_re, sq]
    _ ≤ ‖(x : ℂ) * (x : ℂ) - z * w‖ := Complex.re_le_norm _
    _ ≤ ‖((x : ℂ) - z) * (x : ℂ)‖ + ‖z * ((x : ℂ) - w)‖ := by
      rw [he]
      exact norm_add_le _ _
    _ ≤ δ * 1 + (1 + δ) * δ := by
      rw [norm_mul, norm_mul, norm_sub_rev (x : ℂ) z, norm_sub_rev (x : ℂ) w]
      exact add_le_add (mul_le_mul hz hx' (norm_nonneg _) hδ)
        (mul_le_mul hzn hw (norm_nonneg _) (by linarith))
    _ = δ * (2 + δ) := by ring

variable {m : ℕ} {ι : Type*} [Fintype ι]

/-- Equal upper bounds in each column combine with exponent `m`, for
exactly `2*m` columns, including the endpoint `Y = 0`. -/
theorem prod_sqrt_one_add_le (y : ι → ℝ) {Y : ℝ}
    (hd : Fintype.card ι = 2 * m) (hY : 0 ≤ Y) (hy : ∀ i, y i ≤ Y) :
    ∏ i, Real.sqrt (1 + y i) ≤ (1 + Y) ^ m := by
  calc
    _ ≤ ∏ _ : ι, Real.sqrt (1 + Y) :=
      Finset.prod_le_prod₀ (fun _ _ => Real.sqrt_nonneg _)
        (fun i _ => Real.sqrt_le_sqrt (add_le_add_right (hy i) 1))
    _ = (1 + Y) ^ m := by
      rw [prod_const, card_univ, hd, pow_mul, Real.sq_sqrt (by linarith)]

/-- Deterministic stability of (24) for complex two-copy estimates. -/
theorem amplification_stable (x : Finset ι → ℝ) (z w : Finset ι → ℂ) (y : ι → ℝ)
    {Y δ : ℝ} (hd : Fintype.card ι = 2 * m) (hY : 0 ≤ Y) (hy : ∀ i, y i ≤ Y)
    (hx : ∀ s, |x s| ≤ 1)
    (hz : ∀ s, ‖z s - (x s : ℂ)‖ ≤ δ) (hw : ∀ s, ‖w s - (x s : ℂ)‖ ≤ δ)
    (hpair : ∑ s, (z s * w s).re ≤ ∏ i, Real.sqrt (1 + y i)) :
    ∑ s, x s ^ 2 ≤ (1 + Y) ^ m + 2 ^ (2 * m) * (δ * (2 + δ)) := by
  calc
    _ ≤ ∑ s, ((z s * w s).re + δ * (2 + δ)) :=
      sum_le_sum fun s _ => sq_le_re_mul_add_error (hx s) (hz s) (hw s)
    _ = ∑ s, (z s * w s).re + 2 ^ (2 * m) * (δ * (2 + δ)) := by
      rw [sum_add_distrib, sum_const, card_univ, Fintype.card_finset, hd, nsmul_eq_mul,
        Nat.cast_pow, Nat.cast_ofNat]
    _ ≤ _ := add_le_add_left (hpair.trans (prod_sqrt_one_add_le y hd hY hy)) _

end SYK
