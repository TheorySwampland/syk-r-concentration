module

public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity

/-! # Real trace pairing, curvature and Bessel estimate for a Hermitian pencil -/

@[expose] public section

noncomputable section

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder

namespace SYK.Gauss

variable {ι σ : Type*} [Fintype ι] [Fintype σ]
abbrev Mat (σ : Type*) := Matrix σ σ ℂ

/-- Real part of the normalized trace, linear over the reals. -/
def tr (A : Mat σ) : ℝ := A.trace.re / (Fintype.card σ : ℝ)

theorem tr_add (A B : Mat σ) : tr (A+B) = tr A + tr B := by
  simp only [tr, trace_add, Complex.add_re, add_div]

theorem tr_sub (A B : Mat σ) : tr (A-B) = tr A - tr B := by
  simp only [tr, trace_sub, Complex.sub_re, sub_div]

theorem tr_smul (a : ℝ) (A : Mat σ) : tr (a • A) = a * tr A := by
  simp only [tr, trace_smul, Complex.smul_re, smul_eq_mul, mul_div_assoc]

theorem tr_sum (A : ι → Mat σ) : tr (∑ i, A i) = ∑ i, tr (A i) := by
  simp only [tr, trace_sum, Complex.re_sum, Finset.sum_div]

theorem tr_comm (A B : Mat σ) : tr (A*B) = tr (B*A) := by
  unfold tr
  rw [trace_mul_comm]

theorem tr_cycle (A B C : Mat σ) : tr (A*B*C) = tr (C*A*B) := by
  unfold tr
  rw [trace_mul_cycle]

theorem tr_square_nonneg {A : Mat σ} (hA : A.IsHermitian) : 0 ≤ tr (A*A) := by
  have h := (Matrix.posSemidef_conjTranspose_mul_self A).trace_nonneg
  rw [hA.eq] at h
  exact div_nonneg (Complex.nonneg_iff.mp h).1 (Nat.cast_nonneg _)

/-- The coefficients already include the normalization from the Hamiltonian. -/
def lin (A : ι → Mat σ) (x : ι → ℝ) : Mat σ := ∑ i, x i • A i

theorem lin_hermitian {A : ι → Mat σ} (hA : ∀ i, (A i).IsHermitian) (x : ι → ℝ) :
    (lin A x).IsHermitian := by
  rw [lin, Matrix.IsHermitian, Matrix.conjTranspose_sum]
  exact Finset.sum_congr rfl fun i _ ↦ ((hA i).smul (show IsSelfAdjoint (x i) from rfl)).eq

theorem tr_lin_mul (A : ι → Mat σ) (x : ι → ℝ) (B : Mat σ) :
    tr (lin A x * B) = ∑ i, x i * tr (A i * B) := by
  rw [lin, Matrix.sum_mul, tr_sum]
  exact Finset.sum_congr rfl fun i _ ↦ by rw [Matrix.smul_mul, tr_smul]

variable [DecidableEq ι]

theorem tr_mul_lin {A : ι → Mat σ} {k : ℝ}
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0) (x : ι → ℝ) (i : ι) :
    tr (A i * lin A x) = x i * k := by
  rw [tr_comm, tr_lin_mul]
  simp [hg, mul_ite]

theorem tr_lin_sq {A : ι → Mat σ} {k : ℝ}
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0) (x : ι → ℝ) :
    tr (lin A x * lin A x) = k * ∑ i, x i ^ 2 := by
  rw [tr_lin_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ ↦ by rw [tr_mul_lin hg]; ring

/-- Bessel's inequality by positivity of the residual square. -/
theorem tr_bessel {A : ι → Mat σ} {k : ℝ} (hk : 0 < k)
    (hA : ∀ i, (A i).IsHermitian)
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0) {B : Mat σ}
    (hB : B.IsHermitian) :
    ∑ i, tr (A i * B) ^ 2 ≤ k * tr (B*B) := by
  let x : ι → ℝ := fun i ↦ tr (A i * B)
  have hc : tr (lin A x * B) = ∑ i, x i ^ 2 := by
    rw [tr_lin_mul]
    simp only [x, sq]
  have hp := tr_square_nonneg ((hB.smul (show IsSelfAdjoint k from rfl)).sub
    (lin_hermitian hA x))
  simp only [sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul, tr_sub, tr_smul] at hp
  rw [tr_comm B (lin A x), hc, tr_lin_sq hg] at hp
  change (∑ i, x i ^ 2) ≤ _
  apply (mul_le_mul_iff_right₀ hk).mp
  linarith only [hp]

variable [DecidableEq σ]

/-- Fourth trace and its coordinate derivative divided by four. -/
def quartic (A : ι → Mat σ) (x : ι → ℝ) : ℝ := tr (lin A x ^ 4)
def current (A : ι → Mat σ) (i : ι) (x : ι → ℝ) : ℝ := tr (A i * lin A x ^ 3)
def sixth (A : ι → Mat σ) (x : ι → ℝ) : ℝ := tr (lin A x ^ 6)

