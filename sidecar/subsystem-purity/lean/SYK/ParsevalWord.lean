module

public import SYK.ParsevalBasis
public import SYK.Word

/-!
# Completeness of the Atlas Clifford basis

The words are raw ascending products. No special cases at zero modes or
at the empty word are dropped in the completeness argument.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix

namespace SYK

variable {n : ℕ}

theorem card_word (n : ℕ) : Fintype.card (Finset (Fin (2 * n))) =
    Fintype.card (Spin n) * Fintype.card (Spin n) := by
  rw [Fintype.card_finset, Fintype.card_fin, card_spin, two_mul, pow_add]

theorem linearIndependent_word (n : ℕ) : LinearIndependent ℂ (word (n := n)) :=
  linearIndependent_trace_family word
    (pow_ne_zero n (two_ne_zero : (2 : ℂ) ≠ 0)) trace_word_orthogonal

/-- Expansion in the unphased words. The factor on the left is the spin dimension. -/
theorem word_expansion (A : Matrix (Spin n) (Spin n) ℂ) :
    ((2 : ℂ) ^ n) • A = ∑ s : Finset (Fin (2 * n)), ((word s)ᴴ * A).trace • word s :=
  trace_family_expansion word
    (pow_ne_zero n (two_ne_zero : (2 : ℂ) ≠ 0)) trace_word_orthogonal (card_word n) A

theorem word_pairing (A B : Matrix (Spin n) (Spin n) ℂ) :
    (2 : ℂ) ^ n * (A * B).trace =
      ∑ s : Finset (Fin (2 * n)), ((word s)ᴴ * A).trace * (B * word s).trace :=
  trace_family_pairing word
    (pow_ne_zero n (two_ne_zero : (2 : ℂ) ≠ 0)) trace_word_orthogonal (card_word n) A B

/-- Parseval's identity for an arbitrary Hermitian matrix on all spins. -/
theorem word_parseval (A : Matrix (Spin n) (Spin n) ℂ) (hA : A.IsHermitian) :
    (2 : ℝ) ^ n * (A * A).trace.re =
      ∑ s : Finset (Fin (2 * n)), Complex.normSq (A * word s).trace := by
  refine trace_family_normSq word (pow_ne_zero n two_ne_zero) ?_ (card_word n) A hA
  intro s t
  rw [trace_word_orthogonal, Complex.ofReal_pow, Complex.ofReal_ofNat]

end SYK
