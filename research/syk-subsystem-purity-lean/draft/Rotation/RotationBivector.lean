module

public import SYK.RotationResidual
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Orthonormal changes of two-slot test coordinates (draft)

The minors are indexed by strictly increasing pairs. Zero padding below
the diagonal lets all tests have an ordinary product-domain type. The
norm control is exact for supported coefficient arrays.
-/

@[expose] public section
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
      rw [minorTwo_skew x y i j, quadraticLetter_neg (he.2 h.symm), neg_smul, smul_neg,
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
  simp only [minorRows, slotUpperQuadratic E]
  split
  · next h =>
    rw [quadraticLetter_minor (he.2 h), Finset.smul_sum]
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
