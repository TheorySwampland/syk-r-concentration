module

public import ResearchAtlas.Foundation.SYK
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Topology.Instances.ENNReal.Lemmas
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.NormNum

/-!
# Rates with their finite-size scales

For the Haar statement we parameterize the threshold by `r = t ^ m`, with
`1 < t < 2`. An exponential upper bound is meaningful even when the probability
is zero. For SYK the speed is exactly `2 * spinCount j` including the initial
value 10, and the sector size is `2 ^ (spinCount j - 1)`.
-/

@[expose] public section

noncomputable section
open Filter Real ResearchAtlas.Foundation.SYK
open scoped Topology

namespace SYK

/-- The size in Majorana coordinates, viewed as a real number. -/
def speed (j : ℕ) : ℝ := 2 * (spinCount j : ℝ)

lemma spinCount_pos (j : ℕ) : 0 < spinCount j := by
  unfold spinCount
  omega

lemma speed_pos (j : ℕ) : 0 < speed j :=
  mul_pos (by norm_num) (Nat.cast_pos.mpr (spinCount_pos j))

lemma spinCount_tendsto : Tendsto spinCount atTop atTop := by
  apply tendsto_atTop_mono (f := fun j : ℕ => j) _ tendsto_id
  intro j
  unfold spinCount
  omega

lemma speed_tendsto : Tendsto speed atTop atTop :=
  (tendsto_natCast_atTop_atTop.comp spinCount_tendsto).const_mul_atTop (by norm_num)

/-- Logarithmic probability per Majorana at normalized purity threshold `t^m`. -/
def haarRate (m : ℕ) (t : ℝ) : ℝ := (m : ℝ) / 2 * log (2 - t)

/-- Spectrum union bound including the entropy per Majorana. -/
def spectrumRate (m : ℕ) (t : ℝ) : ℝ := log 2 / 2 + haarRate m t

/-- The root of the entropy-corrected rate. -/
def criticalBase (m : ℕ) : ℝ := 2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)

/-- Constant in the central-band conclusion. -/
def defectCut (m : ℕ) : ℝ := √(criticalBase m ^ m - 1)

theorem criticalBase_bounds {m : ℕ} (hm : 1 ≤ m) :
    1 < criticalBase m ∧ criticalBase m < 2 := by
  have h : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  have hx := rpow_lt_one_of_one_lt_of_neg (x := (2 : ℝ)) (z := -(m : ℝ)⁻¹)
    (by norm_num) (by exact neg_neg_of_pos (inv_pos.mpr h))
  have hp := rpow_pos_of_pos (show (0 : ℝ) < 2 by norm_num) (-(m : ℝ)⁻¹)
  unfold criticalBase
  constructor <;> linarith

