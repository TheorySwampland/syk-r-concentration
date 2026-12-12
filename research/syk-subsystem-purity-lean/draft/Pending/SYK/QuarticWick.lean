module

public import TauCeti.Probability.Distributions.Gaussian.MomentRecursion
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Complex.BigOperators
public import Mathlib.Analysis.Matrix.Order
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# Wick contraction and a trace bound for Gaussian matrix sums

Use the product-measure recurrence with coordinate projections. All raw
coordinate moments are nonnegative. This allows a termwise comparison of
an arbitrary matrix trace moment with that of the scalar sum of the same
Gaussian variables. The quartic identity retains all three contractions.
-/

@[expose] public section

noncomputable section

open MeasureTheory ProbabilityTheory
open scoped Matrix ComplexOrder

namespace SYK.Wick

variable {κ ι σ : Type*} [Fintype κ] [DecidableEq κ] [DecidableEq ι]

abbrev law (κ : Type*) [Fintype κ] : Measure (κ → ℝ) :=
  Measure.pi fun _ => gaussianReal 0 1

theorem integrable_prod (s : Finset ι) (f : ι → κ) :
    Integrable (fun x : κ → ℝ => ∏ j ∈ s, x (f j)) (law κ) := by
  simpa using IsGaussian.integrable_prod_clm (law κ) s
    (fun i => (ContinuousLinearMap.proj (f i) : (κ → ℝ) →L[ℝ] ℝ)) (fun _ => 0)

theorem contract (s : Finset ι) (f : ι → κ) (a : κ) :
    (∫ x : κ → ℝ, x a * ∏ i ∈ s, x (f i) ∂law κ) =
      ∑ i ∈ s, if f i = a then ∫ x : κ → ℝ, ∏ j ∈ s.erase i, x (f j) ∂law κ else 0 := by
  simpa [Pi.single_apply, ite_mul] using
    TauCeti.Probability.integral_eval_mul_prod_pi_gaussianReal s
      (fun i => (ContinuousLinearMap.proj (f i) : (κ → ℝ) →L[ℝ] ℝ)) (fun _ => 0) a

/-- Nonnegativity of the *integral*, even when the product has no fixed sign. -/
theorem prod_nonneg (s : Finset ι) (f : ι → κ) :
    0 ≤ ∫ x : κ → ℝ, ∏ j ∈ s, x (f j) ∂law κ := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with rfl | ⟨i, hi⟩
    · simp
    have he (x : κ → ℝ) :
        (∏ j ∈ s, x (f j)) = x (f i) * ∏ j ∈ s.erase i, x (f j) :=
      (Finset.mul_prod_erase _ (fun j => x (f j)) hi).symm
    simp_rw [he]
    rw [contract]
    refine Finset.sum_nonneg fun j _ => ?_
    split
    · exact ih _ (lt_of_le_of_lt (Finset.erase_subset _ _) (Finset.erase_ssubset hi))
    · exact le_rfl

theorem integral_pair (a b : κ) :
    (∫ x : κ → ℝ, x a * x b ∂law κ) = if b = a then 1 else 0 := by
  simpa using contract ({0} : Finset ℕ) (fun _ => b) a

/-- Pair the first coordinate with one of the remaining three. -/
theorem integral_four (a b c d : κ) :
    (∫ x : κ → ℝ, x a * (x b * (x c * x d)) ∂law κ) =
      (if b = a then if d = c then 1 else 0 else 0) +
      (if c = a then if d = b then 1 else 0 else 0) +
      (if d = a then if c = b then 1 else 0 else 0) := by
  have h := contract ({0, 1, 2} : Finset (Fin 3)) ![b,c,d] a
  have h₀ : ({0, 1, 2} : Finset (Fin 3)).erase 0 = {1, 2} := by decide
  have h₁ : ({0, 1, 2} : Finset (Fin 3)).erase 1 = {0, 2} := by decide
  have h₂ : ({0, 1, 2} : Finset (Fin 3)).erase 2 = {0, 1} := by decide
  have he₀ : (0 : Fin 3) ∉ ({1,2} : Finset (Fin 3)) := by decide
  have he₁ : (1 : Fin 3) ∉ ({2} : Finset (Fin 3)) := by decide
  have he₂ : (0 : Fin 3) ∉ ({1} : Finset (Fin 3)) := by decide
  have he₃ : (0 : Fin 3) ∉ ({2} : Finset (Fin 3)) := by decide
  simp only [Finset.sum_insert he₀, Finset.sum_insert he₁, Finset.sum_singleton,
    h₀, h₁, h₂, Finset.prod_insert he₀, Finset.prod_insert he₁, Finset.prod_insert he₂,
    Finset.prod_insert he₃, Finset.prod_singleton, integral_pair, add_assoc] at h
  rw [add_assoc]
  exact h

