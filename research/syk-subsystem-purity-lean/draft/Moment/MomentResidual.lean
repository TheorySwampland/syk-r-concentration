module

public import SYK.MomentCoordinates
public import SYK.MomentCovariance
public import SYK.MomentQuadraticState
public import SYK.ColumnMoment

/-!
# The two-free-input covariance and its row-sum estimate

A Hermitian contraction `A` represents the remaining fixed word, including
its phase. The matrix below is the covariance of the Hermitian bivectors
with that word. On the orthogonal complement of the fixed directions this
is the residual in angular.md (6). A finite-rank correction is needed for
the fully alternating extension on the whole space in purity.md (6).
-/

@[expose] public section

noncomputable section

open Filter MeasureTheory Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder InnerProductSpace

namespace SYK.Quadratic

variable {n : ℕ}

/-- Matrix of real covariances, indexed by ordered Majorana directions. -/
def residual (ρ A : SpinMat n) : Coeff n :=
  WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦
    Measurement.covariance ρ A (generator (axis n i) (axis n j))

lemma residual_apply (ρ A : SpinMat n) (i j : Fin (2*n)) :
    residual ρ A i j = Measurement.covariance ρ A (generator (axis n i) (axis n j)) := rfl

lemma residual_skew (ρ A : SpinMat n) (i j : Fin (2*n)) :
    residual ρ A i j = -residual ρ A j i := by
  rw [residual_apply, residual_apply, generator_swap, map_neg]

/-- The row map on an ambient real vector. -/
def applyRows (B : Coeff n) (v : V n) : V n := WithLp.toLp 2 fun i ↦ ⟪B i, v⟫_ℝ

@[simp] lemma applyRows_apply (B : Coeff n) (v : V n) (i : Fin (2*n)) :
    applyRows B v i = ⟪B i, v⟫_ℝ := rfl

lemma covariance_generator (ρ A : SpinMat n) (u v : V n) :
    Measurement.covariance ρ A (generator u v) = ⟪u, applyRows (residual ρ A) v⟫_ℝ := by
  rw [generator_expand_left, map_sum, PiLp.inner_apply]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rw [map_smul, smul_eq_mul, Real.inner_apply, applyRows_apply, generator_expand_right,
    map_sum, PiLp.inner_apply]
  refine congrArg (u i * ·) (Finset.sum_congr rfl fun j _ ↦ ?_)
  rw [map_smul, smul_eq_mul, Real.inner_apply, residual_apply, mul_comm]

lemma covariance_quadratic (ρ A : SpinMat n) (B : Coeff n) :
    Measurement.covariance ρ A (quadratic n B) = scale n * ⟪B, residual ρ A⟫_ℝ := by
  rw [quadratic_apply, map_smul, smul_eq_mul, map_sum, PiLp.inner_apply]
  refine congrArg (scale n * ·) (Finset.sum_congr rfl fun i _ ↦ ?_)
  rw [covariance_generator, inner_axis, applyRows_apply, real_inner_comm]

theorem residual_decomposition (ρ A : SpinMat n) (u v : V n) :
    Measurement.mean ρ (generator u v * A) =
      Measurement.mean ρ A * Measurement.mean ρ (generator u v) +
        ⟪u, applyRows (residual ρ A) v⟫_ℝ := by
  rw [← covariance_generator, Measurement.covariance_apply]
  ring

/-- Operator-norm control on the unprojected covariance, without any
small-variance hypothesis. -/
lemma norm_residual_apply_le (ρ : Density n) {A : SpinMat n}
    (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) (v : V n) :
    ‖applyRows (residual ρ.val A) v‖ ≤ ‖v‖ := by
  let u := applyRows (residual ρ.val A) v
  have hle : ‖u‖^2 ≤ ‖u‖*‖v‖ := by
    calc
      _ = ⟪u, applyRows (residual ρ.val A) v⟫_ℝ := (real_inner_self_eq_norm_sq u).symm
      _ = _ := (covariance_generator _ _ u v).symm
      _ ≤ ‖generator u v‖ := (le_abs_self _).trans
        (Measurement.abs_covariance_le_norm ρ.property.1 ρ.property.2
          (generator_hermitian u v) hA ha)
      _ ≤ _ := norm_generator_le u v
  change ‖u‖ ≤ ‖v‖
  rcases (norm_nonneg u).eq_or_lt with hz | hp
  · exact hz.symm.le.trans (norm_nonneg _)
  rw [sq] at hle
  exact le_of_mul_le_mul_left hle hp

