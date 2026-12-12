module

public import SYK.MomentUniform
public import Mathlib.Analysis.Real.Sqrt

/-!
# The worst single-state probability

The supremum is taken over numbers, one probability per deterministic state.
The lower bound ensures eventual positivity before taking the real logarithm.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

/-- The state is fixed before the frame is sampled. -/
def supPurityProbability {Ω G : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) (D : G → Ω → ℝ) (r : ℝ) : ℝ :=
  sSup (Set.range fun x ↦ μ.real {ω | r < D x ω})

variable {ι : Type*} {l : Filter ι} {Ω : ι → Type*} [∀ i, MeasurableSpace (Ω i)]
    {G : ι → Type*} (μ : ∀ i, Measure (Ω i)) [∀ i, IsProbabilityMeasure (μ i)]
    (D : ∀ i, G i → Ω i → ℝ) (N : ι → ℝ) (m : ℕ)

/-- A lower event for one state, for instance the vacuum of angular.md (17).
The choice of the state may vary with size. -/
def PurityWitnessLower (l : Filter ι) (t : ℝ) : Prop :=
  ∀ b : ℝ, √(t - 1) < b → b < 1 → ∀ δ : ℝ, 0 < δ →
    ∀ᶠ i in l, ∃ x : G i, exp (N i * ((m:ℝ) / 2 * log (1 - b^2) - δ))
      ≤ (μ i).real {ω | t^m < D i x ω}

/-- Approach the endpoint of the vacuum construction from the allowed side. -/
lemma exists_purity_witness_radius {t δ : ℝ} (ht : 1 < t) (ht' : t < 2) (hδ : 0 < δ) :
    ∃ b : ℝ, √(t - 1) < b ∧ b < 1 ∧
      (m:ℝ) / 2 * log (2 - t) - δ < (m:ℝ) / 2 * log (1 - b^2) := by
  let a := √(t - 1)
  have he : 1 - a^2 = 2 - t := by
    unfold a
    rw [sq_sqrt (sub_nonneg.mpr ht.le)]
    ring
  have ha : a < 1 := (sqrt_lt' zero_lt_one).mpr (by linarith)
  have hn : 1 - a^2 ≠ 0 := by rw [he]; exact (sub_pos.mpr ht').ne'
  have hg : ContinuousAt (fun b : ℝ ↦ (m:ℝ)/2 * log (1-b^2)) a :=
    continuousAt_const.mul ((continuousAt_const.sub (continuousAt_id.pow 2)).log hn)
  have hnear : ∀ᶠ b in 𝓝[>] a, (m:ℝ)/2 * log (2-t) - δ < (m:ℝ)/2 * log (1-b^2) := by
    rw [← he]
    exact (hg.tendsto.mono_left nhdsWithin_le_nhds).eventually
      (lt_mem_nhds (sub_lt_self _ hδ))
  obtain ⟨b, hb, hb'⟩ := ((show ∀ᶠ b in 𝓝[>] a, b ∈ Set.Ioo a 1 from
    Ioo_mem_nhdsGT ha).and hnear).exists
  exact ⟨b, hb.1, hb.2, hb'⟩

/-- Eventual exponential bounds on the actual supremum of probabilities. -/
theorem supPurityProbability_bounds (hN : Tendsto N l atTop)
    (htail : UniformPurityTail μ D N m l) {t δ : ℝ}
    (ht : 1 < t) (ht' : t < 2) (hlow : PurityWitnessLower μ D N m l t) (hδ : 0 < δ) :
    ∀ᶠ i in l, supPurityProbability (μ i) (D i) (t^m) ∈
      Set.Icc (exp (N i * ((m:ℝ)/2 * log (2-t) - δ)))
        (exp (N i * ((m:ℝ)/2 * log (2-t) + δ))) := by
  obtain ⟨b, hb, hb', hcost⟩ := exists_purity_witness_radius m ht ht' (half_pos hδ)
  filter_upwards [hN.eventually_ge_atTop 0, htail t ht ht' δ hδ,
    hlow b hb hb' (δ/2) (half_pos hδ)] with i hn hu hl
  obtain ⟨x, hx⟩ := hl
  let f := fun y : G i ↦ (μ i).real {ω | t^m < D i y ω}
  have hbd : BddAbove (Set.range f) := by
    refine ⟨1, ?_⟩
    rintro _ ⟨y, rfl⟩
    exact measureReal_le_one
  change _ ≤ sSup (Set.range f) ∧ sSup (Set.range f) ≤ _
  constructor
  · refine le_trans ?_ (le_csSup hbd (Set.mem_range_self x))
    refine le_trans ?_ hx
    exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left (by linarith only [hcost]) hn)
  · refine csSup_le ⟨f x, Set.mem_range_self x⟩ ?_
    rintro _ ⟨y, rfl⟩
    exact hu y

/-- Sharp rate in the notation of purity.md (2), conditional on the uniform
upper bound and the one-state lower construction. -/
theorem supPurityProbability_bounds_rpow (hm : 0 < m) (hN : Tendsto N l atTop)
    (htail : UniformPurityTail μ D N m l)
    {r : ℝ} (hr : 1 < r) (hr' : r < (2:ℝ)^m)
    (hlow : PurityWitnessLower μ D N m l (r ^ (1/(m:ℝ)))) :
    ∀ δ : ℝ, 0 < δ → ∀ᶠ i in l, supPurityProbability (μ i) (D i) r ∈
      Set.Icc (exp (N i * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) - δ)))
        (exp (N i * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) + δ))) := by
  have h₁ : 1 < r ^ (1 / (m:ℝ)) := one_lt_rpow hr (by positivity)
  have he : (r ^ (1 / (m:ℝ))) ^ m = r := by
    rw [one_div, rpow_inv_natCast_pow (zero_lt_one.trans hr).le hm.ne']
  have h₂ : r ^ (1 / (m:ℝ)) < 2 := by
    by_contra! h
    exact hr'.not_ge ((pow_le_pow_left₀ zero_le_two h m).trans_eq he)
  intro δ hδ
  simpa only [he] using supPurityProbability_bounds μ D N m hN htail h₁ h₂ hlow hδ

end SYK
