module

public import SYK.MomentCommutator
public import SYK.MomentMeasurement
public import SYK.Phase

/-!
# The two test classes in the measurement estimate

The Riesz representative lives in the real Hilbert space of row coefficients.
The phased even-word observable has the real expectation used by the purity
calculation. Odd words are replaced by zero, implementing parity averaging.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder InnerProductSpace

namespace SYK.Quadratic

variable {m n : ℕ}

/-- Riesz representative of all normalized quadratic means at once. -/
def meanVector (ρ : SpinMat n) : Coeff n :=
  (InnerProductSpace.toDual ℝ (Coeff n)).symm
    (((Measurement.mean ρ).comp (quadratic n)).toContinuousLinearMap)

lemma inner_meanVector (ρ : SpinMat n) (B : Coeff n) :
    ⟪B, meanVector ρ⟫_ℝ = Measurement.mean ρ (quadratic n B) := by
  rw [real_inner_comm, meanVector, InnerProductSpace.toDual_symm_apply] <;> rfl

lemma meanVector_sq_le (hn : 0 < n) (ρ : SpinMat n) (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    ‖meanVector ρ‖^2 ≤ 1/2 := by
  let x := meanVector ρ
  have hx : ‖x‖ ^ 2 ≤ (√2)⁻¹ * ‖x‖ := by
    calc
      _ = ⟪x, meanVector ρ⟫_ℝ := (real_inner_self_eq_norm_sq x).symm
      _ = Measurement.mean ρ (quadratic n x) := inner_meanVector _ _
      _ ≤ ‖quadratic n x‖ := (le_abs_self _).trans
        (Measurement.abs_mean_le_norm hρ htr (quadratic_hermitian _))
      _ ≤ _ := norm_quadratic_le hn x
  have h : ‖x‖ ≤ (√2)⁻¹ := by
    rcases (norm_nonneg x).eq_or_lt with hz | hpos
    · rw [← hz]
      positivity
    rw [sq] at hx
    exact le_of_mul_le_mul_right hx hpos
  refine (pow_le_pow_left₀ (norm_nonneg x) h 2).trans_eq ?_
  rw [inv_pow, sq_sqrt (by norm_num : (0:ℝ) ≤ 2), one_div]

/-- The local parity-averaged Clifford observable supported on `s`. -/
def observable (v : Fin (2*m) → V n) (s : Finset (Fin (2*m))) : SpinMat n :=
  if Even s.card then
    (Complex.I ^ (s.card/2)) • ((s.sort (· ≤ ·)).map (gamma ∘ v)).prod
  else 0

lemma mean_observable (ρ : SpinMat n) (v : Fin (2*m) → V n) (s : Finset (Fin (2*m))) :
    Measurement.mean ρ (observable v s) = frameCoeff ρ (gamma ∘ v) s := by
  unfold frameCoeff observable
  split_ifs
  · rw [Measurement.mean_apply, Matrix.mul_smul, trace_smul, smul_eq_mul]
  · rw [map_zero]

lemma observable_hermitian {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) : (observable v s).IsHermitian := by
  obtain ⟨hβ,_,ha⟩ := gamma_orthonormal hv
  unfold observable
  split_ifs
  · rw [Matrix.IsHermitian, conjTranspose_smul, word_conjTranspose_phase (gamma ∘ v)
        hβ ha _ (s.sort_nodup _), Finset.length_sort, smul_smul,
        Complex.star_def, map_pow, Complex.conj_I, ← mul_pow, neg_mul_neg, mul_one]
  · exact Matrix.isHermitian_zero

lemma observable_norm_le {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) : ‖observable v s‖ ≤ 1 := by
  unfold observable
  split_ifs
  · rw [norm_smul, norm_pow, Complex.norm_I, one_pow, one_mul]
    exact (norm_comm_word_le v hv.1 (B := 0) (by simp) _).1
  · simp

lemma norm_comm_observable_le (hn : 0 < n) {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) {B : Coeff n} (hB : ‖B‖ ≤ 1) :
    ‖comm (quadratic n B) (observable v s)‖ ≤
      8 * (m:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ)) := by
  unfold observable
  split_ifs
  · rw [comm_smul_right, norm_smul, norm_pow, Complex.norm_I, one_pow, one_mul]
    refine (norm_comm_word_le v hv.1 hB _).2.trans ?_
    rw [Finset.length_sort]
    have hcard : (s.card:ℝ) ≤ 2*(m:ℝ) := by
      exact_mod_cast (Finset.card_le_univ s).trans_eq (Fintype.card_fin _)
    have h₁ := mul_le_mul_of_nonneg_right hcard (scale_nonneg n)
    have h₂ := mul_le_mul_of_nonneg_left (scale_le_rpow hn) (Nat.cast_nonneg (α := ℝ) m)
    linarith only [h₁,h₂]
  · rw [comm, Matrix.mul_zero, Matrix.zero_mul, sub_zero, norm_zero]
    positivity

end SYK.Quadratic
