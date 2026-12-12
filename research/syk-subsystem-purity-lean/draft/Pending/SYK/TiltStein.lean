/-
Portions from OpenAI, openai/math 231fff3d84657fd4e36282e32c099d048bbe6b68,
lean/OAI/Analysis/AffineBernstein/SphereIntegration.lean, Apache 2.0
(license/OpenAI). The two-plane rotation is retained. The differentiation
argument below uses an arbitrary orthogonally invariant sphere sample, a
global C¹ test, and the compact image bound, in the Atlas toolchain.
-/
/-
Uses the rotation method of OpenAI, openai/math 231fff3d84657fd4e36282e32c099d048bbe6b68,
lean/OAI/Analysis/AffineBernstein/SphereDivergence.lean, Apache 2.0
(license/OpenAI). Specialization to the tangential projection of a constant
vector, with arbitrary invariant sampling and C¹ test functions.
-/
module

public import Mathlib.Analysis.Calculus.ParametricIntegral
public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.MeasureTheory.Function.SpecialFunctions.Inner
import Mathlib.Tactic.Module
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Infinitesimal invariance on the sampled sphere

All differentiations take place in the ambient Euclidean vector space.
Only the pushforward of the sample law is required to be rotation invariant.
-/

@[expose] public section

noncomputable section
open MeasureTheory Metric Set Filter
open scoped RealInnerProductSpace Topology

namespace SYK.Tilt

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [FiniteDimensional ℝ E]
/- The infinitesimal generator of rotation in the oriented `u,v` plane. -/
def rotationGenerator (u v : E) : E →L[ℝ] E :=
  (InnerProductSpace.toDual ℝ E u).smulRight v -
    (InnerProductSpace.toDual ℝ E v).smulRight u

def planeProjection (u v : E) : E →L[ℝ] E :=
  (InnerProductSpace.toDual ℝ E u).smulRight u +
    (InnerProductSpace.toDual ℝ E v).smulRight v

def planeRotationMap (u v : E) (t : ℝ) : E →L[ℝ] E :=
  ContinuousLinearMap.id ℝ E + (Real.cos t - 1) • planeProjection u v +
    Real.sin t • rotationGenerator u v

theorem planeRotationMap_apply (u v x : E) (t : ℝ) :
    planeRotationMap u v t x = x +
      ((Real.cos t - 1) * inner ℝ u x - Real.sin t * inner ℝ v x) • u +
      (Real.sin t * inner ℝ u x + (Real.cos t - 1) * inner ℝ v x) • v := by
  simp only [planeRotationMap, planeProjection, rotationGenerator, add_apply, smul_apply,
    ContinuousLinearMap.id_apply, ContinuousLinearMap.smulRight_apply,
    InnerProductSpace.toDual_apply_apply, sub_apply]
  module

theorem planeRotationMap_inner {u v : E} (hu : inner ℝ u u = 1)
    (hv : inner ℝ v v = 1) (huv : inner ℝ u v = 0) (t : ℝ) (x y : E) :
    inner ℝ (planeRotationMap u v t x) (planeRotationMap u v t y) = inner ℝ x y := by
  have hvu : inner ℝ v u = 0 := by rw [real_inner_comm, huv]
  simp only [planeRotationMap_apply, inner_add_left, inner_add_right,
    real_inner_smul_left, real_inner_smul_right, hu, hv, huv, hvu,
    mul_zero, mul_one, add_zero]
  rw [real_inner_comm x u, real_inner_comm x v]
  linear_combination (inner ℝ x u * inner ℝ u y + inner ℝ x v * inner ℝ v y) *
    (Real.sin_sq_add_cos_sq t)

/- A genuine orthogonal rotation; its formula is the usual two-plane rotation,
not an assumed measure-invariant flow. -/
def planeRotation {u v : E} (hu : inner ℝ u u = 1)
    (hv : inner ℝ v v = 1) (huv : inner ℝ u v = 0) (t : ℝ) : E ≃ₗᵢ[ℝ] E :=
  LinearIsometryEquiv.ofSurjective
    ((planeRotationMap u v t).toLinearMap.isometryOfInner (planeRotationMap_inner hu hv huv t))
    (LinearMap.surjective_of_injective
      ((planeRotationMap u v t).toLinearMap.isometryOfInner
        (planeRotationMap_inner hu hv huv t)).injective)

theorem planeRotation_apply {u v : E} (hu : inner ℝ u u = 1)
    (hv : inner ℝ v v = 1) (huv : inner ℝ u v = 0) (t : ℝ) (x : E) :
    planeRotation hu hv huv t x = planeRotationMap u v t x := rfl

theorem planeRotation_zero (u v x : E) : planeRotationMap u v 0 x = x := by
  simp [planeRotationMap]

theorem planeRotation_hasDerivAt (u v x : E) (t : ℝ) :
    HasDerivAt (fun r => planeRotationMap u v r x)
      ((-Real.sin t) • planeProjection u v x + Real.cos t • rotationGenerator u v x) t := by
  have hh := ((hasDerivAt_const t x).add
    (((Real.hasDerivAt_cos t).sub_const 1).smul_const (planeProjection u v x))).add
      ((Real.hasDerivAt_sin t).smul_const (rotationGenerator u v x))
  convert! hh using 1 <;> first | rfl | simp

theorem planeRotation_continuous (u v : E) :
    Continuous (fun q : ℝ × E => planeRotationMap u v q.1 q.2) := by
  simp only [planeRotationMap, add_apply, smul_apply, ContinuousLinearMap.id_apply]
  fun_prop


