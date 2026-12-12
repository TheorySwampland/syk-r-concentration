module

public import SYK.RotationGrade

/-!
# Orthogonal action on the increasing quartets

The component in row `a` and column `b` is the Clifford coefficient of the
rotated product `b` at the increasing word `a`. Thus every entry is defined by
a polynomial in the entries of the real transformation without choosing a lift.
The full normalized trace recovers the real Euclidean pairing of couplings.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix Classical

namespace SYK

variable {n : ℕ} {R : V n ≃ₗᵢ[ℝ] V n} {U : SpinMat n}

/-- Rotate each of the four columns, keeping their increasing order. -/
def rotatedQuartet (R : V n ≃ₗᵢ[ℝ] V n) (b : Quartet n) : SpinMat n :=
  let β := fun i => gamma (rotatedBasis R i)
  β (b.val 0) * β (b.val 1) * β (b.val 2) * β (b.val 3)

theorem IsPinLift.quartet_intertwine (h : IsPinLift R U) (b : Quartet n) :
    U * quartetProduct b = rotatedQuartet R b * U := by
  have step {A B : SpinMat n} (hab : U * A = B * U) (i : Fin (2 * n)) :
      U * (A * majorana n i) = B * gamma (rotatedBasis R i) * U := by
    rw [← mul_assoc U, hab, mul_assoc, h.majorana_intertwine, mul_assoc]
  exact step (step (step (h.majorana_intertwine (b.val 0)) (b.val 1)) (b.val 2)) (b.val 3)

theorem IsPinLift.quartet_conjugate (h : IsPinLift R U) (b : Quartet n) :
    U * quartetProduct b * Uᴴ = rotatedQuartet R b := by
  have hU : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem h.unitary
  rw [h.quartet_intertwine, mul_assoc, hU, mul_one]

theorem rotatedQuartet_hermitian (R : V n ≃ₗᵢ[ℝ] V n) (b : Quartet n) :
    (rotatedQuartet R b).IsHermitian := by
  obtain ⟨U, h⟩ := exists_pin_lift R
  rw [← h.quartet_conjugate, Matrix.IsHermitian, Matrix.conjTranspose_mul,
    Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    (quartetProduct_hermitian b).eq, mul_assoc]

/-- The fourth exterior action in the Clifford realization. -/
def quarticEntry (R : V n ≃ₗᵢ[ℝ] V n) (a b : Quartet n) : ℝ :=
  (quartetProduct a * rotatedQuartet R b).trace.re / (2 : ℝ)^n

theorem quarticEntry_cast (R : V n ≃ₗᵢ[ℝ] V n) (a b : Quartet n) :
    (quarticEntry R a b : ℂ) =
      (quartetProduct a * rotatedQuartet R b).trace / (2 : ℂ)^n := by
  rw [quarticEntry, Complex.ofReal_div, Complex.ofReal_pow, Complex.ofReal_ofNat]
  refine congrArg (· / (2 : ℂ)^n) (Complex.conj_eq_iff_re.mp ?_)
  rw [← Complex.star_def, ← Matrix.trace_conjTranspose, Matrix.conjTranspose_mul,
    (quartetProduct_hermitian a).eq, (rotatedQuartet_hermitian R b).eq, Matrix.trace_mul_comm]

