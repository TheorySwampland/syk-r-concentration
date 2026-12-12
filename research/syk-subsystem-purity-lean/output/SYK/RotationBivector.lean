module

public import SYK.RotationForm
public import SYK.MomentMeasurement
public import SYK.Word
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Directional variance controls the two-slot error (draft)

This file is intentionally outside the build graph until a separate check.
The variance hypothesis used here is homogeneous and is made on the exact
orthogonal-complement coordinates in the assertion. There is no assertion
that an arbitrary input state already has small directional variances.
-/

@[expose] public section
noncomputable section

open ResearchAtlas.Foundation.SYK Matrix
open scoped Matrix MatrixOrder ComplexOrder

namespace SYK

namespace Measurement

variable {σ ι : Type*} [Fintype σ] [DecidableEq σ]

/-- The real covariance with a fixed right observable. -/
def rightCov (ρ A : Matrix σ σ ℂ) : Matrix σ σ ℂ →ₗ[ℝ] ℝ where
  toFun X := mean ρ (X * A) - mean ρ X * mean ρ A
  map_add' X Y := by rw [add_mul, map_add, map_add, add_mul]; ring
  map_smul' r X := by
    simp only [smul_mul_assoc, map_smul, smul_eq_mul, RingHom.id_apply]
    ring

theorem rightCov_apply (ρ A X : Matrix σ σ ℂ) :
    rightCov ρ A X = mean ρ (X * A) - mean ρ X * mean ρ A := rfl

theorem mean_adjoint {ρ : Matrix σ σ ℂ} (hρ : ρ.PosSemidef) (Y : Matrix σ σ ℂ) :
    mean ρ Yᴴ = mean ρ Y := by
  rw [mean_apply, mean_apply, trace_mul_comm ρ, ← hρ.isHermitian.eq,
    ← conjTranspose_mul, trace_conjTranspose, Complex.star_def, Complex.conj_re,
    hρ.isHermitian.eq]

/-- Variance domination by the positive square of the centered input
minus its regression coefficient times the unitary test. -/
theorem rightCov_sq_le_variance {ρ A X : Matrix σ σ ℂ}
    (hρ : ρ.PosSemidef) (ht : ρ.trace = 1) (hA : Aᴴ * A = 1)
    (hX : X.IsHermitian) :
    (rightCov ρ A X)^2 ≤ variance ρ X := by
  let B := X - mean ρ X • (1 : Matrix σ σ ℂ)
  let t := rightCov ρ A X
  have hB : Bᴴ = B := by
    rw [show B = X - mean ρ X • (1 : Matrix σ σ ℂ) from rfl, conjTranspose_sub,
      hX.eq, conjTranspose_smul, conjTranspose_one, star_trivial]
  have hcross : mean ρ (B * A) = t := by
    unfold B t
    rw [sub_mul, Matrix.smul_mul, Matrix.one_mul, map_sub, map_smul, smul_eq_mul,
      rightCov_apply]
  have hcross' : mean ρ (Aᴴ * B) = t := by
    have h := mean_adjoint hρ (B * A)
    rwa [conjTranspose_mul, hB, hcross] at h
  have hb : mean ρ (B * B) = variance ρ X := by
    simp only [B, variance, sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.one_mul, Matrix.mul_one, map_sub, map_smul, smul_eq_mul, mean_one ht]
    ring
  have hpos := mean_nonneg hρ (posSemidef_conjTranspose_mul_self (B - t • A)).nonneg
  have hexp : (B - t • A)ᴴ * (B - t • A) =
      B * B - t • (B * A) - t • (Aᴴ * B) + t^2 • (1 : Matrix σ σ ℂ) := by
    rw [conjTranspose_sub, hB, conjTranspose_smul, star_trivial]
    simp only [sub_mul, mul_sub, Matrix.mul_smul, Matrix.smul_mul, hA, smul_smul, sq]
    abel
  rw [hexp] at hpos
  simp only [map_add, map_sub, map_smul, smul_eq_mul, hb, hcross, hcross',
    mean_one ht, mul_one] at hpos
  change t ^ 2 ≤ variance ρ X
  nlinarith only [hpos]

