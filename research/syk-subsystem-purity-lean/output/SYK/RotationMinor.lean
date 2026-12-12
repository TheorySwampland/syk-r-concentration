module

public import SYK.Rotation
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Data.List.OfFn
public import Mathlib.Data.Fin.SuccPred
import Mathlib.Tactic.Abel

/-!
# Determinantal trace pairing for ordered Majorana products

A generator can be moved across the right product one factor at a time.
The terms where it contracts with a factor give the signed cofactors. The
last term, after cyclically permuting the trace, equals minus the initial
trace. This yields a determinant at arbitrary degree, with no rank or
orthogonality condition on the second family.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {n k : ℕ}

/-- Raw product of a tuple in the given order. It can have repeated entries. -/
def gammaProd (v : Fin k → V n) : SpinMat n := (List.ofFn (gamma ∘ v)).prod

@[simp] theorem gammaProd_zero (v : Fin 0 → V n) : gammaProd v = 1 := by
  simp [gammaProd]

theorem gammaProd_succ (v : Fin (k + 1) → V n) :
    gammaProd v = gamma (v 0) * gammaProd (v ∘ Fin.succ) := by
  rw [gammaProd, List.ofFn_succ, List.prod_cons]
  rfl

theorem gammaProd_delete_succ (v : Fin (k + 2) → V n) (j : Fin (k + 1)) :
    gammaProd (v ∘ j.succ.succAbove) =
      gamma (v 0) * gammaProd ((v ∘ Fin.succ) ∘ j.succAbove) := by
  have h : (v ∘ j.succ.succAbove) ∘ Fin.succ = (v ∘ Fin.succ) ∘ j.succAbove := by
    funext i
    simp only [Function.comp_apply, Fin.succ_succAbove_succ]
  rw [gammaProd_succ, Function.comp_apply, Fin.succ_succAbove_zero, h]

/-- Contract one real direction against each factor in order. -/
def gammaContraction (u : V n) (v : Fin (k + 1) → V n) : SpinMat n :=
  ∑ j : Fin (k + 1), ((-1 : ℂ)^j.val * (inner ℝ u (v j) : ℂ)) •
    gammaProd (v ∘ j.succAbove)

theorem gammaContraction_succ (u : V n) (v : Fin (k + 2) → V n) :
    gammaContraction u v =
      (inner ℝ u (v 0) : ℂ) • gammaProd (v ∘ Fin.succ) -
      gamma (v 0) * gammaContraction u (v ∘ Fin.succ) := by
  rw [gammaContraction, Fin.sum_univ_succ, Fin.val_zero, pow_zero, one_mul,
    Fin.succAbove_zero, sub_eq_add_neg, gammaContraction, Matrix.mul_sum,
    ← Finset.sum_neg_distrib]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [gammaProd_delete_succ, Matrix.mul_smul, Fin.val_succ, pow_succ, mul_neg_one,
    neg_mul, neg_smul]
  rfl

theorem gamma_cross (u v : V n) :
    gamma u * gamma v =
      ((2 : ℂ) * (inner ℝ u v : ℂ)) • (1 : SpinMat n) - gamma v * gamma u := by
  apply eq_sub_of_add_eq
  rw [gamma_car, RCLike.real_smul_eq_coe_smul (K := ℂ)]
  change ((↑(2 * inner ℝ u v) : ℂ) • (1 : SpinMat n)) = _
  rw [Complex.ofReal_mul, Complex.ofReal_ofNat]

theorem gamma_cross_prod (u : V n) (v : Fin (k + 1) → V n) :
    gamma u * gammaProd v = (2 : ℂ) • gammaContraction u v +
      (-1 : ℂ)^(k + 1) • (gammaProd v * gamma u) := by
  induction k with
  | zero =>
    rw [gammaProd_succ, gammaProd_zero, mul_one, gammaContraction, Fin.sum_univ_one,
      gammaProd_zero, Fin.val_zero, pow_zero, one_mul, smul_smul, pow_one,
      neg_one_smul, ← sub_eq_add_neg, gamma_cross]
  | succ k ih =>
    rw [gammaProd_succ, ← mul_assoc, gamma_cross, sub_mul, Matrix.smul_mul, one_mul,
      mul_assoc, ih, mul_add, Matrix.mul_smul, Matrix.mul_smul, gammaContraction_succ,
      smul_sub, smul_smul, pow_succ _ (k + 1), mul_neg_one, neg_smul,
      mul_assoc (gamma (v 0))]
    abel

