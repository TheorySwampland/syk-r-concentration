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

end

/-!
## Exact upper-triangle coordinates of the variance test

The manuscript uses one real coefficient per unordered pair. In the Hilbert
space of all real matrices the map `B ↦ (B - Bᵀ)/√2`, read only above the
diagonal, is a contraction with an isometric right inverse. The observables
intertwine these maps exactly, with the original `1/√N` normalization.
-/


noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator

namespace SYK.Quadratic

variable {n : ℕ}

/-- Entries on and below the diagonal play no role in the next two formulas. -/
abbrev Upper (n : ℕ) := Fin (2*n) → Fin (2*n) → ℝ

def upperSq (n : ℕ) (U : Upper n) : ℝ :=
  ∑ i, ∑ j, if i < j then (U i j)^2 else 0

def upperQuadratic (n : ℕ) (U : Upper n) : SpinMat n :=
  (√(2*(n:ℝ)))⁻¹ • ∑ i, ∑ j,
    if i < j then U i j • (Complex.I • (majorana n i * majorana n j)) else 0

def project (B : Coeff n) : Upper n := fun i j ↦ (B i j - B j i) / √2

def liftUpper (n : ℕ) (U : Upper n) : Coeff n :=
  WithLp.toLp 2 fun i ↦ WithLp.toLp 2 fun j ↦
    if i < j then U i j / √2 else if j < i then -(U j i / √2) else 0

lemma liftUpper_apply (U : Upper n) (i j : Fin (2*n)) :
    liftUpper n U i j =
      if i < j then U i j / √2 else if j < i then -(U j i / √2) else 0 := rfl

lemma project_liftUpper (U : Upper n) {i j : Fin (2*n)} (h : i < j) :
    project (liftUpper n U) i j = U i j := by
  rw [project, liftUpper_apply, liftUpper_apply, ite_eq_left h, ite_eq_right h.not_gt,
    ite_eq_left h, sub_neg_eq_add, ← add_div, div_div, mul_self_sqrt (by norm_num)]
  ring

private theorem fold_strict_triangle {ι α : Type*} [Fintype ι] [LinearOrder ι] [AddCommMonoid α]
    (f : ι → ι → α) (h : ∀ i, f i i = 0) :
    ∑ i, ∑ j, f i j = ∑ i, ∑ j, if i < j then f i j + f j i else 0 := by
  let g := fun i j ↦ if i < j then f i j else 0
  let k := fun i j ↦ if i < j then f j i else 0
  have h₁ (i j : ι) : f i j = g i j + k j i := by
    rcases lt_trichotomy i j with hj|rfl|hj
    · simp [g,k,hj,hj.not_gt]
    · simp [g,k,h]
    · simp [g,k,hj,hj.not_gt]
  have h₂ (i j : ι) : (if i < j then f i j + f j i else 0) = g i j + k i j := by
    by_cases hij : i < j <;> simp [g,k,hij]
  calc
    _ = ∑ i, ∑ j, (g i j + k j i) :=
      Finset.sum_congr rfl fun i _ ↦ Finset.sum_congr rfl fun j _ ↦ h₁ i j
    _ = ∑ i, ∑ j, (g i j + k i j) := by
      simp only [Finset.sum_add_distrib]
      exact congrArg ((∑ i, ∑ j, g i j) + ·) (Finset.sum_comm (f := fun i j ↦ k j i))
    _ = _ := Finset.sum_congr rfl fun i _ ↦ Finset.sum_congr rfl fun j _ ↦ (h₂ i j).symm

lemma coeff_norm_sq (B : Coeff n) : ‖B‖^2 = ∑ i, ∑ j, B i j ^ 2 := by
  rw [PiLp.norm_sq_eq_of_L2 _ B]
  exact Finset.sum_congr rfl fun i _ ↦ EuclideanSpace.real_norm_sq_eq (B i)

