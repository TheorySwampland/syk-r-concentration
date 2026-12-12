module

public import SYK.MomentLimit

/-!
# Exponential rate of a positive fixed prefactor

The geometry of the vacuum event supplies one small interval at each mode.
A positive prefactor independent of the dimension contributes no cost to the
limiting rate for fixed subsystem size.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

/-- The exact speed here is `N = 2*n`. -/
lemma eventual_exp_le_const_pow (m : ℕ) {C B δ : ℝ} (hC : 0 < C) (hB : 0 < B)
    (hδ : 0 < δ) :
    ∀ᶠ n : ℕ in atTop, exp (2 * (n:ℝ) * ((m:ℝ) / 2 * log B - δ))
      ≤ C * B ^ (m*n) := by
  have h : Tendsto (fun n : ℕ ↦ (n:ℝ) * (2*δ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_mul_const (by positivity)
  filter_upwards [h.eventually_ge_atTop (-log C)] with n hn
  rw [← le_log_iff_exp_le (by positivity), log_mul hC.ne' (pow_pos hB (m*n)).ne',
    log_pow, Nat.cast_mul]
  linarith only [hn]

/-- A lower construction at every slightly larger base `a` suffices. -/
theorem purityWitnessLower_of_base {Ω G : ℕ → Type*} [∀ n, MeasurableSpace (Ω n)]
    (μ : ∀ n, Measure (Ω n)) (D : ∀ n, G n → Ω n → ℝ) (m : ℕ)
    {t : ℝ} (_ht : 1 < t) (_ht' : t < 2)
    (h : ∀ a : ℝ, t < a → a < 2 → ∃ C : ℝ, 0 < C ∧
      ∀ᶠ n : ℕ in atTop, ∃ x : G n,
        C * (2-a) ^ (m*n) ≤ (μ n).real {ω | t^m < D n x ω}) :
    PurityWitnessLower μ D (fun n ↦ 2 * (n:ℝ)) m atTop t := by
  intro b hb hb' δ hδ
  have hb₀ := (sqrt_nonneg _).trans_lt hb
  have hb₂ : b^2 < 1 := by nlinarith only [hb₀, hb']
  have ha : t < 1 + b^2 := by linarith only [lt_sq_of_sqrt_lt hb]
  have hu : 1 + b^2 < 2 := by linarith only [hb₂]
  obtain ⟨C, hC, hlow⟩ := h (1 + b^2) ha hu
  have hbase : 2 - (1 + b^2) = 1 - b^2 := by ring
  simp only [hbase] at hlow
  filter_upwards [hlow, eventual_exp_le_const_pow m hC (sub_pos.mpr hb₂) hδ]
    with n hn hg
  obtain ⟨x, hx⟩ := hn
  exact ⟨x, hg.trans hx⟩

end SYK
