module

public import SYK.Tilt
public import Mathlib.Analysis.InnerProductSpace.Adjoint
public import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
public import SYK.SphereHaar
public import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Projected and transformed residuals

The trace on the right-hand side is written as the sum of squared row
norms. This keeps the statement applicable also to a restriction of an
operator to the remaining orthogonal complement. On a fixed subspace
the second-moment bound is its dimension times the scalar bound.
-/

@[expose] public section
noncomputable section

open MeasureTheory InnerProductSpace
open scoped RealInnerProductSpace

namespace SYK

variable {Ω E F : Type*} [MeasurableSpace Ω]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    {μ : Measure Ω} {g : Ω → E} {C : ℝ}

namespace ColumnSecondMoment

theorem linear_image [CompleteSpace E] [CompleteSpace F] (h : ColumnSecondMoment μ g C)
    {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ F) (L : E →L[ℝ] F) :
    Integrable (fun ω => ‖L (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖L (g ω)‖ ^ 2 ∂μ) ≤
        C * ∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖ ^ 2 := by
  have hi (i : ι) := h (ContinuousLinearMap.adjoint L (b i))
  simp only [ContinuousLinearMap.adjoint_inner_left] at hi
  have hw (ω : Ω) : ‖L (g ω)‖ ^ 2 = ∑ i, ⟪b i,L (g ω)⟫ ^ 2 :=
    (b.sum_sq_inner_right _).symm
  simp_rw [hw]
  refine ⟨integrable_finsetSum _ fun i _ => (hi i).1, ?_⟩
  rw [integral_finsetSum _ (fun i _ => (hi i).1), Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => (hi i).2

/-- An ambient orthogonal projection costs only its rank, including rank zero. -/
theorem projection (h : ColumnSecondMoment μ g C)
    (P : Submodule ℝ E) [FiniteDimensional ℝ P] :
    Integrable (fun ω => ‖P.starProjection (g ω)‖ ^ 2) μ ∧
      (∫ ω, ‖P.starProjection (g ω)‖ ^ 2 ∂μ) ≤ (Module.finrank ℝ P : ℝ) * C := by
  let b := stdOrthonormalBasis ℝ P
  have hw (ω : Ω) : ‖P.starProjection (g ω)‖ ^ 2 =
      ∑ i, ⟪(b i : E),g ω⟫ ^ 2 := by
    calc
      _ = ‖P.orthogonalProjectionOnto (g ω)‖ ^ 2 := rfl
      _ = ∑ i, ⟪b i,P.orthogonalProjectionOnto (g ω)⟫ ^ 2 :=
        (b.sum_sq_inner_right _).symm
      _ = _ := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Submodule.inner_orthogonalProjectionOnto_eq_of_mem_left]
  have hi (i) := h (b i : E)
  simp_rw [hw]
  refine ⟨integrable_finsetSum _ fun i _ => (hi i).1, ?_⟩
  rw [integral_finsetSum _ (fun i _ => (hi i).1)]
  calc
    _ ≤ ∑ _i : Fin (Module.finrank ℝ P), C :=
      Finset.sum_le_sum fun i _ => (hi i).2.trans_eq (by
        have hu : ‖(b i : E)‖ = 1 := b.orthonormal.norm_eq_one i
        rw [hu, one_pow, mul_one])
    _ = _ := by simp

/-- A real-probability consequence of the projected estimate. -/
theorem projection_tail [IsFiniteMeasure μ] (h : ColumnSecondMoment μ g C)
    (P : Submodule ℝ E) [FiniteDimensional ℝ P] {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖P.starProjection (g ω)‖} ≤ (Module.finrank ℝ P : ℝ) * C / η ^ 2 := by
  obtain ⟨hi, hu⟩ := h.projection P
  have hb := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ fun ω => sq_nonneg ‖P.starProjection (g ω)‖) hi (η ^ 2)
  have hs : {ω | η < ‖P.starProjection (g ω)‖} ⊆
      {ω | η^2 ≤ ‖P.starProjection (g ω)‖^2} :=
    fun _ hω => pow_le_pow_left₀ hη.le (le_of_lt hω) 2
  refine (measureReal_mono hs).trans ?_
  rw [le_div_iff₀ (by positivity : 0 < η^2), mul_comm]
  exact hb.trans hu

