module

public import SYK.ParsevalColumn

/-!
# Local state of a frame without choosing spin lifts

The entries of the restricted state are finite sums of ordered traces.
Continuity can thus be proved before constructing a lift. A lift, when
available, supplies positivity and identifies this state with the physical
partial trace. Its sign has no effect on the formula.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open Matrix
open scoped Matrix ComplexOrder

namespace SYK

variable {ι σ : Type*} [LinearOrder ι] [Fintype σ] [DecidableEq σ]
variable {m n : ℕ}

theorem wordOf_intertwine (U : Matrix σ σ ℂ) (β γ : ι → Matrix σ σ ℂ)
    (h : ∀ i, U * β i = γ i * U) (s : Finset ι) :
    U * wordOf β s = wordOf γ s * U := by
  have aux (l : List ι) : U * (l.map β).prod = (l.map γ).prod * U := by
    induction l with
    | nil => simp
    | cons a l ih =>
      rw [List.map_cons, List.map_cons, List.prod_cons, List.prod_cons, ← Matrix.mul_assoc,
        h, Matrix.mul_assoc, ih, Matrix.mul_assoc]
  exact aux (s.sort (· ≤ ·))

theorem trace_wordOf_intertwine (A U : Matrix σ σ ℂ) (β γ : ι → Matrix σ σ ℂ)
    (hu : U * Uᴴ = 1) (h : ∀ i, U * β i = γ i * U) (s : Finset ι) :
    (A * wordOf γ s).trace = (Uᴴ * A * U * wordOf β s).trace := by
  symm
  rw [Matrix.mul_assoc, Matrix.mul_assoc, wordOf_intertwine U β γ h,
    trace_mul_comm Uᴴ, Matrix.mul_assoc, Matrix.mul_assoc, hu, Matrix.mul_one]

theorem frameCoeff_intertwine (A U : Matrix σ σ ℂ) (β γ : ι → Matrix σ σ ℂ)
    (hu : U * Uᴴ = 1) (h : ∀ i, U * β i = γ i * U) (s : Finset ι) :
    frameCoeff A γ s = frameCoeff (Uᴴ * A * U) β s := by
  have he := trace_wordOf_intertwine A U β γ hu h s
  unfold wordOf at he
  rw [frameCoeff, frameCoeff, he]

/-- Formula in canonical local spin coordinates. The use of the unphased basis
requires conjugating its trace coefficients. Odd words have been discarded. -/
def frameReduction (A : Matrix σ σ ℂ) (β : Fin (2 * m) → Matrix σ σ ℂ) :
    Matrix (Spin m) (Spin m) ℂ :=
  ((2 : ℂ) ^ m)⁻¹ • ∑ s : Finset (Fin (2 * m)),
    star (if Even s.card then (A * wordOf β s).trace else 0) • word s

theorem frameReduction_eq_of_trace (A : Matrix σ σ ℂ)
    (β : Fin (2 * m) → Matrix σ σ ℂ) (B : Matrix (Spin m) (Spin m) ℂ)
    (hh : B.IsHermitian)
    (ht : ∀ s, (B * word s).trace = if Even s.card then (A * wordOf β s).trace else 0) :
    frameReduction A β = B := by
  have hf (s : Finset (Fin (2 * m))) :
      star (if Even s.card then (A * wordOf β s).trace else 0) = ((word s)ᴴ * B).trace := by
    rw [← ht s, ← trace_conjTranspose, conjTranspose_mul, hh.eq]
  unfold frameReduction
  simp_rw [hf]
  rw [← word_expansion, inv_smul_smul₀ (pow_ne_zero m two_ne_zero)]

theorem frameReduction_of_intertwine (h : m ≤ n) (A U : Matrix (Spin n) (Spin n) ℂ)
    (β : Fin (2 * m) → Matrix (Spin n) (Spin n) ℂ)
    (hA : A.PosSemidef) (hu : U * Uᴴ = 1) (hβ : ∀ i, U * prefixMajorana h i = β i * U) :
    frameReduction A β = averagedReduction h (Uᴴ * A * U) := by
  apply frameReduction_eq_of_trace A β _
    (posSemidef_averagedReduction h (hA.conjTranspose_mul_mul_same U)).isHermitian
  intro s
  rw [trace_wordOf_intertwine A U _ _ hu hβ]
  exact trace_averagedReduction_word h _ s

/-- The parity average can be performed on the original state, before moving
to an adapted spin basis. This version works for orientation-reversing lifts. -/
theorem frameReduction_eq_reduceSpin (h : m ≤ n) (A U : Matrix (Spin n) (Spin n) ℂ)
    (β : Fin (2 * m) → Matrix (Spin n) (Spin n) ℂ)
    (hA : A.PosSemidef) (hu : U * Uᴴ = 1) (hβ : ∀ i, U * prefixMajorana h i = β i * U)
    (hp : ∀ i, parity n * β i = -(β i * parity n)) :
    frameReduction A β = reduceSpin m n h (Uᴴ * parityAverage A * U) := by
  apply frameReduction_eq_of_trace A β _
    (posSemidef_reduceSpin h ((posSemidef_parityAverage hA).conjTranspose_mul_mul_same U)).isHermitian
  intro s
  rw [trace_reduceSpin_mul_word, ← trace_wordOf_intertwine _ U _ _ hu hβ]
  exact trace_parityAverage_wordOf A β hp s

/-- The state and the frame may both vary. -/
theorem continuous_wordOf {X : Type*} [TopologicalSpace X]
    {β : X → ι → Matrix σ σ ℂ} (hβ : ∀ i, Continuous fun x => β x i) (s : Finset ι) :
    Continuous fun x => wordOf (β x) s :=
  continuous_list_prod (f := fun i x => β x i) (s.sort (· ≤ ·)) fun i _ => hβ i

theorem continuous_frameCoeff {X : Type*} [TopologicalSpace X] {A : X → Matrix σ σ ℂ}
    {β : X → ι → Matrix σ σ ℂ} (hA : Continuous A)
    (hβ : ∀ i, Continuous fun x => β x i) (s : Finset ι) :
    Continuous fun x => frameCoeff (A x) (β x) s := by
  by_cases hs : Even s.card
  · simp only [frameCoeff, ite_eq_left hs]
    exact Complex.continuous_re.comp
      (continuous_const.mul (hA.matrix_mul (continuous_wordOf hβ s)).matrix_trace)
  · simp only [frameCoeff, ite_eq_right hs]
    exact continuous_const

theorem continuous_frameReduction {X : Type*} [TopologicalSpace X] {A : X → Matrix σ σ ℂ}
    {β : X → Fin (2 * m) → Matrix σ σ ℂ} (hA : Continuous A)
    (hβ : ∀ i, Continuous fun x => β x i) :
    Continuous fun x => frameReduction (A x) (β x) := by
  unfold frameReduction
  refine Continuous.smul (continuous_const (y := ((2 : ℂ)^m)⁻¹)) ?_
  refine continuous_finsetSum _ fun s _ => ?_
  by_cases hs : Even s.card
  · simp only [ite_eq_left hs]
    exact (hA.matrix_mul (continuous_wordOf hβ s)).matrix_trace.star.smul continuous_const
  · simp only [ite_eq_right hs]
    exact continuous_const

end SYK