/-- Scalar comparison moments by a single recursion, counting all repeated labels. -/
theorem integral_sum_succ (κ : Type*) [Fintype κ] [DecidableEq κ] (p : ℕ) :
    (∫ x : κ → ℝ, (∑ a, x a) ^ (p + 2) ∂law κ) =
      ((p + 1 : ℕ) : ℝ) * (Fintype.card κ : ℝ) *
        ∫ x : κ → ℝ, (∑ a, x a) ^ p ∂law κ := by
  let L : (κ → ℝ) →L[ℝ] ℝ := ∑ a, ContinuousLinearMap.proj a
  have hL (x : κ → ℝ) : L x = ∑ a, x a := by
    simp [L, ContinuousLinearMap.sum_apply]
  have hs (k : κ) : L (Pi.single k 1) = 1 := by simp [hL, Pi.single_apply]
  let S := Finset.range (p + 1)
  have h := TauCeti.Probability.integral_clm_mul_prod_pi_gaussianReal
    S L (fun _ => L) (fun _ => 0)
  have he (i : ℕ) (hi : i ∈ S) : (S.erase i).card = p := by
    rw [Finset.card_erase_of_mem hi, Finset.card_range, Nat.add_sub_cancel]
  have hstep (i : ℕ) (hi : i ∈ S) :
      (∑ k, L (Pi.single k 1) * L (Pi.single k 1)) *
        (∫ x : κ → ℝ, ∏ _j ∈ S.erase i, (L x + 0) ∂law κ) =
      (Fintype.card κ : ℝ) * ∫ x : κ → ℝ, (∑ k, x k) ^ p ∂law κ := by
    simp only [hs, mul_one, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
      add_zero, Finset.prod_const, he i hi, hL]
  calc
    _ = ∫ x : κ → ℝ, L x * ∏ _i ∈ S, (L x + 0) ∂law κ := by
      simp only [hL, S, add_zero, Finset.prod_const, Finset.card_range, pow_succ' _ (p + 1)]
    _ = _ := by
      refine h.trans ?_
      rw [Finset.sum_congr rfl hstep, Finset.sum_const, nsmul_eq_mul,
        Finset.card_range, mul_assoc]

theorem integral_sum_six (κ : Type*) [Fintype κ] [DecidableEq κ] :
    (∫ x : κ → ℝ, (∑ a, x a) ^ 6 ∂law κ) = 15 * (Fintype.card κ : ℝ)^3 := by
  rw [integral_sum_succ κ 4, integral_sum_succ κ 2, integral_sum_succ κ 0]
  simp only [pow_zero, integral_const, probReal_univ, one_smul]
  push_cast
  ring

variable [Fintype σ] [DecidableEq σ]

/-- Product of the matrices in a tuple, in their original order. -/
def ordered {k : ℕ} (A : κ → Matrix σ σ ℂ) (f : Fin k → κ) : Matrix σ σ ℂ :=
  (List.ofFn (fun j => A (f j))).prod

@[simp] theorem ordered_cons (A : κ → Matrix σ σ ℂ) {k : ℕ} (a : κ) (f : Fin k → κ) :
    ordered A (Fin.cons a f : Fin (k + 1) → κ) = A a * ordered A f := by
  rw [ordered, List.ofFn_succ, List.prod_cons, Fin.cons_zero]
  simp only [Fin.cons_succ, ordered]

/-- A noncommuting matrix sum requires ordered tuples. -/
theorem matrix_sum_pow (A : κ → Matrix σ σ ℂ) (x : κ → ℝ) (k : ℕ) :
    (∑ a, (x a : ℂ) • A a) ^ k =
      ∑ f : Fin k → κ, ((∏ j, x (f j) : ℝ) : ℂ) • ordered A f := by
  induction k with
  | zero => simp [ordered]
  | succ k ih =>
    rw [pow_succ', ih, Matrix.sum_mul,
      ← (Fin.consEquiv (fun _ : Fin (k + 1) => κ)).sum_comp, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Matrix.mul_sum]
    refine Finset.sum_congr rfl fun f _ => ?_
    rw [Fin.consEquiv_apply, ordered_cons, Fin.prod_univ_succ, Fin.cons_zero,
      Matrix.smul_mul, Matrix.mul_smul, smul_smul, Complex.ofReal_mul]
    simp only [Fin.cons_succ]

theorem unitary_ordered (A : κ → Matrix σ σ ℂ) (hu : ∀ a, (A a)ᴴ * A a = 1)
    {k : ℕ} (f : Fin k → κ) : (ordered A f)ᴴ * ordered A f = 1 := by
  induction k with
  | zero => simp [ordered]
  | succ k ih =>
    obtain ⟨⟨a, g⟩, rfl⟩ := (Fin.consEquiv (fun _ : Fin (k + 1) => κ)).surjective f
    rw [Fin.consEquiv_apply, ordered_cons, Matrix.conjTranspose_mul, mul_assoc,
      ← mul_assoc (A a)ᴴ (A a) (ordered A g)]
    rw [hu, one_mul, ih]

theorem re_trace_unitary_le (U : Matrix σ σ ℂ) (hu : Uᴴ * U = 1) :
    U.trace.re ≤ (Fintype.card σ : ℝ) := by
  have h := (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self
    ((1 : Matrix σ σ ℂ) - U)).trace_nonneg).1
  simp only [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, Matrix.mul_sub,
    Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, hu, Matrix.trace_sub, Matrix.trace_one,
    Matrix.trace_conjTranspose, Complex.star_def, Complex.sub_re, Complex.conj_re,
    Complex.natCast_re] at h
  linarith only [h]

