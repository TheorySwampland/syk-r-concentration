module

public import SYK.ParsevalWord
public import SYK.Prefix
public import SYK.Phase
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Local purity from ordered even words

The parity average is taken on the full system before reduction. This gives
a statement for arbitrary mixed states, as well as the direct statement for
the pure positive-parity states in the Atlas problem.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Matrix
open scoped Matrix ComplexOrder

namespace SYK

variable {m n : ℕ}

/-- Dephase between the two parity sectors. -/
def parityAverage (A : Matrix (Spin n) (Spin n) ℂ) : Matrix (Spin n) (Spin n) ℂ :=
  (2 : ℂ)⁻¹ • (A + parity n * A * parity n)

theorem posSemidef_parityAverage {A : Matrix (Spin n) (Spin n) ℂ} (hA : A.PosSemidef) :
    (parityAverage A).PosSemidef := by
  have hp := hA.mul_mul_conjTranspose_same (parity n)
  rw [(parity_hermitian n).eq] at hp
  apply (hA.add hp).smul
  rw [← Complex.ofReal_ofNat 2, ← Complex.ofReal_inv, Complex.zero_le_real]
  norm_num

@[simp] theorem trace_parityAverage (A : Matrix (Spin n) (Spin n) ℂ) :
    (parityAverage A).trace = A.trace := by
  rw [parityAverage, trace_smul, trace_add, trace_mul_cycle, parity_mul_self,
    one_mul, smul_eq_mul]
  ring

theorem parityAverage_of_invariant {A : Matrix (Spin n) (Spin n) ℂ}
    (hp : parity n * A * parity n = A) : parityAverage A = A := by
  rw [parityAverage, hp, ← two_smul ℂ A, inv_smul_smul₀ two_ne_zero]

