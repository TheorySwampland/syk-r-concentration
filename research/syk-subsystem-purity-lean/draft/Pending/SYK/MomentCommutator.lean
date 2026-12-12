module

public import SYK.MomentQuadratic

/-!
# Dimension-free commutator estimates except for the explicit decay scale

The double array of coefficients need not be skew. The two matrix-vector
contractions are each bounded by the Frobenius norm times the Euclidean norm.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped InnerProductSpace Matrix Matrix.Norms.L2Operator

namespace SYK.Quadratic

variable {n : ℕ}

/-- The unnormalized algebra commutator. -/
def comm (X Y : SpinMat n) : SpinMat n := X * Y - Y * X

lemma comm_smul_left {𝕜 : Type*} [Semiring 𝕜] [Module 𝕜 ℂ]
    [IsScalarTower 𝕜 ℂ ℂ] [SMulCommClass 𝕜 ℂ ℂ]
    (c : 𝕜) (X Y : SpinMat n) : comm (c • X) Y = c • comm X Y := by
  rw [comm, Matrix.smul_mul, Matrix.mul_smul, ← smul_sub, comm]

lemma comm_smul_right {𝕜 : Type*} [Semiring 𝕜] [Module 𝕜 ℂ]
    [IsScalarTower 𝕜 ℂ ℂ] [SMulCommClass 𝕜 ℂ ℂ]
    (c : 𝕜) (X Y : SpinMat n) : comm X (c • Y) = c • comm X Y := by
  rw [comm, Matrix.smul_mul, Matrix.mul_smul, ← smul_sub, comm]

lemma comm_sum_left {ι : Type*} [Fintype ι] (X : ι → SpinMat n) (Y : SpinMat n) :
    comm (∑ i, X i) Y = ∑ i, comm (X i) Y := by
  simp only [comm, Finset.mul_sum, Finset.sum_mul, Finset.sum_sub_distrib]

lemma comm_sum_right {ι : Type*} [Fintype ι] (X : SpinMat n) (Y : ι → SpinMat n) :
    comm X (∑ i, Y i) = ∑ i, comm X (Y i) := by
  simp only [comm, Finset.mul_sum, Finset.sum_mul, Finset.sum_sub_distrib]

lemma comm_sub_left (X Y Z : SpinMat n) : comm (X-Y) Z = comm X Z - comm Y Z := by
  unfold comm
  noncomm_ring

lemma comm_sub_right (X Y Z : SpinMat n) : comm X (Y-Z) = comm X Y - comm X Z := by
  unfold comm
  noncomm_ring

lemma comm_mul_norm (X Y Z : SpinMat n) :
    ‖comm X (Y*Z)‖ ≤ ‖comm X Y‖ * ‖Z‖ + ‖Y‖ * ‖comm X Z‖ := by
  have h : comm X (Y*Z) = comm X Y * Z + Y * comm X Z := by unfold comm; noncomm_ring
  rw [h]
  exact (norm_add_le _ _).trans (add_le_add (norm_mul_le _ _) (norm_mul_le _ _))

/-- The infinitesimal rotation identity before summing over the quadratic coefficients. -/
lemma comm_gamma_pair (u v w : V n) :
    comm (gamma u * gamma v) (gamma w) =
      (2 * ⟪v, w⟫_ℝ) • gamma u - (2 * ⟪u, w⟫_ℝ) • gamma v := by
  calc
    _ = gamma u * (gamma v * gamma w + gamma w * gamma v) -
        (gamma u * gamma w + gamma w * gamma u) * gamma v := by
      unfold comm
      noncomm_ring
    _ = _ := by
      rw [gamma_car, gamma_car, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, Matrix.one_mul]

lemma comm_generator_gamma (u v w : V n) :
    comm (generator u v) (gamma w) =
      Complex.I • ((2:ℝ) • (⟪v, w⟫_ℝ • gamma u - ⟪u, w⟫_ℝ • gamma v)) := by
  rw [generator, comm_smul_left, comm_smul_left, comm_sub_left,
    comm_gamma_pair, comm_gamma_pair]
  let X := (2 * ⟪v, w⟫_ℝ) • gamma u
  let Y := (2 * ⟪u, w⟫_ℝ) • gamma v
  have hh : X - Y - (Y - X) = (2:ℝ) • (X - Y) := by rw [two_smul]; abel
  rw [hh, smul_comm Complex.I (2:ℝ), smul_smul, show (1/2:ℝ) * 2 = 1 by norm_num, one_smul]
  unfold X Y
  rw [smul_sub (2:ℝ), smul_smul, smul_smul]