theorem rotatedQuartet_expansion (R : V n ≃ₗᵢ[ℝ] V n) (b : Quartet n) :
    rotatedQuartet R b = ∑ a, (quarticEntry R a b : ℂ) • quartetProduct a := by
  have hd : (2 : ℂ) ^ n ≠ 0 := pow_ne_zero _ two_ne_zero
  apply smul_right_injective (SpinMat n) hd
  dsimp only
  obtain ⟨U, h⟩ := exists_pin_lift R
  have he := h.quartet_expansion b
  rw [h.quartet_conjugate] at he
  rw [he, Finset.smul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [smul_smul, quarticEntry_cast, mul_div_cancel₀ _ hd]

/-- Action on the same real functions on increasing quartets as in Atlas. -/
def couplingRotation (R : V n ≃ₗᵢ[ℝ] V n) (J : Quartet n → ℝ) (a : Quartet n) : ℝ :=
  ∑ b, J b * quarticEntry R a b

/-- The unnormalized quartic pencil in the Jordan–Wigner basis. -/
def quartetSum (J : Quartet n → ℝ) : SpinMat n :=
  ∑ a, (J a : ℂ) • quartetProduct a

theorem quartetSum_rotate (R : V n ≃ₗᵢ[ℝ] V n) (J : Quartet n → ℝ) :
    quartetSum (couplingRotation R J) = ∑ b, (J b : ℂ) • rotatedQuartet R b := by
  simp only [quartetSum, couplingRotation, Complex.ofReal_sum, Complex.ofReal_mul,
    Finset.sum_smul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [rotatedQuartet_expansion, Finset.smul_sum]
  exact Finset.sum_congr rfl fun a _ => (smul_smul _ _ _).symm

theorem IsPinLift.quartetSum_conjugate (h : IsPinLift R U) (J : Quartet n → ℝ) :
    quartetSum (couplingRotation R J) = U * quartetSum J * Uᴴ := by
  rw [quartetSum_rotate, quartetSum, Matrix.mul_sum, Matrix.sum_mul]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Matrix.mul_smul, Matrix.smul_mul, h.quartet_conjugate]

/-- The sign and variance normalization are exactly those of Atlas. -/
theorem IsPinLift.hamiltonian_conjugate (h : IsPinLift R U) (J : Quartet n → ℝ) :
    hamiltonian n (couplingRotation R J) = U * hamiltonian n J * Uᴴ := by
  let c : ℝ := -(Real.sqrt ((2 * n).choose 4 : ℝ))⁻¹
  change c • quartetSum (couplingRotation R J) = U * (c • quartetSum J) * Uᴴ
  rw [h.quartetSum_conjugate, Matrix.mul_smul, Matrix.smul_mul]

theorem trace_quartetSum_mul (J K : Quartet n → ℝ) :
    (quartetSum J * quartetSum K).trace =
      (2 : ℂ)^n * ((∑ i, J i * K i : ℝ) : ℂ) := by
  rw [quartetSum, quartetSum, Matrix.sum_mul, Matrix.trace_sum, Complex.ofReal_sum,
    Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Matrix.smul_mul, Matrix.trace_smul, smul_eq_mul, Matrix.mul_sum, Matrix.trace_sum]
  simp only [Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul, quartetProduct_orthogonal,
    mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true, Complex.ofReal_mul]
  ac_rfl

/-- The spinor trace certifies orthogonality on real coupling coordinates. -/
theorem couplingRotation_dot (R : V n ≃ₗᵢ[ℝ] V n) (J K : Quartet n → ℝ) :
    (∑ a, couplingRotation R J a * couplingRotation R K a) = ∑ a, J a * K a := by
  obtain ⟨U, h⟩ := exists_pin_lift R
  have hU : Uᴴ * U = 1 := Unitary.star_mul_self_of_mem h.unitary
  have hmul (A B : SpinMat n) :
      (U * A * Uᴴ) * (U * B * Uᴴ) = U * (A * B) * Uᴴ := by
    simp only [mul_assoc]
    rw [← mul_assoc Uᴴ U, hU, one_mul]
  apply Complex.ofReal_injective
  apply mul_left_cancel₀ (pow_ne_zero n (two_ne_zero : (2 : ℂ) ≠ 0))
  rw [← trace_quartetSum_mul, ← trace_quartetSum_mul, h.quartetSum_conjugate,
    h.quartetSum_conjugate, hmul, Matrix.trace_mul_cycle, hU, one_mul]

theorem quartetSum_injective (n : ℕ) : Function.Injective (quartetSum (n := n)) := by
  intro J K h
  funext a
  have ht := congrArg (fun M : SpinMat n => (quartetProduct a * M).trace) h
  simp only [quartetSum, Matrix.mul_sum, Matrix.mul_smul, Matrix.trace_sum,
    Matrix.trace_smul, smul_eq_mul, quartetProduct_orthogonal, mul_ite, mul_zero,
    Finset.sum_ite_eq, Finset.mem_univ, ite_true] at ht
  exact Complex.ofReal_injective (mul_right_cancel₀ (pow_ne_zero n two_ne_zero) ht)

/-- Composition on coefficients is independent of all choices of spin lifts. -/
theorem couplingRotation_mul (R S : V n ≃ₗᵢ[ℝ] V n) (J : Quartet n → ℝ) :
    couplingRotation (R * S) J = couplingRotation R (couplingRotation S J) := by
  obtain ⟨U, h⟩ := exists_pin_lift R
  obtain ⟨W, k⟩ := exists_pin_lift S
  apply quartetSum_injective
  rw [(h.mul k).quartetSum_conjugate, h.quartetSum_conjugate, k.quartetSum_conjugate,
    Matrix.conjTranspose_mul]
  simp only [mul_assoc]

@[simp] theorem couplingRotation_one (J : Quartet n → ℝ) :
    couplingRotation 1 J = J := by
  apply quartetSum_injective
  rw [(IsPinLift.one n).quartetSum_conjugate, Matrix.conjTranspose_one, one_mul, mul_one]

end SYK
