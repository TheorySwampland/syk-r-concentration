module

public import Mathlib.Analysis.Calculus.ParametricIntegral
public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.MeasureTheory.Function.SpecialFunctions.Inner
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith

/-!
# Moments of one spherical coordinate

We use only invariance of the even moments under equal-norm changes of test
vector, so that the same argument applies directly on the group producing
the frame. Two derivatives of the radial moment polynomial, followed by
a trace over an orthonormal basis, give the exact recurrence.
-/

@[expose] public section

noncomputable section
open MeasureTheory Filter
open scoped Topology RealInnerProductSpace

namespace SYK

variable {Ω E : Type*} [MeasurableSpace Ω] [NormedAddCommGroup E]
  [InnerProductSpace ℝ E] [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  (μ : Measure Ω) [IsProbabilityMeasure μ] (U : Ω → E)

/-- The only form of rotation invariance needed in the sphere estimates. -/
def RadialEvenMoment : Prop :=
  ∀ v w : E, ‖v‖ = ‖w‖ → ∀ k : ℕ,
    (∫ ω, ⟪v, U ω⟫ ^ (2 * k) ∂μ) = ∫ ω, ⟪w, U ω⟫ ^ (2 * k) ∂μ

variable (hU : Measurable U) (hunit : ∀ ω, ‖U ω‖ = 1)
  (hinv : RadialEvenMoment μ U)

section
include hunit hU

private lemma sphere_moment_deriv (v w : E) (n : ℕ) (z : Ω → ℝ)
    (hz : Measurable z) (hz1 : ∀ ω, |z ω| ≤ 1) :
    HasDerivAt (fun t : ℝ ↦ ∫ ω, ⟪v + t • w, U ω⟫ ^ (n + 1) * z ω ∂μ)
      (((n : ℝ) + 1) * ∫ ω, ⟪v, U ω⟫ ^ n * (⟪w, U ω⟫ * z ω) ∂μ) 0 := by
  let F : ℝ → Ω → ℝ := fun t ω ↦ ⟪v + t • w, U ω⟫ ^ (n + 1) * z ω
  let F' : ℝ → Ω → ℝ := fun t ω ↦
    ((n : ℝ) + 1) * ⟪v + t • w, U ω⟫ ^ n * ⟪w, U ω⟫ * z ω
  have hu (p : E) (ω : Ω) : |⟪p, U ω⟫| ≤ ‖p‖ := by
    simpa [hunit] using abs_real_inner_le_norm p (U ω)
  have hF : Integrable (F 0) μ := by
    refine Integrable.of_bound (by unfold F; fun_prop) (‖v‖ ^ (n+1) * 1) ?_
    refine ae_of_all μ fun ω ↦ ?_
    simp only [F, zero_smul, add_zero, Real.norm_eq_abs, abs_mul, abs_pow]
    exact mul_le_mul (pow_le_pow_left₀ (abs_nonneg _) (hu v ω) _) (hz1 ω)
      (abs_nonneg _) (by positivity)
  let C := ((n : ℝ) + 1) * (‖v‖ + ‖w‖) ^ n * ‖w‖ * 1
  have hbound : ∀ᵐ ω ∂μ, ∀ t ∈ Metric.ball (0 : ℝ) 1, ‖F' t ω‖ ≤ C := by
    refine ae_of_all μ fun ω t ht ↦ ?_
    have ht' : |t| ≤ 1 := by
      simpa only [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] using
        (Metric.mem_ball.mp ht).le
    have htw : |⟪v + t • w, U ω⟫| ≤ ‖v‖ + ‖w‖ := by
      refine (hu _ ω).trans ((norm_add_le _ _).trans (add_le_add le_rfl ?_))
      rw [norm_smul, Real.norm_eq_abs]
      exact (mul_le_mul_of_nonneg_right ht' (norm_nonneg w)).trans_eq (one_mul _)
    simp only [F', C, Real.norm_eq_abs, abs_mul, abs_pow, abs_of_nonneg
      (show 0 ≤ (n : ℝ) + 1 by positivity)]
    exact mul_le_mul
      (mul_le_mul (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) htw n)
        (by positivity)) (hu w ω) (abs_nonneg _) (by positivity))
      (hz1 ω) (abs_nonneg _) (by positivity)
  have hd : ∀ᵐ ω ∂μ, ∀ t ∈ Metric.ball (0 : ℝ) 1,
      HasDerivAt (fun r ↦ F r ω) (F' t ω) t := by
    refine ae_of_all μ fun ω t _ ↦ ?_
    have hline : HasDerivAt (fun r : ℝ ↦ v + r • w) w t := by
      simpa only [one_smul] using ((hasDerivAt_id' t).smul_const w).const_add v
    have h := ((hline.inner ℝ (hasDerivAt_const t (U ω))).fun_pow (n+1)).mul_const (z ω)
    simpa only [F, F', inner_zero_right, zero_add, Nat.add_sub_cancel, Nat.cast_add,
      Nat.cast_one] using h
  have h := (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := F) (F' := F') (Metric.ball_mem_nhds _ zero_lt_one)
    (Eventually.of_forall fun _ ↦ by unfold F; fun_prop) hF
    (by unfold F'; fun_prop) hbound (integrable_const C) hd).2
  simpa only [F', F, zero_smul, add_zero, mul_assoc, integral_const_mul] using h

end

section
include hinv

omit [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] [IsProbabilityMeasure μ] in
lemma sphere_moment_rescale {u : E} (hu : ‖u‖ = 1) (v : E) (k : ℕ) :
    (∫ ω, ⟪v, U ω⟫ ^ (2*k) ∂μ) =
      ⟪v, v⟫ ^ k * ∫ ω, ⟪u, U ω⟫ ^ (2*k) ∂μ := by
  have he : ‖v‖ = ‖‖v‖ • u‖ := by simp [norm_smul, hu]
  rw [hinv v _ he, real_inner_self_eq_norm_sq, ← pow_mul]
  simp_rw [real_inner_smul_left, mul_pow, integral_const_mul]

include hU hunit

private lemma radial_first {u : E} (hu : ‖u‖ = 1) (v w : E) (k : ℕ) :
    (∫ ω, ⟪v, U ω⟫ ^ (2*k+1) * ⟪w, U ω⟫ ∂μ) =
      (⟪v, v⟫ ^ k * ⟪v, w⟫) * (∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ) := by
  let M := ∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ
  have hline : HasDerivAt (fun t : ℝ ↦ v + t • w) w 0 := by
    simpa only [one_smul] using ((hasDerivAt_id' (0 : ℝ)).smul_const w).const_add v
  have h1 := sphere_moment_deriv μ U hU hunit v w (2*k+1)
    (fun _ ↦ 1) measurable_const (by simp)
  have h2 := ((hline.inner ℝ hline).fun_pow (k+1)).mul_const M
  have hp : 2*k+1+1 = 2*(k+1) := by omega
  simp only [mul_one, hp] at h1
  rw [show (fun t : ℝ ↦ ∫ ω, ⟪v + t • w, U ω⟫ ^ (2*(k+1)) ∂μ) = _ from
    funext (fun t ↦ sphere_moment_rescale μ U hinv hu (v + t • w) (k+1))] at h1
  have he := h1.unique h2
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one, zero_smul,
    add_zero, Nat.add_sub_cancel, real_inner_comm v w, M] at he
  apply mul_left_cancel₀ (show 2 * (k : ℝ) + 1 + 1 ≠ 0 by positivity)
  rw [he]
  ring

private lemma radial_second {u : E} (hu : ‖u‖ = 1) {w : E} (hw : ‖w‖ = 1) (k : ℕ) :
    (2 * (k : ℝ) + 1) * (∫ ω, ⟪u, U ω⟫ ^ (2*k) * ⟪w, U ω⟫ ^ 2 ∂μ) =
      (2 * (k : ℝ) * ⟪u, w⟫ ^ 2 + 1) * (∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ) := by
  let M := ∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ
  have hline : HasDerivAt (fun t : ℝ ↦ u + t • w) w 0 := by
    simpa only [one_smul] using ((hasDerivAt_id' (0 : ℝ)).smul_const w).const_add u
  have h1 := sphere_moment_deriv μ U hU hunit u w (2*k)
    (fun ω ↦ ⟪w, U ω⟫) (by fun_prop)
    (fun ω ↦ by simpa [hunit, hw] using abs_real_inner_le_norm w (U ω))
  have h2 := (((hline.inner ℝ hline).fun_pow k).mul
    (hline.inner ℝ (hasDerivAt_const (0 : ℝ) w))).mul_const M
  rw [show (fun t : ℝ ↦ ∫ ω, ⟪u + t • w, U ω⟫ ^ (2*k+1) * ⟪w, U ω⟫ ∂μ) = _ from
    funext (fun t ↦ radial_first μ U hU hunit hinv hu (u + t • w) w k)] at h1
  have he := h1.unique h2
  simp only [Nat.cast_mul, Nat.cast_ofNat, zero_smul, add_zero, inner_zero_right, zero_add,
    real_inner_comm u w, real_inner_self_eq_norm_sq, hw, hu, one_pow, M, ← sq] at he
  rw [he]
  ring

/-- The spherical two-step moment recursion, on the original sampling space. -/
theorem sphere_moment_recurrence {u : E} (hu : ‖u‖ = 1) (k : ℕ) :
    (2 * (k : ℝ) + Module.finrank ℝ E) * (∫ ω, ⟪u, U ω⟫ ^ (2*(k+1)) ∂μ) =
      (2 * (k : ℝ) + 1) * (∫ ω, ⟪u, U ω⟫ ^ (2*k) ∂μ) := by
  let b := stdOrthonormalBasis ℝ E
  have hint (i : Fin (Module.finrank ℝ E)) :
      Integrable (fun ω ↦ ⟪u, U ω⟫ ^ (2*k) * ⟪b i, U ω⟫ ^ 2) μ := by
    refine Integrable.of_bound (by fun_prop) 1 (ae_of_all μ fun ω ↦ ?_)
    have hb : |⟪b i, U ω⟫| ≤ 1 := by
      simpa [b.orthonormal.norm_eq_one i, hunit] using abs_real_inner_le_norm (b i) (U ω)
    have ha : |⟪u, U ω⟫| ≤ 1 := by simpa [hu, hunit] using abs_real_inner_le_norm u (U ω)
    simp only [Real.norm_eq_abs, abs_mul, abs_pow]
    exact (mul_le_of_le_one_right (by positivity)
      (pow_le_one₀ (abs_nonneg _) hb)).trans (pow_le_one₀ (abs_nonneg _) ha)
  have he := Finset.sum_congr (show (Finset.univ : Finset (Fin (Module.finrank ℝ E))) = _ from rfl)
    (fun i _ ↦ radial_second μ U hU hunit hinv hu (b.orthonormal.norm_eq_one i) k)
  rw [← Finset.mul_sum, ← integral_finsetSum _ (fun i _ ↦ hint i), ← Finset.sum_mul,
    Finset.sum_add_distrib, ← Finset.mul_sum, b.sum_sq_inner_left, hu] at he
  simp only [← Finset.mul_sum, b.sum_sq_inner_right, hunit, one_pow, mul_one,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at he
  simpa using he.symm

end
end SYK