theorem criticalBase_pow_bounds {m : ℕ} (hm : 1 ≤ m) :
    1 < criticalBase m ^ m ∧ criticalBase m ^ m < 2 := by
  have h : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  have hm0 : m ≠ 0 := by omega
  have hc := (criticalBase_bounds hm).1
  have hd : 1 < (2 : ℝ) ^ (m : ℝ)⁻¹ :=
    Real.one_lt_rpow (by norm_num) (inv_pos.mpr h)
  have hcmp : criticalBase m < (2 : ℝ) ^ (m : ℝ)⁻¹ := by
    unfold criticalBase
    rw [rpow_neg (by norm_num : (0 : ℝ) ≤ 2)]
    set u : ℝ := (2 : ℝ) ^ (m : ℝ)⁻¹
    have hp : 0 < u := by linarith
    have he : u * u⁻¹ = 1 := mul_inv_cancel₀ hp.ne'
    apply (mul_lt_mul_iff_right₀ hp).mp
    nlinarith [sq_pos_of_pos (sub_pos.mpr hd)]
  refine ⟨one_lt_pow₀ hc hm0, ?_⟩
  calc
    _ < ((2 : ℝ) ^ (m : ℝ)⁻¹) ^ m :=
      pow_lt_pow_left₀ hcmp (by linarith) hm0
    _ = 2 := by
      rw [← rpow_mul_natCast (by norm_num : (0 : ℝ) ≤ 2), inv_mul_cancel₀ h.ne', rpow_one]

theorem defectCut_bounds {m : ℕ} (hm : 1 ≤ m) : 0 < defectCut m ∧ defectCut m < 1 := by
  obtain ⟨hl, hu⟩ := criticalBase_pow_bounds hm
  unfold defectCut
  exact ⟨Real.sqrt_pos.mpr (by linarith), (Real.sqrt_lt' (by norm_num)).mpr (by linarith)⟩

theorem defectCut_one : defectCut 1 = √((1 : ℝ) / 2) := by
  simp only [defectCut, criticalBase, Nat.cast_one, inv_one, rpow_neg_one, pow_one]
  congr 1
  norm_num

theorem spectrumRate_criticalBase {m : ℕ} (hm : 1 ≤ m) :
    spectrumRate m (criticalBase m) = 0 := by
  have h : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  unfold spectrumRate haarRate criticalBase
  rw [sub_sub_cancel, log_rpow (by norm_num : (0 : ℝ) < 2)]
  field_simp
  ring

theorem spectrumRate_neg {m : ℕ} (hm : 1 ≤ m) {t : ℝ}
    (ht : criticalBase m < t) (hu : t < 2) : spectrumRate m t < 0 := by
  have h : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  calc
    _ < spectrumRate m (criticalBase m) := by
      unfold spectrumRate haarRate
      exact add_lt_add_right (mul_lt_mul_of_pos_left
        (log_lt_log (sub_pos.mpr hu) (sub_lt_sub_left ht 2)) (by positivity)) _
    _ = 0 := spectrumRate_criticalBase hm

/-- Positive slack in the trace distance allows a strictly negative exponent. -/
theorem exists_purity_threshold {m : ℕ} (hm : 1 ≤ m) {ε : ℝ} (hε : 0 < ε) :
    ∃ t : ℝ, 1 < t ∧ t < 2 ∧ spectrumRate m t < 0 ∧
      t ^ m ≤ (defectCut m + ε) ^ 2 + 1 := by
  have hh : criticalBase m ^ m < (defectCut m + ε) ^ 2 + 1 := by
    have hs : defectCut m ^ 2 = criticalBase m ^ m - 1 :=
      Real.sq_sqrt (sub_nonneg.mpr (criticalBase_pow_bounds hm).1.le)
    have hc := (defectCut_bounds hm).1
    nlinarith
  have hc := criticalBase_bounds hm
  have hcont : ContinuousAt (fun t : ℝ => t ^ m) (criticalBase m) :=
    continuousAt_id.pow m
  have hnear : ∀ᶠ t in 𝓝[>] (criticalBase m), t < 2 ∧
      t ^ m < (defectCut m + ε) ^ 2 + 1 :=
    ((gt_mem_nhds hc.2).and (hcont.eventually (gt_mem_nhds hh))).filter_mono
      nhdsWithin_le_nhds
  obtain ⟨t, ⟨hu, hr⟩, ht⟩ := (hnear.and self_mem_nhdsWithin).exists
  exact ⟨t, hc.1.trans ht, hu, spectrumRate_neg hm ht hu, hr.le⟩

/-- A log-probability upper bound, stated without evaluating `Real.log` at zero. -/
def ExpUpper (v p : ℕ → ℝ) (a : ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∀ᶠ j in atTop, p j ≤ exp (v j * (a + η))

theorem ExpUpper.tendsto_zero {v p : ℕ → ℝ} {a : ℝ} (h : ExpUpper v p a)
    (hv : Tendsto v atTop atTop) (hp : ∀ j, 0 ≤ p j) (ha : a < 0) :
    Tendsto p atTop (𝓝 0) := by
  have hneg : a + -a / 2 < 0 := by linarith
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds
    (Real.tendsto_exp_atBot.comp (hv.atTop_mul_const_of_neg hneg))
    (Eventually.of_forall hp) (h (-a / 2) (by linarith))

/-- Exact factor before taking the logarithmic limit. -/
theorem sector_exp_le (j : ℕ) (x : ℝ) :
    (2 : ℝ) ^ (spinCount j - 1) * exp (speed j * x) ≤
      exp (speed j * (log 2 / 2 + x)) := by
  have he : (2 : ℝ) ^ spinCount j = exp (speed j * (log 2 / 2)) := by
    rw [show speed j * (log 2 / 2) = (spinCount j : ℝ) * log 2 by unfold speed; ring,
      Real.exp_natCast_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  rw [mul_add, Real.exp_add, ← he]
  exact mul_le_mul_of_nonneg_right
    (pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (Nat.sub_le _ _)) (exp_pos _).le

theorem spectrumRate_of_union {p : ℕ → ℝ} {m : ℕ} {t : ℝ}
    (h : ∀ η : ℝ, 0 < η → ∀ᶠ j in atTop, p j ≤ (2 : ℝ) ^ (spinCount j - 1) *
      exp (speed j * (haarRate m t + η))) :
    ExpUpper speed p (spectrumRate m t) := by
  intro η hη
  filter_upwards [h η hη] with j hj
  exact (hj.trans (sector_exp_le j _)).trans_eq (by unfold spectrumRate; rw [add_assoc])

/-- Exact logarithmic rate for a supremum with an eventually positive lower
witness. One witness per dimension suffices. -/
theorem log_rate_of_exp_sandwich {v p : ℕ → ℝ} {a : ℝ}
    (hv : Tendsto v atTop atTop) (hu : ExpUpper v p a)
    (hl : ∀ η : ℝ, 0 < η → ∀ᶠ j in atTop, exp (v j * (a - η)) ≤ p j) :
    Tendsto (fun j => log (p j) / v j) atTop (𝓝 a) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  filter_upwards [hv.eventually (eventually_gt_atTop 0), hu (ε / 2) (half_pos hε),
    hl (ε / 2) (half_pos hε)] with j hj hj₁ hj₂
  have hp := (exp_pos _).trans_le hj₂
  have hup : log (p j) / v j ≤ a + ε / 2 := by
    rw [div_le_iff₀ hj, mul_comm, Real.log_le_iff_le_exp hp]
    exact hj₁
  have hlo : a - ε / 2 ≤ log (p j) / v j := by
    rw [le_div_iff₀ hj, mul_comm, Real.le_log_iff_exp_le hp]
    exact hj₂
  rw [Real.dist_eq, abs_lt]
  constructor <;> linarith

end SYK
