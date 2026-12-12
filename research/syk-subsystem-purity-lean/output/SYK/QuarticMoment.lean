module

public import SYK.QuarticTrace
public import TauCeti.Probability.Distributions.Gaussian.MomentRecursion
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Complex.BigOperators
public import Mathlib.Analysis.Matrix.Order
public import SYK.EmptyBand
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-!
# The crossing term of the fourth SYK trace moment

Every pair of quartic involutions commutes or anticommutes. For disjoint
supports it commutes. For each first support the fraction of second
supports that meet it is at most `16 / (2*n)`.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK
open scoped Classical

namespace SYK

variable {n : ℕ}

theorem evenQuartic_comm_of_disjoint {a b : Quartet n}
    (h : Disjoint (quarticSupport a) (quarticSupport b)) :
    evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a := by
  have hm (i : Fin 4) : Commute (majorana n (a.val i)) (quartetProduct b) :=
    majorana_comm_quartetProduct (Finset.disjoint_left.mp h (mem_quarticSupport a i))
  have hfull : Commute (quartetProduct a) (quartetProduct b) :=
    (((hm 0).mul_left (hm 1)).mul_left (hm 2)).mul_left (hm 3)
  unfold evenQuartic
  rw [neg_mul_neg, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
    ← positiveBlock_mul (parity_comm_quartetProduct b), hfull.eq]

private theorem commute_or_neg_mul {R : Type*} [Ring R] {A B C : R}
    (hA : A * C = C * A ∨ A * C = -(C * A))
    (hB : B * C = C * B ∨ B * C = -(C * B)) :
    A * B * C = C * (A * B) ∨ A * B * C = -(C * (A * B)) := by
  rw [mul_assoc]
  rcases hA with hA | hA <;> rcases hB with hB | hB <;>
    rw [hB] <;> simp only [mul_neg, ← mul_assoc, hA, neg_mul, neg_neg, true_or, or_true]

theorem evenQuartic_comm_or_neg (a b : Quartet n) :
    evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a ∨
    evenQuartic a * evenQuartic b = -(evenQuartic b * evenQuartic a) := by
  have hm (i : Fin 4) :
      majorana n (a.val i) * quartetProduct b = quartetProduct b * majorana n (a.val i) ∨
      majorana n (a.val i) * quartetProduct b = -(quartetProduct b * majorana n (a.val i)) := by
    rw [← word_quarticSupport, word]
    have hw := mul_wordOf_generator (majorana n) (fun ⦃_ _⦄ h => majorana_anticommute h)
      (a.val i) (quarticSupport b)
    rw [hw]
    split
    · exact Or.inr rfl
    · exact Or.inl rfl
  have hfull : quartetProduct a * quartetProduct b = quartetProduct b * quartetProduct a ∨
      quartetProduct a * quartetProduct b = -(quartetProduct b * quartetProduct a) :=
    commute_or_neg_mul (commute_or_neg_mul (commute_or_neg_mul (hm 0) (hm 1)) (hm 2)) (hm 3)
  unfold evenQuartic
  rw [neg_mul_neg, neg_mul_neg, ← positiveBlock_mul (parity_comm_quartetProduct a),
    ← positiveBlock_mul (parity_comm_quartetProduct b)]
  rcases hfull with h | h
  · exact Or.inl (congrArg positiveBlock h)
  · right
    rw [h]
    rfl

/-- This sign is defined by the actual sector matrices, so the trace identity
also applies without a separate calculation of the overlap parity. -/
def crossingSign (a b : Quartet n) : ℝ :=
  if evenQuartic a * evenQuartic b = evenQuartic b * evenQuartic a then 1 else -1

theorem trace_evenQuartic_cross (a b : Quartet n) :
    (evenQuartic a * evenQuartic b * evenQuartic a * evenQuartic b).trace.re =
      crossingSign a b * Fintype.card (EvenSpin n) := by
  unfold crossingSign
  split
  · next h =>
      rw [h, mul_assoc _ (evenQuartic a) (evenQuartic a), evenQuartic_sq, mul_one,
        evenQuartic_sq, Matrix.trace_one, Complex.natCast_re, one_mul]
  · next h =>
      have hh := (evenQuartic_comm_or_neg a b).resolve_left h
      rw [hh, neg_mul, neg_mul, mul_assoc _ (evenQuartic a) (evenQuartic a), evenQuartic_sq,
        mul_one, evenQuartic_sq, Matrix.trace_neg, Matrix.trace_one, Complex.neg_re,
        Complex.natCast_re, neg_one_mul]

