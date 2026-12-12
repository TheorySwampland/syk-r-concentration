module

public import SYK.Replacement
public import SYK.ColumnMoment
public import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# One residual in a complex ordered word

The other directions may be chosen from the conditioning data. This file
derives the two real tests needed for the complex version of (19) and a
second-moment estimate on each conditional probability space.
-/

@[expose] public section

noncomputable section

namespace SYK

open MeasureTheory InnerProductSpace
open scoped Matrix ComplexOrder

variable {ι n E : Type*} [LinearOrder ι] [Fintype ι] [Fintype n] [DecidableEq n]
variable [NormedAddCommGroup E]

/-- The free input of the word is a bounded real-linear functional with
values in `ℂ`. Neither commutativity nor orthogonality is assumed. -/
theorem rawFrameCoeff_test_map [NormedSpace ℝ E] (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C : ℝ} (hC : 1 ≤ C) {s : Finset ι} {i : ι} (hi : i ∈ s)
    (u : ι → E) (hrest : ∀ j, j ≠ i → ‖u j‖ ≤ C) :
    ∃ L : E →L[ℝ] ℂ, ‖L‖ ≤ C ^ Fintype.card ι ∧
      ∀ x : E, rawFrameCoeff ρ (β ∘ Function.update u i x) s = L x := by
  let f (x : E) := rawFrameCoeff ρ (β ∘ Function.update u i x) s
  have hsub (x y : E) : f (x - y) = f x - f y := by
    refine (rawFrameCoeff_sub_at ρ hi ?_ ?_ ?_).symm
    · simp [map_sub]
    · intro j hj
      simp [Function.update_of_ne hj]
    · intro j hj
      simp [Function.update_of_ne hj]
  let A : E →+ ℂ := AddMonoidHom.ofMapSub f hsub
  have hA : ∀ x : E, ‖A x‖ ≤ C ^ Fintype.card ι * ‖x‖ := by
    intro x
    refine rawFrameCoeff_norm_of_small_column ρ β hρ hρ₁ hβ hC hi
      (Function.update u i x) ?_ ?_
    · rw [Function.update_self]
    · intro j hj
      rw [Function.update_of_ne hj]
      exact hrest j hj
  let L := A.toRealLinearMap (AddMonoidHomClass.continuous_of_bound A _ hA)
  exact ⟨L, L.opNorm_le_bound (pow_nonneg (zero_le_one.trans hC) _) hA, fun _ => rfl⟩

variable [InnerProductSpace ℝ E] [CompleteSpace E]
variable {Ω : Type*} [MeasurableSpace Ω]

/-- Conditional second moment for version (19) with unalternated complex
words. All choices except the one free column must already be fixed. -/
theorem rawFrameCoeff_test_second (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C : ℝ} (hC : 1 ≤ C) {s : Finset ι} {i : ι} (hi : i ∈ s)
    (u : ι → E) (hrest : ∀ j, j ≠ i → ‖u j‖ ≤ C)
    {μ : Measure Ω} {g : Ω → E} {κ : ℝ} (h : ColumnSecondMoment μ g κ)
    (hκ : 0 ≤ κ) :
    Integrable (fun ω => ‖rawFrameCoeff ρ (β ∘ Function.update u i (g ω)) s‖ ^ 2) μ ∧
      ∫ ω, ‖rawFrameCoeff ρ (β ∘ Function.update u i (g ω)) s‖ ^ 2 ∂μ ≤
        2 * κ * (C ^ Fintype.card ι) ^ 2 := by
  obtain ⟨L, hL, htest⟩ := rawFrameCoeff_test_map ρ β hρ hρ₁ hβ hC hi u hrest
  simp_rw [htest]
  exact h.complex_test hκ L hL

/-- Markov bound for the one-residual test. The use of `μ.real` is
justified by finiteness, independently of any measurability of an
adaptive choice of a new basis. -/
theorem rawFrameCoeff_test_tail (ρ : Matrix n n ℂ)
    (β : E →ₗ[ℝ] Matrix n n ℂ) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ v, (β v)ᴴ * β v = ((‖v‖ : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    {C : ℝ} (hC : 1 ≤ C) {s : Finset ι} {i : ι} (hi : i ∈ s)
    (u : ι → E) (hrest : ∀ j, j ≠ i → ‖u j‖ ≤ C)
    {μ : Measure Ω} [IsFiniteMeasure μ] {g : Ω → E} {κ ε : ℝ}
    (h : ColumnSecondMoment μ g κ) (hκ : 0 ≤ κ) (hε : 0 < ε) :
    μ.real {ω | ε < ‖rawFrameCoeff ρ (β ∘ Function.update u i (g ω)) s‖} ≤
      2 * κ * (C ^ Fintype.card ι) ^ 2 / ε ^ 2 := by
  let f (ω : Ω) := ‖rawFrameCoeff ρ (β ∘ Function.update u i (g ω)) s‖
  obtain ⟨hint, hb⟩ := rawFrameCoeff_test_second ρ β hρ hρ₁ hβ hC hi u hrest h hκ
  have hm := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ (fun ω => sq_nonneg (f ω))) hint (ε ^ 2)
  have hs : {ω | ε < f ω} ⊆ {ω | ε ^ 2 ≤ f ω ^ 2} :=
    fun _ hx => pow_le_pow_left₀ hε.le (le_of_lt hx) 2
  refine (measureReal_mono hs).trans ?_
  apply (le_div_iff₀ (by positivity)).mpr
  rw [mul_comm]
  exact hm.trans hb

end SYK
