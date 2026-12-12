module

public import SYK.Majorana
public import SYK.RotationWeight

/-!
# Real directions in the Atlas Majorana representation

The real coordinates in `V n` have the physical Euclidean metric. The matrix
norm in this module is the operator norm for the Hilbert space of spinors.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator

namespace SYK

/-- The real space of Majorana directions on `n` spins. -/
abbrev V (n : ℕ) := EuclideanSpace ℝ (Fin (2 * n))

/-- Operators on the full Atlas spinor space. -/
abbrev SpinMat (n : ℕ) := Matrix (Spin n) (Spin n) ℂ

variable {n : ℕ}

/-- The Majorana in a real direction, with no normalization imposed. -/
def gamma (v : V n) : Matrix (Spin n) (Spin n) ℂ :=
  ∑ i, (v i : ℂ) • majorana n i

theorem gamma_eq_sum_real (v : V n) :
    gamma v = ∑ i, v i • majorana n i := by
  refine Finset.sum_congr rfl fun i _ => ?_
  exact (RCLike.real_smul_eq_coe_smul (K := ℂ) (v i) (majorana n i)).symm

@[simp] theorem gamma_zero : gamma (0 : V n) = 0 := by simp [gamma]

@[simp] theorem gamma_single (i : Fin (2 * n)) :
    gamma (EuclideanSpace.single i 1) = majorana n i := by
  classical
  rw [gamma_eq_sum_real, Finset.sum_eq_single i]
  · simp
  · intro j _ h
    simp [h]
  · simp

theorem gamma_add (v w : V n) : gamma (v + w) = gamma v + gamma w := by
  simp [gamma, add_smul, Finset.sum_add_distrib]

theorem gamma_sub (v w : V n) : gamma (v - w) = gamma v - gamma w := by
  simp [gamma, sub_smul, Finset.sum_sub_distrib]

theorem gamma_neg (v : V n) : gamma (-v) = -gamma v := by
  simp [gamma, Finset.sum_neg_distrib]

theorem gamma_smul (r : ℝ) (v : V n) : gamma (r • v) = r • gamma v := by
  rw [gamma_eq_sum_real, gamma_eq_sum_real, Finset.smul_sum]
  exact Finset.sum_congr rfl fun i _ => (smul_smul r (v i) _).symm

/-- A real-linear Clifford map, available for multilinear arguments. -/
def gammaLin (n : ℕ) : V n →ₗ[ℝ] Matrix (Spin n) (Spin n) ℂ where
  toFun := gamma
  map_add' := gamma_add
  map_smul' := gamma_smul

@[simp] theorem gammaLin_apply (v : V n) : gammaLin n v = gamma v := rfl

@[fun_prop] theorem continuous_gamma : Continuous (gamma (n := n)) :=
  (gammaLin n).continuous_of_finiteDimensional

theorem gamma_hermitian (v : V n) : (gamma v).IsHermitian := by
  unfold Matrix.IsHermitian gamma
  rw [Matrix.conjTranspose_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Matrix.conjTranspose_smul, (majorana_hermitian i).eq]
  simp

theorem gamma_car (v w : V n) :
    gamma v * gamma w + gamma w * gamma v = (2 * inner ℝ v w) • 1 := by
  rw [gamma_eq_sum_real, gamma_eq_sum_real]
  exact clifford_weighted_car (majorana n) majorana_mul_self
    (fun _ _ h => majorana_anticommute h) v w

theorem gamma_anticommute {v w : V n} (h : inner ℝ v w = 0) :
    gamma v * gamma w = -(gamma w * gamma v) := by
  apply eq_neg_of_add_eq_zero_left
  rw [gamma_car, h, mul_zero, zero_smul]

theorem gamma_mul_self (v : V n) :
    gamma v * gamma v = (‖v‖ ^ 2 : ℝ) • 1 := by
  rw [gamma_eq_sum_real]
  exact clifford_weighted_sq (majorana n) majorana_mul_self
    (fun _ _ h => majorana_anticommute h) v

theorem gamma_sq_one {v : V n} (hv : ‖v‖ = 1) : gamma v * gamma v = 1 := by
  rw [gamma_mul_self, hv, one_pow, one_smul]

theorem gamma_unitary {v : V n} (hv : ‖v‖ = 1) :
    gamma v ∈ Matrix.unitaryGroup (Spin n) ℂ := by
  rw [Matrix.mem_unitaryGroup_iff, (gamma_hermitian v).star_eq, gamma_sq_one hv]

@[simp] theorem norm_gamma (v : V n) : ‖gamma v‖ = ‖v‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [sq, ← CStarRing.norm_star_mul_self, (gamma_hermitian v).star_eq, gamma_mul_self,
    RCLike.real_smul_eq_coe_smul (K := ℂ), norm_smul, norm_one, mul_one,
    RCLike.norm_ofReal, abs_of_nonneg (sq_nonneg _)]

theorem isometry_gamma : Isometry (gamma (n := n)) := by
  refine Isometry.of_dist_eq fun v w => ?_
  rw [dist_eq_norm, ← gamma_sub, norm_gamma, dist_eq_norm]

theorem parity_gamma (v : V n) :
    parity n * gamma v = -(gamma v * parity n) := by
  rw [gamma, Finset.mul_sum, Finset.sum_mul, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_smul_comm, smul_mul_assoc, parity_majorana, smul_neg]

theorem parity_unitary (n : ℕ) : parity n ∈ Matrix.unitaryGroup (Spin n) ℂ := by
  rw [Matrix.mem_unitaryGroup_iff, (parity_hermitian n).star_eq, parity_mul_self]

/-- The real directions in an orthonormal frame obey the same Clifford relations. -/
theorem gamma_orthonormal {ι : Type*} {v : ι → V n} (hv : Orthonormal ℝ v) :
    (∀ i, (gamma (v i)).IsHermitian) ∧ (∀ i, gamma (v i) * gamma (v i) = 1) ∧
    ∀ i j, i ≠ j → gamma (v i) * gamma (v j) = -(gamma (v j) * gamma (v i)) :=
  ⟨fun _ => gamma_hermitian _, fun i => gamma_sq_one (hv.1 i),
    fun _ _ h => gamma_anticommute (hv.2 h)⟩

end SYK
