module

public import SYK.Majorana
public import Mathlib.Data.Finset.Sort
public import Mathlib.Algebra.Ring.Parity
public import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Tauto
public import Mathlib.Data.Fin.VecNotation
import Mathlib.Order.Fin.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Data.Fintype.BigOperators

/-!
# Ordered Clifford words and their trace orthogonality

Conjugation by each generator gives a sign. With an even number of
generators the resulting sign patterns distinguish every pair of supports,
including the empty and full sets. No irreducibility hypothesis is needed.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {ι σ : Type*} [LinearOrder ι] [Fintype σ] [DecidableEq σ]
variable {n : ℕ}

/-- Ordered raw product, without the Hermitian phase. -/
def wordOf (β : ι → Matrix σ σ ℂ) (s : Finset ι) : Matrix σ σ ℂ :=
  ((s.sort (· ≤ ·)).map β).prod

/-- The Atlas word in increasing, zero-based Majorana order. -/
def word (s : Finset (Fin (2 * n))) : Matrix (Spin n) (Spin n) ℂ :=
  wordOf (majorana n) s

@[simp] theorem wordOf_empty (β : ι → Matrix σ σ ℂ) : wordOf β ∅ = 1 := by
  simp [wordOf]

@[simp] theorem word_empty : word (∅ : Finset (Fin (2 * n))) = 1 :=
  wordOf_empty _

@[simp] theorem wordOf_singleton (β : ι → Matrix σ σ ℂ) (i : ι) :
    wordOf β {i} = β i := by
  simp [wordOf]

@[simp] theorem word_singleton (i : Fin (2 * n)) : word {i} = majorana n i :=
  wordOf_singleton _ _

omit [LinearOrder ι] in
theorem list_prod_unitary (β : ι → Matrix σ σ ℂ)
    (hh : ∀ i, (β i).IsHermitian) (hsq : ∀ i, β i * β i = 1) (l : List ι) :
    (l.map β).prodᴴ * (l.map β).prod = 1 := by
  induction l with
  | nil => simp
  | cons i l ih =>
    rw [List.map_cons, List.prod_cons, Matrix.conjTranspose_mul, (hh i).eq,
      mul_assoc, ← mul_assoc (β i), hsq, one_mul, ih]

theorem wordOf_unitary (β : ι → Matrix σ σ ℂ)
    (hh : ∀ i, (β i).IsHermitian) (hsq : ∀ i, β i * β i = 1) (s : Finset ι) :
    (wordOf β s)ᴴ * wordOf β s = 1 :=
  list_prod_unitary β hh hsq _

@[simp] theorem word_unitary (s : Finset (Fin (2 * n))) :
    (word s)ᴴ * word s = 1 :=
  wordOf_unitary (majorana n) majorana_hermitian majorana_mul_self s

/-- An operator anticommuting with all generators crosses a word with its parity sign. -/
theorem mul_wordOf_of_anticommute (β : ι → Matrix σ σ ℂ) (P : Matrix σ σ ℂ)
    (ha : ∀ i, P * β i = -(β i * P)) (s : Finset ι) :
    P * wordOf β s = ((-1 : ℂ) ^ s.card) • (wordOf β s * P) := by
  have aux (l : List ι) :
      P * (l.map β).prod = ((-1 : ℂ) ^ l.length) • ((l.map β).prod * P) := by
    induction l with
    | nil => simp
    | cons i l ih =>
      rw [List.map_cons, List.prod_cons, List.length_cons, ← mul_assoc, ha,
        neg_mul, mul_assoc, ih, Matrix.mul_smul, pow_succ, mul_neg_one, neg_smul,
        mul_assoc]
  simpa only [wordOf, Finset.length_sort] using aux (s.sort (· ≤ ·))

theorem parity_word (s : Finset (Fin (2 * n))) :
    parity n * word s = ((-1 : ℂ) ^ s.card) • (word s * parity n) :=
  mul_wordOf_of_anticommute (majorana n) (parity n) parity_majorana s

theorem parity_word_of_even {s : Finset (Fin (2 * n))} (h : Even s.card) :
    parity n * word s = word s * parity n := by
  rw [parity_word, h.neg_one_pow, one_smul]

theorem parity_word_of_odd {s : Finset (Fin (2 * n))} (h : Odd s.card) :
    parity n * word s = -(word s * parity n) := by
  rw [parity_word, h.neg_one_pow, neg_one_smul]

