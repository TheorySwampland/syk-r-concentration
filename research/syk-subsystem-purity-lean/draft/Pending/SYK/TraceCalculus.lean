module

public import SYK.GaussianTrace
public import SYK.TraceAlgebra
public import Mathlib.Analysis.Matrix.Normed
public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Linear
public import Mathlib.Analysis.Normed.Module.FiniteDimension

/-!
# Integrability and coordinate derivatives of the Gaussian trace pencil

All finite moments here follow entry by entry. Differentiation keeps the
matrix order intact, including the middle term in the cubic derivative.
-/

@[expose] public section

noncomputable section

open Matrix MeasureTheory
open scoped BigOperators

namespace SYK.Gauss

variable {ι σ : Type*} [Fintype ι] [Fintype σ]

/-- Entrywise finite moments under the independent Gaussian law. -/
def EntryMoments (F : (ι → ℝ) → Mat σ) : Prop :=
  ∀ a b, Moments (fun x ↦ F x a b)

theorem EntryMoments.const (A : Mat σ) : EntryMoments (fun _ : ι → ℝ ↦ A) :=
  fun a b ↦ Moments.const (A a b)

theorem EntryMoments.add {F G : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (hg : EntryMoments G) : EntryMoments (fun x ↦ F x + G x) :=
  fun a b ↦ (hf a b).add (hg a b)

theorem EntryMoments.mul {F G : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (hg : EntryMoments G) : EntryMoments (fun x ↦ F x * G x) := by
  intro a b
  simp only [Matrix.mul_apply]
  exact Moments.sum (F := fun i x ↦ F x a i * G x i b) fun i ↦ (hf a i).mul (hg i b)

theorem EntryMoments.pow [DecidableEq σ] {F : (ι → ℝ) → Mat σ} (hf : EntryMoments F)
    (k : ℕ) : EntryMoments (fun x ↦ F x ^ k) := by
  induction k with
  | zero => simpa using (EntryMoments.const (ι := ι) (1 : Mat σ))
  | succ k ih => simpa only [pow_succ] using ih.mul hf

theorem EntryMoments.trace {F : (ι → ℝ) → Mat σ} (hf : EntryMoments F) :
    Moments (fun x ↦ tr (F x)) := by
  have he : Moments (fun x ↦ Matrix.trace (F x)) :=
    Moments.sum (F := fun i x ↦ F x i i) fun i ↦ hf i i
  simp only [tr, div_eq_mul_inv]
  exact he.re.mul (Moments.const _)

theorem lin_moments (A : ι → Mat σ) : EntryMoments (lin A) := by
  intro a b
  simp only [lin, Matrix.sum_apply, Matrix.smul_apply, Complex.real_smul]
  exact Moments.sum (F := fun i (x : ι → ℝ) ↦ (x i : ℂ) * A i a b)
    fun i ↦ (Moments.coord i).ofReal.mul (Moments.const _)

variable [DecidableEq σ]

theorem quartic_moments (A : ι → Mat σ) : Moments (quartic A) :=
  ((lin_moments A).pow 4).trace

theorem sixth_moments (A : ι → Mat σ) : Moments (sixth A) :=
  ((lin_moments A).pow 6).trace

theorem current_moments (A : ι → Mat σ) (i : ι) : Moments (current A i) :=
  ((EntryMoments.const (A i)).mul ((lin_moments A).pow 3)).trace

theorem curvature_moments (A : ι → Mat σ) (i : ι) : Moments (curvature A i) := by
  let hH := lin_moments A
  let ha := EntryMoments.const (ι := ι) (A i)
  exact (ha.mul ((((ha.mul hH).add (hH.mul ha)).mul hH).add ((hH.mul hH).mul ha))).trace

section Derivative

open scoped Matrix.Norms.Operator

theorem hasDerivAt_tr {F : ℝ → Mat σ} {B : Mat σ} {t : ℝ} (h : HasDerivAt F B t) :
    HasDerivAt (fun s ↦ tr (F s)) (tr B) t := by
  let L : Mat σ →L[ℝ] ℝ := Complex.reCLM.comp
    (Matrix.traceLinearMap σ ℝ ℂ).toContinuousLinearMap
  exact (L.hasFDerivAt.comp_hasDerivAt t h).div_const (Fintype.card σ : ℝ)

variable [DecidableEq ι]

theorem hasDerivAt_lin (A : ι → Mat σ) (i : ι) (x : ι → ℝ) (t : ℝ) :
    HasDerivAt (fun s ↦ lin A (Function.update x i s)) (A i) t := by
  have he : (fun s ↦ lin A (Function.update x i s)) =
      (fun s ↦ s • A i + ∑ j ∈ Finset.univ.erase i, x j • A j) := by
    funext s
    rw [lin, ← Finset.add_sum_erase _ _ (Finset.mem_univ i), Function.update_self]
    exact congrArg ((s • A i) + ·) (Finset.sum_congr rfl fun j hj ↦ by
      rw [Function.update_of_ne (Finset.mem_erase.mp hj).1])
  rw [he]
  simpa only [one_smul] using
    (((hasDerivAt_id' t).smul_const (A i)).add_const
      (∑ j ∈ Finset.univ.erase i, x j • A j))

theorem partial_current (A : ι → Mat σ) (i : ι) :
    Partial i (current A i) (curvature A i) := by
  intro x t
  have h := hasDerivAt_lin A i x t
  have hd := hasDerivAt_tr (((h.mul h).mul h).const_mul (A i))
  simpa only [current, curvature, pow_succ, pow_zero, one_mul, Pi.mul_apply] using hd

private theorem tr_four_derivative (H V : Mat σ) :
    tr (((V * H + H * V) * H + H * H * V) * H + H * H * H * V) =
      4 * tr (V * H ^ 3) := by
  have h1 : tr (H * V * H * H) = tr (V * H ^ 3) := by
    simp only [mul_assoc]
    rw [tr_comm H]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h2 : tr (H * H * V * H) = tr (V * H ^ 3) := by
    rw [tr_cycle, tr_comm]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h3 : tr (H * H * H * V) = tr (V * H ^ 3) := by
    rw [tr_comm]
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have h0 : tr (V * H * H * H) = tr (V * H ^ 3) := by
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  simp only [add_mul, tr_add, h0, h1, h2, h3]
  ring

theorem partial_quartic (A : ι → Mat σ) (i : ι) :
    Partial i (quartic A) (fun x ↦ 4 * current A i x) := by
  intro x t
  have h := hasDerivAt_lin A i x t
  have hd := hasDerivAt_tr (((h.mul h).mul h).mul h)
  simp only [Pi.mul_apply] at hd
  rw [tr_four_derivative] at hd
  simpa only [quartic, current, pow_succ, pow_zero, one_mul, Pi.mul_apply] using hd

end Derivative

end SYK.Gauss
