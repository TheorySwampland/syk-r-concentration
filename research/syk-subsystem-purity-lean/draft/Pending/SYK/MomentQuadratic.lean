module

public import SYK.Rotation
public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NoncommRing
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-!
# Quadratic Majorana observables with the Euclidean coefficient norm

A coefficient is a matrix of rows with the Frobenius norm. Its antisymmetric
part is the only part contributing to the observable. On a skew matrix equal
to the manuscript's matrix divided by `√2` the formula agrees with its
upper-triangle sum. The norm bound follows by summing row norms and applying
Cauchy-Schwarz, independently of a skew normal form.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped InnerProductSpace Matrix Matrix.Norms.L2Operator

namespace SYK.Quadratic

/-- Frobenius coordinates for both input slots of a bivector. -/
abbrev Coeff (n : ℕ) := PiLp 2 (fun _ : Fin (2*n) ↦ V n)

/-- The prefactor `1/√(2N)`, with `N = 2n`. -/
def scale (n : ℕ) : ℝ := (√2)⁻¹ * (√(2 * (n:ℝ)))⁻¹

/-- The coordinate direction indexed by `a`. -/
def axis (n : ℕ) (a : Fin (2*n)) : V n := EuclideanSpace.single a 1

variable {n : ℕ}

@[simp] lemma norm_axis (a : Fin (2*n)) : ‖axis n a‖ = 1 := by simp [axis]

@[simp] lemma gamma_axis (a : Fin (2*n)) : gamma (axis n a) = majorana n a :=
  gamma_single a

@[simp] lemma inner_axis (a : Fin (2*n)) (v : V n) :
    ⟪axis n a, v⟫_ℝ = v a := by simp [axis, EuclideanSpace.inner_single_left]

lemma scale_nonneg (n : ℕ) : 0 ≤ scale n := by unfold scale; positivity

lemma scale_mul_sqrt (hn : 0 < n) : scale n * √(2 * (n:ℝ)) = (√2)⁻¹ := by
  rw [scale, mul_assoc, inv_mul_cancel₀ (by positivity : √(2*(n:ℝ)) ≠ 0), mul_one]

lemma scale_le_rpow (hn : 0 < n) : scale n ≤ (2*(n:ℝ))^(-(1/2:ℝ)) := by
  have hr : 1 ≤ √(2:ℝ) := by
    simpa using sqrt_le_sqrt (by norm_num : (1:ℝ) ≤ 2)
  rw [scale, rpow_neg (by positivity : (0:ℝ) ≤ 2*(n:ℝ)), ← sqrt_eq_rpow]
  exact mul_le_of_le_one_left (by positivity) (inv_le_one_of_one_le₀ hr)

/-- The Hermitian bivector `(i/2)[γ(v),γ(w)]`, defined also for dependent inputs. -/
def generator (v w : V n) : SpinMat n :=
  (1/2:ℝ) • (Complex.I • (gamma v * gamma w - gamma w * gamma v))

lemma generator_hermitian (v w : V n) : (generator v w).IsHermitian := by
  have h : (gamma v * gamma w - gamma w * gamma v)ᴴ =
      -(gamma v * gamma w - gamma w * gamma v) := by
    rw [conjTranspose_sub, conjTranspose_mul, conjTranspose_mul,
      (gamma_hermitian v).eq, (gamma_hermitian w).eq, neg_sub]
  rw [Matrix.IsHermitian, generator, conjTranspose_smul, conjTranspose_smul, h]
  simp [Complex.star_def]

lemma generator_swap (v w : V n) : generator v w = - generator w v := by
  unfold generator
  rw [← smul_neg, ← smul_neg, neg_sub]

lemma generator_add (v w u : V n) : generator v (w + u) = generator v w + generator v u := by
  unfold generator
  rw [gamma_add, Matrix.mul_add, Matrix.add_mul,
    show gamma v * gamma w + gamma v * gamma u - (gamma w * gamma v + gamma u * gamma v) =
      (gamma v * gamma w - gamma w * gamma v) + (gamma v * gamma u - gamma u * gamma v)
      by abel, smul_add, smul_add]