/-- The commuting or anticommuting sign is determined by support and degree. -/
theorem mul_wordOf_generator (β : ι → Matrix σ σ ℂ)
    (hac : ∀ ⦃i j⦄, i ≠ j → β i * β j = -(β j * β i)) (i : ι) (s : Finset ι) :
    β i * wordOf β s = if (i ∈ s ↔ Even s.card)
      then -(wordOf β s * β i) else wordOf β s * β i := by
  have aux (l : List ι) (hl : l.Nodup) :
      β i * (l.map β).prod = if (i ∈ l ↔ Even l.length)
        then -((l.map β).prod * β i) else (l.map β).prod * β i := by
    induction l with
    | nil => simp
    | cons j l ih =>
      obtain ⟨hj, htail⟩ := List.nodup_cons.mp hl
      simp only [List.map_cons, List.prod_cons, List.length_cons, List.mem_cons, Nat.even_add_one]
      by_cases e : i = j
      · subst j
        conv_lhs => rw [ih htail]
        by_cases he : Even l.length <;> simp [hj, he, mul_assoc]
      · rw [← mul_assoc, hac e, neg_mul, mul_assoc, ih htail]
        by_cases hm : i ∈ l <;> by_cases he : Even l.length <;>
          simp [e, hm, he, mul_assoc]
  simpa only [wordOf, Finset.mem_sort, Finset.length_sort] using
    aux (s.sort (· ≤ ·)) (s.sort_nodup _)

theorem word_sign_injective [Fintype ι] (hd : Even (Fintype.card ι))
    {s t : Finset ι}
    (h : ∀ i, (i ∈ s ↔ Even s.card) ↔ (i ∈ t ↔ Even t.card)) : s = t := by
  by_cases he : Even s.card ↔ Even t.card
  · ext i
    have hi := h i
    tauto
  · have hst : t = sᶜ := by
      ext i
      rw [Finset.mem_compl]
      have hi := h i
      tauto
    apply False.elim
    apply he
    rw [← Nat.even_add, hst, Finset.card_add_card_compl]
    exact hd

theorem trace_of_anticommute (P A : Matrix σ σ ℂ) (hsq : P * P = 1)
    (h : P * A = -(A * P)) : A.trace = 0 := by
  apply CharZero.eq_neg_self_iff.mp
  calc
    A.trace = (P * A * P).trace := by
      rw [Matrix.trace_mul_cycle, hsq, one_mul]
    _ = -A.trace := by rw [h, neg_mul, mul_assoc, hsq, mul_one, Matrix.trace_neg]

/-- Distinct words are orthogonal for the unnormalized Hilbert–Schmidt product. -/
theorem trace_wordOf_orthogonal [Fintype ι] (hd : Even (Fintype.card ι))
    (β : ι → Matrix σ σ ℂ)
    (hh : ∀ i, (β i).IsHermitian) (hsq : ∀ i, β i * β i = 1)
    (hac : ∀ ⦃i j⦄, i ≠ j → β i * β j = -(β j * β i)) (s t : Finset ι) :
    ((wordOf β s)ᴴ * wordOf β t).trace =
      if s = t then (Fintype.card σ : ℂ) else 0 := by
  by_cases e : s = t
  · subst t
    rw [ite_eq_left rfl, wordOf_unitary β hh hsq, Matrix.trace_one]
  rw [ite_eq_right e]
  obtain ⟨i, hi⟩ := not_forall.mp (mt (word_sign_injective hd (s := s) (t := t)) e)
  apply trace_of_anticommute (β i) _ (hsq i)
  have hu := mul_wordOf_generator β hac i s
  have hv := mul_wordOf_generator β hac i t
  by_cases hs : i ∈ s ↔ Even s.card
  · have ht : ¬(i ∈ t ↔ Even t.card) := fun ht => hi (iff_of_true hs ht)
    rw [ite_eq_left hs] at hu
    rw [ite_eq_right ht] at hv
    have hw := congrArg Matrix.conjTranspose hu
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_neg, Matrix.conjTranspose_mul,
      (hh i).eq] at hw
    rw [← mul_assoc, ← neg_neg (β i * (wordOf β s)ᴴ), ← hw, neg_mul,
      mul_assoc, hv, mul_assoc]
  · have ht : i ∈ t ↔ Even t.card := by tauto
    rw [ite_eq_right hs] at hu
    rw [ite_eq_left ht] at hv
    have hw := congrArg Matrix.conjTranspose hu
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, (hh i).eq] at hw
    rw [← mul_assoc, ← hw, mul_assoc, hv, mul_neg, mul_assoc]

/-- The full spin space has dimension `2^n`. -/
@[simp] theorem card_spin (n : ℕ) : Fintype.card (Spin n) = 2 ^ n := by
  simp [Spin]

theorem trace_word_orthogonal (s t : Finset (Fin (2 * n))) :
    ((word s)ᴴ * word t).trace = if s = t then (2 : ℂ) ^ n else 0 := by
  have h : Even (Fintype.card (Fin (2 * n))) := by
    rw [Fintype.card_fin]
    exact even_two_mul _
  simpa only [word, card_spin, Nat.cast_pow, Nat.cast_ofNat] using
    trace_wordOf_orthogonal h (majorana n) majorana_hermitian majorana_mul_self
      (fun ⦃_ _⦄ h => majorana_anticommute h) s t

