module

public import SYK.Word
public import SYK.EvenSpace
public import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Complex.BigOperators

/-!
# Positive-sector trace and the true SYK normalization

The positive-sector projector has trace weight one half. For a product of
two quartic words at most eight directions occur, so one unused generator
makes the parity-weighted trace vanish when `N > 8`.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {n : ℕ}

open scoped Classical in
theorem card_quartet (n : ℕ) : Fintype.card (Quartet n) = (2 * n).choose 4 := by
  let S := (Finset.univ : Finset (Fin (2 * n))).powersetCard 4
  let f : Quartet n → S := fun a => ⟨quarticSupport a, by simp [S]⟩
  have hf : Function.Bijective f := by
    constructor
    · intro a b h
      exact quarticSupport_injective (congrArg Subtype.val h)
    · intro s
      obtain ⟨a, ha⟩ := exists_quarticSupport s.val (Finset.mem_powersetCard.mp s.property).2
      exact ⟨a, Subtype.ext ha⟩
  rw [Fintype.card_congr (Equiv.ofBijective f hf), Fintype.card_coe, Finset.card_powersetCard,
    Finset.card_univ, Fintype.card_fin]

/-- Restrict both computational indices to positive parity. -/
def positiveBlock (A : Matrix (Spin n) (Spin n) ℂ) : Matrix (EvenSpin n) (EvenSpin n) ℂ :=
  A.submatrix Subtype.val Subtype.val

@[simp] theorem positiveBlock_apply (A : Matrix (Spin n) (Spin n) ℂ)
    (x y : EvenSpin n) : positiveBlock A x y = A x.val y.val := rfl

@[simp] theorem positiveBlock_one :
    positiveBlock (1 : Matrix (Spin n) (Spin n) ℂ) = 1 :=
  Matrix.submatrix_one _ Subtype.val_injective

/-- Multiplication on the fixed parity block requires no arbitrary basis. -/
theorem positiveBlock_mul {A : Matrix (Spin n) (Spin n) ℂ}
    (hp : parity n * A = A * parity n) (B : Matrix (Spin n) (Spin n) ℂ) :
    positiveBlock (A * B) = positiveBlock A * positiveBlock B := by
  ext x y
  symm
  apply Fintype.sum_of_injective (fun z : EvenSpin n => z.val) Subtype.val_injective
    (fun z => A x.val z.val * B z.val y.val) (fun z => A x.val z * B z y.val)
  · intro z hz
    have hne : (∏ j, zSign (z j)) ≠ 1 := fun h => hz ⟨⟨z, h⟩, rfl⟩
    have he := congrArg (fun M => M x.val z) hp
    change (parity n * A) x.val z = (A * parity n) x.val z at he
    rw [parity, Matrix.diagonal_mul, Matrix.mul_diagonal, x.property, one_mul,
      mul_comm (A x.val z)] at he
    rw [eq_zero_of_mul_eq_self_left hne he.symm, zero_mul]
  · intro z
    rfl

theorem positiveBlock_pow {A : Matrix (Spin n) (Spin n) ℂ}
    (hp : parity n * A = A * parity n) (k : ℕ) :
    positiveBlock (A ^ k) = positiveBlock A ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ', positiveBlock_mul hp, ih, pow_succ']

