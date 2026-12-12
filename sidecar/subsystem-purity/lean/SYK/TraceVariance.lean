module

public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity
public import SYK.GaussianTrace
public import Mathlib.Analysis.Matrix.Normed
public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Linear
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import SYK.EmptyBand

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

end

/-!
## Integrability and coordinate derivatives of the Gaussian trace pencil

All finite moments here follow entry by entry. Differentiation keeps the
matrix order intact, including the middle term in the cubic derivative.
-/


noncomputable section

open Matrix MeasureTheory
open scoped BigOperators

namespace SYK.Gauss

variable {ι σ : Type*} [Fintype ι] [Fintype σ]

/-- Entrywise finite moments under the independent Gaussian law. -/
def EntryMoments (F : (ι → ℝ) → Mat σ) : Prop :=
  ∀ a b, Moments (fun x ↦ F x a b)

theorem EntryMoments.const (A : Mat σ) : EntryMoments (fun _ : ι → ℝ ↦ A) :=
  fun a b ↦ Moments.const (A a b)

theorem EntryMoments.add {F G : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (hg : EntryMoments G) : EntryMoments (fun x ↦ F x + G x) :=
  fun a b ↦ (hf a b).add (hg a b)

theorem EntryMoments.mul {F G : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (hg : EntryMoments G) : EntryMoments (fun x ↦ F x * G x) := by
  intro a b
  simp only [Matrix.mul_apply]
  exact Moments.sum (F := fun i x ↦ F x a i * G x i b) fun i ↦ (hf a i).mul (hg i b)

theorem EntryMoments.pow [DecidableEq σ] {F : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (k : ℕ) : EntryMoments (fun x ↦ F x ^ k) := by
  induction k with
  | zero => simpa using (EntryMoments.const (ι := ι) (1 : Mat σ))
  | succ k ih => simpa only [pow_succ] using ih.mul hf

theorem EntryMoments.trace {F : (ι → ℝ) → Mat σ} (hf : EntryMoments F) :
    Moments (fun x ↦ tr (F x)) := by
  have he : Moments (fun x ↦ Matrix.trace (F x)) :=
    Moments.sum (F := fun i x ↦ F x i i) fun i ↦ hf i i
  simp only [tr, div_eq_mul_inv]
  exact he.re.mul (Moments.const _)

theorem lin_moments (A : ι → Mat σ) : EntryMoments (lin A) := by
  intro a b
  simp only [lin, Matrix.sum_apply, Matrix.smul_apply, Complex.real_smul]
  exact Moments.sum (F := fun i (x : ι → ℝ) ↦ (x i : ℂ) * A i a b)
    fun i ↦ (Moments.coord i).ofReal.mul (Moments.const _)

variable [DecidableEq σ]

theorem quartic_moments (A : ι → Mat σ) : Moments (quartic A) :=
  ((lin_moments A).pow 4).trace

theorem sixth_moments (A : ι → Mat σ) : Moments (sixth A) :=
  ((lin_moments A).pow 6).trace

theorem current_moments (A : ι → Mat σ) (i : ι) : Moments (current A i) :=
  ((EntryMoments.const (A i)).mul ((lin_moments A).pow 3)).trace

theorem curvature_moments (A : ι → Mat σ) (i : ι) : Moments (curvature A i) := by
  let hH := lin_moments A
  let ha := EntryMoments.const (ι := ι) (A i)
  exact (ha.mul ((((ha.mul hH).add (hH.mul ha)).mul hH).add ((hH.mul hH).mul ha))).trace

section Derivative

open scoped Matrix.Norms.Operator

theorem hasDerivAt_tr {F : ℝ → Mat σ} {B : Mat σ} {t : ℝ} (h : HasDerivAt F B t) :
    HasDerivAt (fun s ↦ tr (F s)) (tr B) t := by
  let L : Mat σ →L[ℝ] ℝ := Complex.reCLM.comp
    (Matrix.traceLinearMap σ ℝ ℂ).toContinuousLinearMap
  exact (L.hasFDerivAt.comp_hasDerivAt t h).div_const (Fintype.card σ : ℝ)

variable [DecidableEq ι]

theorem hasDerivAt_lin (A : ι → Mat σ) (i : ι) (x : ι → ℝ) (t : ℝ) :
    HasDerivAt (fun s ↦ lin A (Function.update x i s)) (A i) t := by
  have he : (fun s ↦ lin A (Function.update x i s)) =
      (fun s ↦ s • A i + ∑ j ∈ Finset.univ.erase i, x j • A j) := by
    funext s
    rw [lin, ← Finset.add_sum_erase _ _ (Finset.mem_univ i), Function.update_self]
    exact congrArg ((s • A i) + ·) (Finset.sum_congr rfl fun j hj ↦ by
      rw [Function.update_of_ne (Finset.mem_erase.mp hj).1])
  rw [he]
  have hd := ((hasDerivAt_id' t).smul_const (A i)).add_const
    (∑ j ∈ Finset.univ.erase i, x j • A j)
  rw [one_smul] at hd
  exact hd

theorem partial_current (A : ι → Mat σ) (i : ι) :
    Partial i (current A i) (curvature A i) := by
  intro x t
  have h := hasDerivAt_lin A i x t
  have hd := hasDerivAt_tr (((h.mul h).mul h).const_mul (A i))
  simpa only [current, curvature, pow_succ, pow_zero, one_mul, Pi.mul_apply] using hd

private theorem tr_four_derivative (H V : Mat σ) :
    tr (((V * H + H * V) * H + H * H * V) * H + H * H * H * V) =
      4 * tr (V * H ^ 3) := by
  have h1 : tr (H * V * H * H) = tr (V * H ^ 3) := by
    simp only [mul_assoc]
    rw [tr_comm H]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h2 : tr (H * H * V * H) = tr (V * H ^ 3) := by
    rw [tr_cycle, tr_comm]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h3 : tr (H * H * H * V) = tr (V * H ^ 3) := by
    rw [tr_comm]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h0 : tr (V * H * H * H) = tr (V * H ^ 3) := by
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  simp only [add_mul, tr_add, h0, h1, h2, h3]
  ring

theorem partial_quartic (A : ι → Mat σ) (i : ι) :
    Partial i (quartic A) (fun x ↦ 4 * current A i x) := by
  intro x t
  have h := hasDerivAt_lin A i x t
  have hd := hasDerivAt_tr (((h.mul h).mul h).mul h)
  simp only [Pi.mul_apply] at hd
  rw [tr_four_derivative] at hd
  simpa only [quartic, current, pow_succ, pow_zero, one_mul, Pi.mul_apply] using hd

end Derivative

end SYK.Gauss

end

/-!
## A fourth-trace variance bound by one Gaussian integration by parts

Let `Vᵢ` be trace-orthogonal scaled Hermitian involutions with `Vᵢ² = k I`,
`k = 1 / M`. For `H = ∑ xᵢ Vᵢ` put `F = τ(H⁴)`, `Pᵢ = τ(Vᵢ H³)`,
`R = F − EF`. Then `∂ᵢ F = 4Pᵢ`. Gaussian integration by parts gives

    E R² = E Q R + 4 E ∑ Pᵢ²,

where `Q` is a centered diagonal quadratic form obtained from `∑ ∂ᵢ Pᵢ`.
Conjugation of each `Vⱼ` by `Vᵢ` must equal a scalar times `Vⱼ`. This is the
hypothesis that makes the quadratic form diagonal. Its variance is at most
`18k`, and Bessel bounds `∑ Pᵢ²` by `k τ(H⁶)`.
-/


noncomputable section
open Matrix MeasureTheory
open scoped BigOperators

namespace SYK.Gauss

variable {ι σ : Type*} [Fintype ι] [Fintype σ] [DecidableEq ι] [DecidableEq σ]

/-- Exact identity for the uncentered divergence and any fixed centering constant. -/
theorem integral_quartic_balance (A : ι → Mat σ) (d : ℝ) :
    (∫ x, quartic A x * (quartic A x - d) ∂law ι) =
      ∫ x, (∑ i, curvature A i x) * (quartic A x - d) +
        4 * (∑ i, current A i x ^ 2) ∂law ι := by
  let R := fun x ↦ quartic A x - d
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hd (i : ι) : Partial i R (fun x ↦ 4 * current A i x) :=
    fun x t ↦ (partial_quartic A i x t).sub_const d
  let L := fun (i : ι) (x : ι → ℝ) ↦ x i * (current A i x * R x)
  let U := fun (i : ι) (x : ι → ℝ) ↦ curvature A i x * R x + current A i x * (4 * current A i x)
  have hl (i : ι) : Integrable (L i) (law ι) :=
    ((Moments.coord i).mul ((current_moments A i).mul hR)).integrable
  have hu (i : ι) : Integrable (U i) (law ι) :=
    (((curvature_moments A i).mul hR).add
      ((current_moments A i).mul ((Moments.const 4).mul (current_moments A i)))).integrable
  calc
    _ = ∫ x, ∑ i, L i x ∂law ι := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        change quartic A x * R x = _
        conv_lhs => lhs; rw [quartic_eq_sum]
        simp only [L, Finset.sum_mul, mul_assoc]
    _ = ∫ x, ∑ i, U i x ∂law ι := by
      rw [integral_finsetSum _ (fun i _ ↦ hl i), integral_finsetSum _ (fun i _ ↦ hu i)]
      exact Finset.sum_congr rfl fun i _ ↦ integral_coord_mul
        ((partial_current A i).mul (hd i)) (hl i) (hu i)
    _ = _ := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        change (∑ i, U i x) = (∑ i, curvature A i x) * R x + 4 * (∑ i, current A i x ^ 2)
        rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ ↦ by dsimp only [U]; ring

/-- Center the diagonal quadratic form exactly. -/
theorem integral_quartic_centered {A : ι → Mat σ} {w : ι → ℝ}
    (hc : ∀ x, ∑ i, curvature A i x = ∑ j, w j * x j ^ 2)
    {d : ℝ} (hd : (∫ x, quartic A x ∂law ι) = d) :
    (∫ x, (quartic A x - d)^2 ∂law ι) =
      (∫ x, diagQuad w x * (quartic A x - d) ∂law ι) +
      4 * (∫ x, ∑ i, current A i x ^ 2 ∂law ι) := by
  let R := fun x ↦ quartic A x - d
  let P := fun x ↦ ∑ i, current A i x ^ 2
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hP : Moments P := Moments.sum (F := fun i x ↦ current A i x ^ 2)
    fun i ↦ (current_moments A i).pow 2
  have hzero : (∫ x, R x ∂law ι) = 0 := by
    unfold R
    rw [integral_sub (quartic_moments A).integrable (integrable_const d), hd, integral_const,
      probReal_univ, one_smul, sub_self]
  have hq := ((diagQuad_moments w).mul hR).integrable
  have hF := ((quartic_moments A).mul hR).integrable
  have hleft : (∫ x, quartic A x * R x ∂law ι) =
      (∫ x, (quartic A x - d)^2 ∂law ι) := by
    have he (x) : (quartic A x - d)^2 = quartic A x * R x - d * R x := by
      unfold R
      ring
    rw [show (fun x ↦ (quartic A x - d)^2) = _ from funext he,
      integral_sub hF (hR.integrable.const_mul d), integral_const_mul, hzero, mul_zero, sub_zero]
  rw [← hleft]
  calc
    _ = ∫ x, (∑ i, curvature A i x) * R x + 4 * P x ∂law ι :=
      integral_quartic_balance A d
    _ = ∫ x, (diagQuad w x * R x + (∑ j, w j) * R x) + 4 * P x ∂law ι := by
      apply integral_congr_ae
      exact ae_of_all _ fun x ↦ by
        have hQ : diagQuad w x + (∑ j, w j) = ∑ j, w j * x j ^ 2 := by
          simp only [diagQuad, mul_sub, mul_one, Finset.sum_sub_distrib, sub_add_cancel]
        change (∑ i, curvature A i x) * R x + 4 * P x =
          (diagQuad w x * R x + (∑ j, w j) * R x) + 4 * P x
        rw [hc, ← hQ, add_mul]
    _ = _ := by
      have hi : Integrable (fun x ↦ diagQuad w x * R x + (∑ j, w j)*R x) (law ι) :=
        hq.add (hR.integrable.const_mul _)
      change (∫ x, (diagQuad w x * R x + (∑ j, w j) * R x) + 4 * P x ∂law ι) =
        (∫ x, diagQuad w x * R x ∂law ι) + 4 * (∫ x, P x ∂law ι)
      rw [integral_add hi (hP.integrable.const_mul 4),
        integral_add hq (hR.integrable.const_mul (∑ j, w j)), integral_const_mul,
        integral_const_mul, hzero, mul_zero, add_zero]

/-- Explicit finite-size variance estimate. The original `240/M` follows by weakening
`138/M`, with no change to the model or to the sixth-moment assumption. -/
theorem quartic_variance {A : ι → Mat σ} {k : ℝ} {s : ι → ι → ℝ}
    (hk : 0 < k) (hn : (Fintype.card ι : ℝ) * k = 1)
    (hA : ∀ i, (A i).IsHermitian)
    (hg : ∀ i j, tr (A i * A j) = if i = j then k else 0)
    (hs : ∀ i, A i * A i = k • (1 : Mat σ))
    (hc : ∀ i j, A i * A j * A i = s i j • A j) (habs : ∀ i j, |s i j| ≤ k)
    (h₆ : (∫ x, sixth A x ∂law ι) ≤ 15) :
    MeanSquareBound (law ι) (quartic A) (∫ x, quartic A x ∂law ι) (138*k) := by
  let w := divWeight k s
  let d := ∫ x, quartic A x ∂law ι
  let R := fun x ↦ quartic A x - d
  let P := fun x ↦ ∑ i, current A i x ^ 2
  have hQ := diagQuad_moments w
  have hR : Moments R := (quartic_moments A).sub (Moments.const d)
  have hP : Moments P := Moments.sum (F := fun i x ↦ current A i x ^ 2)
    fun i ↦ (current_moments A i).pow 2
  have hp : (∫ x, P x ∂law ι) ≤ 15*k := by
    calc
      _ ≤ ∫ x, k * sixth A x ∂law ι := integral_mono hP.integrable
        ((sixth_moments A).integrable.const_mul k) (fun x ↦ current_sum_sq_le hk hA hg x)
      _ ≤ 15*k := by
        rw [integral_const_mul, mul_comm 15]
        exact mul_le_mul_of_nonneg_left h₆ hk.le
  have hq : (∫ x, diagQuad w x ^ 2 ∂law ι) ≤ 18*k := by
    rw [integral_sq_diagQuad]
    have hs' : (∑ j, w j ^ 2) ≤ 9*k := sum_sq_divWeight hk hn habs
    linarith only [hs']
  have he : (∫ x, R x ^ 2 ∂law ι) = (∫ x, diagQuad w x * R x ∂law ι) +
      4 * (∫ x, P x ∂law ι) :=
    integral_quartic_centered (A := A) (w := w) (sum_curvature hg hs hc) rfl
  have hqr : 0 ≤ ∫ x, (diagQuad w x ^ 2 + R x ^ 2) - 2 * (diagQuad w x * R x) ∂law ι :=
    integral_nonneg fun x ↦ by
      change 0 ≤ (diagQuad w x ^ 2 + R x ^ 2) - 2 * (diagQuad w x * R x)
      nlinarith only [sq_nonneg (diagQuad w x - R x)]
  have hi : Integrable (fun x ↦ diagQuad w x ^ 2 + R x ^ 2) (law ι) :=
    (hQ.pow 2).integrable.add (hR.pow 2).integrable
  rw [integral_sub hi ((hQ.mul hR).integrable.const_mul 2),
    integral_add (hQ.pow 2).integrable (hR.pow 2).integrable, integral_const_mul] at hqr
  refine ⟨(hR.pow 2).integrable, ?_⟩
  change (∫ x, R x ^ 2 ∂law ι) ≤ 138*k
  linarith only [hp, hq, he, hqr]

end SYK.Gauss
