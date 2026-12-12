module

public import SYK.EmptyBandCore
public import SYK.SimpleBand
public import Mathlib.Topology.Instances.ENNReal.Lemmas
public import Mathlib.Topology.Algebra.Order.Field
public import Mathlib.Analysis.SpecificLimits.Basic

/-!
# Empty central band in the Atlas model

A finite upper bound and a limit theorem in terms of the original, normalized
positive-sector trace moments. The analytic moment inputs are separated below.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter
open scoped Topology ENNReal BigOperators

namespace SYK

variable {n : ℕ}

theorem evenMoment_eq_spectralMean (J : Quartet n → ℝ) (k : ℕ) :
    evenMoment n k J = spectralMean (fun i ↦ orderedEnergy n i J) k :=
  (spectralMean_eq_trace (evenHamiltonian_hermitian J) k).symm

theorem evenMoment_six_nonneg (J : Quartet n → ℝ) : 0 ≤ evenMoment n 6 J := by
  rw [evenMoment_eq_spectralMean]
  exact spectralMean_six_nonneg _

theorem empty_band_moment_inequality (hn : 0 < n) {J : Quartet n → ℝ}
    (he : ¬(bandStates n J).Nonempty) (u : ℝ) :
    1 ≤ (1 + 2*u) * evenMoment n 2 J - (2*u + u^2) * evenMoment n 4 J +
      u^2 * evenMoment n 6 J := by
  simp_rw [evenMoment_eq_spectralMean]
  apply empty_spectral_inequality _ _ _ u
  · rw [Fintype.card_fin, card_evenSpin hn]
    positivity
  · intro i hi
    exact he (bandStates_nonempty_iff_ordered.mpr ⟨i, hi⟩)

/-- Sufficient input for the Atlas empty-band estimate. The center of the
fourth trace may be its exact finite-size mean. -/
structure EmptyBandMoments (n : ℕ) : Prop where
  second : MeanSquareBound (couplingLaw n) (evenMoment n 2) 1
    (2 / ((2*n).choose 4 : ℝ))
  fourth : ∃ d : ℝ, 5 / 2 ≤ d ∧ MeanSquareBound (couplingLaw n) (evenMoment n 4) d
    (240 / ((2*n).choose 4 : ℝ))
  sixth_integrable : Integrable (evenMoment n 6) (couplingLaw n)
  sixth : (∫ J, evenMoment n 6 J ∂couplingLaw n) ≤ 15

theorem empty_band_bound (hn : 0 < n) (hm : EmptyBandMoments n) {u : ℝ} (hu : 0 < u) :
    (couplingLaw n).real {J | ¬(bandStates n J).Nonempty} ≤
      (2 / ((2*n).choose 4 : ℝ)) / u^2 + 4 * (240 / ((2*n).choose 4 : ℝ)) + u*15 := by
  classical
  let : IsProbabilityMeasure (couplingLaw n) := by unfold couplingLaw; infer_instance
  obtain ⟨d, hd, hd'⟩ := hm.fourth
  exact measureReal_empty_of_moments (couplingLaw n) _ _ _ _ hu
    (fun _ he ↦ empty_band_moment_inequality hn he u) hm.second hd' hd evenMoment_six_nonneg
    hm.sixth_integrable hm.sixth

/-- The number of independent Gaussian couplings diverges on the exact Atlas subsequence. -/
theorem coupling_count_atTop :
    Tendsto (fun j ↦ (((2 * spinCount j).choose 4 : ℕ) : ℝ)) atTop atTop := by
  refine tendsto_natCast_atTop_atTop.comp (tendsto_atTop_mono (f := fun j : ℕ ↦ j) ?_
    tendsto_id)
  intro j
  have hj : 4 ≤ (2 * spinCount j) / 2 := by unfold spinCount; omega
  calc
    j ≤ 2 * spinCount j := by unfold spinCount; omega
    _ = (2 * spinCount j).choose 1 := (Nat.choose_one_right _).symm
    _ ≤ (2 * spinCount j).choose 2 := Nat.choose_le_succ_of_lt_half_left (by omega)
    _ ≤ (2 * spinCount j).choose 3 := Nat.choose_le_succ_of_lt_half_left (by omega)
    _ ≤ (2 * spinCount j).choose 4 := Nat.choose_le_succ_of_lt_half_left (by omega)

/-- Only the eventual moment inputs are used. In particular, there is no
assumption of an exponentially small empty-band probability. -/
theorem empty_band_tendsto_of_moments
    (hm : ∀ᶠ j in atTop, EmptyBandMoments (spinCount j)) :
    Tendsto (fun j ↦ couplingLaw (spinCount j)
      {J | ¬(bandStates (spinCount j) J).Nonempty}) atTop (𝓝 0) := by
  classical
  have hfinite (j : ℕ) (s : Set (Quartet (spinCount j) → ℝ)) :
      couplingLaw (spinCount j) s ≠ ∞ := by
    unfold couplingLaw
    exact measure_ne_top _ _
  refine (ENNReal.tendsto_toReal_zero_iff (fun j ↦ hfinite j _)).mp ?_
  refine tendsto_order.mpr ⟨fun a ha ↦ Eventually.of_forall fun j ↦
    ha.trans_le ENNReal.toReal_nonneg, ?_⟩
  intro ε hε
  let u := ε / 30
  have hu : 0 < u := by unfold u; positivity
  have hut : u * 15 < ε := by unfold u; linarith
  have h₂ := (tendsto_const_nhds (x := (2 : ℝ))).div_atTop coupling_count_atTop
  have h₄ := (tendsto_const_nhds (x := (240 : ℝ))).div_atTop coupling_count_atTop
  have hlim := ((h₂.div_const (u^2)).add (h₄.const_mul 4)).add_const (u*15)
  simp only [zero_div, mul_zero, add_zero, zero_add] at hlim
  filter_upwards [hm, hlim.eventually (gt_mem_nhds hut)] with j hj hcut
  exact (empty_band_bound (by unfold spinCount; omega) hj hu).trans_lt hcut

end SYK
