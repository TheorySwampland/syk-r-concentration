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

end

/-!
## Double contraction and the coordinate formulas for X and L

The coefficient with two leading indices is evaluated on a genuine ordered
list. In particular a repeated index contributes zero. This avoids a
separate family of conventions for signs of complemented minors.
-/


noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexConjugate

namespace SYK

variable {ι σ : Type*} [LinearOrder ι] [Fintype σ] [DecidableEq σ]
variable {m : ℕ}

/-- The Gram matrix in (3). -/
def contractionX [Fintype ι] (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) : Matrix ι ι ℝ :=
  Matrix.of fun i j => ∑ s : Finset ι, frontCoeff A β i s * frontCoeff A β j s

/-- The skew matrix in (7), with `j` the row and `i` the column. -/
def contractionL [Fintype ι] (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) : Matrix ι ι ℝ :=
  Matrix.of fun j i => ∑ s : Finset ι, pairCoeff A β j i s * frameCoeff A β s

theorem contractionX_symmetric [Fintype ι] (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (i j : ι) : contractionX A β i j = contractionX A β j i := by
  simp only [contractionX, Matrix.of_apply]
  exact Finset.sum_congr rfl fun _ _ => mul_comm _ _

@[simp] theorem pairCoeff_diag (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (i : ι) (s : Finset ι) : pairCoeff A β i i s = 0 := by
  simp [pairCoeff, orderedCoeff]

theorem pairCoeff_swap (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (hac : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) (i j : ι) (s : Finset ι) :
    pairCoeff A β i j s = -pairCoeff A β j i s := by
  by_cases hij : i = j
  · subst j
    simp
  by_cases hi : i ∈ s
  · simp [pairCoeff, orderedCoeff, hi]
  by_cases hj : j ∈ s
  · simp [pairCoeff, orderedCoeff, hj]
  have he : β i * (β j * wordOf β s) = -(β j * (β i * wordOf β s)) := by
    rw [← Matrix.mul_assoc, hac i j hij, Matrix.neg_mul, Matrix.mul_assoc]
  unfold wordOf at he
  by_cases hpar : Even (s.card + 1 + 1) <;>
    simp [pairCoeff, orderedCoeff, hij, Ne.symm hij, hi, hj, he, hpar, neg_sub]

theorem contractionL_skew [Fintype ι] (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (hac : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) (i j : ι) :
    contractionL A β i j = -contractionL A β j i := by
  simp only [contractionL, Matrix.of_apply, ← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun s _ => by rw [pairCoeff_swap A β hac i j, neg_mul]

/-- For an even suffix the two contractions require two *distinct* fresh indices. -/
theorem pairCoeff_halfAnti_halfComm (B : Matrix (Spin m) (Spin m) ℂ)
    (hB : B.IsHermitian) (j i : Fin (2 * m)) (s : Finset (Fin (2 * m))) (he : Even s.card) :
    Complex.I ^ (s.card / 2) *
      (halfAnti (majorana m i) (halfComm (majorana m j) B) * word s).trace =
      Complex.I * (pairCoeff B (majorana m) j i s : ℂ) := by
  by_cases hi : i ∈ s
  · have ha := generator_word_anticommute (iff_of_true hi he)
    rw [trace_halfAnti_mul_zero _ ha]
    simp [pairCoeff, orderedCoeff, hi]
  have hc := generator_word_commute (show ¬(i ∈ s ↔ Even s.card) from fun e => hi (e.mpr he))
  rw [trace_halfAnti_mul_pos _ hc]
  by_cases hji : j = i
  · subst j
    have hj : majorana m i * (majorana m i * word s) = majorana m i * word s * majorana m i := by
      rw [Matrix.mul_assoc (majorana m i) (word s), ← hc]
    rw [trace_halfComm_mul_zero B hj]
    simp
  by_cases hj : j ∈ s
  · have hc' : majorana m j * (majorana m i * word s) = majorana m i * word s * majorana m j := by
      rw [← Matrix.mul_assoc, majorana_anticommute hji, Matrix.neg_mul, Matrix.mul_assoc,
        generator_word_anticommute (iff_of_true hj he), Matrix.mul_neg, neg_neg, Matrix.mul_assoc]
    rw [trace_halfComm_mul_zero B hc']
    simp [pairCoeff, orderedCoeff, hj]
  have ha' : majorana m j * (majorana m i * word s) = -(majorana m i * word s * majorana m j) := by
    rw [← Matrix.mul_assoc, majorana_anticommute hji, Matrix.neg_mul, Matrix.mul_assoc,
      generator_word_commute (show ¬(j ∈ s ↔ Even s.card) from fun e => hj (e.mpr he)),
      Matrix.mul_assoc]
  have hl : Even (j :: i :: s.sort (· ≤ ·)).length := by simp [he]
  have hn : (j :: i :: s.sort (· ≤ ·)).Nodup := by simp [hi, hj, hji]
  have hd : (s.card + 1 + 1) / 2 = s.card / 2 + 1 := by omega
  rw [trace_halfComm_mul_neg B ha', pairCoeff,
    ofReal_orderedCoeff B _ hB majorana_hermitian (fun _ _ h => majorana_anticommute h) hl hn,
    List.length_cons, List.length_cons, Finset.length_sort, hd, pow_succ', List.map_cons,
    List.map_cons, List.prod_cons, List.prod_cons, ← mul_assoc Complex.I, ← mul_assoc Complex.I,
    Complex.I_mul_I, neg_one_mul, mul_neg, neg_mul]
  <;> rfl

/-- Conjugate-pair phase cancellation, valid without a reality hypothesis. -/
lemma phase_cancel (z w : ℂ) (k : ℕ) :
    star z * w = star (Complex.I ^ k * z) * (Complex.I ^ k * w) := by
  have hk : star (Complex.I ^ k) * Complex.I ^ k = 1 := by
    rw [Complex.star_def, ← Complex.normSq_eq_conj_mul_self, map_pow, Complex.normSq_I, one_pow,
      Complex.ofReal_one]
  rw [star_mul, mul_assoc, ← mul_assoc (star (Complex.I ^ k)), hk, one_mul]

/-- The coefficient Gram matrix equals the real trace pairing of commutators. -/
theorem contractionX_trace (B : Matrix (Spin m) (Spin m) ℂ) (hB : B.IsHermitian)
    (hP : parity m * B = B * parity m) (i j : Fin (2 * m)) :
    contractionX B (majorana m) i j =
      (2 : ℝ) ^ m *
        ((halfComm (majorana m i) B)ᴴ * halfComm (majorana m j) B).trace.re := by
  have ht := congrArg Complex.re (word_pairing
    (halfComm (majorana m i) B)ᴴ (halfComm (majorana m j) B))
  have hd : (2 : ℂ) ^ m = (((2 : ℝ) ^ m : ℝ) : ℂ) := by
    rw [Complex.ofReal_pow, Complex.ofReal_ofNat]
  rw [hd, Complex.re_ofReal_mul, Complex.re_sum] at ht
  rw [ht, contractionX, Matrix.of_apply]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [← conjTranspose_mul, trace_conjTranspose, phase_cancel _ _ ((s.card + 1) / 2),
    frontCoeff_halfComm B hB hP i, frontCoeff_halfComm B hB hP j, Complex.star_def,
    map_neg, Complex.conj_ofReal, neg_mul_neg, ← Complex.ofReal_mul, Complex.ofReal_re]

/-- The order of the two half operations is important. The outer operation
has label `i`, leaving the coefficient `jiK` in the inner product. -/
theorem contractionL_trace (B : Matrix (Spin m) (Spin m) ℂ) (hB : B.IsHermitian)
    (hP : parity m * B = B * parity m) (j i : Fin (2 * m)) :
    contractionL B (majorana m) j i =
      (2 : ℝ) ^ m * (B * halfAnti (majorana m i) (halfComm (majorana m j) B)).trace.im := by
  have ht := congrArg Complex.im (word_pairing B
    (halfAnti (majorana m i) (halfComm (majorana m j) B)))
  have hd : (2 : ℂ) ^ m = (((2 : ℝ) ^ m : ℝ) : ℂ) := by
    rw [Complex.ofReal_pow, Complex.ofReal_ofNat]
  rw [hd, Complex.im_ofReal_mul, Complex.im_sum] at ht
  rw [ht, contractionL, Matrix.of_apply]
  refine Finset.sum_congr rfl fun s _ => ?_
  have hs : ((word s)ᴴ * B).trace = star (B * word s).trace := by
    rw [← trace_conjTranspose, conjTranspose_mul, hB.eq]
  rw [hs]
  by_cases he : Even s.card
  · have hf : (frameCoeff B (majorana m) s : ℂ) =
        Complex.I ^ (s.card / 2) * (B * word s).trace :=
      ofReal_frameCoeff B _ hB majorana_hermitian (fun _ _ h => majorana_anticommute h) he
    rw [phase_cancel _ _ (s.card / 2), ← hf, pairCoeff_halfAnti_halfComm B hB j i s he,
      Complex.star_def, Complex.conj_ofReal, Complex.im_ofReal_mul, Complex.I_mul_im,
      Complex.ofReal_re, mul_comm]
  · have hz := trace_of_anticommute (parity m) (B * word s) (parity_mul_self m) (by
      rw [← Matrix.mul_assoc, hP, Matrix.mul_assoc, parity_word_of_odd (Nat.not_even_iff_odd.mp he),
        Matrix.mul_neg, Matrix.mul_assoc])
    simp [hz, frameCoeff_of_not_even B (majorana m) he]

end SYK
