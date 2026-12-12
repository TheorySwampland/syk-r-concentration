module

public import SYK.SphereSharp
public import SYK.SphereCoefficient
public import SYK.Purity
public import SYK.MomentUniform

/-!
# The arbitrary-state one-mode upper rate

For a density matrix of either parity, or a mixture with off-diagonal parity
terms, the parity-averaged one-mode purity is one plus the square of a single
coefficient. The sharp cap estimate therefore suffices without a tilt.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory Filter Matrix Real
open scoped ComplexOrder RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

variable {n : ℕ}

/-- For any nonempty *proper* support, exposing one column gives this finite
cap estimate. At higher degrees this need not give the optimal rate. -/
theorem frameCoeff_gamma_sq_tail {ι : Type*} [LinearOrder ι] [Fintype ι]
    (ρ : Matrix (Spin n) (Spin n) ℂ) (hρ : ρ.PosSemidef) (htr : ρ.trace = 1)
    (X : ι → V n) (hX : Orthonormal ℝ X) {s : Finset ι}
    (hs : s ≠ ∅) (hd : s.card < 2*n) {q : ℝ} (hq : 0 ≤ q) (h₁ : q < 1) :
    (orthogonalHaar (V n)).real {R | q < frameCoeff ρ (fun i ↦ gamma (R (X i))) s ^ 2} ≤
      (1-q)^((2*(n : ℝ) - s.card)/2) := by
  let G := fun a : ι → V n ↦ frameCoeff ρ (fun i ↦ gamma (a i)) s
  have hG : Measurable G := measurable_frameCoeff_gamma ρ s
  obtain ⟨i, t, hit⟩ : ∃ i t, s.sort (· ≤ ·) = i :: t := by
    cases hl : s.sort (· ≤ ·) with
    | nil =>
      have hlen : s.card = 0 := by rw [← s.length_sort (· ≤ ·), hl, List.length_nil]
      exact (hs (Finset.card_eq_zero.mp hlen)).elim
    | cons i t => exact ⟨i, t, rfl⟩
  have hi : i ∈ s := (Finset.mem_sort (· ≤ ·)).mp (by rw [hit]; simp)
  have hnorm (a : ι → V n) (ha : ∀ i, ‖a i‖ = 1)
      (_ho : Orthonormal ℝ (fun j : s ↦ a j)) : |G a| ≤ 1 :=
    frameCoeff_abs_le_one ρ (fun i ↦ gamma (a i)) hρ htr (fun _ ↦ gamma_hermitian _)
      (fun i ↦ gamma_sq_one (ha i)) s
  have hdim : Module.finrank ℝ (V n) = 2 * n :=
    (finrank_euclideanSpace (𝕜 := ℝ) (ι := Fin (2*n))).trans (Fintype.card_fin _)
  have ht := frame_sq_tail_of_component (haar_rightFrame (V n)) haar_measurable_apply hX hi
    (by rw [hdim]; exact hd) hG (fun _ _ h ↦ frameCoeff_gamma_congr ρ s h)
    (frameCoeff_gamma_update ρ hit) hnorm hq h₁
  rw [hdim, Nat.cast_mul, Nat.cast_ofNat] at ht
  exact ht