theorem card_quartets_at_most (i : Fin (2 * n)) :
    (Finset.univ.filter (fun a : Quartet n => i ∈ quarticSupport a)).card ≤
      (2 * n - 1).choose 3 := by
  let T := (Finset.univ.erase i).powersetCard 3
  have hT : T.card = (2 * n - 1).choose 3 := by
    rw [Finset.card_powersetCard, Finset.card_erase_of_mem (Finset.mem_univ i),
      Finset.card_univ, Fintype.card_fin]
  rw [← hT]
  apply Finset.card_le_card_of_injOn (fun a : Quartet n => (quarticSupport a).erase i)
  · intro a ha
    have hi := (Finset.mem_filter.mp ha).2
    refine Finset.mem_powersetCard.mpr ⟨?_, ?_⟩
    · intro j hj
      exact Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hj).1, Finset.mem_univ _⟩
    · rw [Finset.card_erase_of_mem hi, quarticSupport_card]
  · intro a ha b hb he
    apply quarticSupport_injective
    have hi := (Finset.mem_filter.mp ha).2
    have hj := (Finset.mem_filter.mp hb).2
    simpa only [Finset.insert_erase hi, Finset.insert_erase hj] using
      congrArg (insert i : Finset (Fin (2 * n)) → Finset (Fin (2 * n))) he

def intersectingQuartets (a : Quartet n) : Finset (Quartet n) :=
  Finset.univ.filter fun b => ¬ Disjoint (quarticSupport a) (quarticSupport b)

theorem card_intersectingQuartets (a : Quartet n) :
    (intersectingQuartets a).card ≤ 4 * (2 * n - 1).choose 3 := by
  let T := fun i : Fin (2 * n) =>
    Finset.univ.filter fun b : Quartet n => i ∈ quarticSupport b
  have hsub : intersectingQuartets a ⊆ (quarticSupport a).biUnion T := by
    intro b hb
    obtain ⟨i, hi, hj⟩ := Finset.not_disjoint_iff.mp (Finset.mem_filter.mp hb).2
    exact Finset.mem_biUnion.mpr ⟨i, hi, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩
  calc
    _ ≤ ((quarticSupport a).biUnion T).card := Finset.card_le_card hsub
    _ ≤ ∑ i ∈ quarticSupport a, (T i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ quarticSupport a, (2 * n - 1).choose 3 :=
      Finset.sum_le_sum fun i _ => card_quartets_at_most i
    _ = _ := by rw [Finset.sum_const, smul_eq_mul, quarticSupport_card]

theorem card_intersectingQuartets_scaled (hn : 0 < 2 * n) (a : Quartet n) :
    (2 * n) * (intersectingQuartets a).card ≤ 16 * (2 * n).choose 4 := by
  have he : (2 * n) * (2 * n - 1).choose 3 = (2 * n).choose 4 * 4 := by
    simpa only [Nat.sub_add_cancel hn] using Nat.add_one_mul_choose_eq (2 * n - 1) 3
  calc
    _ ≤ 2 * n * (4 * (2 * n - 1).choose 3) :=
      Nat.mul_le_mul_left _ (card_intersectingQuartets a)
    _ = _ := by rw [mul_left_comm, he]; ring

theorem sum_crossingSign_lower (hn : 0 < 2 * n) :
    ((2 * n).choose 4 : ℝ) ^ 2 * (1 - 32 / ((2 * n : ℕ) : ℝ)) ≤
      ∑ a : Quartet n, ∑ b : Quartet n, crossingSign a b := by
  have hn' : (0 : ℝ) < ((2 * n : ℕ) : ℝ) := by exact_mod_cast hn
  have hb (a b : Quartet n) :
      1 - 2 * (if b ∈ intersectingQuartets a then (1 : ℝ) else 0) ≤ crossingSign a b := by
    by_cases h : Disjoint (quarticSupport a) (quarticSupport b)
    · simp [intersectingQuartets, h, crossingSign, evenQuartic_comm_of_disjoint h]
    · simp only [intersectingQuartets, Finset.mem_filter, Finset.mem_univ, true_and, h,
        not_false_eq_true, ↓reduceIte, crossingSign]
      split <;> norm_num
  calc
    _ = ∑ _a : Quartet n, ((2 * n).choose 4 : ℝ) * (1 - 32 / ((2 * n : ℕ) : ℝ)) := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ, card_quartet, pow_two, mul_assoc]
    _ ≤ _ := by
      refine Finset.sum_le_sum fun a _ => le_trans ?_ (Finset.sum_le_sum fun b _ => hb a b)
      rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one,
        Finset.card_univ, card_quartet, ← Finset.mul_sum, Finset.sum_ite_mem, Finset.univ_inter,
        Finset.sum_const, nsmul_eq_mul, mul_one, mul_sub, mul_one, ← mul_div_assoc,
        sub_le_sub_iff_left, le_div_iff₀ hn']
      have hh : ((2 * n : ℕ) : ℝ) * (intersectingQuartets a).card ≤
          16 * ((2 * n).choose 4 : ℝ) := by exact_mod_cast card_intersectingQuartets_scaled hn a
      linarith only [hh]

