module

public import Mathlib.Basic.Complex.Basic
public import Mathlib.Data.Finset.Sort
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.Algebra.Ring.Parity

/-!
# Coefficients of the parity-averaged restriction

The state is represented by a density matrix. The Majoranas in the frame are
multiplied in increasing order. Parity averaging keeps exactly the even words.
-/

@[expose] public section

noncomputable section

namespace SYK

variable {n ι : Type*} [Fintype n] [DecidableEq n] [LinearOrder ι]

/-- Real Hermitian Majorana coefficient after parity averaging. -/
def frameCoeff (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) (s : Finset ι) : ℝ :=
  if Even s.card then
    (Complex.I ^ (s.card / 2) * (ρ * ((s.sort (· ≤ ·)).map β).prod).trace).re
  else 0

@[simp] lemma frameCoeff_empty (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) :
    frameCoeff ρ β ∅ = ρ.trace.re := by
  simp [frameCoeff]

lemma frameCoeff_of_not_even (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    {s : Finset ι} (hs : ¬ Even s.card) : frameCoeff ρ β s = 0 :=
  ite_eq_right hs

end SYK
