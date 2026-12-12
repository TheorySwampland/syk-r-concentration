module

public import SYK.MomentMeasurement

/-!
# Covariance with a bounded Hermitian test

Taking the real part symmetrizes the trace pairing for Hermitian arguments.
Positivity of a centered square yields the covariance bound used in
angular.md (6), even before restricting to orthogonal input directions.
-/

@[expose] public section

noncomputable section

open Matrix
open scoped Matrix MatrixOrder Matrix.Norms.L2Operator ComplexOrder

namespace SYK.Measurement

variable {σ : Type*} [Fintype σ] [DecidableEq σ]
    {ρ A X : Matrix σ σ ℂ}

/-- The order of two Hermitian factors does not affect the real part of their
expectation in a Hermitian state. -/
lemma mean_mul_swap (hρ : ρ.IsHermitian) (hA : A.IsHermitian) (hX : X.IsHermitian) :
    mean ρ (A * X) = mean ρ (X * A) := by
  have h : star (ρ * (A * X)).trace = (ρ * (X * A)).trace := by
    rw [← trace_conjTranspose, conjTranspose_mul, conjTranspose_mul, hρ.eq, hA.eq, hX.eq,
      trace_mul_comm]
  rw [mean_apply, mean_apply, ← h, Complex.star_def, Complex.conj_re]

lemma mean_sq_nonneg (hρ : ρ.PosSemidef) (hA : A.IsHermitian) : 0 ≤ mean ρ (A * A) := by
  apply mean_nonneg hρ
  simpa only [hA.star_eq] using star_mul_self_nonneg A

lemma mean_sq_le_norm_sq (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (hA : A.IsHermitian) :
    mean ρ (A * A) ≤ ‖A‖^2 := by
  have h := mean_mono hρ (CStarAlgebra.star_mul_le_algebraMap_norm_sq A)
  rw [hA.star_eq, Algebra.algebraMap_eq_smul_one, map_smul, smul_eq_mul, mean_one htr,
    mul_one] at h
  exact h

/-- Covariance with a fixed test, as a real-linear functional. -/
def covariance (ρ A : Matrix σ σ ℂ) : Matrix σ σ ℂ →ₗ[ℝ] ℝ where
  toFun X := mean ρ (X*A) - mean ρ X * mean ρ A
  map_add' X Y := by rw [Matrix.add_mul, map_add, map_add, add_mul]; ring
  map_smul' r X := by
    rw [Matrix.smul_mul, map_smul, map_smul, RingHom.id_apply, smul_eq_mul,
      smul_eq_mul, smul_eq_mul]
    ring

lemma covariance_apply (ρ A X : Matrix σ σ ℂ) :
    covariance ρ A X = mean ρ (X*A) - mean ρ X * mean ρ A := rfl

theorem mean_mul_sq_le (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hY : X.IsHermitian) (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) :
    (mean ρ (X*A))^2 ≤ mean ρ (X*X) := by
  let c := mean ρ (X*A)
  have hT : (X - c • A).IsHermitian := hY.sub (hA.smul (star_trivial _))
  have hT₂ := mean_sq_nonneg hρ hT
  have hE : mean ρ ((X - c • A) * (X - c • A)) =
      mean ρ (X*X) - 2*c^2 + c^2 * mean ρ (A*A) := by
    unfold c
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul, map_sub,
      map_smul, smul_eq_mul, mean_mul_swap hρ.isHermitian hA hY]
    ring
  rw [hE] at hT₂
  have hAA : mean ρ (A*A) ≤ 1 := (mean_sq_le_norm_sq hρ htr hA).trans
    ((pow_le_pow_left₀ (norm_nonneg _) ha 2).trans_eq (one_pow _))
  change c^2 ≤ _
  linarith only [hT₂, mul_le_mul_of_nonneg_left hAA (sq_nonneg c)]

theorem covariance_sq_le_variance (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hX : X.IsHermitian) (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) :
    (covariance ρ A X)^2 ≤ variance ρ X := by
  let Y := X - mean ρ X • (1 : Matrix σ σ ℂ)
  let c := covariance ρ A X
  have hY : Y.IsHermitian := hX.sub (Matrix.isHermitian_one.smul (star_trivial _))
  have hY₂ : mean ρ (Y * Y) = variance ρ X := by
    unfold Y variance
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.one_mul, Matrix.mul_one, map_sub, map_smul, smul_eq_mul, mean_one htr]
    ring
  have hYA : mean ρ (Y * A) = c := by
    unfold Y c
    rw [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, map_sub, map_smul, smul_eq_mul,
      covariance_apply]
  have h := mean_mul_sq_le hρ htr hY hA ha
  rw [hY₂, hYA] at h
  exact h

theorem abs_covariance_le_norm (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hX : X.IsHermitian) (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) :
    |covariance ρ A X| ≤ ‖X‖ := by
  rw [← sq_le_sq₀ (abs_nonneg _) (norm_nonneg _), sq_abs]
  exact (covariance_sq_le_variance hρ htr hX hA ha).trans
    ((sub_le_self _ (sq_nonneg _)).trans (mean_sq_le_norm_sq hρ htr hX))

end SYK.Measurement