theorem sum_crossingSign_upper (n : ℕ) :
    (∑ a : Quartet n, ∑ b : Quartet n, crossingSign a b) ≤ ((2 * n).choose 4 : ℝ) ^ 2 := by
  calc
    _ ≤ ∑ _a : Quartet n, ∑ _b : Quartet n, (1 : ℝ) := by
      refine Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun b _ => ?_
      unfold crossingSign
      split <;> norm_num
    _ = _ := by simp [card_quartet, pow_two]

end SYK

end

/-!
## Wick contraction and a trace bound for Gaussian matrix sums

Use the product-measure recurrence with coordinate projections. All raw
coordinate moments are nonnegative. This allows a termwise comparison of
an arbitrary matrix trace moment with that of the scalar sum of the same
Gaussian variables. The quartic identity retains all three contractions.
-/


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

end

/-!
## Fourth and sixth moments in the Atlas positive sector

The fourth moment has two noncrossing contractions and one crossing term.
The sixth moment uses a comparison with a sum of scalar Gaussians.
The original coupling normalization is kept in both computations.
-/


noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory
open scoped Classical Matrix

namespace SYK

namespace Wick

variable {κ σ : Type*} [Fintype κ] [DecidableEq κ] [Fintype σ] [DecidableEq σ]

theorem trace_pow_integrable (A : κ → Matrix σ σ ℂ) (k : ℕ) :
    Integrable (fun x : κ → ℝ => (((∑ a, (x a : ℂ) • A a) ^ k).trace).re) (law κ) := by
  simp_rw [matrix_sum_pow, Matrix.trace_sum, Complex.re_sum, Matrix.trace_smul,
    smul_eq_mul, Complex.re_ofReal_mul]
  exact integrable_finsetSum _ fun f _ => (integrable_prod _ f).mul_const _

private def fourEquiv (κ : Type*) : (κ × κ × κ × κ) ≃ (Fin 4 → κ) where
  toFun t := ![t.1, t.2.1, t.2.2.1, t.2.2.2]
  invFun f := (f 0, f 1, f 2, f 3)
  left_inv := by rintro ⟨a,b,c,d⟩; rfl
  right_inv := by intro f; funext j; fin_cases j <;> rfl

private theorem fourEquiv_apply (a b c d : κ) :
    fourEquiv κ (a,b,c,d) = ![a,b,c,d] := rfl

private theorem prod_four (a b c d : κ) (x : κ → ℝ) :
    (∏ j : Fin 4, x (![a,b,c,d] j)) = x a * (x b * (x c * x d)) := by
  rw [Fin.prod_univ_succ, Fin.prod_univ_succ, Fin.prod_univ_succ, Fintype.prod_unique] <;> rfl

private theorem ordered_four (A : κ → Matrix σ σ ℂ) (a b c d : κ) :
    ordered A ![a,b,c,d] = A a * A b * A c * A d := by
  simp only [ordered, List.ofFn_succ, List.ofFn_zero, List.prod_cons,
    List.prod_nil, mul_one, mul_assoc] <;> rfl

