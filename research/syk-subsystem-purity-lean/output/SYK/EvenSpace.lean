module

public import ResearchAtlas.Foundation.SYK
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.NormNum

/-! # The positive-parity principal block of the Atlas Hamiltonian -/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK

namespace SYK

/-- Words of positive Jordan–Wigner parity. -/
abbrev EvenSpin (n : ℕ) := {w : Spin n // (∏ j, zSign (w j)) = 1}

open scoped Classical in
instance evenSpinFintype (n : ℕ) : Fintype (EvenSpin n) := Subtype.fintype _

/-- Restriction to the rows and columns of positive parity, with the original normalization. -/
def evenHamiltonian (n : ℕ) (J : Quartet n → ℝ) : Matrix (EvenSpin n) (EvenSpin n) ℂ :=
  (hamiltonian n J).submatrix Subtype.val Subtype.val

@[simp] theorem evenHamiltonian_apply {n : ℕ} (J : Quartet n → ℝ) (x y : EvenSpin n) :
    evenHamiltonian n J x y = hamiltonian n J x.val y.val := rfl

private theorem zSign_inj : Function.Injective zSign := by
  intro x y
  cases x <;> cases y <;> norm_num [zSign]

private theorem parity_sq (n : ℕ) (x : Spin n) :
    (∏ j, zSign (x j)) * (∏ j, zSign (x j)) = 1 := by
  rw [← Finset.prod_mul_distrib]
  exact Finset.prod_eq_one fun j _ => by cases x j <;> simp [zSign]

/-- The first bit is determined by the remaining bits on the even subspace. -/
theorem evenSpin_tail_bijective (n : ℕ) :
    Function.Bijective (fun x : EvenSpin (n + 1) => (Fin.tail x.val : Spin n)) := by
  have hhead (x : EvenSpin (n + 1)) :
      zSign (x.val 0) = ∏ j, zSign ((Fin.tail x.val : Spin n) j) := by
    have hp := x.property
    rw [Fin.prod_univ_succ] at hp
    change zSign (x.val 0) * (∏ j, zSign ((Fin.tail x.val : Spin n) j)) = 1 at hp
    exact left_inv_eq_right_inv hp (parity_sq n (Fin.tail x.val))
  constructor
  · intro x y h
    change (Fin.tail x.val : Spin n) = Fin.tail y.val at h
    have he : x.val 0 = y.val 0 := zSign_inj (by rw [hhead, hhead, h])
    apply Subtype.ext
    exact (Fin.cons_self_tail x.val).symm.trans
      ((congrArg₂ (fun (a : Bool) (v : Spin n) => (Fin.cons a v : Spin (n + 1))) he h).trans
        (Fin.cons_self_tail y.val))
  · intro v
    obtain ⟨a, ha⟩ : ∃ a, zSign a = ∏ j, zSign (v j) := by
      rcases mul_self_eq_one_iff.mp (parity_sq n v) with h | h
      · exact ⟨false, h.symm⟩
      · exact ⟨true, h.symm⟩
    have hp : (∏ j, zSign ((Fin.cons a v : Spin (n + 1)) j)) = 1 := by
      simp only [Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ, ha]
      exact parity_sq n v
    exact ⟨⟨Fin.cons a v, hp⟩, Fin.tail_cons (α := fun _ : Fin (n + 1) => Bool) a v⟩

theorem card_evenSpin {n : ℕ} (hn : 0 < n) : Fintype.card (EvenSpin n) = 2 ^ (n - 1) := by
  cases n with
  | zero => exact False.elim (Nat.lt_irrefl 0 hn)
  | succ n =>
    rw [Fintype.card_of_bijective (evenSpin_tail_bijective n)]
    simp

end SYK
