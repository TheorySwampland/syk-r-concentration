/-
The short proof of trace_tensor_prefix adapts ptrR_dual from
OpenAI/math, lean/OAI/MathematicalPhysics/PEPSMove/PartialTrace.lean,
231fff3d84657fd4e36282e32c099d048bbe6b68, Apache-2.0 (license/OpenAI).
The partial trace is inlined and the tensor homomorphism is replaced by
the Kronecker product. The index identification below is specific to Atlas.
-/
module

public import SYK.Marginal
public import SYK.Word
public import SYK.Coefficient
public import Mathlib.LinearAlgebra.Matrix.Kronecker
public import Mathlib.Algebra.BigOperators.Fin

/-!
# Prefix subsystem on the Atlas spin chain

The Jordan–Wigner string is supported on the prefix. Splitting a computational
basis index by the exact equivalence used in the marginal therefore turns its
matrix into a Kronecker product with the identity environment.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open Matrix
open scoped Kronecker

namespace SYK

/-- Matrix duality for a partial trace over the second index. -/
theorem trace_tensor_prefix {α β : Type*} [Fintype α] [Fintype β] [DecidableEq β]
    (A : Matrix (α × β) (α × β) ℂ) (X : Matrix α α ℂ) :
    (A * (X ⊗ₖ (1 : Matrix β β ℂ))).trace =
      (Matrix.of (fun x y => ∑ z, A (x, z) (y, z)) * X).trace := by
  simp [Matrix.trace, Matrix.mul_apply, Matrix.kroneckerMap, Fintype.sum_prod_type,
    Matrix.one_apply, Finset.sum_mul]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm

variable {m n : ℕ}

theorem joinSpin_castLE (h : m ≤ n) (x : Spin m) (z : Spin (n - m)) (i : Fin m) :
    joinSpin h (x, z) (i.castLE h) = x i := by
  rw [joinSpin_apply]
  exact Fin.append_left x z i

theorem joinSpin_bitToggle (h : m ≤ n) (x : Spin m) (z : Spin (n - m)) (i : Fin m) :
    bitToggle (i.castLE h) (joinSpin h (x, z)) = joinSpin h (bitToggle i x, z) := by
  funext j
  by_cases hj : j.val < m
  · let k : Fin m := ⟨j.val, hj⟩
    have hkj : j = k.castLE h := rfl
    rw [hkj, joinSpin_castLE]
    by_cases he : k = i
    · rw [he, bitToggle_same, bitToggle_same, joinSpin_castLE]
    · rw [bitToggle_ne (mt Fin.castLE_inj.mp he), bitToggle_ne he, joinSpin_castLE]
  · let k : Fin (n - m) := ⟨j.val - m, by omega⟩
    have hk : j.cast (Nat.add_sub_of_le h).symm = Fin.natAdd m k := by
      apply Fin.ext
      simp only [Fin.val_cast, Fin.val_natAdd, k]
      omega
    have hne : j ≠ i.castLE h := by
      intro e
      apply hj
      rw [e, Fin.val_castLE]
      exact i.isLt
    rw [bitToggle_ne hne, joinSpin_apply, joinSpin_apply, hk,
      Fin.append_right, Fin.append_right]

theorem jwPhase_joinSpin (h : m ≤ n) (a : Fin (2 * m)) (x : Spin m) (z : Spin (n - m)) :
    jwPhase (a.castLE (Nat.mul_le_mul_left 2 h)) (joinSpin h (x, z)) = jwPhase a x := by
  have ht : site (a.castLE (Nat.mul_le_mul_left 2 h)) = (site a).castLE h := rfl
  have hf {k : ℕ} (i : Fin k) : Finset.univ.filter (· < i) = Finset.Iio i := by
    ext j
    simp
  simp only [jwPhase, ht, hf, Fin.prod_Iio_castLE, joinSpin_castLE, Fin.val_castLE]

/-- The local Majorana, after exact basis reindexing. -/
theorem majorana_joinSpin (h : m ≤ n) (a : Fin (2 * m)) :
    (majorana n (a.castLE (Nat.mul_le_mul_left 2 h))).submatrix (joinSpin h) (joinSpin h) =
    majorana m a ⊗ₖ (1 : Matrix (Spin (n - m)) (Spin (n - m)) ℂ) := by
  apply Matrix.ext
  rintro ⟨x,z⟩ ⟨y,w⟩
  have ht : site (a.castLE (Nat.mul_le_mul_left 2 h)) = (site a).castLE h := rfl
  rw [Matrix.submatrix_apply, Matrix.kronecker_apply, majorana_apply, majorana_apply, ht,
    joinSpin_bitToggle, jwPhase_joinSpin, Matrix.one_apply]
  by_cases hzw : z = w <;> simp [hzw]

/-- Prefix Majoranas in their original order, acting on the entire chain. -/
def prefixMajorana (h : m ≤ n) (a : Fin (2 * m)) : Matrix (Spin n) (Spin n) ℂ :=
  majorana n (a.castLE (Nat.mul_le_mul_left 2 h))

theorem word_joinSpin (h : m ≤ n) (s : Finset (Fin (2 * m))) :
    (wordOf (prefixMajorana h) s).submatrix (joinSpin h) (joinSpin h) =
      word s ⊗ₖ (1 : Matrix (Spin (n - m)) (Spin (n - m)) ℂ) := by
  have aux (l : List (Fin (2 * m))) :
      (l.map (prefixMajorana h)).prod.submatrix (joinSpin h) (joinSpin h) =
        (l.map (majorana m)).prod ⊗ₖ (1 : Matrix (Spin (n - m)) (Spin (n - m)) ℂ) := by
    induction l with
    | nil => simp only [List.map_nil, List.prod_nil, submatrix_one_equiv, one_kronecker_one]
    | cons a l ih =>
      rw [List.map_cons, List.map_cons, List.prod_cons, List.prod_cons,
        ← Matrix.submatrix_mul_equiv _ _ _ (joinSpin h), ih]
      rw [show prefixMajorana h a = majorana n (a.castLE (Nat.mul_le_mul_left 2 h)) from rfl,
        majorana_joinSpin, ← Matrix.mul_kronecker_mul, one_mul]
  exact aux (s.sort (· ≤ ·))

theorem trace_reduceSpin_mul_word (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (s : Finset (Fin (2 * m))) :
    (reduceSpin m n h A * word s).trace = (A * wordOf (prefixMajorana h) s).trace := by
  have he := trace_tensor_prefix (A.submatrix (joinSpin h) (joinSpin h)) (word s)
  rw [← word_joinSpin h, Matrix.submatrix_mul_equiv] at he
  refine he.symm.trans ?_
  exact (joinSpin h).sum_comp (fun w => (A * wordOf (prefixMajorana h) s) w w)

theorem frameCoeff_reduceSpin (h : m ≤ n) (A : Matrix (Spin n) (Spin n) ℂ)
    (s : Finset (Fin (2 * m))) :
    frameCoeff (reduceSpin m n h A) (majorana m) s =
    frameCoeff A (prefixMajorana h) s := by
  have he := trace_reduceSpin_mul_word h A s
  unfold word wordOf at he
  rw [frameCoeff, frameCoeff, he]

end SYK
