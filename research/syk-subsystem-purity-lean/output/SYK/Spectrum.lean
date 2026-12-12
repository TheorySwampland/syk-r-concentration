/-
Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Adaptation in this project: use the fixed-degree resultant instead of the signed
discriminant in the short injectivity proofs, and add the Gaussian pencil argument.
Adapted from TauCeti/Analysis/Matrix/Eigenvalues/{Discriminant,SimpleSpectrum}.lean
at e0c9948c9a026d0ec4127fb1b9869c43aac2c83c.
-/
module

public import TauCeti.MeasureTheory.Measure.MvPolynomialZeroLocus
public import Mathlib.Analysis.Matrix.Spectrum
public import Mathlib.FieldTheory.Separable
public import Mathlib.MeasureTheory.Function.SpecialFunctions.Basic
public import Mathlib.Probability.Distributions.Gaussian.Real
public import Mathlib.RingTheory.Polynomial.Resultant.Basic
public import Mathlib.Topology.Instances.Matrix

/-!
# Simple spectrum for a finite Hermitian pencil

The witness is a point in the actual parameter space. A diagonal witness with
injective diagonal is sufficient. Independence is used only via the product law.
Embedding ℝ into ℂ preserves the absence of atoms, so the zero-locus argument
applies to complex polynomial coefficients even for a real ensemble.
-/

@[expose] public section

noncomputable section

open MeasureTheory ProbabilityTheory Matrix

namespace SYK

variable {ι σ : Type*} [Fintype ι]

/-- Matrix family with a real parameter for each coupling. -/
def pencil (A : ι → Matrix σ σ ℂ) (J : ι → ℝ) : Matrix σ σ ℂ :=
  ∑ i, (J i : ℂ) • A i

theorem pencil_hermitian {A : ι → Matrix σ σ ℂ} (hA : ∀ i, (A i).IsHermitian)
    (J : ι → ℝ) : (pencil A J).IsHermitian := by
  rw [pencil, IsHermitian, Matrix.conjTranspose_sum]
  exact Finset.sum_congr rfl fun i _ =>
    ((hA i).smul (show IsSelfAdjoint (J i : ℂ) from Complex.conj_ofReal _)).eq

theorem continuous_pencil (A : ι → Matrix σ σ ℂ) : Continuous (pencil A) := by
  unfold pencil
  exact continuous_finsetSum _ fun i _ =>
    (Complex.continuous_ofReal.comp (continuous_apply i)).smul continuous_const

/-- A polynomial over ℂ that does not vanish identically is a.e. nonzero
on independent real coordinates with atomless finite laws. -/
theorem ae_complex_eval_ne_zero (μ : ι → Measure ℝ)
    [∀ i, IsFiniteMeasure (μ i)] [∀ i, NullSingletonClass (μ i)]
    (P : MvPolynomial ι ℂ) (hP : P ≠ 0) :
    ∀ᵐ J ∂Measure.pi μ, MvPolynomial.eval (fun i => (J i : ℂ)) P ≠ 0 := by
  let f : ι → ℝ → ℂ := fun _ => Complex.ofReal
  have hf : ∀ i, Measurable (f i) := fun _ => Complex.measurable_ofReal
  have : ∀ i, NullSingletonClass ((μ i).map (f i)) := by
    intro i
    constructor
    intro z
    rw [Measure.map_apply (hf i) (measurableSet_singleton z)]
    exact measure_mono_null
      (show f i ⁻¹' {z} ⊆ {z.re} from fun x hx =>
        show x = z.re by rw [← (show (x : ℂ) = z from hx)]; rfl)
      (measure_singleton _)
  have hF := measurable_pi_iff.mpr
    (show ∀ i, Measurable (fun J : ι → ℝ => f i (J i)) from
      fun i => (hf i).comp (measurable_pi_apply i))
  apply ae_of_ae_map (p := fun z => MvPolynomial.eval z P ≠ 0) hF.aemeasurable
  rw [Measure.pi_map_pi (μ := μ) (f := f) (fun i => (hf i).aemeasurable)]
  exact compl_mem_ae_iff.mpr (MvPolynomial.measure_pi_setOfPred_eval_eq_zero _ P hP)

variable [Fintype σ] [DecidableEq σ]

