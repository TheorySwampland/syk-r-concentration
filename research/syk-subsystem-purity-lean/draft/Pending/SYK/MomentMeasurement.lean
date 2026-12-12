module

public import SYK.MomentKraus
public import Mathlib.Analysis.Matrix.Order

/-!
# Two-outcome measurement on mixed states

The posterior state is the normalized matrix sandwich. The two weighted means
are calculated without division by a small eigenvalue. The bound on the
nonselective disturbance applies to every Hermitian test in the same norm.
-/

@[expose] public section

noncomputable section

open Matrix
open scoped Matrix MatrixOrder Matrix.Norms.L2Operator ComplexOrder

namespace SYK.Measurement

variable {σ : Type*} [Fintype σ] [DecidableEq σ]

/-- Real part of the expectation, linear over the reals. -/
def mean (ρ : Matrix σ σ ℂ) : Matrix σ σ ℂ →ₗ[ℝ] ℝ where
  toFun X := (ρ * X).trace.re
  map_add' X Y := by rw [Matrix.mul_add, trace_add, Complex.add_re]
  map_smul' r X := by
    simp only [Matrix.mul_smul, trace_smul, Complex.smul_re, RingHom.id_apply]

@[simp] lemma mean_apply (ρ X : Matrix σ σ ℂ) : mean ρ X = (ρ * X).trace.re := rfl

variable {ρ Q X : Matrix σ σ ℂ}

lemma mean_one (htr : ρ.trace = 1) : mean ρ 1 = 1 := by
  rw [mean_apply, Matrix.mul_one, htr, Complex.one_re]

lemma mean_nonneg (hρ : ρ.PosSemidef) (hX : 0 ≤ X) : 0 ≤ mean ρ X := by
  have h := (Complex.nonneg_iff.mp
    (hρ.mul_mul_conjTranspose_same (CFC.sqrt X)).trace_nonneg).1
  have hM : (CFC.sqrt X).IsHermitian := (CFC.sqrt_nonneg X).posSemidef.isHermitian
  rw [hM.eq, trace_mul_cycle, CFC.sqrt_mul_sqrt_self X hX, trace_mul_comm] at h
  exact h

lemma mean_mono (hρ : ρ.PosSemidef) : Monotone (mean ρ) := by
  intro X Y h
  rw [← sub_nonneg, ← map_sub]
  exact mean_nonneg hρ (sub_nonneg.mpr h)

