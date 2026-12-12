module

public import SYK.Rotation
public import SYK.Coefficient
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.Data.Fintype.EquivFin
public import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# The all-zero Atlas spinor and its real complex structure

The generator at the even index is X with the preceding Z string. The one
at the odd index is Y with the same string. On the vacuum, Y contributes
`+i` in a ket and `-i` in a bra. The rotation J sends an even basis vector
to the following odd basis vector. Thus the real two-point coefficient
of `i γ(u) γ(v)` is `-⟪J u, v⟫`.
-/

@[expose] public section

noncomputable section

open Matrix ResearchAtlas.Foundation.SYK
open scoped Matrix InnerProductSpace ComplexConjugate ComplexOrder

namespace SYK

variable {m n : ℕ}

/-- Empty occupation on all sites. -/
def vacuumWord (n : ℕ) : Spin n := fun _ => false

/-- The computational basis vector with empty occupation. -/
def vacuumVector (n : ℕ) : Spin n → ℂ := fun x => if x = vacuumWord n then 1 else 0

/-- Rank-one density matrix of the empty state. -/
def vacuumDensity (n : ℕ) : Matrix (Spin n) (Spin n) ℂ :=
  vecMulVec (vacuumVector n) (star (vacuumVector n))

theorem vacuumVector_normalized (n : ℕ) :
    (∑ w, Complex.normSq (vacuumVector n w)) = 1 := by
  classical
  rw [Finset.sum_eq_single (vacuumWord n)]
  · simp [vacuumVector]
  · intro w _ hw
    simp [vacuumVector, hw]
  · simp

theorem vacuumVector_parity (n : ℕ) (w : Spin n) :
    (∏ j, zSign (w j)) * vacuumVector n w = vacuumVector n w := by
  by_cases h : w = vacuumWord n
  · subst w
    simp [vacuumWord, zSign]
  · simp [vacuumVector, h]

theorem vacuumDensity_posSemidef (n : ℕ) : (vacuumDensity n).PosSemidef :=
  posSemidef_vecMulVec_self_star _

theorem vacuumDensity_single (n : ℕ) :
    vacuumDensity n = Matrix.single (vacuumWord n) (vacuumWord n) 1 := by
  ext x y
  rw [Matrix.single_apply, vacuumDensity, vecMulVec_apply, Pi.star_apply]
  by_cases hx : x = vacuumWord n
  · subst x
    by_cases hy : y = vacuumWord n
    · subst y
      simp [vacuumVector]
    · simp [vacuumVector, hy, Ne.symm hy]
  · simp [vacuumVector, hx, Ne.symm hx]

@[simp] theorem vacuumDensity_trace (n : ℕ) : (vacuumDensity n).trace = 1 := by
  rw [vacuumDensity_single, Matrix.trace_single_eq_same]

theorem vacuumDensity_expect (A : Matrix (Spin n) (Spin n) ℂ) :
    (vacuumDensity n * A).trace = A (vacuumWord n) (vacuumWord n) := by
  rw [vacuumDensity_single, Matrix.trace_single_mul, one_smul]

/-- Splitting a sum in the interlaced indexing, valid also with no sites. -/
theorem vacuum_sum_pair {A : Type*} [AddCommMonoid A] (f : Fin (2*n) → A) :
    (∑ i, f i) = ∑ j : Fin n, (f (evenIndex j) + f (oddIndex j)) := by
  let e : Fin n ⊕ Fin n → Fin (2*n) := Sum.elim evenIndex oddIndex
  have hi : Function.Injective e := by
    intro a b h
    cases a <;> cases b <;> simp only [e, Sum.elim_inl, Sum.elim_inr] at h
    · exact congrArg Sum.inl (by simpa using congrArg site h)
    · have ht := congrArg Fin.val h
      simp only [evenIndex, oddIndex] at ht
      omega
    · have ht := congrArg Fin.val h
      simp only [evenIndex, oddIndex] at ht
      omega
    · exact congrArg Sum.inr (by simpa using congrArg site h)
  have hb : Function.Bijective e :=
    (Fintype.bijective_iff_injective_and_card e).mpr ⟨hi, by simp [two_mul]⟩
  rw [← (Equiv.ofBijective e hb).sum_comp f, Fintype.sum_sum_type, Finset.sum_add_distrib]
  rfl

def vacuumQuarterTurn (n : ℕ) : V n →ₗᵢ[ℝ] V n where
  toFun v := WithLp.toLp 2 fun i : Fin (2*n) =>
    if i.val % 2 = 0 then -v (oddIndex (site i)) else v (evenIndex (site i))
  map_add' v w := by
    ext i
    by_cases h : i.val % 2 = 0 <;>
      simp [h, neg_add_rev, add_comm]
  map_smul' r v := by
    ext i
    by_cases h : i.val % 2 = 0 <;> simp [h]
  norm_map' v := by
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    rw [EuclideanSpace.real_norm_sq_eq, EuclideanSpace.real_norm_sq_eq,
      vacuum_sum_pair, vacuum_sum_pair (fun i => (v i) ^ 2)]
    refine Finset.sum_congr rfl fun i _ => ?_
    have he : (evenIndex i).val % 2 = 0 := by unfold evenIndex; dsimp; omega
    have ho : (oddIndex i).val % 2 ≠ 0 := by unfold oddIndex; dsimp; omega
    simp [he, ho, add_comm]