theorem linear_image_tail [IsFiniteMeasure μ] [CompleteSpace E] [CompleteSpace F]
    (h : ColumnSecondMoment μ g C) {ι : Type*} [Fintype ι]
    (b : OrthonormalBasis ι ℝ F) (L : E →L[ℝ] F) {η : ℝ} (hη : 0 < η) :
    μ.real {ω | η < ‖L (g ω)‖} ≤
      C * (∑ i, ‖ContinuousLinearMap.adjoint L (b i)‖ ^ 2) / η ^ 2 := by
  obtain ⟨hi, hu⟩ := h.linear_image b L
  have hb := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all μ fun ω => sq_nonneg ‖L (g ω)‖) hi (η ^ 2)
  have hs : {ω | η < ‖L (g ω)‖} ⊆ {ω | η ^ 2 ≤ ‖L (g ω)‖^2} :=
    fun _ hω => pow_le_pow_left₀ hη.le (le_of_lt hω) 2
  refine (measureReal_mono hs).trans ?_
  rw [le_div_iff₀ (by positivity : 0 < η^2), mul_comm]
  exact hb.trans hu

end ColumnSecondMoment
end SYK

end

/-!
## Length of the predicted column under the quadratic tilt

Set `a = ⟪x,b⟫`, `y = ‖b‖²`. The positive contraction inequality gives
`y ≤ k a - (1+k)a²`. Thus a small residual in any fixed subspace containing
the image of the column matrix implies the cutoff from purity (15), including
the transition at `k = 1`. No lower bound on nonzero eigenvalues is needed.
-/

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

end

/-!
## From a spherical section to a tilted Haar probability

Multiplying the target inequality by the partition function before
averaging avoids comparing two different normalizing constants. The
quadratic representation and the exceptional set may be established
separately for each frozen frame. Only the original weight and original
event need to be measurable as functions of the frame.
-/

noncomputable section
open MeasureTheory Set Real
open scoped RealInnerProductSpace TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Tilt

section

variable {Ω X : Type*} [MeasurableSpace Ω] [MeasurableSpace X]
    {μ : Measure Ω} [IsProbabilityMeasure μ]

private def comparison (L : X → ℝ) (S : Set X) (C : ℝ) (x : X) : ℝ :=
  S.indicator (fun y => exp (L y)) x - C * exp (L x)