/-- Test the variance bound with the coefficient vector itself. This
avoids an auxiliary choice of a normalized maximizer. -/
theorem sum_rightCov_sq_le [Fintype ι] {ρ A : Matrix σ σ ℂ}
    (hρ : ρ.PosSemidef) (ht : ρ.trace = 1) (hA : Aᴴ * A = 1)
    (Q : ι → Matrix σ σ ℂ) (hQ : ∀ i, (Q i).IsHermitian)
    {c : ℝ} (hc : 0 ≤ c)
    (hvar : ∀ b : ι → ℝ, variance ρ (∑ i, b i • Q i) ≤ c * ∑ i, (b i)^2) :
    ∑ i, (rightCov ρ A (Q i))^2 ≤ c := by
  let v := fun i => rightCov ρ A (Q i)
  let T := ∑ i, v i • Q i
  have hT : T.IsHermitian := by
    unfold T
    rw [Matrix.IsHermitian, Matrix.conjTranspose_sum]
    exact Finset.sum_congr rfl fun i _ =>
      ((hQ i).smul (show IsSelfAdjoint (v i) from rfl)).eq
  have hval : rightCov ρ A T = ∑ i, v i ^ 2 := by
    simp only [T, map_sum, map_smul, smul_eq_mul, sq, v]
  have h := (rightCov_sq_le_variance hρ ht hA hT).trans (hvar v)
  rw [hval, sq] at h
  change (∑ i, v i^2) ≤ c
  by_cases hp : 0 < ∑ i, v i ^ 2
  · exact (mul_le_mul_iff_of_pos_right hp).mp h
  · exact (not_lt.mp hp).trans hc

end Measurement

open Measurement

variable {n k : ℕ}

/-- The Hermitian two-letter term for mutually perpendicular directions. -/
def quadraticLetter (x y : V n) : SpinMat n := Complex.I • (gamma x * gamma y)

theorem quadraticLetter_neg {x y : V n} (h : inner ℝ x y = 0) :
    quadraticLetter x y = -quadraticLetter y x := by
  rw [quadraticLetter, quadraticLetter, gamma_anticommute h, smul_neg]

theorem quadraticLetter_hermitian {x y : V n} (h : inner ℝ x y = 0) :
    (quadraticLetter x y).IsHermitian := by
  rw [quadraticLetter, IsHermitian, conjTranspose_smul, conjTranspose_mul,
    (gamma_hermitian _).eq, (gamma_hermitian _).eq, Complex.star_def, Complex.conj_I,
    gamma_anticommute (show inner ℝ y x = 0 by rw [real_inner_comm, h]), neg_smul,
    smul_neg, neg_neg]

/-- Ordered tail with the Hermitian phase from the original angular form. -/
def angularTail (K : Fin k → V n) : SpinMat n :=
  Complex.I ^ (k / 2) • gammaProd K

theorem angularTail_unitary {K : Fin k → V n} (hK : Orthonormal ℝ K) :
    (angularTail K)ᴴ * angularTail K = 1 := by
  have hu : (gammaProd K)ᴴ * gammaProd K = 1 := by
    rw [gammaProd, List.ofFn_eq_map]
    exact list_prod_unitary (gamma ∘ K) (fun _ => gamma_hermitian _)
      (fun i => gamma_sq_one (hK.1 i)) _
  rw [angularTail, conjTranspose_smul, Matrix.smul_mul, Matrix.mul_smul, hu,
    smul_smul, star_pow, ← mul_pow, Complex.star_def, Complex.conj_I, neg_mul,
    Complex.I_mul_I, neg_neg, one_pow, one_smul]

variable {ι : Type*} [Fintype ι] [LinearOrder ι]

def slotUpperQuadratic (E : ι → V n) (p : ι × ι) : SpinMat n :=
  if p.1 < p.2 then quadraticLetter (E p.1) (E p.2) else 0

