module

public import SYK.PairStep
public import SYK.Majorana
public import Mathlib.Order.Interval.Finset.Fin

/-!
# A joint lower bound for a finite family of vacuum pairs

Condition on all columns before each move by keeping them fixed under a
random right multiplication. No conditional kernel is used. The requirement
on a new even column has probability at least one half in sufficiently large
dimension. The odd column contributes a cap with exponential cost. Every
constant in the prefactor is independent of the dimension.
-/

@[expose] public section
noncomputable section

open MeasureTheory Filter Real Submodule
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology

namespace SYK.Pair

variable {m n : ℕ}
  {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  {X : Fin (2*m) → E} {J : E ≃ₗᵢ[ℝ] E} {b δ a t : ℝ}

def past (X : Fin (2*m) → E) (J : E ≃ₗᵢ[ℝ] E) (δ b : ℝ) (k : ℕ) :
    Set (E → E) :=
  ⋂ (j : Fin m) (_ : j.val < k),
    guard X J (Finset.Iio (evenIndex j)) (evenIndex j) δ ∩
      hit X J (evenIndex j) (oddIndex j) b

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem mem_past {k : ℕ} {L : E → E} :
    L ∈ past X J δ b k ↔ ∀ j : Fin m, j.val < k →
      L ∈ guard X J (Finset.Iio (evenIndex j)) (evenIndex j) δ ∧
        L ∈ hit X J (evenIndex j) (oddIndex j) b := by
  simp only [past, Set.mem_iInter, Set.mem_inter_iff]

theorem measurable_past (k : ℕ) : MeasurableSet (past X J δ b k) :=
  MeasurableSet.iInter fun j : Fin m ↦ MeasurableSet.iInter fun _ : j.val < k ↦
    (measurable_guard X J (Finset.Iio (evenIndex j)) (evenIndex j) δ).inter
      (measurable_hit X J (evenIndex j) (oddIndex j) b)

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem past_step (j : Fin m) :
    past X J δ b (j.val+1) =
    (past X J δ b j.val ∩ guard X J (Finset.Iio (evenIndex j)) (evenIndex j) δ) ∩
      hit X J (evenIndex j) (oddIndex j) b := by
  ext L
  constructor
  · intro h
    have w := mem_past.mp h j (by omega)
    exact ⟨⟨mem_past.mpr (fun i hi ↦ mem_past.mp h i (by omega)), w.1⟩, w.2⟩
  · rintro ⟨⟨hp, hg⟩, hh⟩
    refine mem_past.mpr fun i hi ↦ ?_
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h|h
    · exact mem_past.mp hp i h
    · rw [Fin.ext h]
      exact ⟨hg, hh⟩

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem even_lt_odd (j : Fin m) : evenIndex j < oddIndex j :=
  show 2*j.val < 2*j.val + 1 by omega

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem odd_lt_even {i j : Fin m} (h : i.val < j.val) : oddIndex i < evenIndex j :=
  show 2*i.val + 1 < 2*j.val by omega

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem uses_past (j : Fin m) : Uses X (Finset.Iio (evenIndex j)) (past X J δ b j.val) := by
  intro A B hAB hA
  refine mem_past.mpr fun i hi ↦ ?_
  obtain ⟨hg, hh⟩ := mem_past.mp hA i hi
  have hio := odd_lt_even (i := i) (j := j) hi
  have hie := (even_lt_odd i).trans hio
  have he (k) (hk : k < evenIndex j) := hAB k (Finset.mem_Iio.mpr hk)
  constructor
  · intro k hk
    change |⟪J (B (X (evenIndex i))), B (X k)⟫| ≤ δ
    rw [he _ hie, he k ((Finset.mem_Iio.mp hk).trans hie)]
    exact hg k hk
  · change b ≤ |⟪J (B (X (evenIndex i))), B (X (oddIndex i))⟫|
    rw [he _ hie, he _ hio]
    exact hh

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] in
theorem uses_guarded_past (j : Fin m) :
    Uses X (Finset.Iio (oddIndex j))
      (past X J δ b j.val ∩ guard X J (Finset.Iio (evenIndex j)) (evenIndex j) δ) := by
  intro A B hAB hA
  have he (k) (hk : k < oddIndex j) := hAB k (Finset.mem_Iio.mpr hk)
  have h' (k) (hk : k ∈ Finset.Iio (evenIndex j)) :=
    he k ((Finset.mem_Iio.mp hk).trans (even_lt_odd j))
  refine ⟨uses_past j A B h' hA.1, ?_⟩
  intro k hk
  change |⟪J (B (X (evenIndex j))), B (X k)⟫| ≤ δ
  rw [he _ (even_lt_odd j), h' k hk]
  exact hA.2 k hk

omit [MeasurableSpace E] [BorelSpace E] in
theorem room (hx : Orthonormal ℝ X) (hE : Module.finrank ℝ E = 2*n)
    (hn : 2*m + 3 ≤ n) (s : Finset (Fin (2*m))) :
    3 ≤ Module.finrank ℝ (columnSpan X s)ᗮ ∧
    n ≤ Module.finrank ℝ (columnSpan X s)ᗮ ∧
    Module.finrank ℝ (columnSpan X s)ᗮ ≤ 2*n := by
  have h := (columnSpan X s).finrank_add_finrank_orthogonal
  rw [hE, columnSpan_finrank hx] at h
  have hs := (Finset.card_le_univ s).trans_eq (Fintype.card_fin _)
  omega

/-- A dimension-only guard bound, to be used uniformly through the induction. -/
def guardCost (m n : ℕ) (δ : ℝ) : ℝ :=
  (2 * (m : ℝ)) * (2 * Real.exp (-(n : ℝ) * δ^2/2))

lemma guardCost_eventually (m : ℕ) (hδ : 0 < δ) :
    ∀ᶠ n in atTop, guardCost m n δ ≤ 1 / 2 := by
  have hv : Tendsto (fun n : ℕ ↦ (n : ℝ) * (-(δ^2)/2)) atTop atBot :=
    tendsto_natCast_atTop_atTop.atTop_mul_const_of_neg (by
      have h := sq_pos_of_pos hδ
      linarith)
  have hh := ((Real.tendsto_exp_atBot.comp hv).const_mul (2 : ℝ)).const_mul (2 * (m : ℝ))
  rw [mul_zero, mul_zero] at hh
  filter_upwards [hh.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/2))] with n h
  unfold guardCost
  rw [show -(n : ℝ)*δ^2/2 = (n : ℝ) * (-(δ^2)/2) by ring]
  exact le_of_lt h

