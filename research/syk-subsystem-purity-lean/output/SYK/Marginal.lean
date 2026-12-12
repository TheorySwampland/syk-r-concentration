/-
The functional calculus argument follows the Gram-matrix specialization of
Google DeepMind, PaperLib/Analysis/Matrix/TraceNormDuality.lean (6fbdced1).
The trace norm and the reduction map here use the Atlas conventions.
See license/PaperLib for the upstream Apache-2.0 terms.
-/
module

public import ResearchAtlas.Atlas0063SykStrongSubsystemEth.Definition
public import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Basic
public import Mathlib.Analysis.CStarAlgebra.Matrix
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.Abs
public import Mathlib.Algebra.Order.Chebyshev

/-!
# The exact Atlas marginal, singular values and purity

No eigenbasis of the Hamiltonian occurs in these statements.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Matrix
open scoped BigOperators ComplexOrder MatrixOrder

namespace SYK

variable {m n : ℕ}

/-- Concatenate the first `m` spins and the common environment in Atlas order. -/
def joinSpin (h : m ≤ n) : Spin m × Spin (n - m) ≃ Spin n :=
  (Fin.appendEquiv m (n - m)).trans
    ((finCongr (Nat.add_sub_of_le h)).arrowCongr (Equiv.refl Bool))

theorem joinSpin_apply (h : m ≤ n) (a : Spin m) (w : Spin (n - m)) (i : Fin n) :
    joinSpin h (a, w) i = Fin.append a w (i.cast (Nat.add_sub_of_le h).symm) := rfl

/-- The partial trace over the environment, defined also on mixed inputs. -/
def reduceSpin (m n : ℕ) (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) :
    Matrix (Spin m) (Spin m) ℂ :=
  fun a b ↦ ∑ w, A (joinSpin h (a, w)) (joinSpin h (b, w))

theorem reduceSpin_apply (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) (a b : Spin m) :
    reduceSpin m n h A a b = ∑ w, A (joinSpin h (a, w)) (joinSpin h (b, w)) := rfl

theorem marginal_eq_reduceSpin (h : m ≤ n) (ψ : Spin n → ℂ) :
    marginal m n h ψ = reduceSpin m n h (vecMulVec ψ (star ψ)) := rfl

theorem trace_reduceSpin (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) :
    (reduceSpin m n h A).trace = A.trace := by
  simpa only [Fintype.sum_prod_type, Matrix.trace, Matrix.diag_apply, reduceSpin_apply] using
    (joinSpin h).sum_comp (fun w ↦ A w w)

theorem posSemidef_reduceSpin (h : m ≤ n) {A : Matrix (Spin n) (Spin n) ℂ}
    (hA : A.PosSemidef) : (reduceSpin m n h A).PosSemidef := by
  let B (w : Spin (n - m)) := A.submatrix (fun a ↦ joinSpin h (a, w)) (fun a ↦ joinSpin h (a, w))
  have heq : reduceSpin m n h A = ∑ w, B w := by
    ext a b
    simp only [Matrix.sum_apply, reduceSpin_apply, B, submatrix_apply]
  rw [heq, ← nonneg_iff_posSemidef]
  exact Finset.sum_nonneg fun w _ ↦ (hA.submatrix (fun a ↦ joinSpin h (a, w))).nonneg

theorem posSemidef_marginal (h : m ≤ n) (ψ : Spin n → ℂ) :
    (marginal m n h ψ).PosSemidef :=
  posSemidef_reduceSpin h (posSemidef_vecMulVec_self_star ψ)

theorem isHermitian_marginal (h : m ≤ n) (ψ : Spin n → ℂ) :
    (marginal m n h ψ).IsHermitian := (posSemidef_marginal h ψ).isHermitian

theorem trace_marginal (h : m ≤ n) (ψ : Spin n → ℂ) :
    (marginal m n h ψ).trace = ((∑ w, Complex.normSq (ψ w) : ℝ) : ℂ) := by
  rw [marginal_eq_reduceSpin, trace_reduceSpin, Complex.ofReal_sum]
  simp only [Matrix.trace, Matrix.diag_apply, vecMulVec_apply, Pi.star_apply,
    Complex.star_def, Complex.mul_conj]

