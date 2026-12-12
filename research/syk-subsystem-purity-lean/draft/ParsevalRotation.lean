module

public import SYK.ParsevalCovariance
import Mathlib.Tactic.Ring

/-!
# Simultaneous covariance of X and L

The same local orthogonal transformation appears on both sides of each
matrix. This argument only uses fixed-size spin matrices in the trace
pairings and avoids separately choosing bases of every exterior power.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexOrder

namespace SYK

variable {m n : ℕ}

def columnMatrix (O : V m ≃ₗᵢ[ℝ] V m) : Matrix (Fin (2*m)) (Fin (2*m)) ℝ :=
  Matrix.of fun a i => O (EuclideanSpace.single i 1) a

theorem columnMatrix_congruence_apply (O : V m ≃ₗᵢ[ℝ] V m)
    (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ) (i j : Fin (2*m)) :
    ((columnMatrix O)ᵀ * M * columnMatrix O) i j =
      ∑ a, ∑ b, O (EuclideanSpace.single i 1) a * O (EuclideanSpace.single j 1) b * M a b := by
  simp only [Matrix.mul_apply, transpose_apply, columnMatrix, Matrix.of_apply, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => ?_
  ring

theorem halfComm_gram_gamma (B : Matrix (Spin m) (Spin m) ℂ) (x y : V m) :
    ((halfComm (gamma x) B)ᴴ * halfComm (gamma y) B).trace.re =
      ∑ a, ∑ b, x a * y b * ((halfComm (majorana m a) B)ᴴ *
        halfComm (majorana m b) B).trace.re := by
  rw [halfComm_gamma, halfComm_gamma, conjTranspose_sum, Matrix.sum_mul, trace_sum,
    Complex.re_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [conjTranspose_smul, star_trivial, Matrix.mul_sum, trace_sum, Complex.re_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Matrix.smul_mul, Matrix.mul_smul, trace_smul, trace_smul, Complex.real_smul,
    Complex.real_smul, Complex.re_ofReal_mul, Complex.re_ofReal_mul, mul_assoc]

theorem halfAnti_halfComm_pairing_gamma (B : Matrix (Spin m) (Spin m) ℂ) (x y : V m) :
    (B * halfAnti (gamma y) (halfComm (gamma x) B)).trace.im =
      ∑ a, ∑ b, x a * y b * (B * halfAnti (majorana m b) (halfComm (majorana m a) B)).trace.im := by
  rw [halfAnti_gamma_halfComm, Matrix.mul_sum, trace_sum, Complex.im_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Matrix.mul_sum, trace_sum, Complex.im_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Matrix.mul_smul, trace_smul, Complex.real_smul, Complex.im_ofReal_mul]

theorem column_intertwine {O : V m ≃ₗᵢ[ℝ] V m} {W : Matrix (Spin m) (Spin m) ℂ}
    (hW : IsPinLift O W) (i : Fin (2*m)) :
    W * majorana m i = gamma (O (EuclideanSpace.single i 1)) * W := by
  simpa only [gamma_single] using hW.intertwine (EuclideanSpace.single i 1)

theorem contractionX_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) :
    contractionX A (gamma ∘ rotateColumns v O) =
      (columnMatrix O)ᵀ * contractionX A (gamma ∘ v) * columnMatrix O := by
  obtain ⟨W, hW⟩ := exists_pin_lift O
  have hu : W * Wᴴ = 1 := Unitary.mul_star_self_of_mem hW.unitary
  have hv' := rotateColumns_orthonormal hv O
  have hh := (frameReduction_state h hv A hA).1.isHermitian
  have hh' := (frameReduction_state h hv' A hA).1.isHermitian
  have hp := frameReduction_commute_parity h hv A hA
  have hp' := frameReduction_commute_parity h hv' A hA
  rw [contractionX_frameReduction h hv' A hA, contractionX_frameReduction h hv A hA]
  apply Matrix.ext
  intro i j
  rw [columnMatrix_congruence_apply, contractionX_trace _ hh' hp', frameReduction_rotateColumns h hv A hA hW]
  rw [halfComm_conjugate _ (column_intertwine hW i) (majorana_hermitian _) (gamma_hermitian _),
    halfComm_conjugate _ (column_intertwine hW j) (majorana_hermitian _) (gamma_hermitian _),
    conjTranspose_mul, conjTranspose_mul, conjTranspose_conjTranspose, ← Matrix.mul_assoc,
    trace_conjugate_product _ hu, halfComm_gram_gamma, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [contractionX_trace _ hh hp]
  ring

theorem contractionL_rotateColumns (h : m ≤ n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (O : V m ≃ₗᵢ[ℝ] V m) :
    contractionL A (gamma ∘ rotateColumns v O) =
      (columnMatrix O)ᵀ * contractionL A (gamma ∘ v) * columnMatrix O := by
  obtain ⟨W, hW⟩ := exists_pin_lift O
  have hu : W * Wᴴ = 1 := Unitary.mul_star_self_of_mem hW.unitary
  have hv' := rotateColumns_orthonormal hv O
  have hh := (frameReduction_state h hv A hA).1.isHermitian
  have hh' := (frameReduction_state h hv' A hA).1.isHermitian
  have hp := frameReduction_commute_parity h hv A hA
  have hp' := frameReduction_commute_parity h hv' A hA
  rw [contractionL_frameReduction h hv' A hA, contractionL_frameReduction h hv A hA]
  apply Matrix.ext
  intro j i
  rw [columnMatrix_congruence_apply, contractionL_trace _ hh' hp', frameReduction_rotateColumns h hv A hA hW]
  rw [halfComm_conjugate _ (column_intertwine hW j) (majorana_hermitian _) (gamma_hermitian _),
    halfAnti_conjugate _ (column_intertwine hW i) (majorana_hermitian _) (gamma_hermitian _),
    trace_conjugate_product _ hu, halfAnti_halfComm_pairing_gamma, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [contractionL_trace _ hh hp]
  ring

end SYK