private theorem comparison_comp (L : X → ℝ) (S : Set X) (C : ℝ) (f : Ω → X) :
    (fun ω => comparison L S C (f ω)) = comparison (L ∘ f) (f ⁻¹' S) C := by
  funext ω
  by_cases hω : f ω ∈ S <;> simp [comparison, Set.indicator, hω]

private theorem comparison_measurable {L : X → ℝ} (hL : Measurable L)
    {S : Set X} (hS : MeasurableSet S) (C : ℝ) : Measurable (comparison L S C) :=
  (hL.exp.indicator hS).sub (measurable_const.mul hL.exp)

private theorem comparison_integrable {L : X → ℝ} {S : Set X}
    (hS : MeasurableSet S) {f : Ω → X} (hf : Measurable f)
    (hw : Integrable (fun ω => exp (L (f ω))) μ) (C : ℝ) :
    Integrable (fun ω => comparison L S C (f ω)) μ := by
  rw [comparison_comp]
  exact (hw.indicator (hf hS)).sub (hw.const_mul C)

private theorem tilted_iff_comparison {L : X → ℝ} {S : Set X}
    (hS : MeasurableSet S) {f : Ω → X} (hf : Measurable f)
    (hw : Integrable (fun ω => exp (L (f ω))) μ) (C : ℝ) :
    (μ.tilted (L ∘ f)).real (f ⁻¹' S) ≤ C ↔
      (∫ ω, comparison L S C (f ω) ∂μ) ≤ 0 := by
  change Integrable (fun ω => exp ((L ∘ f) ω)) μ at hw
  have hZ := integral_exp_pos hw
  rw [comparison_comp]
  unfold comparison
  rw [integral_sub (hw.indicator (hf hS)) (hw.const_mul C), integral_indicator (hf hS),
    integral_const_mul, sub_nonpos, Measure.real, tilted_apply_eq_ofReal_integral,
    ENNReal.toReal_ofReal (integral_nonneg (fun _ => div_nonneg (exp_pos _).le hZ.le)),
    integral_div, div_le_iff₀ hZ]

end

variable {Ω Ξ E : Type*} [MeasurableSpace Ω] [MeasurableSpace Ξ]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E] {μ : Measure Ω} [IsProbabilityMeasure μ]
  {R : Ω → E ≃ₗᵢ[ℝ] E}

/-- A random right multiplication preserving the original law yields an
upper bound provided the *normalized* bound holds on every tilted section. -/
theorem tilted_frame_transfer (hr : RightFrame μ R)
    (hR : ∀ x, Measurable fun ω => R ω x)
    (ν : Measure Ξ) [IsProbabilityMeasure ν]
    {T : Ξ → E ≃ₗᵢ[ℝ] E} (hT : ∀ x, Measurable fun ξ => T ξ x)
    {L : (E → E) → ℝ} (hL : Measurable L) {S : Set (E → E)}
    (hS : MeasurableSet S)
    (hw : Integrable (fun ω => exp (L (fun x => R ω x))) μ)
    {C : ℝ}
    (hsec : ∀ ω, Integrable (fun ξ => exp (L (fun x => R ω (T ξ x)))) ν ∧
      (ν.tilted (fun ξ => L (fun x => R ω (T ξ x)))).real
        {ξ | (fun x => R ω (T ξ x)) ∈ S} ≤ C) :
    (μ.tilted (fun ω => L (fun x => R ω x))).real {ω | (fun x => R ω x) ∈ S} ≤ C := by
  let f := fun ω x => R ω x
  have hf : Measurable f := Measurable.of_eval hR
  apply (tilted_iff_comparison hS hf hw C).mpr
  rw [hr.independent_integral hR ν hT (comparison_measurable hL hS C)
    (comparison_integrable hS hf hw C)]
  refine integral_nonpos fun ω => ?_
  have hω : Measurable (fun ξ x => R ω (T ξ x)) := Measurable.of_eval fun x =>
    (R ω).continuous.measurable.comp (hT x)
  exact (tilted_iff_comparison hS hω (hsec ω).1 C).mp (hsec ω).2

variable {K : Submodule ℝ E} {v : Kᗮ} {p k N δ : ℝ}

/-- The independent column draw used to express the section. -/
def splice (v : Kᗮ) (g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ) : E ≃ₗᵢ[ℝ] E :=
  columnReflection v (g.symm v)

theorem splice_mem (v : Kᗮ) (g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ) (x : E) (hx : x ∈ K) :
    splice v g x = x := columnReflection_fixed _ _ _ hx

theorem splice_apply (v : Kᗮ) (g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ) :
    splice v g v = (g.symm v : E) := columnReflection_send (g.symm.norm_map v).symm

theorem measurable_splice (v : Kᗮ) (x : E) :
    Measurable fun g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ => splice v g x :=
  measurable_columnReflection v (haar_measurable_direction v) x

/-- A fibre on which the original weight is a positive quadratic raised
to a real power. `Q` may vary with the frozen frame. -/
def Fits (v : Kᗮ) (p A : ℝ) (Q : Form Kᗮ) (L : (E → E) → ℝ)
    (R : E ≃ₗᵢ[ℝ] E) : Prop :=
  ∀ g : Kᗮ ≃ₗᵢ[ℝ] Kᗮ, L (fun x => R (splice v g x)) =
    p * log (A * (1 + Q.q (g.symm v)))

/-- Untilted Haar frames are sampled independently of the state. The
inequality on a fibre may use arbitrary, even nonmeasurably chosen, auxiliary
objects because only the event on the original frame enters Fubini. -/
theorem tilted_frame_of_fibres (hr : RightFrame μ R)
    (hR : ∀ x, Measurable fun ω => R ω x) (hv : ‖v‖ = 1)
    {L : (E → E) → ℝ} (hL : Measurable L) {S : Set (E → E)}
    (hS : MeasurableSet S)
    (hw : Integrable (fun ω => exp (L (fun x => R ω x))) μ)
    {C : ℝ} (p : ℝ)
    (hfit : ∀ ω, ∃ (A : ℝ) (Q : Form Kᗮ), 0 < A ∧ Fits v p A Q L (R ω) ∧
      (Q.law (orthogonalHaar Kᗮ) (fun g => g.symm v) A p).real
        {g | (fun x => R ω (splice v g x)) ∈ S} ≤ C) :
    (μ.tilted (fun ω => L (fun x => R ω x))).real {ω | (fun x => R ω x) ∈ S} ≤ C := by
  refine tilted_frame_transfer hr hR (orthogonalHaar Kᗮ) (T := splice v)
    (measurable_splice v) hL hS hw ?_
  intro ω
  obtain ⟨A,Q,hA,hq,hb⟩ := hfit ω
  unfold Fits at hq
  simp_rw [hq]
  exact ⟨integrable_sphere (haar_measurable_direction v)
    (fun g => (g.symm.norm_map v).trans hv) (Q.weight_contDiff hA p).continuous, hb⟩

end SYK.Tilt
