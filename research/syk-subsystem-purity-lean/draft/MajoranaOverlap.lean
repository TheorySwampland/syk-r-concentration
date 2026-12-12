module

public import SYK.QuarticMoment
import Mathlib.Data.Finset.Lattice.Lemmas
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Analysis.SpecificLimits.Basic

/-!
# The exact overlap sign and the fourth-moment limit

This supplementary file identifies the algebraic crossing sign with the
combinatorial expression in the manuscript. The nonempty-band estimate
only needs the finite lower bound from QuarticMoment.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory Filter
open scoped Classical Matrix Topology

namespace SYK

variable {n : ℕ}

theorem majorana_anticomm_quartetProduct {i : Fin (2 * n)} {a : Quartet n}
    (hi : i ∈ quarticSupport a) :
    majorana n i * quartetProduct a = -(quartetProduct a * majorana n i) := by
  have hm := mul_wordOf_generator (majorana n) (fun ⦃_ _⦄ h => majorana_anticommute h)
    i (quarticSupport a)
  have he : Even (quarticSupport a).card := by rw [quarticSupport_card]; exact ⟨2, rfl⟩
  rw [ite_eq_left (iff_of_true hi he)] at hm
  rw [← word_quarticSupport]
  exact hm

theorem quartetProduct_swap (a b : Quartet n) :
    quartetProduct a * quartetProduct b =
      ((-1 : ℂ) ^ (quarticSupport a ∩ quarticSupport b).card) •
        (quartetProduct b * quartetProduct a) := by
  have h (l : List (Fin (2 * n))) (hl : l.Nodup) :
      (l.map (majorana n)).prod * quartetProduct b =
        ((-1 : ℂ) ^ (l.toFinset ∩ quarticSupport b).card) •
          (quartetProduct b * (l.map (majorana n)).prod) := by
    induction l with
    | nil => simp
    | cons i l ih =>
      obtain ⟨hi, ht⟩ := List.nodup_cons.mp hl
      rw [List.map_cons, List.prod_cons, List.toFinset_cons, mul_assoc, ih ht,
        Matrix.mul_smul, ← mul_assoc (majorana n i) (quartetProduct b)]
      by_cases hb : i ∈ quarticSupport b
      · have hnot : i ∉ l.toFinset ∩ quarticSupport b := by simp [hi]
        rw [majorana_anticomm_quartetProduct hb, neg_mul, smul_neg,
          Finset.insert_inter_of_mem hb, Finset.card_insert_of_notMem hnot,
          pow_succ, mul_neg_one, neg_smul, mul_assoc]
      · rw [majorana_comm_quartetProduct hb, Finset.insert_inter_of_notMem hb, mul_assoc]
  rw [← word_quarticSupport a, word, wordOf]
  simpa only [Finset.sort_toFinset] using
    h ((quarticSupport a).sort (· ≤ ·)) ((quarticSupport a).sort_nodup _)

theorem crossingSign_eq_overlap (hn : 0 < n) (a b : Quartet n) :
    crossingSign a b = (-1 : ℝ) ^ (quarticSupport a ∩ quarticSupport b).card := by
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin hn]
    positivity
  have h : evenQuartic a * evenQuartic b =
      ((-1 : ℂ) ^ (quarticSupport a ∩ quarticSupport b).card) •
        (evenQuartic b * evenQuartic a) := by
    unfold evenQuartic
    rw [neg_mul_neg, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
      ← positiveBlock_mul (parity_comm_quartetProduct b), quartetProduct_swap a b]
    rfl
  have hcast (k : ℕ) : (-1 : ℂ)^k = (((-1 : ℝ)^k : ℝ) : ℂ) := by simp
  apply mul_right_cancel₀ hd
  rw [← trace_evenQuartic_cross, h, Matrix.smul_mul, Matrix.smul_mul,
    mul_assoc _ (evenQuartic a) (evenQuartic a), evenQuartic_sq, mul_one, evenQuartic_sq,
    Matrix.trace_smul, Matrix.trace_one, smul_eq_mul, hcast, Complex.re_ofReal_mul,
    Complex.natCast_re]

theorem evenMoment_four_overlaps (hn : 8 < 2 * n) :
    (∫ J, evenMoment n 4 J ∂couplingLaw n) =
      2 + (∑ a : Quartet n, ∑ b : Quartet n,
        (-1 : ℝ) ^ (quarticSupport a ∩ quarticSupport b).card) /
          ((2 * n).choose 4 : ℝ)^2 := by
  rw [evenMoment_four_formula hn]
  simp_rw [crossingSign_eq_overlap (show 0 < n by omega)]

theorem evenMoment_four_limit :
    Tendsto (fun n => ∫ J, evenMoment n 4 J ∂couplingLaw n) atTop (𝓝 3) := by
  have hd : Tendsto (fun n : ℕ => ((2 * n : ℕ) : ℝ)) atTop atTop := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using
      (tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num : (0 : ℝ) < 2))
  have hz := (tendsto_const_nhds (x := (32 : ℝ))).div_atTop hd
  have hl : Tendsto (fun n : ℕ => (3 : ℝ) - 32 / ((2 * n : ℕ) : ℝ)) atTop (𝓝 3) := by
    simpa only [sub_zero] using (tendsto_const_nhds (x := (3 : ℝ))).sub hz
  have hn : ∀ᶠ n : ℕ in atTop, 8 < 2 * n :=
    (eventually_ge_atTop 5).mono fun _ h => by omega
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl tendsto_const_nhds
    (hn.mono fun _ h => (evenMoment_four_bounds h).1)
    (hn.mono fun _ h => (evenMoment_four_bounds h).2)

end SYK

#check @SYK.evenMoment_four_overlaps
#print axioms SYK.evenMoment_four_overlaps
#check @SYK.evenMoment_four_limit
#print axioms SYK.evenMoment_four_limit