/-- The increasing quartet at two complete sites. -/
def pairedQuartet {i j : Fin n} (h : i < j) : Quartet n :=
  ⟨![evenIndex i, oddIndex i, evenIndex j, oddIndex j], by
    apply Fin.strictMono_iff_lt_succ.mpr
    intro k
    fin_cases k
    · change 2 * i.val < 2 * i.val + 1
      omega
    · change 2 * i.val + 1 < 2 * j.val
      omega
    · change 2 * j.val < 2 * j.val + 1
      omega⟩

/-- The unsigned matrix in the sum of the Atlas Hamiltonian. -/
def quartetProduct (a : Quartet n) : Matrix (Spin n) (Spin n) ℂ :=
  majorana n (a.val 0) * majorana n (a.val 1) *
    majorana n (a.val 2) * majorana n (a.val 3)

theorem quartic_pair {i j : Fin n} (h : i < j) :
    quartetProduct (pairedQuartet h) = -(siteZ i * siteZ j) := by
  change majorana n (evenIndex i) * majorana n (oddIndex i) *
      majorana n (evenIndex j) * majorana n (oddIndex j) = _
  rw [mul_assoc _ (majorana n (evenIndex j)), majorana_pair, majorana_pair,
    Matrix.smul_mul, Matrix.mul_smul, smul_smul, Complex.I_mul_I, neg_one_smul]

theorem majorana_comm_pair {a b c : Fin (2 * n)} (hab : a ≠ b) (hac : a ≠ c) :
    majorana n a * (majorana n b * majorana n c) =
      majorana n b * majorana n c * majorana n a := by
  rw [← mul_assoc, majorana_anticommute hab, neg_mul, mul_assoc,
    majorana_anticommute hac, mul_neg, neg_neg, mul_assoc]

theorem quartetProduct_hermitian (a : Quartet n) : (quartetProduct a).IsHermitian := by
  have hinj : ∀ ⦃k l : Fin 4⦄, k ≠ l → a.val k ≠ a.val l :=
    fun ⦃_ _⦄ h => a.property.injective.ne h
  rw [Matrix.IsHermitian, quartetProduct, mul_assoc _ _ (majorana n (a.val 3)),
    Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
    (majorana_hermitian _).eq, (majorana_hermitian _).eq,
    (majorana_hermitian _).eq, (majorana_hermitian _).eq]
  rw [majorana_anticommute (hinj (show (3 : Fin 4) ≠ 2 by decide)),
    majorana_anticommute (hinj (show (1 : Fin 4) ≠ 0 by decide)), neg_mul_neg]
  rw [mul_assoc (majorana n (a.val 2)),
    majorana_comm_pair (hinj (show (3 : Fin 4) ≠ 0 by decide)) (hinj (show (3 : Fin 4) ≠ 1 by decide)),
    ← mul_assoc,
    majorana_comm_pair (hinj (show (2 : Fin 4) ≠ 0 by decide)) (hinj (show (2 : Fin 4) ≠ 1 by decide)),
    mul_assoc _ (majorana n (a.val 2))]

theorem parity_comm_pair (a b : Fin (2 * n)) :
    parity n * (majorana n a * majorana n b) = majorana n a * majorana n b * parity n := by
  rw [← mul_assoc, parity_majorana, neg_mul, mul_assoc, parity_majorana,
    mul_neg, neg_neg, mul_assoc]

theorem parity_comm_quartetProduct (a : Quartet n) :
    parity n * quartetProduct a = quartetProduct a * parity n := by
  unfold quartetProduct
  rw [mul_assoc _ _ (majorana n (a.val 3)), ← mul_assoc (parity n), parity_comm_pair,
    mul_assoc _ (parity n), parity_comm_pair]
  simp only [mul_assoc]

theorem hamiltonian_hermitian (J : Quartet n → ℝ) : (hamiltonian n J).IsHermitian := by
  classical
  unfold hamiltonian
  apply Matrix.IsHermitian.smul _ (by simp [IsSelfAdjoint])
  rw [Matrix.IsHermitian, Matrix.conjTranspose_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  change ((J a : ℂ) • quartetProduct a)ᴴ = (J a : ℂ) • quartetProduct a
  rw [Matrix.conjTranspose_smul, (quartetProduct_hermitian a).eq, Complex.star_def,
    Complex.conj_ofReal]

theorem parity_comm_hamiltonian (J : Quartet n → ℝ) :
    parity n * hamiltonian n J = hamiltonian n J * parity n := by
  classical
  unfold hamiltonian
  rw [Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_sum, Matrix.sum_mul]
  congr 1
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Matrix.mul_smul, Matrix.smul_mul]
  exact congrArg (fun A => (J a : ℂ) • A) (parity_comm_quartetProduct a)

