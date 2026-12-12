module

public import SYK.MomentLimit

/-!
# From a common approximate mixture to a cover of purity events

The branch weights form a subprobability vector. The empty coefficient is
included in the same approximation as the other coefficients. The pointer to
the leaf states is chosen independently of the sample.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

/-- A scalar proof of stability of the sum of coefficient squares. Young's
inequality lets us avoid choosing a maximizing leaf, including when `A` is empty. -/
theorem purity_le_of_mixture {κ α : Type*} [Fintype κ] (A : Finset α) (w : α → ℝ)
    (g : κ → ℝ) (f : α → κ → ℝ) {R ε : ℝ}
    (hw : ∀ x ∈ A, 0 ≤ w x) (hw' : ∑ x ∈ A, w x ≤ 1)
    (hg : ∀ j, |g j| ≤ 1) (hclose : ∀ j, |g j - ∑ x ∈ A, w x * f x j| ≤ ε)
    (hR : 0 ≤ R) (hf : ∀ x ∈ A, ∑ j, f x j ^ 2 ≤ R) :
    ∑ j, g j ^ 2 ≤ R + 2 * (Fintype.card κ : ℝ) * ε := by
  let q := ∑ j, g j ^ 2
  have hq : 0 ≤ q := Finset.sum_nonneg (fun _ _ ↦ sq_nonneg _)
  have hinner (x : α) (hx : x ∈ A) : ∑ j, g j * f x j ≤ (q+R) / 2 := by
    have H : ∑ j, 2 * (g j * f x j) ≤ ∑ j, (g j ^ 2 + f x j ^ 2) := by
      apply Finset.sum_le_sum
      intro j _
      nlinarith only [sq_nonneg (g j - f x j)]
    rw [← Finset.mul_sum, Finset.sum_add_distrib] at H
    unfold q
    linarith only [H, hf x hx]
  have hb (j : κ) : g j ^ 2 ≤ (∑ x ∈ A, w x * (g j * f x j)) + ε := by
    have herr : g j * (g j - ∑ x ∈ A, w x * f x j) ≤ ε := by
      refine (le_abs_self _).trans ?_
      rw [abs_mul]
      exact (mul_le_mul (hg j) (hclose j) (abs_nonneg _) zero_le_one).trans_eq (one_mul ε)
    rw [mul_sub, Finset.mul_sum] at herr
    have he : ∑ x ∈ A, g j * (w x * f x j) = ∑ x ∈ A, w x * (g j * f x j) :=
      Finset.sum_congr rfl (fun _ _ ↦ by ring)
    rw [he] at herr
    linarith only [herr]
  have hsum : q ≤ (q+R)/2 + Fintype.card κ * ε := by
    calc
      q ≤ ∑ j, ((∑ x ∈ A, w x * (g j * f x j)) + ε) :=
        Finset.sum_le_sum (fun j _ ↦ hb j)
      _ = (∑ x ∈ A, w x * ∑ j, g j * f x j) + Fintype.card κ * ε := by
        rw [Finset.sum_add_distrib, Finset.sum_comm, Finset.sum_const, Finset.card_univ,
          nsmul_eq_mul]
        simp_rw [Finset.mul_sum]
      _ ≤ (∑ x ∈ A, w x * ((q+R)/2)) + Fintype.card κ * ε :=
        add_le_add_left (Finset.sum_le_sum fun x hx ↦
          mul_le_mul_of_nonneg_left (hinner x hx) (hw x hx)) _
      _ ≤ (q+R)/2 + Fintype.card κ * ε := by
        rw [← Finset.sum_mul]
        exact add_le_add_left
          ((mul_le_mul_of_nonneg_right hw' (by positivity : 0 ≤ (q+R)/2)).trans_eq
            (one_mul _)) _
  change q ≤ _
  linarith only [hsum]

variable {ι : Type*} {l : Filter ι} {Ω G B : ι → Type*} {κ : Type*} [Fintype κ]
    (F : ∀ i, G i → Ω i → κ → ℝ) (H : ∀ i, B i → Ω i → κ → ℝ) (N : ι → ℝ)

/-- An eventual common mixture for all coefficient coordinates and all frames,
with subexponential support. The two tolerances are independent. -/
def SubexponentialMixture (l : Filter ι) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∀ x : B i, ∃ (A : Finset (G i)) (w : G i → ℝ),
      (A.card:ℝ) ≤ exp (N i * δ) ∧ (∀ y ∈ A, 0 ≤ w y) ∧ (∑ y ∈ A, w y ≤ 1) ∧
      ∀ ω j, |H i x ω j - ∑ y ∈ A, w y * F i y ω j| ≤ ε

/-- Passage from the simultaneous estimate in angular.md (4) to the covering
hypothesis used for the upper bound in purity.md. -/
theorem purity_cover_of_mixture (m : ℕ) (hm : 0 < m)
    (hH : ∀ᶠ i in l, ∀ x ω j, |H i x ω j| ≤ 1)
    (hmix : SubexponentialMixture F H N l) (t : ℝ) :
    SubexponentialPurityCover (fun i y ω ↦ ∑ j, F i y ω j ^ 2)
      (fun i x ω ↦ ∑ j, H i x ω j ^ 2) N m l t := by
  intro s hs hst δ hδ
  have hs₀ := zero_lt_one.trans hs
  have hgap : 0 < t^m - s^m :=
    sub_pos.mpr (pow_lt_pow_left₀ hst hs₀.le hm.ne')
  let ε := (t^m - s^m) / (2 * (Fintype.card κ : ℝ) + 1 : ℝ)
  have hε : 0 < ε := by unfold ε; positivity
  have hfit : s^m + 2 * (Fintype.card κ : ℝ) * ε ≤ t^m := by
    have hmul : (2 * (Fintype.card κ : ℝ) + 1 : ℝ) * ε = t^m - s^m :=
      mul_div_cancel₀ _ (by positivity)
    linarith only [hmul, hε]
  filter_upwards [hH, hmix ε hε δ hδ] with i hi ha
  intro x
  obtain ⟨A, w, hcard, hw, hw', hcl⟩ := ha x
  refine ⟨A, hcard, ?_⟩
  intro ω hω
  simp only [Set.mem_iUnion, Set.mem_ofPred_eq, exists_prop]
  by_contra! hall
  have hle := purity_le_of_mixture A w (H i x ω) (fun y ↦ F i y ω)
    hw hw' (hi x ω) (hcl ω) (pow_nonneg hs₀.le m) hall
  exact (not_le.mpr hω) (hle.trans hfit)

/-- Binary branching is subexponential whenever the depth is `o(N)`. -/
theorem binary_leaf_bound {L : ι → ℕ} (hN : Tendsto N l atTop)
    (hL : Tendsto (fun i ↦ (L i:ℝ) / N i) l (𝓝 0)) {δ : ℝ} (hδ : 0 < δ) :
    ∀ᶠ i in l, (2:ℝ) ^ L i ≤ exp (N i * δ) := by
  have h : Tendsto (fun i ↦ (L i:ℝ) / N i * log 2) l (𝓝 0) := by
    simpa only [zero_mul] using hL.mul_const (log 2)
  filter_upwards [hN.eventually_gt_atTop 0, h.eventually (gt_mem_nhds hδ)] with i hn hi
  change (L i:ℝ) / N i * log 2 < δ at hi
  rw [div_mul_eq_mul_div, div_lt_iff₀ hn, mul_comm δ] at hi
  rw [← log_le_iff_le_exp (by positivity), log_pow]
  exact hi.le

end SYK
