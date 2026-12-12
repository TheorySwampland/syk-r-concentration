/-
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Released under Apache 2.0 license as described in the file license/TauCeti.
Authors: The Tau Ceti contributors, Codex

Adapted for SYK from https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti
Selected declarations are collected below with file names and line ranges.
Imports and scopes are localized to this slice at the Atlas Mathlib revision.
-/
module

public import Mathlib.Probability.Distributions.Gaussian.Multivariate
public import Mathlib.Probability.Distributions.Gaussian.Fernique
public import Mathlib.MeasureTheory.Integral.Pi
public import Mathlib.MeasureTheory.Integral.Prod
public import Mathlib.MeasureTheory.Integral.IntegralEqImproper
public import Mathlib.MeasureTheory.Function.LpSeminorm.CompareExp
public import Mathlib.Probability.HasLaw
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

public section
noncomputable section

open MeasureTheory ProbabilityTheory
open scoped ENNReal NNReal


-- TauCeti/MeasureTheory/MeasurableSpace/Pi/SplitAt.lean L23–68
namespace MeasurableEquiv

/-- Separate a coordinate of a dependent product from the remaining coordinates, as a
measurable equivalence. -/
def piSplitAt {ι : Type*} [DecidableEq ι] (i : ι) (α : ι → Type*)
    [∀ j, MeasurableSpace (α j)] : (∀ j, α j) ≃ᵐ α i × (∀ j : {j // j ≠ i}, α j) :=
  letI : Unique {j : ι // j = i} := ⟨⟨⟨i, rfl⟩⟩, fun j ↦ Subtype.ext j.property⟩
  (piEquivPiSubtypeProd α (· = i)).trans
    ((piUnique fun j : {j : ι // j = i} ↦ α j).prodCongr (.refl _))

/-- Splitting a dependent product reads off the chosen coordinate and restricts the others. -/
@[simp] theorem piSplitAt_apply {ι : Type*} [DecidableEq ι]
    {α : ι → Type*} [∀ j, MeasurableSpace (α j)] (i : ι) (x : ∀ j, α j) :
    MeasurableEquiv.piSplitAt i α x = (x i, fun j : {j // j ≠ i} ↦ x j) := (rfl)

/-- The underlying equivalence of the measurable coordinate split is `Equiv.piSplitAt`. -/
@[simp] theorem piSplitAt_toEquiv {ι : Type*} [DecidableEq ι] (i : ι) (α : ι → Type*)
    [∀ j, MeasurableSpace (α j)] : (piSplitAt i α).toEquiv = Equiv.piSplitAt i α := by
  apply Equiv.ext
  intro x
  rw [coe_toEquiv, piSplitAt_apply, Equiv.piSplitAt_apply]

/-- Reconstructing an assignment from its split recovers the chosen coordinate. -/
@[simp] theorem piSplitAt_symm_apply_self {ι : Type*} [DecidableEq ι]
    {α : ι → Type*} [∀ j, MeasurableSpace (α j)] (i : ι)
    (p : α i × (∀ j : {j // j ≠ i}, α j)) :
    (MeasurableEquiv.piSplitAt i α).symm p i = p.1 := by
  simpa only [piSplitAt_apply] using congrArg Prod.fst ((piSplitAt i α).apply_symm_apply p)

/-- Reconstructing an assignment from its split recovers each remaining coordinate. -/
@[simp] theorem piSplitAt_symm_apply_ne {ι : Type*} [DecidableEq ι]
    {α : ι → Type*} [∀ j, MeasurableSpace (α j)] (i : ι)
    (p : α i × (∀ j : {j // j ≠ i}, α j)) (j : ι) (hj : j ≠ i) :
    (MeasurableEquiv.piSplitAt i α).symm p j = p.2 ⟨j, hj⟩ := by
  simpa only [piSplitAt_apply] using
    congrFun (congrArg Prod.snd ((piSplitAt i α).apply_symm_apply p)) ⟨j, hj⟩

/-- Updating the chosen coordinate of a reconstructed assignment replaces the first component
of its split. -/
@[simp] theorem update_piSplitAt_symm {ι : Type*} [DecidableEq ι]
    {α : ι → Type*} [∀ j, MeasurableSpace (α j)] (i : ι)
    (p : α i × (∀ j : {j // j ≠ i}, α j)) (t : α i) :
    Function.update ((piSplitAt i α).symm p) i t = (piSplitAt i α).symm (t, p.2) := by
  refine Function.update_eq_iff.mpr ⟨(piSplitAt_symm_apply_self i (t, p.2)).symm, ?_⟩
  intro j hj
  simp only [piSplitAt_symm_apply_ne i _ j hj]

end MeasurableEquiv

-- TauCeti/MeasureTheory/Integral/Prod/Basic.lean L809–825
namespace MeasureTheory

variable {Z W X : Type*} [MeasurableSpace Z] [MeasurableSpace W]
  {μ : Measure Z} {ν : Measure W} [SFinite μ] [SFinite ν]
  [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- **Fubini's theorem along a measure-preserving map out of a product.** If `μ` and `ν` are
s-finite, `T : W × Z → Y` carries `ν.prod μ` to `ρ`, and `f : Y → X` is `ρ`-integrable, then
`∫ k, ∫ g, f (T (k, g)) ∂μ ∂ν = ∫ y, f y ∂ρ`. -/
theorem MeasurePreserving.integral_integral_comp {Y : Type*} [MeasurableSpace Y] {ρ : Measure Y}
    {T : W × Z → Y} {f : Y → X} (hT : MeasurePreserving T (ν.prod μ) ρ) (hf : Integrable f ρ) :
    ∫ k : W, ∫ g : Z, f (T (k, g)) ∂μ ∂ν = ∫ y : Y, f y ∂ρ :=
  calc ∫ k : W, ∫ g : Z, f (T (k, g)) ∂μ ∂ν
      = ∫ z : W × Z, f (T z) ∂(ν.prod μ) :=
        (integral_prod (f ∘ T) (hT.integrable_comp_of_integrable hf)).symm
    _ = ∫ y : Y, f y ∂ρ :=
        hT.hasLaw.integral_comp hf.aestronglyMeasurable

end MeasureTheory

namespace TauCeti
open Function Set

-- TauCeti/MeasureTheory/Constructions/Pi.lean L447–473
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {α : ι → Type*}
  [∀ i, MeasurableSpace (α i)]

/-- **Splitting off one coordinate of a finite product measure.** `MeasurableEquiv.piSplitAt`,
which reads a product-distributed assignment as its value at `i₀` paired with its values at the
remaining indices, pushes `Measure.pi μ` forward to
`μ i₀ ⊗ Measure.pi fun j : {i // i ≠ i₀} => μ j`.

This is Mathlib's `MeasureTheory.measurePreserving_piEquivPiSubtypeProd` for the predicate
`(· = i₀)`, with the one-element factor collapsed to `μ i₀`. -/
theorem measurePreserving_piSplitAt (μ : ∀ i, Measure (α i)) [∀ i, SigmaFinite (μ i)] (i₀ : ι) :
    MeasurePreserving (MeasurableEquiv.piSplitAt i₀ α)
      (Measure.pi μ) ((μ i₀).prod (Measure.pi fun j : {i // i ≠ i₀} => μ j)) := by
  let _ : Unique {i : ι // i = i₀} := ⟨⟨⟨i₀, rfl⟩⟩, fun x => Subtype.ext x.property⟩
  let _ : Fintype {i : ι // i = i₀} := Subtype.fintype _
  have hfun :
      Prod.map (MeasurableEquiv.piUnique fun i : {i : ι // i = i₀} => α i) id ∘
        MeasurableEquiv.piEquivPiSubtypeProd α (· = i₀) =
      ⇑(MeasurableEquiv.piSplitAt i₀ α) := by
    funext x
    rw [MeasurableEquiv.piSplitAt_apply]
    -- The singleton factor evaluates at its default element `⟨i₀, rfl⟩`.
    rfl
  rw [← hfun]
  exact ((measurePreserving_piUnique fun i : {i : ι // i = i₀} => μ i).prod
    (MeasurePreserving.id (Measure.pi fun j : {i : ι // i ≠ i₀} => μ j))).comp
    (measurePreserving_piEquivPiSubtypeProd μ (· = i₀))

-- TauCeti/MeasureTheory/Constructions/Pi.lean L538–570
/-- **Resampling one coordinate.** Overwriting the `i`-th coordinate of a product sample by an
independent draw from `μ i` pushes `Measure.pi μ ⊗ μ i` forward to `μ i univ • Measure.pi μ`: the
discarded old coordinate contributes its total mass, which may be infinite. -/
theorem map_update_prod_pi (μ : ∀ i, Measure (α i)) [∀ i, SigmaFinite (μ i)] (i : ι) :
    Measure.map (fun q : (∀ j, α j) × α i => Function.update q.1 i q.2)
      ((Measure.pi μ).prod (μ i)) = μ i Set.univ • Measure.pi μ := by
  -- The refresh splits off the old coordinate, discards it and inserts the new one.
  let e := MeasurableEquiv.piSplitAt i α
  have hsplit := measurePreserving_piSplitAt μ i
  have hfun : (fun q : (∀ j, α j) × α i => Function.update q.1 i q.2) =
      e.symm ∘ Prod.swap ∘ Prod.map Prod.snd id ∘ Prod.map e id := by
    ext1 ⟨x, b⟩
    conv_lhs => rw [← e.symm_apply_apply x]
    exact MeasurableEquiv.update_piSplitAt_symm i (e x) b
  have hdrop : MeasurePreserving (Prod.snd : α i × (∀ j : {j // j ≠ i}, α j) → _)
      ((μ i).prod (Measure.pi fun j : {j // j ≠ i} => μ j))
      (μ i Set.univ • Measure.pi fun j : {j // j ≠ i} => μ j) :=
    ⟨measurable_snd, Measure.map_snd_prod⟩
  rw [hfun, ← Measure.map_map e.symm.measurable (by fun_prop),
    ← Measure.map_map measurable_swap (by fun_prop),
    ← Measure.map_map (measurable_snd.prodMap measurable_id) (e.measurable.prodMap measurable_id),
    (hsplit.prod (MeasurePreserving.id (μ i))).map_eq,
    (hdrop.prod (MeasurePreserving.id (μ i))).map_eq, Measure.prod_smul_left, Measure.map_smul,
    Measure.prod_swap, Measure.map_smul, (MeasurePreserving.symm e hsplit).map_eq]
  exacts [e.symm.measurable.aemeasurable, measurable_swap.aemeasurable]

/-- Resampling one probability coordinate of a product sample from an independent draw of that
coordinate's law preserves the product measure. -/
theorem measurePreserving_update_prod_pi (μ : ∀ i, Measure (α i)) [∀ i, SigmaFinite (μ i)]
    (i : ι) [IsProbabilityMeasure (μ i)] :
    MeasurePreserving (fun q : (∀ j, α j) × α i => Function.update q.1 i q.2)
      ((Measure.pi μ).prod (μ i)) (Measure.pi μ) :=
  ⟨measurable_update', by rw [map_update_prod_pi, measure_univ, one_smul]⟩

-- TauCeti/MeasureTheory/Integral/Pi.lean L132–138
/-- Averaging an integrable function over a freshly resampled probability coordinate preserves its
expectation under `Measure.pi`. -/
theorem integral_integral_update_pi {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (μ : ∀ i, Measure (α i)) [∀ i, SigmaFinite (μ i)] (i : ι) [IsProbabilityMeasure (μ i)]
    {h : (∀ j, α j) → E} (hh : Integrable h (Measure.pi μ)) :
    ∫ x, ∫ y, h (Function.update x i y) ∂μ i ∂Measure.pi μ = ∫ x, h x ∂Measure.pi μ :=
  (measurePreserving_update_prod_pi μ i).integral_integral_comp hh

end TauCeti

-- TauCeti/MeasureTheory/Function/L1Space/CenteredMoment.lean L23–45
namespace Continuous

/-- A continuous function `f : ℝ → E` whose centered first moment `(x - c) • f x` is integrable
against a finite measure `ρ` is itself integrable against `ρ`. -/
theorem integrable_of_integrable_sub_smul {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] {ρ : Measure ℝ} [IsFiniteMeasure ρ] {c : ℝ} {f : ℝ → E}
    (hf : Continuous f) (hxf : Integrable (fun x => (x - c) • f x) ρ) : Integrable f ρ := by
  obtain ⟨C, hC⟩ := (isCompact_Icc (a := c - 1) (b := c + 1)).exists_bound_of_continuousOn
    hf.continuousOn
  have hC0 : 0 ≤ C := (norm_nonneg _).trans (hC c ⟨by linarith, by linarith⟩)
  refine Integrable.mono' (g := fun x => C + ‖(x - c) • f x‖) ((integrable_const C).add hxf.norm)
    hf.aestronglyMeasurable (ae_of_all _ fun x => ?_)
  by_cases hx : |x - c| < 1
  · have hx' : x ∈ Set.Icc (c - 1) (c + 1) := by
      rw [abs_lt] at hx
      exact ⟨by linarith [hx.1], by linarith [hx.2]⟩
    exact (hC x hx').trans (le_add_of_nonneg_right (norm_nonneg _))
  · calc
      ‖f x‖ ≤ |x - c| * ‖f x‖ := le_mul_of_one_le_left (norm_nonneg _) (not_lt.mp hx)
      _ =       ‖(x - c) • f x‖ := by rw [norm_smul, Real.norm_eq_abs]
      _ ≤ C + ‖(x - c) • f x‖ := le_add_of_nonneg_left hC0

end Continuous

namespace ENNReal

-- TauCeti/Data/ENNReal/Inv.lean L457–460
theorem inv_mul_inv_mul_cancel {c : ℝ≥0∞} (hc₀ : c ≠ 0) (hc : c ≠ ∞) (p : ℝ≥0∞) :
    (c * (p * c)⁻¹)⁻¹ = p := by
  rw [ENNReal.mul_inv (.inr hc) (.inr hc₀), mul_left_comm, ENNReal.mul_inv_cancel hc₀ hc, mul_one,
    inv_inv]

end ENNReal

namespace TauCeti

-- TauCeti/MeasureTheory/Function/LpSeminorm/CompareExp.lean L134–143
/-- **Hölder's inequality** for a finite product with a common exponent: a product of functions
indexed by a nonempty finset `s` lies in `Lᵖ` when every factor lies in `L^(p * s.card)`. This is
`MeasureTheory.MemLp.fun_prod` with equal exponents, and it holds for any measure. -/
theorem memLp_fun_prod_of_memLp_mul_card {ι α 𝕜 : Type*} {_ : MeasurableSpace α}
    [NormedCommRing 𝕜] {μ : Measure α} {f : ι → α → 𝕜} {s : Finset ι} (hs : s.Nonempty)
    {p : ℝ≥0∞} (hf : ∀ i ∈ s, MemLp (f i) (p * s.card) μ) :
    MemLp (fun x ↦ ∏ i ∈ s, f i x) p μ := by
  have h := MemLp.fun_prod hf
  rwa [Finset.sum_const, nsmul_eq_mul, ENNReal.inv_mul_inv_mul_cancel
    (Nat.cast_ne_zero.2 hs.card_pos.ne') (ENNReal.natCast_ne_top _)] at h

-- TauCeti/MeasureTheory/Function/L1Space/Integrable.lean L594–612
/-- A product of functions indexed by a nonempty finset `s` is integrable when every factor lies
in `L^(s.card)`, for any measure. -/
theorem integrable_fun_prod_of_memLp_card_of_nonempty {X ι 𝕜 : Type*} [MeasurableSpace X]
    [NormedCommRing 𝕜] {μ : Measure X} {f : ι → X → 𝕜} {s : Finset ι} (hs : s.Nonempty)
    (hf : ∀ i ∈ s, MemLp (f i) s.card μ) :
    Integrable (fun x ↦ ∏ i ∈ s, f i x) μ :=
  memLp_one_iff_integrable.1 <| memLp_fun_prod_of_memLp_mul_card hs fun i hi ↦ by
    simpa only [one_mul] using hf i hi

/-- On a finite measure space, a product of functions indexed by a finset `s` is integrable when
every factor lies in `L^(s.card)`. The finite measure is needed only for the empty product; see
`TauCeti.integrable_fun_prod_of_memLp_card_of_nonempty` for nonempty `s` and any measure. -/
theorem integrable_fun_prod_of_memLp_card {X ι 𝕜 : Type*} [MeasurableSpace X]
    [NormedCommRing 𝕜] {μ : Measure X} [IsFiniteMeasure μ] {f : ι → X → 𝕜} {s : Finset ι}
    (hf : ∀ i ∈ s, MemLp (f i) s.card μ) :
    Integrable (fun x ↦ ∏ i ∈ s, f i x) μ := by
  rcases s.eq_empty_or_nonempty with rfl | hs
  · simp
  exact integrable_fun_prod_of_memLp_card_of_nonempty hs hf

end TauCeti

namespace TauCeti.Probability
open Real

-- TauCeti/Probability/Distributions/Gaussian/Basic.lean L223–245
/-- The derivative of the Gaussian density in its real argument is `-(x - μ) / v` times the
density. At zero variance both sides vanish. -/
theorem hasDerivAt_gaussianPDFReal (μ : ℝ) (v : ℝ≥0) (x : ℝ) :
    HasDerivAt (gaussianPDFReal μ v) (-(x - μ) / (v : ℝ) * gaussianPDFReal μ v x) x := by
  rcases eq_or_ne v 0 with rfl | hv
  · simp [gaussianPDFReal_zero_var]
  rw [gaussianPDFReal_def]
  -- the derivative of the exponent `-(x - μ) ^ 2 / (2 * v)`
  have hq := (((hasDerivAt_id' x).sub_const μ).fun_pow 2).fun_neg.div_const (2 * (v : ℝ))
  convert hq.exp.const_mul (√(2 * π * (v : ℝ)))⁻¹ using 1
  field_simp
  ring

/-- At positive variance, a function is integrable against `gaussianReal μ v` if and only if its
product with the Gaussian density is Lebesgue integrable. -/
theorem integrable_gaussianReal_iff_integrable_gaussianPDFReal_smul {E : Type*}
    [NormedAddCommGroup E] [NormedSpace ℝ E] {μ : ℝ} {v : ℝ≥0} (hv : v ≠ 0) {g : ℝ → E} :
    MeasureTheory.Integrable g (gaussianReal μ v) ↔
      MeasureTheory.Integrable (fun x => gaussianPDFReal μ v x • g x) := by
  rw [gaussianReal_of_var_ne_zero μ hv,
    MeasureTheory.integrable_withDensity_iff_integrable_smul' (measurable_gaussianPDF μ v)
      (MeasureTheory.ae_of_all _ fun _ => gaussianPDF_lt_top)]
  simp only [toReal_gaussianPDF]

end TauCeti.Probability

-- TauCeti/Probability/Distributions/Gaussian/IntegrationByParts/Basic.lean L31–83
namespace TauCeti.Probability

/-- **Gaussian integration by parts** for vector-valued test functions. For a differentiable
function whose derivative and centered first moment are integrable under `gaussianReal μ v`, its
centered first moment is `v` times the expectation of its derivative. At zero variance both sides
vanish. -/
theorem integral_sub_smul_eq_smul_integral_deriv_gaussianReal {E : Type*}
    [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (μ : ℝ) (v : ℝ≥0) (f : ℝ → E)
    (hf : Differentiable ℝ f)
    (hxf : Integrable (fun x => (x - μ) • f x) (gaussianReal μ v))
    (hdf : Integrable (deriv f) (gaussianReal μ v)) :
    ∫ x, (x - μ) • f x ∂(gaussianReal μ v) =
      (v : ℝ) • ∫ x, deriv f x ∂(gaussianReal μ v) := by
  rcases eq_or_ne v 0 with rfl | hv
  · have hm : StronglyMeasurable (fun x : ℝ => (x - μ) • f x) :=
      ((continuous_id.sub continuous_const).smul hf.continuous).stronglyMeasurable
    rw [gaussianReal_zero_var, integral_dirac' _ _ hm]
    simp
  have hv' : (v : ℝ) ≠ 0 := NNReal.coe_ne_zero.mpr hv
  have hfi := hf.continuous.integrable_of_integrable_sub_smul hxf
  let p : ℝ → ℝ := gaussianPDFReal μ v
  have hfp : Integrable (fun x => (-(x - μ) / (v : ℝ) * p x) • f x) volume := by
    have h := Integrable.smul (-(v : ℝ)⁻¹)
      ((integrable_gaussianReal_iff_integrable_gaussianPDFReal_smul hv).1 hxf)
    refine h.congr (ae_of_all _ fun x => ?_)
    simp only [Pi.smul_apply, smul_smul]
    congr 1
    ring
  have hparts : ∫ x, p x • deriv f x = -∫ x, (-(x - μ) / (v : ℝ) * p x) • f x := by
    have h := integral_bilinear_hasDerivAt_right_eq_neg_left_of_integrable
      (L := ContinuousLinearMap.lsmul ℝ ℝ) (u := p) (v := f)
      (u' := fun x => -(x - μ) / (v : ℝ) * p x) (v' := deriv f)
      (fun x _ => hasDerivAt_gaussianPDFReal μ v x) (fun x _ => (hf x).hasDerivAt)
      (by simpa only [ContinuousLinearMap.lsmul_apply] using
        (integrable_gaussianReal_iff_integrable_gaussianPDFReal_smul hv).1 hdf)
      (by simpa only [ContinuousLinearMap.lsmul_apply] using hfp)
      (by simpa only [ContinuousLinearMap.lsmul_apply] using
        (integrable_gaussianReal_iff_integrable_gaussianPDFReal_smul hv).1 hfi)
    simpa only [ContinuousLinearMap.lsmul_apply] using h
  have hgauss (g : ℝ → E) : ∫ x, g x ∂(gaussianReal μ v) = ∫ x, p x • g x :=
    integral_gaussianReal_eq_integral_smul hv
  have hkernel (x : ℝ) :
      p x • (x - μ) • f x = (-(v : ℝ)) • ((-(x - μ) / (v : ℝ) * p x) • f x) := by
    rw [smul_smul, smul_smul]
    congr 1
    field_simp
  calc
    ∫ x, (x - μ) • f x ∂(gaussianReal μ v) = ∫ x, p x • (x - μ) • f x := hgauss _
    _ = ∫ x, (-(v : ℝ)) • ((-(x - μ) / (v : ℝ) * p x) • f x) :=
      integral_congr_ae (ae_of_all _ hkernel)
    _ = (-(v : ℝ)) • ∫ x, (-(x - μ) / (v : ℝ) * p x) • f x := integral_smul _ _
    _ = (v : ℝ) • ∫ x, p x • deriv f x := by rw [hparts, smul_neg, neg_smul]
    _ = (v : ℝ) • ∫ x, deriv f x ∂(gaussianReal μ v) := by rw [hgauss (deriv f)]

end TauCeti.Probability

-- TauCeti/Probability/Distributions/Gaussian/Pi.lean L47–74
namespace ProbabilityTheory

/-- A finite product of Gaussian measures on second-countable real normed Borel spaces
is Gaussian. -/
instance isGaussian_pi {ι : Type*} [Fintype ι] {E : ι → Type*}
    [∀ i, NormedAddCommGroup (E i)] [∀ i, NormedSpace ℝ (E i)] [∀ i, MeasurableSpace (E i)]
    [∀ i, BorelSpace (E i)] [∀ i, SecondCountableTopology (E i)]
    (μ : (i : ι) → Measure (E i)) [∀ i, IsGaussian (μ i)] : IsGaussian (Measure.pi μ) := by
  classical
  refine isGaussian_of_charFunDual_eq fun L ↦ ?_
  -- A linear form on the product is the sum of its restrictions to the factors.
  have hL : ⇑L = ∑ i, fun x : (i : ι) → E i ↦ L.comp (.single ℝ E i) (x i) := by
    funext x
    simpa only [Finset.sum_apply] using
      (ContinuousLinearMap.sum_comp_single (L := L) (v := x)).symm
  have hmean : (Measure.pi μ)[L] = ∑ i, (μ i)[L.comp (.single ℝ E i)] := by
    simp only [hL, Finset.sum_apply]
    rw [integral_finsetSum _ fun i _ ↦ integrable_comp_eval (IsGaussian.integrable_dual _ _)]
    exact Finset.sum_congr rfl fun i _ ↦ integral_comp_eval (by fun_prop)
  have hvar : Var[L; Measure.pi μ] = ∑ i, Var[L.comp (.single ℝ E i); μ i] := by
    rw [hL]
    exact variance_sum_pi fun i ↦ IsGaussian.memLp_dual (μ i) _ 2 (by simp)
  rw [charFunDual_pi, integral_complex_ofReal, hmean, hvar]
  simp_rw [IsGaussian.charFunDual_eq, ← Complex.exp_sum, integral_complex_ofReal]
  push_cast
  rw [Finset.sum_sub_distrib, Finset.sum_mul, Finset.sum_div]

end ProbabilityTheory

-- TauCeti/Probability/Distributions/Gaussian/MixedMoments.lean L41–61
namespace ProbabilityTheory.IsGaussian

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [MeasurableSpace E] [BorelSpace E]

/-- Finite products of affine linear observables of a Gaussian measure are integrable,
including real or complex observables and the empty product. -/
theorem integrable_prod_clm (μ : Measure E) [IsGaussian μ]
    {ι 𝕜 : Type*} [RCLike 𝕜] (s : Finset ι) (L : ι → E →L[ℝ] 𝕜) (c : ι → 𝕜) :
    Integrable (fun x ↦ ∏ i ∈ s, (L i x + c i)) μ :=
  TauCeti.integrable_fun_prod_of_memLp_card fun i _ ↦
    ((memLp_map_measure_iff (by fun_prop) (by fun_prop)).1
      (IsGaussian.memLp_id (μ.map (L i)) _ (by simp))).add (memLp_const (c i))

/-- An affine linear observable times a finite product of affine linear observables is
integrable under a Gaussian measure, for real or complex observables. -/
theorem integrable_clm_add_mul_prod (μ : Measure E) [IsGaussian μ] {ι 𝕜 : Type*} [RCLike 𝕜]
    (s : Finset ι) (L₀ : E →L[ℝ] 𝕜) (c₀ : 𝕜) (L : ι → E →L[ℝ] 𝕜) (c : ι → 𝕜) :
    Integrable (fun x ↦ (L₀ x + c₀) * ∏ i ∈ s, (L i x + c i)) μ := by
  simpa [Finset.prod_insertNone] using
    integrable_prod_clm μ s.insertNone (fun i ↦ i.elim L₀ L) (fun i ↦ i.elim c₀ c)

end ProbabilityTheory.IsGaussian

open Finset

-- TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean L62–187
namespace TauCeti.Probability

variable {ι κ : Type*} [DecidableEq ι]

/-- Integration by parts for a product of affine functions of a real Gaussian.
Real and complex coefficients are allowed, including zero variance. -/
theorem integral_sub_mul_prod_affine_gaussianReal {𝕜 : Type*} [RCLike 𝕜] (m : ℝ) (v : ℝ≥0)
    (s : Finset ι) (a b : ι → 𝕜) :
    (∫ x, ((x - m : ℝ) : 𝕜) * ∏ i ∈ s, (a i * (x : 𝕜) + b i) ∂gaussianReal m v) =
      ((v : ℝ) : 𝕜) * ∑ i ∈ s, a i *
        ∫ x, ∏ j ∈ s.erase i, (a j * (x : 𝕜) + b j) ∂gaussianReal m v := by
  classical
  let L (i : ι) : ℝ →L[ℝ] 𝕜 := ContinuousLinearMap.toSpanSingleton ℝ (a i)
  have hint (t : Finset ι) :
      Integrable (fun x : ℝ ↦ ∏ i ∈ t, (a i * (x : 𝕜) + b i)) (gaussianReal m v) := by
    simpa [L, RCLike.real_smul_eq_coe_mul, mul_comm] using
      IsGaussian.integrable_prod_clm (gaussianReal m v) t L b
  have hder (x : ℝ) : HasDerivAt (fun x : ℝ ↦ ∏ i ∈ s, (a i * (x : 𝕜) + b i))
      (∑ i ∈ s, a i * ∏ j ∈ s.erase i, (a j * (x : 𝕜) + b j)) x := by
    simpa only [smul_eq_mul, mul_comm, id_eq, mul_one, RCLike.ofRealCLM_apply,
      RCLike.ofReal_one] using HasDerivAt.fun_finsetProd
      (u := s) (fun i _ ↦
        ((RCLike.ofRealCLM : ℝ →L[ℝ] 𝕜).hasDerivAt.const_mul (a i)).add_const (b i))
  have hdf : deriv (fun x : ℝ ↦ ∏ i ∈ s, (a i * (x : 𝕜) + b i)) =
      fun x : ℝ ↦ ∑ i ∈ s, a i * ∏ j ∈ s.erase i, (a j * (x : 𝕜) + b j) :=
    funext fun x : ℝ ↦ (hder x).deriv
  simp_rw [← RCLike.real_smul_eq_coe_mul]
  rw [integral_sub_smul_eq_smul_integral_deriv_gaussianReal m v _
    (fun x : ℝ ↦ (hder x).differentiableAt)
    (by
      simpa [L, sub_eq_add_neg, RCLike.real_smul_eq_coe_mul, RCLike.ofReal_sub,
        RCLike.algebraMap_eq_ofReal, mul_comm] using
        IsGaussian.integrable_clm_add_mul_prod (gaussianReal m v) s
          (RCLike.ofRealCLM : ℝ →L[ℝ] 𝕜) (-(m : 𝕜)) L b)
    (by rw [hdf]; exact integrable_finsetSum s fun i _ ↦ (hint _).const_mul _), hdf,
    integral_finsetSum _ (fun i _ ↦ (hint _).const_mul _)]
  simp_rw [integral_const_mul]

section Product

variable [Fintype κ] [DecidableEq κ] {𝕜 : Type*} [RCLike 𝕜]

/-- Integration by parts in one coordinate of a finite product of standard Gaussians,
with a product of real or complex affine test functions. -/
theorem integral_eval_mul_prod_pi_gaussianReal (s : Finset ι)
    (L : ι → (κ → ℝ) →L[ℝ] 𝕜) (c : ι → 𝕜) (k : κ) :
    (∫ x, (x k : 𝕜) * ∏ i ∈ s, (L i x + c i) ∂Measure.pi (fun _ : κ ↦ gaussianReal 0 1)) =
      ∑ i ∈ s, L i (Pi.single k 1) *
        ∫ x, ∏ j ∈ s.erase i, (L j x + c j) ∂Measure.pi (fun _ : κ ↦ gaussianReal 0 1) := by
  let μ := Measure.pi (fun _ : κ ↦ gaussianReal 0 1)
  have hint (t : Finset ι) : Integrable (fun x ↦ ∏ i ∈ t, (L i x + c i)) μ :=
    IsGaussian.integrable_prod_clm μ t L c
  have hfull : Integrable (fun x ↦ (x k : 𝕜) * ∏ i ∈ s, (L i x + c i)) μ := by
    simpa using IsGaussian.integrable_clm_add_mul_prod μ s
      (RCLike.ofRealCLM.comp (ContinuousLinearMap.proj k)) 0 L c
  -- Resampling one coordinate makes each affine form affine in the new scalar value.
  have hslice (i : ι) (x : κ → ℝ) (y : ℝ) :
      L i (Function.update x k y) + c i =
        L i (Pi.single k 1) * (y : 𝕜) + (L i (x - Pi.single k (x k)) + c i) := by
    rw [Pi.update_eq_sub_add_single, map_add]
    have hs : Pi.single k y = y • Pi.single k (1 : ℝ) := by
      simpa using Pi.single_smul (f := fun _ : κ ↦ ℝ) k y (1 : ℝ)
    rw [hs, map_smul, RCLike.real_smul_eq_coe_mul]
    ring
  have hslices (t : Finset ι) : Integrable
      (fun x ↦ ∫ y, ∏ i ∈ t, (L i (Function.update x k y) + c i) ∂gaussianReal 0 1) μ :=
    Integrable.integral_prod_left <|
      (measurePreserving_update_prod_pi (fun _ : κ ↦ gaussianReal 0 1) k)
        |>.integrable_comp_of_integrable (hint t)
  -- Apply the scalar identity on each slice, then restore the product measure.
  calc
    _ = ∫ x, ∫ y, (y : 𝕜) * ∏ i ∈ s, (L i (Function.update x k y) + c i)
        ∂gaussianReal 0 1 ∂μ := by
      simpa using (integral_integral_update_pi (fun _ : κ ↦ gaussianReal 0 1) k hfull).symm
    _ = ∫ x, ∑ i ∈ s, L i (Pi.single k 1) *
        ∫ y, ∏ j ∈ s.erase i, (L j (Function.update x k y) + c j) ∂gaussianReal 0 1 ∂μ := by
      apply integral_congr_ae
      filter_upwards with x
      simp_rw [hslice]
      simpa only [sub_zero, NNReal.coe_one, RCLike.ofReal_one, one_mul] using
        integral_sub_mul_prod_affine_gaussianReal 0 1 s
          (fun i ↦ L i (Pi.single k 1)) (fun i ↦ L i (x - Pi.single k (x k)) + c i)
    _ = ∑ i ∈ s, L i (Pi.single k 1) *
        ∫ x, ∫ y, ∏ j ∈ s.erase i, (L j (Function.update x k y) + c j)
          ∂gaussianReal 0 1 ∂μ := by
      rw [integral_finsetSum _ (fun i _ ↦ (hslices _).const_mul _)]
      simp_rw [integral_const_mul]
    _ = _ := by
      apply sum_congr rfl
      intro i _
      congr 1
      exact integral_integral_update_pi (fun _ : κ ↦ gaussianReal 0 1) k (hint (s.erase i))

/-- A product moment of affine forms of independent standard Gaussians reduces by pairing
one distinguished linear form with each remaining form. The coefficient is the Euclidean
bilinear pairing of their coefficient vectors, without conjugation in the complex case. -/
theorem integral_clm_mul_prod_pi_gaussianReal (s : Finset ι)
    (L₀ : (κ → ℝ) →L[ℝ] 𝕜) (L : ι → (κ → ℝ) →L[ℝ] 𝕜) (c : ι → 𝕜) :
    (∫ x, L₀ x * ∏ i ∈ s, (L i x + c i) ∂Measure.pi (fun _ : κ ↦ gaussianReal 0 1)) =
      ∑ i ∈ s, (∑ k, L₀ (Pi.single k 1) * L i (Pi.single k 1)) *
        ∫ x, ∏ j ∈ s.erase i, (L j x + c j) ∂Measure.pi (fun _ : κ ↦ gaussianReal 0 1) := by
  have hlin (x : κ → ℝ) : L₀ x = ∑ k, L₀ (Pi.single k 1) * (x k : 𝕜) := by
    conv_lhs => rw [← Finset.univ_sum_single x]
    simp only [map_sum]
    apply sum_congr rfl
    intro k _
    have hs : Pi.single k (x k) = x k • Pi.single k (1 : ℝ) := by
      simpa using Pi.single_smul (f := fun _ : κ ↦ ℝ) k (x k) (1 : ℝ)
    simp [hs, RCLike.real_smul_eq_coe_mul, mul_comm]
  have hint (k : κ) : Integrable (fun x ↦ (x k : 𝕜) * ∏ i ∈ s, (L i x + c i))
      (Measure.pi (fun _ : κ ↦ gaussianReal 0 1)) := by
    simpa using IsGaussian.integrable_clm_add_mul_prod _ s
      (RCLike.ofRealCLM.comp (ContinuousLinearMap.proj k)) 0 L c
  have hfun : (fun x ↦ L₀ x * ∏ i ∈ s, (L i x + c i)) =
      fun x ↦ ∑ k, L₀ (Pi.single k 1) * ((x k : 𝕜) * ∏ i ∈ s, (L i x + c i)) := by
    funext x
    rw [hlin x, sum_mul]
    simp only [mul_assoc]
  rw [hfun]
  rw [integral_finsetSum _ (fun k _ ↦ (hint k).const_mul _)]
  simp_rw [integral_const_mul, integral_eval_mul_prod_pi_gaussianReal,
    mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [sum_mul]

end Product

end TauCeti.Probability
