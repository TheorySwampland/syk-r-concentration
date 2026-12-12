module

public import SYK.TiltPair
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Uniform two-slot error under the purity tilt

The direction law is the original tilted Haar section. The test can use
its entire residual, including components along the fixed tail. The
quadratic variance condition is needed only for this two-slot estimate.
-/

@[expose] public section
noncomputable section

open Filter MeasureTheory Real Function
open scoped Topology ComplexOrder TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Tilt

variable {m n : ℕ} {X : Fin (2*m) → V n} {i j : Fin (2*m)} {c ε : ℝ}

/-- The term with `2 * (2*m)` bounds the rows and columns meeting the
fixed support. Retaining its ambient denominator gives a uniform limit. -/
def pairCost (m n : ℕ) (c ε : ℝ) : ℝ :=
  (16 + 8 * (m : ℝ)) * (1 + 2*c) *
    (2 * (2 * (n : ℝ)) ^ (-(1/8:ℝ)) + 2 * ((2*m : ℕ) : ℝ) / (2*n)) / ε^2

theorem pairCost_nonneg (m n : ℕ) (hc : 0 ≤ c) (ε : ℝ) : 0 ≤ pairCost m n c ε := by
  unfold pairCost
  positivity

theorem pairCost_tendsto (m : ℕ) (c ε : ℝ) :
    Tendsto (fun n => pairCost m n c ε) atTop (𝓝 0) := by
  have hN : Tendsto (fun n : ℕ => 2 * (n : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have h₁ := ((tendsto_rpow_neg_atTop (by norm_num : (0 : ℝ) < 1/8)).comp hN).const_mul 2
  have h₂ := (tendsto_const_nhds (x := 2 * ((2*m : ℕ) : ℝ))).div_atTop hN
  simpa only [pairCost, comp_def, mul_zero, zero_add, zero_div] using
    ((h₁.add h₂).const_mul ((16 + 8 * (m : ℝ)) * (1 + 2*c))).div_const (ε^2)

private lemma pairCost_ge (hn : 0 < n) (hc : 0 ≤ c) {k : ℕ} (hk : k ≤ 2*m) :
    columnCost m n c * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) + 2*k) / ε^2 ≤
      pairCost m n c ε := by
  have hN : 0 < 2 * (n : ℝ) := by positivity
  have hkm : (k : ℝ) ≤ ((2*m : ℕ) : ℝ) := Nat.cast_le.mpr hk
  calc
    _ ≤ columnCost m n c * (2 * (2 * (n : ℝ) * (2 * (n : ℝ))^(-(1/8:ℝ))) +
        2 * ((2*m : ℕ) : ℝ)) / ε^2 :=
      div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_left (add_le_add le_rfl
          (mul_le_mul_of_nonneg_left hkm zero_le_two)) (columnCost_nonneg hc)) (sq_nonneg _)
    _ = _ := by
      unfold pairCost columnCost
      refine congrArg (fun u : ℝ => u / ε^2) ?_
      field_simp <;> ring

theorem measurable_pairRemainder (ρ : Density n) (k : ℝ) (i j : Fin (2*m)) (s : Active j) :
    Measurable fun v : Fin (2*m) → V n => colRemainder ρ.val v i j
      (pairScale ρ.val v i j) (gammaResponse ρ.val) s (colError ρ.val v k i) := by
  let y := fun v : Fin (2*m) → V n => colError ρ.val v k i
  have hy : Measurable y := measurable_colResidual ρ k i
  have hu : Measurable fun v : Fin (2*m) → V n => update v i (y v) := by
    refine Measurable.of_eval fun l => ?_
    by_cases hl : l = i
    · subst l
      simp only [update_self]
      exact hy
    · simp only [update_of_ne hl]
      exact measurable_pi_apply _
  have hs : Measurable fun v : Fin (2*m) → V n => colSlot ρ.val v i j s.val (y v) := by
    by_cases hi : i ∈ s.val
    · simp only [colSlot, ite_eq_left hi]
      exact (continuous_colRep ρ.val j ρ.property.1 ρ.property.2 s.val).measurable.comp hu
    · simp only [colSlot, ite_eq_right hi]
      exact measurable_const
  exact hs.sub ((measurable_pairScale ρ i j s).smul ((measurable_gammaResponse ρ).comp hy))

/-- The full (16) bound for each word that can contribute to (17).
The good-state condition is uniform in the basis in which it is tested. -/
theorem pairRemainder_tail (hm : 1 ≤ m) (hmn : m ≤ n) (hX : Orthonormal ℝ X)
    (ρ : Density n) (hg : Quadratic.Good n ρ) (hc : 0 ≤ c) (hε : 0 < ε)
    (hij : i ≠ j) (s : Active j) :
    (frameTilt X ρ c).real {R | ε <
      ‖colRemainder ρ.val (R ∘ X) i j (pairScale ρ.val (R ∘ X) i j)
        (gammaResponse ρ.val) s (colError ρ.val (R ∘ X) (2*c) i)‖} ≤ pairCost m n c ε := by
  by_cases hi : i ∈ s.val
  · have h : i ∈ s.val ∧ i ≠ j := ⟨hi,hij⟩
    let t := (s.val.erase j).erase i
    let a := t.orderEmbOfFin rfl
    have he := s.property.2
    rw [pairCard i j s h] at he
    have ht : Even t.card := (Nat.even_add.mp he).mpr even_two
    have hb := tilted_slotOperator_tail X i ρ hm hmn hX hg hc hε ht a a.injective
      (fun l => (pairTail_skip i j s l).1)
    have hcard : t.card ≤ 2*m := (Finset.card_le_univ t).trans_eq (Fintype.card_fin _)
    simp_rw [pairRemainder_norm ρ.val _ i j s h]
    exact hb.trans (pairCost_ge (hm.trans hmn) hc hcard)
  · simpa [colRemainder, colSlot, pairScale, hi, hε.le.not_gt] using
      pairCost_nonneg m n hc ε

end SYK.Tilt