theorem continuous_reduceSpin (h : m ≤ n) : Continuous (reduceSpin m n h) := by
  exact continuous_matrix fun a b ↦ continuous_finsetSum _ fun w _ ↦
    continuous_id.matrix_elem (joinSpin h (a, w)) (joinSpin h (b, w))

theorem continuous_marginal (h : m ≤ n) : Continuous (marginal m n h) :=
  (continuous_reduceSpin h).comp (continuous_id.matrix_vecMulVec continuous_id.star)

/-- `D = 2^m Tr(ρ²)` for the Atlas marginal. -/
def localPurity (m n : ℕ) (h : m ≤ n) (ψ : Spin n → ℂ) : ℝ :=
  (2 : ℝ) ^ m * (Matrix.trace (marginal m n h ψ * marginal m n h ψ)).re

theorem continuous_localPurity (h : m ≤ n) : Continuous (localPurity m n h) :=
  continuous_const.mul (Complex.continuous_re.comp
    ((continuous_marginal h).matrix_mul (continuous_marginal h)).matrix_trace)

section Singular

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem gram_eigenvalue (A : Matrix ι ι ℂ) (i : Fin (Fintype.card ι)) :
    (isHermitian_conjTranspose_mul_self A).eigenvalues₀ i =
      A.toEuclideanLin.singularValues i ^ 2 := by
  rw [A.toEuclideanLin.sq_singularValues_fin finrank_euclideanSpace i, IsHermitian.eigenvalues₀]
  have aux {S T : EuclideanSpace ℂ ι →ₗ[ℂ] EuclideanSpace ℂ ι}
      (hS : S.IsSymmetric) (hT : T.IsSymmetric) (heq : S = T) :
      hS.eigenvalues finrank_euclideanSpace i = hT.eigenvalues finrank_euclideanSpace i := by
    subst T
    rfl
  apply aux
  rw [← toEuclideanLin_conjTranspose_eq_adjoint]
  exact Matrix.toLpLin_mul_same 2 Aᴴ A

private theorem sum_gram (A : Matrix ι ι ℂ) (f : ℝ → ℝ) :
    ∑ i ∈ Finset.range (Fintype.card ι), f (A.toEuclideanLin.singularValues i ^ 2) =
      ∑ i : ι, f ((isHermitian_conjTranspose_mul_self A).eigenvalues i) := by
  rw [← Fin.sum_univ_eq_sum_range]
  simp_rw [← gram_eigenvalue, IsHermitian.eigenvalues]
  exact ((Fintype.equivOfCardEq (Fintype.card_fin _) : Fin (Fintype.card ι) ≃ ι).symm.sum_comp
    (fun i ↦ f ((isHermitian_conjTranspose_mul_self A).eigenvalues₀ i))).symm

/-- The square sum uses exactly the column count, including any zero singular values. -/
theorem sum_sq_singularValues_eq_trace (A : Matrix ι ι ℂ) :
    ∑ i ∈ Finset.range (Fintype.card ι), A.toEuclideanLin.singularValues i ^ 2 =
      (trace (Aᴴ * A)).re := by
  rw [sum_gram A (fun x ↦ x), (isHermitian_conjTranspose_mul_self A).trace_eq_sum_eigenvalues]
  simp only [Complex.re_sum, RCLike.ofReal_eq_complex_ofReal, Complex.ofReal_re]

/-- Recover the Atlas sum of singular values from the continuous matrix modulus.
This works at degenerate and rank-deficient matrices as well. -/
theorem traceNorm_eq_re_trace_abs (A : Matrix (Spin m) (Spin m) ℂ) :
    traceNorm A = (trace (CFC.abs A)).re := by
  have hc : Fintype.card (Spin m) = 2 ^ m := by simp [Spin]
  have hs := sum_gram A Real.sqrt
  simp only [Real.sqrt_sq (LinearMap.singularValues_nonneg _ _)] at hs
  rw [traceNorm, ← hc, hs, CFC.abs, star_eq_conjTranspose,
    CFC.sqrt_eq_real_sqrt _ (posSemidef_conjTranspose_mul_self A).nonneg, cfcₙ_eq_cfc,
    (isHermitian_conjTranspose_mul_self A).cfc_eq, Matrix.IsHermitian.cfc,
    Unitary.conjStarAlgAut_apply, trace_mul_cycle, Unitary.coe_star_mul_self, one_mul,
    trace_diagonal]
  simp only [Function.comp_apply, Complex.re_sum, RCLike.ofReal_eq_complex_ofReal,
    Complex.ofReal_re]

