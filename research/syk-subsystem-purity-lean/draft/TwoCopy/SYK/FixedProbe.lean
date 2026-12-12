module

public import SYK.SurrogateTest
public import SYK.SurrogateBound
public import SYK.ResidualCover
public import SYK.TiltPairTail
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
