module

public import SYK.Coefficient
public import Mathlib.LinearAlgebra.Matrix.Hermitian

/-!
# Phase of a word in distinct Majoranas

For a word of length `k`, reversal has sign `(-1) ^ (k / 2)`.
The identity is used at odd length too, to discard imaginary terms in the
ordinary Kronecker product of two frame expansions.
-/

@[expose] public section

noncomputable section

namespace SYK

open Matrix
open scoped Matrix ComplexConjugate

variable {n ι : Type*} [Fintype n] [DecidableEq n]

private lemma slide_right_letter (β : ι → Matrix n n ℂ)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    (i : ι) (l : List ι) (hi : i ∉ l) :
    (l.map β).prod * β i = ((-1 : ℂ) ^ l.length) • (β i * (l.map β).prod) := by
  induction l with
  | nil => simp
  | cons j l ih =>
    have hij : i ≠ j := fun h => hi (List.mem_cons.mpr (Or.inl h))
    have hil : i ∉ l := fun h => hi (List.mem_cons.mpr (Or.inr h))
    rw [List.map_cons, List.prod_cons, List.length_cons, Matrix.mul_assoc, ih hil,
      Matrix.mul_smul, ← Matrix.mul_assoc, hanti j i (Ne.symm hij), neg_mul,
      Matrix.mul_assoc, pow_succ, mul_smul, neg_one_smul]

/-- Adjoint of an ordered product of distinct anticommuting Hermitian matrices. -/
theorem word_conjTranspose_phase (β : ι → Matrix n n ℂ)
    (hβ : ∀ i, (β i).IsHermitian)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    (l : List ι) (hl : l.Nodup) :
    (l.map β).prodᴴ = ((-1 : ℂ) ^ (l.length / 2)) • (l.map β).prod := by
  induction l with
  | nil => simp
  | cons j l ih =>
    obtain ⟨hj, hl'⟩ := List.nodup_cons.mp hl
    rw [List.map_cons, List.prod_cons, List.length_cons, conjTranspose_mul, (hβ j).eq,
      ih hl', Matrix.smul_mul, slide_right_letter β hanti j l hj, smul_smul, ← pow_add]
    have hsign : (-1 : ℂ) ^ (l.length / 2 + l.length) =
        (-1 : ℂ) ^ ((l.length + 1) / 2) := by
      have he : l.length / 2 + l.length = (l.length + 1) / 2 + 2 * (l.length / 2) := by omega
      rw [he, pow_add, pow_mul, neg_one_sq, one_pow, mul_one]
    rw [hsign]

/-- Inserting the Hermitian phase gives a real trace pairing for every length. -/
theorem phased_trace_real [LinearOrder ι] (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hρ : ρ.IsHermitian) (hβ : ∀ i, (β i).IsHermitian)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) (s : Finset ι) :
    (((Complex.I ^ (s.card / 2) * (ρ * ((s.sort (· ≤ ·)).map β).prod).trace).re : ℝ) : ℂ) =
      Complex.I ^ (s.card / 2) * (ρ * ((s.sort (· ≤ ·)).map β).prod).trace := by
  apply Complex.conj_eq_iff_re.mp
  rw [map_mul, map_pow, Complex.conj_I, ← Complex.star_def, ← trace_conjTranspose,
    conjTranspose_mul, hρ.eq, word_conjTranspose_phase β hβ hanti _ (s.sort_nodup _),
    Finset.length_sort, Matrix.smul_mul, trace_smul, smul_eq_mul, trace_mul_comm,
    ← mul_assoc, ← mul_pow, neg_mul_neg, mul_one]

/-- The even coefficient as a complex trace pairing. -/
theorem ofReal_frameCoeff [LinearOrder ι] (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hρ : ρ.IsHermitian) (hβ : ∀ i, (β i).IsHermitian)
    (hanti : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    {s : Finset ι} (hs : Even s.card) :
    (frameCoeff ρ β s : ℂ) =
      Complex.I ^ (s.card / 2) * (ρ * ((s.sort (· ≤ ·)).map β).prod).trace := by
  rw [frameCoeff, ite_eq_left hs]
  exact phased_trace_real ρ β hρ hβ hanti s

end SYK