def quadraticResidual (ρ A : SpinMat n) (E : ι → V n) (i j : ι) : ℝ :=
  if i = j then 0 else rightCov ρ A (quadraticLetter (E i) (E j))

/-- If the homogeneous unscaled variance constant is `2n δ`, the
Frobenius square is at most `2 (2n) δ`. The factor of two is exact. -/
theorem quadraticResidual_frob_le {ρ A : SpinMat n}
    (hρ : ρ.PosSemidef) (ht : ρ.trace = 1) (hA : Aᴴ * A = 1)
    {E : ι → V n} (he : Orthonormal ℝ E)
    {c : ℝ} (hc : 0 ≤ c)
    (hvar : ∀ b : ι × ι → ℝ, variance ρ (∑ p, b p • slotUpperQuadratic E p) ≤
      c * ∑ p, (b p)^2) :
    ∑ i, ∑ j, quadraticResidual ρ A E i j ^ 2 ≤ 2 * c := by
  let U := fun p => rightCov ρ A (slotUpperQuadratic E p)
  have hQ (p : ι × ι) : (slotUpperQuadratic E p).IsHermitian := by
    unfold slotUpperQuadratic
    split
    · next h => exact quadraticLetter_hermitian (he.2 h.ne)
    · exact Matrix.isHermitian_zero
  have hU : (∑ p, U p ^ 2) ≤ c := sum_rightCov_sq_le hρ ht hA _ hQ hc hvar
  have hpair (i j : ι) : quadraticResidual ρ A E i j ^ 2 = U (i,j)^2 + U (j,i)^2 := by
    rcases lt_trichotomy i j with h | h | h
    · simp [quadraticResidual, U, slotUpperQuadratic, h.ne, h, h.not_gt]
    · subst j
      simp [quadraticResidual, U, slotUpperQuadratic]
    · simp only [quadraticResidual, ite_eq_right h.ne', U, slotUpperQuadratic, ite_eq_left h,
        ite_eq_right h.not_gt]
      rw [quadraticLetter_neg (he.2 h.ne'), map_neg, neg_sq, map_zero, zero_pow (by decide),
        zero_add]
  suffices (∑ i, ∑ j, quadraticResidual ρ A E i j ^ 2) = 2 * ∑ p, U p ^ 2 by
    exact this.le.trans (mul_le_mul_of_nonneg_left hU zero_le_two)
  simp only [hpair, Finset.sum_add_distrib, two_mul, Fintype.sum_prod_type]
  congr 1
  exact Finset.sum_comm


/-- Put the two free arguments at the front, as in `F_{jiK}`. -/
def prependPair (x y : V n) (K : Fin k → V n) : Fin (k + 2) → V n :=
  Fin.cons x (Fin.cons y K)

theorem orthogonal_prepend {x : V n} {K : Fin k → V n}
    (hK : Pairwise (fun i j => inner ℝ (K i) (K j) = 0))
    (hx : ∀ j, inner ℝ x (K j) = 0) :
    Pairwise (fun i j => inner ℝ ((Fin.cons x K : Fin (k + 1) → V n) i)
      ((Fin.cons x K : Fin (k + 1) → V n) j) = 0) := by
  intro i j hij
  cases i using Fin.cases <;> cases j using Fin.cases
  · exact (hij rfl).elim
  · next j => simpa using hx j
  · next i => rw [real_inner_comm]; simpa using hx i
  · simp only [Fin.cons_succ]
    exact hK (fun he => hij (congrArg Fin.succ he))

theorem orthogonal_prependPair {x y : V n} {K : Fin k → V n}
    (hK : Pairwise (fun i j => inner ℝ (K i) (K j) = 0))
    (hx : ∀ j, inner ℝ x (K j) = 0) (hy : ∀ j, inner ℝ y (K j) = 0)
    (hxy : inner ℝ x y = 0) :
    Pairwise (fun i j => inner ℝ (prependPair x y K i) (prependPair x y K j) = 0) := by
  refine orthogonal_prepend (orthogonal_prepend hK hy) ?_
  intro j
  cases j using Fin.cases
  · simpa using hxy
  · next j => simpa using hx j

theorem gammaProd_prepend (x : V n) (K : Fin k → V n) :
    gammaProd (Fin.cons x K : Fin (k + 1) → V n) = gamma x * gammaProd K := by
  have h : (Fin.cons x K : Fin (k + 1) → V n) ∘ Fin.succ = K := by
    funext i
    simp
  rw [gammaProd_succ, Fin.cons_zero, h]

theorem gammaProd_prependPair (x y : V n) (K : Fin k → V n) :
    gammaProd (prependPair x y K) = gamma x * gamma y * gammaProd K := by
  rw [prependPair, gammaProd_prepend, gammaProd_prepend, mul_assoc]

theorem angularForm_tail_eq (ρ : SpinMat n) {K : Fin k → V n} (hk : Even k)
    (hK : Pairwise (fun i j => inner ℝ (K i) (K j) = 0)) :
    angularForm ρ k K = mean ρ (angularTail K) := by
  rw [angularForm_of_orthogonal ρ hK, ite_eq_left hk, angularTail, mean_apply,
    Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul]

theorem angularForm_prependPair (ρ : SpinMat n) {x y : V n} {K : Fin k → V n} (hk : Even k)
    (hK : Pairwise (fun i j => inner ℝ (K i) (K j) = 0))
    (hx : ∀ j, inner ℝ x (K j) = 0) (hy : ∀ j, inner ℝ y (K j) = 0)
    (hxy : inner ℝ x y = 0) :
    angularForm ρ (k + 2) (prependPair x y K) =
      mean ρ (quadraticLetter x y * angularTail K) := by
  have hd : (k + 2) / 2 = k / 2 + 1 := by omega
  rw [angularForm_of_orthogonal ρ (orthogonal_prependPair hK hx hy hxy),
    ite_eq_left (hk.add even_two), gammaProd_prependPair, hd, pow_succ',
    mean_apply, quadraticLetter, angularTail]
  simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.trace_smul, smul_eq_mul]
  rw [mul_comm Complex.I (Complex.I ^ (k/2))]

