module

public import SYK.SelectionGrowth
import Mathlib.Tactic.FieldSimp

/-!
# Endpoints and the finite selection quantile

At zero size exponent even a bound in probability suffices. At the full
sector exponent every choice of indices satisfies the size condition.
The empty selection convention still differs from the Atlas band penalty.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter Real
open scoped Topology

namespace SYK

variable {m n : ℕ}

/-- Selected-subsystem manuscript (7), including a possible size cap of zero. -/
theorem syk_selected_quantile (j : ℕ) (hm : 1 ≤ m) (h : m < spinCount j)
    (S : Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : MeasurableSelection S) (hi : RotationInvariant S)
    {k : ℕ} (hk : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ k)
    {t : ℝ} (ht : 0 < t) :
    (couplingLaw (spinCount j)).real
        {J | selectedDefect m (spinCount j) S J >
          √(2 * (K m : ℝ) / (speed j - 2*m + 1) *
            (log (2 * (K m : ℝ) * (max 1 k : ℕ)) + t))} ≤ exp (-t) := by
  let d := speed j - 2*m + 1
  let C := 2 * (K m : ℝ) * (max 1 k : ℕ)
  have hd : 0 < d := by
    have hj : (m : ℝ) < spinCount j := by exact_mod_cast h
    unfold d speed
    linarith
  have hK : 1 ≤ (K m : ℝ) := by exact_mod_cast K_pos hm
  have hK' : 0 < (K m : ℝ) := zero_lt_one.trans_le hK
  have hC : 1 ≤ C := one_le_mul_of_one_le_of_one_le
    (one_le_mul_of_one_le_of_one_le (by norm_num : (1:ℝ) ≤ 2) hK)
    (by exact_mod_cast (le_max_left (1 : ℕ) k))
  have hc : 0 < C := zero_lt_one.trans_le hC
  have he : 0 < 2 * (K m : ℝ) / d * (log C + t) :=
    mul_pos (div_pos (by positivity) hd) (add_pos_of_nonneg_of_pos (log_nonneg hC) ht)
  have hs' : ∀ᵐ J ∂couplingLaw (spinCount j), (S J).card ≤ max 1 k :=
    hk.mono fun _ hJ => hJ.trans (le_max_right _ _)
  refine (syk_selected_tail j hm h S hs hi hs' (sqrt_pos.mpr he)).trans_eq ?_
  change C * exp (-(d * √(2 * (K m : ℝ) / d * (log C + t)) ^ 2) / (2 * K m)) = _
  rw [Real.sq_sqrt he.le]
  have heq : -(d * (2 * (K m : ℝ) / d * (log C + t))) / (2 * K m) =
      -log C + -t := by field_simp; ring
  rw [heq, exp_add, exp_neg (log C), exp_log hc, ← mul_assoc, mul_inv_cancel₀ hc.ne', one_mul]

theorem sizeRate_of_subexponential
    {S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j))}
    {k : ℕ → ℕ} (hk : ∀ j, ∀ᵐ J ∂couplingLaw (spinCount j), (S j J).card ≤ k j)
    (hg : SubexponentialSize k) : SizeRate S 0 := by
  intro η hη
  refine tendsto_const_nhds.congr' ?_
  unfold SubexponentialSize at hg
  filter_upwards [hg.eventually (gt_mem_nhds hη)] with j hj
  have hl : log (1 + (k j : ℝ)) ≤ η * speed j :=
    (div_le_iff₀ (speed_pos j)).mp (le_of_lt hj)
  have he : (k j : ℝ) ≤ exp (speed j * (0 + η)) := by
    rw [zero_add, mul_comm]
    exact (le_add_of_nonneg_left zero_le_one).trans
      ((Real.log_le_iff_le_exp (by positivity : 0 < 1 + (k j : ℝ))).mp hl)
  have hv : ∀ᵐ J ∂couplingLaw (spinCount j),
      ((S j J).card : ℝ) ≤ exp (speed j * (0+η)) :=
    (hk j).mono fun _ hJ => (Nat.cast_le.mpr hJ).trans he
  simpa only [not_le] using (ae_iff.mp hv).symm

/-- No deterministic size control beyond the sector dimension is needed. -/
theorem sizeRate_full (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j))) :
    SizeRate S (log 2/2) := by
  intro η hη
  refine tendsto_const_nhds.congr' (Eventually.of_forall fun j => ?_)
  have hh := sector_exp_le j 0
  rw [mul_zero, exp_zero, mul_one, add_zero] at hh
  have hv : ∀ᵐ J ∂couplingLaw (spinCount j), ((S j J).card : ℝ) ≤
      exp (speed j * (log 2/2 + η)) := by
    refine Eventually.of_forall fun J => ?_
    have hcard := Finset.card_le_univ (S j J)
    change _ ≤ Fintype.card (Fin (Fintype.card (EvenSpin (spinCount j)))) at hcard
    rw [Fintype.card_fin, card_evenSpin (spinCount_pos j)] at hcard
    have hl : ((S j J).card : ℝ) ≤ (2:ℝ) ^ (spinCount j-1) := by exact_mod_cast hcard
    exact hl.trans (hh.trans (Real.exp_le_exp.mpr
      (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right hη.le) (speed_pos j).le)))
  simpa only [not_le] using (ae_iff.mp hv).symm

theorem syk_selected_subexponential_in_probability (m : ℕ) (hm : 1 ≤ m)
    (S : ∀ j, Disorder (spinCount j) → Finset (Level (spinCount j)))
    (hs : ∀ j, MeasurableSelection (S j)) (hi : ∀ j, RotationInvariant (S j))
    (hg : SizeRate S 0) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | selectedDefect m (spinCount j) (S j) J > ε}) atTop (𝓝 0) := by
  have he := syk_selected_growth m hm S hs hi 0 le_rfl hg ε hε
  change Tendsto (fun j => couplingLaw (spinCount j)
    {J | selectedDefect m (spinCount j) (S j) J > selectionCut m 0 + ε}) atTop (𝓝 0) at he
  simpa only [selectionCut_zero, zero_add] using he

/-- The extra disjunct is essential. In particular, selecting a closed
window does not by itself discharge the empty-band convention. -/
theorem band_exceedance_iff_selection (h : m < n) (J : Disorder n) {u : ℝ} (hu : 0 ≤ u) :
    u < worstDefect m n J ↔ (¬(bandStates n J).Nonempty ∧ u < 2) ∨
      u < selectedDefect m n (energyWindow n (Set.Icc (-1) 1)) J := by
  rw [lt_worstDefect_iff h, selectedDefect_gt_iff h, or_iff_right hu.not_gt]
  apply or_congr Iff.rfl
  rw [bandStates_eq_iUnion_window]
  constructor
  · rintro ⟨ψ,hψ,hd⟩
    obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hψ
    obtain ⟨hi',hh⟩ := Set.mem_iUnion.mp hi
    exact ⟨i,hi',ψ,hh,hd⟩
  · rintro ⟨i,hi,ψ,hψ,hd⟩
    exact ⟨ψ,Set.mem_iUnion.mpr ⟨i,Set.mem_iUnion.mpr ⟨hi,hψ⟩⟩,hd⟩

end SYK
