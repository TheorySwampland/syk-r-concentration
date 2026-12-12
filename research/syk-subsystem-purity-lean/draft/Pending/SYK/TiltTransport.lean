module

public import SYK.TiltCutoff
public import SYK.SphereHaar
public import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-!
# From a spherical section to a tilted Haar probability

Multiplying the target inequality by the partition function before
averaging avoids comparing two different normalizing constants. The
quadratic representation and the exceptional set may be established
separately for each frozen frame. Only the original weight and original
event need to be measurable as functions of the frame.
-/

@[expose] public section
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