/-- Diagonal projection by `(1 + P) / 2` expressed without division. -/
theorem trace_positive_block (A : Matrix (Spin n) (Spin n) ℂ) :
    2 * (positiveBlock A).trace = A.trace + (parity n * A).trace := by
  simp only [Matrix.trace, Matrix.diag_apply, positiveBlock_apply, parity, Matrix.diagonal_mul,
    Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Fintype.sum_of_injective (fun x : EvenSpin n => x.val) Subtype.val_injective
  · intro x hx
    have hne : (∏ j, zSign (x j)) ≠ 1 := fun h => hx ⟨⟨x, h⟩, rfl⟩
    have he := (mul_self_eq_one_iff.mp (zprod_mul_self Finset.univ x)).resolve_left hne
    rw [he, neg_one_mul, add_neg_cancel]
  · intro x
    rw [x.property, one_mul, two_mul]

theorem majorana_comm_quartetProduct {i : Fin (2 * n)} {a : Quartet n}
    (hi : i ∉ quarticSupport a) :
    majorana n i * quartetProduct a = quartetProduct a * majorana n i := by
  have hm := mul_wordOf_generator (majorana n) (fun ⦃_ _⦄ h => majorana_anticommute h)
    i (quarticSupport a)
  have he : Even (quarticSupport a).card := by rw [quarticSupport_card]; exact ⟨2, rfl⟩
  rw [ite_eq_right (fun h => hi (h.mpr he))] at hm
  rw [← word_quarticSupport]
  exact hm

/-- Inserting parity into the trace vanishes because a direction is unused. -/
theorem trace_parity_quartetProduct_pair (hn : 8 < 2 * n) (a b : Quartet n) :
    (parity n * (quartetProduct a * quartetProduct b)).trace = 0 := by
  let S := quarticSupport a ∪ quarticSupport b
  have hc : S.card < Fintype.card (Fin (2 * n)) := by
    have h := Finset.card_union_le (quarticSupport a) (quarticSupport b)
    rw [quarticSupport_card, quarticSupport_card] at h
    rw [Fintype.card_fin]
    exact h.trans_lt hn
  obtain ⟨i, _, hi⟩ := Finset.exists_mem_notMem_of_card_lt_card
    (show S.card < (Finset.univ : Finset (Fin (2 * n))).card from hc)
  have hia : i ∉ quarticSupport a := fun h => hi (Finset.mem_union.mpr (.inl h))
  have hib : i ∉ quarticSupport b := fun h => hi (Finset.mem_union.mpr (.inr h))
  apply trace_of_anticommute (majorana n i) _ (majorana_mul_self i)
  have hp : majorana n i * parity n = -(parity n * majorana n i) := by
    rw [parity_majorana, neg_neg]
  rw [← mul_assoc, hp, neg_mul, mul_assoc, ← mul_assoc (majorana n i),
    majorana_comm_quartetProduct hia, mul_assoc (quartetProduct a),
    majorana_comm_quartetProduct hib]
  simp only [mul_assoc]

/-- The actual signed quartic on the positive sector. -/
def evenQuartic (a : Quartet n) : Matrix (EvenSpin n) (EvenSpin n) ℂ :=
  -positiveBlock (quartetProduct a)

theorem evenQuartic_hermitian (a : Quartet n) : (evenQuartic a).IsHermitian :=
  ((quartetProduct_hermitian a).submatrix Subtype.val).neg

@[simp] theorem evenQuartic_sq (a : Quartet n) :
    evenQuartic a * evenQuartic a = 1 := by
  rw [evenQuartic, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
    quartetProduct_sq, positiveBlock_one]

theorem evenQuartic_orthogonal (hn : 8 < 2 * n) (a b : Quartet n) :
    (evenQuartic a * evenQuartic b).trace =
      if a = b then (Fintype.card (EvenSpin n) : ℂ) else 0 := by
  by_cases he : a = b
  · subst b
    rw [ite_eq_left rfl, evenQuartic_sq, Matrix.trace_one]
  rw [ite_eq_right he, evenQuartic, evenQuartic, neg_mul_neg,
    ← positiveBlock_mul (parity_comm_quartetProduct a)]
  have h := trace_positive_block (quartetProduct a * quartetProduct b)
  rw [trace_parity_quartetProduct_pair hn, quartetProduct_orthogonal, ite_eq_right he,
    add_zero] at h
  exact (mul_eq_zero.mp h).resolve_left two_ne_zero

open scoped Classical in
theorem evenHamiltonian_quartic (J : Quartet n → ℝ) :
    evenHamiltonian n J = (Real.sqrt ((2 * n).choose 4 : ℝ))⁻¹ •
      ∑ a : Quartet n, (J a : ℂ) • evenQuartic a := by
  classical
  ext x y
  simp only [evenHamiltonian_apply, hamiltonian, Matrix.smul_apply, Matrix.sum_apply,
    evenQuartic, Matrix.neg_apply, positiveBlock_apply, quartetProduct,
    neg_smul, smul_neg, Finset.sum_neg_distrib]

open scoped Classical in
theorem trace_evenQuartic_sum_sq (hn : 8 < 2 * n) (J : Quartet n → ℝ) :
    ((∑ a : Quartet n, (J a : ℂ) • evenQuartic a) ^ 2).trace =
      (Fintype.card (EvenSpin n) : ℂ) * ∑ a : Quartet n, (J a : ℂ) ^ 2 := by
  classical
  rw [pow_two, Matrix.sum_mul, Matrix.trace_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Matrix.mul_sum, Matrix.trace_sum, Finset.sum_eq_single a]
  · rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul, Matrix.trace_smul,
      evenQuartic_orthogonal hn, ite_eq_left rfl, smul_eq_mul, smul_eq_mul]
    ring
  · intro b _ h
    rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul, Matrix.trace_smul,
      evenQuartic_orthogonal hn, ite_eq_right (Ne.symm h), smul_zero, smul_zero]
  · simp

open scoped Classical in
/-- Exact normalized positive trace, with the binomial denominator unchanged. -/
theorem evenHamiltonian_second (hn : 8 < 2 * n) (J : Quartet n → ℝ) :
    ((evenHamiltonian n J ^ 2).trace).re / Fintype.card (EvenSpin n) =
      (∑ a : Quartet n, J a ^ 2) / ((2 * n).choose 4 : ℝ) := by
  classical
  have hs : (∑ a : Quartet n, (J a : ℂ) ^ 2) =
      ((∑ a : Quartet n, J a ^ 2 : ℝ) : ℂ) := by
    simp only [Complex.ofReal_sum, Complex.ofReal_pow]
  have hc : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  rw [evenHamiltonian_quartic, pow_two, Matrix.smul_mul, Matrix.mul_smul, smul_smul,
    ← pow_two, ← pow_two, inv_pow, Real.sq_sqrt (by positivity), Matrix.trace_smul,
    trace_evenQuartic_sum_sq hn, hs, Complex.smul_re, smul_eq_mul,
    ← Complex.ofReal_natCast, ← Complex.ofReal_mul, Complex.ofReal_re]
  rw [← mul_assoc, mul_comm _ (Fintype.card (EvenSpin n) : ℝ), mul_assoc,
    mul_div_cancel_left₀ _ hc, div_eq_mul_inv, mul_comm]

end SYK
