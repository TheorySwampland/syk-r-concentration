module

public import SYK.EvenSpace
public import Mathlib.Analysis.Matrix.Spectrum
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
public import Mathlib.MeasureTheory.Measure.Real
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import SYK.SimpleBand
public import Mathlib.Topology.Instances.ENNReal.Lemmas
public import Mathlib.Topology.Algebra.Order.Field
public import Mathlib.Analysis.SpecificLimits.Basic

/-!
# An empty-band certificate from the second, fourth and sixth moments

For a squared eigenvalue `x` outside the closed central band, the nonnegative
polynomial `(x - 1) * (1 - u*x)^2` supplies the moment inequality. Averaging
before choosing a probability threshold avoids any inverse spectral gap.
-/

@[expose] public section

noncomputable section
open Matrix MeasureTheory ResearchAtlas.Foundation.SYK
open scoped BigOperators

namespace SYK

/-- The normalized trace of the `k`th power on the positive-parity block. -/
def evenMoment (n k : ℕ) (J : Quartet n → ℝ) : ℝ :=
  ((evenHamiltonian n J ^ k).trace).re / Fintype.card (EvenSpin n)

variable {ι : Type*} [Fintype ι]

/-- Spectral moment with the uniform weights including multiplicities. -/
def spectralMean (x : ι → ℝ) (k : ℕ) : ℝ :=
  (∑ i, x i ^ k) / (Fintype.card ι : ℝ)

theorem spectralMean_eq_trace [DecidableEq ι] {A : Matrix ι ι ℂ} (hA : A.IsHermitian) (k : ℕ) :
    spectralMean hA.eigenvalues₀ k = (A ^ k).trace.re / (Fintype.card ι : ℝ) := by
  have ht : (A ^ k).trace.re = ∑ i : ι, hA.eigenvalues i ^ k := by
    conv_lhs =>
      rw [hA.spectral_theorem, ← map_pow, diagonal_pow, Unitary.conjStarAlgAut_apply,
        trace_mul_cycle, Unitary.coe_star_mul_self, one_mul, trace_diagonal]
    simp only [Pi.pow_apply, Function.comp_apply, Complex.re_sum, RCLike.ofReal_eq_complex_ofReal,
      ← Complex.ofReal_pow, Complex.ofReal_re]
  rw [ht, spectralMean, Fintype.card_fin]
  congr 1
  exact ((Fintype.equivOfCardEq (Fintype.card_fin _) : Fin (Fintype.card ι) ≃ ι).symm.sum_comp
    (fun i ↦ hA.eigenvalues₀ i ^ k)).symm

theorem spectralMean_six_nonneg (x : ι → ℝ) : 0 ≤ spectralMean x 6 :=
  div_nonneg (Finset.sum_nonneg fun _ _ ↦ Even.pow_nonneg (by decide : Even 6) _)
    (Nat.cast_nonneg _)

theorem empty_spectral_inequality (x : ι → ℝ) (hd : 0 < Fintype.card ι)
    (he : ∀ i, x i ∉ Set.Icc (-1 : ℝ) 1) (u : ℝ) :
    1 ≤ (1 + 2*u) * spectralMean x 2 - (2*u + u^2) * spectralMean x 4 +
      u^2 * spectralMean x 6 := by
  have hp (i : ι) : 1 ≤ (1 + 2*u) * x i ^ 2 - (2*u + u^2) * x i ^ 4 +
      u^2 * x i ^ 6 := by
    have hsq : 0 ≤ x i ^ 2 - 1 := by
      rcases lt_or_ge (x i) (-1) with h | h
      · nlinarith [sq_nonneg (x i + 1)]
      · have h' : 1 < x i := lt_of_not_ge (fun h' ↦ he i ⟨h, h'⟩)
        nlinarith [sq_nonneg (x i - 1)]
    nlinarith only [mul_nonneg hsq (sq_nonneg (1 - u * x i ^ 2))]
  have hs := Finset.sum_le_sum (s := Finset.univ) (fun i _ ↦ hp i)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one, Finset.sum_add_distrib,
    Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum] at hs
  have hD : 0 < (Fintype.card ι : ℝ) := Nat.cast_pos.mpr hd
  unfold spectralMean
  rw [← mul_div_assoc, ← mul_div_assoc, ← mul_div_assoc, ← sub_div, ← add_div]
  exact (one_le_div hD).mpr hs

