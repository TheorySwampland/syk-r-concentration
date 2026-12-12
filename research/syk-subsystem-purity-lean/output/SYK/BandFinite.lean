module

public import SYK.EmptyBandLimit
public import SYK.PairOneRate

/-!
# Finite-size full-band estimates and a one-mode limit

The angular quantity is a supremum over input density matrices, one
probability for each input. The additive penalty applies to the actual
closed band. No independence of these two events is used.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter Real
open scoped Topology

namespace SYK

/-- This estimate is available before evaluating any angular rate. -/
theorem syk_band_finite (m j : ℕ) (h : m < spinCount j) (hn : 64 ≤ 2 * spinCount j)
    {u t : ℝ} (hu : 0 < u) (ht : 0 ≤ t) :
    let n := spinCount j
    let M : ℝ := (2*n).choose 4
    (couplingLaw n).real {J | worstDefect m n J > t} ≤
      (2 / M) / u^2 + 4 * (240 / M) + u * 15 +
        (2 : ℝ) ^ (n - 1) * worstAngular m n (t^2 + 1) :=
  (band_probability_le h ht (r := t^2+1) le_rfl).trans
    (add_le_add (empty_band_finite hn hu) (fullPurityBad_le_worstAngular m j h _))

/-- With one mode all terms can be bounded without a Haar supremum. -/
theorem one_mode_band_explicit (j : ℕ) (hn : 64 ≤ 2 * spinCount j)
    {u t : ℝ} (hu : 0 < u) (ht : 0 ≤ t) (ht' : t < 1) :
    let n := spinCount j
    let M : ℝ := (2*n).choose 4
    (couplingLaw n).real {J | worstDefect 1 n J > t} ≤
      (2 / M) / u^2 + 4 * (240 / M) + u * 15 + (2 * (1-t^2))^(n-1) :=
  (one_mode_band_finite j ht ht').trans (add_le_add (empty_band_finite hn hu) le_rfl)

/-- This conclusion uses the actual empty-band estimate. -/
theorem one_mode_central_band {ε : ℝ} (hε : 0 < ε) :
    Tendsto (fun j => couplingLaw (spinCount j)
      {J | worstDefect 1 (spinCount j) J > √((1 : ℝ)/2) + ε}) atTop (𝓝 0) :=
  one_mode_band_of_empty empty_band_vanishes hε

end SYK
