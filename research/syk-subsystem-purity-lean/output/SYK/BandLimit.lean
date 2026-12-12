module

public import SYK.Band
public import SYK.Rate

/-!
# The full band including the empty-band penalty

This step uses two separate estimates. The exponential estimate is for the
unrestricted positive-parity spectrum. For the empty band, convergence to
zero suffices and no exponential conclusion is made.
-/

@[expose] public section

noncomputable section
open Filter MeasureTheory ResearchAtlas.Foundation.SYK
open ResearchAtlas.Atlas0063SykStrongSubsystemEth
open scoped Topology

namespace SYK

instance probability_couplingLaw (n : ℕ) : IsProbabilityMeasure (couplingLaw n) := by
  unfold couplingLaw
  infer_instance

/-- The empty-set penalty requires control of this event independently. -/
def EmptyBandVanishes : Prop :=
  Tendsto (fun j => couplingLaw (spinCount j)
    {J | ¬(bandStates (spinCount j) J).Nonempty}) atTop (𝓝 0)

/-- The version of (25) that also covers zero exceedance probabilities. -/
def FullSpectrumRate (m : ℕ) : Prop :=
  ∀ t : ℝ, 1 < t → t < 2 →
    ExpUpper speed (fun j => (couplingLaw (spinCount j)).real
      (fullPurityBad m (spinCount j) (t^m))) (spectrumRate m t)

theorem band_probability_le {m n : ℕ} (hmn : m < n)
    {t r : ℝ} (ht : 0 ≤ t) (hr : r ≤ t ^ 2 + 1) :
    (couplingLaw n).real {J | worstDefect m n J > t} ≤
      (couplingLaw n).real {J | ¬(bandStates n J).Nonempty} +
        (couplingLaw n).real (fullPurityBad m n r) :=
  (measureReal_mono (band_bad_subset_full hmn ht hr) (measure_ne_top _ _)).trans
    (measureReal_union_le _ _)

/-- Conditional on the full-spectrum estimate and the empty-band limit, the
announced positive threshold holds for the exact Atlas observable. -/
theorem central_band_of_spectrum_rate {m : ℕ} (hm : 1 ≤ m)
    (hs : FullSpectrumRate m) (he : EmptyBandVanishes) {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J > defectCut m + ε}) atTop (𝓝 0) := by
  obtain ⟨t, ht, ht', hneg, hc⟩ := exists_purity_threshold hm hε
  have hpos := (add_pos (defectCut_bounds hm).1 hε).le
  have hz := (hs t ht ht').tendsto_zero speed_tendsto (fun _ => measureReal_nonneg) hneg
  have he' : Tendsto (fun j => (couplingLaw (spinCount j)).real
      {J | ¬(bandStates (spinCount j) J).Nonempty}) atTop (𝓝 0) :=
    (ENNReal.tendsto_toReal_zero_iff (fun j => measure_ne_top _ _)).mpr he
  apply (ENNReal.tendsto_toReal_zero_iff (fun j => measure_ne_top _ _)).mp
  have hsum := he'.add hz
  rw [add_zero] at hsum
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hsum
    (Eventually.of_forall fun _ => ENNReal.toReal_nonneg) ?_
  filter_upwards [spinCount_tendsto.eventually (eventually_gt_atTop m)] with j hj
  exact band_probability_le hj hpos hc

end SYK
