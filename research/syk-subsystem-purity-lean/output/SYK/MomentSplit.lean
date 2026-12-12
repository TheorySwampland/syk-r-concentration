module

public import SYK.MomentTree
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-!
# Binary variance splitting without measurable branch choices

The measurement in angular.md is performed before the independent frame is
drawn. Its two children and weights need only exist for each state. Instead of
constructing a probability space of paths, charge the unprocessed branch mass
directly to the remaining potential. This yields a deterministic cover of the
purity event.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

/-- The estimate on each coordinate includes the empty coefficient. -/
theorem purity_split_of_coefficients {κ : Type*} [Fintype κ]
    (f g h : κ → ℝ) {p ε : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hf : ∀ j, |f j| ≤ 1)
    (herr : ∀ j, |f j - (p * g j + (1-p) * h j)| ≤ ε) :
    ∑ j, f j ^ 2 ≤ p * (∑ j, g j ^ 2) + (1-p) * (∑ j, h j ^ 2) +
      2 * (Fintype.card κ:ℝ) * ε := by
  have hstep (j : κ) :
      f j ^ 2 ≤ p * g j ^ 2 + (1-p) * h j ^ 2 + 2 * ε := by
    have ha : f j * (f j - (p * g j + (1-p) * h j)) ≤ ε := by
      refine (le_abs_self _).trans ?_
      rw [abs_mul]
      exact (mul_le_mul (hf j) (herr j) (abs_nonneg _) zero_le_one).trans_eq (one_mul ε)
    linarith only [ha, mul_nonneg hp (sq_nonneg (f j - g j)),
      mul_nonneg (sub_nonneg.mpr hp') (sq_nonneg (f j - h j))]
  refine (Finset.sum_le_sum (s := Finset.univ) (fun j _ ↦ hstep j)).trans_eq ?_
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

/-- A bounded potential `E` (squared norm of the quadratic mean vector)
gains at least `d` in expectation at every split of a bad state. The observable
`D` incurs an additive error at most `e`, uniformly in the independent frame. -/
structure PuritySplit {X Ω : Type*} (D : X → Ω → ℝ) (Good : X → Prop)
    (E : X → ℝ) (B C d e : ℝ) : Prop where
  bound_nonneg : 0 ≤ B
  gain_nonneg : 0 ≤ d
  error_nonneg : 0 ≤ e
  potential : ∀ x, E x ∈ Set.Icc 0 C
  bound : ∀ x ω, D x ω ≤ B
  split : ∀ x, ¬ Good x → ∃ (p : ℝ) (y z : X), 0 ≤ p ∧ p ≤ 1 ∧
    E x + d ≤ p * E y + (1-p) * E z ∧
    ∀ ω, D x ω ≤ p * D y ω + (1-p) * D z ω + e

/-- A finite certificate for a cover after `k` splits. No branch is selected
as a function of the frame. The estimate includes the case of no good leaves. -/
theorem PuritySplit.leaf_bound {X Ω : Type*} {D : X → Ω → ℝ} {Good : X → Prop}
    {E : X → ℝ} {B C d e : ℝ} (h : PuritySplit D Good E B C d e)
    (k : ℕ) (x : X) :
    ∃ A : Finset {y // Good y}, A.card ≤ 2^k ∧
      ∀ (ω : Ω) (R : ℝ), 0 ≤ R → (∀ y ∈ A, D y.1 ω ≤ R) →
        (k:ℝ) * d * (D x ω - R - (k:ℝ) * e) ≤ B * (C - E x) := by
  classical
  induction k generalizing x with
  | zero =>
    refine ⟨∅, by simp, ?_⟩
    intro ω R _ _
    simp only [Nat.cast_zero, zero_mul]
    exact mul_nonneg h.bound_nonneg (sub_nonneg.mpr (h.potential x).2)
  | succ k ih =>
    by_cases hx : Good x
    · refine ⟨{⟨x,hx⟩}, ?_, ?_⟩
      · rw [Finset.card_singleton]
        exact Nat.one_le_iff_ne_zero.mpr (by positivity)
      intro ω R _ ha
      have h0 : D x ω - R ≤ 0 := sub_nonpos.mpr (ha ⟨x,hx⟩ (by simp))
      have h1 : 0 ≤ ((k+1:ℕ):ℝ) * e := mul_nonneg (Nat.cast_nonneg _) h.error_nonneg
      exact le_trans (mul_nonpos_of_nonneg_of_nonpos
        (mul_nonneg (Nat.cast_nonneg _) h.gain_nonneg) (sub_nonpos.mpr (h0.trans h1)))
          (mul_nonneg h.bound_nonneg (sub_nonneg.mpr (h.potential x).2))
    obtain ⟨p,y,z,hp,hp',hgain,hstep⟩ := h.split x hx
    obtain ⟨A,hA,hAy⟩ := ih y
    obtain ⟨A',hA',hAz⟩ := ih z
    refine ⟨A ∪ A', ?_, ?_⟩
    · rw [pow_succ, Nat.mul_two]
      exact (Finset.card_union_le A A').trans (Nat.add_le_add hA hA')
    intro ω R hR ha
    have hy := hAy ω R hR (fun u hu ↦ ha u (Finset.mem_union_left _ hu))
    have hz := hAz ω R hR (fun u hu ↦ ha u (Finset.mem_union_right _ hu))
    have hlast : D x ω - R - ((k:ℝ)+1)*e ≤ B := by
      have hke := mul_nonneg (show 0 ≤ (k:ℝ)+1 by positivity) h.error_nonneg
      linarith only [hke, h.bound x ω, hR]
    rw [Nat.cast_succ]
    linarith only [mul_le_mul_of_nonneg_left hy hp,
      mul_le_mul_of_nonneg_left hz (sub_nonneg.mpr hp'),
      mul_le_mul_of_nonneg_left (hstep ω) (mul_nonneg (Nat.cast_nonneg (α := ℝ) k) h.gain_nonneg),
      mul_le_mul_of_nonneg_left hgain h.bound_nonneg,
      mul_le_mul_of_nonneg_left hlast h.gain_nonneg]

variable {ι : Type*} {l : Filter ι} {Ω X : ι → Type*}

/-- A diverging cumulative gain, vanishing cumulative error and sublinear
depth suffice to promote the upper tail bound on good states to all states. -/
theorem purity_cover_of_split (D : ∀ i, X i → Ω i → ℝ) (Good : ∀ i, X i → Prop)
    (E : ∀ i, X i → ℝ) (N d e : ι → ℝ) (L : ι → ℕ) {B C : ℝ}
    (hsplit : ∀ᶠ i in l, PuritySplit (D i) (Good i) (E i) B C (d i) (e i))
    (hN : Tendsto N l atTop) (hL : Tendsto (fun i ↦ (L i:ℝ) / N i) l (𝓝 0))
    (hd : Tendsto (fun i ↦ (L i:ℝ) * d i) l atTop)
    (he : Tendsto (fun i ↦ (L i:ℝ) * e i) l (𝓝 0))
    (m : ℕ) (hm : 0 < m) (t : ℝ) :
    SubexponentialPurityCover (G := fun i ↦ {y // Good i y}) (fun i y ↦ D i y.1)
      D N m l t := by
  intro s hs hst δ hδ
  have hs₀ := zero_lt_one.trans hs
  have ht : 0 < t^m - s^m := sub_pos.mpr (pow_lt_pow_left₀ hst hs₀.le hm.ne')
  have hcost : Tendsto (fun i ↦ B*C / ((L i:ℝ) * d i) + (L i:ℝ) * e i) l (𝓝 0) := by
    simpa only [div_eq_mul_inv, Pi.inv_apply, mul_zero, zero_add] using
      ((hd.inv_tendsto_atTop.const_mul (B*C)).add he)
  filter_upwards [hsplit, binary_leaf_bound N hN hL hδ, hd.eventually_gt_atTop 0,
    hcost.eventually (gt_mem_nhds ht)] with i h hsize hi hfit
  intro x
  obtain ⟨A, hA, hLeaf⟩ := h.leaf_bound (L i) x
  refine ⟨A, (show (A.card:ℝ) ≤ (2:ℝ) ^ L i by exact_mod_cast hA).trans hsize, ?_⟩
  intro ω hω
  simp only [Set.mem_iUnion, Set.mem_ofPred_eq, exists_prop]
  by_contra! hall
  have hle : D i x ω - s^m - (L i:ℝ) * e i ≤ B*C / ((L i:ℝ) * d i) := by
    rw [le_div_iff₀ hi, mul_comm _ ((L i:ℝ) * d i)]
    exact (hLeaf ω (s^m) (pow_nonneg hs₀.le m) hall).trans
      (mul_le_mul_of_nonneg_left (sub_le_self _ (h.potential x).1) h.bound_nonneg)
  change t^m < D i x ω at hω
  change B*C / ((L i:ℝ)*d i) + (L i:ℝ)*e i < t^m-s^m at hfit
  linarith only [hω, hle, hfit]

end SYK