/-- The complete one-mode expansion, including the identity coefficient. -/
theorem samplePurity_one_eq (h : 1 ≤ n) (ρ : Density n) (R : Frame n) :
    samplePurity 1 n ρ R = 1 + frameCoeff ρ.val (rotatedPrefix h R) {0, 1} ^ 2 := by
  rw [samplePurity_of_le h]
  let β : Fin 2 → Matrix (Spin n) (Spin n) ℂ := rotatedPrefix h R
  change (∑ s : Finset (Fin 2), frameCoeff ρ.val β s ^ 2) =
    1 + frameCoeff ρ.val β {0,1} ^ 2
  have hu : (Finset.univ : Finset (Finset (Fin 2))) = {∅, {0}, {1}, {0,1}} := by decide
  have h₀ : frameCoeff ρ.val β {0} = 0 := frameCoeff_of_not_even ρ.val β (s := {0}) (by decide)
  have h₁ : frameCoeff ρ.val β {1} = 0 := frameCoeff_of_not_even ρ.val β (s := {1}) (by decide)
  have hz : (∅ : Finset (Fin 2)) ∉ ({ {0}, {1}, {0,1} } : Finset (Finset (Fin 2))) := by decide
  have hi : ({0} : Finset (Fin 2)) ∉ ({ {1}, {0,1} } : Finset (Finset (Fin 2))) := by decide
  have hj : ({1} : Finset (Fin 2)) ∉ ({ {0,1} } : Finset (Finset (Fin 2))) := by decide
  rw [hu, Finset.sum_insert hz, Finset.sum_insert hi, Finset.sum_insert hj, Finset.sum_singleton,
    frameCoeff_empty, ρ.property.2, Complex.one_re, h₀, h₁]
  ring

/-- Finite-size sharp-exponent estimate. The disorder is not a Haar state.
The only averaging in this statement is the rotation of the subsystem. -/
theorem one_purity_finite {n : ℕ} (hn : 2 ≤ n) (ρ : Density n)
    {t : ℝ} (ht : 1 ≤ t) (ht' : t < 2) :
    (frameLaw n).real {R | t < samplePurity 1 n ρ R} ≤ (2-t)^(n-1) := by
  have h : 1 ≤ n := by omega
  let X := fun i : Fin 2 ↦ (EuclideanSpace.single
    (i.castLE (Nat.mul_le_mul_left 2 h)) 1 : V n)
  have hX : Orthonormal ℝ X :=
    EuclideanSpace.orthonormal_single.comp
      (fun i : Fin 2 ↦ i.castLE (Nat.mul_le_mul_left 2 h))
      (fun _ _ e ↦ Fin.castLE_inj.mp e)
  let s : Finset (Fin 2) := {0,1}
  have hs : s.card = 2 := by unfold s; decide
  have hu := frameCoeff_gamma_sq_tail ρ.val ρ.property.1 ρ.property.2 X hX
    (s := s) (by unfold s; decide) (by omega) (sub_nonneg.mpr ht) (by linarith)
  have he : (2*(n : ℝ) - (s.card : ℝ))/2 = ((n-1 : ℕ) : ℝ) := by
    rw [hs, Nat.cast_sub h, Nat.cast_one, Nat.cast_ofNat]
    ring
  rw [he, Real.rpow_natCast, show 1 - (t-1) = 2-t by ring] at hu
  refine le_trans ?_ hu
  refine measureReal_mono ?_ (measure_ne_top _ _)
  intro R hR
  change t < samplePurity 1 n ρ R at hR
  rw [samplePurity_one_eq h] at hR
  change t-1 < frameCoeff ρ.val (rotatedPrefix h R) {0,1} ^ 2
  linarith only [hR]

/-- The upper half of purity (2) for one mode, uniform over *all* input states. -/
theorem one_purity_upper :
    UniformPurityTail frameLaw (samplePurity 1) (fun n ↦ 2 * (n : ℝ)) 1 atTop := by
  intro t ht ht' η hη
  have hN : Tendsto (fun n : ℕ ↦ (n : ℝ) * (2 * η)) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_mul_const (by positivity)
  filter_upwards [eventually_ge_atTop 2, hN.eventually_ge_atTop (-log (2-t))] with n hn he
  intro ρ
  simp only [pow_one, Nat.cast_one]
  refine (one_purity_finite hn ρ ht.le ht').trans ?_
  rw [← log_le_iff_le_exp (pow_pos (sub_pos.mpr ht') _), log_pow,
    Nat.cast_sub (show 1 ≤ n by omega), Nat.cast_one]
  linarith only [he]

end SYK
