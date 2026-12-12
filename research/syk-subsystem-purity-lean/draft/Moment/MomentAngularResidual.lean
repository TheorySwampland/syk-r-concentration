module

public import SYK.MomentAngularPair

/-!
# The actual alternating two-slot residual of the angular form

These statements take both free slots first. Moving the two slots of a
particular word into those positions multiplies both terms by the same
permutation sign.
-/

@[expose] public section

noncomputable section

open Matrix Real MeasureTheory ResearchAtlas.Foundation.SYK
open scoped InnerProductSpace Matrix Matrix.Norms.L2Operator ComplexOrder

namespace SYK.Quadratic

variable {n k : ℕ}

/-- Matrix of two free slots of a real alternating form. -/
def formPair (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) : Coeff n :=
  WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦
    f (vecCons (axis n i) (vecCons (axis n j) v))

lemma first_slot_expand (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) (x y : V n) :
    f (vecCons x (vecCons y v)) =
      ∑ i, x i * f (vecCons (axis n i) (vecCons y v)) := by
  let L : V n →ₗ[ℝ] ℝ := {
    toFun u := f (vecCons u (vecCons y v))
    map_add' := f.map_vecCons_add _
    map_smul' := f.map_vecCons_smul _ }
  have hx : x = ∑ i, x i • axis n i := by
    simpa only [axis, EuclideanSpace.basisFun_apply, EuclideanSpace.basisFun_repr] using
      ((EuclideanSpace.basisFun (Fin (2*n)) ℝ).sum_repr x).symm
  calc
    _ = L x := rfl
    _ = L (∑ i, x i • axis n i) := congrArg L hx
    _ = _ := by
      rw [map_sum]
      exact Finset.sum_congr rfl fun i _ ↦ map_smul L _ _

lemma second_slot_expand (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) (x y : V n) :
    f (vecCons x (vecCons y v)) =
      ∑ i, y i * f (vecCons x (vecCons (axis n i) v)) := by
  rw [first_pair_swap f v x y, first_slot_expand, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rw [first_pair_swap f v (axis n i) x, mul_neg, neg_neg]

lemma inner_applyRows_formPair (f : V n [⋀^Fin (k+2)]→ₗ[ℝ] ℝ) (v : Fin k → V n) (x y : V n) :
    ⟪x, applyRows (formPair f v) y⟫_ℝ = f (vecCons x (vecCons y v)) := by
  rw [PiLp.inner_apply, first_slot_expand]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rw [Real.inner_apply, applyRows_apply, PiLp.inner_apply, second_slot_expand]
  refine congrArg (x i * ·) (Finset.sum_congr rfl fun j _ ↦ ?_)
  rw [Real.inner_apply, mul_comm] <;> rfl

lemma applyRows_sub_smul (B C : Coeff n) (a : ℝ) (y : V n) :
    applyRows (B - a • C) y = applyRows B y - a • applyRows C y := by
  apply PiLp.ext
  intro i
  simp only [applyRows_apply, PiLp.sub_apply, PiLp.smul_apply, inner_sub_left,
    real_inner_smul_left, smul_eq_mul]

/-- The matrix called `Γ` in angular.md. -/
def overallGamma (ρ : SpinMat n) : Coeff n :=
  formPair (angularForm ρ 2) (Matrix.vecEmpty : Fin 0 → V n)

lemma inner_applyRows_overallGamma (ρ : SpinMat n) (x y : V n) :
    ⟪x, applyRows (overallGamma ρ) y⟫_ℝ = angularForm ρ 2 ![x,y] :=
  inner_applyRows_formPair _ _ _ _

private lemma op_bound_of_inner (z : V n) {c : ℝ} (hc : 0 ≤ c)
    (h : ∀ x : V n, |⟪x,z⟫_ℝ| ≤ ‖x‖ * c) : ‖z‖ ≤ c := by
  have hz := h z
  rw [real_inner_self_eq_norm_sq, abs_of_nonneg (sq_nonneg _), sq] at hz
  rcases (norm_nonneg z).eq_or_lt with he|hp
  · exact he.symm.le.trans hc
  exact le_of_mul_le_mul_left hz hp

theorem norm_applyRows_overallGamma_le (ρ : Density n) (y : V n) :
    ‖applyRows (overallGamma ρ.val) y‖ ≤ ‖y‖ := by
  refine op_bound_of_inner _ (norm_nonneg _) fun x ↦ ?_
  rw [inner_applyRows_overallGamma, angular_pair_two]
  exact (Measurement.abs_mean_le_norm ρ.property.1 ρ.property.2
    (generator_hermitian x y)).trans (norm_generator_le x y)

/-- The two slots come first, so the sign in `ℓ` is positive here. -/
def angularResidual (ρ : SpinMat n) (v : Fin k → V n) : Coeff n :=
  formPair (angularForm ρ (k+2)) v - angularForm ρ k v • overallGamma ρ

theorem angularResidual_apply (ρ : SpinMat n) (v : Fin k → V n) (x y : V n) :
    ⟪x, applyRows (angularResidual ρ v) y⟫_ℝ =
      angularForm ρ (k+2) (vecCons x (vecCons y v)) -
        angularForm ρ k v * angularForm ρ 2 ![x,y] := by
  rw [angularResidual, applyRows_sub_smul, inner_sub_right, real_inner_smul_right,
    inner_applyRows_formPair, inner_applyRows_overallGamma]

lemma angularResidual_projected (ρ : SpinMat n) {v : Fin k → V n} (hv : Orthonormal ℝ v) :
    angularResidual ρ v = projectedResidual ρ (tailTest v) (frozen v) := by
  apply PiLp.ext
  intro i
  apply PiLp.ext
  intro j
  change angularForm ρ (k+2) (vecCons (axis n i) (vecCons (axis n j) v)) -
    angularForm ρ k v * angularForm ρ 2 ![axis n i, axis n j] =
    pair ρ (tailTest v) ((frozen v)ᗮ.starProjection (axis n i))
      ((frozen v)ᗮ.starProjection (axis n j)) -
      Measurement.mean ρ (tailTest v) * Measurement.mean ρ (generator (axis n i) (axis n j))
  rw [angular_pair ρ hv, tailTest_mean ρ hv, angular_pair_two]

theorem angularResidual_norm_le (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {v : Fin k → V n} (hv : Orthonormal ℝ v) :
    ‖angularResidual ρ.val v‖ ≤
      √((2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ))) + 2 * √(k:ℝ) := by
  rw [angularResidual_projected ρ.val hv]
  exact projectedResidual_frobenius hn ρ hg (tailTest_hermitian hv) (tailTest_norm hv)
    (frozen v) (frozen_finrank v)

theorem norm_applyRows_angularResidual_le (ρ : Density n)
    {v : Fin k → V n} (hv : Orthonormal ℝ v) (y : V n) :
    ‖applyRows (angularResidual ρ.val v) y‖ ≤ 2 * ‖y‖ := by
  refine op_bound_of_inner _ (by positivity) fun x ↦ ?_
  rw [angularResidual_apply]
  have hA := tailTest_hermitian hv
  have ha := tailTest_norm hv
  have h₁ : |angularForm ρ.val (k+2) (vecCons x (vecCons y v))| ≤ ‖x‖*‖y‖ := by
    rw [angular_pair ρ.val hv]
    exact (pair_bound ρ hA ha _ _).trans
      (mul_le_mul ((frozen v)ᗮ.norm_starProjection_apply_le x)
        ((frozen v)ᗮ.norm_starProjection_apply_le y) (norm_nonneg _) (norm_nonneg _))
  have h₂ : |angularForm ρ.val k v| ≤ 1 := by
    rw [← tailTest_mean ρ.val hv]
    exact (Measurement.abs_mean_le_norm ρ.property.1 ρ.property.2 hA).trans ha
  have h₃ : |angularForm ρ.val 2 ![x,y]| ≤ ‖x‖*‖y‖ := by
    rw [angular_pair_two]
    exact (Measurement.abs_mean_le_norm ρ.property.1 ρ.property.2
      (generator_hermitian x y)).trans (norm_generator_le x y)
  refine (abs_sub _ _).trans ?_
  rw [abs_mul]
  have h₄ := (mul_le_of_le_one_left (abs_nonneg _) h₂).trans h₃
  linarith only [h₁,h₄]

theorem angularResidual_tail {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsFiniteMeasure μ] {g : Ω → V n} {κ η : ℝ} (h : ColumnSecondMoment μ g κ)
    (hκ : 0 ≤ κ) (hη : 0 < η) (hn : 0 < n) (ρ : Density n) (hg : Good n ρ)
    {v : Fin k → V n} (hv : Orthonormal ℝ v) :
    μ.real {ω | η < ‖applyRows (angularResidual ρ.val v) (g ω)‖} ≤
      κ * (√((2*(2*(n:ℝ))) * (2*(n:ℝ))^(-(1/8:ℝ))) + 2 * √(k:ℝ))^2 / η^2 :=
  (applyRows_tail (angularResidual ρ.val v) h hη).trans
    (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (norm_nonneg _) (angularResidual_norm_le hn ρ hg hv) 2)
      hκ) (sq_nonneg _))

end SYK.Quadratic
