module

public import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Order
public import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.Rpow.Order
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NoncommRing
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity
public import Mathlib.Analysis.Matrix.Order

/-!
# The two Kraus operators in angular.md

For `M = √((1+Q)/2)`, the lower bound `M ≥ 1/3` makes the equation
`M C + C M = [M²,X]` for `C = [M,X]` a contraction estimate after subtracting
two copies of `C`. This gives dimension-independent constants without a
functional-calculus power series.
-/

@[expose] public section

noncomputable section

namespace SYK.Measurement

variable {A : Type*} [CStarAlgebra A] [PartialOrder A] [StarOrderedRing A]

/-- The two effects are obtained by replacing `Q` by `-Q`. -/
def effect (Q : A) : A := (1/2:ℝ) • (1 + Q)

/-- The positive Kraus operator for the plus branch. -/
def kraus (Q : A) : A := CFC.sqrt (effect Q)

variable {Q : A}

lemma effect_bounds (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    (1/9:ℝ) • (1:A) ≤ effect Q ∧ effect Q ≤ 1 := by
  have hnorm : ‖Q‖ ≤ 3/4 := by nlinarith only [hn]
  have hu : Q ≤ (3/4:ℝ) • (1:A) := by
    refine (IsSelfAdjoint.le_algebraMap_norm_self _ hQ).trans ?_
    rw [Algebra.algebraMap_eq_smul_one]
    exact smul_le_smul_of_nonneg_right hnorm zero_le_one
  have hl : (-(3/4):ℝ) • (1:A) ≤ Q := by
    refine le_trans ?_ (IsSelfAdjoint.neg_algebraMap_norm_le_self _ hQ)
    rw [Algebra.algebraMap_eq_smul_one, neg_smul]
    exact neg_le_neg (smul_le_smul_of_nonneg_right hnorm zero_le_one)
  have hadd (c : ℝ) : (1:A) + c • (1:A) = (1+c) • (1:A) := by rw [add_smul, one_smul]
  unfold effect
  constructor
  · calc
      _ ≤ (1/2:ℝ) • ((1:A) + (-(3/4):ℝ) • (1:A)) := by
        rw [hadd, smul_smul]
        exact smul_le_smul_of_nonneg_right (by norm_num) zero_le_one
      _ ≤ _ := smul_le_smul_of_nonneg_left (add_le_add_right hl _) (by norm_num)
  · calc
      _ ≤ (1/2:ℝ) • ((1:A) + (3/4:ℝ) • (1:A)) :=
        smul_le_smul_of_nonneg_left (add_le_add_right hu _) (by norm_num)
      _ ≤ (1:ℝ) • (1:A) := by
        rw [hadd, smul_smul]
        exact smul_le_smul_of_nonneg_right (by norm_num) zero_le_one
      _ = 1 := one_smul _ _

lemma kraus_nonneg (Q : A) : 0 ≤ kraus Q := CFC.sqrt_nonneg _

lemma kraus_sq (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    kraus Q * kraus Q = effect Q :=
  CFC.sqrt_mul_sqrt_self _ (le_trans
    (smul_nonneg (by norm_num : (0:ℝ) ≤ 1/9) zero_le_one) (effect_bounds hQ hn).1)

lemma kraus_bounds (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    (1/3:ℝ) • (1:A) ≤ kraus Q ∧ kraus Q ≤ 1 := by
  have h := effect_bounds hQ hn
  have h1 : 0 ≤ (1/3:ℝ) • (1:A) := smul_nonneg (by norm_num) zero_le_one
  have he : ((1/3:ℝ) • (1:A)) * ((1/3:ℝ) • (1:A)) = (1/9:ℝ) • (1:A) := by
    rw [smul_mul_assoc, mul_smul_comm, one_mul, smul_smul]
    norm_num
  constructor
  · have hl := CFC.sqrt_le_sqrt _ _ h.1
    rw [← he, CFC.sqrt_mul_self _ h1] at hl
    exact hl
  · exact (CFC.sqrt_le_sqrt _ _ h.2).trans_eq CFC.sqrt_one

lemma norm_kraus_le (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    ‖kraus Q‖ ≤ 1 :=
  (CStarAlgebra.norm_le_one_iff_of_nonneg _ (kraus_nonneg Q)).mpr (kraus_bounds hQ hn).2

lemma norm_one_sub_kraus_le (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    ‖1 - kraus Q‖ ≤ 2/3 := by
  obtain ⟨hl,hu⟩ := kraus_bounds hQ hn
  rw [CStarAlgebra.norm_le_iff_le_algebraMap _ (by norm_num) (sub_nonneg.mpr hu),
    Algebra.algebraMap_eq_smul_one]
  refine (sub_le_sub_left hl 1).trans_eq ?_
  rw [show (2/3:ℝ) = 1 - 1/3 by norm_num, sub_smul, one_smul]

lemma kraus_complete (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    kraus Q * kraus Q + kraus (-Q) * kraus (-Q) = 1 := by
  rw [kraus_sq hQ hn, kraus_sq hQ.neg (by simpa using hn), effect, effect,
    ← smul_add, show (1:A) + Q + (1 + -Q) = (1:A) + 1 by abel,
    smul_add, ← add_smul, show (1/2:ℝ) + 1/2 = 1 by norm_num, one_smul]

/-- Commutator estimate for a single outcome, also for non-self-adjoint tests. -/
theorem norm_kraus_commutator_le (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) (X : A) :
    ‖kraus Q * X - X * kraus Q‖ ≤ (3/4) * ‖Q * X - X * Q‖ := by
  let M := kraus Q
  let C := M * X - X * M
  have hs : M * M * X - X * (M * M) = (1/2:ℝ) • (Q * X - X * Q) := by
    unfold M
    rw [kraus_sq hQ hn, effect, smul_mul_assoc, mul_smul_comm, add_mul, mul_add,
      one_mul, mul_one, ← smul_sub, add_sub_add_left_eq_sub]
  have hdecomp : (2:ℝ) • C = ((1-M) * C + C * (1-M)) + (1/2:ℝ) • (Q * X-X * Q) := by
    rw [← hs, two_smul]
    unfold C
    noncomm_ring
  have ha : ‖(1-M) * C‖ ≤ (2/3) * ‖C‖ :=
    (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right
      (norm_one_sub_kraus_le hQ hn) (norm_nonneg _))
  have hb : ‖C * (1-M)‖ ≤ ‖C‖ * (2/3) :=
    (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_left
      (norm_one_sub_kraus_le hQ hn) (norm_nonneg _))
  have htotal : 2 * ‖C‖ ≤ ‖(1-M) * C‖ + ‖C * (1-M)‖ + (1/2) * ‖Q * X - X * Q‖ := by
    calc
      _ = ‖(2:ℝ) • C‖ := by rw [norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
      _ ≤ _ := by
        rw [hdecomp]
        refine (norm_add_le _ _).trans (add_le_add (norm_add_le _ _) ?_)
        rw [norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
  change ‖C‖ ≤ _
  linarith only [ha,hb,htotal]

theorem kraus_commute (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) :
    kraus Q * Q = Q * kraus Q := by
  have h := norm_kraus_commutator_le hQ hn Q
  apply sub_eq_zero.mp
  apply norm_le_zero_iff.mp
  simpa only [sub_self, norm_zero, mul_zero] using h

/-- The full two-outcome disturbance bound for the Heisenberg observable. -/
theorem norm_kraus_disturbance_le (hQ : IsSelfAdjoint Q) (hn : ‖Q‖^2 ≤ 1/2) (X : A) :
    ‖kraus Q * X * kraus Q + kraus (-Q) * X * kraus (-Q) - X‖ ≤
      (3/2) * ‖Q * X - X * Q‖ := by
  let M := kraus Q
  let P := kraus (-Q)
  have hneg : ‖-Q‖^2 ≤ 1/2 := by simpa using hn
  have hsum : M*M + P*P = 1 := kraus_complete hQ hn
  have hmain : M * X * M + P * X * P - X =
      (M*X-X*M)*M + (P*X-X*P)*P := by
    calc
      _ = ((M*X-X*M)*M + (P*X-X*P)*P) + X * (M*M + P*P) - X := by noncomm_ring
      _ = _ := by rw [hsum, mul_one, add_sub_cancel_right]
  have hp : ‖P*X-X*P‖ ≤ (3/4) * ‖Q*X-X*Q‖ := by
    have hh := norm_kraus_commutator_le hQ.neg hneg X
    rw [show (-Q)*X-X*(-Q) = -(Q*X-X*Q) by noncomm_ring, norm_neg] at hh
    exact hh
  have hm : ‖(M*X-X*M)*M‖ ≤ (3/4) * ‖Q*X-X*Q‖ :=
    (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _)
      (norm_kraus_le hQ hn)).trans (norm_kraus_commutator_le hQ hn X))
  have hp' : ‖(P*X-X*P)*P‖ ≤ (3/4) * ‖Q*X-X*Q‖ :=
    (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _)
      (norm_kraus_le hQ.neg hneg)).trans hp)
  change ‖M*X*M + P*X*P - X‖ ≤ _
  rw [hmain]
  exact (norm_add_le _ _).trans (by linarith only [hm,hp'])

end SYK.Measurement

end

/-!
## Two-outcome measurement on mixed states

The posterior state is the normalized matrix sandwich. The two weighted means
are calculated without division by a small eigenvalue. The bound on the
nonselective disturbance applies to every Hermitian test in the same norm.
-/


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
