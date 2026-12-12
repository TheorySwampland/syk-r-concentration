module

public import SYK.FixedProbe
public import SYK.MomentQuadraticTail
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-!
# Uniform failure probability for the original ordering of the frame

All finite unions are over sets of indices determined only by the
subsystem size. The state and the ambient dimension may change freely.
-/

@[expose] public section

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
    _ = _ := by simp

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