/-- On the empty-band event, simultaneous control of the first two even moments
forces a large sixth moment. -/
theorem empty_forces_sixth {A B C u : ℝ} (hu : 0 < u)
    (hp : 1 ≤ (1 + 2*u) * A - (2*u + u^2) * B + u^2 * C)
    (ha : A ≤ 1 + u) (hb : 2 ≤ B) : 1 ≤ u * C := by
  apply (mul_le_mul_iff_right₀ hu).mp
  nlinarith only [hp, mul_le_mul_of_nonneg_left ha (show 0 ≤ 1 + 2*u by positivity),
    mul_le_mul_of_nonneg_left hb (show 0 ≤ 2*u + u^2 by positivity)]

/-- Mean-square deviation about a specified center, including integrability. -/
def MeanSquareBound {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (f : Ω → ℝ)
    (center bound : ℝ) : Prop :=
  Integrable (fun ω ↦ (f ω - center)^2) μ ∧ (∫ ω, (f ω - center)^2 ∂μ) ≤ bound

/-- The moment-to-probability step for an arbitrary finite measure. A center of at
least `5/2` suffices for the fourth moment. -/
theorem measureReal_empty_of_moments {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    [IsFiniteMeasure μ] (S : Set Ω) (A B C : Ω → ℝ) {a b c d u : ℝ} (hu : 0 < u)
    (hp : ∀ ω ∈ S, 1 ≤ (1 + 2*u) * A ω - (2*u + u^2) * B ω + u^2 * C ω)
    (hA : MeanSquareBound μ A 1 a) (hB : MeanSquareBound μ B d b) (hd : 5/2 ≤ d)
    (hc₀ : ∀ ω, 0 ≤ C ω) (hc₁ : Integrable C μ) (hc₂ : (∫ ω, C ω ∂μ) ≤ c) :
    μ.real S ≤ a / u^2 + 4*b + u*c := by
  let W := fun ω ↦ (A ω - 1)^2 / u^2 + 4*(B ω - d)^2 + u*C ω
  have hW : Integrable W μ :=
    ((hA.1.div_const _).add (hB.1.const_mul _)).add (hc₁.const_mul _)
  have hnn : 0 ≤ᵐ[μ] W := by
    exact ae_of_all _ fun ω ↦ add_nonneg (add_nonneg (by positivity) (by positivity))
      (mul_nonneg hu.le (hc₀ ω))
  have hsub : S ⊆ {ω | 1 ≤ W ω} := by
    intro ω hω
    change 1 ≤ (A ω - 1)^2 / u^2 + 4*(B ω - d)^2 + u*C ω
    have hc := mul_nonneg hu.le (hc₀ ω)
    have ha₀ : 0 ≤ (A ω - 1)^2 / u^2 := by positivity
    have hb₀ : 0 ≤ 4*(B ω - d)^2 := by positivity
    rcases le_or_gt (A ω) (1 + u) with ha | ha
    · rcases le_or_gt 2 (B ω) with hb | hb
      · exact (empty_forces_sixth hu (hp ω hω) ha hb).trans (le_add_of_nonneg_left
          (add_nonneg ha₀ hb₀))
      · have h₄ : 1 ≤ 4*(B ω - d)^2 := by
          nlinarith [sq_nonneg (B ω - d + 1/2)]
        exact h₄.trans ((le_add_of_nonneg_left ha₀).trans (le_add_of_nonneg_right hc))
    · have h₂ : 1 ≤ (A ω - 1)^2 / u^2 := by
        rw [one_le_div (by positivity)]
        exact pow_le_pow_left₀ hu.le (by linarith) 2
      exact h₂.trans ((le_add_of_nonneg_right hb₀).trans (le_add_of_nonneg_right hc))
  calc
    μ.real S ≤ μ.real {ω | 1 ≤ W ω} := measureReal_mono hsub
    _ ≤ ∫ ω, W ω ∂μ := by simpa using mul_meas_ge_le_integral_of_nonneg hnn hW 1
    _ ≤ a / u^2 + 4*b + u*c := by
      unfold W
      have hi : Integrable (fun ω ↦ (A ω - 1)^2 / u^2 + 4*(B ω - d)^2) μ :=
        (hA.1.div_const (u^2)).add (hB.1.const_mul 4)
      rw [integral_add hi (hc₁.const_mul u),
        integral_add (hA.1.div_const (u^2)) (hB.1.const_mul 4), integral_div,
        integral_const_mul, integral_const_mul]
      exact add_le_add (add_le_add (div_le_div_of_nonneg_right hA.2 (sq_nonneg _))
        (mul_le_mul_of_nonneg_left hB.2 (by norm_num))) (mul_le_mul_of_nonneg_left hc₂ hu.le)

end SYK

end

/-!
## Empty central band in the Atlas model

A finite upper bound and a limit theorem in terms of the original, normalized
positive-sector trace moments. The analytic moment inputs are separated below.
-/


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
