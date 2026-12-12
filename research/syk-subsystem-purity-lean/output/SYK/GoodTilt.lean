module

public import SYK.FixedProbeTail
public import SYK.ParsevalGradient
public import SYK.TiltPairTail
public import SYK.SmallPair
public import SYK.PrefixChange
public import SYK.ParsevalRotation
public import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Reading the two entries tested on the compact matrix set
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

variable {m n : ℕ}

/-- The two entries are in opposite orders. The first comes from replacing
one argument in a Riesz vector and the second from its projection. -/
theorem pairPenalty_eq (ρ : Density n) {v : Fin (2*m) → V n}
    (hv : Orthonormal ℝ v) (i j : Fin (2*m)) :
    pairPenalty ρ v i j =
      |contractionL ρ.val (gamma ∘ v) j i| + |contractionX ρ.val (gamma ∘ v) i j| := by
  rw [pairPenalty, colL_eq_contractionL ρ.val hv i j, colX,
    colH_inner_flip ρ.val hv j i]

end SYK.Tilt

end

/-!
## Realizing a local basis choice by right multiplication on the Haar group

The extension to all columns is fixed before the frame is drawn. No
measurability in that extension or in the basis choice is needed.
-/

noncomputable section

open MeasureTheory
open scoped InnerProductSpace Matrix ComplexOrder
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {m n : ℕ}

def blockMatrix (q : BasisChoice m) : Frame m := q.1.repr.symm

@[simp] lemma blockMatrix_single (q : BasisChoice m) (i : Fin (2*m)) :
    blockMatrix q (EuclideanSpace.single i 1) = q.1 i :=
  q.1.repr_symm_single i

/-- Select any extension of the prescribed small frame to an ambient isometry. -/
def extension (h : m ≤ n) (q : BasisChoice m) : Frame n :=
  Classical.choose (exists_rotation_of_frame h
    (rotateColumns_orthonormal (Tilt.initial_orthonormal h) (blockMatrix q)))

lemma extension_initial (h : m ≤ n) (q : BasisChoice m) (j : Fin (2*m)) :
    extension h q (Tilt.initial h j) =
      rotateColumns (Tilt.initial h) (blockMatrix q) j :=
  Classical.choose_spec (exists_rotation_of_frame h
    (rotateColumns_orthonormal (Tilt.initial_orthonormal h) (blockMatrix q))) j

def blockAct (m n : ℕ) (q : BasisChoice m) (R : Frame n) : Frame n :=
  R * (if h : m ≤ n then extension h q else 1)

theorem measurePreserving_blockAct (m n : ℕ) (q : BasisChoice m) :
    MeasurePreserving (blockAct m n q) (frameLaw n) (frameLaw n) :=
  measurePreserving_mul_right _ _

theorem testedFrame_blockAct (h : m ≤ n) (q : BasisChoice m) (R : Frame n) :
    Tilt.testedFrame m n (blockAct m n q R) =
      rotateColumns (Tilt.testedFrame m n R) (blockMatrix q) := by
  rw [Tilt.testedFrame_of_le h, Tilt.testedFrame_of_le h, blockAct, dite_eq_left h]
  funext j
  change R (extension h q (Tilt.initial h j)) =
    rotateColumns (R ∘ Tilt.initial h) (blockMatrix q) j
  rw [extension_initial, rotateColumns, rotateColumns, map_sum]
  simp only [map_smul, Function.comp_apply]

theorem samplePurity_testedFrame (h : m ≤ n) (ρ : Density n) (R : Frame n) :
    samplePurity m n ρ R =
      ∑ s : Finset (Fin (2*m)), frameCoeff ρ.val (gamma ∘ Tilt.testedFrame m n R) s ^ 2 := by
  rw [samplePurity_of_le h, Tilt.testedFrame_of_le h]
  rfl

theorem samplePurity_blockAct (m n : ℕ) (ρ : Density n) (q : BasisChoice m) (R : Frame n) :
    samplePurity m n ρ (blockAct m n q R) = samplePurity m n ρ R := by
  by_cases h : m ≤ n
  · rw [samplePurity_testedFrame h, testedFrame_blockAct h, samplePurity_testedFrame h]
    exact sum_frameCoeff_sq_rotateColumns h (Tilt.testedFrame_orthonormal h R)
      ρ.val ρ.property.1 (blockMatrix q)
  · simp [samplePurity, h]

end SYK

end

/-!
## The finite cover applies to the physical contraction matrices

