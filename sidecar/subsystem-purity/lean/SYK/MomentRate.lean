module

public import SYK.Moment

/-!
# Upper angular rate from the tilted purity cutoff

For each error tolerance a finite chain of secants bounds the cumulant-generating
function. The mesh is in the threshold variable `t`, not in the optimizing
parameter `t / (2 * (2 - t))`. This gives a direct proof valid along any filter.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory ProbabilityTheory Real
open scoped Topology

namespace SYK

variable {ι : Type*} {l : Filter ι} {Ω : ι → Type*} [∀ i, MeasurableSpace (Ω i)]
    (μ : ∀ i, Measure (Ω i)) [∀ i, IsProbabilityMeasure (μ i)] (D : ∀ i, Ω i → ℝ)
    (N : ι → ℝ) (m : ℕ)

/-- The concentration condition of purity.md (9). Each fixed `c` and `ε` has its
own eventual bound. No rate of convergence to zero is required. -/
def TiltedPurityCutoff (l : Filter ι) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ ε : ℝ, 0 < ε →
    Tendsto (fun i ↦ (purityTilt (μ i) (D i) (N i) c).real
      {ω | max 1 (4*c / (1 + 2*c)) ^ m + ε < D i ω}) l (𝓝 0)

namespace PurityMoment

variable (hN : Tendsto N l atTop)
    (hD : ∀ᶠ i in l, Measurable (D i) ∧ ∀ ω, D i ω ∈ Set.Icc 1 ((2:ℝ)^m))
    (htilt : TiltedPurityCutoff μ D N m l)

include hN hD htilt

