module

public import Mathlib.LinearAlgebra.Matrix.Defs
public import Mathlib.MeasureTheory.Constructions.Pi
public import Mathlib.Probability.Distributions.Gaussian.Real

/-!
# Quartic SYK on Jordan–Wigner spins

The quartic ensemble of [Atlas 5](../../../problem/0005-syk-sine2-universality/source/entry.md)
is given in the Jordan–Wigner basis fixed by
[Atlas 63](../../../problem/0063-syk-strong-subsystem-eth/source/entry.md).
With `m = N/2` spins, a basis vector is a binary word. The Jordan–Wigner matrices at
site `s` are a Pauli `Z` on each preceding site and `X`, respectively `Y`, on site `s`.
Their ordered product multiplied by `(-i)^m` is the product of all the Pauli `Z`'s.
-/

@[expose] public section

noncomputable section

open MeasureTheory ProbabilityTheory
open scoped BigOperators

namespace ResearchAtlas.Foundation.SYK

/-- A computational basis state for the full complex spinor space. -/
abbrev Spin (m : ℕ) : Type := Fin m → Bool

/-- The eigenvalue of the one-site Pauli Z matrix on a basis bit. -/
def zSign (bit : Bool) : ℂ := if bit then -1 else 1

open scoped Classical in
/-- Matrix elements of the `a`-th Majorana, numbered from zero, on `m` spins.
At the flipped site the input bit contributes `i Z` for an odd-numbered Majorana
(the Pauli Y action on a basis vector) and 1 for an even-numbered Majorana. -/
def majorana (m : ℕ) (a : Fin (2 * m)) : Matrix (Spin m) (Spin m) ℂ :=
  let s : Fin m := ⟨a.val / 2, Nat.div_lt_of_lt_mul a.isLt⟩
  fun out input =>
    if out = Function.update input s (!(input s)) then
      (∏ t ∈ Finset.univ.filter (· < s), zSign (input t)) *
        (if a.val % 2 = 0 then 1 else Complex.I * zSign (input s))
    else 0

/-- Each unordered quartic coupling is indexed once, in increasing Majorana order. -/
abbrev Quartet (m : ℕ) : Type := {a : Fin 4 → Fin (2 * m) // StrictMono a}

open scoped Classical in
/-- Independent mean-zero, variance-one real Gaussian couplings. -/
def couplingLaw (m : ℕ) : Measure (Quartet m → ℝ) :=
  Measure.pi fun _ => gaussianReal 0 1

open scoped Classical in
/-- The quartic Hamiltonian on the full chain, with variance-one spectral normalization. -/
def hamiltonian (m : ℕ) (J : Quartet m → ℝ) : Matrix (Spin m) (Spin m) ℂ :=
  (-(Real.sqrt ((2 * m).choose 4 : ℝ))⁻¹ : ℝ) •
    ∑ a : Quartet m, (J a : ℂ) •
      (majorana m (a.val 0) * majorana m (a.val 1) *
       majorana m (a.val 2) * majorana m (a.val 3))

/-- The subsequence starts at `k = 1`. Here `j = k - 1`, and `2 m = 8k + 2`. -/
def spinCount (j : ℕ) : ℕ := 4 * (j + 1) + 1

end ResearchAtlas.Foundation.SYK