theorem trace_pow_integral (A : κ → Matrix σ σ ℂ) (k : ℕ) :
    (∫ x : κ → ℝ, (((∑ a, (x a : ℂ) • A a) ^ k).trace).re ∂law κ) =
      ∑ f : Fin k → κ, (∫ x : κ → ℝ, ∏ j, x (f j) ∂law κ) *
        (ordered A f).trace.re := by
  simp_rw [matrix_sum_pow, Matrix.trace_sum, Complex.re_sum,
    Matrix.trace_smul, smul_eq_mul, Complex.re_ofReal_mul]
  rw [integral_finsetSum _ (fun f _ => (integrable_prod _ f).mul_const _)]
  exact Finset.sum_congr rfl fun f _ => integral_mul_const _ _

/-- Trace moments never exceed the scalar moments times the matrix size.
No commutation hypothesis on the unitary matrices is required. -/
theorem trace_pow_integral_le (A : κ → Matrix σ σ ℂ) (hu : ∀ a, (A a)ᴴ * A a = 1) (k : ℕ) :
    (∫ x : κ → ℝ, (((∑ a, (x a : ℂ) • A a) ^ k).trace).re ∂law κ) ≤
      (∫ x : κ → ℝ, (∑ a, x a) ^ k ∂law κ) * (Fintype.card σ : ℝ) := by
  rw [trace_pow_integral]
  simp_rw [Fintype.sum_pow]
  rw [integral_finsetSum _ (fun f _ => integrable_prod _ f), Finset.sum_mul]
  refine Finset.sum_le_sum fun f _ => ?_
  exact mul_le_mul_of_nonneg_left (re_trace_unitary_le _ (unitary_ordered A hu f))
    (prod_nonneg _ f)

end SYK.Wick
