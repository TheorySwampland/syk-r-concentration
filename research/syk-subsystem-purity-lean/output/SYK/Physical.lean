module

public import SYK.Result

/-!
# Matrix and full-spectrum formulations

The Haar limit can be read directly on the partial trace after any spin
implementation. The implementing unitaries need no measurable selection.
The second formulation writes the strict exceedance of a supremum, retaining
all unit vectors even at multiple eigenvalues.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Filter Real Matrix
open scoped Matrix ComplexOrder Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

abbrev SpinImplementation := ∀ n, Frame n → Matrix (Spin n) (Spin n) ℂ

/-- Every frame admits a pointwise implementation, including reflections. -/
theorem exists_spin_implementation : ∃ U : SpinImplementation,
    ∀ n (R : Frame n), IsPinLift R (U n R) :=
  ⟨fun _ R => Classical.choose (exists_pin_lift R),
    fun _ R => Classical.choose_spec (exists_pin_lift R)⟩

/-- Trace the common environment word after parity averaging and spin rotation. -/
def tracePurity (U : SpinImplementation) (m n : ℕ) (ρ : Density n) (R : Frame n) : ℝ :=
  if h : m ≤ n then
    let A := reduceSpin m n h ((U n R)ᴴ * parityAverage ρ.val * U n R)
    (2 : ℝ)^m * (A * A).trace.re
  else 1

theorem tracePurity_eq {U : SpinImplementation} (hU : ∀ n R, IsPinLift R (U n R))
    (m n : ℕ) (ρ : Density n) : tracePurity U m n ρ = samplePurity m n ρ := by
  funext R
  by_cases h : m ≤ n
  · rw [tracePurity, dite_eq_left h, samplePurity_of_le h, rotatedPurity_eq_trace,
      (hU n R).frameReduction_rotatedPrefix h _ ρ.property.1]
  · rw [tracePurity, dite_eq_right h, samplePurity, dite_eq_right h]

theorem continuous_tracePurity {U : SpinImplementation} (hU : ∀ n R, IsPinLift R (U n R))
    (m n : ℕ) (ρ : Density n) : Continuous (tracePurity U m n ρ) := by
  rw [tracePurity_eq hU]
  exact continuous_samplePurity m n ρ

/-- The same (2) with the state space and probability supremum displayed.
The implementation variable is universally quantified and can be instantiated
using `exists_spin_implementation`. -/
theorem haar_purity_trace_limit (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) (U : SpinImplementation)
    (hU : ∀ n R, IsPinLift R (U n R)) :
    let p := fun n : ℕ => sSup (Set.range fun ρ :
      {A : Matrix (Spin n) (Spin n) ℂ // A.PosSemidef ∧ A.trace = 1} =>
        (orthogonalHaar (V n)).real {R | r < tracePurity U m n ρ R})
    (∀ᶠ n in atTop, 0 < p n) ∧
      Tendsto (fun n => log (p n) / (2 * (n : ℝ))) atTop
        (𝓝 ((m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))))) := by
  have he : tracePurity U m = samplePurity m :=
    funext fun n => funext fun ρ => tracePurity_eq hU m n ρ
  rw [he]
  exact haar_purity_extremum m hm r hr hr'

theorem fullPurityBad_eq_sup (m n : ℕ) (r : ℝ) :
    fullPurityBad m n r = {J | ∃ h : m < n, r <
      sSup ((localPurity m n h.le) '' allStates n J)} := by
  ext J
  simp only [fullPurityBad, Set.mem_ofPred_eq]
  apply exists_congr
  intro h
  have hc : 0 < Fintype.card (EvenSpin n) := by
    rw [card_evenSpin (by omega : 0 < n)]
    positivity
  obtain ⟨ψ, hψ⟩ := orderedStates_nonempty n ⟨0,hc⟩ J
  have hn : (allStates n J).Nonempty :=
    ⟨ψ, orderedStates_subset_allStates n _ J hψ⟩
  rw [lt_csSup_iff ((isCompact_allStates n J).image
    (continuous_localPurity h.le)).bddAbove (hn.image _)]
  simp only [Set.exists_mem_image, gt_iff_lt]

/-- (25) with the physical marginal and the set of eigenvectors displayed.
A null event contributes negative infinity. -/
theorem syk_full_spectrum_sup (m : ℕ) (hm : 1 ≤ m) (r : ℝ)
    (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    Filter.limsup (fun j =>
      let n := spinCount j
      ((2 * (n : ℝ))⁻¹ : ℝ) * ENNReal.log (couplingLaw n
        {J | ∃ h : m < n, r < sSup
          ((fun ψ => (2 : ℝ)^m * ((marginal m n h.le ψ) * (marginal m n h.le ψ)).trace.re) ''
            {ψ | (∑ w, Complex.normSq (ψ w)) = 1 ∧
              (∀ w, (∏ i, zSign (w i)) * ψ w = ψ w) ∧
              ∃ E : ℝ, (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ})})) atTop ≤
        ((log 2 / 2 + (m : ℝ) / 2 * log (2 - r ^ (1 / (m : ℝ))) : ℝ) : EReal) := by
  have hs := syk_full_spectrum_purity m hm r hr hr'
  simp_rw [fullPurityBad_eq_sup] at hs
  exact hs

end SYK