theorem angularForm_pair (ρ : SpinMat n) {x y : V n} (hxy : inner ℝ x y = 0) :
    angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n)) = mean ρ (quadraticLetter x y) := by
  have he : Pairwise (fun i j : Fin 0 => inner ℝ (0 : V n) (0 : V n) = 0) :=
    by intro i; exact Fin.elim0 i
  have h := angularForm_prependPair ρ (K := (0 : Fin 0 → V n)) (by decide : Even (0 : ℕ)) he
    (fun i => Fin.elim0 i) (fun i => Fin.elim0 i) hxy
  simpa only [angularTail, Nat.zero_div, pow_zero, gammaProd_zero, one_smul, mul_one] using h

theorem angularForm_repeated (ρ : SpinMat n) (x : V n) (K : Fin k → V n) :
    angularForm ρ (k + 2) (prependPair x x K) = 0 := by
  apply (angularForm ρ (k + 2)).map_eq_zero_of_eq _ (i := (0 : Fin (k+2)))
    (j := Fin.succ (0 : Fin (k+1)))
  · simp [prependPair]
  · exact (Fin.succ_ne_zero _).symm

def slotResidual (ρ : SpinMat n) (K : Fin k → V n) (x y : V n) : ℝ :=
  angularForm ρ (k + 2) (prependPair x y K) -
    angularForm ρ k K * angularForm ρ 2 (prependPair x y (0 : Fin 0 → V n))

