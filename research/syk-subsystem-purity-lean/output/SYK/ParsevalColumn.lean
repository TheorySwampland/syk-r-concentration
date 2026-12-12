module

public import SYK.Parseval
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# The column inequality for local purity

For each local generator, conjugation changes the signs of exactly the
even words that contain it. Consequently their squared coefficients sum
to at most half of the total normalized purity. This proves the matrix
inequality behind (5) of the purity manuscript.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexOrder MatrixOrder

namespace SYK

variable {m n : ℕ}

/-- The matrix on the first spins after parity averaging and restriction. -/
def averagedReduction (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) :
    Matrix (Spin m) (Spin m) ℂ :=
  reduceSpin m n h (parityAverage A)

theorem posSemidef_averagedReduction (h : m ≤ n) {A : Matrix (Spin n) (Spin n) ℂ}
    (hA : A.PosSemidef) : (averagedReduction h A).PosSemidef :=
  posSemidef_reduceSpin h (posSemidef_parityAverage hA)

@[simp] theorem trace_averagedReduction (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) :
    (averagedReduction h A).trace = A.trace := by
  rw [averagedReduction, trace_reduceSpin, trace_parityAverage]

theorem trace_averagedReduction_word (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (s : Finset (Fin (2 * m))) :
    (averagedReduction h A * word s).trace =
      if Even s.card then (A * wordOf (prefixMajorana h) s).trace else 0 := by
  rw [averagedReduction, trace_reduceSpin_mul_word]
  exact trace_parityAverage_wordOf A _ (fun _ => parity_majorana _) s

theorem frameCoeff_averagedReduction (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (s : Finset (Fin (2 * m))) :
    frameCoeff (averagedReduction h A) (majorana m) s =
      frameCoeff A (prefixMajorana h) s := by
  have he := trace_averagedReduction_word h A s
  unfold word wordOf at he
  rw [frameCoeff, frameCoeff, he]
  by_cases hs : Even s.card <;> simp [hs]

theorem trace_of_positive_product_nonneg {σ : Type*} [Fintype σ] [DecidableEq σ]
    {A B : Matrix σ σ ℂ} (hA : A.PosSemidef) (hB : B.PosSemidef) :
    0 ≤ (A * B).trace.re := by
  have hs : (CFC.sqrt A)ᴴ * CFC.sqrt A = A := by
    rw [(CFC.sqrt_nonneg A).posSemidef.isHermitian.eq, CFC.sqrt_mul_sqrt_self A hA.nonneg]
  have ht := (hB.mul_mul_conjTranspose_same (CFC.sqrt A)).trace_nonneg
  rw [trace_mul_cycle, hs] at ht
  exact (Complex.nonneg_iff.mp ht).1

/-- The sign rule also holds at odd degree with the roles of membership reversed. -/
theorem trace_majorana_conjugate_word (B : Matrix (Spin m) (Spin m) ℂ)
    (i : Fin (2 * m)) (s : Finset (Fin (2 * m))) :
    (majorana m i * B * majorana m i * word s).trace =
      if i ∈ s ↔ Even s.card then -(B * word s).trace else (B * word s).trace := by
  have hs : majorana m i * word s =
      if i ∈ s ↔ Even s.card then -(word s * majorana m i) else word s * majorana m i :=
    mul_wordOf_generator (majorana m) (fun ⦃_ _⦄ h => majorana_anticommute h) i s
  rw [Matrix.mul_assoc, Matrix.mul_assoc, trace_mul_comm (majorana m i), hs]
  split <;> simp only [Matrix.mul_neg, Matrix.neg_mul, Matrix.mul_assoc, majorana_mul_self,
    Matrix.mul_one, trace_neg]

private theorem trace_majorana_summand (h : m ≤ n)
    (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef)
    (i : Fin (2 * m)) (s : Finset (Fin (2 * m))) :
    (((word s)ᴴ * averagedReduction h A).trace *
      (majorana m i * averagedReduction h A * majorana m i * word s).trace).re =
      frameCoeff A (prefixMajorana h) s ^ 2 -
        2 * (if i ∈ s then frameCoeff A (prefixMajorana h) s ^ 2 else 0) := by
  have hh := (posSemidef_averagedReduction h hA).isHermitian
  have ht : ((word s)ᴴ * averagedReduction h A).trace =
      star (averagedReduction h A * word s).trace := by
    rw [← trace_conjTranspose, conjTranspose_mul, hh.eq]
  rw [ht, trace_majorana_conjugate_word, trace_averagedReduction_word]
  by_cases hs : Even s.card
  · have hf := frameCoeff_sq_of_even A (prefixMajorana h) hA.isHermitian
      (fun _ => majorana_hermitian _) (fun _ _ hij =>
        majorana_anticommute (mt Fin.castLE_inj.mp hij)) hs
    rw [hf, ite_eq_left hs, Complex.star_def]
    by_cases hi : i ∈ s
    · rw [ite_eq_left (iff_of_true hi hs), ite_eq_left hi, mul_neg, ← Complex.normSq_eq_conj_mul_self,
        Complex.neg_re, Complex.ofReal_re]
      ring
    · rw [ite_eq_right (show ¬(i ∈ s ↔ Even s.card) from fun e => hi (e.mpr hs)), ite_eq_right hi,
        ← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re, mul_zero, sub_zero]
  · simp [hs, frameCoeff_of_not_even A (prefixMajorana h) hs]

/-- Identity (5), with the factors ordered cyclically under the local trace. -/
theorem trace_majorana_purity_difference (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (hA : A.PosSemidef) (i : Fin (2 * m)) :
    (2 : ℝ) ^ m * (averagedReduction h A *
      (majorana m i * averagedReduction h A * majorana m i)).trace.re =
      mixedLocalPurity h A -
        2 * ∑ s : Finset (Fin (2 * m)) with i ∈ s, frameCoeff A (prefixMajorana h) s ^ 2 := by
  have ht := congrArg Complex.re (word_pairing (averagedReduction h A)
    (majorana m i * averagedReduction h A * majorana m i))
  have hd : (2 : ℂ) ^ m = (((2 : ℝ) ^ m : ℝ) : ℂ) := by
    rw [Complex.ofReal_pow, Complex.ofReal_ofNat]
  rw [hd, Complex.re_ofReal_mul, Complex.re_sum] at ht
  rw [ht, mixedLocalPurity_eq_sum_frameCoeff_sq h A hA, Finset.sum_filter,
    Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun s _ => trace_majorana_summand h A hA i s

/-- Matrix form of `xᵢ ≤ Aᵢ` in (5), valid for all positive inputs, before normalization. -/
theorem two_mul_column_le_mixedLocalPurity (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (hA : A.PosSemidef) (i : Fin (2 * m)) :
    2 * ∑ s : Finset (Fin (2 * m)) with i ∈ s, frameCoeff A (prefixMajorana h) s ^ 2 ≤
      mixedLocalPurity h A := by
  have hp := posSemidef_averagedReduction h hA
  have hq := hp.mul_mul_conjTranspose_same (majorana m i)
  rw [(majorana_hermitian i).eq] at hq
  apply sub_nonneg.mp
  rw [← trace_majorana_purity_difference h A hA i]
  exact mul_nonneg (by positivity) (trace_of_positive_product_nonneg hp hq)

end SYK
