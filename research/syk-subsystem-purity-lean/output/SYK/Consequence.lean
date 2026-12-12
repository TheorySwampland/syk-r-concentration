module

public import SYK.Orbit
public import SYK.MomentLimit
public import SYK.MomentScale

/-!
# Exact conversion of a Haar rate to the SYK spectrum and band

The hypothesis on the Haar tail concerns the state chosen before a fresh
independent frame. It is an upper bound only. The matching lower bound, when
available, enters the logarithmic equality and is never needed for SYK.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter Real
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology

namespace SYK

def majoranaScale (n : ℕ) : ℝ := 2 * (n : ℝ)

theorem majoranaScale_tendsto : Tendsto majoranaScale atTop atTop :=
  tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num : (0 : ℝ) < 2)

/-- Worst single-state angular probability. The supremum is outside the probability. -/
def worstAngular (m n : ℕ) (r : ℝ) : ℝ :=
  supPurityProbability (frameLaw n) (samplePurity m n) r

/-- Upper half of the assertion, including possible probabilities equal to zero. -/
def HaarUpper (m : ℕ) : Prop :=
  UniformPurityTail frameLaw (samplePurity m) majoranaScale m atTop

/-- Lower half, with a state for each dimension at each admissible radius. -/
def HaarLower (m : ℕ) : Prop :=
  ∀ t : ℝ, 1 < t → t < 2 →
    PurityWitnessLower frameLaw (samplePurity m) majoranaScale m atTop t

/-- Exact formulation of the angular limit plus eventual positivity. -/
def HaarExtremum (m : ℕ) : Prop :=
  ∀ r : ℝ, 1 < r → r < (2 : ℝ)^m →
    (∀ᶠ n in atTop, 0 < worstAngular m n r) ∧
      Tendsto (fun n => log (worstAngular m n r) / (2 * (n : ℝ))) atTop
        (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ)))))

theorem haar_extremum_of_bounds {m : ℕ} (hm : 1 ≤ m)
    (hu : HaarUpper m) (hl : HaarLower m) : HaarExtremum m := by
  intro r hr hr'
  have ht : 1 < r ^ (1 / (m : ℝ)) := by
    have hp : (0 : ℝ) < m := Nat.cast_pos.mpr hm
    exact one_lt_rpow hr (by positivity)
  have ht' : r ^ (1 / (m : ℝ)) < 2 := by
    have he : (r ^ (1 / (m : ℝ))) ^ m = r := by
      rw [one_div, rpow_inv_natCast_pow (zero_lt_one.trans hr).le (by omega)]
    by_contra! h
    exact hr'.not_ge ((pow_le_pow_left₀ zero_le_two h m).trans_eq he)
  have he := supPurityProbability_bounds_rpow frameLaw (samplePurity m)
    majoranaScale m hm majoranaScale_tendsto hu hr hr' (hl _ ht ht')
  constructor
  · filter_upwards [he 1 zero_lt_one] with n hn
    exact (exp_pos _).trans_le hn.1
  · exact log_rate_of_exp_sandwich (v := majoranaScale)
      (p := fun n => worstAngular m n r) majoranaScale_tendsto
      (fun δ hδ => (he δ hδ).mono fun _ h => h.2)
      (fun δ hδ => (he δ hδ).mono fun _ h => h.1)

/-- Finite-sample reduction to the literal supremum over mixed input states. -/
theorem fullPurityBad_le_worstAngular (m j : ℕ) (h : m < spinCount j) (r : ℝ) :
    (couplingLaw (spinCount j)).real (fullPurityBad m (spinCount j) r) ≤
      (2 : ℝ) ^ (spinCount j - 1) * worstAngular m (spinCount j) r := by
  let f (ρ : Density (spinCount j)) :=
    (frameLaw (spinCount j)).real {R | r < samplePurity m (spinCount j) ρ R}
  have hb : BddAbove (Set.range f) := by
    refine ⟨1, ?_⟩
    rintro _ ⟨ρ, rfl⟩
    exact measureReal_le_one
  have hle (ρ : Density (spinCount j)) : f ρ ≤ worstAngular m (spinCount j) r :=
    le_csSup hb (Set.mem_range_self ρ)
  have hcard : 0 < Fintype.card (EvenSpin (spinCount j)) := by
    rw [card_evenSpin (spinCount_pos j)]
    positivity
  obtain ⟨ψ, hψ⟩ := orderedStates_nonempty _ ⟨0, hcard⟩ (0 : Disorder (spinCount j))
  exact fullPurityBad_le_frame j h
    (measureReal_nonneg.trans (hle (vectorDensity ψ hψ.1))) hle

/-- Exact entropy cost, for every fixed threshold and all energy levels at once. -/
theorem syk_spectrum_of_haar {m : ℕ} (hu : HaarUpper m) : FullSpectrumRate m := by
  intro t ht ht'
  apply spectrumRate_of_union
  intro η hη
  filter_upwards [spinCount_tendsto.eventually (eventually_gt_atTop m),
    spinCount_tendsto.eventually (hu t ht ht' η hη)] with j hj htail
  exact fullPurityBad_le_frame j hj (exp_pos _).le htail

/-- Central-band conclusion in the original Atlas law. The input on empty
bands carries no exponential rate. The shift is strictly positive for every m. -/
theorem syk_band_of_haar (m : ℕ) (hm : 1 ≤ m)
    (hu : HaarUpper m) (he : EmptyBandVanishes) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J >
        √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) + ε}) atTop (𝓝 0) :=
  central_band_of_spectrum_rate hm (syk_spectrum_of_haar hu) he hε

/-- End of the proof from two local estimates. Both outstanding inputs are
quantified on actual density matrices and Haar frames. -/
theorem haar_upper_of_split_and_tilt {m : ℕ} (hm : 1 ≤ m)
    (Good : ∀ n, Density n → Prop) (E : ∀ n, Density n → ℝ) {C : ℝ}
    (hsplit : ∀ᶠ n in atTop, PuritySplit (samplePurity m n) (Good n) (E n)
        ((2 : ℝ)^m) (1/2) (varianceGain (majoranaScale n))
        (C * majoranaScale n ^ (-(1/2 : ℝ))))
    (htilt : UniformTiltedPurityCutoff (G := fun n => {ρ // Good n ρ}) frameLaw
      (fun n ρ => samplePurity m n ρ.val) majoranaScale m atTop) :
    HaarUpper m := by
  refine purity_tail_of_variance_split frameLaw (samplePurity m) Good E m hm
    majoranaScale_tendsto ?_ hsplit htilt
  exact Eventually.of_forall fun n ρ =>
    ⟨(continuous_samplePurity m n ρ).measurable, samplePurity_mem_Icc m n ρ⟩

end SYK
