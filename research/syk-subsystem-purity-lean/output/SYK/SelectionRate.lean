module

public import SYK.Rate
public import SYK.Selection
public import Mathlib.Data.Nat.Choose.Sum
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Tactic.GCongr

/-!
# The exact selection constant and the subexponential regime

A coefficient with support `s` is tested only if `s` is even and nonempty.
The tail transition keeps both the factor two and the last unexposed
direction in dimension `N - 2m + 1`.
-/

@[expose] public section

noncomputable section

open Filter Real MeasureTheory ResearchAtlas.Foundation.SYK
open scoped Topology

namespace SYK

def supports (m : ℕ) : Finset (Finset (Fin (2 * m))) :=
  (Finset.univ.filter fun s : Finset (Fin (2 * m)) => Even s.card).erase ∅

def K (m : ℕ) : ℕ := 2 ^ (2 * m - 1) - 1

@[simp] theorem mem_supports {m : ℕ} (s : Finset (Fin (2 * m))) :
    s ∈ supports m ↔ s ≠ ∅ ∧ Even s.card := by simp [supports]

theorem card_even_supports {d : ℕ} (hd : 0 < d) :
    (Finset.univ.filter fun s : Finset (Fin d) => Even s.card).card = 2 ^ (d - 1) := by
  have : Nonempty (Fin d) := ⟨⟨0, hd⟩⟩
  have ha := Finset.sum_powerset_neg_one_pow_card_of_nonempty
    (Finset.univ_nonempty : (Finset.univ : Finset (Fin d)).Nonempty)
  rw [Finset.powerset_univ] at ha
  have hw (s : Finset (Fin d)) :
      (-1 : ℤ) ^ s.card = 2 * (if Even s.card then 1 else 0) - 1 := by
    by_cases h : Even s.card
    · rw [h.neg_one_pow, ite_eq_left h]
      norm_num
    · rw [(Nat.not_even_iff_odd.mp h).neg_one_pow, ite_eq_right h]
      norm_num
  simp_rw [hw] at ha
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_boole, Finset.sum_const,
    Finset.card_univ, Fintype.card_finset, Fintype.card_fin, nsmul_eq_mul, mul_one] at ha
  have he : (2 : ℕ) ^ d = 2 ^ (d - 1) * 2 := by
    rw [← pow_succ, Nat.sub_add_cancel hd]
  rw [he] at ha
  rw [Nat.cast_mul, Nat.cast_ofNat] at ha
  omega

theorem card_supports {m : ℕ} (hm : 1 ≤ m) : (supports m).card = K m := by
  unfold supports K
  rw [Finset.card_erase_of_mem (by simp), card_even_supports (by omega)]

lemma K_pos {m : ℕ} (hm : 1 ≤ m) : 0 < K m := by
  exact Nat.sub_pos_of_lt (one_lt_pow₀ (by decide : 1 < (2 : ℕ))
    (show 2 * m - 1 ≠ 0 by omega))

def singleBound (m n : ℕ) (ε : ℝ) : ℝ :=
  2 * (K m : ℝ) * exp (-((2 * (n : ℝ) - 2 * m + 1) * ε ^ 2) / (2 * K m))

lemma singleBound_nonneg (m n : ℕ) (ε : ℝ) : 0 ≤ singleBound m n ε := by
  unfold singleBound
  positivity

/-- Union of the even coordinate tails. No independence of the coordinates
is needed, and neither the state nor a selected index has a probability law. -/
theorem singleBound_of_coefficients {G : Type*} [MeasurableSpace G]
    (ν : Measure G) [IsFiniteMeasure ν] {m n : ℕ} (hm : 1 ≤ m)
    (F : G → Finset (Fin (2 * m)) → ℝ) (E : Set G) {ε : ℝ} (hε : 0 < ε)
    (hE : ∀ g ∈ E, ε ^ 2 < ∑ s ∈ supports m, F g s ^ 2)
    (hsph : ∀ s ∈ supports m, ∀ x : ℝ, 0 < x →
      ν.real {g | x < |F g s|} ≤
        2 * exp (-((2 * (n : ℝ) - 2 * m + 1) * x ^ 2) / 2)) :
    ν.real E ≤ singleBound m n ε := by
  have hk : 0 < (K m : ℝ) := Nat.cast_pos.mpr (K_pos hm)
  let x := ε / √(K m : ℝ)
  have hx : 0 < x := div_pos hε (Real.sqrt_pos.mpr hk)
  have hx2 : x ^ 2 = ε ^ 2 / (K m : ℝ) := by
    rw [show x = ε / √(K m : ℝ) from rfl, div_pow, Real.sq_sqrt hk.le]
  have sub : E ⊆ {g | ∃ s ∈ supports m, x < |F g s|} := by
    intro g hg
    simp only [Set.mem_ofPred_eq]
    by_contra! h
    refine (hE g hg).not_ge ?_
    calc
      _ ≤ ∑ _s ∈ supports m, x ^ 2 := Finset.sum_le_sum fun s hs => by
        rw [← sq_abs]
        exact pow_le_pow_left₀ (abs_nonneg _) (h s hs) 2
      _ = ε ^ 2 := by
        rw [Finset.sum_const, nsmul_eq_mul, card_supports hm, hx2]
        field_simp
  refine (measureReal_mono sub).trans ?_
  refine (finite_event_le ν (supports m) (fun s => {g | x < |F g s|})
    (card_supports hm).le (by positivity : 0 ≤
      2 * exp (-((2 * (n : ℝ) - 2 * m + 1) * x ^ 2) / 2))
    (fun s hs => hsph s hs x hx)).trans_eq ?_
  unfold singleBound
  rw [hx2, ← mul_assoc, mul_comm (K m : ℝ) 2]
  congr 2
  ring

