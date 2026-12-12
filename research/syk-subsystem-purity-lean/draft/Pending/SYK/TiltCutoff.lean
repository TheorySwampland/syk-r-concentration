module

public import SYK.TiltResidual
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Length of the predicted column under the quadratic tilt

Set `a = ⟪x,b⟫`, `y = ‖b‖²`. The positive contraction inequality gives
`y ≤ k a - (1+k)a²`. Thus a small residual in any fixed subspace containing
the image of the column matrix implies the cutoff from purity (15), including
the transition at `k = 1`. No lower bound on nonzero eigenvalues is needed.
-/

@[expose] public section
noncomputable section

open MeasureTheory
open scoped RealInnerProductSpace

namespace SYK.Tilt

/-- At `k = 2*c` this is `Y(c)` from purity (15). -/
def cutoff (k : ℝ) : ℝ := max 0 ((k - 1) / (1 + k))

lemma cutoff_nonneg (k : ℝ) : 0 ≤ cutoff k := le_max_left _ _

lemma cutoff_identity {k : ℝ} (hk : 0 ≤ k) :
    1 + cutoff k = max 1 (2*k / (1+k)) := by
  have h : 0 < 1+k := by linarith
  rw [cutoff, add_max, add_zero]
  congr 1
  field_simp
  <;> ring

lemma cutoff_arithmetic {k a y δ : ℝ} (hk : 0 ≤ k) (hδ : 0 < δ)
    (hcone : y ≤ k*a - (1+k)*a^2) (herr : |a-y| ≤ δ^2) :
    y ≤ cutoff k + δ + δ^2 := by
  have hpos : 0 < 1+k := by linarith
  have hmax : k-1 ≤ cutoff k * (1+k) :=
    (div_le_iff₀ hpos).mp (le_max_right _ _)
  have ha : a ≤ cutoff k + δ := by
    by_contra! hh
    have hd : δ < a := lt_of_le_of_lt (le_add_of_nonneg_left (cutoff_nonneg k)) hh
    have ht : δ < (1+k)*a - (k-1) := by
      linarith only [mul_lt_mul_of_pos_left hh hpos, hmax, mul_nonneg hk hδ.le]
    have he : δ^2 < a * ((1+k)*a - (k-1)) := by
      rw [sq]
      exact (mul_lt_mul_of_pos_right hd hδ).trans (mul_lt_mul_of_pos_left ht (hδ.trans hd))
    linarith only [he, hcone, (abs_le.mp herr).2]
  linarith only [ha, (abs_le.mp herr).1]

namespace Form

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (Q : Form E)
    {k δ : ℝ}

lemma predictor_norm_le (hk : 0 ≤ k) {x : E} (hx : ‖x‖ = 1) : ‖Q.predictor k x‖ ≤ k := by
  have hb := Q.beta_pos hk x
  rw [predictor, norm_smul, Real.norm_eq_abs, abs_of_nonneg (div_nonneg hk hb.le)]
  refine (mul_le_of_le_one_right (div_nonneg hk hb.le) ((Q.M_le x).trans_eq hx)).trans ?_
  exact div_le_self hk (Q.beta_ge hk x)

lemma predictor_cone (hk : 0 ≤ k) (x : E) :
    ‖Q.predictor k x‖^2 ≤ k * ⟪x,Q.predictor k x⟫ - (1+k) * ⟪x,Q.predictor k x⟫^2 := by
  have hb := Q.beta_pos hk x
  have he : ⟪x,Q.predictor k x⟫ = k / Q.beta k x * Q.q x := by
    rw [predictor, real_inner_smul_right, q]
  rw [he, predictor, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  calc
    _ ≤ (k / Q.beta k x) ^ 2 * Q.q x :=
      mul_le_mul_of_nonneg_left (Q.sq_le x) (sq_nonneg _)
    _ = _ := by
      field_simp
      <;> unfold beta
      <;> ring

/-- Projecting the residual onto a fixed subspace containing the predictor
already recovers the first relation in (14). -/
lemma predictor_inner_error (P : Submodule ℝ E) [FiniteDimensional ℝ P]
    (hP : ∀ x, Q.M x ∈ P) (hk : 0 ≤ k) {x : E} (hx : ‖x‖ = 1) :
    |⟪x,Q.predictor k x⟫ - ‖Q.predictor k x‖^2| ≤
      ‖P.starProjection (Q.residual k x)‖ * (1+k) := by
  have hm : Q.predictor k x ∈ P := P.smul_mem _ (hP x)
  have he : ⟪P.starProjection (Q.residual k x),Q.predictor k x⟫ =
      ⟪x,Q.predictor k x⟫ - ‖Q.predictor k x‖^2 := by
    rw [P.inner_starProjection_left_eq_right, Submodule.starProjection_eq_self_iff.mpr hm,
      residual, inner_sub_left, real_inner_self_eq_norm_sq]
  rw [← he]
  exact (abs_real_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left ((Q.predictor_norm_le hk hx).trans
      (le_add_of_nonneg_left zero_le_one)) (norm_nonneg _))

theorem predictor_norm_cutoff (P : Submodule ℝ E) [FiniteDimensional ℝ P]
    (hP : ∀ x, Q.M x ∈ P) (hk : 0 ≤ k) (hδ : 0 < δ) {x : E}
    (hx : ‖x‖ = 1) (hg : ‖P.starProjection (Q.residual k x)‖ ≤ δ^2 / (1+k)) :
    ‖Q.predictor k x‖^2 ≤ cutoff k + δ + δ^2 :=
  cutoff_arithmetic hk hδ (Q.predictor_cone hk x)
    ((Q.predictor_inner_error P hP hk hx).trans ((le_div_iff₀ (by linarith : 0 < 1+k)).mp hg))

variable {Ω : Type*} [MeasurableSpace Ω] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E] {μ : Measure Ω} [IsProbabilityMeasure μ]
  {U : Ω → E} {A N p : ℝ}

