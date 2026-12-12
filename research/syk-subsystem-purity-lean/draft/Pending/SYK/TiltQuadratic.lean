module

public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# The single-column quadratic after division by its constant term

In purity (3)–(5) write `M` for the matrix there divided by `A`.
Then `D = A (1 + q)`, `q = ⟪x,M x⟫`, with `0 ≤ M ≤ I`. The unnormalized
score is a polynomial. Its derivative has no small denominators even when
the rank drops. The predictor itself has exactly the coefficient in (11).
-/

@[expose] public section
noncomputable section
open scoped RealInnerProductSpace

namespace SYK.Tilt

/-- The normalized positive contraction. The last condition expresses
`M² ≤ M` on quadratic forms. -/
structure Form (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  M : E →L[ℝ] E
  symm : ∀ x y, ⟪M x,y⟫ = ⟪x,M y⟫
  sq_le : ∀ x, ‖M x‖ ^ 2 ≤ ⟪x,M x⟫

namespace Form

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (Q : Form E)

def q (x : E) : ℝ := ⟪x,Q.M x⟫

def beta (k : ℝ) (x : E) : ℝ := 1 + (1 + k) * Q.q x

def score (k : ℝ) (v x : E) : ℝ := Q.beta k x * ⟪v,x⟫ - k * ⟪v,Q.M x⟫

def predictor (k : ℝ) (x : E) : E := (k / Q.beta k x) • Q.M x

def residual (k : ℝ) (x : E) : E := x - Q.predictor k x

def weight (A p : ℝ) (x : E) : ℝ := Real.exp (p * Real.log (A * (1 + Q.q x)))

lemma q_nonneg (x : E) : 0 ≤ Q.q x := (sq_nonneg _).trans (Q.sq_le x)

lemma M_le (x : E) : ‖Q.M x‖ ≤ ‖x‖ := by
  by_cases h : ‖Q.M x‖ = 0
  · rw [h]; exact norm_nonneg _
  apply (mul_le_mul_iff_left₀ (lt_of_le_of_ne (norm_nonneg _) (Ne.symm h))).mp
  rw [← sq]
  exact (Q.sq_le x).trans (real_inner_le_norm _ _)

lemma q_le {x : E} (hx : ‖x‖ = 1) : Q.q x ≤ 1 := by
  have h := Q.M_le x
  rw [hx] at h
  exact (real_inner_le_norm _ _).trans (by rwa [hx, one_mul])

lemma beta_ge {k : ℝ} (hk : 0 ≤ k) (x : E) : 1 ≤ Q.beta k x :=
  le_add_of_nonneg_right (mul_nonneg (by linarith) (Q.q_nonneg x))

lemma beta_pos {k : ℝ} (hk : 0 ≤ k) (x : E) : 0 < Q.beta k x :=
  zero_lt_one.trans_le (Q.beta_ge hk x)

lemma beta_le {k : ℝ} (hk : 0 ≤ k) {x : E} (hx : ‖x‖ = 1) :
    Q.beta k x ≤ 2 + k := by
  unfold beta
  linarith [mul_le_of_le_one_right (show 0 ≤ 1 + k by linarith) (Q.q_le hx)]

lemma score_eq {k : ℝ} (hk : 0 ≤ k) (v x : E) :
    Q.score k v x = Q.beta k x * ⟪v,Q.residual k x⟫ := by
  rw [score, residual, predictor, inner_sub_right, real_inner_smul_right]
  field_simp [(Q.beta_pos hk x).ne'] <;> ring

lemma score_sq_ge {k : ℝ} (hk : 0 ≤ k) (v x : E) :
    ⟪v,Q.residual k x⟫ ^ 2 ≤ Q.score k v x ^ 2 := by
  rw [Q.score_eq hk, mul_pow]
  exact le_mul_of_one_le_left (sq_nonneg _) (one_le_pow₀ (Q.beta_ge hk x))

lemma q_contDiff : ContDiff ℝ 1 Q.q := contDiff_id.inner ℝ Q.M.contDiff

lemma score_contDiff (k : ℝ) (v : E) : ContDiff ℝ 1 (Q.score k v) := by
  have hq := Q.q_contDiff
  unfold score beta
  fun_prop

lemma weight_contDiff {A : ℝ} (hA : 0 < A) (p : ℝ) : ContDiff ℝ 1 (Q.weight A p) := by
  have h : ∀ x, A * (1 + Q.q x) ≠ 0 := fun x =>
    (mul_pos hA (add_pos_of_pos_of_nonneg zero_lt_one (Q.q_nonneg x))).ne'
  exact (contDiff_const.mul
    ((contDiff_const.mul (contDiff_const.add Q.q_contDiff)).log h)).exp

lemma residual_continuous {k : ℝ} (hk : 0 ≤ k) : Continuous (Q.residual k) := by
  have hb : Continuous (Q.beta k) := continuous_const.add (continuous_const.mul Q.q_contDiff.continuous)
  exact continuous_id.sub
    ((continuous_const.div hb fun x => (Q.beta_pos hk x).ne').smul Q.M.continuous)

lemma q_fderiv (x w : E) : fderiv ℝ Q.q x w = 2 * ⟪w,Q.M x⟫ := by
  change fderiv ℝ (fun t => ⟪id t,Q.M t⟫) x w = _
  rw [fderiv_inner_apply ℝ (differentiableAt_id (x := x)) Q.M.differentiableAt w]
  simp only [fderiv_id, Q.M.fderiv, ContinuousLinearMap.id_apply, id_eq]
  rw [← Q.symm x w, real_inner_comm w (Q.M x)]
  ring

lemma score_fderiv [CompleteSpace E] (k : ℝ) (v x w : E) :
    fderiv ℝ (Q.score k v) x w =
      (1+k) * (2 * ⟪w,Q.M x⟫) * ⟪v,x⟫ +
      Q.beta k x * ⟪v,w⟫ - k * ⟪v,Q.M w⟫ := by
  have hq := Q.q_contDiff.differentiable one_ne_zero x
  have hb := (hq.hasFDerivAt.const_mul (1+k)).const_add 1
  have h1 := (InnerProductSpace.toDual ℝ E v).hasFDerivAt (x := x)
  have h2 := (InnerProductSpace.toDual ℝ E v).hasFDerivAt.comp x Q.M.hasFDerivAt
  have hd := ((hb.mul h1).sub (h2.const_mul k)).fderiv
  simp only [Pi.mul_def, Pi.sub_def, Function.comp_def, InnerProductSpace.toDual_apply_apply] at hd
  unfold score beta
  rw [hd]
  simp only [sub_apply, add_apply, smul_apply, smul_eq_mul, ContinuousLinearMap.comp_apply,
    InnerProductSpace.toDual_apply_apply, Q.q_fderiv]
  ring

lemma weight_fderiv {A : ℝ} (hA : 0 < A) (p : ℝ) (x w : E) :
    fderiv ℝ (Q.weight A p) x w =
      Q.weight A p x * (2*p * ⟪w,Q.M x⟫ / (1+Q.q x)) := by
  have hb := (((Q.q_contDiff.differentiable one_ne_zero x).hasFDerivAt.const_add 1).const_mul A)
  have h1 : 0 < 1 + Q.q x := add_pos_of_pos_of_nonneg zero_lt_one (Q.q_nonneg x)
  have hd := (((hb.log (mul_pos hA h1).ne').const_mul p).exp).fderiv
  unfold weight
  rw [hd]
  simp only [smul_apply, smul_eq_mul, Q.q_fderiv]
  field_simp
  <;> ring

end Form
end SYK.Tilt
