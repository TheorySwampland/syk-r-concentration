module

public import SYK.Pair
public import SYK.PairOneVacuum
public import SYK.VacuumPair

/-!
# An explicit vacuum witness for the lower purity rate

At each dimension one state is fixed in advance. The interval, guard and
prefactor can depend on the fixed purity threshold and on the desired loss
in the exponent. They are independent of both the sampled frame and the
ambient dimension.
-/

@[expose] public section
noncomputable section

open MeasureTheory Filter Real
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology

namespace SYK

namespace Pair

/-- Choose the guard once for both the length loss and the error in purity. -/
theorem tolerance {m : ℕ} (hm : 1 ≤ m) {t b a : ℝ} (ht : 1 < t)
    (htb : t < 1 + b^2) (hba : b < a) :
    ∃ δ : ℝ, 0 < δ ∧ b ≤ a * (1 - 2 * (m : ℝ) * δ) ∧
      t^m < (1 + b^2)^m - vacuumLoss m * δ := by
  have hpow : t^m < (1 + b^2)^m :=
    pow_lt_pow_left₀ htb (by linarith) (by omega)
  have hc : ContinuousAt (fun δ : ℝ ↦ a * (1 - 2 * (m : ℝ) * δ)) 0 := by fun_prop
  have hd : ContinuousAt (fun δ : ℝ ↦ (1 + b^2)^m - vacuumLoss m * δ) 0 := by fun_prop
  have h₁ : ∀ᶠ δ in 𝓝[>] (0:ℝ), b < a * (1 - 2 * (m : ℝ) * δ) :=
    (hc.tendsto.mono_left nhdsWithin_le_nhds).eventually
      (lt_mem_nhds (by simpa using hba : b < a * (1 - 2 * (m : ℝ) * 0)))
  have h₂ : ∀ᶠ δ in 𝓝[>] (0:ℝ), t^m < (1 + b^2)^m - vacuumLoss m * δ :=
    (hd.tendsto.mono_left nhdsWithin_le_nhds).eventually
      (lt_mem_nhds (by simpa using hpow : t^m < (1 + b^2)^m - vacuumLoss m * 0))
  obtain ⟨δ, ⟨hδ₁, hδ₂⟩, hδ⟩ := ((h₁.and h₂).and self_mem_nhdsWithin).exists
  exact ⟨δ, hδ, hδ₁.le, hδ₂⟩

end Pair

/-- Positive prefactor lower bound at every slightly larger purity base.
This theorem names the state, so it is stronger than mere existence at
each dimension. -/
theorem vacuum_purity_base {m : ℕ} (hm : 1 ≤ m) {t r : ℝ}
    (ht : 1 < t) (htr : t < r) (hr : r < 2) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in atTop,
      C * (2-r)^(m*n) ≤ (frameLaw n).real
        {R | t^m < samplePurity m n (Pair.vacuumState n) R} := by
  obtain ⟨b, s, hb, hbs, hs, htb, he⟩ := Pair.margin ht htr hr
  obtain ⟨a, hba, has⟩ := exists_between hbs
  have ha := hb.trans hba
  obtain ⟨δ, hδ, hsmall, hgap⟩ := Pair.tolerance hm ht htb hba
  refine ⟨((s^2-a^2)/4)^m, pow_pos (by nlinarith) _, ?_⟩
  filter_upwards [eventually_ge_atTop (2*m+3), Pair.guardCost_eventually m hδ] with n hn hc
  have h : m ≤ n := by omega
  have hx := Pair.input_orthonormal h
  have hp := Pair.pair_probability (J := vacuumDirection n) hx (Pair.input_dimension n)
    hn vacuumDirection_orthogonal hb ha has hs hδ hsmall hc
  rw [← he]
  refine hp.trans (measureReal_mono ?_)
  intro R hR
  change t^m < samplePurity m n (Pair.vacuumState n) R
  rw [Pair.vacuum_formula h]
  exact hgap.trans_le (vacuum_purity_lower (m := m) (n := n) (fun i ↦ R (Pair.input h i))
    (hx.comp_linearIsometryEquiv R) hb.le (hbs.trans hs).le hδ.le hR.1 hR.2)

/-- Logarithmic lower estimate for the Atlas positive-parity all-zero vacuum.
The event is always strict; no convention about the logarithm of a null
event is used. -/
theorem vacuum_purity_exp_lower {m : ℕ} (hm : 1 ≤ m) {t : ℝ}
    (ht : 1 < t) (ht' : t < 2) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop,
      exp (2 * (n:ℝ) * ((m:ℝ) / 2 * log (2-t) - η)) ≤
        (frameLaw n).real {R | t^m < samplePurity m n (Pair.vacuumState n) R} := by
  obtain ⟨s, hs, hs', hr⟩ := exists_purity_witness_radius m ht ht' (half_pos hη)
  have hpos := (sqrt_nonneg _).trans_lt hs
  have hres : t < 1 + s^2 := by linarith only [lt_sq_of_sqrt_lt hs]
  have hu : 1 + s^2 < 2 := by nlinarith only [hpos, hs']
  obtain ⟨C, hC, hp⟩ := vacuum_purity_base hm ht hres hu
  rw [show 2 - (1+s^2) = 1-s^2 by ring] at hp
  filter_upwards [hp, eventual_exp_le_const_pow m hC
    (show 0 < 1-s^2 by linarith) (half_pos hη)] with n h₁ h₂
  refine le_trans ?_ (h₂.trans h₁)
  rw [Real.exp_le_exp]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  linarith only [hr]

/-- Eventual existence in the notation of the uniform logarithmic-rate theorem. -/
theorem vacuum_purity_witness {m : ℕ} (hm : 1 ≤ m) {t : ℝ} (ht : 1 < t) (ht' : t < 2) :
    PurityWitnessLower frameLaw (samplePurity m) (fun n ↦ 2 * (n:ℝ)) m atTop t := by
  apply purityWitnessLower_of_base _ _ _ ht ht'
  intro a hta ha
  obtain ⟨C, hC, hp⟩ := vacuum_purity_base hm ht hta ha
  exact ⟨C, hC, hp.mono fun n hn ↦ ⟨Pair.vacuumState n, hn⟩⟩

end SYK