An explicit radius suffices. Each entry is bounded by the number of
subsets, by the unitary word bound on each factor. The rank-one expansion
therefore gives a common operator-norm bound for every ambient dimension.
-/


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
  simp only [matrixAction, _root_.sum_apply, _root_.smul_apply, rankOne_apply,
    inner_sum, real_inner_smul_right, EuclideanSpace.inner_single_left,
    EuclideanSpace.inner_single_right]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [map_one, one_mul, starRingEnd_apply, star_trivial]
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
  have he (k : Fin (2*m)) : ‖(EuclideanSpace.single k 1 : V m)‖ = 1 := by simp
  simpa only [norm_smul, norm_rankOne, he, mul_one, Real.norm_eq_abs] using hM i j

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
    refine (mul_le_of_le_one_left (abs_nonneg _) ?_).trans ?_
    · exact ho _
    · exact frameCoeff_abs_le_one _ _ ρ.property.1 ρ.property.2 hh hs s
  · simp only [contractionX, Matrix.of_apply]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun s _ => ?_)
    rw [abs_mul]
    refine (mul_le_of_le_one_left (abs_nonneg _) ?_).trans ?_ <;> exact ho _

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

end

/-!
## From tilted residual tests to the arbitrary-state upper tail

A finite list of right rotations imposes all required tests on a single
measurable event. Only after passing to this event is a suitable rotation
chosen at each sample. The complete variance-splitting argument then removes
the restriction to low-variance states.
-/


noncomputable section

namespace SYK.Tilt

open Filter MeasureTheory
open scoped Topology ComplexOrder TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

/-- Pointwise column witnesses exist off a set of vanishing tilted mass. -/
theorem good_residual_frames (m : ℕ) (hm : 1 ≤ m) :
    UniformResidualFrames (G := LowState) (n := id) frameLaw
      (fun n x => samplePurity m n x.val) (fun _ x => x.val.val)
      (fun n => 2 * (n : ℝ)) m atTop := by
  refine uniform_residual_frames_of_cover (G := LowState) (nSpin := id)
    frameLaw (fun n x => samplePurity m n x.val) (fun _ x => x.val.val)
    (fun n => 2 * (n : ℝ)) m
    (fun n x c R => frameData x.val c (testedFrame m n R))
    (fun n x R => pairPenalty x.val (testedFrame m n R))
    (fun c => 6*c)
    (smallPairs m (blockBound m)) (compact_smallPairs m (blockBound m))
    blockTest continuous_blockTest (exists_zero_blockTest (blockBound m))
    (fun n x R => blockData m n x.val R) (blockAct m) Prod.snd
    ?_ ?_ ?_ ?_ ?_ ?_ (uniform_fixed_probe m hm)
  · filter_upwards [eventually_ge_atTop m] with n hmn
    exact fun x R => blockData_mem hmn x.val R
  · exact Eventually.of_forall fun n q => measurePreserving_blockAct m n q
  · exact Eventually.of_forall fun n x => ⟨(continuous_samplePurity m n x.val).measurable,
      samplePurity_blockAct m n x.val⟩
  · filter_upwards [eventually_ge_atTop m] with n hmn
    intro x R q t ht htest j k hkj hs
    exact penalty_le_of_blockTest hmn x.val R q t ht htest j k hkj hs
  · intro c _
    filter_upwards [eventually_ge_atTop m] with n hmn
    intro x R
    exact ⟨testedFrame_orthonormal hmn R, samplePurity_testedFrame hmn x.val R⟩
  · intro c hc
    positivity

/-- The exact cutoff (9) for the class in angular.md (2). -/
theorem goodTilt (m : ℕ) (hm : 1 ≤ m) : Quadratic.GoodTilt m := by
  unfold Quadratic.GoodTilt
  exact uniform_tilted_cutoff_of_residual_frames (G := LowState) (n := id)
    frameLaw (fun n x => samplePurity m n x.val) (fun _ x => x.val.val)
    (fun n => 2 * (n : ℝ)) m (fun _ x => x.val.property)
    (Eventually.of_forall fun n x =>
      ⟨(continuous_samplePurity m n x.val).measurable, samplePurity_mem_Icc m n x.val⟩)
    (good_residual_frames m hm)

/-- Arbitrary mixed states, at every size. The exponent uses the number
of Majoranas, twice the number of spins. -/
theorem uniform_haar_upper (m : ℕ) (hm : 1 ≤ m) :
    UniformPurityTail frameLaw (samplePurity m) (fun n => 2 * (n : ℝ)) m atTop :=
  Quadratic.uniform_purity_tail_of_good_tilt m hm (goodTilt m hm)

theorem haar_purity_upper (m : ℕ) (hm : 1 ≤ m)
    {r η : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m) (hη : 0 < η) :
    ∀ᶠ n in atTop, ∀ ρ : Density n,
      (frameLaw n).real {R | r < samplePurity m n ρ R} ≤
        Real.exp (2 * (n : ℝ) * ((m : ℝ)/2 * Real.log (2 - r ^ (1/(m : ℝ))) + η)) :=
  uniformPurityTail_rpow frameLaw (samplePurity m) (fun n => 2 * (n : ℝ)) m hm
    (uniform_haar_upper m hm) hr hr' hη

end SYK.Tilt
