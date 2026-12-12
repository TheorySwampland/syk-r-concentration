module

public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.InnerProductSpace.Dual
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import SYK.TiltStein
public import SYK.ColumnMoment
public import Mathlib.MeasureTheory.Measure.Tilted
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
  field_simp [(Q.beta_pos hk x).ne']

lemma score_sq_ge {k : ℝ} (hk : 0 ≤ k) (v x : E) :
    ⟪v,Q.residual k x⟫ ^ 2 ≤ Q.score k v x ^ 2 := by
  rw [Q.score_eq hk, mul_pow]
  exact le_mul_of_one_le_left (sq_nonneg _) (one_le_pow₀ (Q.beta_ge hk x))

lemma q_contDiff : ContDiff ℝ 1 Q.q := contDiff_id.inner ℝ Q.M.contDiff

lemma score_contDiff (k : ℝ) (v : E) : ContDiff ℝ 1 (Q.score k v) := by
  have hq := Q.q_contDiff
  unfold score beta
  exact ((contDiff_const.add (contDiff_const.mul hq)).mul
    (contDiff_const.inner ℝ contDiff_id)).sub
      (contDiff_const.mul (contDiff_const.inner ℝ Q.M.contDiff))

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

end Form
end SYK.Tilt

end

/-!
## A finite-size bound for the derivative of the polynomial test

The exponent is `p = k * N / 2`, where the speed `N` need not be the
dimension of the sampled sphere. The resulting correction is order
`(N + 1 - dim E) / N`, retaining the exact predictor in purity (11).
-/

noncomputable section
open scoped RealInnerProductSpace

namespace SYK.Tilt

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def cost (N d k : ℝ) : ℝ := (16 + 4 * (N + 1 - d)) * (1+k)

theorem tangent_norm_le (v : E) {x : E} (hx : ‖x‖ = 1) :
    ‖tangent v x‖ ≤ 2 * ‖v‖ := by
  unfold tangent
  refine (norm_sub_le _ _).trans ?_
  rw [norm_smul, Real.norm_eq_abs, hx, mul_one, two_mul]
  exact add_le_add le_rfl ((abs_real_inner_le_norm _ _).trans_eq (by rw [hx, mul_one]))

private lemma abs_sub_tilt (a b : ℝ) : |a-b| ≤ |a| + |b| := by
  rw [sub_eq_add_neg]
  exact (abs_add_le _ _).trans_eq (by rw [abs_neg])

namespace Form

variable (Q : Form E) {k : ℝ} (hk : 0 ≤ k)

include hk

theorem abs_score_le (v : E) {x : E} (hx : ‖x‖ = 1) :
    |Q.score k v x| ≤ 2 * (1+k) * ‖v‖ := by
  have hv : |⟪v,x⟫| ≤ ‖v‖ := by simpa [hx] using abs_real_inner_le_norm v x
  have hm : |⟪v,Q.M x⟫| ≤ ‖v‖ :=
    (abs_real_inner_le_norm _ _).trans (mul_le_of_le_one_right (norm_nonneg _) ((Q.M_le x).trans_eq hx))
  unfold score
  refine (abs_sub_tilt _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_nonneg hk, abs_of_pos (Q.beta_pos hk x)]
  calc
    _ ≤ (2+k) * ‖v‖ + k * ‖v‖ :=
      add_le_add (mul_le_mul (Q.beta_le hk hx) hv (abs_nonneg _) (by positivity))
        (mul_le_mul_of_nonneg_left hm hk)
    _ = _ := by ring

theorem abs_score_fderiv_le [CompleteSpace E] (v : E) {x : E} (hx : ‖x‖ = 1) :
    |fderiv ℝ (Q.score k v) x (tangent v x)| ≤ 8 * (1+k) * ‖v‖^2 := by
  let w := tangent v x
  have hw : ‖w‖ ≤ 2 * ‖v‖ := tangent_norm_le v hx
  have hv : |⟪v,x⟫| ≤ ‖v‖ := by simpa [hx] using abs_real_inner_le_norm v x
  have h₁ : |⟪w,Q.M x⟫| ≤ 2 * ‖v‖ := (abs_real_inner_le_norm _ _).trans
    ((mul_le_of_le_one_right (norm_nonneg _) ((Q.M_le x).trans_eq hx)).trans hw)
  have h₂ : |⟪v,w⟫| ≤ ‖v‖ * (2 * ‖v‖) :=
    (abs_real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left hw (norm_nonneg _))
  have h₃ : |⟪v,Q.M w⟫| ≤ ‖v‖ * (2 * ‖v‖) :=
    (abs_real_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left ((Q.M_le _).trans hw) (norm_nonneg _))
  rw [Q.score_fderiv]
  refine (abs_sub_tilt _ _).trans ((add_le_add (abs_add_le _ _) le_rfl).trans ?_)
  simp only [abs_mul, abs_of_nonneg hk, abs_of_pos (Q.beta_pos hk x),
    abs_of_nonneg (show 0 ≤ 1 + k by linarith), abs_of_pos (by norm_num : (0:ℝ)<2)]
  have hb := Q.beta_le hk hx
  calc
    _ ≤ (1+k) * (2 * (2 * ‖v‖)) * ‖v‖ + (2+k)*(‖v‖ * (2 * ‖v‖)) +
          k * (‖v‖ * (2 * ‖v‖)) := by
      refine add_le_add (add_le_add ?_ ?_) (mul_le_mul_of_nonneg_left h₃ hk)
      · exact mul_le_mul (mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left h₁ zero_le_two) (by positivity))
          hv (abs_nonneg _) (by positivity)
      · exact mul_le_mul hb h₂ (abs_nonneg _) (by positivity)
    _ = _ := by ring

