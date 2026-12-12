module

public import SYK.ParsevalWord
public import SYK.Phase
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Trace contractions for the two covariant matrices

The ordered, possibly repeated list of requested letters is part of the
input. Its coefficient is zero for odd length or a repeated index. The
half commutator with a Majorana removes that letter from the coefficient
expansion of an even state. Applying a half anticommutator then removes a
second letter. These two identities fix the signs of (3) and (7).
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexConjugate

namespace SYK

variable {ι σ : Type*} [LinearOrder ι] [Fintype σ] [DecidableEq σ]
variable {m : ℕ}

/-- Coefficient in an arbitrary order, zero for a repeated letter. -/
def orderedCoeff (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) (l : List ι) : ℝ :=
  if Even l.length ∧ l.Nodup then
    (Complex.I ^ (l.length / 2) * (A * (l.map β).prod).trace).re
  else 0

theorem orderedCoeff_sort (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) (s : Finset ι) :
    orderedCoeff A β (s.sort (· ≤ ·)) = frameCoeff A β s := by
  simp only [orderedCoeff, frameCoeff, Finset.length_sort, s.sort_nodup _, and_true]

theorem ofReal_orderedCoeff (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (hA : A.IsHermitian) (hh : ∀ i, (β i).IsHermitian)
    (hac : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) {l : List ι}
    (he : Even l.length) (hn : l.Nodup) :
    (orderedCoeff A β l : ℂ) = Complex.I ^ (l.length / 2) * (A * (l.map β).prod).trace := by
  rw [orderedCoeff, ite_eq_left ⟨he, hn⟩]
  apply Complex.conj_eq_iff_re.mp
  rw [map_mul, map_pow, Complex.conj_I, ← Complex.star_def, ← trace_conjTranspose,
    conjTranspose_mul, hA.eq, word_conjTranspose_phase β hh hac _ hn,
    Matrix.smul_mul, trace_smul, smul_eq_mul, trace_mul_comm,
    ← mul_assoc, ← mul_pow, neg_mul_neg, mul_one]

/-- The `iK` convention of (3). -/
def frontCoeff (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) (i : ι) (s : Finset ι) : ℝ :=
  orderedCoeff A β (i :: s.sort (· ≤ ·))

/-- The `jiK` convention of (7). -/
def pairCoeff (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) (j i : ι) (s : Finset ι) : ℝ :=
  orderedCoeff A β (j :: i :: s.sort (· ≤ ·))

/-- Half commutator, linear in both arguments. -/
def halfComm (P B : Matrix σ σ ℂ) : Matrix σ σ ℂ :=
  (2 : ℂ)⁻¹ • (P * B - B * P)

/-- Half anticommutator, linear in both arguments. -/
def halfAnti (P B : Matrix σ σ ℂ) : Matrix σ σ ℂ :=
  (2 : ℂ)⁻¹ • (P * B + B * P)

theorem trace_halfComm_mul (P B X : Matrix σ σ ℂ) :
    (halfComm P B * X).trace = (2 : ℂ)⁻¹ * ((B * (X * P)).trace - (B * (P * X)).trace) := by
  rw [halfComm, Matrix.smul_mul, Matrix.sub_mul, trace_smul, trace_sub,
      Matrix.mul_assoc P, trace_mul_comm P, Matrix.mul_assoc, Matrix.mul_assoc, smul_eq_mul]

theorem trace_halfAnti_mul (P B X : Matrix σ σ ℂ) :
    (halfAnti P B * X).trace = (2 : ℂ)⁻¹ * ((B * (X * P)).trace + (B * (P * X)).trace) := by
  rw [halfAnti, Matrix.smul_mul, Matrix.add_mul, trace_smul, trace_add,
      Matrix.mul_assoc P, trace_mul_comm P, Matrix.mul_assoc, Matrix.mul_assoc, smul_eq_mul]

theorem trace_halfComm_mul_zero {P X : Matrix σ σ ℂ} (B : Matrix σ σ ℂ)
    (h : P * X = X * P) : (halfComm P B * X).trace = 0 := by
  rw [trace_halfComm_mul, h, sub_self, mul_zero]

theorem trace_halfComm_mul_neg {P X : Matrix σ σ ℂ} (B : Matrix σ σ ℂ)
    (h : P * X = -(X * P)) :
    (halfComm P B * X).trace = -(B * (P * X)).trace := by
  rw [trace_halfComm_mul, h, Matrix.mul_neg, trace_neg]
  ring

theorem trace_halfAnti_mul_zero {P X : Matrix σ σ ℂ} (B : Matrix σ σ ℂ)
    (h : P * X = -(X * P)) : (halfAnti P B * X).trace = 0 := by
  rw [trace_halfAnti_mul, h, Matrix.mul_neg, trace_neg, add_neg_cancel, mul_zero]

theorem trace_halfAnti_mul_pos {P X : Matrix σ σ ℂ} (B : Matrix σ σ ℂ)
    (h : P * X = X * P) :
    (halfAnti P B * X).trace = (B * (P * X)).trace := by
  rw [trace_halfAnti_mul, h]
  ring

theorem generator_word_commute {i : Fin (2 * m)} {s : Finset (Fin (2 * m))}
    (h : ¬(i ∈ s ↔ Even s.card)) :
    majorana m i * word s = word s * majorana m i := by
  unfold word
  rw [mul_wordOf_generator (majorana m) (fun ⦃_ _⦄ h => majorana_anticommute h), ite_eq_right h]

theorem generator_word_anticommute {i : Fin (2 * m)} {s : Finset (Fin (2 * m))}
    (h : i ∈ s ↔ Even s.card) :
    majorana m i * word s = -(word s * majorana m i) := by
  unfold word
  rw [mul_wordOf_generator (majorana m) (fun ⦃_ _⦄ h => majorana_anticommute h), ite_eq_left h]

theorem parity_halfComm {B : Matrix (Spin m) (Spin m) ℂ}
    (hP : parity m * B = B * parity m) (i : Fin (2 * m)) :
    parity m * halfComm (majorana m i) B = -(halfComm (majorana m i) B * parity m) := by
  have h1 : parity m * (majorana m i * B) = -(majorana m i * B * parity m) := by
    rw [← Matrix.mul_assoc, parity_majorana, Matrix.neg_mul, Matrix.mul_assoc, hP,
      Matrix.mul_assoc]
  have h2 : parity m * (B * majorana m i) = -(B * majorana m i * parity m) := by
    rw [← Matrix.mul_assoc, hP, Matrix.mul_assoc, parity_majorana, Matrix.mul_neg,
      Matrix.mul_assoc]
  rw [halfComm, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_sub, Matrix.sub_mul,
    h1, h2, neg_sub_neg, ← neg_sub, smul_neg]

theorem frontCoeff_halfComm (B : Matrix (Spin m) (Spin m) ℂ)
    (hB : B.IsHermitian) (hP : parity m * B = B * parity m)
    (i : Fin (2 * m)) (s : Finset (Fin (2 * m))) :
    Complex.I ^ ((s.card + 1) / 2) * (halfComm (majorana m i) B * word s).trace =
      -(frontCoeff B (majorana m) i s : ℂ) := by
  by_cases he : Even s.card
  · have hz := trace_of_anticommute (parity m) (halfComm (majorana m i) B * word s)
      (parity_mul_self m) (by
        rw [← Matrix.mul_assoc, parity_halfComm hP, Matrix.neg_mul, Matrix.mul_assoc,
          parity_word_of_even he, Matrix.mul_assoc])
    simp [hz, frontCoeff, orderedCoeff, Nat.even_add_one, he]
  by_cases hi : i ∈ s
  · have hc := generator_word_commute (show ¬(i ∈ s ↔ Even s.card) from
      fun h => he (h.mp hi))
    simp [trace_halfComm_mul_zero B hc, frontCoeff, orderedCoeff, hi]
  have ha := generator_word_anticommute (iff_of_false hi he)
  have hl : Even (i :: s.sort (· ≤ ·)).length := by simp [Nat.even_add_one, he]
  have hn : (i :: s.sort (· ≤ ·)).Nodup := by simp [hi]
  rw [trace_halfComm_mul_neg B ha, frontCoeff,
    ofReal_orderedCoeff B _ hB majorana_hermitian (fun _ _ h => majorana_anticommute h) hl hn,
    List.length_cons, Finset.length_sort, List.map_cons, List.prod_cons, mul_neg]
  <;> rfl

end SYK