lemma comm_quadratic_gamma (B : Coeff n) (v : V n) :
    comm (quadratic n B) (gamma v) =
      scale n • (Complex.I • ((2:ℝ) •
        ((∑ a, ⟪B a, v⟫_ℝ • gamma (axis n a)) - ∑ a, v a • gamma (B a)))) := by
  rw [quadratic_apply, comm_smul_left, comm_sum_left]
  simp only [comm_generator_gamma, inner_axis, smul_sub, Finset.smul_sum, Finset.sum_sub_distrib]

lemma norm_rows_inner_le (B : Coeff n) (v : V n) :
    ‖∑ a, ⟪B a, v⟫_ℝ • gamma (axis n a)‖ ≤ ‖B‖ * ‖v‖ := by
  let w : V n := WithLp.toLp 2 fun a ↦ ⟪B a, v⟫_ℝ
  have he : (∑ a, ⟪B a, v⟫_ℝ • gamma (axis n a)) = gamma w := by
    rw [gamma_eq_sum_real w]
    simp only [gamma_axis, w, PiLp.toLp_apply]
  rw [he, norm_gamma, ← sq_le_sq₀ (norm_nonneg _) (by positivity), mul_pow,
    EuclideanSpace.real_norm_sq_eq w, PiLp.norm_sq_eq_of_L2 _ B, Finset.sum_mul]
  refine Finset.sum_le_sum fun a _ ↦ ?_
  change ⟪B a, v⟫_ℝ^2 ≤ ‖B a‖^2 * ‖v‖^2
  rw [← mul_pow, sq_le_sq, abs_of_nonneg (mul_nonneg (norm_nonneg _) (norm_nonneg _))]
  exact abs_real_inner_le_norm _ _

lemma norm_weighted_rows_le (B : Coeff n) (v : V n) :
    ‖∑ a, v a • gamma (B a)‖ ≤ ‖B‖ * ‖v‖ := by
  calc
    _ ≤ ∑ a, ‖v a • gamma (B a)‖ := norm_sum_le _ _
    _ = ∑ a, ‖B a‖ * ‖v a‖ := Finset.sum_congr rfl fun a _ ↦ by
      rw [norm_smul, norm_gamma, mul_comm]
    _ ≤ _ := by
      rw [← sq_le_sq₀ (by positivity) (by positivity), mul_pow,
        PiLp.norm_sq_eq_of_L2 _ B, EuclideanSpace.norm_sq_eq v]
      exact Finset.sum_mul_sq_le_sq_mul_sq _ _ _

