module

public import SYK.EmptyBand
public import SYK.EmptyBandSecond
public import SYK.EmptyBandFourth
public import SYK.QuarticMoment
public import SYK.BandLimit

/-! # Empty-band probability for the fixed-quartic Atlas model -/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter
open scoped Topology

namespace SYK

variable {n : ℕ}

theorem evenMoment_four_l2 (hn : 8 < 2*n) :
    MeanSquareBound (couplingLaw n) (evenMoment n 4)
      (∫ J, evenMoment n 4 J ∂couplingLaw n) (138 / ((2*n).choose 4 : ℝ)) :=
  evenMoment_four_l2_of_sixth hn (evenMoment_six_upper hn)

/-- The manuscript's original `240/M` bound, with its denominator unchanged. -/
theorem evenMoment_four_bound (hn : 8 < 2*n) :
    MeanSquareBound (couplingLaw n) (evenMoment n 4)
      (∫ J, evenMoment n 4 J ∂couplingLaw n) (240 / ((2*n).choose 4 : ℝ)) := by
  have h := evenMoment_four_l2 hn
  exact ⟨h.1, h.2.trans (div_le_div_of_nonneg_right (by norm_num) (Nat.cast_nonneg _))⟩

theorem empty_band_moments (hn : 64 ≤ 2*n) : EmptyBandMoments n :=
  have hn' : 8 < 2*n := by omega
  ⟨evenMoment_second_bound hn',
    ⟨_, evenMoment_four_lower hn, evenMoment_four_bound hn'⟩,
    evenMoment_integrable n 6, evenMoment_six_upper hn'⟩

theorem empty_band_finite (hn : 64 ≤ 2*n) {u : ℝ} (hu : 0 < u) :
    (couplingLaw n).real {J | ¬(bandStates n J).Nonempty} ≤
      (2 / ((2*n).choose 4 : ℝ)) / u^2 + 4 * (240 / ((2*n).choose 4 : ℝ)) + u*15 :=
  empty_band_bound (by omega) (empty_band_moments hn) hu

theorem empty_band_vanishes : EmptyBandVanishes := by
  apply empty_band_tendsto_of_moments
  filter_upwards [eventually_ge_atTop (7 : ℕ)] with j hj
  exact empty_band_moments (by unfold spinCount; omega)

/-- This conditional step has only the unrestricted purity tail left to supply. -/
theorem central_band_of_fullPurityRate {m : ℕ} (hm : 1 ≤ m) (hs : FullSpectrumRate m)
    {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j ↦ couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J > defectCut m + ε}) atTop (𝓝 0) :=
  central_band_of_spectrum_rate hm hs empty_band_vanishes hε

end SYK