/-- The derivative of the current in its own coordinate. -/
def curvature (A : ι → Mat σ) (i : ι) (x : ι → ℝ) : ℝ :=
  let H := lin A x
  tr (A i * ((A i*H + H*A i)*H + (H*H)*A i))

omit [DecidableEq ι] in
theorem quartic_eq_sum (A : ι → Mat σ) (x : ι → ℝ) :
    quartic A x = ∑ i, x i * current A i x := by
  unfold quartic current
  rw [pow_succ', tr_lin_mul]

theorem current_sum_sq_le {A : ι → Mat σ} {k : ℝ} (hk : 0 < k)
    (hA : ∀ i, (A i).IsHermitian)
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0) (x : ι → ℝ) :
    ∑ i, current A i x ^ 2 ≤ k * sixth A x := by
  have h := tr_bessel hk hA hg ((lin_hermitian hA x).pow 3)
  rw [← pow_add] at h
  exact h

theorem curvature_eq_sum {A : ι → Mat σ} {k : ℝ} {s : ι → ι → ℝ}
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0)
    (hs : ∀ i, A i * A i = k • (1 : Mat σ))
    (hc : ∀ i j, A i * A j * A i = s i j • A j) (i : ι) (x : ι → ℝ) :
    curvature A i x = ∑ j, ((2*k + s i j)*k) * x j ^ 2 := by
  let H := lin A x
  have h1 : tr (A i * (A i * H * H)) = k * (k * ∑ j, x j ^ 2) := by
    rw [← mul_assoc, ← mul_assoc, hs, Matrix.smul_mul, Matrix.smul_mul, Matrix.one_mul,
      tr_smul, tr_lin_sq hg]
  have h3 : tr (A i * (H * H * A i)) = k * (k * ∑ j, x j ^ 2) := by
    rw [← mul_assoc, tr_cycle, hs, Matrix.smul_mul, Matrix.one_mul, tr_smul, tr_lin_sq hg]
  have h2 : tr (A i * (H * A i * H)) = ∑ j, (s i j * k) * x j ^ 2 := by
    rw [← mul_assoc, ← mul_assoc]
    have he : A i * H * A i = lin A (fun j ↦ x j * s i j) := by
      unfold H lin
      rw [Matrix.mul_sum, Matrix.sum_mul]
      exact Finset.sum_congr rfl fun j _ ↦ by
        rw [Matrix.mul_smul, Matrix.smul_mul, hc, smul_smul]
    rw [he, tr_lin_mul]
    exact Finset.sum_congr rfl fun j _ ↦ by
      rw [tr_mul_lin hg]
      ring
  change tr (A i * ((A i*H + H*A i)*H + (H*H)*A i)) = _
  rw [add_mul, mul_add, mul_add, tr_add, tr_add, h1, h2, h3]
  simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun j _ ↦ by ring

/-- Coefficients of the centered quadratic fluctuation of the divergence. -/
def divWeight (k : ℝ) (s : ι → ι → ℝ) (j : ι) : ℝ := ∑ i, (2*k + s i j)*k

theorem sum_curvature {A : ι → Mat σ} {k : ℝ} {s : ι → ι → ℝ}
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0)
    (hs : ∀ i, A i * A i = k • (1 : Mat σ))
    (hc : ∀ i j, A i * A j * A i = s i j • A j) (x : ι → ℝ) :
    ∑ i, curvature A i x = ∑ j, divWeight k s j * x j ^ 2 := by
  simp_rw [curvature_eq_sum hg hs hc]
  rw [Finset.sum_comm]
  simp only [divWeight, Finset.sum_mul]

omit [DecidableEq ι] in
theorem sum_sq_divWeight {k : ℝ} {s : ι → ι → ℝ} (hk : 0 < k)
    (hn : (Fintype.card ι : ℝ) * k = 1) (hs : ∀ i j, |s i j| ≤ k) :
    (∑ j, divWeight k s j ^ 2) ≤ 9*k := by
  have hj (j : ι) : |divWeight k s j| ≤ 3*k := by
    unfold divWeight
    calc
      _ ≤ ∑ i, |(2*k + s i j)*k| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _i : ι, (3*k)*k := by
        refine Finset.sum_le_sum fun i _ ↦ ?_
        rw [abs_mul, abs_of_pos hk]
        apply mul_le_mul_of_nonneg_right _ hk.le
        have h := abs_le.mp (hs i j)
        rw [abs_le]
        constructor <;> linarith
      _ = 3*k := by
        rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
        calc
          _ = ((Fintype.card ι : ℝ)*k) * (3*k) := by ring
          _ = 3*k := by rw [hn, one_mul]
  calc
    _ ≤ ∑ _j : ι, (3*k)^2 := by
      refine Finset.sum_le_sum fun j _ ↦ ?_
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (hj j) 2
    _ = 9*k := by
      rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
      calc
        _ = ((Fintype.card ι : ℝ)*k) * (9*k) := by ring
        _ = 9*k := by rw [hn, one_mul]

end SYK.Gauss
