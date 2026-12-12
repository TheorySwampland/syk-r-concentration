module

public import SYK.Phase
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
public import Mathlib.Basic.Complex.BigOperators
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Two-copy bound for arbitrary mixed states

This proves (23) and its bilinear strengthening needed for (24) in
`input/purity.md`. The two representations, states and frames can differ.
Opposite weights implement parity averaging in the ordinary Kronecker
product. Even nonorthogonal replacement columns and zero columns are allowed.
-/

@[expose] public section

noncomputable section

namespace SYK

open Matrix Finset
open scoped Matrix ComplexOrder Kronecker

variable {n p ι : Type*} [Fintype n] [DecidableEq n] [Fintype p] [DecidableEq p]

/-- Numerical range bound for a positive, trace-one matrix and a nonnegative
multiple of a unitary. Only one of the two isometry identities is needed. -/
theorem norm_trace_mul_le_of_scaled_isometry (ρ U : Matrix n n ℂ) (c : ℝ)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (hc : 0 ≤ c)
    (hu : Uᴴ * U = ((c : ℂ) ^ 2) • (1 : Matrix n n ℂ)) :
    ‖(ρ * U).trace‖ ≤ c := by
  have hstar : (Uᴴ * ρ).trace = star (ρ * U).trace := by
    rw [← trace_conjTranspose, conjTranspose_mul, hρ.isHermitian.eq]
  have h := (Complex.nonneg_iff.mp (hρ.mul_mul_conjTranspose_same
    (U - (ρ * U).trace • (1 : Matrix n n ℂ))).trace_nonneg).1
  rw [trace_mul_cycle] at h
  have htr' : (U * ρ).trace = (ρ * U).trace := trace_mul_comm _ _
  simp only [conjTranspose_sub, conjTranspose_smul, conjTranspose_one, Complex.star_def,
    Matrix.sub_mul, Matrix.mul_sub, hu, Matrix.smul_mul,
    Matrix.mul_smul, Matrix.one_mul, Matrix.mul_one, trace_sub, trace_smul,
    smul_eq_mul, htr, hstar, htr', pow_two, Complex.sub_re, Complex.sub_im, Complex.mul_re,
    Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re,
    Complex.conj_im, Complex.one_re, Complex.one_im] at h
  apply (sq_le_sq₀ (norm_nonneg _) hc).mp
  rw [Complex.sq_norm, Complex.normSq_apply]
  linarith only [h]

theorem re_trace_mul_le_of_scaled_isometry (ρ U : Matrix n n ℂ) (c : ℝ)
    (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) (hc : 0 < c)
    (hu : Uᴴ * U = ((c : ℂ) ^ 2) • (1 : Matrix n n ℂ)) :
    (ρ * U).trace.re ≤ c :=
  (Complex.re_le_norm _).trans
    (norm_trace_mul_le_of_scaled_isometry ρ U c hρ htr hc.le hu)

private def copyFactor (A : Matrix n n ℂ) (B : Matrix p p ℂ) (t : ℝ) :
    Matrix (n × p) (n × p) ℂ := 1 + (Complex.I * (t : ℂ)) • (A ⊗ₖ B)

