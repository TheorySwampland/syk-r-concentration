module

public import SYK.MomentRate
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Uniformity over states and transfer through a subexponential cover

State spaces may vary with the size and may be empty. No probability law is put
on the states. The choice of a covering family is made for an entire event,
before the random sample is drawn.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

variable {ι : Type*} {l : Filter ι} {Ω : ι → Type*} [∀ i, MeasurableSpace (Ω i)]
    {G : ι → Type*} {B : ι → Type*}
    (μ : ∀ i, Measure (Ω i)) [∀ i, IsProbabilityMeasure (μ i)]
    (D : ∀ i, G i → Ω i → ℝ) (E : ∀ i, B i → Ω i → ℝ) (N : ι → ℝ) (m : ℕ)

/-- Tilted convergence uniform over the state within each size. -/
def UniformTiltedPurityCutoff (l : Filter ι) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ ε : ℝ, 0 < ε → ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∀ x : G i, (purityTilt (μ i) (D i x) (N i) c).real
      {ω | max 1 (4*c / (1 + 2*c)) ^ m + ε < D i x ω} ≤ δ

/-- Uniform upper rate, parametrized by `t` rather than `r = t^m`. -/
def UniformPurityTail (l : Filter ι) : Prop :=
  ∀ t : ℝ, 1 < t → t < 2 → ∀ η : ℝ, 0 < η →
    ∀ᶠ i in l, ∀ x : G i, (μ i).real {ω | t^m < D i x ω}
      ≤ exp (N i * ((m:ℝ) / 2 * log (2-t) + η))

/-- Uniformity follows by applying the filter theorem to the total space of states. -/
theorem purity_tail_uniform_of_tilt
    (hN : Tendsto N l atTop)
    (hD : ∀ᶠ i in l, ∀ x : G i, Measurable (D i x) ∧
      ∀ ω, D i x ω ∈ Set.Icc 1 ((2:ℝ)^m))
    (htilt : UniformTiltedPurityCutoff μ D N m l) :
    UniformPurityTail μ D N m l := by
  let L := comap (Sigma.fst : (Σ i, G i) → ι) l
  let d : ∀ a : Σ i, G i, Ω a.1 → ℝ := fun a ↦ D a.1 a.2
  have hN' : Tendsto (fun a : Σ i, G i ↦ N a.1) L atTop := hN.comp tendsto_comap
  have hD' : ∀ᶠ a in L, Measurable (d a) ∧ ∀ ω, d a ω ∈ Set.Icc 1 ((2:ℝ)^m) := by
    apply eventually_comap.mpr
    filter_upwards [hD] with i hi
    rintro ⟨j, x⟩ rfl
    exact hi x
  have htilt' : TiltedPurityCutoff (Ω := fun a : Σ i, G i ↦ Ω a.1)
      (fun a ↦ μ a.1) d (fun a ↦ N a.1) m L := by
    intro c hc ε hε
    apply tendsto_order.mpr
    constructor
    · intro b hb
      exact Eventually.of_forall fun _ ↦ hb.trans_le measureReal_nonneg
    · intro b hb
      apply eventually_comap.mpr
      filter_upwards [htilt c hc ε hε (b/2) (half_pos hb)] with i hi
      rintro ⟨j, x⟩ rfl
      exact (hi x).trans_lt (half_lt_self hb)
  intro t ht ht' η hη
  have H := purity_tail_of_tilt (Ω := fun a : Σ i, G i ↦ Ω a.1)
    (fun a ↦ μ a.1) d (fun a ↦ N a.1) m hN' hD' htilt' ht ht' hη
  filter_upwards [eventually_comap.mp H] with i hi
  exact fun x ↦ hi ⟨i, x⟩ rfl

/-- At an arbitrary smaller fixed threshold, the bad event is covered by at
most `exp(δ*N)` good-state events, eventually for each `δ > 0`. -/
def SubexponentialPurityCover (l : Filter ι) (t : ℝ) : Prop :=
  ∀ s : ℝ, 1 < s → s < t → ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∀ x : B i, ∃ A : Finset (G i),
      (A.card:ℝ) ≤ exp (N i * δ) ∧
      {ω | t^m < E i x ω} ⊆ ⋃ y ∈ A, {ω | s^m < D i y ω}