private theorem switch_indicator (p q : Prop) [Decidable p] [Decidable q] (x : ℝ) :
    (if p then if q then 1 else 0 else 0) * x =
    (if q then if p then x else 0 else 0) := by
  by_cases hp : p <;> by_cases hq : q <;> simp [hp, hq]

private theorem retain_indicator (p q : Prop) [Decidable p] [Decidable q] (x : ℝ) :
    (if p then if q then 1 else 0 else 0) * x =
    (if p then if q then x else 0 else 0) := by
  by_cases hp : p <;> by_cases hq : q <;> simp [hp, hq]

private theorem four_weight (a b c d : κ) (x : ℝ) :
    (∫ y : κ → ℝ, y a * (y b * (y c * y d)) ∂law κ) * x =
      (if d = c then if b = a then x else 0 else 0) +
      (if d = b then if c = a then x else 0 else 0) +
      (if d = a then if c = b then x else 0 else 0) := by
  rw [integral_four, add_mul, add_mul,
    switch_indicator (b = a) (d = c), switch_indicator (c = a) (d = b),
    retain_indicator (d = a) (c = b)]

/-- A general fourth-order contraction for a noncommuting matrix-valued sum. -/
theorem trace_four_pairing (A : κ → Matrix σ σ ℂ) :
    (∫ x : κ → ℝ, (((∑ a, (x a : ℂ) • A a) ^ 4).trace).re ∂law κ) =
      ∑ a, ∑ b, ((A a * A a * A b * A b).trace.re +
        (A a * A b * A a * A b).trace.re + (A a * A b * A b * A a).trace.re) := by
  rw [trace_pow_integral, ← (fourEquiv κ).sum_comp]
  simp only [Fintype.sum_prod_type, fourEquiv_apply, prod_four, ordered_four, four_weight,
    Finset.sum_add_distrib, Fintype.sum_ite_eq', Finset.sum_ite_irrel, Finset.sum_const_zero]

end Wick

variable {n : ℕ}

/-- Keep the exact signed matrix ensemble in the positive sector.
No choice of eigenvectors is used in this identity. -/
theorem evenMoment_unscale (n p : ℕ) (J : Quartet n → ℝ) :
    evenMoment n (2 * p) J = (((2 * n).choose 4 : ℝ) ^ p)⁻¹ *
      (((∑ a : Quartet n, (J a : ℂ) • evenQuartic a) ^ (2 * p)).trace).re /
        Fintype.card (EvenSpin n) := by
  rw [evenMoment, evenHamiltonian_quartic, smul_pow, Matrix.trace_smul,
    Complex.smul_re, smul_eq_mul, pow_mul, inv_pow, Real.sq_sqrt (by positivity), inv_pow]

theorem evenMoment_integrable (n k : ℕ) : Integrable (evenMoment n k) (couplingLaw n) := by
  have h := Wick.trace_pow_integrable (evenQuartic (n := n)) k
  have h' := (h.const_mul ((Real.sqrt ((2*n).choose 4 : ℝ))⁻¹ ^ k)).div_const
    (Fintype.card (EvenSpin n) : ℝ)
  unfold couplingLaw
  refine h'.congr (Filter.Eventually.of_forall fun J => ?_)
  rw [evenMoment, evenHamiltonian_quartic, smul_pow, Matrix.trace_smul,
    Complex.smul_re, smul_eq_mul]

theorem integral_evenMoment_unscale (n p : ℕ) :
    (∫ J, evenMoment n (2 * p) J ∂couplingLaw n) =
      (((2 * n).choose 4 : ℝ) ^ p)⁻¹ *
      (∫ J : Quartet n → ℝ,
        (((∑ a, (J a : ℂ) • evenQuartic a) ^ (2 * p)).trace).re ∂Wick.law (Quartet n)) /
        Fintype.card (EvenSpin n) := by
  simp_rw [evenMoment_unscale]
  rw [integral_div, integral_const_mul] <;> rfl

private theorem unscaled_fourth (n : ℕ) :
    (∫ J : Quartet n → ℝ,
        (((∑ a, (J a : ℂ) • evenQuartic a) ^ 4).trace).re ∂Wick.law (Quartet n)) =
      (2 * ((2 * n).choose 4 : ℝ) ^ 2 + ∑ a : Quartet n, ∑ b, crossingSign a b) *
        Fintype.card (EvenSpin n) := by
  have hd (a b : Quartet n) :
      (evenQuartic a * evenQuartic a * evenQuartic b * evenQuartic b).trace.re =
        (Fintype.card (EvenSpin n) : ℝ) := by
    rw [evenQuartic_sq, one_mul, evenQuartic_sq, Matrix.trace_one, Complex.natCast_re]
  have he (a b : Quartet n) :
      (evenQuartic a * evenQuartic b * evenQuartic b * evenQuartic a).trace.re =
        (Fintype.card (EvenSpin n) : ℝ) := by
    rw [mul_assoc _ (evenQuartic b) (evenQuartic b), evenQuartic_sq, mul_one,
      evenQuartic_sq, Matrix.trace_one, Complex.natCast_re]
  rw [Wick.trace_four_pairing]
  simp only [hd, he, trace_evenQuartic_cross, Finset.sum_add_distrib, ← Finset.sum_mul,
    Finset.sum_const, nsmul_eq_mul, Finset.card_univ, card_quartet]
  ring

/-- Exact fourth trace moment including the contribution of every crossing. -/
theorem evenMoment_four_formula (hn : 8 < 2 * n) :
    (∫ J, evenMoment n 4 J ∂couplingLaw n) =
      2 + (∑ a : Quartet n, ∑ b, crossingSign a b) / ((2 * n).choose 4 : ℝ)^2 := by
  have hM : ((2 * n).choose 4 : ℝ) ≠ 0 :=
    (Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))).ne'
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  rw [integral_evenMoment_unscale n 2, unscaled_fourth]
  field_simp <;> ring

