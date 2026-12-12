/-
Uses the rotation method of OpenAI, openai/math 231fff3d84657fd4e36282e32c099d048bbe6b68,
lean/OAI/Analysis/AffineBernstein/SphereDivergence.lean, Apache 2.0
(license/OpenAI). Specialization to the tangential projection of a constant
vector, with arbitrary invariant sampling and C¹ test functions.
-/
module

public import SYK.TiltRotation
import Mathlib.Tactic.Ring

/-!
# The spherical Stein identity

The ambient dimension is the dimension of the remaining orthogonal
complement. No density, conditioning, or normalization constant appears.
-/

@[expose] public section

noncomputable section

open MeasureTheory Filter
open scoped RealInnerProductSpace

namespace SYK.Tilt

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E]

def tangent (v x : E) := v - ⟪v,x⟫ • x

lemma rotationGenerator_apply (u v x : E) :
    rotationGenerator u v x = ⟪u,x⟫ • v - ⟪v,x⟫ • u := by
  simp [rotationGenerator]

lemma rotationGenerator_basis {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    (u v x : E) : rotationGenerator u v x =
      ∑ j, ⟪b j, v⟫ • rotationGenerator u (b j) x := by
  conv_lhs => rw [← b.sum_repr' v]
  simp only [rotationGenerator_apply, sum_inner, real_inner_smul_left, Finset.smul_sum,
    Finset.sum_smul, ← Finset.sum_sub_distrib, smul_sub]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_comm ⟪u,x⟫, mul_smul]

lemma rotationGenerator_tangent {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    (v x : E) (hx : ‖x‖ = 1) :
    ∑ i, ⟪b i,x⟫ • rotationGenerator (b i) v x = tangent v x := by
  simp only [rotationGenerator_apply, smul_sub, Finset.sum_sub_distrib]
  have h₁ : ∑ i, ⟪b i,x⟫ • ⟪b i,x⟫ • v = v := by
    simp only [← mul_smul, ← sq, ← Finset.sum_smul, b.sum_sq_inner_right, hx, one_pow, one_smul]
  have h₂ : ∑ i, ⟪b i,x⟫ • ⟪v,x⟫ • b i = ⟪v,x⟫ • x := by
    simp_rw [smul_comm _ ⟪v,x⟫, ← Finset.smul_sum, b.sum_repr']
  rw [h₁, h₂, tangent]

lemma rotationGenerator_trace {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    (v x : E) :
    ∑ i, ⟪b i, rotationGenerator (b i) v x⟫ = (1 - Fintype.card ι : ℝ) * ⟪v,x⟫ := by
  have h (i : ι) :
      ⟪b i, rotationGenerator (b i) v x⟫ = ⟪v,b i⟫ * ⟪b i,x⟫ - ⟪v,x⟫ := by
    rw [rotationGenerator_apply, inner_sub_right, real_inner_smul_right,
      real_inner_smul_right, real_inner_self_eq_norm_sq,
      b.orthonormal.norm_eq_one, one_pow, mul_one, real_inner_comm (b i) v, mul_comm]
  simp_rw [h, Finset.sum_sub_distrib, b.sum_inner_mul_inner, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul]
  ring

private lemma rotation_product_deriv {f : E → ℝ} {x : E} (hf : DifferentiableAt ℝ f x)
    (e d : E) : fderiv ℝ (fun y => ⟪e,y⟫ * f y) x d =
    ⟪e,d⟫ * f x + ⟪e,x⟫ * fderiv ℝ f x d := by
  have hd := (((InnerProductSpace.toDual ℝ E e).hasFDerivAt (x := x)).mul hf.hasFDerivAt).fderiv
  simp only [Pi.mul_def, InnerProductSpace.toDual_apply_apply] at hd
  rw [hd]
  simp only [add_apply, smul_apply, InnerProductSpace.toDual_apply_apply, smul_eq_mul]
  ring

lemma rotation_product_trace {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    (v x : E) (hx : ‖x‖ = 1) {f : E → ℝ} (hf : DifferentiableAt ℝ f x) :
    (∑ i, fderiv ℝ (fun y => ⟪b i,y⟫ * f y) x (rotationGenerator (b i) v x)) =
      fderiv ℝ f x (tangent v x) - (Fintype.card ι - 1 : ℝ) * ⟪v,x⟫ * f x := by
  simp_rw [rotation_product_deriv hf, Finset.sum_add_distrib]
  rw [← Finset.sum_mul, rotationGenerator_trace b, ← rotationGenerator_tangent b v x hx, map_sum]
  simp_rw [map_smul, smul_eq_mul]
  ring

variable {Ω : Type*} [MeasurableSpace Ω] [MeasurableSpace E] [BorelSpace E]
    {μ : Measure Ω} [IsFiniteMeasure μ] {U : Ω → E}

private lemma integral_rotation_basis (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    {f : E → ℝ} (hf : ContDiff ℝ 1 f) (i j : ι) :
    (∫ ω, fderiv ℝ f (U ω) (rotationGenerator (b i) (b j) (U ω)) ∂μ) = 0 := by
  by_cases hij : i = j
  · subst j
    simp [rotationGenerator]
  · exact integral_rotation_deriv hU hu hr (by simp) (by simp) (b.inner_eq_zero hij) hf

private lemma integral_rotation_column (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E)
    {f : E → ℝ} (hf : ContDiff ℝ 1 f) (i : ι) (v : E) :
    (∫ ω, fderiv ℝ f (U ω) (rotationGenerator (b i) v (U ω)) ∂μ) = 0 := by
  have hi (j : ι) : Integrable (fun ω =>
      ⟪b j,v⟫ * fderiv ℝ f (U ω) (rotationGenerator (b i) (b j) (U ω))) μ :=
    (integrable_sphere (μ := μ) hU hu
      ((hf.continuous_fderiv one_ne_zero).clm_apply
        (rotationGenerator (b i) (b j)).continuous)).const_mul _
  simp_rw [rotationGenerator_basis b (b i) v, map_sum, map_smul, smul_eq_mul]
  rw [integral_finsetSum _ (fun j _ => hi j)]
  simp only [integral_const_mul, integral_rotation_basis hU hu hr b hf,
    mul_zero, Finset.sum_const_zero]

/-- For an invariant unit sphere sample, the divergence of the tangential
projection of a fixed vector is `-(dim E - 1) * ⟪v,x⟫`. The zero-integral
form is convenient when the test function contains a tilt. -/
theorem sphere_stein (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) (v : E) {f : E → ℝ} (hf : ContDiff ℝ 1 f) :
    (∫ ω, fderiv ℝ f (U ω) (tangent v (U ω)) -
      ((Module.finrank ℝ E : ℝ) - 1) * ⟪v,U ω⟫ * f (U ω) ∂μ) = 0 := by
  let b := stdOrthonormalBasis ℝ E
  let F : Fin (Module.finrank ℝ E) → E → ℝ := fun i y => ⟪b i,y⟫ * f y
  have hF (i) : ContDiff ℝ 1 (F i) := (contDiff_const.inner ℝ contDiff_id).mul hf
  have hi (i) : Integrable (fun ω => fderiv ℝ (F i) (U ω)
      (rotationGenerator (b i) v (U ω))) μ :=
    integrable_sphere (μ := μ) hU hu (((hF i).continuous_fderiv one_ne_zero).clm_apply
      (rotationGenerator (b i) v).continuous)
  calc
    _ = ∫ ω, ∑ i, fderiv ℝ (F i) (U ω) (rotationGenerator (b i) v (U ω)) ∂μ := by
      apply integral_congr_ae
      refine ae_of_all _ fun ω => ?_
      simpa only [F, Fintype.card_fin] using
        (rotation_product_trace b v (U ω) (hu ω) (hf.differentiable one_ne_zero _)).symm
    _ = 0 := by
      rw [integral_finsetSum _ (fun i _ => hi i)]
      exact Finset.sum_eq_zero fun i _ => integral_rotation_column hU hu hr b (hF i) i v

end SYK.Tilt
