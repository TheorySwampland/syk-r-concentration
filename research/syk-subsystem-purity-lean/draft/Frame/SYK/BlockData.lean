module

public import SYK.BlockAction
public import SYK.ParsevalRotation
public import SYK.ProbePenalty
public import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Ring

/-!
# The finite cover applies to the physical contraction matrices

An explicit radius suffices. Each entry is bounded by the number of
subsets, by the unitary word bound on each factor. The rank-one expansion
therefore gives a common operator-norm bound for every ambient dimension.
-/

@[expose] public section

noncomputable section

open InnerProductSpace
open scoped InnerProductSpace Matrix ComplexOrder
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {m n : ℕ}

def matrixAction (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ) : V m →L[ℝ] V m :=
  ∑ i, ∑ j, M i j • rankOne ℝ (EuclideanSpace.single i 1 : V m)
    (EuclideanSpace.single j 1 : V m)

theorem inner_matrixAction (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ) (x y : V m) :
    ⟪x, matrixAction M y⟫_ℝ = ∑ i, ∑ j, x i * y j * M i j := by
  simp only [matrixAction, _root_.sum_apply, ContinuousLinearMap.smul_apply, rankOne_apply,
    inner_sum, real_inner_smul_right, EuclideanSpace.inner_single_left,
    EuclideanSpace.inner_single_right]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [map_one, one_mul, mul_one, starRingEnd_apply, star_trivial]
  ring

theorem matrixAction_skew (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ)
    (hM : ∀ i j, M i j = -M j i) (x y : V m) :
    ⟪matrixAction M x,y⟫_ℝ = -⟪x,matrixAction M y⟫_ℝ := by
  rw [real_inner_comm, inner_matrixAction, inner_matrixAction, Finset.sum_comm]
  simp only [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [hM j i, mul_neg, mul_comm (y j) (x i)]

theorem matrixAction_symmetric (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ)
    (hM : ∀ i j, M i j = M j i) (x y : V m) :
    ⟪matrixAction M x,y⟫_ℝ = ⟪x,matrixAction M y⟫_ℝ := by
  rw [real_inner_comm, inner_matrixAction, inner_matrixAction, Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [hM j i, mul_comm (y j) (x i)]

def blockBound (m : ℕ) : ℝ :=
  ∑ _i : Fin (2*m), ∑ _j : Fin (2*m), ∑ _s : Finset (Fin (2*m)), (1 : ℝ)

theorem norm_matrixAction_le (M : Matrix (Fin (2*m)) (Fin (2*m)) ℝ)
    (hM : ∀ i j, |M i j| ≤ ∑ _s : Finset (Fin (2*m)), (1 : ℝ)) :
    ‖matrixAction M‖ ≤ blockBound m := by
  unfold matrixAction blockBound
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ =>
    (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_))
  simpa only [norm_smul, norm_rankOne, EuclideanSpace.norm_single, norm_one,
    mul_one, Real.norm_eq_abs] using hM i j

theorem orderedCoeff_abs_le_one (ρ : Density n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (l : List (Fin (2*m))) :
    |orderedCoeff ρ.val (gamma ∘ v) l| ≤ 1 := by
  rw [orderedCoeff]
  split
  · refine (Complex.abs_re_le_norm _).trans ?_
    rw [norm_mul, norm_pow, Complex.norm_I, one_pow, one_mul]
    obtain ⟨hh, hs, _⟩ := gamma_orthonormal hv
    refine norm_trace_mul_le_of_scaled_isometry _ _ 1 ρ.property.1 ρ.property.2 zero_le_one ?_
    rw [list_prod_unitary (gamma ∘ v) hh hs, Complex.ofReal_one, one_pow, one_smul]
  · rw [abs_zero]
    exact zero_le_one

def blockData (m n : ℕ) (ρ : Density n) (R : Frame n) : SmallPair m :=
  let β := gamma ∘ Tilt.testedFrame m n R
  (matrixAction (contractionL ρ.val β), matrixAction (contractionX ρ.val β))

theorem blockData_mem (h : m ≤ n) (ρ : Density n) (R : Frame n) :
    blockData m n ρ R ∈ smallPairs m (blockBound m) := by
  have hv := Tilt.testedFrame_orthonormal h R
  obtain ⟨hh, hs, ha⟩ := gamma_orthonormal hv
  have ho := orderedCoeff_abs_le_one ρ hv
  refine ⟨?_, matrixAction_skew _ (contractionL_skew _ _ ha),
    matrixAction_symmetric _ (contractionX_symmetric _ _)⟩
  rw [Metric.mem_closedBall, dist_zero_right, Prod.norm_def]
  refine max_le (norm_matrixAction_le _ fun i j => ?_) (norm_matrixAction_le _ fun i j => ?_)
  · simp only [contractionL, Matrix.of_apply]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun s _ => ?_)
    rw [abs_mul]
    exact mul_le_one₀ (ho _) (abs_nonneg _)
      (frameCoeff_abs_le_one _ _ ρ.property.1 ρ.property.2 hh hs s)
  · simp only [contractionX, Matrix.of_apply]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun s _ => ?_)
    rw [abs_mul]
    exact mul_le_one₀ (ho _) (abs_nonneg _) (ho _)

/-- Covariance transfers both matrix entries to one fixed rotation. -/
theorem pairPenalty_blockAct (h : m ≤ n) (ρ : Density n) (R : Frame n)
    (q : BasisChoice m) (j k : Fin (2*m)) :
    Tilt.pairPenalty ρ (Tilt.testedFrame m n (blockAct m n q R)) j k =
      pairEntry q (blockData m n ρ R) j k := by
  have hv := Tilt.testedFrame_orthonormal h R
  rw [Tilt.pairPenalty_eq ρ (Tilt.testedFrame_orthonormal h _), testedFrame_blockAct h,
    contractionL_rotateColumns h hv ρ.val ρ.property.1,
    contractionX_rotateColumns h hv ρ.val ρ.property.1,
    columnMatrix_congruence_apply, columnMatrix_congruence_apply]
  simp only [blockMatrix_single, pairEntry, blockData, inner_matrixAction]

theorem penalty_le_of_blockTest (h : m ≤ n) (ρ : Density n) (R : Frame n)
    (q : BasisChoice m) (t : ℝ) (ht : 0 < t)
    (htest : ∀ z, |blockTest q z (blockData m n ρ R)| < t)
    (j k : Fin (2*m)) (hkj : k ≠ j) (hs : j ∈ q.2 ↔ k ∈ q.2) :
    Tilt.pairPenalty ρ (Tilt.testedFrame m n (blockAct m n q R)) j k ≤ 2*t := by
  rw [pairPenalty_blockAct h]
  have he := (le_abs_self _).trans_lt (htest (j,k))
  simp only [blockTest, ite_eq_left (show k ≠ j ∧ (j ∈ q.2 ↔ k ∈ q.2)
    from ⟨hkj, hs⟩)] at he
  exact he.le.trans (by rw [two_mul]; exact le_add_of_nonneg_right ht.le)

end SYK