end Form
end SYK.Tilt

namespace SYK.Tilt.Form

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [CompleteSpace E] (Q : Form E) {A N d k p : ℝ}

/-- Identity before integration. The term `N + 1 - d` accounts for the
unexposed column sphere having dimension `d - 1`. -/
theorem weighted_score_identity (hA : 0 < A) (hp : 2*p = k*N)
    (v x : E) (d : ℝ) :
    fderiv ℝ (Q.weight A p * Q.score k v) x (tangent v x) -
      (d - 1) * ⟪v,x⟫ * (Q.weight A p * Q.score k v) x =
    Q.weight A p x * (fderiv ℝ (Q.score k v) x (tangent v x) +
      (N + 1 - d) * ⟪v,x⟫ * Q.score k v x -
      N * Q.score k v x ^ 2 / (1 + Q.q x)) := by
  have h1 : 0 < 1 + Q.q x := add_pos_of_pos_of_nonneg zero_lt_one (Q.q_nonneg x)
  rw [fderiv_mul (Q.weight_contDiff hA p |>.differentiable one_ne_zero x)
    (Q.score_contDiff k v |>.differentiable one_ne_zero x)]
  simp only [Pi.mul_apply, add_apply, smul_apply, smul_eq_mul, Q.weight_fderiv hA, hp]
  have hw : ⟪tangent v x,Q.M x⟫ = ⟪v,Q.M x⟫ - ⟪v,x⟫ * Q.q x := by
    rw [tangent, inner_sub_left, real_inner_smul_left, q]
  rw [hw]
  have hs : Q.score k v x = (1+(1+k)*Q.q x) * ⟪v,x⟫ - k * ⟪v,Q.M x⟫ := rfl
  rw [hs]
  field_simp
  <;> ring


private theorem correction_bound (hk : 0 ≤ k) (hd : d ≤ N+1) (v : E) {x : E}
    (hx : ‖x‖ = 1) :
    (N+1-d) * ⟪v,x⟫ * Q.score k v x ≤
      (N+1-d) * (2 * (1+k) * ‖v‖^2) := by
  have hgap : 0 ≤ N+1-d := sub_nonneg.mpr hd
  have hv : |⟪v,x⟫| ≤ ‖v‖ := by simpa [hx] using abs_real_inner_le_norm v x
  rw [mul_assoc]
  refine mul_le_mul_of_nonneg_left ((le_abs_self _).trans ?_) hgap
  rw [abs_mul]
  exact (mul_le_mul hv (Q.abs_score_le hk v hx) (abs_nonneg _) (norm_nonneg _)).trans_eq (by ring)