theorem pair_step (hx : Orthonormal ℝ X) (hE : Module.finrank ℝ E = 2*n)
    (hn : 2*m + 3 ≤ n) (hJ : ∀ w, ⟪J w, w⟫ = 0)
    (hb : 0 < b) (ha : 0 < a) (hat : a < t) (ht : t < 1) (hδ : 0 < δ)
    (hsmall : b ≤ a * (1 - 2 * (m : ℝ) * δ))
    (hcost : guardCost m n δ ≤ 1/2) (j : Fin m) :
    ((t^2-a^2)/4 * (1-t^2)^n) * mass (past X J δ b j.val) ≤
      mass (past X J δ b (j.val+1)) := by
  let s := Finset.Iio (evenIndex j)
  let s' := Finset.Iio (oddIndex j)
  let P := past X J δ b j.val
  let Q := P ∩ guard X J s (evenIndex j) δ
  have hP : MeasurableSet P := measurable_past j.val
  have hQ : MeasurableSet Q := hP.inter (measurable_guard _ _ _ _ _)
  have hcap (A : Finset (Fin (2*m))) : (A.card : ℝ) ≤ 2 * (m : ℝ) := by
    exact_mod_cast (Finset.card_le_univ A).trans_eq (Fintype.card_fin _)
  obtain ⟨hd, hd', _⟩ := room hx hE hn s
  have hfirst : 1/2 * mass P ≤ mass Q := by
    refine add_guard hx J (s := s) (i := evenIndex j) (by simp [s]) hP (uses_past j)
      hδ (by omega) ?_
    refine le_trans ?_ hcost
    unfold guardCost
    have hreal : (n : ℝ) ≤ Module.finrank ℝ (columnSpan X s)ᗮ := by exact_mod_cast hd'
    exact mul_le_mul (hcap s) (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
      (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right (neg_le_neg hreal)
        (sq_nonneg δ)) zero_le_two)) zero_le_two) (by positivity) (by positivity)
  obtain ⟨hr, _, hr'⟩ := room hx hE hn s'
  have hloss : b ≤ a * (1 - (s'.card : ℝ) * δ) :=
    hsmall.trans (mul_le_mul_of_nonneg_left
      (sub_le_sub_left (mul_le_mul_of_nonneg_right (hcap s') hδ.le) _) ha.le)
  have hsecond : ((t^2-a^2)/2 * (1-t^2)^n) * mass Q ≤
      mass (Q ∩ hit X J (evenIndex j) (oddIndex j) b) := by
    refine add_hit hx J (s := s') (i := evenIndex j) (j := oddIndex j) (n := n)
      (Finset.mem_Iio.mpr (even_lt_odd j))
      (by simp [s']) hQ (uses_guarded_past j) hb ha hat ht hloss ?_ hr hr'
    intro R hR k hk
    have hh : k ≤ evenIndex j := by
      have hk' : k.val < 2*j.val+1 := Finset.mem_Iio.mp hk
      exact show k.val ≤ 2*j.val by omega
    rcases lt_or_eq_of_le hh with huv|huv
    · exact hR.2 k (Finset.mem_Iio.mpr huv)
    · rw [huv, hJ, abs_zero]
      exact hδ.le
  have hp : 0 ≤ (t^2-a^2)/2 * (1-t^2)^n :=
    mul_nonneg (by nlinarith) (pow_nonneg (by nlinarith) _)
  rw [past_step]
  exact (show ((t^2-a^2)/4 * (1-t^2)^n) * mass P =
      ((t^2-a^2)/2 * (1-t^2)^n) * (1/2 * mass P) by ring).trans_le
    ((mul_le_mul_of_nonneg_left hfirst hp).trans hsecond)

/-- Uniform finite-dimensional lower bound. Note that all earlier columns,
including earlier partners, occur in the cross condition. -/
theorem pair_probability (hx : Orthonormal ℝ X) (hE : Module.finrank ℝ E = 2*n)
    (hn : 2*m + 3 ≤ n) (hJ : ∀ w, ⟪J w, w⟫ = 0)
    (hb : 0 < b) (ha : 0 < a) (hat : a < t) (ht : t < 1) (hδ : 0 < δ)
    (hsmall : b ≤ a * (1 - 2 * (m : ℝ) * δ))
    (hcost : guardCost m n δ ≤ 1/2) :
    ((t^2-a^2)/4)^m * (1-t^2)^(m*n) ≤
      (orthogonalHaar E).real {R |
        (∀ j : Fin m, b ≤ |⟪J (R (X (evenIndex j))), R (X (oddIndex j))⟫|) ∧
        ∀ (j : Fin m) (i : Fin (2*m)), i < evenIndex j →
          |⟪J (R (X (evenIndex j))), R (X i)⟫| ≤ δ} := by
  let c := (t^2-a^2)/4 * (1-t^2)^n
  have hc : 0 ≤ c := mul_nonneg (by nlinarith) (pow_nonneg (by nlinarith) _)
  have hmain (k : ℕ) (hk : k ≤ m) : c^k ≤ mass (past X J δ b k) := by
    induction k with
    | zero =>
      have hz : past X J δ b 0 = Set.univ := by ext L; simp [mem_past]
      simp [hz, mass]
    | succ k ih =>
      let j : Fin m := ⟨k, hk⟩
      rw [pow_succ']
      exact (mul_le_mul_of_nonneg_left (ih (by omega)) hc).trans
        (pair_step hx hE hn hJ hb ha hat ht hδ hsmall hcost j)
  have hm := hmain m le_rfl
  unfold c at hm
  rw [mul_pow, ← pow_mul, Nat.mul_comm n m] at hm
  unfold mass at hm
  refine hm.trans (measureReal_mono ?_)
  intro R hR
  have hh := mem_past.mp hR
  exact ⟨fun j ↦ (hh j j.isLt).2, fun j i hi ↦ (hh j j.isLt).1 i (Finset.mem_Iio.mpr hi)⟩

end SYK.Pair