theorem parityAverage_vecMulVec (ψ : Spin n → ℂ)
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    parityAverage (vecMulVec ψ (star ψ)) = vecMulVec ψ (star ψ) := by
  have he : parity n * vecMulVec ψ (star ψ) = vecMulVec ψ (star ψ) := by
    apply Matrix.ext
    intro x y
    rw [parity, diagonal_mul, vecMulVec_apply, ← mul_assoc, hp x]
  have he' := congrArg Matrix.conjTranspose he
  rw [conjTranspose_mul, (parity_hermitian n).eq,
    (posSemidef_vecMulVec_self_star ψ).isHermitian.eq] at he'
  apply parityAverage_of_invariant
  rw [he, he']

/-- Odd words vanish exactly. The sign follows from the number of letters,
not from a choice of phases for the vector. -/
theorem trace_parityAverage_wordOf {ι : Type*} [LinearOrder ι]
    (A : Matrix (Spin n) (Spin n) ℂ) (β : ι → Matrix (Spin n) (Spin n) ℂ)
    (hβ : ∀ i, parity n * β i = -(β i * parity n)) (s : Finset ι) :
    (parityAverage A * wordOf β s).trace =
      if Even s.card then (A * wordOf β s).trace else 0 := by
  have he : (parity n * A * parity n * wordOf β s).trace =
      (-1 : ℂ) ^ s.card * (A * wordOf β s).trace := by
    calc
      _ = (parity n * (A * (parity n * wordOf β s))).trace := by
        simp only [Matrix.mul_assoc]
      _ = (A * (parity n * wordOf β s) * parity n).trace := trace_mul_comm _ _
      _ = _ := by
        rw [mul_wordOf_of_anticommute β (parity n) hβ, Matrix.mul_smul, Matrix.smul_mul,
          Matrix.mul_assoc, Matrix.mul_assoc, parity_mul_self, Matrix.mul_one,
          trace_smul, smul_eq_mul]
  rw [parityAverage, Matrix.smul_mul, Matrix.add_mul, trace_smul, trace_add, he,
    smul_eq_mul, neg_one_pow_eq_ite]
  split <;> ring

theorem frameCoeff_sq_of_even {ι σ : Type*} [Fintype σ] [DecidableEq σ] [LinearOrder ι]
    (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ)
    (hA : A.IsHermitian) (hh : ∀ i, (β i).IsHermitian)
    (hac : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    {s : Finset ι} (hs : Even s.card) :
    frameCoeff A β s ^ 2 = Complex.normSq (A * wordOf β s).trace := by
  have ht := congrArg Complex.normSq (ofReal_frameCoeff A β hA hh hac hs)
  simpa only [Complex.normSq_ofReal, map_mul, map_pow, Complex.normSq_I, one_pow, one_mul,
    pow_two, wordOf] using ht

/-- Local normalized purity of the parity-averaged restriction, expressed
by matrix multiplication and the same environment sum as the Atlas marginal. -/
def mixedLocalPurity (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ) : ℝ :=
  let B := reduceSpin m n h (parityAverage A)
  (2 : ℝ) ^ m * (B * B).trace.re

theorem mixedLocalPurity_eq_sum_frameCoeff_sq (h : m ≤ n)
    (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.PosSemidef) :
    mixedLocalPurity h A =
      ∑ s : Finset (Fin (2 * m)), frameCoeff A (prefixMajorana h) s ^ 2 := by
  simp only [mixedLocalPurity]
  rw [word_parseval _ (posSemidef_reduceSpin h (posSemidef_parityAverage hA)).isHermitian]
  refine Finset.sum_congr rfl fun s _ => ?_
  have hp : ∀ i, parity n * prefixMajorana h i = -(prefixMajorana h i * parity n) :=
    fun _ => parity_majorana _
  rw [trace_reduceSpin_mul_word, trace_parityAverage_wordOf A _ hp]
  by_cases hs : Even s.card
  · rw [ite_eq_left hs]
    exact (frameCoeff_sq_of_even A (prefixMajorana h) hA.isHermitian (fun _ => majorana_hermitian _)
      (fun _ _ hij => majorana_anticommute (mt Fin.castLE_inj.mp hij)) hs).symm
  · rw [ite_eq_right hs, frameCoeff_of_not_even _ _ hs, map_zero, zero_pow (by decide : 2 ≠ 0)]

/-- Parseval in the Atlas subsystem, on every positive-parity vector,
without any normalization or simplicity assumption. -/
theorem localPurity_eq_sum_frameCoeff_sq (h : m ≤ n) (ψ : Spin n → ℂ)
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    localPurity m n h ψ =
      ∑ s : Finset (Fin (2 * m)),
        frameCoeff (vecMulVec ψ (star ψ)) (prefixMajorana h) s ^ 2 := by
  rw [← mixedLocalPurity_eq_sum_frameCoeff_sq h _ (posSemidef_vecMulVec_self_star ψ)]
  simp only [mixedLocalPurity, parityAverage_vecMulVec ψ hp, localPurity,
    marginal_eq_reduceSpin]

/-- Closed-band specialization. The statement quantifies over the entire eigenspace. -/
theorem bandStates_localPurity_eq_sum_frameCoeff_sq (h : m ≤ n)
    {J : Quartet n → ℝ} {ψ : Spin n → ℂ} (hψ : ψ ∈ bandStates n J) :
    localPurity m n h ψ =
      ∑ s : Finset (Fin (2 * m)),
        frameCoeff (vecMulVec ψ (star ψ)) (prefixMajorana h) s ^ 2 :=
  localPurity_eq_sum_frameCoeff_sq h ψ hψ.2.1

/-- Removing exactly the empty and odd words subtracts the squared trace. -/
theorem sum_nonempty_even_frameCoeff_sq {ι σ : Type*} [Fintype σ] [DecidableEq σ]
    [LinearOrder ι] [Fintype ι] (A : Matrix σ σ ℂ) (β : ι → Matrix σ σ ℂ) :
    ∑ s ∈ (Finset.univ.filter fun s : Finset ι => Even s.card).erase ∅,
        frameCoeff A β s ^ 2 =
      (∑ s : Finset ι, frameCoeff A β s ^ 2) - A.trace.re ^ 2 := by
  have h : (∑ s : Finset ι with Even s.card, frameCoeff A β s ^ 2) =
      ∑ s : Finset ι, frameCoeff A β s ^ 2 := by
    refine Finset.sum_filter_of_ne fun s _ hs => ?_
    by_contra hn
    exact hs (by rw [frameCoeff_of_not_even A β hn, zero_pow (by decide : 2 ≠ 0)])
  rw [Finset.sum_erase_eq_sub (by simp), frameCoeff_empty, h]

/-- Selected-subsystem manuscript (2), with the broken line in its index
read as the nonempty even subsets of the first `2*m` Majoranas. -/
theorem defect_sq_le_sum_frameCoeff_sq (h : m ≤ n) {ψ : Spin n → ℂ}
    (hu : (∑ w, Complex.normSq (ψ w)) = 1)
    (hp : ∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) :
    defect m n h ψ ^ 2 ≤
      ∑ s ∈ (Finset.univ.filter fun s : Finset (Fin (2*m)) => Even s.card).erase ∅,
        frameCoeff (vecMulVec ψ (star ψ)) (prefixMajorana h) s ^ 2 := by
  have ht : (vecMulVec ψ (star ψ)).trace = 1 := by
    rw [← trace_reduceSpin h, ← marginal_eq_reduceSpin, trace_marginal, hu, Complex.ofReal_one]
  rw [sum_nonempty_even_frameCoeff_sq, ht, Complex.one_re, one_pow,
    ← localPurity_eq_sum_frameCoeff_sq h ψ hp]
  exact defect_sq_le_localPurity_sub_one h hu

end SYK
