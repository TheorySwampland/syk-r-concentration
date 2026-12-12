module

public import SYK.TiltStein
public import SYK.TiltQuadratic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# A finite-size bound for the derivative of the polynomial test

The exponent is `p = k * N / 2`, where the speed `N` need not be the
dimension of the sampled sphere. The resulting correction is order
`(N + 1 - dim E) / N`, retaining the exact predictor in purity (11).
-/

@[expose] public section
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