/-- A measurable invariant random selection, in a form that may be applied
after fixing the sample. The event indexed by `i` can be a failure anywhere
in a degenerate eigenspace. -/
theorem selected_finite_tail {X G I : Type*} [MeasurableSpace X] [MeasurableSpace G]
    [Countable I] (μ : Measure X) (ν : Measure G)
    [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (T : G → X → X) (hT : Measurable fun p : X × G => T p.2 p.1)
    (hpres : ∀ g, MeasurePreserving (T g) μ μ)
    (S : X → Finset I) (hS : MeasurableSelection S)
    (hinv : ∀ g, ∀ᵐ x ∂μ, S (T g x) = S x)
    (B : I → Set X) (hB : ∀ i, MeasurableSet (B i))
    {m n k : ℕ} (hm : 1 ≤ m) (hcard : ∀ᵐ x ∂μ, (S x).card ≤ k)
    {ε : ℝ} (hε : 0 < ε)
    (hcoeff : ∀ᵐ x ∂μ, ∀ i ∈ S x, ∃ F : G → Finset (Fin (2*m)) → ℝ,
      (∀ g, T g x ∈ B i → ε ^ 2 < ∑ s ∈ supports m, F g s ^ 2) ∧
      ∀ s ∈ supports m, ∀ y : ℝ, 0 < y → ν.real {g | y < |F g s|} ≤
        2 * exp (-((2 * (n : ℝ) - 2 * m + 1) * y ^ 2) / 2)) :
    μ.real (selectedEvent S B) ≤
      2 * (K m : ℝ) * k * exp (-((2 * (n : ℝ) - 2 * m + 1) * ε ^ 2) / (2 * K m)) := by
  refine (invariant_selection_bound μ ν T hT hpres S hS hinv B hB hcard
    (singleBound_nonneg m n ε) ?_).trans_eq ?_
  · filter_upwards [hcoeff] with x hx
    intro i hi
    obtain ⟨F, hF, ht⟩ := hx i hi
    exact singleBound_of_coefficients ν hm F _ hε hF ht
  · unfold singleBound
    ring

/-- The genuine subexponential condition, allowing even the empty selection. -/
def SubexponentialSize (k : ℕ → ℕ) : Prop :=
  Tendsto (fun j => log (1 + (k j : ℝ)) / speed j) atTop (𝓝 0)

theorem selected_limit {m : ℕ} (hm : 1 ≤ m) {ε : ℝ} (hε : 0 < ε)
    {k : ℕ → ℕ} (hk : SubexponentialSize k) {p : ℕ → ℝ}
    (hp : ∀ j, 0 ≤ p j)
    (hb : ∀ᶠ j in atTop, p j ≤ (k j : ℝ) * singleBound m (spinCount j) ε) :
    Tendsto p atTop (𝓝 0) := by
  let a : ℝ := ε ^ 2 / (2 * K m)
  have hK : 0 < (K m : ℝ) := Nat.cast_pos.mpr (K_pos hm)
  have ha : 0 < a := by unfold a; positivity
  let C := 2 * (K m : ℝ) * exp ((2 * (m : ℝ) - 1) * a)
  have hex : Tendsto (fun j => C * exp (speed j * (-a/2))) atTop (𝓝 0) := by
    simpa only [mul_zero, Function.comp_apply] using (Real.tendsto_exp_atBot.comp
      (speed_tendsto.atTop_mul_const_of_neg (show -a/2 < 0 by linarith))).const_mul C
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hex
    (Eventually.of_forall hp) ?_
  unfold SubexponentialSize at hk
  filter_upwards [hb, hk.eventually (gt_mem_nhds (half_pos ha))] with j hj hlog
  have hlog' : log (1 + (k j : ℝ)) ≤ a / 2 * speed j :=
    (div_le_iff₀ (speed_pos j)).mp (le_of_lt hlog)
  have hsize : (k j : ℝ) ≤ exp (a / 2 * speed j) :=
    (le_add_of_nonneg_left zero_le_one).trans
      ((Real.log_le_iff_le_exp (by positivity : 0 < 1 + (k j : ℝ))).mp hlog')
  refine hj.trans ((mul_le_mul_of_nonneg_right hsize (singleBound_nonneg _ _ _)).trans_eq ?_)
  unfold singleBound C
  rw [mul_left_comm, ← Real.exp_add, mul_assoc (2 * (K m : ℝ)) (Real.exp _) (Real.exp _), ← Real.exp_add]
  congr 2
  unfold speed a
  ring

end SYK