private theorem copyFactor_isometry (A : Matrix n n ℂ) (B : Matrix p p ℂ) (t a b : ℝ)
    (ha : A.IsHermitian) (hb : B.IsHermitian) (ha₀ : 0 ≤ a) (hb₀ : 0 ≤ b)
    (ha' : A * A = a • (1 : Matrix n n ℂ)) (hb' : B * B = b • (1 : Matrix p p ℂ)) :
    (copyFactor A B t)ᴴ * copyFactor A B t =
      ((Real.sqrt (1 + t ^ 2 * (a * b)) : ℂ) ^ 2) • (1 : Matrix (n × p) (n × p) ℂ) := by
  have hB : (A ⊗ₖ B) * (A ⊗ₖ B) =
      ((a * b : ℝ) : ℂ) • (1 : Matrix (n × p) (n × p) ℂ) := by
    rw [← mul_kronecker_mul, ha', hb', smul_kronecker, kronecker_smul,
      one_kronecker_one, smul_smul, RCLike.real_smul_eq_coe_smul (K := ℂ)]
    rfl
  have hstar : (copyFactor A B t)ᴴ = 1 - (Complex.I * (t : ℂ)) • (A ⊗ₖ B) := by
    rw [copyFactor, conjTranspose_add, conjTranspose_smul, conjTranspose_one,
      conjTranspose_kronecker, ha.eq, hb.eq, Complex.star_def, map_mul, Complex.conj_I,
      Complex.conj_ofReal, neg_mul, neg_smul, sub_eq_add_neg]
  have hsq : (Real.sqrt (1 + t ^ 2 * (a * b)) : ℂ) ^ 2 =
      1 + (t : ℂ) ^ 2 * ((a * b : ℝ) : ℂ) := by
    rw [← Complex.ofReal_pow, Real.sq_sqrt (by positivity), Complex.ofReal_add,
      Complex.ofReal_one, Complex.ofReal_mul, Complex.ofReal_pow]
  have hcoef : Complex.I * (t : ℂ) * (Complex.I * (t : ℂ)) = -(t : ℂ) ^ 2 := by
    rw [mul_mul_mul_comm, Complex.I_mul_I, neg_one_mul, pow_two]
  rw [hstar, copyFactor, sub_mul, one_mul, mul_add, mul_one, ← sub_sub,
    add_sub_cancel_right, Matrix.smul_mul, Matrix.mul_smul, smul_smul, hcoef, hB,
    smul_smul, neg_mul, neg_smul, sub_neg_eq_add, hsq, add_smul, one_smul]

variable [LinearOrder ι]

private theorem ordered_isometry_product (f : ι → Matrix n n ℂ) (c : ι → ℝ)
    (hf : ∀ i, (f i)ᴴ * f i = ((c i : ℂ) ^ 2) • (1 : Matrix n n ℂ)) (s : Finset ι) :
    ((s.sort (· ≤ ·)).map f).prodᴴ * ((s.sort (· ≤ ·)).map f).prod =
      (((∏ i ∈ s, c i : ℝ) : ℂ) ^ 2) • (1 : Matrix n n ℂ) := by
  induction s using Finset.induction_on_min with
  | empty => simp
  | insert i s hmin ih =>
    have hi : i ∉ s := fun h => (lt_irrefl i) (hmin i h)
    rw [Finset.sort_insert (· ≤ ·) (fun j hj => (hmin j hj).le) hi,
      List.map_cons, List.prod_cons, conjTranspose_mul, Matrix.mul_assoc,
      ← Matrix.mul_assoc (f i)ᴴ, hf i, Matrix.smul_mul, Matrix.one_mul,
      Matrix.mul_smul, ih, smul_smul, Finset.prod_insert hi, Complex.ofReal_mul, mul_pow]

private theorem ordered_copy_expansion (β : ι → Matrix n n ℂ) (γ : ι → Matrix p p ℂ)
    (t : ι → ℝ) (s : Finset ι) :
    ((s.sort (· ≤ ·)).map (fun i => copyFactor (β i) (γ i) (t i))).prod =
      ∑ a ∈ s.powerset,
        (Complex.I ^ a.card * ((∏ i ∈ a, t i : ℝ) : ℂ)) •
          (((a.sort (· ≤ ·)).map β).prod ⊗ₖ ((a.sort (· ≤ ·)).map γ).prod) := by
  induction s using Finset.induction_on_min with
  | empty => simp
  | insert i s hmin ih =>
    have hi : i ∉ s := fun h => (lt_irrefl i) (hmin i h)
    rw [Finset.sort_insert (· ≤ ·) (fun j hj => (hmin j hj).le) hi,
      List.map_cons, List.prod_cons, ih, copyFactor, add_mul, one_mul,
      Finset.sum_powerset_insert hi, Matrix.mul_sum]
    refine congrArg (_ + ·) (Finset.sum_congr rfl ?_)
    intro a ha
    have has := Finset.mem_powerset.mp ha
    have hia : i ∉ a := fun h => hi (has h)
    rw [Finset.sort_insert (· ≤ ·) (fun j hj => (hmin j (has hj)).le) hia,
      List.map_cons, List.map_cons, List.prod_cons, List.prod_cons,
      Matrix.smul_mul, Matrix.mul_smul, smul_smul, ← mul_kronecker_mul,
      Finset.card_insert_of_notMem hia, Finset.prod_insert hia, Complex.ofReal_mul, pow_succ]
    congr 1
    ring