/-- Transfer an upper bound at any smaller tilt to the optimizing tilt for `t`.
The slack per unit tilt allows for the cut-off, the half-mass cost and the mesh. -/
lemma advance {a q t δ : ℝ} (ht : 1 ≤ t) (ht' : t < 2) (ha : a < tilt t) (hδ : 0 < δ)
    (hq : q + (tilt t - a) * ((m:ℝ) * log t) ≤ envelope m t + (tilt t - a) * δ)
    (hprev : ∀ᶠ i in l, cgf (fun ω ↦ log (D i ω)) (μ i) (a * N i)
      ≤ N i * (q + 3 * δ * a)) :
    ∀ᶠ i in l, cgf (fun ω ↦ log (D i ω)) (μ i) (tilt t * N i)
      ≤ N i * (envelope m t + 3 * δ * tilt t) := by
  let z := (m:ℝ) * log t + δ
  have hε : 0 < exp z - t^m := by
    rw [sub_pos, ← log_lt_iff_lt_exp (pow_pos (lt_of_lt_of_le zero_lt_one ht) m), log_pow]
    exact lt_add_of_pos_right _ hδ
  have hcut := htilt (tilt t) (tilt_pos ht ht') _ hε
  simp only [tilt_inverse ht ht', show t^m + (exp z - t^m) = exp z by ring] at hcut
  have hcost := (hN.atTop_mul_const (mul_pos (sub_pos.mpr ha) hδ)).eventually_ge_atTop (log 2)
  filter_upwards [hprev, hD, hN.eventually_ge_atTop 0, hcost,
    hcut.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/2))] with i hp hi hn hc hh
  have hstep := cgf_step_of_purityTilt (μ i) hi.1 hi.2 hn ha.le (z := z) hh.le
  change log 2 ≤ N i * ((tilt t - a) * δ) at hc
  unfold z at hstep
  linarith only [hstep, hp, hc, mul_le_mul_of_nonneg_left hq hn]

/-- The upper estimate for the cumulant-generating function at each fixed
optimizing parameter. Only a finite number of instances of the cutoff are used. -/
theorem cgf_envelope {t δ : ℝ} (ht : 1 ≤ t) (ht' : t < 2) (hδ : 0 < δ) :
    ∀ᶠ i in l, cgf (fun ω ↦ log (D i ω)) (μ i) (tilt t * N i)
      ≤ N i * (envelope m t + 3 * δ * tilt t) := by
  let Good (s : ℝ) := ∀ᶠ i in l, cgf (fun ω ↦ log (D i ω)) (μ i) (tilt s * N i)
      ≤ N i * (envelope m s + 3 * δ * tilt s)
  have hbase : Good 1 := by
    have ht₁ := tilt_pos (t := 1) le_rfl (by norm_num)
    refine advance μ D N m hN hD htilt (q := 0) le_rfl (by norm_num) ht₁ hδ ?_ ?_
    · have he : envelope m 1 = 0 := by norm_num [envelope]
      simp only [he, log_one, mul_zero, add_zero, zero_add, sub_zero]
      exact (mul_pos ht₁ hδ).le
    · simp
  let ρ := δ / ((m:ℝ)+1)
  have hρ : 0 < ρ := by unfold ρ; positivity
  have hm : (m:ℝ)*ρ ≤ δ := by
    have he : ((m:ℝ)+1)*ρ = δ := mul_div_cancel₀ δ (by positivity : (m:ℝ)+1 ≠ 0)
    linarith
  have iterate (k : ℕ) : ∀ u : ℝ, 1 ≤ u → u < 2 → u ≤ 1 + k * ρ → Good u := by
    induction k with
    | zero =>
      intro u hu _ hu'
      have e : u = 1 := le_antisymm (by simpa using hu') hu
      rwa [e]
    | succ k ih =>
      intro u hu hu' hk
      rcases hu.eq_or_lt with h | hu
      · rwa [← h]
      let s := max 1 (u-ρ)
      have hs : 1 ≤ s := le_max_left _ _
      have hsu : s < u := max_lt hu (sub_lt_self _ hρ)
      have hsk : s ≤ 1 + k * ρ := by
        rw [Nat.cast_succ] at hk
        exact max_le (le_add_of_nonneg_right (by positivity)) (by linarith)
      have hmesh : u - s ≤ ρ := by
        have : u - ρ ≤ s := le_max_right _ _
        linarith
      have hlog : (m:ℝ) * log u ≤ (m:ℝ) * log s + δ := by
        have hle := mul_le_mul_of_nonneg_left ((log_step hs hsu).trans hmesh)
          (Nat.cast_nonneg (α := ℝ) m)
        linarith only [hle, hm]
      have hlt := tilt_lt hsu hu'
      refine advance μ D N m hN hD htilt (hs.trans hsu.le) hu' hlt hδ ?_
        (ih s hs (hsu.trans hu') hsk)
      linarith only [envelope_step m hs hsu hu',
        mul_le_mul_of_nonneg_left hlog (sub_nonneg.mpr hlt.le)]
  obtain ⟨k, hk⟩ := exists_nat_gt ((t-1)/ρ)
  apply iterate k t ht ht'
  linarith only [(div_lt_iff₀ hρ).mp hk]

end PurityMoment

open PurityMoment

/-- Upper half of the angular rate from the tilted estimate (9), at `r = t^m`.
This formulation applies to sequences or to a filter incorporating a state
parameter uniformly. -/
theorem purity_tail_of_tilt
    (hN : Tendsto N l atTop)
    (hD : ∀ᶠ i in l, Measurable (D i) ∧ ∀ ω, D i ω ∈ Set.Icc 1 ((2:ℝ)^m))
    (htilt : TiltedPurityCutoff μ D N m l)
    {t η : ℝ} (ht₁ : 1 < t) (ht₂ : t < 2) (hη : 0 < η) :
    ∀ᶠ i in l, (μ i).real {ω | t^m < D i ω}
      ≤ exp (N i * ((m:ℝ) / 2 * log (2-t) + η)) := by
  have hp := tilt_pos ht₁.le ht₂
  let δ := η / (3 * tilt t)
  have hδ : 0 < δ := div_pos hη (by positivity)
  have he : 3 * δ * tilt t = η := by
    unfold δ
    field_simp
  filter_upwards [hD, hN.eventually_ge_atTop 0, cgf_envelope μ D N m hN hD htilt ht₁.le ht₂ hδ]
    with i hd hn hh
  refine (purity_tail_le_exp_cgf (μ i) hd.1 hd.2 (mul_nonneg hp.le hn)
    (zero_lt_one.trans ht₁) m).trans (exp_le_exp.mpr ?_)
  rw [he, envelope] at hh
  linarith only [hh]

end SYK
