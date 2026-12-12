module

public import SYK.MomentSplit

/-!
# The exponents and constants of the variance decomposition

The cutoff is `δ = N^(-1/8)`, the guaranteed gain is `δ²/2`, and the integer
depth is `⌈N^(3/8)⌉`. A per-step loss `K N^(-1/2)` is allowed.
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Real
open scoped Topology

namespace SYK

variable {ι : Type*} {l : Filter ι} {N : ι → ℝ}

/-- Integer depth of the two-outcome measurement in angular.md. -/
def varianceDepth (u : ℝ) : ℕ := ⌈u ^ (3/8:ℝ)⌉₊

/-- The guaranteed gain once the `O(N^(-1/2))` perturbation is absorbed. -/
def varianceGain (u : ℝ) : ℝ := (u ^ (-(1/8:ℝ)))^2 / 2

/-- A ceiling does not affect the strict gap of two power exponents. -/
lemma tendsto_varianceDepth_mul {b : ℝ} (hb : 3/8 < b) (hN : Tendsto N l atTop) :
    Tendsto (fun i ↦ (varianceDepth (N i):ℝ) * (N i)^(-b)) l (𝓝 0) := by
  have hu : Tendsto (fun i ↦ (N i)^(-(b-3/8)) + (N i)^(-b)) l (𝓝 0) := by
    simpa only [Function.comp_def, zero_add] using
      (((tendsto_rpow_neg_atTop (sub_pos.mpr hb)).comp hN).add
        ((tendsto_rpow_neg_atTop (show 0 < b by linarith)).comp hN))
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hu ?_ ?_
  · filter_upwards [hN.eventually_gt_atTop 0] with i hi
    exact mul_nonneg (Nat.cast_nonneg _) (rpow_nonneg hi.le _)
  filter_upwards [hN.eventually_gt_atTop 0] with i hi
  have hceil : (varianceDepth (N i):ℝ) ≤ (N i)^(3/8:ℝ) + 1 :=
    (Nat.ceil_lt_add_one (rpow_nonneg hi.le _)).le
  refine (mul_le_mul_of_nonneg_right hceil (rpow_nonneg hi.le (-b))).trans_eq ?_
  rw [add_mul, one_mul, ← rpow_add hi, show (3/8:ℝ) + -b = -(b-3/8) by ring]

lemma tendsto_varianceDepth_div (hN : Tendsto N l atTop) :
    Tendsto (fun i ↦ (varianceDepth (N i):ℝ) / N i) l (𝓝 0) := by
  refine (tendsto_varianceDepth_mul (b := 1) (by norm_num) hN).congr' ?_
  filter_upwards [hN.eventually_gt_atTop 0] with i hi
  rw [rpow_neg hi.le, rpow_one, div_eq_mul_inv]

lemma tendsto_varianceDepth_gain (hN : Tendsto N l atTop) :
    Tendsto (fun i ↦ (varianceDepth (N i):ℝ) * varianceGain (N i)) l atTop := by
  have hlow : Tendsto (fun i ↦ (N i)^(1/8:ℝ) / 2) l atTop :=
    ((tendsto_rpow_atTop (by norm_num : (0:ℝ) < 1/8)).comp hN).atTop_div_const zero_lt_two
  refine tendsto_atTop_mono' l ?_ hlow
  filter_upwards [hN.eventually_gt_atTop 0] with i hi
  have hceil : (N i)^(3/8:ℝ) ≤ (varianceDepth (N i):ℝ) := Nat.le_ceil _
  have he : (N i)^(3/8:ℝ) * varianceGain (N i) = (N i)^(1/8:ℝ) / 2 := by
    unfold varianceGain
    rw [← mul_div_assoc, ← rpow_mul_natCast hi.le, ← rpow_add hi]
    norm_num
  rw [← he]
  exact mul_le_mul_of_nonneg_right hceil (by unfold varianceGain; positivity)

lemma tendsto_varianceDepth_error (K : ℝ) (hN : Tendsto N l atTop) :
    Tendsto (fun i ↦ (varianceDepth (N i):ℝ) * (K * (N i)^(-(1/2:ℝ)))) l (𝓝 0) := by
  simpa only [mul_left_comm K, mul_zero] using
    (tendsto_varianceDepth_mul (b := 1/2) (by norm_num) hN).const_mul K

/-- Uniform upper rate on all states from the tilted estimate on good states
and a one-step potential gain with the manuscript's constants. -/
theorem purity_tail_of_variance_split {Ω X : ι → Type*} [∀ i, MeasurableSpace (Ω i)]
    (μ : ∀ i, Measure (Ω i)) [∀ i, IsProbabilityMeasure (μ i)]
    (D : ∀ i, X i → Ω i → ℝ) (Good : ∀ i, X i → Prop) (E : ∀ i, X i → ℝ)
    (m : ℕ) (hm : 0 < m) {K : ℝ} (hN : Tendsto N l atTop)
    (hD : ∀ᶠ i in l, ∀ x : X i, Measurable (D i x) ∧
      ∀ ω, D i x ω ∈ Set.Icc 1 ((2:ℝ)^m))
    (hsplit : ∀ᶠ i in l, PuritySplit (D i) (Good i) (E i)
      ((2:ℝ)^m) (1/2) (varianceGain (N i)) (K * (N i)^(-(1/2:ℝ))))
    (htilt : UniformTiltedPurityCutoff (G := fun i ↦ {y // Good i y}) μ
      (fun i y ↦ D i y.1) N m l) :
    UniformPurityTail μ D N m l := by
  refine purity_tail_tree (G := fun i ↦ {y // Good i y}) μ (fun i y ↦ D i y.1)
    D N m hN ?_ htilt ?_
  · filter_upwards [hD] with i hi
    exact fun y ↦ hi y.1
  intro t _ _
  exact purity_cover_of_split D Good E N (fun i ↦ varianceGain (N i))
    (fun i ↦ K * (N i)^(-(1/2:ℝ))) (fun i ↦ varianceDepth (N i))
    hsplit hN (tendsto_varianceDepth_div hN) (tendsto_varianceDepth_gain hN)
    (tendsto_varianceDepth_error K hN) m hm t

end SYK