/-- Ordered eigenvalues have no ties iff the characteristic polynomial is separable.
The ordering used by Mathlib is nonincreasing. -/
theorem simple_iff_separable {H : Matrix σ σ ℂ} (hH : H.IsHermitian) :
    Function.Injective hH.eigenvalues₀ ↔ H.charpoly.Separable := by
  have hh : Function.Injective hH.eigenvalues ↔ Function.Injective hH.eigenvalues₀ :=
    Equiv.injective_comp _ _
  rw [← hh, hH.charpoly_eq, Polynomial.separable_prod_X_sub_C_iff]
  exact (RCLike.ofReal_injective (K := ℂ)).of_comp_iff _ |>.symm

theorem simple_of_eq_diagonal {H : Matrix σ σ ℂ} (hH : H.IsHermitian)
    {d : σ → ℂ} (h : H = diagonal d) (hd : Function.Injective d) :
    Function.Injective hH.eigenvalues₀ := by
  rw [simple_iff_separable hH, h, Matrix.charpoly_diagonal,
    Polynomial.separable_prod_X_sub_C_iff]
  exact hd

/-- The determinant of the Sylvester matrix of the characteristic polynomial
and its derivative. The fixed sizes are important under specialization. -/
private def sepTest {R : Type*} [CommRing R] (H : Matrix σ σ R) : R :=
  Polynomial.resultant H.charpoly H.charpoly.derivative (Fintype.card σ) (Fintype.card σ - 1)

private theorem sepTest_map {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (H : Matrix σ σ R) : φ (sepTest H) = sepTest (H.map φ) := by
  rw [sepTest, sepTest, Matrix.charpoly_map, Polynomial.derivative_map,
    Polynomial.resultant_map_map]

private theorem sepTest_ne_zero_iff (H : Matrix σ σ ℂ) :
    sepTest H ≠ 0 ↔ H.charpoly.Separable := by
  rw [Polynomial.separable_def, ← Polynomial.isUnit_resultant_iff_isCoprime H.charpoly_monic,
    isUnit_iff_ne_zero, Polynomial.natDegree_derivative, Matrix.charpoly_natDegree_eq_dim]
  rfl

private def symbolicPencil (A : ι → Matrix σ σ ℂ) : Matrix σ σ (MvPolynomial ι ℂ) :=
  Matrix.of fun a b => ∑ i, MvPolynomial.X i * MvPolynomial.C (A i a b)

private theorem eval_sepTest (A : ι → Matrix σ σ ℂ) (J : ι → ℝ) :
    MvPolynomial.eval (fun i => (J i : ℂ)) (sepTest (symbolicPencil A)) =
      sepTest (pencil A J) := by
  rw [sepTest_map]
  congr 1
  ext a b
  simp [symbolicPencil, pencil, Matrix.sum_apply]

/-- A single simple point excludes repeated eigenvalues a.s. for the whole
pencil. No absolute continuity in the space of all matrices is assumed. -/
theorem ae_simple_pencil (A : ι → Matrix σ σ ℂ)
    (hA : ∀ J, (pencil A J).IsHermitian)
    (hw : ∃ J, Function.Injective (hA J).eigenvalues₀)
    (μ : ι → Measure ℝ) [∀ i, IsFiniteMeasure (μ i)] [∀ i, NullSingletonClass (μ i)] :
    ∀ᵐ J ∂Measure.pi μ, Function.Injective (hA J).eigenvalues₀ := by
  obtain ⟨J₀, h₀⟩ := hw
  have hP : sepTest (symbolicPencil A) ≠ 0 := by
    have hv := (sepTest_ne_zero_iff _).mpr ((simple_iff_separable _).mp h₀)
    rw [← eval_sepTest] at hv
    exact fun h => hv (by rw [h, map_zero])
  filter_upwards [ae_complex_eval_ne_zero μ _ hP] with J hJ
  rw [eval_sepTest, sepTest_ne_zero_iff] at hJ
  exact (simple_iff_separable _).mpr hJ

/-- The Gaussian normalization here is exactly the one used for the quartic couplings. -/
theorem ae_simple_gaussianPencil (A : ι → Matrix σ σ ℂ)
    (hA : ∀ J, (pencil A J).IsHermitian)
    (hw : ∃ J, Function.Injective (hA J).eigenvalues₀) :
    ∀ᵐ J ∂(Measure.pi fun _ : ι => gaussianReal 0 1), Function.Injective (hA J).eigenvalues₀ := by
  have : NullSingletonClass (gaussianReal 0 1) := nullSingletonClass_gaussianReal one_ne_zero
  exact ae_simple_pencil A hA hw _

end SYK