/-- Numerical range bound on a Hermitian observable for any density matrix. -/
theorem abs_mean_le_norm (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (hX : X.IsHermitian) :
    |mean ρ X| ≤ ‖X‖ := by
  have h₁ := mean_mono hρ (IsSelfAdjoint.neg_algebraMap_norm_le_self X hX.isSelfAdjoint)
  have h₂ := mean_mono hρ (IsSelfAdjoint.le_algebraMap_norm_self X hX.isSelfAdjoint)
  rw [Algebra.algebraMap_eq_smul_one, map_neg, map_smul, smul_eq_mul, mean_one htr, mul_one] at h₁
  rw [Algebra.algebraMap_eq_smul_one, map_smul, smul_eq_mul, mean_one htr, mul_one] at h₂
  exact abs_le.mpr ⟨h₁,h₂⟩

/-- Born weight of the branch labeled by `Q`. -/
def weight (ρ Q : Matrix σ σ ℂ) : ℝ := (1 + mean ρ Q)/2

lemma weight_neg (ρ Q : Matrix σ σ ℂ) : weight ρ (-Q) = 1 - weight ρ Q := by
  unfold weight
  rw [map_neg]
  ring

theorem weight_mem (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) : weight ρ Q ∈ Set.Ioo 0 1 := by
  have h := abs_le.mp (abs_mean_le_norm hρ htr hQ)
  have hq : ‖Q‖ < 1 := by nlinarith only [hn]
  unfold weight
  constructor <;> linarith

/-- The unnormalized posterior density matrix. -/
def rawPost (ρ Q : Matrix σ σ ℂ) := kraus Q * ρ * kraus Q

/-- The posterior state for the branch with effect `(1+Q)/2`. -/
def post (ρ Q : Matrix σ σ ℂ) := (weight ρ Q)⁻¹ • rawPost ρ Q

lemma rawPost_posSemidef (hρ : ρ.PosSemidef) (Q : Matrix σ σ ℂ) :
    (rawPost ρ Q).PosSemidef := by
  have hM := (kraus_nonneg Q).posSemidef.isHermitian
  simpa only [rawPost, hM.eq] using hρ.mul_mul_conjTranspose_same (kraus Q)

lemma trace_rawPost (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) :
    (rawPost ρ Q).trace = (weight ρ Q : ℂ) := by
  apply Complex.ext
  · rw [rawPost, trace_mul_cycle, kraus_sq hQ.isSelfAdjoint hn, trace_mul_comm,
      ← mean_apply, effect, map_smul, smul_eq_mul, map_add, mean_one htr,
      Complex.ofReal_re, weight]
    ring
  · rw [Complex.ofReal_im]
    exact (Complex.nonneg_iff.mp (rawPost_posSemidef hρ Q).trace_nonneg).2.symm

theorem post_density (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) :
    (post ρ Q).PosSemidef ∧ (post ρ Q).trace = 1 := by
  have hw := (weight_mem hρ htr hQ hn).1
  constructor
  · exact (smul_nonneg (inv_nonneg.mpr hw.le) (rawPost_posSemidef hρ Q).nonneg).posSemidef
  · rw [post, trace_smul, trace_rawPost hρ htr hQ hn, Complex.real_smul,
      ← Complex.ofReal_mul, inv_mul_cancel₀ hw.ne', Complex.ofReal_one]

lemma weight_mul_post_mean (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) (X : Matrix σ σ ℂ) :
    weight ρ Q * mean (post ρ Q) X = mean ρ (kraus Q * X * kraus Q) := by
  have hw := (weight_mem hρ htr hQ hn).1
  rw [mean_apply, post, Matrix.smul_mul, trace_smul, Complex.smul_re, smul_eq_mul,
    mul_inv_cancel_left₀ hw.ne', rawPost, mean_apply,
    Matrix.mul_assoc (kraus Q) ρ (kraus Q), Matrix.mul_assoc (kraus Q) (ρ * kraus Q) X,
    trace_mul_comm (kraus Q)]
  simp only [Matrix.mul_assoc]

/-- The real variance on the state, for Hermitian `Q`. -/
def variance (ρ Q : Matrix σ σ ℂ) : ℝ := mean ρ (Q * Q) - (mean ρ Q)^2

theorem plus_shift (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) :
    weight ρ Q * (mean (post ρ Q) Q - mean ρ Q) = variance ρ Q / 2 := by
  rw [mul_sub, weight_mul_post_mean hρ htr hQ hn, kraus_commute hQ.isSelfAdjoint hn,
    Matrix.mul_assoc, kraus_sq hQ.isSelfAdjoint hn, effect, Matrix.mul_smul,
    Matrix.mul_add, Matrix.mul_one, map_smul, smul_eq_mul, map_add, weight, variance]
  ring

theorem minus_shift (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) :
    (1 - weight ρ Q) * (mean (post ρ (-Q)) Q - mean ρ Q) = -variance ρ Q / 2 := by
  have hh := plus_shift hρ htr hQ.neg (by simpa using hn)
  rw [weight_neg, variance, neg_mul_neg, map_neg, map_neg, neg_sq] at hh
  unfold variance
  linarith only [hh]

/-- The averaged expectation changes by at most `3/2` times the commutator
norm, with no factor depending on the dimension or on the state. -/
theorem mean_disturbance (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (hQ : Q.IsHermitian) (hn : ‖Q‖^2 ≤ 1/2) (hX : X.IsHermitian) :
    |mean ρ X - (weight ρ Q * mean (post ρ Q) X +
      (1-weight ρ Q) * mean (post ρ (-Q)) X)| ≤ (3/2) * ‖Q*X-X*Q‖ := by
  have hHerm (P : Matrix σ σ ℂ) : (kraus P * X * kraus P).IsHermitian := by
    have hM := (kraus_nonneg P).posSemidef.isHermitian
    rw [Matrix.IsHermitian, conjTranspose_mul, conjTranspose_mul, hM.eq, hX.eq, Matrix.mul_assoc]
  rw [← weight_neg, weight_mul_post_mean hρ htr hQ hn,
    weight_mul_post_mean hρ htr hQ.neg (by simpa using hn), abs_sub_comm,
    ← map_add, ← map_sub]
  exact (abs_mean_le_norm hρ htr (((hHerm Q).add (hHerm (-Q))).sub hX)).trans
    (norm_kraus_disturbance_le hQ.isSelfAdjoint hn X)

end SYK.Measurement
