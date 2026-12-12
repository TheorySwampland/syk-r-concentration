module

public import ResearchAtlas.Foundation.SYK
public import Mathlib.LinearAlgebra.Matrix.Hermitian
public import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Star.BigOperators

/-!
# Jordan–Wigner identities in the Atlas computational basis

The site of a Majorana is its zero-based index divided by two.
Flipping site `j` changes the sign of the column amplitude of `a` precisely
when `2*j < a`. This accounts for both the parity string and the local Y.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Matrix

namespace SYK

variable {n : ℕ}

/-- Zero-based site of a Clifford generator. -/
def site (a : Fin (2 * n)) : Fin n :=
  ⟨a.val / 2, Nat.div_lt_of_lt_mul a.isLt⟩

/-- The generator with a local X. -/
def evenIndex (j : Fin n) : Fin (2 * n) := ⟨2 * j.val, by omega⟩

/-- The generator with a local Y. -/
def oddIndex (j : Fin n) : Fin (2 * n) := ⟨2 * j.val + 1, by omega⟩

@[simp] theorem site_evenIndex (j : Fin n) : site (evenIndex j) = j := by
  apply Fin.ext
  change 2 * j.val / 2 = j.val
  omega

@[simp] theorem site_oddIndex (j : Fin n) : site (oddIndex j) = j := by
  apply Fin.ext
  change (2 * j.val + 1) / 2 = j.val
  omega

def bitToggle (j : Fin n) (x : Spin n) : Spin n :=
  Function.update x j (!(x j))

@[simp] theorem bitToggle_same (j : Fin n) (x : Spin n) :
    bitToggle j x j = !(x j) := by simp [bitToggle]

theorem bitToggle_ne {i j : Fin n} (h : i ≠ j) (x : Spin n) :
    bitToggle j x i = x i := Function.update_of_ne h _ _

@[simp] theorem bitToggle_bitToggle (j : Fin n) (x : Spin n) :
    bitToggle j (bitToggle j x) = x := by
  simp [bitToggle]

theorem bitToggle_comm (j k : Fin n) (x : Spin n) :
    bitToggle j (bitToggle k x) = bitToggle k (bitToggle j x) := by
  by_cases h : j = k
  · rw [h]
  unfold bitToggle
  rw [Function.update_of_ne h, Function.update_of_ne (Ne.symm h),
    Function.update_comm (Ne.symm h)]

@[simp] theorem zSign_not (b : Bool) : zSign (!b) = -zSign b := by
  cases b <;> simp [zSign]

@[simp] theorem zSign_mul_self (b : Bool) : zSign b * zSign b = 1 := by
  cases b <;> simp [zSign]

@[simp] theorem star_zSign (b : Bool) : star (zSign b) = zSign b := by
  cases b <;> simp [zSign]

theorem zprod_toggle_of_notMem {s : Finset (Fin n)} {j : Fin n} (h : j ∉ s)
    (x : Spin n) :
    (∏ t ∈ s, zSign (bitToggle j x t)) = ∏ t ∈ s, zSign (x t) := by
  refine Finset.prod_congr rfl fun t ht => ?_
  rw [bitToggle_ne (show t ≠ j from fun e => h (e ▸ ht))]

theorem zprod_toggle_of_mem {s : Finset (Fin n)} {j : Fin n} (h : j ∈ s)
    (x : Spin n) :
    (∏ t ∈ s, zSign (bitToggle j x t)) = -(∏ t ∈ s, zSign (x t)) := by
  rw [← Finset.mul_prod_erase _ _ h, ← Finset.mul_prod_erase s (fun t => zSign (x t)) h,
    zprod_toggle_of_notMem (Finset.notMem_erase _ _), bitToggle_same, zSign_not, neg_mul]

theorem zprod_mul_self (s : Finset (Fin n)) (x : Spin n) :
    (∏ t ∈ s, zSign (x t)) * (∏ t ∈ s, zSign (x t)) = 1 := by
  rw [← Finset.prod_mul_distrib]
  simp

/-- Column phase before flipping the input bit. -/
def jwPhase (a : Fin (2 * n)) (x : Spin n) : ℂ :=
  (∏ t ∈ Finset.univ.filter (· < site a), zSign (x t)) *
    (if a.val % 2 = 0 then 1 else Complex.I * zSign (x (site a)))

