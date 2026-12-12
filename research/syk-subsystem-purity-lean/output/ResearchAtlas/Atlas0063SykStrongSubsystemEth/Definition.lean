module

public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.InnerProductSpace.SingularValues
public import ResearchAtlas.Foundation.SYK

/-!
# Central-band eigenstates and their first-mode marginals

The first `m` Jordan–Wigner spins form the subsystem. Each eigenstate is tested
before taking the disorder probability.
[Atlas 63](../../../problem/0063-syk-strong-subsystem-eth/source/entry.md)
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped BigOperators

namespace ResearchAtlas.Atlas0063SykStrongSubsystemEth

/-- Every normalized positive-parity eigenvector whose energy lies in the closed
band `[-1,1]`, including every normalized superposition within a degenerate eigenspace. -/
def bandStates (n : ℕ) (J : Quartet n → ℝ) : Set (Spin n → ℂ) :=
  {ψ | (∑ w, Complex.normSq (ψ w)) = 1 ∧
    (∀ w, (∏ j, zSign (w j)) * ψ w = ψ w) ∧
    ∃ E ∈ Set.Icc (-1 : ℝ) 1, (hamiltonian n J).mulVec ψ = (E : ℂ) • ψ}

/-- The first `m` spins' density matrix. Appending a common environment word
to the ket and bra indices implements the partial trace in the prescribed basis. -/
def marginal (m n : ℕ) (h : m ≤ n) (ψ : Spin n → ℂ) : Matrix (Spin m) (Spin m) ℂ :=
  let amplitude (head : Spin m) (tail : Spin (n - m)) : ℂ :=
    ψ fun i => Fin.append head tail (i.cast (Nat.add_sub_of_le h).symm)
  fun a b => ∑ tail, amplitude a tail * star (amplitude b tail)

/-- The trace norm sums the Euclidean singular values with multiplicity. -/
def traceNorm {m : ℕ} (A : Matrix (Spin m) (Spin m) ℂ) : ℝ :=
  ∑ i ∈ Finset.range (2 ^ m), (Matrix.toEuclideanLin A).singularValues i

/-- Distance from the maximally mixed state, with the last `n-m` spins traced out. -/
def defect (m n : ℕ) (h : m ≤ n) (ψ : Spin n → ℂ) : ℝ :=
  traceNorm (marginal m n h ψ - ((2 : ℂ) ^ m)⁻¹ • 1)

open scoped Classical in
/-- Worst defect in one disorder sample. An empty band is assigned the full
penalty 2. The same totalization at `n ≤ m` only affects an initial finite segment. -/
def worstDefect (m n : ℕ) (J : Quartet n → ℝ) : ℝ :=
  if h : m < n then
    if (bandStates n J).Nonempty then
      sSup ((defect m n h.le) '' bandStates n J)
    else 2
  else 2

end ResearchAtlas.Atlas0063SykStrongSubsystemEth