private theorem penalty_bound (hk : 0 ≤ k) (hN : 0 ≤ N) (v : E) {x : E} (hx : ‖x‖ = 1) :
    N * ⟪v,Q.residual k x⟫^2 ≤ 2 * (N * Q.score k v x ^ 2 / (1 + Q.q x)) := by
  have h1 : 0 < 1 + Q.q x := add_pos_of_pos_of_nonneg zero_lt_one (Q.q_nonneg x)
  rw [← mul_div_assoc, le_div_iff₀ h1]
  calc
    _ ≤ N * Q.score k v x ^ 2 * 2 :=
      mul_le_mul (mul_le_mul_of_nonneg_left (Q.score_sq_ge hk v x) hN)
        (by linarith [Q.q_le hx]) h1.le (by positivity)
    _ = _ := by ring

/-- The correction is explicit for finite ambient size. The final term
integrates to zero under the original sphere law. -/
theorem weighted_residual_pointwise (hA : 0 < A) (hk : 0 ≤ k)
    (hp : 2*p = k*N) (hN : 0 ≤ N) (hd : d ≤ N+1)
    (v : E) {x : E} (hx : ‖x‖ = 1) :
    N * (Q.weight A p x * ⟪v,Q.residual k x⟫^2) ≤
      (cost N d k * ‖v‖^2) * Q.weight A p x -
      2 * (fderiv ℝ (Q.weight A p * Q.score k v) x (tangent v x) -
      (d - 1) * ⟪v,x⟫ * (Q.weight A p * Q.score k v) x) := by
  rw [Q.weighted_score_identity hA hp v x d]
  have h₁ := (le_abs_self _).trans (Q.abs_score_fderiv_le hk v hx)
  have h₂ := Q.correction_bound hk hd v hx
  have h₃ := Q.penalty_bound hk hN v hx
  have hw : 0 ≤ Q.weight A p x := (Real.exp_pos _).le
  unfold cost
  linarith only [mul_le_mul_of_nonneg_left h₁ hw,
    mul_le_mul_of_nonneg_left h₂ hw, mul_le_mul_of_nonneg_left h₃ hw]

end SYK.Tilt.Form

end

/-!
## Uniform second-moment estimate under a quadratic tilt

Theorem `Form.residual_secondMoment` handles a single spherical fibre while
keeping the exact ambient speed and the original probability normalization.
Its hypotheses allow a positive semidefinite operator of arbitrary rank.
-/

noncomputable section

open MeasureTheory
open scoped RealInnerProductSpace

namespace SYK.Tilt

variable {E Ω : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] [MeasurableSpace Ω]
  {μ : Measure Ω} {U : Ω → E} {A k p N : ℝ}

/-- Deterministic denominator for the final normalized bound. -/
lemma cost_nonneg {d : ℝ} (hk : 0 ≤ k) (hd : d ≤ N+1) : 0 ≤ cost N d k := by
  have : 0 ≤ N+1-d := sub_nonneg.mpr hd
  unfold cost
  positivity

namespace Form

variable (Q : Form E)

/-- The exact tilted law on the original sample space. -/
def law (μ : Measure Ω) (U : Ω → E) (A p : ℝ) : Measure Ω :=
  μ.tilted (fun ω => p * Real.log (A * (1 + Q.q (U ω))))

/-- No null-measurability shortcut is needed for this normalization. -/
theorem law_probability [IsProbabilityMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hA : 0 < A) (p : ℝ) :
    IsProbabilityMeasure (Q.law μ U A p) :=
  isProbabilityMeasure_tilted
    (integrable_sphere hU hu (Q.weight_contDiff hA p).continuous)