theorem evenMoment_four_bounds (hn : 8 < 2 * n) :
    3 - 32 / ((2 * n : ℕ) : ℝ) ≤ (∫ J, evenMoment n 4 J ∂couplingLaw n) ∧
      (∫ J, evenMoment n 4 J ∂couplingLaw n) ≤ 3 := by
  have hM : 0 < ((2 * n).choose 4 : ℝ) :=
    Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))
  have hM' := pow_pos hM 2
  have h₁ := sum_crossingSign_lower (show 0 < 2*n by omega)
  have h₂ := sum_crossingSign_upper n
  rw [evenMoment_four_formula hn]
  constructor
  · rw [← sub_le_iff_le_add', le_div_iff₀ hM']
    linarith only [h₁]
  · rw [← le_sub_iff_add_le', div_le_iff₀ hM']
    linarith only [h₂]

/-- A convenient finite threshold for the empty-band estimate. -/
theorem evenMoment_four_lower (hn : 64 ≤ 2 * n) :
    (5 : ℝ) / 2 ≤ ∫ J, evenMoment n 4 J ∂couplingLaw n := by
  refine le_trans ?_ (evenMoment_four_bounds (n := n) (by omega)).1
  have hn' : (64 : ℝ) ≤ ((2 * n : ℕ) : ℝ) := by exact_mod_cast hn
  have hh : (32 : ℝ) / ((2 * n : ℕ) : ℝ) ≤ 1 / 2 := by
    rw [div_le_iff₀ (by linarith only [hn'])]
    linarith only [hn']
  linarith only [hh]

/-- At most fifteen pairings after spectral normalization. -/
theorem evenMoment_six_upper (hn : 8 < 2 * n) :
    (∫ J, evenMoment n 6 J ∂couplingLaw n) ≤ 15 := by
  have hM : ((2 * n).choose 4 : ℝ) ≠ 0 :=
    (Nat.cast_pos.mpr (Nat.choose_pos (by omega : 4 ≤ 2 * n))).ne'
  have hd : (Fintype.card (EvenSpin n) : ℝ) ≠ 0 := by
    rw [card_evenSpin (by omega)]
    positivity
  have hu (a : Quartet n) : (evenQuartic a)ᴴ * evenQuartic a = 1 := by
    rw [(evenQuartic_hermitian a).eq, evenQuartic_sq]
  have h := Wick.trace_pow_integral_le (evenQuartic (n := n)) hu 6
  rw [Wick.integral_sum_six, card_quartet] at h
  rw [integral_evenMoment_unscale n 3]
  refine (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left h (by positivity)) (Nat.cast_nonneg _)).trans ?_
  field_simp <;> exact le_rfl

end SYK