/-- Pair coordinates separate distinct positive-parity words for odd `n`. -/
theorem exists_pair_separating (hn : Odd n) {x y : Spin n}
    (hx : (∏ j, zSign (x j)) = 1) (hy : (∏ j, zSign (y j)) = 1) (h : x ≠ y) :
    ∃ i j : Fin n, i < j ∧ zSign (x i) * zSign (x j) ≠ zSign (y i) * zSign (y j) := by
  by_contra hno
  have hp (i j : Fin n) : zSign (x i) * zSign (x j) = zSign (y i) * zSign (y j) := by
    rcases lt_trichotomy i j with hij | hij | hij
    · exact of_not_not fun he => hno ⟨i, j, hij, he⟩
    · subst j
      simp
    · rw [mul_comm, mul_comm (zSign (y i))]
      exact of_not_not fun he => hno ⟨j, i, hij, he⟩
  have hd : ∃ i, x i ≠ y i := not_forall.mp (mt funext h)
  obtain ⟨i, hi⟩ := hd
  have hi' : zSign (x i) = -zSign (y i) := by
    cases hxi : x i <;> cases hyi : y i <;> simp [hxi, hyi, zSign] at hi ⊢
  have hz (j : Fin n) : zSign (x j) = -zSign (y j) := by
    have hc := hp i j
    rw [hi', neg_mul] at hc
    have hyi : zSign (y i) ≠ 0 := by cases hyb : y i <;> simp [zSign]
    apply mul_left_cancel₀ hyi
    rw [mul_neg, ← hc, neg_neg]
  have he : (1 : ℂ) = -1 := by
    calc
      (1 : ℂ) = ∏ j, zSign (x j) := hx.symm
      _ = ∏ j, (-1 : ℂ) * zSign (y j) := Finset.prod_congr rfl fun j _ => by
        rw [hz, neg_one_mul]
      _ = -1 := by rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ,
        Fintype.card_fin, hn.neg_one_pow, hy, mul_one]
  exact one_ne_zero (CharZero.eq_neg_self_iff.mp he)


/-- The four-set in the increasing quartet convention used by Atlas. -/
def quarticSupport (a : Quartet n) : Finset (Fin (2 * n)) :=
  Finset.univ.image a.val

@[simp] theorem quarticSupport_card (a : Quartet n) : (quarticSupport a).card = 4 := by
  rw [quarticSupport, Finset.card_image_of_injective _ a.property.injective,
    Finset.card_univ, Fintype.card_fin]

theorem mem_quarticSupport (a : Quartet n) (i : Fin 4) : a.val i ∈ quarticSupport a :=
  Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩

theorem quartic_order (a : Quartet n) :
    a.val = (quarticSupport a).orderEmbOfFin (quarticSupport_card a) :=
  Finset.orderEmbOfFin_unique (quarticSupport_card a) (mem_quarticSupport a) a.property

theorem quarticSupport_injective : Function.Injective (quarticSupport (n := n)) := by
  intro a b h
  apply Subtype.ext
  rw [quartic_order b]
  exact Finset.orderEmbOfFin_unique _ (fun i => h ▸ mem_quarticSupport a i) a.property

theorem exists_quarticSupport (s : Finset (Fin (2 * n))) (hs : s.card = 4) :
    ∃ a : Quartet n, quarticSupport a = s :=
  ⟨⟨s.orderEmbOfFin hs, (s.orderEmbOfFin hs).strictMono⟩, s.image_orderEmbOfFin_univ hs⟩

theorem word_quarticSupport (a : Quartet n) :
    word (quarticSupport a) = quartetProduct a := by
  have h : List.finRange 4 = [0, 1, 2, 3] := by decide
  rw [word, wordOf, ← Finset.listMap_orderEmbOfFin_finRange _ (quarticSupport_card a),
    ← quartic_order a, h]
  simp only [List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one,
    quartetProduct, mul_assoc]

theorem quartetProduct_orthogonal (a b : Quartet n) :
    (quartetProduct a * quartetProduct b).trace =
      if a = b then (2 : ℂ)^n else 0 := by
  have h := trace_word_orthogonal (quarticSupport a) (quarticSupport b)
  rw [word_quarticSupport, word_quarticSupport, (quartetProduct_hermitian a).eq] at h
  simpa only [quarticSupport_injective.eq_iff] using h

theorem quartetProduct_sq (a : Quartet n) :
    quartetProduct a * quartetProduct a = 1 := by
  have h := word_unitary (quarticSupport a)
  rwa [word_quarticSupport, (quartetProduct_hermitian a).eq] at h

end SYK