/-- Finite-sample form of purity (12). The left side is the difference
between the orthogonal projection and the normalized predictor. -/
theorem projection_error_tail (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N)
    (hN : 0 < N) (hd : (Module.finrank ℝ E : ℝ) ≤ N+1)
    (P : Submodule ℝ E) (hP : ∀ x, Q.M x ∈ P) (hδ : 0 < δ) :
    (Q.law μ U A p).real {ω | δ < ‖P.starProjection (U ω) - Q.predictor k (U ω)‖} ≤
      (Module.finrank ℝ P : ℝ) * (cost N (Module.finrank ℝ E) k / N) / δ ^ 2 := by
  have hν := Q.law_probability (μ := μ) hU hu hA p
  have he (x : E) : P.starProjection (Q.residual k x) =
      P.starProjection x - Q.predictor k x := by
    have hm : Q.predictor k x ∈ P := P.smul_mem _ (hP x)
    rw [residual, map_sub, Submodule.starProjection_eq_self_iff.mpr hm]
  have h := (Q.residual_secondMoment hU hu hr hA hk hp hN hd).projection_tail P hδ
  simpa only [he] using h

/-- Finite-sample form of purity (15), uniform even when the image rank drops. -/
theorem predictor_tail (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N)
    (hN : 0 < N) (hd : (Module.finrank ℝ E : ℝ) ≤ N+1)
    (P : Submodule ℝ E) (hP : ∀ x, Q.M x ∈ P) (hδ : 0 < δ) :
    (Q.law μ U A p).real {ω | cutoff k + δ + δ^2 < ‖Q.predictor k (U ω)‖ ^ 2} ≤
      (Module.finrank ℝ P : ℝ) * (cost N (Module.finrank ℝ E) k / N) /
        (δ^2 / (1+k)) ^ 2 := by
  have hν := Q.law_probability (μ := μ) hU hu hA p
  have h := (Q.residual_secondMoment hU hu hr hA hk hp hN hd).projection_tail P
    (show 0 < δ^2 / (1+k) by positivity)
  refine (measureReal_mono ?_).trans h
  intro ω hω
  exact lt_of_not_ge fun hg => (not_le.mpr hω) (Q.predictor_norm_cutoff P hP hk hδ (hu ω) hg)

/-- Finite-sample form of purity (16), with the sum taken over rows of
the actual restriction of the residual operator to this fibre. -/
theorem operator_tail (hU : Measurable U) (hu : ∀ ω, ‖U ω‖ = 1)
    (hr : Spherical μ U) (hA : 0 < A) (hk : 0 ≤ k) (hp : 2*p = k*N)
    (hN : 0 < N) (hd : (Module.finrank ℝ E : ℝ) ≤ N+1)
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ F)
    (L : E →L[ℝ] F) (hδ : 0 < δ) :
    (Q.law μ U A p).real {ω | δ < ‖L (Q.residual k (U ω))‖} ≤
      (cost N (Module.finrank ℝ E) k / N) *
        (∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖ ^ 2) / δ ^ 2 := by
  have hν := Q.law_probability (μ := μ) hU hu hA p
  exact (Q.residual_secondMoment hU hu hr hA hk hp hN hd).linear_image_tail b L hδ

end Form
end SYK.Tilt