/-- Complex even coefficient without alternating the word. The input
matrices may have arbitrary length and need not anticommute. -/
def rawFrameCoeff (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) (s : Finset ι) : ℂ :=
  if Even s.card then Complex.I ^ (s.card / 2) * (ρ * ((s.sort (· ≤ ·)).map β).prod).trace
  else 0

lemma rawFrameCoeff_eq_frameCoeff (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hρ : ρ.IsHermitian) (hβ : ∀ i, (β i).IsHermitian)
    (hβa : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) (s : Finset ι) :
    rawFrameCoeff ρ β s = (frameCoeff ρ β s : ℂ) := by
  by_cases hs : Even s.card
  · rw [rawFrameCoeff, ite_eq_left hs, ofReal_frameCoeff ρ β hρ hβ hβa hs]
  · simp [rawFrameCoeff, frameCoeff, hs]

private theorem copy_phase_average (k : ℕ) (c : ℝ) (z w : ℂ) :
    (Complex.I ^ k * (c : ℂ) * (z * w)).re +
      (Complex.I ^ k * (((-1 : ℝ) ^ k * c : ℝ) : ℂ) * (z * w)).re =
      ((if Even k then Complex.I ^ (k / 2) * z else 0) *
        (if Even k then Complex.I ^ (k / 2) * w else 0)).re * c +
      ((if Even k then Complex.I ^ (k / 2) * z else 0) *
        (if Even k then Complex.I ^ (k / 2) * w else 0)).re * c := by
  by_cases hk : Even k
  · have hp : Complex.I ^ k = Complex.I ^ (k / 2) * Complex.I ^ (k / 2) := by
      rw [← pow_add]
      congr 1
      rw [Nat.even_iff] at hk
      omega
    have hprod : Complex.I ^ k * (c : ℂ) * (z * w) =
        (Complex.I ^ (k / 2) * z * (Complex.I ^ (k / 2) * w)) * (c : ℂ) := by
      rw [hp]
      ring
    rw [hk.neg_one_pow, one_mul, hprod, ite_eq_left hk, ite_eq_left hk]
    simp [Complex.mul_re]
  · have hodd : Odd k := Nat.not_even_iff_odd.mp hk
    rw [hodd.neg_one_pow, neg_one_mul, Complex.ofReal_neg, mul_neg, neg_mul,
      Complex.neg_re, ite_eq_right hk, ite_eq_right hk]
    simp

variable [Fintype ι]

private theorem twoCopy_full_le (ρ : Matrix n n ℂ) (σ : Matrix p p ℂ)
    (β : ι → Matrix n n ℂ) (γ : ι → Matrix p p ℂ) (t a b : ι → ℝ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hσ : σ.PosSemidef) (hσ₁ : σ.trace = 1)
    (hβ : ∀ i, (β i).IsHermitian) (hγ : ∀ i, (γ i).IsHermitian)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hβ₂ : ∀ i, β i * β i = a i • (1 : Matrix n n ℂ))
    (hγ₂ : ∀ i, γ i * γ i = b i • (1 : Matrix p p ℂ)) :
    ∑ s : Finset ι, (Complex.I ^ s.card * ((∏ i ∈ s, t i : ℝ) : ℂ) *
      ((ρ * ((s.sort (· ≤ ·)).map β).prod).trace *
        (σ * ((s.sort (· ≤ ·)).map γ).prod).trace)).re ≤
      ∏ i, Real.sqrt (1 + t i ^ 2 * (a i * b i)) := by
  have hU := ordered_isometry_product (fun i => copyFactor (β i) (γ i) (t i))
    (fun i => Real.sqrt (1 + t i ^ 2 * (a i * b i)))
    (fun i => copyFactor_isometry (β i) (γ i) (t i) (a i) (b i)
      (hβ i) (hγ i) (ha i) (hb i) (hβ₂ i) (hγ₂ i)) univ
  have hu := re_trace_mul_le_of_scaled_isometry (ρ ⊗ₖ σ) _ _
    (hρ.kronecker hσ) (by simp [trace_kronecker, hρ₁, hσ₁])
    (Finset.prod_pos fun i _ => Real.sqrt_pos.mpr
      (add_pos_of_pos_of_nonneg zero_lt_one
        (mul_nonneg (sq_nonneg (t i)) (mul_nonneg (ha i) (hb i))))) hU
  rw [ordered_copy_expansion, Finset.powerset_univ, Matrix.mul_sum, trace_sum,
    Complex.re_sum] at hu
  simpa only [Matrix.mul_smul, trace_smul, smul_eq_mul, ← mul_kronecker_mul,
    trace_kronecker] using hu

