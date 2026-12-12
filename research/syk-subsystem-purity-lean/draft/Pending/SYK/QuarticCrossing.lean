module

public import SYK.QuarticTrace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

/-!
# The crossing term of the fourth SYK trace moment

Every pair of quartic involutions commutes or anticommutes. For disjoint
supports it commutes. For each first support the fraction of second
supports that meet it is at most `16 / (2*n)`.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Classical

namespace SYK

variable {n : ℕ}

theorem evenQuartic_comm_of_disjoint {a b : Quartet n}
    (h : Disjoint (quarticSupport a) (quarticSupport b)) :
    evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a := by
  have hm (i : Fin 4) : Commute (majorana n (a.val i)) (quartetProduct b) :=
    majorana_comm_quartetProduct (Finset.disjoint_left.mp h (mem_quarticSupport a i))
  have hfull : Commute (quartetProduct a) (quartetProduct b) :=
    (((hm 0).mul_left (hm 1)).mul_left (hm 2)).mul_left (hm 3)
  unfold evenQuartic
  rw [neg_mul_neg, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
    ← positiveBlock_mul (parity_comm_quartetProduct b), hfull.eq]

private theorem commute_or_neg_mul {R : Type*} [Ring R] {A B C : R}
    (hA : A * C = C * A ∨ A * C = -(C * A))
    (hB : B * C = C * B ∨ B * C = -(C * B)) :
    A * B * C = C * (A * B) ∨ A * B * C = -(C * (A * B)) := by
  rw [mul_assoc]
  rcases hA with hA | hA <;> rcases hB with hB | hB <;>
    rw [hB] <;> simp only [mul_neg, ← mul_assoc, hA, neg_mul, neg_neg, true_or, or_true]

theorem evenQuartic_comm_or_neg (a b : Quartet n) :
    evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a ∨
    evenQuartic a * evenQuartic b = -(evenQuartic b * evenQuartic a) := by
  have hm (i : Fin 4) :
      majorana n (a.val i) * quartetProduct b = quartetProduct b * majorana n (a.val i) ∨
      majorana n (a.val i) * quartetProduct b = -(quartetProduct b * majorana n (a.val i)) := by
    rw [← word_quarticSupport, word]
    have hw := mul_wordOf_generator (majorana n) (fun ⦃_ _⦄ h => majorana_anticommute h)
      (a.val i) (quarticSupport b)
    rw [hw]
    split
    · exact Or.inr rfl
    · exact Or.inl rfl
  have hfull : quartetProduct a * quartetProduct b = quartetProduct b * quartetProduct a ∨
      quartetProduct a * quartetProduct b = -(quartetProduct b * quartetProduct a) :=
    commute_or_neg_mul (commute_or_neg_mul (commute_or_neg_mul (hm 0) (hm 1)) (hm 2)) (hm 3)
  unfold evenQuartic
  rw [neg_mul_neg, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
    ← positiveBlock_mul (parity_comm_quartetProduct b)]
  rcases hfull with h | h
  · exact Or.inl (congrArg positiveBlock h)
  · right
    rw [h]
    rfl

/-- This sign is defined by the actual sector matrices, so the trace identity
also applies without a separate calculation of the overlap parity. -/
def crossingSign (a b : Quartet n) : ℝ :=
  if evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a then 1 else -1

theorem trace_evenQuartic_cross (a b : Quartet n) :
    (evenQuartic a * evenQuartic b * evenQuartic a * evenQuartic b).trace.re =
      crossingSign a b * Fintype.card (EvenSpin n) := by
  unfold crossingSign
  split
  · next h =>
      rw [h, mul_assoc _ (evenQuartic a) (evenQuartic a), evenQuartic_sq, mul_one,
        evenQuartic_sq, Matrix.trace_one, Complex.natCast_re, one_mul]
  · next h =>
      have hh := (evenQuartic_comm_or_neg a b).resolve_left h
      rw [hh, neg_mul, neg_mul, mul_assoc _ (evenQuartic a) (evenQuartic a), evenQuartic_sq,
        mul_one, evenQuartic_sq, Matrix.trace_neg, Matrix.trace_one, Complex.neg_re,
        Complex.natCast_re, neg_one_mul]

theorem card_quartets_at_most (i : Fin (2 * n)) :
    (Finset.univ.filter (fun a : Quartet n => i ∈ quarticSupport a)).card ≤
      (2 * n - 1).choose 3 := by
  let T := (Finset.univ.erase i).powersetCard 3
  have hT : T.card = (2 * n - 1).choose 3 := by
    rw [Finset.card_powersetCard, Finset.card_erase_of_mem (Finset.mem_univ i),
      Finset.card_univ, Fintype.card_fin]
  rw [← hT]
  apply Finset.card_le_card_of_injOn (fun a : Quartet n => (quarticSupport a).erase i)
  · intro a ha
    have hi := (Finset.mem_filter.mp ha).2
    refine Finset.mem_powersetCard.mpr ⟨?_, ?_⟩
    · intro j hj
      exact Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hj).1, Finset.mem_univ _⟩
    · rw [Finset.card_erase_of_mem hi, quarticSupport_card]
  · intro a ha b hb he
    apply quarticSupport_injective
    have hi := (Finset.mem_filter.mp ha).2
    have hj := (Finset.mem_filter.mp hb).2
    simpa only [Finset.insert_erase hi, Finset.insert_erase hj] using
      congrArg (insert i : Finset (Fin (2 * n)) → Finset (Fin (2 * n))) he