/-- The real orthogonal complex structure of the Atlas vacuum. -/
def vacuumDirection (n : ℕ) : V n ≃ₗᵢ[ℝ] V n :=
  (vacuumQuarterTurn n).toLinearIsometryEquiv rfl

@[simp] theorem vacuumDirection_even (v : V n) (i : Fin n) :
    vacuumDirection n v (evenIndex i) = -v (oddIndex i) := by
  have he : (evenIndex i).val % 2 = 0 := by unfold evenIndex; dsimp; omega
  simp [vacuumDirection, LinearIsometry.toLinearIsometryEquiv_apply, vacuumQuarterTurn, he]

@[simp] theorem vacuumDirection_odd (v : V n) (i : Fin n) :
    vacuumDirection n v (oddIndex i) = v (evenIndex i) := by
  have ho : (oddIndex i).val % 2 ≠ 0 := by unfold oddIndex; dsimp; omega
  simp [vacuumDirection, LinearIsometry.toLinearIsometryEquiv_apply, vacuumQuarterTurn, ho]

theorem vacuumDirection_skew (u v : V n) :
    inner ℝ (vacuumDirection n u) v = -inner ℝ u (vacuumDirection n v) := by
  rw [PiLp.inner_apply, PiLp.inner_apply, vacuum_sum_pair,
    vacuum_sum_pair (fun i => inner ℝ (u i) (vacuumDirection n v i)), ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [vacuumDirection_even, vacuumDirection_odd, Real.inner_apply]
  ring

@[simp] theorem vacuumDirection_orthogonal (u : V n) :
    inner ℝ (vacuumDirection n u) u = 0 := by
  have h := vacuumDirection_skew u u
  rw [real_inner_comm (vacuumDirection n u) u] at h
  linarith

private theorem majorana_odd_vacuum (x : Spin n) (j : Fin n) :
    majorana n (oddIndex j) x (vacuumWord n) =
      Complex.I * majorana n (evenIndex j) x (vacuumWord n) := by
  have e : majorana n (oddIndex j) = Complex.I • (majorana n (evenIndex j) * siteZ j) := by
    rw [← Matrix.mul_smul, ← majorana_pair, ← Matrix.mul_assoc, majorana_mul_self, one_mul]
  rw [e, Matrix.smul_apply, siteZ, Matrix.mul_diagonal]
  simp [vacuumWord, zSign]

/-- Exact ket annihilation identity, with the Atlas Y sign. -/
theorem gamma_vacuum_column (u : V n) (x : Spin n) :
    gamma (vacuumDirection n u) x (vacuumWord n) = Complex.I * gamma u x (vacuumWord n) := by
  rw [gamma, gamma, Matrix.sum_apply, Matrix.sum_apply, Finset.mul_sum]
  rw [vacuum_sum_pair, vacuum_sum_pair (n := n)
    (fun i => Complex.I * ((u i : ℂ) • majorana n i) x (vacuumWord n))]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul, vacuumDirection_even, vacuumDirection_odd,
    Complex.ofReal_neg, majorana_odd_vacuum]
  linear_combination -(u (oddIndex j) : ℂ) * majorana n (evenIndex j) x (vacuumWord n) *
    Complex.I_sq

theorem gamma_vacuum_row (u : V n) (x : Spin n) :
    gamma (vacuumDirection n u) (vacuumWord n) x = -Complex.I * gamma u (vacuumWord n) x := by
  have hc (v : V n) : conj (gamma v x (vacuumWord n)) = gamma v (vacuumWord n) x :=
    congrFun (congrFun (gamma_hermitian v).eq (vacuumWord n)) x
  rw [← hc, gamma_vacuum_column, map_mul, Complex.conj_I, hc]

/-- The doubled creation part. Its entire vacuum row is zero. -/
def vacuumCreator (u : V n) : Matrix (Spin n) (Spin n) ℂ :=
  gamma (vacuumDirection n u) + Complex.I • gamma u

theorem vacuumCreator_row (u : V n) (A : Matrix (Spin n) (Spin n) ℂ) :
    (vacuumCreator u * A) (vacuumWord n) (vacuumWord n) = 0 := by
  rw [Matrix.mul_apply]
  refine Finset.sum_eq_zero fun x _ => ?_
  rw [vacuumCreator, Matrix.add_apply, gamma_vacuum_row, Matrix.smul_apply, smul_eq_mul,
    neg_mul, neg_add_cancel, zero_mul]