/-- The residual of angular (6), with the two slots already moved to
the front. Its diagonal is zero by alternation, rather than by a trace
identity for the square of a generator. -/
theorem quadraticResidual_eq_slotResidual (ρ : SpinMat n)
    {K : Fin k → V n} (hk : Even k) (hK : Orthonormal ℝ K)
    {E : ι → V n} (he : Orthonormal ℝ E)
    (heo : ∀ i j, inner ℝ (E i) (K j) = 0) (i j : ι) :
    quadraticResidual ρ (angularTail K) E i j = slotResidual ρ K (E i) (E j) := by
  by_cases h : i = j
  · subst j
    simp [quadraticResidual, slotResidual, angularForm_repeated]
  · rw [quadraticResidual, ite_eq_right h, rightCov_apply, slotResidual,
      angularForm_prependPair ρ hk hK.2 (heo i) (heo j) (he.2 h),
      angularForm_tail_eq ρ hk hK.2, angularForm_pair ρ (he.2 h), mul_comm (mean ρ _)]

/-- Exact projected Frobenius bound under the homogeneous directional
variance hypothesis. The basis does not need to exhaust the complement. -/
theorem slotResidual_frob_le {ρ : SpinMat n} (hρ : ρ.PosSemidef) (ht : ρ.trace = 1)
    {K : Fin k → V n} (hk : Even k) (hK : Orthonormal ℝ K)
    {E : ι → V n} (he : Orthonormal ℝ E)
    (heo : ∀ i j, inner ℝ (E i) (K j) = 0)
    {δ : ℝ} (hδ : 0 ≤ δ)
    (hvar : ∀ b : ι × ι → ℝ, variance ρ (∑ p, b p • slotUpperQuadratic E p) ≤
      (2 * (n : ℝ) * δ) * ∑ p, (b p)^2) :
    ∑ i, ∑ j, slotResidual ρ K (E i) (E j) ^ 2 ≤ 2 * (2 * (n : ℝ) * δ) := by
  have h := quadraticResidual_frob_le hρ ht (angularTail_unitary hK) he
    (mul_nonneg (mul_nonneg zero_le_two (Nat.cast_nonneg _)) hδ) hvar
  simpa only [quadraticResidual_eq_slotResidual ρ hk hK he heo] using h

end SYK

end

/-!
## Orthonormal changes of two-slot test coordinates (draft)

The minors are indexed by strictly increasing pairs. Zero padding below
the diagonal lets all tests have an ordinary product-domain type. The
norm control is exact for supported coefficient arrays.
-/

noncomputable section
open ResearchAtlas.Foundation.SYK Matrix
open scoped Matrix MatrixOrder ComplexOrder

namespace SYK

open Measurement

variable {n k : ℕ} {ι : Type*} [Fintype ι] [LinearOrder ι]

def coordinateVec (n : ℕ) (i : Fin (2*n)) : V n := EuclideanSpace.single i 1

def minorTwo (x y : V n) (a b : Fin (2*n)) : ℝ := x a * y b - y a * x b

def upperMinorTwo (x y : V n) (p : Fin (2*n) × Fin (2*n)) : ℝ :=
  if p.1 < p.2 then minorTwo x y p.1 p.2 else 0

theorem minorTwo_skew (x y : V n) (a b : Fin (2*n)) :
    minorTwo x y b a = -minorTwo x y a b := by unfold minorTwo; ring

@[simp] theorem minorTwo_self (x y : V n) (a : Fin (2*n)) : minorTwo x y a a = 0 := by
  unfold minorTwo
  ring

/-- A symmetric summand with zero diagonal has exactly twice the
strict-upper-triangular sum. This holds for a vector-valued summand. -/
lemma symm_sum_upper {M : Type*} [AddCommMonoid M] (F : ι → ι → M)
    (hd : ∀ i, F i i = 0) (hs : ∀ i j, F i j = F j i) :
    (∑ i, ∑ j, F i j) = (∑ i, ∑ j, if i < j then F i j else 0) +
      (∑ i, ∑ j, if i < j then F i j else 0) := by
  let U := fun i j => if i < j then F i j else 0
  have he (i j : ι) : F i j = U i j + U j i := by
    rcases lt_trichotomy i j with h | h | h
    · simp [U, h, h.not_gt]
    · subst j
      simp [U, hd]
    · simp [U, h, h.not_gt, hs i j]
  calc
    _ = ∑ i, ∑ j, (U i j + U j i) :=
      Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => he i j
    _ = _ := by
      simp only [Finset.sum_add_distrib]
      exact congrArg ((∑ i, ∑ j, U i j) + ·)
        (Finset.sum_comm (f := fun i j => U j i))

