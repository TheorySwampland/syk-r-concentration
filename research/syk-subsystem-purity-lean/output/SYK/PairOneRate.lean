module

public import SYK.Consequence
public import SYK.SphereOne
public import SYK.PairOneVacuum

/-!
# One-mode sharp Haar rate and SYK bounds

The exact rate is for the supremum over deterministic states, taken outside
the frame probability. The spectral estimates keep the entropy of the whole
positive-parity sector. The full band has its own empty-event term.
-/

@[expose] public section

noncomputable section

open MeasureTheory Filter Real ResearchAtlas.Foundation.SYK
open ResearchAtlas.Atlas0063SykStrongSubsystemEth
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology

namespace SYK

/-- The two-sided Haar statement at subsystem size one. -/
theorem one_mode_haar_extremum : HaarExtremum 1 :=
  haar_extremum_of_bounds (m := 1) le_rfl one_purity_upper
    (fun _ ht ht' ↦ one_purity_lower ht ht')

/-- The rate per Majorana for an arbitrary density matrix. The supremum is
taken for each size. Eventual positivity excludes any use of `Real.log 0`. -/
theorem one_mode_haar_rate {r : ℝ} (hr : 1 < r) (hr' : r < 2) :
    (∀ᶠ n in atTop, 0 < supPurityProbability (frameLaw n) (samplePurity 1 n) r) ∧
    Tendsto (fun n ↦ log (supPurityProbability (frameLaw n) (samplePurity 1 n) r) /
        (2 * (n : ℝ))) atTop (𝓝 (1 / 2 * log (2-r))) := by
  simpa only [worstAngular, Nat.cast_one, div_one, Real.rpow_one] using
    one_mode_haar_extremum r hr (by rw [pow_one]; exact hr')

/-- Finite-size estimate for all energies, with sector size `2^(n-1)`.
The factor `2*(2-r)` is below one for `r > 3/2`. -/
theorem one_mode_spectrum_finite (j : ℕ) {r : ℝ} (hr : 1 ≤ r) (hr' : r < 2) :
    (couplingLaw (spinCount j)).real (fullPurityBad 1 (spinCount j) r) ≤
      (2 * (2-r))^(spinCount j - 1) := by
  have hn : 2 ≤ spinCount j := by unfold spinCount; omega
  rw [mul_pow]
  exact fullPurityBad_le_frame (m := 1) j hn (pow_nonneg (sub_nonneg.mpr hr'.le) _)
    (fun ρ ↦ one_purity_finite hn ρ hr hr')

/-- Exponential upper bound (25) for one mode. No empty-band assumption. -/
theorem one_mode_spectrum_rate : FullSpectrumRate 1 :=
  syk_spectrum_of_haar (m := 1) one_purity_upper

/-- Finite-size inequality in the exact Atlas convention. If the band is empty
its contribution to the upper bound is the probability of that event. -/
theorem one_mode_band_finite (j : ℕ) {u : ℝ} (hu : 0 ≤ u) (hu' : u < 1) :
    (couplingLaw (spinCount j)).real {J | worstDefect 1 (spinCount j) J > u} ≤
      (couplingLaw (spinCount j)).real {J | ¬(bandStates (spinCount j) J).Nonempty} +
        (2 * (1-u^2))^(spinCount j - 1) := by
  have hn : 1 < spinCount j := by unfold spinCount; omega
  have hs := one_mode_spectrum_finite j (r := u^2+1) (by nlinarith) (by nlinarith)
  rw [show 2 - (u^2+1) = 1-u^2 by ring] at hs
  exact (band_probability_le hn hu (r := u^2+1) le_rfl).trans (add_le_add le_rfl hs)

/-- Positive threshold `1/√2` in the full closed band with the Atlas penalty
two for an empty band. Only the empty-band probability is assumed to vanish. -/
theorem one_mode_band_of_empty (he : EmptyBandVanishes) {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j ↦ couplingLaw (spinCount j)
      {J | worstDefect 1 (spinCount j) J > √((1 : ℝ)/2) + ε}) atTop (𝓝 0) := by
  rw [← defectCut_one]
  exact syk_band_of_haar 1 le_rfl one_purity_upper he ε hε

end SYK