theorem vacuumCreator_column (u : V n) (A : Matrix (Spin n) (Spin n) ℂ) :
    (A * vacuumCreator u) (vacuumWord n) (vacuumWord n) =
      (2 * Complex.I) * (A * gamma u) (vacuumWord n) (vacuumWord n) := by
  rw [Matrix.mul_apply, Matrix.mul_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [vacuumCreator, Matrix.add_apply, gamma_vacuum_column, Matrix.smul_apply, smul_eq_mul]
  ring

theorem vacuumCreator_car (u v : V n) (huv : inner ℝ u v = 0) :
    vacuumCreator u * gamma v + gamma v * vacuumCreator u =
      ((2 : ℂ) * (inner ℝ (vacuumDirection n u) v : ℂ)) • (1 : Matrix (Spin n) (Spin n) ℂ) := by
  rw [vacuumCreator, add_mul, mul_add, add_add_add_comm, gamma_car, Matrix.smul_mul,
    Matrix.mul_smul, ← smul_add, gamma_car, huv, mul_zero, zero_smul, smul_zero, add_zero,
    RCLike.real_smul_eq_coe_smul (K := ℂ)]
  simp

/-- The exact last-pair contraction separated from the correction term.
The latter is controlled by moving the creator across the preceding word. -/
theorem vacuum_last_pair (A : Matrix (Spin n) (Spin n) ℂ)
    (u v : V n) (huv : inner ℝ u v = 0) :
    (A * vacuumCreator u * gamma v) (vacuumWord n) (vacuumWord n) =
      (2 * Complex.I) * ((A * gamma u * gamma v) (vacuumWord n) (vacuumWord n) -
        Complex.I * (inner ℝ (vacuumDirection n u) v : ℂ) *
          A (vacuumWord n) (vacuumWord n)) := by
  have h := congrArg (fun B : Matrix (Spin n) (Spin n) ℂ =>
    (A * B) (vacuumWord n) (vacuumWord n)) (vacuumCreator_car u v huv)
  rw [mul_add, Matrix.add_apply, ← Matrix.mul_assoc, ← Matrix.mul_assoc, vacuumCreator_column,
    Matrix.mul_assoc A (gamma v), gamma_anticommute (show inner ℝ v u = 0 by rw [real_inner_comm, huv]), mul_neg,
    Matrix.neg_apply, Matrix.mul_smul, mul_one, Matrix.smul_apply, smul_eq_mul] at h
  rw [← Matrix.mul_assoc A (gamma u) (gamma v)] at h
  linear_combination h + 2 * (inner ℝ (vacuumDirection n u) v : ℂ) *
    A (vacuumWord n) (vacuumWord n) * Complex.I_sq

/-- Vacuum two-point function on orthogonal real directions. -/
theorem vacuum_two_point (u v : V n) (huv : inner ℝ u v = 0) :
    (vacuumDensity n * (gamma u * gamma v)).trace =
      Complex.I * (inner ℝ (vacuumDirection n u) v : ℂ) := by
  have h := vacuum_last_pair 1 u v huv
  rw [one_mul, vacuumCreator_row, one_mul, Matrix.one_apply_eq, mul_one] at h
  rw [vacuumDensity_expect]
  exact sub_eq_zero.mp ((mul_eq_zero.mp h.symm).resolve_left
    (mul_ne_zero (by norm_num) Complex.I_ne_zero))

/-- Hermitian two-point quantity, with indices in increasing order. -/
theorem vacuum_two_coeff {ι : Type*} [LinearOrder ι] (x : ι → V n)
    {i j : ι} (hij : i < j) (ho : inner ℝ (x i) (x j) = 0) :
    frameCoeff (vacuumDensity n) (fun a => gamma (x a)) {i, j} =
      -inner ℝ (vacuumDirection n (x i)) (x j) := by
  classical
  have hs : ({i,j} : Finset ι).sort (· ≤ ·) = [i,j] := by
    rw [Finset.sort_insert (· ≤ ·) (by simpa using hij.le) (by simp [hij.ne])]
    simp
  rw [frameCoeff, hs, Finset.card_pair hij.ne, ite_eq_left even_two, List.map_cons,
    List.map_cons, List.map_nil, List.prod_cons, List.prod_cons, List.prod_nil, mul_one,
    vacuum_two_point (x i) (x j) ho, show 2 / 2 = 1 by decide, pow_one, ← mul_assoc,
    Complex.I_mul_I, neg_one_mul, Complex.neg_re, Complex.ofReal_re]

/-- The one-mode identity uses all four subsets of the two-column frame.
The two odd subsets vanish under parity averaging. -/
theorem vacuum_one_purity (x : Fin 2 → V n) (hx : Orthonormal ℝ x) :
    (∑ s, frameCoeff (vacuumDensity n) (fun a => gamma (x a)) s ^ 2) =
      1 + inner ℝ (vacuumDirection n (x 0)) (x 1) ^ 2 := by
  have hu : (Finset.univ : Finset (Finset (Fin 2))) =
      {∅, {0}, {1}, {0, 1}} := by decide
  rw [hu]
  norm_num [vacuum_two_coeff x (show (0 : Fin 2) < 1 by decide)
    (hx.2 (by decide : (0 : Fin 2) ≠ 1)), frameCoeff_of_not_even, neg_sq]

end SYK