theorem majorana_apply (a : Fin (2 * n)) (y x : Spin n) :
    majorana n a y x = if y = bitToggle (site a) x then jwPhase a x else 0 := by
  classical
  by_cases hy : y = bitToggle (site a) x
  · rw [ite_eq_left hy]
    unfold bitToggle site at hy
    by_cases hmod : a.val % 2 = 0 <;>
      simp only [majorana, hy, ↓reduceIte, jwPhase, site, hmod] <;>
      congr 8
  · rw [ite_eq_right hy]
    unfold bitToggle site at hy
    simp only [majorana, hy, ↓reduceIte]

theorem jwPhase_toggle (a : Fin (2 * n)) (j : Fin n) (x : Spin n) :
    jwPhase a (bitToggle j x) =
      if 2 * j.val < a.val then -jwPhase a x else jwPhase a x := by
  have ha : (site a).val = a.val / 2 := rfl
  unfold jwPhase
  rcases lt_trichotomy j (site a) with h | h | h
  · have hm : j ∈ Finset.univ.filter (· < site a) := by simp [h]
    rw [zprod_toggle_of_mem hm, bitToggle_ne h.ne', neg_mul, ite_eq_left (show 2 * j.val < a.val by omega)]
  · subst j
    rw [zprod_toggle_of_notMem (show site a ∉ Finset.univ.filter (· < site a) by simp), bitToggle_same, zSign_not]
    by_cases he : a.val % 2 = 0
    · rw [ite_eq_right (show ¬ 2 * (site a).val < a.val by omega), ite_eq_left he, ite_eq_left he]
    · simp only [ite_eq_left (show 2 * (site a).val < a.val by omega), ite_eq_right he, mul_neg]
  · have hm : j ∉ Finset.univ.filter (· < site a) := by simp [h.not_gt]
    rw [zprod_toggle_of_notMem hm, bitToggle_ne h.ne, ite_eq_right (show ¬ 2 * j.val < a.val by omega)]

theorem jwPhase_star (a : Fin (2 * n)) (x : Spin n) :
    star (jwPhase a x) = jwPhase a (bitToggle (site a) x) := by
  have hi : star Complex.I = -Complex.I := Complex.conj_I
  unfold jwPhase
  rw [zprod_toggle_of_notMem (show site a ∉ Finset.univ.filter (· < site a) by simp), bitToggle_same, zSign_not]
  split <;> simp only [star_mul, star_prod, star_zSign, hi, mul_one,
    mul_neg, neg_mul]
  ac_rfl

theorem jwPhase_norm (a : Fin (2 * n)) (x : Spin n) :
    jwPhase a (bitToggle (site a) x) * jwPhase a x = 1 := by
  unfold jwPhase
  rw [zprod_toggle_of_notMem (show site a ∉ Finset.univ.filter (· < site a) by simp), bitToggle_same, zSign_not,
    mul_mul_mul_comm, zprod_mul_self, one_mul]
  split
  · exact one_mul _
  · rw [mul_neg, neg_mul, mul_mul_mul_comm, Complex.I_mul_I, zSign_mul_self,
      mul_one, neg_neg]

theorem majorana_hermitian (a : Fin (2 * n)) : (majorana n a).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro y x
  rw [majorana_apply, majorana_apply]
  by_cases h : y = bitToggle (site a) x
  · subst y
    rw [bitToggle_bitToggle, ite_eq_left rfl, ite_eq_left rfl, jwPhase_star, bitToggle_bitToggle]
  · have h' : x ≠ bitToggle (site a) y := by
      intro he
      apply h
      rw [he, bitToggle_bitToggle]
    rw [ite_eq_right h, ite_eq_right h', star_zero]

theorem mul_majorana_apply (A : Matrix (Spin n) (Spin n) ℂ) (a : Fin (2 * n))
    (y x : Spin n) :
    (A * majorana n a) y x = A y (bitToggle (site a) x) * jwPhase a x := by
  rw [Matrix.mul_apply, Finset.sum_eq_single (bitToggle (site a) x)]
  · rw [majorana_apply, ite_eq_left rfl]
  · intro z _ hz
    rw [majorana_apply, ite_eq_right hz, mul_zero]
  · simp

theorem majorana_mul_apply (a b : Fin (2 * n)) (y x : Spin n) :
    (majorana n a * majorana n b) y x =
      if y = bitToggle (site a) (bitToggle (site b) x)
      then jwPhase a (bitToggle (site b) x) * jwPhase b x else 0 := by
  rw [mul_majorana_apply, majorana_apply, ite_mul, zero_mul]

@[simp] theorem majorana_mul_self (a : Fin (2 * n)) :
    majorana n a * majorana n a = 1 := by
  ext y x
  rw [majorana_mul_apply, bitToggle_bitToggle, jwPhase_norm, Matrix.one_apply]

theorem majorana_anticommute_of_lt {a b : Fin (2 * n)} (h : a < b) :
    majorana n a * majorana n b = -(majorana n b * majorana n a) := by
  have ha : (site a).val = a.val / 2 := rfl
  have hb : (site b).val = b.val / 2 := rfl
  ext y x
  rw [Matrix.neg_apply, majorana_mul_apply, majorana_mul_apply, bitToggle_comm (site a),
    jwPhase_toggle, jwPhase_toggle, ite_eq_left (show 2 * (site a).val < b.val by omega),
    ite_eq_right (show ¬ 2 * (site b).val < a.val by omega)]
  split <;> simp [mul_comm]

theorem majorana_anticommute {a b : Fin (2 * n)} (h : a ≠ b) :
    majorana n a * majorana n b = -(majorana n b * majorana n a) := by
  rcases lt_or_gt_of_ne h with h | h
  · exact majorana_anticommute_of_lt h
  · rw [majorana_anticommute_of_lt h, neg_neg]

/-- Pauli Z at site `j`. -/
def siteZ (j : Fin n) : Matrix (Spin n) (Spin n) ℂ :=
  Matrix.diagonal fun x => zSign (x j)

/-- Positive parity has diagonal entry `1`, as in Atlas `bandStates`. -/
def parity (n : ℕ) : Matrix (Spin n) (Spin n) ℂ :=
  Matrix.diagonal fun x => ∏ j, zSign (x j)

theorem parity_hermitian (n : ℕ) : (parity n).IsHermitian := by
  unfold parity Matrix.IsHermitian
  rw [Matrix.diagonal_conjTranspose]
  congr 1
  funext x
  simp only [Pi.star_apply, star_prod, star_zSign]

@[simp] theorem parity_mul_self (n : ℕ) : parity n * parity n = 1 := by
  unfold parity
  rw [Matrix.diagonal_mul_diagonal]
  simp only [zprod_mul_self, Matrix.diagonal_one]

theorem parity_majorana (a : Fin (2 * n)) :
    parity n * majorana n a = -(majorana n a * parity n) := by
  ext y x
  rw [parity, Matrix.diagonal_mul, Matrix.neg_apply, Matrix.mul_diagonal, majorana_apply]
  split
  · next h =>
      subst y
      rw [zprod_toggle_of_mem (Finset.mem_univ _), neg_mul, mul_comm]
  · simp

theorem majorana_pair (j : Fin n) :
    majorana n (evenIndex j) * majorana n (oddIndex j) = Complex.I • siteZ j := by
  have he : (evenIndex j).val % 2 = 0 := by unfold evenIndex; dsimp; omega
  have ho : (oddIndex j).val % 2 ≠ 0 := by unfold oddIndex; dsimp; omega
  ext y x
  rw [majorana_mul_apply, site_evenIndex, site_oddIndex, bitToggle_bitToggle,
    Matrix.smul_apply, siteZ, Matrix.diagonal_apply, smul_eq_mul]
  by_cases h : y = x
  · subst y
    simp only [↓reduceIte, jwPhase, he, ite_eq_right ho, site_evenIndex, site_oddIndex,
      zprod_toggle_of_notMem (show j ∉ Finset.univ.filter (· < j) by simp),
      mul_one, ← mul_assoc, zprod_mul_self, one_mul]
  · rw [ite_eq_right h, ite_eq_right h, mul_zero]

end SYK
