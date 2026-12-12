/-
Copyright (c) 2026 Qatlib Contributors. All rights reserved.
Released under Apache 2.0 license as described in license/Qatlib.
Authors: Qatlib Contributors

The proof of weighted_anticommutator below is extracted from Qatlib,
Qatlib/Concepts/FermionAlgebra/CarJordanWigner/WeightedModes.lean, lines 48–65,
5d52b36c7d971c91b333adb9fa74cdfd7024288c. The import and namespace are changed.
The following corollaries specialize it to Hermitian Clifford generators.
-/
module

public import Mathlib.Analysis.CStarAlgebra.Matrix
public import Mathlib.LinearAlgebra.Matrix.Hermitian

@[expose] public section

noncomputable section

namespace SYK

/-- The anticommutator of two finite real linear combinations expands into the doubly weighted
sum of the pairwise anticommutators. -/
theorem weighted_anticommutator {A I J : Type*} [Ring A] [Algebra ℝ A]
    [Fintype I] [Fintype J] (a : I → A) (b : J → A) (v : I → ℝ) (w : J → ℝ) :
    (∑ i, v i • a i) * (∑ j, w j • b j) +
      (∑ j, w j • b j) * (∑ i, v i • a i) =
        ∑ i, ∑ j, (v i*w j) • (a i*b j+b j*a i) := by
  have hfirst : (∑ i, v i • a i) * (∑ j, w j • b j) =
      ∑ i, ∑ j, (v i*w j) • (a i*b j) := by
    rw [Fintype.sum_mul_sum]
    simp only [Algebra.smul_mul_assoc,Algebra.mul_smul_comm,smul_smul,mul_comm]
  have hsecond : (∑ j, w j • b j) * (∑ i, v i • a i) =
      ∑ i, ∑ j, (v i*w j) • (b j*a i) := by
    rw [Fintype.sum_mul_sum]
    simp only [Algebra.smul_mul_assoc,Algebra.mul_smul_comm,smul_smul]
    rw [Finset.sum_comm]
  rw [hfirst,hsecond]
  simp only [smul_add,Finset.sum_add_distrib]

variable {ι A : Type*} [Fintype ι] [Ring A] [Algebra ℝ A]

/-- The real Euclidean inner product gives the scalar part of a Clifford product. -/
theorem clifford_weighted_car (β : ι → A) (hsq : ∀ i, β i * β i = 1)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    (v w : EuclideanSpace ℝ ι) :
    (∑ i, v i • β i) * (∑ j, w j • β j) +
      (∑ j, w j • β j) * (∑ i, v i • β i) =
        (2 * inner ℝ v w) • (1 : A) := by
  classical
  rw [weighted_anticommutator, PiLp.inner_apply]
  simp only [Real.inner_apply, Finset.mul_sum, Finset.sum_smul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_eq_single i]
  · rw [hsq, smul_add, two_mul, add_smul]
  · intro j _ hji
    rw [hanti i j hji.symm, neg_add_cancel, smul_zero]
  · simp

/-- The square formula does not require unit length. -/
theorem clifford_weighted_sq (β : ι → A) (hsq : ∀ i, β i * β i = 1)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    (v : EuclideanSpace ℝ ι) :
    (∑ i, v i • β i) * (∑ j, v j • β j) = (‖v‖ ^ 2 : ℝ) • (1 : A) := by
  apply smul_right_injective A (two_ne_zero : (2 : ℝ) ≠ 0)
  dsimp only
  rw [two_smul ℝ, clifford_weighted_car β hsq hanti, real_inner_self_eq_norm_sq, smul_smul]

end SYK
