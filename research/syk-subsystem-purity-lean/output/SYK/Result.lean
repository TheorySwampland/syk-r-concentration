module

public import SYK.GoodTilt
public import SYK.VacuumLimit
public import SYK.EmptyBandLimit

/-!
# The three purity conclusions

The spin count in the angular assertions ranges over all naturals. Only
the SYK assertions restrict it to the sequence in the Atlas statement.
The limit for the band has a strictly positive threshold.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Filter Real MeasureTheory
open scoped Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

/-- (2) Every density matrix is admissible, and at each size the state
supremum is taken after evaluating the Haar probability. -/
theorem haar_purity_extremum (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    (∀ᶠ n in atTop, 0 < worstAngular m n r) ∧
    Tendsto (fun n => log (worstAngular m n r) / (2 * (n : ℝ))) atTop
      (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))))) :=
  haar_extremum_of_bounds hm (Tilt.uniform_haar_upper m hm) (haar_lower hm) r hr hr'

/-- The explicit vacuum family has the same exponent. -/
theorem vacuum_purity_rate (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    (∀ᶠ n in atTop, 0 < vacuumProbability m n r) ∧
    Tendsto (fun n => log (vacuumProbability m n r) / (2 * (n : ℝ))) atTop
      (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))))) :=
  vacuum_rate_of_upper hm (Tilt.uniform_haar_upper m hm) hr hr'

/-- Exponential form, including all sizes where the event is null. -/
theorem syk_full_spectrum_rate (m : ℕ) (hm : 1 ≤ m) : FullSpectrumRate m :=
  syk_spectrum_of_haar (Tilt.uniform_haar_upper m hm)

/-- (25) The event contains all positive-parity unit eigenstates at all energies. -/
theorem syk_full_spectrum_purity (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    Filter.limsup (fun j => ((speed j)⁻¹ : ℝ) * ENNReal.log
      (couplingLaw (spinCount j) (fullPurityBad m (spinCount j) r))) atTop ≤
        ((log 2 / 2 + (m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))) : ℝ) : EReal) :=
  FullSpectrumRate.limsup hm (syk_full_spectrum_rate m hm) hr hr'

/-- (1) The exact closed band, original defect and empty-band value two. -/
theorem syk_central_band_bound (m : ℕ) (hm : 1 ≤ m) (ε : ℝ) (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect m (spinCount j) J >
        √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) + ε}) atTop (𝓝 0) :=
  syk_band_of_haar m hm (Tilt.uniform_haar_upper m hm) empty_band_vanishes ε hε

/-- The bound is nontrivial and falls short of the zero-defect goal. -/
theorem syk_central_band_constant (m : ℕ) (hm : 1 ≤ m) :
    0 < √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) ∧
      √((2 - (2 : ℝ) ^ (-(m : ℝ)⁻¹)) ^ m - 1) < 1 :=
  defectCut_bounds hm

end SYK