variable {Ω : Type*} [MeasurableSpace Ω] [MeasurableSpace E] [BorelSpace E]
    {μ : Measure Ω} [IsFiniteMeasure μ] {U : Ω → E}

/-- Invariance under actual ambient orthogonal maps. It is imposed on the
untilted law only. -/
def Spherical (μ : Measure Ω) (U : Ω → E) : Prop :=
  ∀ R : E ≃ₗᵢ[ℝ] E, μ.map (fun ω => R (U ω)) = μ.map U

theorem integrable_sphere (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    {f : E → ℝ} (hf : Continuous f) : Integrable (fun ω => f (U ω)) μ := by
  obtain ⟨B, hB⟩ := (isCompact_sphere (0 : E) 1).exists_bound_of_continuousOn hf.continuousOn
  exact Integrable.of_bound (hf.measurable.comp hU).aestronglyMeasurable B
    (ae_of_all _ fun ω => hB (U ω) (mem_sphere_zero_iff_norm.mpr (hu ω)))

private theorem hasDerivAt_integral_sphere (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    {F D : ℝ → E → ℝ} (hF : Continuous (fun p : ℝ × E => F p.1 p.2))
    (hD : Continuous (fun p : ℝ × E => D p.1 p.2))
    (hd : ∀ t a, HasDerivAt (fun r => F r a) (D t a) t) :
    HasDerivAt (fun t => ∫ ω, F t (U ω) ∂μ) (∫ ω, D 0 (U ω) ∂μ) 0 := by
  obtain ⟨C,hC⟩ := ((isCompact_Icc (a := (-1 : ℝ)) (b := 1)).prod
    (isCompact_sphere (0 : E) 1)).exists_bound_of_continuousOn hD.continuousOn
  have hFc (t : ℝ) : Continuous (F t) := hF.comp (continuous_const.prodMk continuous_id)
  have hDc (t : ℝ) : Continuous (D t) := hD.comp (continuous_const.prodMk continuous_id)
  exact (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun t ω => F t (U ω)) (F' := fun t ω => D t (U ω)) (μ := μ) (x₀ := (0 : ℝ))
    (s := Icc (-1 : ℝ) 1) (bound := fun _ => C)
    (Icc_mem_nhds (by norm_num) (by norm_num))
    (Eventually.of_forall (fun t => ((hFc t).measurable.comp hU).aestronglyMeasurable))
    (integrable_sphere hU hu (hFc 0))
    ((hDc 0).measurable.comp hU).aestronglyMeasurable
    (Eventually.of_forall (fun ω t ht => hC (t,U ω) ⟨ht, mem_sphere_zero_iff_norm.mpr (hu ω)⟩))
    (integrable_const C) (Eventually.of_forall (fun ω t _ => hd t (U ω)))).2

/-- Differentiating a plane rotation under the original probability law. -/
theorem integral_rotation_deriv (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) {u v : E} (huu : ⟪u,u⟫ = 1)
    (hvv : ⟪v,v⟫ = 1) (huv : ⟪u,v⟫ = 0) {f : E → ℝ} (hf : ContDiff ℝ 1 f) :
    (∫ ω, fderiv ℝ f (U ω) (rotationGenerator u v (U ω)) ∂μ) = 0 := by
  let F : ℝ → E → ℝ := fun t e => f (planeRotationMap u v t e)
  let D : ℝ → E → ℝ := fun t e =>
    fderiv ℝ f (planeRotationMap u v t e)
      ((-Real.sin t) • planeProjection u v e + Real.cos t • rotationGenerator u v e)
  have hRc := planeRotation_continuous u v
  have hFc : Continuous (fun p : ℝ × E => F p.1 p.2) := hf.continuous.comp hRc
  have hDc : Continuous (fun p : ℝ × E => D p.1 p.2) := by
    apply ((hf.continuous_fderiv one_ne_zero).comp hRc).clm_apply
    exact ((Real.continuous_sin.comp continuous_fst).neg.smul
      ((planeProjection u v).continuous.comp continuous_snd)).add
      ((Real.continuous_cos.comp continuous_fst).smul
      ((rotationGenerator u v).continuous.comp continuous_snd))
  have hdiff (t : ℝ) (e : E) : HasDerivAt (fun r => F r e) (D t e) t :=
    (hf.differentiable one_ne_zero _).hasFDerivAt.comp_hasDerivAt
      t (planeRotation_hasDerivAt u v e t)
  have hdint := hasDerivAt_integral_sphere (μ := μ) hU hu (F := F) (D := D) hFc hDc hdiff
  have hconst : (fun t => ∫ ω, F t (U ω) ∂μ) = (fun _ : ℝ => ∫ ω, f (U ω) ∂μ) := by
    funext t
    let T := planeRotation huu hvv huv t
    have hmeas : Measurable (fun ω => T (U ω)) := T.continuous.measurable.comp hU
    change (∫ ω, f (T (U ω)) ∂μ) = _
    rw [← integral_map hmeas.aemeasurable hf.continuous.aestronglyMeasurable, hr T,
      integral_map hU.aemeasurable hf.continuous.aestronglyMeasurable]
  rw [hconst] at hdint
  have hz := hdint.unique (hasDerivAt_const (0 : ℝ) _)
  simpa only [D, planeRotation_zero, Real.sin_zero, neg_zero, zero_smul,
    Real.cos_zero, one_smul, zero_add] using hz

end SYK.Tilt

end

/-!
## The spherical Stein identity

The ambient dimension is the dimension of the remaining orthogonal
complement. No density, conditioning, or normalization constant appears.
-/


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