lemma scale_sq_identity (hn : 0 < n) : (2*(2*(n:ℝ))) * (scale n)^2 = 1 := by
  have he := congrArg (fun x : ℝ ↦ x^2) (scale_mul_sqrt hn)
  change (scale n * √(2*(n:ℝ)))^2 = ((√2)⁻¹)^2 at he
  rw [mul_pow, sq_sqrt (by positivity), inv_pow, sq_sqrt (by norm_num)] at he
  linarith only [he]

/-- Sharp squared Frobenius factor `2N δ`, with the norm summing both
triangles. The test `A` is allowed to depend on the fixed columns. -/
theorem residual_norm_sq_le (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {A : SpinMat n} (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) :
    ‖residual ρ.val A‖^2 ≤ (2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ)) := by
  let R := residual ρ.val A
  by_cases hR : R = 0
  · change ‖R‖^2 ≤ _
    rw [hR, norm_zero, zero_pow (by norm_num : (2:ℕ) ≠ 0)]
    positivity
  let B := ‖R‖⁻¹ • R
  have hnR := norm_ne_zero_iff.mpr hR
  have hB : ‖B‖ = 1 := by
    unfold B
    rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hnR]
  have hRR : ⟪B, R⟫_ℝ = ‖R‖ := by
    unfold B
    rw [real_inner_smul_left, real_inner_self_eq_norm_sq, sq, ← mul_assoc,
      inv_mul_cancel₀ hnR, one_mul]
  have h := (Measurement.covariance_sq_le_variance ρ.property.1 ρ.property.2
    (quadratic_hermitian B) hA ha).trans (hg B hB.le)
  rw [covariance_quadratic] at h
  change (scale n * ⟪B, R⟫_ℝ)^2 ≤ _ at h
  rw [hRR, mul_pow] at h
  have h' := mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ 2*(2*(n:ℝ)))
  rw [← mul_assoc, scale_sq_identity hn, one_mul] at h'
  exact h'

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {g : Ω → V n} {κ : ℝ}

/-- Transform the available directional second moments by an arbitrary row matrix. -/
theorem applyRows_second (D : Coeff n) (h : ColumnSecondMoment μ g κ) :
    Integrable (fun ω ↦ ‖applyRows D (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖applyRows D (g ω)‖ ^ 2 ∂μ) ≤ κ * ‖D‖^2 := by
  have hi (i) := h (D i)
  simp only [EuclideanSpace.real_norm_sq_eq, applyRows_apply]
  refine ⟨integrable_finsetSum _ (fun i _ ↦ (hi i).1), ?_⟩
  rw [integral_finsetSum _ (fun i _ ↦ (hi i).1), PiLp.norm_sq_eq_of_L2 _ D, Finset.mul_sum]
  exact Finset.sum_le_sum (fun i _ ↦ (hi i).2)

/-- A finite-dimensional Markov bound valid also for singular row matrices. -/
theorem applyRows_tail [IsFiniteMeasure μ] (D : Coeff n) (h : ColumnSecondMoment μ g κ)
    {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖applyRows D (g ω)‖} ≤ κ * ‖D‖^2 / η^2 := by
  obtain ⟨hi,hu⟩ := applyRows_second D h
  let f := fun ω ↦ ‖applyRows D (g ω)‖
  have hm := mul_meas_ge_le_integral_of_nonneg (ae_of_all μ fun ω ↦ sq_nonneg (f ω)) hi (η^2)
  have hs : {ω | η < f ω} ⊆ {ω | η^2 ≤ f ω^2} :=
    fun _ hi' ↦ pow_le_pow_left₀ hη.le (le_of_lt hi') 2
  refine (measureReal_mono hs (measure_ne_top _ _)).trans ?_
  rw [le_div_iff₀ (by positivity : 0 < η^2), mul_comm]
  exact hm.trans hu

/-- Conditional second moments need only hold for deterministic scalar tests. -/
theorem residual_second (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {A : SpinMat n} (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1)
    (h : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ) :
    Integrable (fun ω ↦ ‖applyRows (residual ρ.val A) (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖applyRows (residual ρ.val A) (g ω)‖ ^ 2 ∂μ)
        ≤ κ * ((2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ))) := by
  obtain ⟨hi,hu⟩ := applyRows_second (residual ρ.val A) h
  exact ⟨hi,hu.trans (mul_le_mul_of_nonneg_left (residual_norm_sq_le hn ρ hg hA ha) hκ)⟩

theorem residual_tail [IsFiniteMeasure μ] (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {A : SpinMat n} (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1)
    (h : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ) {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖applyRows (residual ρ.val A) (g ω)‖} ≤
      κ * ((2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ))) / η^2 :=
  (applyRows_tail (residual ρ.val A) h hη).trans
    (div_le_div_of_nonneg_right
      (mul_le_mul_of_nonneg_left (residual_norm_sq_le hn ρ hg hA ha) hκ) (sq_nonneg _))

end SYK.Quadratic