lemma generator_smul (v w : V n) (c : ℝ) : generator v (c • w) = c • generator v w := by
  unfold generator
  rw [gamma_smul, Matrix.mul_smul, Matrix.smul_mul, ← smul_sub,
    smul_comm Complex.I c, smul_comm (1/2:ℝ) c]

lemma norm_generator_le (v w : V n) : ‖generator v w‖ ≤ ‖v‖ * ‖w‖ := by
  rw [generator, norm_smul, norm_smul, Complex.norm_I, one_mul,
    Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
  have h := (norm_sub_le (gamma v * gamma w) (gamma w * gamma v)).trans
    (add_le_add (norm_mul_le _ _) (norm_mul_le _ _))
  rw [norm_gamma, norm_gamma] at h
  linarith only [h]

/-- A real-linear family of Hermitian matrices. -/
def quadratic (n : ℕ) : Coeff n →ₗ[ℝ] SpinMat n where
  toFun B := scale n • ∑ a, generator (axis n a) (B a)
  map_add' B C := by
    simp only [PiLp.add_apply, generator_add, Finset.sum_add_distrib, smul_add]
  map_smul' c B := by
    simp only [RingHom.id_apply, PiLp.smul_apply, generator_smul, ← Finset.smul_sum]
    exact smul_comm _ _ _

lemma quadratic_apply (B : Coeff n) :
    quadratic n B = scale n • ∑ a, generator (axis n a) (B a) := rfl

lemma quadratic_hermitian (B : Coeff n) : (quadratic n B).IsHermitian := by
  rw [Matrix.IsHermitian, quadratic_apply, conjTranspose_smul, star_trivial, conjTranspose_sum]
  exact congrArg (scale n • ·) (Finset.sum_congr rfl fun a _ ↦ (generator_hermitian _ _).eq)

lemma row_sum_le (B : Coeff n) : ∑ a, ‖B a‖ ≤ √(2*(n:ℝ)) * ‖B‖ := by
  have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : Fin (2*n) ↦ (1:ℝ))
    (fun a ↦ ‖B a‖)
  rw [← sq_le_sq₀ (Finset.sum_nonneg (fun a _ ↦ norm_nonneg (B a))) (by positivity),
    mul_pow, sq_sqrt (by positivity), PiLp.norm_sq_eq_of_L2 _ B]
  simpa using hh

lemma norm_quadratic_le (hn : 0 < n) (B : Coeff n) :
    ‖quadratic n B‖ ≤ (√2)⁻¹ * ‖B‖ := by
  rw [quadratic_apply, norm_smul, Real.norm_of_nonneg (scale_nonneg n)]
  calc
    _ ≤ scale n * ∑ a, ‖B a‖ := by
      refine mul_le_mul_of_nonneg_left ((norm_sum_le _ _).trans ?_) (scale_nonneg n)
      exact Finset.sum_le_sum fun a _ ↦ (norm_generator_le (axis n a) (B a)).trans_eq
        (by rw [norm_axis, one_mul])
    _ ≤ scale n * (√(2*(n:ℝ)) * ‖B‖) :=
      mul_le_mul_of_nonneg_left (row_sum_le B) (scale_nonneg n)
    _ = _ := by rw [← mul_assoc, scale_mul_sqrt hn]

lemma norm_quadratic_sq_le (hn : 0 < n) {B : Coeff n} (hB : ‖B‖ ≤ 1) :
    ‖quadratic n B‖^2 ≤ 1/2 := by
  have hle := (norm_quadratic_le hn B).trans
    (mul_le_of_le_one_right (by positivity) hB)
  refine (pow_le_pow_left₀ (norm_nonneg _) hle 2).trans_eq ?_
  rw [inv_pow, sq_sqrt (by norm_num : (0:ℝ) ≤ 2), one_div]

end SYK.Quadratic