def intersectingQuartets (a : Quartet n) : Finset (Quartet n) :=
  Finset.univ.filter fun b => ¬ Disjoint (quarticSupport a) (quarticSupport b)

theorem card_intersectingQuartets (a : Quartet n) :
    (intersectingQuartets a).card ≤ 4 * (2 * n - 1).choose 3 := by
  let T := fun i : Fin (2 * n) =>
    Finset.univ.filter fun b : Quartet n => i ∈ quarticSupport b
  have hsub : intersectingQuartets a ⊆ (quarticSupport a).biUnion T := by
    intro b hb
    obtain ⟨i, hi, hj⟩ := Finset.not_disjoint_iff.mp (Finset.mem_filter.mp hb).2
    exact Finset.mem_biUnion.mpr ⟨i, hi, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩
  calc
    _ ≤ ((quarticSupport a).biUnion T).card := Finset.card_le_card hsub
    _ ≤ ∑ i ∈ quarticSupport a, (T i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ quarticSupport a, (2 * n - 1).choose 3 :=
      Finset.sum_le_sum fun i _ => card_quartets_at_most i
    _ = _ := by rw [Finset.sum_const, smul_eq_mul, quarticSupport_card]

theorem card_intersectingQuartets_scaled (hn : 0 < 2 * n) (a : Quartet n) :
    (2 * n) * (intersectingQuartets a).card ≤ 16 * (2 * n).choose 4 := by
  have he : (2 * n) * (2 * n - 1).choose 3 = (2 * n).choose 4 * 4 := by
    simpa only [Nat.sub_add_cancel hn] using Nat.add_one_mul_choose_eq (2 * n - 1) 3
  calc
    _ ≤ 2 * n * (4 * (2 * n - 1).choose 3) :=
      Nat.mul_le_mul_left _ (card_intersectingQuartets a)
    _ = _ := by rw [mul_left_comm, he]; ring

theorem sum_crossingSign_lower (hn : 0 < 2 * n) :
    ((2 * n).choose 4 : ℝ) ^ 2 * (1 - 32 / ((2 * n : ℕ) : ℝ)) ≤
      ∑ a : Quartet n, ∑ b : Quartet n, crossingSign a b := by
  have hn' : (0 : ℝ) < ((2 * n : ℕ) : ℝ) := by exact_mod_cast hn
  have hb (a b : Quartet n) :
      1 - 2 * (if b ∈ intersectingQuartets a then (1 : ℝ) else 0) ≤ crossingSign a b := by
    by_cases h : Disjoint (quarticSupport a) (quarticSupport b)
    · simp [intersectingQuartets, h, crossingSign, evenQuartic_comm_of_disjoint h]
    · simp only [intersectingQuartets, Finset.mem_filter, Finset.mem_univ, true_and, h,
        not_false_eq_true, ↓reduceIte, crossingSign]
      split <;> norm_num
  calc
    _ = ∑ _a : Quartet n, ((2 * n).choose 4 : ℝ) * (1 - 32 / ((2 * n : ℕ) : ℝ)) := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ, card_quartet, pow_two, mul_assoc]
    _ ≤ _ := by
      refine Finset.sum_le_sum fun a _ => le_trans ?_ (Finset.sum_le_sum fun b _ => hb a b)
      rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one,
        Finset.card_univ, card_quartet, ← Finset.mul_sum, Finset.sum_ite_mem, Finset.univ_inter,
        Finset.sum_const, nsmul_eq_mul, mul_one, mul_sub, mul_one, ← mul_div_assoc,
        sub_le_sub_iff_left, le_div_iff₀ hn']
      have hh : ((2 * n : ℕ) : ℝ) * (intersectingQuartets a).card ≤
          16 * ((2 * n).choose 4 : ℝ) := by exact_mod_cast card_intersectingQuartets_scaled hn a
      linarith only [hh]

theorem sum_crossingSign_upper (n : ℕ) :
    (∑ a : Quartet n, ∑ b : Quartet n, crossingSign a b) ≤ ((2 * n).choose 4 : ℝ) ^ 2 := by
  calc
    _ ≤ ∑ _a : Quartet n, ∑ _b : Quartet n, (1 : ℝ) := by
      refine Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun b _ => ?_
      unfold crossingSign
      split <;> norm_num
    _ = _ := by simp [card_quartet, pow_two]

end SYK
