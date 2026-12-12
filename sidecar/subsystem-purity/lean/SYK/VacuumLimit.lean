module

public import SYK.Consequence
public import SYK.LogSpectrum
public import SYK.PairVacuum

/-!
# The matching exponent of a fixed family

The positive-parity all-zero vector is the same for all radii at a given
dimension. The witness does not depend on a Haar draw or a disorder sample.
-/

@[expose] public section
noncomputable section

open Filter Real MeasureTheory
open scoped Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {m : ℕ}

theorem haar_lower (hm : 1 ≤ m) : HaarLower m :=
  fun _ ht ht' => vacuum_purity_witness hm ht ht'

def vacuumProbability (m n : ℕ) (r : ℝ) : ℝ :=
  (frameLaw n).real {R | r < samplePurity m n (Pair.vacuumState n) R}

theorem vacuum_lower (hm : 1 ≤ m) {r : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m)
    {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, exp (2 * (n : ℝ) *
        ((m : ℝ)/2 * log (2 - r ^ (1 / (m : ℝ))) - η)) ≤ vacuumProbability m n r := by
  obtain ⟨ht, ht', he⟩ := admissible_root hm hr hr'
  have hv := vacuum_purity_exp_lower hm ht ht' hη
  rwa [he] at hv

theorem vacuum_rate_of_upper (hm : 1 ≤ m) (hu : HaarUpper m)
    {r : ℝ} (hr : 1 < r) (hr' : r < (2 : ℝ)^m) :
    (∀ᶠ n in atTop, 0 < vacuumProbability m n r) ∧
      Tendsto (fun n => log (vacuumProbability m n r) / (2 * (n : ℝ))) atTop
        (𝓝 ((m : ℝ)/2 * log (2 - r ^ (1 / (m : ℝ))))) := by
  constructor
  · filter_upwards [vacuum_lower hm hr hr' zero_lt_one] with n hn
    exact (exp_pos _).trans_le hn
  · refine log_rate_of_exp_sandwich (p := fun n => vacuumProbability m n r)
      majoranaScale_tendsto ?_ (fun _ hη => vacuum_lower hm hr hr' hη)
    intro η hη
    filter_upwards [uniformPurityTail_rpow frameLaw (samplePurity m) majoranaScale
      m hm hu hr hr' hη] with n hn
    exact hn (Pair.vacuumState n)

end SYK
