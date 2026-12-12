/-
The Gaussian resampling identity below adapts the slice argument of
TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean,
e0c9948c9a026d0ec4127fb1b9869c43aac2c83c, Apache-2.0 (license/TauCeti).
The test function may be any differentiable function with the indicated
integrability. The application is to coordinate derivatives of trace powers.
-/
module

public import TauCeti.Probability.Distributions.Gaussian.MomentRecursion
public import Mathlib.MeasureTheory.Function.LpSpace.Basic
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity

/-! # Gaussian integration by parts and centered diagonal quadratic forms -/

@[expose] public section

noncomputable section

open MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal

namespace SYK.Gauss

abbrev law (ι : Type*) [Fintype ι] : Measure (ι → ℝ) :=
  Measure.pi fun _ ↦ gaussianReal 0 1

variable {ι : Type*} [Fintype ι]

/-- Every finite positive moment, sufficient for products of arbitrary fixed degree. -/
def Moments {K : Type*} [NormedAddCommGroup K] (f : (ι → ℝ) → K) : Prop :=
  ∀ p : ℝ≥0∞, p ≠ ∞ → MemLp f p (law ι)

namespace Moments

variable {K : Type*} [NormedAddCommGroup K] {f g : (ι → ℝ) → K}

theorem integrable (hf : Moments f) : Integrable f (law ι) :=
  memLp_one_iff_integrable.mp (hf 1 (by simp))

theorem const (a : K) : Moments (fun _ : ι → ℝ ↦ a) := fun _ _ ↦ memLp_const a

theorem add (hf : Moments f) (hg : Moments g) : Moments (fun x ↦ f x + g x) :=
  fun p hp ↦ (hf p hp).add (hg p hp)

theorem sub (hf : Moments f) (hg : Moments g) : Moments (fun x ↦ f x - g x) :=
  fun p hp ↦ (hf p hp).sub (hg p hp)

theorem sum {σ : Type*} [Fintype σ] {F : σ → (ι → ℝ) → K} (hF : ∀ i, Moments (F i)) :
    Moments (fun x ↦ ∑ i, F i x) :=
  fun p hp ↦ memLp_finsetSum _ (fun i _ ↦ hF i p hp)

theorem coord (i : ι) : Moments (fun x : ι → ℝ ↦ x i) := by
  intro p hp
  exact (ContinuousLinearMap.proj i : (ι → ℝ) →L[ℝ] ℝ).comp_memLp'
    (IsGaussian.memLp_id (law ι) p hp)

theorem re {f : (ι → ℝ) → ℂ} (hf : Moments f) : Moments (fun x ↦ (f x).re) :=
  fun p hp ↦ Complex.reCLM.comp_memLp' (hf p hp)

theorem ofReal {f : (ι → ℝ) → ℝ} (hf : Moments f) : Moments (fun x ↦ (f x : ℂ)) :=
  fun p hp ↦ Complex.ofRealCLM.comp_memLp' (hf p hp)

end Moments

theorem Moments.mul {K : Type*} [NormedCommRing K] {f g : (ι → ℝ) → K}
    (hf : Moments f) (hg : Moments g) : Moments (fun x ↦ f x * g x) := by
  intro p hp
  let F : Bool → (ι → ℝ) → K := fun i ↦ cond i f g
  have h : ∀ i ∈ (Finset.univ : Finset Bool),
      MemLp (F i) (p * (Finset.univ : Finset Bool).card) (law ι) := by
    have hfin : p * (Finset.univ : Finset Bool).card ≠ ∞ :=
      ENNReal.mul_ne_top hp (ENNReal.natCast_ne_top _)
    intro i _
    cases i
    · exact hg _ hfin
    · exact hf _ hfin
  simpa [Fintype.prod_bool, F] using
    TauCeti.memLp_fun_prod_of_memLp_mul_card (f := F) Finset.univ_nonempty h

theorem Moments.pow {K : Type*} [NormedCommRing K] {f : (ι → ℝ) → K}
    (hf : Moments f) (k : ℕ) : Moments (fun x ↦ f x ^ k) := by
  induction k with
  | zero => simpa using (Moments.const (ι := ι) (1 : K))
  | succ k ih => simpa only [pow_succ] using ih.mul hf

variable [DecidableEq ι]

/-- Differentiate with respect to a single real coupling. -/
def Partial (i : ι) (f g : (ι → ℝ) → ℝ) : Prop :=
  ∀ (x : ι → ℝ) (t : ℝ),
    HasDerivAt (fun s ↦ f (Function.update x i s)) (g (Function.update x i t)) t

theorem Partial.mul {i : ι} {f g r s : (ι → ℝ) → ℝ} (hf : Partial i f r)
    (hg : Partial i g s) :
    Partial i (fun x ↦ f x * g x) (fun x ↦ r x * g x + f x * s x) :=
  fun x t ↦ (hf x t).mul (hg x t)

theorem Partial.coord (i : ι) : Partial i (fun x ↦ x i) (fun _ ↦ 1) := by
  intro x t
  simpa only [Function.update_self] using hasDerivAt_id' t

