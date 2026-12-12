module

public import SYK.BandLimit
public import Mathlib.Analysis.SpecialFunctions.Log.ENNRealLog
public import Mathlib.Order.LiminfLimsup

/-!
# Extended logarithms in the full-spectrum estimate

The probability may vanish at some sizes. We use the extended logarithm
and the reciprocal of the positive real speed. This gives the actual
limit superior of (25) without an eventual positivity hypothesis.
-/

@[expose] public section
noncomputable section

open Filter MeasureTheory Real ResearchAtlas.Foundation.SYK
open scoped ENNReal

namespace SYK

theorem limsup_log_of_expUpper {p : ℕ → ℝ≥0∞} {v : ℕ → ℝ} {a : ℝ}
    (hp : ∀ j, p j ≠ ⊤) (hv : ∀ j, 0 < v j)
    (hu : ExpUpper v (fun j => (p j).toReal) a) :
    limsup (fun j => ((v j)⁻¹ : ℝ) * ENNReal.log (p j)) atTop ≤ (a : EReal) := by
  refine (limsup_le_iff' (by isBoundedDefault) (by isBoundedDefault)).mpr ?_
  intro y hy
  obtain ⟨b, hb, hby⟩ := EReal.exists_between_coe_real hy
  have hab := EReal.coe_lt_coe_iff.mp hb
  filter_upwards [hu (b - a) (sub_pos.mpr hab)] with j hj
  refine le_trans ?_ hby.le
  by_cases h : p j = 0
  · rw [h, ENNReal.log_zero, EReal.coe_mul_bot_of_pos (inv_pos.mpr (hv j))]
    exact bot_le
  · rw [ENNReal.log_pos_real h (hp j), ← EReal.coe_mul, EReal.coe_le_coe_iff,
      inv_mul_le_iff₀ (hv j), Real.log_le_iff_le_exp (ENNReal.toReal_pos h (hp j))]
    rwa [show a + (b - a) = b by ring] at hj

theorem admissible_root {m : ℕ} (hm : 1 ≤ m) {r : ℝ} (hr : 1 < r)
    (hr' : r < (2 : ℝ)^m) :
    1 < r ^ (1 / (m : ℝ)) ∧ r ^ (1 / (m : ℝ)) < 2 ∧
      (r ^ (1 / (m : ℝ))) ^ m = r := by
  have hp : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  have he : (r ^ (1 / (m : ℝ))) ^ m = r := by
    rw [one_div, rpow_inv_natCast_pow (zero_lt_one.trans hr).le (by omega)]
  refine ⟨one_lt_rpow hr (by positivity), ?_, he⟩
  by_contra! hu
  exact hr'.not_ge ((pow_le_pow_left₀ zero_le_two hu m).trans_eq he)

theorem FullSpectrumRate.limsup {m : ℕ} (hm : 1 ≤ m) (hs : FullSpectrumRate m)
    {r : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    Filter.limsup (fun j => ((speed j)⁻¹ : ℝ) * ENNReal.log
      (couplingLaw (spinCount j) (fullPurityBad m (spinCount j) r))) atTop ≤
        ((log 2 / 2 + (m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))) : ℝ) : EReal) := by
  obtain ⟨ht, ht', he⟩ := admissible_root hm hr hr'
  refine limsup_log_of_expUpper (fun _ => measure_ne_top _ _) speed_pos ?_
  have h := hs _ ht ht'
  rwa [he] at h

end SYK