theorem quadraticLetter_expand (x y : V n) :
    quadraticLetter x y = ∑ a, ∑ b, (x a * y b) •
      quadraticLetter (coordinateVec n a) (coordinateVec n b) := by
  rw [quadraticLetter, gamma_eq_sum_real, gamma_eq_sum_real, Fintype.sum_mul_sum,
    Finset.smul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [quadraticLetter, coordinateVec, coordinateVec, gamma_single, gamma_single,
    smul_mul_assoc, mul_smul_comm, smul_smul, smul_comm Complex.I]

theorem quadraticLetter_minor {x y : V n} (hxy : inner ℝ x y = 0) :
    quadraticLetter x y = ∑ p, upperMinorTwo x y p • slotUpperQuadratic (coordinateVec n) p := by
  let F := fun a b => minorTwo x y a b •
    quadraticLetter (coordinateVec n a) (coordinateVec n b)
  have he : Orthonormal ℝ (coordinateVec n) := EuclideanSpace.orthonormal_single
  have hd (i) : F i i = 0 := by simp [F]
  have hs (i j) : F i j = F j i := by
    by_cases h : i = j
    · subst j
      rfl
    · unfold F
      rw [minorTwo_skew x y i j, quadraticLetter_neg (he.2 (Ne.symm h)), neg_smul, smul_neg,
        neg_neg]
  have hsum : ∑ i, ∑ j, F i j = quadraticLetter x y - quadraticLetter y x := by
    rw [quadraticLetter_expand x y, quadraticLetter_expand y x]
    simp only [F, minorTwo, sub_smul, Finset.sum_sub_distrib]
  rw [quadraticLetter_neg (show inner ℝ y x = 0 by rw [real_inner_comm, hxy]),
    sub_neg_eq_add, symm_sum_upper _ hd hs] at hsum
  apply smul_right_injective (SpinMat n) (two_ne_zero : (2 : ℝ) ≠ 0)
  dsimp only
  rw [two_smul ℝ, two_smul ℝ, ← hsum, Fintype.sum_prod_type]
  have hpart : (∑ i, ∑ j, if i < j then F i j else 0) =
      ∑ i, ∑ j, upperMinorTwo x y (i,j) • slotUpperQuadratic (coordinateVec n) (i,j) := by
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    by_cases h : i < j <;> simp [upperMinorTwo, slotUpperQuadratic, F, h]
  rw [hpart]

/-- The real exterior-square identity without a factorial factor. -/
theorem minorTwo_inner (x y z w : V n) :
    ∑ p, upperMinorTwo x y p * upperMinorTwo z w p =
      inner ℝ x z * inner ℝ y w - inner ℝ x w * inner ℝ y z := by
  let F := fun a b => minorTwo x y a b * minorTwo z w a b
  have hd (i) : F i i = 0 := by simp [F]
  have hs (i j) : F i j = F j i := by
    unfold F
    rw [minorTwo_skew x y i j, minorTwo_skew z w i j, neg_mul_neg]
  have hpart : (∑ i, ∑ j, if i < j then F i j else 0) =
      ∑ p, upperMinorTwo x y p * upperMinorTwo z w p := by
    rw [Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    by_cases h : i < j <;> simp [F, upperMinorTwo, h]
  have he : ∀ i j, F i j = x i*z i * (y j*w j) - x i*w i * (y j*z j) -
      y i*z i * (x j*w j) + y i*w i * (x j*z j) := by
    intro i j
    unfold F minorTwo
    ring
  have h := symm_sum_upper F hd hs
  rw [hpart] at h
  simp only [he, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    ← Finset.sum_mul] at h
  simp only [PiLp.inner_apply, Real.inner_apply]
  apply mul_left_cancel₀ (two_ne_zero : (2 : ℝ) ≠ 0)
  rw [two_mul, ← h]
  ring

def minorRows (E : ι → V n) (r : ι × ι) (p : Fin (2*n) × Fin (2*n)) : ℝ :=
  if r.1 < r.2 then upperMinorTwo (E r.1) (E r.2) p else 0

theorem minorRows_dot {E : ι → V n} (he : Orthonormal ℝ E) (r s : ι × ι) :
    ∑ p, minorRows E r p * minorRows E s p =
      if r = s then (if r.1 < r.2 then 1 else 0) else 0 := by
  rcases r with ⟨i,j⟩
  rcases s with ⟨a,b⟩
  simp only [minorRows, Prod.mk.injEq]
  by_cases hij : i < j
  · by_cases hab : a < b
    · simp only [ite_eq_left hij, ite_eq_left hab, minorTwo_inner,
        orthonormal_iff_ite.mp he]
      by_cases hia : i = a
      · subst a
        simp [hij.ne, hab.ne]
      · by_cases hib : i = b
        · subst b
          simp [hia, (lt_trans hab hij).ne']
        · simp [hia, hib]
    · by_cases hi : i = a ∧ j = b
      · obtain ⟨rfl, rfl⟩ := hi
        exact (hab hij).elim
      · simp [hab, hi]
  · simp [hij]

def minorTransport (E : ι → V n) (b : ι × ι → ℝ)
    (p : Fin (2*n) × Fin (2*n)) : ℝ := ∑ r, b r * minorRows E r p

theorem minorTransport_sq_le {E : ι → V n} (he : Orthonormal ℝ E) (b : ι × ι → ℝ) :
    ∑ p, (minorTransport E b p)^2 ≤ ∑ r, (b r)^2 := by
  have hsum : ∑ p, (minorTransport E b p)^2 =
      ∑ r, ∑ s, b r * b s * (∑ p, minorRows E r p * minorRows E s p) := by
    simp only [minorTransport, sq, Fintype.sum_mul_sum]
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun s _ => Finset.sum_congr rfl fun p _ => ?_
    ring
  rw [hsum]
  refine Finset.sum_le_sum fun r _ => ?_
  simp only [minorRows_dot he, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ,
    ite_true, mul_one]
  split
  · exact (sq _).symm.le
  · exact sq_nonneg _

theorem minorTransport_pencil {E : ι → V n} (he : Orthonormal ℝ E) (b : ι × ι → ℝ) :
    (∑ p, minorTransport E b p • slotUpperQuadratic (coordinateVec n) p) =
      ∑ r, b r • slotUpperQuadratic E r := by
  simp only [minorTransport, Finset.sum_smul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [show slotUpperQuadratic E r =
    (if r.1 < r.2 then quadraticLetter (E r.1) (E r.2) else 0) from rfl]
  simp only [minorRows]
  split
  · next h =>
    rw [quadraticLetter_minor (he.2 h.ne), Finset.smul_sum]
    exact Finset.sum_congr rfl fun _ _ => (smul_smul _ _ _).symm
  · simp

/-- A single variance control on the standard coordinate pairs suffices
in every orthogonal complement. No simultaneous frame extension is needed. -/
theorem variance_orthogonal_transport {ρ : SpinMat n} {c : ℝ} (hc : 0 ≤ c)
    (hvar : ∀ b : Fin (2*n) × Fin (2*n) → ℝ,
      variance ρ (∑ p, b p • slotUpperQuadratic (coordinateVec n) p) ≤ c * ∑ p, (b p)^2)
    {E : ι → V n} (he : Orthonormal ℝ E) (b : ι × ι → ℝ) :
    variance ρ (∑ p, b p • slotUpperQuadratic E p) ≤ c * ∑ p, (b p)^2 := by
  rw [← minorTransport_pencil he]
  exact (hvar _).trans (mul_le_mul_of_nonneg_left (minorTransport_sq_le he b) hc)

end SYK