/-- Nonorthogonal two-copy estimate. The only algebraic assumptions on
each family concern individual matrices. This still applies if some
replacement directions vanish. The two signs of the weights project out
all odd words without requiring a parity assumption on either state. -/
theorem twoCopy_raw_weighted_le (ρ : Matrix n n ℂ) (σ : Matrix p p ℂ)
    (β : ι → Matrix n n ℂ) (γ : ι → Matrix p p ℂ) (t a b : ι → ℝ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hσ : σ.PosSemidef) (hσ₁ : σ.trace = 1)
    (hβ : ∀ i, (β i).IsHermitian) (hγ : ∀ i, (γ i).IsHermitian)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hβ₂ : ∀ i, β i * β i = a i • (1 : Matrix n n ℂ))
    (hγ₂ : ∀ i, γ i * γ i = b i • (1 : Matrix p p ℂ)) :
    ∑ s : Finset ι, (rawFrameCoeff ρ β s * rawFrameCoeff σ γ s).re * ∏ i ∈ s, t i ≤
      ∏ i, Real.sqrt (1 + t i ^ 2 * (a i * b i)) := by
  have hpos := twoCopy_full_le ρ σ β γ t a b hρ hρ₁ hσ hσ₁ hβ hγ ha hb hβ₂ hγ₂
  have hneg := twoCopy_full_le ρ σ β γ (fun i => -t i) a b hρ hρ₁ hσ hσ₁ hβ hγ ha hb hβ₂ hγ₂
  simp only [neg_sq, Finset.prod_neg] at hneg
  have h := add_le_add hpos hneg
  rw [← Finset.sum_add_distrib] at h
  simp only [copy_phase_average, Finset.sum_add_distrib] at h
  unfold rawFrameCoeff
  apply (mul_le_mul_iff_right₀ (show (0 : ℝ) < 2 by positivity)).mp
  simpa only [two_mul] using h

/-- Bilinear two-copy inequality. The two copies need not have the same
dimension, density matrix or frame. The weights can have either sign. -/
theorem twoCopy_le (ρ : Matrix n n ℂ) (σ : Matrix p p ℂ) (β : ι → Matrix n n ℂ)
    (γ : ι → Matrix p p ℂ) (t : ι → ℝ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hσ : σ.PosSemidef) (hσ₁ : σ.trace = 1)
    (hβ : ∀ i, (β i).IsHermitian) (hγ : ∀ i, (γ i).IsHermitian)
    (hβ₂ : ∀ i, β i * β i = 1) (hγ₂ : ∀ i, γ i * γ i = 1)
    (hβa : ∀ i j, i ≠ j → β i * β j = -(β j * β i))
    (hγa : ∀ i j, i ≠ j → γ i * γ j = -(γ j * γ i)) :
    ∑ s : Finset ι, frameCoeff ρ β s * frameCoeff σ γ s * ∏ i ∈ s, t i ≤
      ∏ i, Real.sqrt (1 + t i ^ 2) := by
  have h := twoCopy_raw_weighted_le ρ σ β γ t (fun _ => 1) (fun _ => 1)
    hρ hρ₁ hσ hσ₁ hβ hγ (fun _ => zero_le_one) (fun _ => zero_le_one)
    (by simpa only [one_smul] using hβ₂) (by simpa only [one_smul] using hγ₂)
  simpa only [rawFrameCoeff_eq_frameCoeff ρ β hρ.isHermitian hβ hβa,
    rawFrameCoeff_eq_frameCoeff σ γ hσ.isHermitian hγ hγa, ← Complex.ofReal_mul,
    Complex.ofReal_re, mul_one] using h