lemma norm_comm_gamma_le {B : Coeff n} (hB : ‖B‖ ≤ 1) (v : V n) :
    ‖comm (quadratic n B) (gamma v)‖ ≤ 4 * scale n * ‖v‖ := by
  have hs := scale_nonneg n
  have h : ‖(∑ a, ⟪B a, v⟫_ℝ • gamma (axis n a)) - ∑ a, v a • gamma (B a)‖ ≤ 2*‖v‖ := by
    refine (norm_sub_le _ _).trans ((add_le_add (norm_rows_inner_le B v)
      (norm_weighted_rows_le B v)).trans ?_)
    linarith only [mul_le_mul_of_nonneg_right hB (norm_nonneg v)]
  rw [comm_quadratic_gamma, norm_smul, norm_smul, norm_smul, Complex.norm_I,
    one_mul, Real.norm_of_nonneg hs, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
  linarith only [mul_le_mul_of_nonneg_left h hs]

lemma norm_comm_pair_le {B : Coeff n} (hB : ‖B‖ ≤ 1) (v w : V n) :
    ‖comm (quadratic n B) (gamma v * gamma w)‖ ≤ 8 * scale n * ‖v‖ * ‖w‖ := by
  refine (comm_mul_norm _ _ _).trans ?_
  rw [norm_gamma, norm_gamma]
  linarith only [mul_le_mul_of_nonneg_right (norm_comm_gamma_le hB v) (norm_nonneg w),
    mul_le_mul_of_nonneg_left (norm_comm_gamma_le hB w) (norm_nonneg v)]

lemma norm_comm_generator_le {B : Coeff n} (hB : ‖B‖ ≤ 1) (v w : V n) :
    ‖comm (quadratic n B) (generator v w)‖ ≤ 8 * scale n * ‖v‖ * ‖w‖ := by
  rw [generator, comm_smul_right, comm_smul_right, comm_sub_right, norm_smul, norm_smul,
    Complex.norm_I, one_mul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
  have h := (norm_sub_le _ _).trans
    (add_le_add (norm_comm_pair_le hB v w) (norm_comm_pair_le hB w v))
  linarith only [h]

theorem norm_comm_quadratic_le (hn : 0 < n) {B C : Coeff n} (hB : ‖B‖ ≤ 1) (hC : ‖C‖ ≤ 1) :
    ‖comm (quadratic n B) (quadratic n C)‖ ≤ 8 * (2*(n:ℝ))^(-(1/2:ℝ)) := by
  have hs := scale_nonneg n
  have hroot : 1 ≤ √(2:ℝ) := by
    simpa using sqrt_le_sqrt (by norm_num : (1:ℝ) ≤ 2)
  have hcoeff : scale n * ∑ a, ‖C a‖ ≤ 1 := by
    calc
      _ ≤ scale n * (√(2 * (n:ℝ)) * ‖C‖) :=
        mul_le_mul_of_nonneg_left (row_sum_le C) hs
      _ = (√2)⁻¹ * ‖C‖ := by rw [← mul_assoc, scale_mul_sqrt hn]
      _ ≤ 1 := (mul_le_of_le_one_left (norm_nonneg C) (inv_le_one_of_one_le₀ hroot)).trans hC
  rw [quadratic_apply C, comm_smul_right, comm_sum_right, norm_smul, Real.norm_of_nonneg hs]
  calc
    _ ≤ scale n * (∑ a, 8 * scale n * ‖C a‖) := by
      refine mul_le_mul_of_nonneg_left ((norm_sum_le _ _).trans ?_) hs
      refine Finset.sum_le_sum fun a _ ↦ ?_
      simpa only [norm_axis, mul_one] using norm_comm_generator_le hB (axis n a) (C a)
    _ = 8 * scale n * (scale n * ∑ a, ‖C a‖) := by rw [← Finset.mul_sum]; ring
    _ ≤ 8 * scale n := mul_le_of_le_one_right (by positivity) hcoeff
    _ ≤ _ := mul_le_mul_of_nonneg_left (scale_le_rpow hn) (by norm_num)

/-- The number of local factors, rather than the size of the spinor space,
controls the disturbance of a Clifford word. -/
lemma norm_comm_word_le {ι : Type*} (f : ι → V n) (hf : ∀ i, ‖f i‖ = 1)
    {B : Coeff n} (hB : ‖B‖ ≤ 1) (s : List ι) :
    ‖(s.map (gamma ∘ f)).prod‖ ≤ 1 ∧
    ‖comm (quadratic n B) (s.map (gamma ∘ f)).prod‖ ≤ s.length * (4 * scale n) := by
  induction s with
  | nil => simp [comm]
  | cons a s ih =>
    rw [List.map_cons, List.prod_cons, Function.comp_apply, List.length_cons, Nat.cast_succ]
    constructor
    · refine (norm_mul_le _ _).trans ?_
      rw [norm_gamma, hf, one_mul]
      exact ih.1
    · refine (comm_mul_norm _ _ _).trans ?_
      rw [norm_gamma, hf, one_mul]
      have h₁ := norm_comm_gamma_le hB (f a)
      rw [hf, mul_one] at h₁
      have h₂ := mul_le_of_le_one_right
        (norm_nonneg (comm (quadratic n B) (gamma (f a)))) ih.1
      linarith only [h₁,h₂,ih.2]

end SYK.Quadratic
