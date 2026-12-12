module

public import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Order
public import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.Rpow.Order
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NoncommRing
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity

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