lemma project_contracts (B : Coeff n) : upperSq n (project B) ≤ ‖B‖^2 := by
  let f := fun i j ↦ if i = j then (0:ℝ) else B i j ^ 2
  rw [coeff_norm_sq]
  refine le_trans (b := ∑ i, ∑ j, f i j) ?_ ?_
  · rw [fold_strict_triangle f (by simp [f]), upperSq]
    refine Finset.sum_le_sum fun i _ ↦ Finset.sum_le_sum fun j _ ↦ ?_
    by_cases hij : i < j
    · simp only [project, ite_eq_left hij, f, ite_eq_right hij.ne, ite_eq_right hij.ne',
        div_pow, sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
      nlinarith only [sq_nonneg (B i j + B j i)]
    · simp only [ite_eq_right hij, le_refl]
  · refine Finset.sum_le_sum fun i _ ↦ Finset.sum_le_sum fun j _ ↦ ?_
    unfold f
    split_ifs
    · exact sq_nonneg _
    · exact le_rfl

lemma liftUpper_isometric (U : Upper n) : ‖liftUpper n U‖^2 = upperSq n U := by
  rw [coeff_norm_sq, fold_strict_triangle (fun i j ↦ liftUpper n U i j ^ 2)
    (by intro i; simp [liftUpper_apply]), upperSq]
  refine Finset.sum_congr rfl fun i _ ↦ Finset.sum_congr rfl fun j _ ↦ ?_
  by_cases hij : i < j
  · simp only [liftUpper_apply, ite_eq_left hij, ite_eq_right hij.not_gt, neg_sq, div_pow,
      sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    ring
  · simp [hij]

lemma generator_distinct {i j : Fin (2*n)} (hij : i ≠ j) :
    generator (axis n i) (axis n j) = Complex.I • (majorana n i * majorana n j) := by
  rw [generator, gamma_axis, gamma_axis, majorana_anticommute hij.symm, sub_neg_eq_add,
    smul_add, smul_add, ← add_smul, show (1/2:ℝ) + 1/2 = 1 by norm_num, one_smul]

lemma generator_expand_right (u v : V n) :
    generator u v = ∑ j, v j • generator u (axis n j) := by
  let L : V n →ₗ[ℝ] SpinMat n := {
    toFun := generator u
    map_add' := generator_add u
    map_smul' := fun c w ↦ generator_smul u w c }
  have hv : v = ∑ j, v j • axis n j := by
    simpa only [axis, EuclideanSpace.basisFun_apply, EuclideanSpace.basisFun_repr] using
      ((EuclideanSpace.basisFun (Fin (2*n)) ℝ).sum_repr v).symm
  calc
    _ = L v := rfl
    _ = L (∑ j, v j • axis n j) := congrArg L hv
    _ = _ := by rw [map_sum]; exact Finset.sum_congr rfl fun j _ ↦ map_smul L _ _

lemma generator_expand_left (u v : V n) :
    generator u v = ∑ i, u i • generator (axis n i) v := by
  rw [generator_swap u v, generator_expand_right v u, ← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun i _ ↦ by rw [← smul_neg, ← generator_swap]

theorem quadratic_eq_upper (B : Coeff n) : quadratic n B = upperQuadratic n (project B) := by
  let f := fun i j ↦ B i j • generator (axis n i) (axis n j)
  have hd (i) : f i i = 0 := by simp [f, generator]
  have he : quadratic n B = scale n • ∑ i, ∑ j, f i j := by
    rw [quadratic_apply]
    exact congrArg (scale n • ·) (Finset.sum_congr rfl fun i _ ↦ generator_expand_right _ _)
  rw [he, fold_strict_triangle f hd, upperQuadratic]
  simp only [Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ ↦ Finset.sum_congr rfl fun j _ ↦ ?_
  by_cases hij : i < j
  · simp only [ite_eq_left hij, f]
    rw [generator_swap (axis n j) (axis n i), smul_neg, ← sub_eq_add_neg, ← sub_smul,
      generator_distinct hij.ne, project, smul_smul, smul_smul, scale]
    congr 1
    ring
  · simp [hij]

theorem quadratic_liftUpper (U : Upper n) : quadratic n (liftUpper n U) = upperQuadratic n U := by
  rw [quadratic_eq_upper, upperQuadratic, upperQuadratic]
  congr 1
  refine Finset.sum_congr rfl fun i _ ↦ Finset.sum_congr rfl fun j _ ↦ ?_
  by_cases hij : i < j
  · rw [ite_eq_left hij, ite_eq_left hij, project_liftUpper U hij]
  · simp [hij]

end SYK.Quadratic

end

/-!
## Dimension-free commutator estimates except for the explicit decay scale

The double array of coefficients need not be skew. The two matrix-vector
contractions are each bounded by the Frobenius norm times the Euclidean norm.
-/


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