/-- Stein's identity for the actual independent Gaussian coordinates. The
supplied derivatives and the weighted integrand must be integrable. -/
theorem integral_coord_mul {i : ι} {f g : (ι → ℝ) → ℝ} (hd : Partial i f g)
    (hf : Integrable (fun x ↦ x i * f x) (law ι)) (hg : Integrable g (law ι)) :
    (∫ x, x i * f x ∂law ι) = ∫ x, g x ∂law ι := by
  let μ : ι → Measure ℝ := fun _ ↦ gaussianReal 0 1
  have hp := TauCeti.measurePreserving_update_prod_pi μ i
  have hf' := hp.integrable_comp_of_integrable hf
  have hg' := hp.integrable_comp_of_integrable hg
  rw [← TauCeti.integral_integral_update_pi μ i hf,
    ← TauCeti.integral_integral_update_pi μ i hg]
  refine integral_congr_ae ?_
  filter_upwards [hf'.prod_right_ae, hg'.prod_right_ae] with x hxf hxg
  have hder : deriv (fun y ↦ f (Function.update x i y)) =
      fun y ↦ g (Function.update x i y) := funext fun y ↦ (hd x y).deriv
  have h1 : Integrable (fun y ↦ (y - 0) • f (Function.update x i y)) (gaussianReal 0 1) := by
    simpa only [Function.comp_apply, Function.update_self, sub_zero, smul_eq_mul] using hxf
  have h2 : Integrable (deriv fun y ↦ f (Function.update x i y)) (gaussianReal 0 1) := by
    rw [hder]
    exact hxg
  simpa only [Function.update_self, sub_zero, smul_eq_mul, hder, NNReal.coe_one, one_mul,
      μ] using
    TauCeti.Probability.integral_sub_smul_eq_smul_integral_deriv_gaussianReal 0 1
      (fun y ↦ f (Function.update x i y)) (fun y ↦ (hd x y).differentiableAt) h1 h2

theorem integral_sq_coord (i : ι) : (∫ x, x i ^ 2 ∂law ι) = 1 := by
  have hi := integral_coord_mul (Partial.coord i)
    ((Moments.coord i).mul (Moments.coord i)).integrable (integrable_const _)
  simpa only [sq, integral_const, probReal_univ, one_smul] using hi

/-- Centered, weighted sum of independent chi-square variables. -/
def diagQuad (w : ι → ℝ) (x : ι → ℝ) : ℝ := ∑ i, w i * (x i ^ 2 - 1)

omit [DecidableEq ι] in
theorem diagQuad_moments (w : ι → ℝ) : Moments (diagQuad w) :=
  Moments.sum (F := fun i x ↦ w i * (x i ^ 2 - 1))
    fun i ↦ (Moments.const _).mul (((Moments.coord i).pow 2).sub (Moments.const _))

theorem partial_diagQuad (w : ι → ℝ) (i : ι) :
    Partial i (diagQuad w) (fun x ↦ (2 * w i) * x i) := by
  intro x t
  let d : ι → ℝ := fun j ↦ if j = i then (2 * w i) * t else 0
  have hs (j : ι) : HasDerivAt (fun s ↦ w j * ((Function.update x i s) j ^ 2 - 1)) (d j) t := by
    by_cases h : j = i
    · subst j
      simp only [Function.update_self, d, ite_eq_left rfl]
      convert (((hasDerivAt_id' t).fun_pow 2).sub_const 1).const_mul (w i) using 1
      norm_num
      <;> ring
    · simp only [d, ite_eq_right h, Function.update_of_ne h]
      exact hasDerivAt_const _ _
  have hd : ∑ j, d j = (2 * w i) * t := by simp [d]
  simp only [Function.update_self, diagQuad]
  rw [← hd]
  exact HasDerivAt.fun_sum (fun j _ ↦ hs j)

theorem integral_sq_coord_sub_one_mul_diagQuad (w : ι → ℝ) (i : ι) :
    (∫ x, (x i ^ 2 - 1) * diagQuad w x ∂law ι) = 2 * w i := by
  have hQ := diagQuad_moments w
  have hxi := Moments.coord i
  have hsq := (hxi.pow 2).mul hQ
  have hs := (hxi.pow 2).integrable.const_mul (2 * w i)
  have hd : Partial i (fun x ↦ x i * diagQuad w x)
      (fun x ↦ diagQuad w x + (2 * w i) * x i ^ 2) := by
    have he : (fun x ↦ 1 * diagQuad w x + x i * (2 * w i * x i)) =
        (fun x ↦ diagQuad w x + (2 * w i) * x i ^ 2) := by
      funext x
      ring
    rw [← he]
    exact (Partial.coord i).mul (partial_diagQuad w i)
  have hi := integral_coord_mul hd (hxi.mul (hxi.mul hQ)).integrable
    (hQ.integrable.add hs)
  rw [integral_add hQ.integrable hs, integral_const_mul, integral_sq_coord, mul_one] at hi
  simp_rw [sub_mul, one_mul]
  rw [integral_sub hsq.integrable hQ.integrable]
  simp_rw [sq, mul_assoc]
  rw [hi, add_sub_cancel_left]

/-- Exact diagonal variance. In particular, `wᵢ = 1/M` gives `2/M`. -/
theorem integral_sq_diagQuad (w : ι → ℝ) :
    (∫ x, diagQuad w x ^ 2 ∂law ι) = 2 * ∑ i, w i ^ 2 := by
  have he : (fun x ↦ diagQuad w x ^ 2) =
      fun x ↦ ∑ i, w i * ((x i ^ 2 - 1) * diagQuad w x) := by
    funext x
    rw [sq]
    conv_lhs => lhs; rw [diagQuad]
    simp only [Finset.sum_mul, mul_assoc]
  rw [he, integral_finsetSum]
  · simp_rw [integral_const_mul, integral_sq_coord_sub_one_mul_diagQuad, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ ↦ by ring
  · intro i _
    exact ((((Moments.coord i).pow 2).sub (Moments.const 1)).mul
      (diagQuad_moments w)).integrable.const_mul _

end SYK.Gauss