open scoped Matrix.Norms.L2Operator in
theorem continuous_traceNorm (m : ℕ) : Continuous (traceNorm (m := m)) := by
  have hc : Continuous (CFC.abs : Matrix (Spin m) (Spin m) ℂ → Matrix (Spin m) (Spin m) ℂ) :=
    CFC.continuous_abs
  exact (Complex.continuous_re.comp hc.matrix_trace).congr fun A ↦ (traceNorm_eq_re_trace_abs A).symm

theorem continuous_defect (h : m ≤ n) : Continuous (defect m n h) :=
  (continuous_traceNorm m).comp ((continuous_marginal h).sub continuous_const)

theorem traceNorm_sq_le (A : Matrix (Spin m) (Spin m) ℂ) :
    traceNorm A ^ 2 ≤ (2 : ℝ) ^ m * (trace (Aᴴ * A)).re := by
  have hc : Fintype.card (Spin m) = 2 ^ m := by simp [Spin]
  rw [traceNorm, ← sum_sq_singularValues_eq_trace, hc]
  simpa only [Finset.card_range, Nat.cast_pow, Nat.cast_ofNat] using
    (sq_sum_le_card_mul_sum_sq (s := Finset.range (2 ^ m))
      (f := fun i ↦ A.toEuclideanLin.singularValues i))

end Singular

/-- The exact trace correction, for any Hermitian trace-one matrix. -/
theorem centered_traceNorm_sq_le {A : Matrix (Spin m) (Spin m) ℂ} (hA : A.IsHermitian)
    (htr : A.trace = 1) :
    traceNorm (A - ((2 : ℂ) ^ m)⁻¹ • 1) ^ 2 ≤ (2 : ℝ) ^ m * (trace (A * A)).re - 1 := by
  have hc : Fintype.card (Spin m) = 2 ^ m := by simp [Spin]
  apply (traceNorm_sq_le _).trans
  have heq : (A - ((2 : ℂ) ^ m)⁻¹ • 1)ᴴ = A - ((2 : ℂ) ^ m)⁻¹ • 1 := by
    simp [conjTranspose_sub, conjTranspose_smul, hA.eq]
  rw [heq, sub_mul, mul_sub, mul_sub, Matrix.mul_smul, Matrix.smul_mul, Matrix.smul_mul,
    Matrix.mul_one, Matrix.one_mul, Matrix.one_mul]
  have hC : (2 : ℂ)^m ≠ 0 := pow_ne_zero m two_ne_zero
  have hR : (2 : ℝ)^m ≠ 0 := pow_ne_zero m two_ne_zero
  simp only [trace_sub, trace_smul, htr, trace_one, hc, smul_eq_mul, mul_one, Nat.cast_pow,
    Nat.cast_ofNat, inv_mul_cancel₀ hC, sub_self, sub_zero, Complex.sub_re]
  have hinv : (((2 : ℂ) ^ m)⁻¹).re = ((2 : ℝ) ^ m)⁻¹ := by
    rw [← Complex.ofReal_re (((2 : ℝ) ^ m)⁻¹), Complex.ofReal_inv, Complex.ofReal_pow,
      Complex.ofReal_ofNat]
  rw [hinv, mul_sub, mul_inv_cancel₀ hR]

/-- Purity manuscript, after (25). Only normalization is needed, without parity or simplicity. -/
theorem defect_sq_le_localPurity_sub_one (h : m ≤ n) {ψ : Spin n → ℂ}
    (hψ : (∑ w, Complex.normSq (ψ w)) = 1) :
    defect m n h ψ ^ 2 ≤ localPurity m n h ψ - 1 :=
  centered_traceNorm_sq_le (isHermitian_marginal h ψ) (by rw [trace_marginal, hψ, Complex.ofReal_one])

end SYK