/-- A bound valid before dividing by the integral of the weight. -/
theorem residual_weighted [IsFiniteMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hr : Spherical μ U)
    (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N) (hN : 0 ≤ N)
    (hd : (Module.finrank ℝ E : ℝ) ≤ N+1) (v : E) :
    N * (∫ ω, Q.weight A p (U ω) * ⟪v,Q.residual k (U ω)⟫^2 ∂μ) ≤
      (cost N (Module.finrank ℝ E) k * ‖v‖^2) * ∫ ω, Q.weight A p (U ω) ∂μ := by
  let F := Q.weight A p * Q.score k v
  let d : ℝ := Module.finrank ℝ E
  let G := fun x => fderiv ℝ F x (tangent v x) - (d - 1) * ⟪v,x⟫ * F x
  let c := cost N d k * ‖v‖ ^ 2
  have hF : ContDiff ℝ 1 F := (Q.weight_contDiff hA p).mul (Q.score_contDiff k v)
  have hG : Continuous G := by
    have ht : Continuous (tangent v) :=
      continuous_const.sub ((continuous_const.inner continuous_id).smul continuous_id)
    exact ((hF.continuous_fderiv one_ne_zero).clm_apply ht).sub
      ((continuous_const.mul (continuous_const.inner continuous_id)).mul hF.continuous)
  have hzero : (∫ ω, G (U ω) ∂μ) = 0 := sphere_stein hU hu hr v hF
  have hw := integrable_sphere (μ := μ) hU hu (Q.weight_contDiff hA p).continuous
  have hg := integrable_sphere (μ := μ) hU hu hG
  have hf : Continuous fun x => Q.weight A p x * ⟪v,Q.residual k x⟫^2 :=
    (Q.weight_contDiff hA p).continuous.mul
      ((continuous_const.inner (Q.residual_continuous hk)).pow 2)
  have hi := integrable_sphere (μ := μ) hU hu hf
  rw [← integral_const_mul]
  calc
    _ ≤ ∫ ω, c * Q.weight A p (U ω) - 2 * G (U ω) ∂μ :=
      integral_mono (hi.const_mul N) ((hw.const_mul c).sub (hg.const_mul 2))
        fun ω => Q.weighted_residual_pointwise hA hk hp hN hd v (hu ω)
    _ = _ := by
      rw [integral_sub (hw.const_mul c) (hg.const_mul 2), integral_const_mul,
        integral_const_mul, hzero, mul_zero, sub_zero]

/-- Residual second moment in every deterministic direction. For the purity
application, take `p = cN`, `k = 2c` and `dim E = N - 2m + 1`. -/
theorem residual_secondMoment [IsProbabilityMeasure μ] (hU : Measurable U)
    (hu : ∀ ω, ‖U ω‖ = 1) (hr : Spherical μ U)
    (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N) (hN : 0 < N)
    (hd : (Module.finrank ℝ E : ℝ) ≤ N+1) :
    ColumnSecondMoment (Q.law μ U A p) (fun ω => Q.residual k (U ω))
      (cost N (Module.finrank ℝ E) k / N) := by
  have hwi : Integrable (fun ω => Real.exp (p * Real.log (A * (1 + Q.q (U ω))))) μ :=
    integrable_sphere hU hu (Q.weight_contDiff hA p).continuous
  have hZ : 0 < ∫ ω, Real.exp (p * Real.log (A * (1 + Q.q (U ω)))) ∂μ :=
    integral_exp_pos hwi
  intro v
  have hν := Q.law_probability (μ := μ) hU hu hA p
  have hf : Continuous fun x => ⟪v,Q.residual k x⟫^2 :=
    (continuous_const.inner (Q.residual_continuous hk)).pow 2
  refine ⟨integrable_sphere hU hu hf, ?_⟩
  rw [law, integral_tilted]
  simp only [smul_eq_mul, div_mul_eq_mul_div₀, integral_div]
  rw [div_le_div_iff₀ hZ hN, mul_comm _ N]
  exact Q.residual_weighted hU hu hr hA hk hp hN.le hd v

end Form
end SYK.Tilt
