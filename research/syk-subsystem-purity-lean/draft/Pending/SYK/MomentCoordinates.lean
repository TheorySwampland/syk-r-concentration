module

public import SYK.MomentQuadratic

/-!
# Exact upper-triangle coordinates of the variance test

The manuscript uses one real coefficient per unordered pair. In the Hilbert
space of all real matrices the map `B ↦ (B - Bᵀ)/√2`, read only above the
diagonal, is a contraction with an isometric right inverse. The observables
intertwine these maps exactly, with the original `1/√N` normalization.
-/

@[expose] public section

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