/-- A slightly lower threshold loses arbitrarily little in the exponent. -/
lemma exists_purity_threshold_lt {t δ : ℝ} (ht : 1 < t) (ht' : t < 2) (hδ : 0 < δ) :
    ∃ s : ℝ, 1 < s ∧ s < t ∧
      (m:ℝ)/2 * log (2-s) < (m:ℝ)/2 * log (2-t) + δ := by
  have hg : ContinuousAt (fun s : ℝ ↦ (m:ℝ)/2 * log (2-s)) t :=
    continuousAt_const.mul ((continuousAt_const.sub continuousAt_id).log (sub_ne_zero.mpr ht'.ne'))
  have hnear : ∀ᶠ s in 𝓝[<] t, (m:ℝ)/2 * log (2-s) < (m:ℝ)/2 * log (2-t) + δ :=
    (hg.tendsto.mono_left nhdsWithin_le_nhds).eventually
      (gt_mem_nhds (lt_add_of_pos_right _ hδ))
  obtain ⟨s, hs, hs'⟩ := ((show ∀ᶠ s in 𝓝[<] t, s ∈ Set.Ioo 1 t from
    Ioo_mem_nhdsLT ht).and hnear).exists
  exact ⟨s, hs.1, hs.2, hs'⟩

/-- Exponential upper bounds are preserved by the covering step in
angular.md (4) and the purity argument following (24). -/
theorem purity_tail_of_cover
    (hN : Tendsto N l atTop) (hgood : UniformPurityTail μ D N m l)
    {t η : ℝ} (ht : 1 < t) (ht' : t < 2) (hη : 0 < η)
    (hcover : SubexponentialPurityCover D E N m l t) :
    ∀ᶠ i in l, ∀ x : B i, (μ i).real {ω | t^m < E i x ω}
      ≤ exp (N i * ((m:ℝ)/2 * log (2-t) + η)) := by
  have hδ : 0 < η/3 := by positivity
  obtain ⟨s, hs, hst, hr⟩ := exists_purity_threshold_lt m ht ht' hδ
  filter_upwards [hN.eventually_ge_atTop 0, hgood s hs (hst.trans ht') (η/3) hδ,
    hcover s hs hst (η/3) hδ] with i hn hg hc
  intro x
  obtain ⟨A, hcard, hA⟩ := hc x
  let R := (m:ℝ)/2 * log (2-s) + η/3
  calc
    _ ≤ (μ i).real (⋃ y ∈ A, {ω | s^m < D i y ω}) :=
      measureReal_mono hA (measure_ne_top (μ i) _)
    _ ≤ ∑ y ∈ A, (μ i).real {ω | s^m < D i y ω} :=
      measureReal_biUnion_finset_le A (fun y ↦ {ω | s^m < D i y ω})
    _ ≤ ∑ _y ∈ A, exp (N i * R) := Finset.sum_le_sum fun y _ ↦ hg y
    _ = (A.card:ℝ) * exp (N i * R) := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ exp (N i * (η/3)) * exp (N i * R) :=
      mul_le_mul_of_nonneg_right hcard (exp_pos _).le
    _ ≤ exp (N i * ((m:ℝ)/2 * log (2-t) + η)) := by
      rw [← exp_add, exp_le_exp, ← mul_add]
      apply mul_le_mul_of_nonneg_left _ hn
      unfold R
      linarith only [hr]

/-- Uniform angular upper bound from a tilted cutoff on good states and a
subexponential reduction from all states to good states. -/
theorem purity_tail_tree
    (hN : Tendsto N l atTop)
    (hD : ∀ᶠ i in l, ∀ x : G i, Measurable (D i x) ∧
      ∀ ω, D i x ω ∈ Set.Icc 1 ((2:ℝ)^m))
    (htilt : UniformTiltedPurityCutoff μ D N m l)
    (hcover : ∀ t : ℝ, 1 < t → t < 2 → SubexponentialPurityCover D E N m l t) :
    UniformPurityTail μ E N m l := by
  intro t ht ht' η hη
  exact purity_tail_of_cover μ D E N m hN (purity_tail_uniform_of_tilt μ D N m hN hD htilt)
    ht ht' hη (hcover t ht ht')

omit [∀ i, IsProbabilityMeasure (μ i)] in
/-- Return to the threshold `r` in purity.md (2). -/
theorem uniformPurityTail_rpow (hm : 0 < m) (htail : UniformPurityTail μ D N m l)
    {r η : ℝ} (hr : 1 < r) (hr' : r < (2:ℝ)^m) (hη : 0 < η) :
    ∀ᶠ i in l, ∀ x : G i, (μ i).real {ω | r < D i x ω}
      ≤ exp (N i * ((m:ℝ)/2 * log (2 - r ^ (1 / (m:ℝ))) + η)) := by
  have hr₀ : 0 ≤ r := (zero_lt_one.trans hr).le
  have h₁ : 1 < r ^ (1 / (m:ℝ)) := one_lt_rpow hr (by positivity)
  have he : (r ^ (1 / (m:ℝ))) ^ m = r := by
    rw [one_div, rpow_inv_natCast_pow hr₀ hm.ne']
  have h₂ : r ^ (1 / (m:ℝ)) < 2 := by
    by_contra! h
    exact hr'.not_ge ((pow_le_pow_left₀ zero_le_two h m).trans_eq he)
  simpa only [he] using htail _ h₁ h₂ η hη

end SYK
