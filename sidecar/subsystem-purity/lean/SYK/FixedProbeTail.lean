module

public import SYK.SurrogateTest
public import SYK.ResidualCover
public import SYK.TiltPairTail
public import SYK.MomentUpper
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# The fixed test event before the finite list of rotations

The length estimate, the two-slot remainders and all the tests of earlier
columns are imposed in the original ordering. The penalty for the pair of
columns `i,j` is the absolute sum of the entries of X and L in (17).
-/

@[expose] public section

noncomputable section

namespace SYK.Tilt

open MeasureTheory Finset Function
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

variable {m n : ℕ}

abbrev PairIndex (m : ℕ) :=
  {ij : Fin (2*m) × Fin (2*m) // ij.1 ≠ ij.2}

abbrev SlotIndex (m : ℕ) := Σ ij : PairIndex m, Active ij.val.2

abbrev ProbeIndex (m : ℕ) :=
  {q : Fin (2*m) × Finset (Fin (2*m)) × Finset (Fin (2*m)) //
    q.1 ∈ q.2.1 ∧ q.2.2 ⊆ q.2.1 ∧ q.1 ∉ q.2.2}

variable (ρ : Density n) (c t : ℝ)

def pairPenalty (v : Fin (2*m) → V n) (i j : Fin (2*m)) : ℝ :=
  |colL ρ.val v j (pairScale ρ.val v i j)| + |colX ρ.val v i j|

def frameData (v : Fin (2*m) → V n) : ReplacementData m n :=
  ⟨v, colPred ρ.val v (2*c), colSurrogateClip ρ.val v (2*c)⟩

theorem measurable_pairPenalty (i j : Fin (2*m)) :
    Measurable fun v => pairPenalty ρ v i j := by
  have hl : Measurable fun v : Fin (2*m) → V n => colL ρ.val v j (pairScale ρ.val v i j) := by
    refine Finset.measurable_sum _ fun s _ => ?_
    exact (continuous_colCoeff ρ.val ρ.property.1 ρ.property.2 s.val).measurable.mul
      (measurable_pairScale ρ i j s)
  exact (continuous_abs.measurable.comp hl).add
    (continuous_abs.measurable.comp (measurable_colX ρ i j))

def fixedProbe (v : Fin (2*m) → V n) : Prop :=
  FixedResidualTests ρ.val (frameData ρ c v) (pairPenalty ρ v) (6*c) c t

private theorem measurable_all {Ω α : Type*} [MeasurableSpace Ω] [Countable α]
    {P : Ω → α → Prop} (h : ∀ a, MeasurableSet {ω | P ω a}) :
    MeasurableSet {ω | ∀ a, P ω a} := by
  rw [Set.ofPred_forall]
  exact MeasurableSet.iInter h

private theorem measurable_if {Ω : Type*} [MeasurableSpace Ω]
    {A : Prop} {P : Ω → Prop} (h : A → MeasurableSet {ω | P ω}) :
    MeasurableSet {ω | A → P ω} := by
  by_cases ha : A
  · simpa only [ha, true_implies] using h ha
  · simp [ha]

theorem measurableSet_fixedProbe :
    MeasurableSet {v : Fin (2*m) → V n | fixedProbe ρ c t v} := by
  unfold fixedProbe FixedResidualTests
  rw [Set.ofPred_and, Set.ofPred_and]
  refine MeasurableSet.inter ?_ (MeasurableSet.inter ?_ ?_)
  · refine measurable_all fun i => ?_
    exact measurableSet_le
      ((measurable_colPred _ i ρ.property.1 ρ.property.2 (2*c)).norm.pow_const 2)
      measurable_const
  · refine measurable_all fun i => measurable_all fun j => measurable_if fun _ => ?_
    exact measurableSet_le
      (((measurable_colPred _ j ρ.property.1 ρ.property.2 (2*c)).sub
        (measurable_colSurrogateClip ρ (2*c) i j)).norm)
      ((measurable_const.mul (measurable_pairPenalty ρ i j)).add measurable_const)
  · refine measurable_all fun i => measurable_all fun s => measurable_if fun _ =>
      measurable_all fun J => measurable_if fun _ => measurable_if fun _ => ?_
    exact measurableSet_le (measurable_colProbe ρ (2*c) i s J).norm measurable_const

/-- The remainder budget absorbs the cardinality of the set of active
supports, with slack for the case of small tilt. -/
def slotTolerance (m : ℕ) (c t : ℝ) : ℝ := t / (2*c * (2 : ℝ) ^ (2*m) + 1)

theorem slotTolerance_pos (m : ℕ) {c t : ℝ} (hc : 0 ≤ c) (ht : 0 < t) :
    0 < slotTolerance m c t := by
  unfold slotTolerance
  positivity

theorem slotTolerance_budget (m : ℕ) {c t : ℝ} (hc : 0 ≤ c) (ht : 0 < t) :
    2*c * (2 : ℝ) ^ (2*m) * slotTolerance m c t ≤ t := by
  have h := slotTolerance_pos m hc ht
  calc
    _ ≤ (2*c * (2 : ℝ) ^ (2*m) + 1) * slotTolerance m c t :=
      mul_le_mul_of_nonneg_right (le_add_of_nonneg_right zero_le_one) h.le
    _ = t := mul_div_cancel₀ t (by positivity : 2*c * (2 : ℝ) ^ (2*m) + 1 ≠ 0)

def lengthTest (v : Fin (2*m) → V n) (i : Fin (2*m)) : Prop :=
  ‖colPred ρ.val v (2*c) i‖ ^ 2 ≤ cutoff (2*c) + t/2 + (t/2)^2

def slotTest (v : Fin (2*m) → V n) (a : SlotIndex m) : Prop :=
  let i := a.1.val.1
  let j := a.1.val.2
  ‖colRemainder ρ.val v i j (pairScale ρ.val v i j) (gammaResponse ρ.val)
    a.2 (colError ρ.val v (2*c) i)‖ ≤ slotTolerance m c t

def historyTest (v : Fin (2*m) → V n) (a : ProbeIndex m) : Prop :=
  ‖colProbe ρ.val v (2*c) a.val.1 a.val.2.1 a.val.2.2‖ ≤ t

theorem fixedProbe_of_tests {c t : ℝ} (hc : 0 < c) (ht : t ∈ Set.Ioo (0 : ℝ) 1)
    (v : Fin (2*m) → V n) (hv : Orthonormal ℝ v)
    (hy : ∀ i, lengthTest ρ c t v i) (hr : ∀ a, slotTest ρ c t v a)
    (htest : ∀ a, historyTest ρ c t v a) : fixedProbe ρ c t v := by
  have hcut : cutoff (2*c) = replacementScale c := by
    unfold cutoff replacementScale
    rw [add_comm (1 : ℝ) (2*c)]
  have hlength (i) : ‖colPred ρ.val v (2*c) i‖ ^ 2 ≤ replacementScale c + t := by
    have h := hy i
    unfold lengthTest at h
    rw [hcut] at h
    nlinarith [ht.1, ht.2, mul_nonneg ht.1.le (sub_nonneg.mpr ht.2.le)]
  have hb (i) : ‖colPred ρ.val v (2*c) i‖ ≤ 2 := by
    nlinarith [hlength i, (replacementScale_mem hc).2, ht.2]
  refine ⟨hlength, ?_, ?_⟩
  · intro i j hji
    have hg : ‖colError ρ.val v (2*c) i‖ ≤ 3 := by
      unfold colError
      refine (norm_sub_le _ _).trans ?_
      rw [hv.1 i]
      linarith [hb i]
    have h := colSurrogateClip_error ρ.val v hv ρ.property.1 ρ.property.2
      (show 0 ≤ 2*c by positivity) (Ne.symm hji) (pairScale ρ.val v i j)
      (gammaResponse ρ.val) hg ((norm_gammaResponse_le ρ _).trans hg)
      (slotTolerance_pos m hc.le ht.1).le
      (fun s => hr ⟨⟨(i,j), Ne.symm hji⟩, s⟩) (hb j)
    rw [show 2*c*3 = 6*c by ring] at h
    exact h.trans (add_le_add_right (slotTolerance_budget m hc.le ht.1) _)
  · intro i s hi J hJ hiJ
    exact htest ⟨(i,s,J), hi, hJ, hiJ⟩

end SYK.Tilt

end

/-!
## Uniform failure probability for the original ordering of the frame

All finite unions are over sets of indices determined only by the
subsystem size. The state and the ambient dimension may change freely.
-/


noncomputable section

namespace SYK.Tilt

open MeasureTheory Filter
open scoped ComplexOrder Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

variable {m n : ℕ} {c t : ℝ}

def lengthCost (m n : ℕ) (c t : ℝ) : ℝ :=
  (2 : ℝ) ^ (2*m-2) * columnCost m n c / ((t/2)^2 / (1+2*c))^2

def fixedFailure (m n : ℕ) (c t : ℝ) : ℝ :=
  Fintype.card (Fin (2*m)) * lengthCost m n c t +
  Fintype.card (SlotIndex m) * pairCost m n c (slotTolerance m c t) +
  Fintype.card (ProbeIndex m) * (probeCost m t * columnCost m n c)

private theorem finite_failure_le {Ω α : Type*} [MeasurableSpace Ω] [Fintype α]
    (μ : Measure Ω) [IsFiniteMeasure μ] (P : Ω → α → Prop) {a : ℝ}
    (h : ∀ i, μ.real {ω | ¬ P ω i} ≤ a) :
    μ.real {ω | ¬ ∀ i, P ω i} ≤ (Fintype.card α : ℝ) * a := by
  let bad := fun i => {ω | ¬ P ω i}
  have hs : {ω | ¬ ∀ i, P ω i} ⊆ ⋃ i, bad i := by
    intro ω hω
    exact Set.mem_iUnion.mpr (not_forall.mp hω)
  calc
    _ ≤ μ.real (⋃ i, bad i) := measureReal_mono hs
    _ ≤ ∑ i, μ.real (bad i) := measureReal_iUnion_fintype_le bad
    _ ≤ ∑ _ : α, a := Finset.sum_le_sum fun i _ => h i
    _ = (Fintype.card α : ℝ) * a := by simp

/-- A fixed-frame good event with a uniform, explicit upper bound on its
failure probability under the original purity tilt. -/
theorem fixedProbe_failure (hm : 1 ≤ m) (hmn : m ≤ n) {X : Fin (2*m) → V n}
    (hX : Orthonormal ℝ X) (ρ : Density n) (hg : Quadratic.Good n ρ)
    (hc : 0 < c) (ht : t ∈ Set.Ioo (0 : ℝ) 1) :
    (frameTilt X ρ c).real {R | fixedProbe ρ c t (R ∘ X)}ᶜ ≤ fixedFailure m n c t := by
  let ν := frameTilt X ρ c
  letI : IsProbabilityMeasure ν := frameTilt_probability X ρ hmn hX c
  let Y := fun R : Frame n => lengthTest ρ c t (R ∘ X)
  let A := fun R : Frame n => slotTest ρ c t (R ∘ X)
  let H := fun R : Frame n => historyTest ρ c t (R ∘ X)
  have hy : ν.real {R | ¬ ∀ i, Y R i} ≤
      Fintype.card (Fin (2*m)) * lengthCost m n c t := by
    refine finite_failure_le ν Y ?_
    intro i
    simp only [Y, lengthTest, not_le]
    exact colPred_cutoff_tail X i ρ hm hmn hX hc.le (half_pos ht.1)
  have ha : ν.real {R | ¬ ∀ a, A R a} ≤
      Fintype.card (SlotIndex m) * pairCost m n c (slotTolerance m c t) := by
    refine finite_failure_le ν A ?_
    intro a
    simp only [A, slotTest, not_le]
    exact pairRemainder_tail hm hmn hX ρ hg hc.le (slotTolerance_pos m hc.le ht.1)
      a.1.property a.2
  have hh : ν.real {R | ¬ ∀ a, H R a} ≤
      Fintype.card (ProbeIndex m) * (probeCost m t * columnCost m n c) := by
    refine finite_failure_le ν H ?_
    intro a
    simp only [H, historyTest, not_le]
    exact colProbe_tail hm hmn hX ρ hc.le ht.1 a.property.1 a.property.2.1 a.property.2.2
  have hs : {R : Frame n | fixedProbe ρ c t (R ∘ X)}ᶜ ⊆
      ({R | ¬ ∀ i, Y R i} ∪ {R | ¬ ∀ a, A R a}) ∪ {R | ¬ ∀ a, H R a} := by
    intro R hR
    by_contra hn
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hn
    exact hR (fixedProbe_of_tests ρ hc ht _ (hX.comp_linearIsometryEquiv R)
      hn.1.1 hn.1.2 hn.2)
  change ν.real _ ≤ _
  exact (measureReal_mono hs).trans
    ((measureReal_union_le _ _).trans (add_le_add
      ((measureReal_union_le _ _).trans (add_le_add hy ha)) hh))

theorem fixedFailure_tendsto (m : ℕ) (c t : ℝ) :
    Tendsto (fun n => fixedFailure m n c t) atTop (𝓝 0) := by
  have hsize : Tendsto (fun n : ℕ => 2 * (n : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have hcost : Tendsto (fun n => columnCost m n c) atTop (𝓝 0) :=
    (tendsto_const_nhds (x := (16 + 8*(m : ℝ)) * (1+2*c))).div_atTop hsize
  have hlen : Tendsto (fun n => lengthCost m n c t) atTop (𝓝 0) := by
    simpa only [lengthCost, mul_zero, zero_div] using
      (hcost.const_mul ((2 : ℝ) ^ (2*m-2))).div_const (((t/2)^2 / (1+2*c))^2)
  have hpair := pairCost_tendsto m c (slotTolerance m c t)
  simpa only [fixedFailure, mul_zero, add_zero] using
    (((hlen.const_mul (Fintype.card (Fin (2*m)) : ℝ)).add
      (hpair.const_mul (Fintype.card (SlotIndex m) : ℝ))).add
        ((hcost.const_mul (probeCost m t)).const_mul (Fintype.card (ProbeIndex m) : ℝ)))

abbrev LowState (n : ℕ) := {ρ : Density n // Quadratic.Good n ρ}

/-- Totalization below the first meaningful dimension. All geometric
identities are used only after `n ≥ m`. -/
def testedFrame (m n : ℕ) (R : Frame n) : Fin (2*m) → V n :=
  if h : m ≤ n then R ∘ initial h else fun _ => 0

theorem testedFrame_of_le (hmn : m ≤ n) (R : Frame n) :
    testedFrame m n R = R ∘ initial hmn := dite_eq_left hmn

theorem testedFrame_orthonormal (hmn : m ≤ n) (R : Frame n) :
    Orthonormal ℝ (testedFrame m n R) := by
  rw [testedFrame_of_le hmn]
  exact (initial_orthonormal hmn).comp_linearIsometryEquiv R

/-- Uniformity in the state at each size, before an adaptive rotation. -/
theorem uniform_fixed_probe (m : ℕ) (hm : 1 ≤ m) :
    UniformFixedResidualTests (G := LowState) (nSpin := id) frameLaw
      (fun n x => samplePurity m n x.val) (fun _ x => x.val.val)
      (fun n => 2 * (n : ℝ)) m
      (fun n x c R => frameData x.val c (testedFrame m n R))
      (fun n x R => pairPenalty x.val (testedFrame m n R))
      (fun c => 6*c) atTop := by
  intro c hc t ht δ hδ
  filter_upwards [eventually_ge_atTop m,
    (fixedFailure_tendsto m c t).eventually (gt_mem_nhds hδ)] with n hmn hn
  intro x
  have hM : Measurable (fun R : Frame n => R ∘ initial hmn) :=
    Measurable.of_eval fun j => haar_measurable_apply (initial hmn j)
  change MeasurableSet {R : Frame n | fixedProbe x.val c t (testedFrame m n R)} ∧
    (purityTilt (frameLaw n) (samplePurity m n x.val) (2 * (n : ℝ)) c).real
      {R : Frame n | fixedProbe x.val c t (testedFrame m n R)}ᶜ ≤ δ
  simp_rw [testedFrame_of_le hmn]
  rw [← frameTilt_initial x.val hmn c]
  exact ⟨hM (measurableSet_fixedProbe x.val c t),
    (fixedProbe_failure hm hmn (initial_orthonormal hmn) x.val x.property hc ht).trans hn.le⟩

end SYK.Tilt
