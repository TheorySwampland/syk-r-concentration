module

public import SYK.MomentResidual
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

/-!
# Cost of projecting the two free inputs

For a fixed set of columns spanning `K`, the alternating extension uses
`Kᗮ` in both slots. Projecting a contracted bilinear form costs at most
`2√(finrank K)` in Frobenius norm. The calculation keeps both triangles.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder InnerProductSpace

namespace SYK.Quadratic

variable {n : ℕ}

/-- The uncentered two-input form for a fixed test. -/
def pair (ρ A : SpinMat n) (u : V n) : V n →ₗ[ℝ] ℝ where
  toFun v := Measurement.mean ρ (generator u v * A)
  map_add' v w := by rw [generator_add, Matrix.add_mul, map_add]
  map_smul' r v := by rw [generator_smul, Matrix.smul_mul, map_smul, RingHom.id_apply]

lemma pair_apply (ρ A : SpinMat n) (u v : V n) :
    pair ρ A u v = Measurement.mean ρ (generator u v * A) := rfl

lemma pair_swap (ρ A : SpinMat n) (u v : V n) : pair ρ A u v = - pair ρ A v u := by
  rw [pair_apply, pair_apply, generator_swap, neg_mul, map_neg]

lemma pair_sub_left (ρ A : SpinMat n) (u v w : V n) :
    pair ρ A (u-v) w = pair ρ A u w - pair ρ A v w := by
  rw [pair_swap, map_sub, pair_swap ρ A w u, pair_swap ρ A w v]
  abel

lemma pair_bound (ρ : Density n) {A : SpinMat n} (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1)
    (u v : V n) : |pair ρ.val A u v| ≤ ‖u‖ * ‖v‖ := by
  refine le_trans ?_ (norm_generator_le u v)
  rw [← sq_le_sq₀ (abs_nonneg _) (norm_nonneg _), sq_abs, pair_apply]
  exact (Measurement.mean_mul_sq_le ρ.property.1 ρ.property.2 (generator_hermitian _ _)
    hA ha).trans (Measurement.mean_sq_le_norm_sq ρ.property.1 ρ.property.2
      (generator_hermitian _ _))

lemma linear_axis_sq_le (L : V n →ₗ[ℝ] ℝ) {c : ℝ} (hc : 0 ≤ c)
    (hL : ∀ v, |L v| ≤ c * ‖v‖) : ∑ i, (L (axis n i))^2 ≤ c^2 := by
  let r : V n := (InnerProductSpace.toDual ℝ (V n)).symm L.toContinuousLinearMap
  have he (x : V n) : ⟪r, x⟫_ℝ = L x := by
    unfold r
    rw [InnerProductSpace.toDual_symm_apply]
    rfl
  have hr : ‖r‖ ≤ c := by
    have h : ‖r‖^2 ≤ c * ‖r‖ := by
      rw [← real_inner_self_eq_norm_sq, he]
      exact (le_abs_self _).trans (hL r)
    rcases (norm_nonneg r).eq_or_lt with hz | hp
    · exact hz.symm.le.trans hc
    rw [sq] at h
    exact le_of_mul_le_mul_right h hp
  have hsum := (EuclideanSpace.basisFun (Fin (2*n)) ℝ).sum_sq_inner_left r
  have heq : ∑ i, (L (axis n i))^2 = ‖r‖^2 := by
    simpa only [EuclideanSpace.basisFun_apply, he, axis] using hsum
  exact heq.trans_le (pow_le_pow_left₀ (norm_nonneg r) hr 2)

lemma sum_sq_projection_axes (K : Submodule ℝ (V n)) :
    ∑ i, ‖K.starProjection (axis n i)‖^2 = (Module.finrank ℝ K : ℝ) := by
  let b := stdOrthonormalBasis ℝ K
  have hw (i : Fin (2*n)) : ‖K.starProjection (axis n i)‖^2 =
      ∑ j, ⟪(b j : V n), axis n i⟫_ℝ^2 := by
    calc
      _ = ‖K.orthogonalProjectionOnto (axis n i)‖^2 := rfl
      _ = ∑ j, ⟪b j, K.orthogonalProjectionOnto (axis n i)⟫_ℝ^2 :=
        (b.sum_sq_inner_right _).symm
      _ = _ := by
        refine Finset.sum_congr rfl fun j _ ↦ ?_
        rw [Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left]
  simp_rw [hw]
  rw [Finset.sum_comm]
  have hb (j) : ∑ i, ⟪(b j : V n), axis n i⟫_ℝ^2 = 1 := by
    have hu : ‖(b j : V n)‖ = 1 := b.orthonormal.norm_eq_one j
    have hs := (EuclideanSpace.basisFun (Fin (2*n)) ℝ).sum_sq_inner_left (b j : V n)
    simpa only [EuclideanSpace.basisFun_apply, axis, hu, one_pow] using hs
  simp_rw [hb]
  simp

