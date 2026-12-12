module

public import SYK.RotationBivector
public import SYK.MomentUpper
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# From the actual variance cutoff to the projected two-slot estimate (draft)

This file uses the `Good` predicate of `SYK.MomentQuadraticState`, not an
independent smallness assumption on the residual. The ordering of the two
free inputs is the front-pair convention. Moving them back to their
original slots supplies a common sign and does not change the square.
-/

@[expose] public section
noncomputable section
open ResearchAtlas.Foundation.SYK Matrix
open scoped Matrix MatrixOrder ComplexOrder

namespace SYK

open Measurement

variable {n k : ℕ} {ι : Type*} [Fintype ι] [LinearOrder ι]

theorem variance_real_smul (ρ X : SpinMat n) (r : ℝ) :
    variance ρ (r • X) = r^2 * variance ρ X := by
  simp only [variance, Matrix.smul_mul, Matrix.mul_smul, map_smul, smul_eq_mul]
  ring

theorem upperQuadratic_coordinates (b : Fin (2*n) × Fin (2*n) → ℝ) :
    Quadratic.upperQuadratic n (fun i j => b (i,j)) =
      (Real.sqrt (2*(n:ℝ)))⁻¹ • ∑ p, b p • slotUpperQuadratic (coordinateVec n) p := by
  rw [Quadratic.upperQuadratic, Fintype.sum_prod_type]
  refine congrArg ((Real.sqrt (2*(n:ℝ)))⁻¹ • ·)
    (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_)
  by_cases h : i < j <;>
    simp [slotUpperQuadratic, quadraticLetter, coordinateVec, gamma_single, h]

/-- Homogeneity restores the factor `N = 2n` removed by `Quadratic.upperQuadratic`. -/
theorem coordinate_variance_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) (b : Fin (2*n) × Fin (2*n) → ℝ) :
    variance ρ.val (∑ p, b p • slotUpperQuadratic (coordinateVec n) p) ≤
      (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) * ∑ p, (b p)^2 := by
  let N := 2 * (n : ℝ)
  let X := ∑ p, b p • slotUpperQuadratic (coordinateVec n) p
  let s := ∑ p, (b p)^2
  have hN : 0 < N := by unfold N; positivity
  have hs : 0 ≤ s := Finset.sum_nonneg fun _ _ => sq_nonneg _
  rcases eq_or_lt_of_le hs with hs0 | hs'
  · have hb : ∀ p, b p = 0 := by
      intro p
      have hp := (Finset.sum_eq_zero_iff_of_nonneg (s := Finset.univ)
        (f := fun p => (b p)^2) (fun p _ => sq_nonneg _)).mp hs0.symm p (Finset.mem_univ p)
      exact sq_eq_zero_iff.mp hp
    simp [hb, variance]
  let d := Real.sqrt s
  have hd : 0 < d := Real.sqrt_pos.mpr hs'
  have hd2 : d^2 = s := Real.sq_sqrt hs
  let B := fun p => d⁻¹ * b p
  have hB : Quadratic.upperSq n (fun i j => B (i,j)) ≤ 1 := by
    calc
      _ ≤ ∑ p, (B p)^2 := by
        rw [Quadratic.upperSq, Fintype.sum_prod_type]
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        split
        · exact le_rfl
        · exact sq_nonneg _
      _ = 1 := by
        simp only [B, mul_pow, ← Finset.mul_sum, inv_pow, hd2]
        exact inv_mul_cancel₀ hs'.ne'
  have h := (Quadratic.good_iff_upper ρ).mp hg (fun i j => B (i,j)) hB
  have hsum : ∑ p, B p • slotUpperQuadratic (coordinateVec n) p = d⁻¹ • X := by
    simp only [B, X, Finset.smul_sum, smul_smul]
  have heq : X = (Real.sqrt N * d) • Quadratic.upperQuadratic n (fun i j => B (i,j)) := by
    rw [upperQuadratic_coordinates, hsum]
    change X = (Real.sqrt N * d) • (Real.sqrt N)⁻¹ • d⁻¹ • X
    rw [smul_smul, mul_comm (Real.sqrt N), mul_assoc,
      mul_inv_cancel₀ (Real.sqrt_pos.mpr hN).ne', mul_one, smul_inv_smul₀ hd.ne']
  change variance ρ.val X ≤ N * N ^ (-(1/8:ℝ)) * s
  rw [heq, variance_real_smul, mul_pow, Real.sq_sqrt hN.le, hd2]
  exact (mul_le_mul_of_nonneg_left h (mul_nonneg hN.le hs)).trans_eq
    (by change N * s * N^(-(1/8:ℝ)) = _; ring)

/-- The projected form of (6) in the angular manuscript, in every
orthonormal family orthogonal to the tail, conditional only on the
variance cutoff for the same state. -/
theorem slotResidual_frob_of_good (hn : 0 < n) {ρ : Density n}
    (hg : Quadratic.Good n ρ) {K : Fin k → V n} (hk : Even k)
    (hK : Orthonormal ℝ K) {E : ι → V n} (he : Orthonormal ℝ E)
    (heo : ∀ i j, inner ℝ (E i) (K j) = 0) :
    ∑ i, ∑ j, slotResidual ρ.val K (E i) (E j) ^ 2 ≤
      2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) := by
  have hδ : 0 ≤ (2 * (n : ℝ))^(-(1/8:ℝ)) := by positivity
  exact slotResidual_frob_le ρ.property.1 ρ.property.2 hk hK he heo hδ
    (variance_orthogonal_transport
      (mul_nonneg (mul_nonneg zero_le_two (Nat.cast_nonneg _)) hδ)
      (coordinate_variance_of_good hn hg) he)

end SYK
