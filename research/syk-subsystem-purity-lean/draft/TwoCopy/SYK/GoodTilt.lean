module

public import SYK.ProbePenalty
public import SYK.BlockAction
public import SYK.BlockData
import Mathlib.Tactic.Positivity

/-!
# From tilted residual tests to the arbitrary-state upper tail

A finite list of right rotations imposes all required tests on a single
measurable event. Only after passing to this event is a suitable rotation
chosen at each sample. The complete variance-splitting argument then removes
the restriction to low-variance states.
-/

@[expose] public section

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