/-- The matrix entries use two orthogonal projections before the bivector is
paired with the fixed test. The covariance term is deliberately unprojected. -/
def projectedResidual (ρ A : SpinMat n) (K : Submodule ℝ (V n)) : Coeff n :=
  WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦
    pair ρ A (Kᗮ.starProjection (axis n i)) (Kᗮ.starProjection (axis n j)) -
      Measurement.mean ρ A * Measurement.mean ρ (generator (axis n i) (axis n j))

theorem projectedResidual_norm_le (ρ : Density n) {A : SpinMat n}
    (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1) (K : Submodule ℝ (V n)) :
    ‖projectedResidual ρ.val A K‖ ≤ ‖residual ρ.val A‖ + 2 * √(Module.finrank ℝ K : ℝ) := by
  let P := Kᗮ.starProjection
  let J := K.starProjection
  let f := pair ρ.val A
  let b := axis n
  let S : Coeff n := WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦ f (J (b i)) (P (b j))
  let T : Coeff n := WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦ f (b i) (J (b j))
  have hs : ‖S‖ ≤ √(Module.finrank ℝ K : ℝ) := by
    rw [← sq_le_sq₀ (norm_nonneg _) (sqrt_nonneg _), sq_sqrt (by positivity),
      coeff_norm_sq, ← sum_sq_projection_axes K]
    refine Finset.sum_le_sum fun i _ ↦ ?_
    refine linear_axis_sq_le ((f (J (b i))).comp P.toLinearMap) (norm_nonneg _) ?_
    intro v
    refine (pair_bound ρ hA ha (J (b i)) (P v)).trans ?_
    exact mul_le_mul_of_nonneg_left (Kᗮ.norm_starProjection_apply_le _) (norm_nonneg _)
  have ht : ‖T‖ ≤ √(Module.finrank ℝ K : ℝ) := by
    rw [← sq_le_sq₀ (norm_nonneg _) (sqrt_nonneg _), sq_sqrt (by positivity),
      coeff_norm_sq, ← sum_sq_projection_axes K, Finset.sum_comm]
    refine Finset.sum_le_sum fun j _ ↦ ?_
    have hl := linear_axis_sq_le (f (J (b j))) (norm_nonneg _)
      (pair_bound ρ hA ha (J (b j)))
    refine le_trans (le_of_eq ?_) hl
    refine Finset.sum_congr rfl fun i _ ↦ ?_
    change (pair ρ.val A (b i) (J (b j)))^2 = (pair ρ.val A (J (b j)) (b i))^2
    rw [pair_swap, neg_sq]
  have hp (v : V n) : P v = v - J v := by
    have hh : J v + P v = v := K.starProjection_add_starProjection_orthogonal v
    exact eq_sub_of_add_eq (by rw [add_comm]; exact hh)
  have hdecomp : projectedResidual ρ.val A K = residual ρ.val A - (S + T) := by
    apply PiLp.ext
    intro i
    apply PiLp.ext
    intro j
    change pair ρ.val A (P (b i)) (P (b j)) - Measurement.mean ρ.val A *
      Measurement.mean ρ.val (generator (b i) (b j)) = residual ρ.val A i j -
        (pair ρ.val A (J (b i)) (P (b j)) + pair ρ.val A (b i) (J (b j)))
    rw [hp (b i), pair_sub_left, hp (b j), map_sub, map_sub, residual_apply,
      Measurement.covariance_apply]
    simp only [pair_apply,b]
    ring
  rw [hdecomp]
  refine (norm_sub_le _ _).trans (add_le_add_right ((norm_add_le _ _).trans ?_) _)
  linarith only [hs,ht]

/-- The manuscript's `√(2 N δ_N) + 2 √d` estimate. -/
theorem projectedResidual_frobenius (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {A : SpinMat n} (hA : A.IsHermitian) (ha : ‖A‖ ≤ 1)
    (K : Submodule ℝ (V n)) {d : ℕ} (hd : Module.finrank ℝ K ≤ d) :
    ‖projectedResidual ρ.val A K‖ ≤
      √((2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ))) + 2 * √(d:ℝ) := by
  refine (projectedResidual_norm_le ρ hA ha K).trans (add_le_add ?_ ?_)
  · simpa only [Real.sqrt_sq (norm_nonneg _)] using
      sqrt_le_sqrt (residual_norm_sq_le hn ρ hg hA ha)
  · exact mul_le_mul_of_nonneg_left (sqrt_le_sqrt (Nat.cast_le.mpr hd)) zero_le_two

end SYK.Quadratic