theorem gamma_cross_prod_orthogonal (u : V n) (v : Fin k → V n)
    (h : ∀ j, inner ℝ u (v j) = 0) :
    gamma u * gammaProd v = (-1 : ℂ)^k • (gammaProd v * gamma u) := by
  cases k with
  | zero => simp
  | succ k =>
    have hc : gammaContraction u v = 0 := by simp [gammaContraction, h]
    rw [gamma_cross_prod, hc, smul_zero, zero_add]

theorem trace_gammaProd_step (v w : Fin (k + 1) → V n)
    (hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0)) :
    ((gammaProd v)ᴴ * gammaProd w).trace =
      ((gammaProd (v ∘ Fin.succ))ᴴ * gammaContraction (v 0) w).trace := by
  let Y := (gammaProd (v ∘ Fin.succ))ᴴ
  let M := gamma (v 0)
  let B := gammaProd w
  have hflip : Y * M = (-1 : ℂ)^k • (M * Y) := by
    have h := congrArg Matrix.conjTranspose
      (gamma_cross_prod_orthogonal (v 0) (v ∘ Fin.succ)
        (fun i => hv (Fin.succ_ne_zero i).symm))
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_smul, Matrix.conjTranspose_mul,
      (gamma_hermitian _).eq, star_pow, star_neg, star_one] at h
    exact h
  have hlast : (-1 : ℂ)^(k + 1) * (Y * (B * M)).trace = -(Y * (M * B)).trace := by
    rw [pow_succ, mul_neg_one, neg_mul, ← mul_assoc Y B, Matrix.trace_mul_cycle,
      ← smul_eq_mul, ← Matrix.trace_smul, ← Matrix.smul_mul, ← hflip, mul_assoc]
  rw [gammaProd_succ v, Matrix.conjTranspose_mul, (gamma_hermitian _).eq, mul_assoc]
  have h := congrArg (fun Z : SpinMat n => (Y * Z).trace) (gamma_cross_prod (v 0) w)
  rw [mul_add, Matrix.mul_smul, Matrix.mul_smul, Matrix.trace_add, Matrix.trace_smul,
    Matrix.trace_smul, smul_eq_mul, smul_eq_mul, hlast] at h
  apply mul_left_cancel₀ (two_ne_zero : (2 : ℂ) ≠ 0)
  change (2 : ℂ) * (Y * (M * B)).trace =
    2 * (Y * gammaContraction (v 0) w).trace
  rw [two_mul]
  exact eq_sub_iff_add_eq.mp (by rw [sub_eq_add_neg]; exact h)

/-- Trace in the full spinor representation equals its dimension times the
determinant of pairings. The left inputs need only be pairwise orthogonal. -/
theorem trace_gammaProd_det (v w : Fin k → V n)
    (hv : Pairwise (fun i j => inner ℝ (v i) (v j) = 0)) :
    ((gammaProd v)ᴴ * gammaProd w).trace =
      (Fintype.card (Spin n) : ℂ) *
        (Matrix.of fun i j => (inner ℝ (v i) (w j) : ℂ)).det := by
  induction k with
  | zero => simp [Matrix.det_fin_zero]
  | succ k ih =>
    rw [trace_gammaProd_step v w hv, gammaContraction, Matrix.mul_sum, Matrix.trace_sum,
      Matrix.det_succ_row_zero, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have htail : Pairwise (fun i j : Fin k => inner ℝ (v i.succ) (v j.succ) = 0) :=
      fun _ _ hij => hv ((Fin.succ_injective _).ne hij)
    rw [Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul,
      ih (v ∘ Fin.succ) (w ∘ j.succAbove) htail]
    exact mul_left_comm _ _ _

end SYK