/-- Formula (23), including the empty word, for any density matrix. -/
theorem frameCoeff_sq_weighted_le (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) (t : ι → ℝ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hβ : ∀ i, (β i).IsHermitian)
    (hβ₂ : ∀ i, β i * β i = 1)
    (hβa : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) :
    ∑ s : Finset ι, frameCoeff ρ β s ^ 2 * ∏ i ∈ s, t i ≤
      ∏ i, Real.sqrt (1 + t i ^ 2) := by
  simpa only [sq] using twoCopy_le ρ ρ β β t hρ hρ₁ hρ hρ₁ hβ hβ hβ₂ hβ₂ hβa hβa

/-- Size of an unalternated ordered coefficient for arbitrary scaled
isometries. This includes zero directions and does not require a frame. -/
theorem norm_rawFrameCoeff_le (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) (c : ι → ℝ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1) (hc : ∀ i, 0 ≤ c i)
    (hu : ∀ i, (β i)ᴴ * β i = ((c i : ℂ) ^ 2) • (1 : Matrix n n ℂ))
    (s : Finset ι) : ‖rawFrameCoeff ρ β s‖ ≤ ∏ i ∈ s, c i := by
  have hp := Finset.prod_nonneg (s := s) (f := c) fun i _ => hc i
  by_cases hs : Even s.card
  · rw [rawFrameCoeff, ite_eq_left hs, norm_mul, norm_pow, Complex.norm_I, one_pow, one_mul]
    exact norm_trace_mul_le_of_scaled_isometry ρ _ _ hρ hρ₁ hp
      (ordered_isometry_product β c hu s)
  · rw [rawFrameCoeff, ite_eq_right hs, norm_zero]
    exact hp

theorem rawFrameCoeff_re (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ) (s : Finset ι) :
    (rawFrameCoeff ρ β s).re = frameCoeff ρ β s := by
  unfold rawFrameCoeff frameCoeff
  split <;> simp

/-- Every coefficient of a normalized state is bounded by one. Pairwise
anticommutation is unnecessary for this bound on the real part. -/
theorem frameCoeff_abs_le_one (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ i, (β i).IsHermitian) (hβ₂ : ∀ i, β i * β i = 1)
    (s : Finset ι) : |frameCoeff ρ β s| ≤ 1 := by
  rw [← rawFrameCoeff_re]
  refine (Complex.abs_re_le_norm _).trans ?_
  simpa only [prod_const_one] using norm_rawFrameCoeff_le ρ β (fun _ => 1)
    hρ hρ₁ (fun _ => zero_le_one) (fun i => by simp [(hβ i).eq, hβ₂]) s

/-- The empty word gives the lower endpoint of normalized purity. -/
theorem one_le_sum_frameCoeff_sq (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hρ₁ : ρ.trace = 1) : 1 ≤ ∑ s : Finset ι, frameCoeff ρ β s ^ 2 := by
  calc
    1 = frameCoeff ρ β ∅ ^ 2 := by simp [hρ₁]
    _ ≤ _ := Finset.single_le_sum (f := fun s => frameCoeff ρ β s ^ 2)
      (fun _ _ => sq_nonneg _) (mem_univ _)

/-- Taking all weights one gives the sharp upper endpoint of the
normalized purity for `m` modes. -/
theorem sum_frameCoeff_sq_le {m : ℕ} (ρ : Matrix n n ℂ) (β : ι → Matrix n n ℂ)
    (hd : Fintype.card ι = 2 * m) (hρ : ρ.PosSemidef) (hρ₁ : ρ.trace = 1)
    (hβ : ∀ i, (β i).IsHermitian) (hβ₂ : ∀ i, β i * β i = 1)
    (hβa : ∀ i j, i ≠ j → β i * β j = -(β j * β i)) :
    ∑ s : Finset ι, frameCoeff ρ β s ^ 2 ≤ 2 ^ m := by
  have h := frameCoeff_sq_weighted_le ρ β (fun _ => 1) hρ hρ₁ hβ hβ₂ hβa
  simp only [prod_const_one, one_pow, mul_one, prod_const, card_univ, hd,
    pow_mul, Real.sq_sqrt (show (0 : ℝ) ≤ 2 by positivity), one_add_one_eq_two] at h
  exact h

end SYK
