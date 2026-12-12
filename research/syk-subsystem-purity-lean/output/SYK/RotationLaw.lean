module

public import SYK.RotationQuartic
public import Mathlib.Probability.Distributions.Gaussian.Multivariate
public import Mathlib.Dynamics.Ergodic.MeasurePreserving
import Mathlib.Topology.Instances.Matrix

/-!
# Rotation preserves the actual independent Gaussian law

The coordinate action is explicitly measurable in a frame and in the
sample. Only the pointwise dependence of the real directions is needed
for measurability. No choice of a measurable spin lift is made.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK MeasureTheory ProbabilityTheory WithLp
open scoped Matrix Matrix.Norms.L2Operator Classical

namespace SYK

variable {n : ℕ}

/-- Euclidean coordinates corresponding exactly to the increasing quartets. -/
abbrev CouplingEuclidean (n : ℕ) := EuclideanSpace ℝ (Quartet n)

/-- Orthogonal implementation of the action on the coupling coordinates. -/
def couplingOrthogonal (R : V n ≃ₗᵢ[ℝ] V n) :
    CouplingEuclidean n ≃ₗᵢ[ℝ] CouplingEuclidean n where
  toFun J := toLp 2 (couplingRotation R (ofLp J))
  invFun J := toLp 2 (couplingRotation R⁻¹ (ofLp J))
  left_inv J := by
    change toLp 2 (couplingRotation R⁻¹ (couplingRotation R (ofLp J))) = J
    rw [← couplingRotation_mul, inv_mul_cancel, couplingRotation_one, toLp_ofLp]
  right_inv J := by
    change toLp 2 (couplingRotation R (couplingRotation R⁻¹ (ofLp J))) = J
    rw [← couplingRotation_mul, mul_inv_cancel, couplingRotation_one, toLp_ofLp]
  map_add' J K := by
    apply ofLp_injective 2
    funext a
    change couplingRotation R (ofLp J + ofLp K) a =
      couplingRotation R (ofLp J) a + couplingRotation R (ofLp K) a
    simp only [couplingRotation, Pi.add_apply, add_mul, Finset.sum_add_distrib]
  map_smul' r J := by
    apply ofLp_injective 2
    funext a
    change couplingRotation R (r • ofLp J) a = r * couplingRotation R (ofLp J) a
    simp only [couplingRotation, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, mul_assoc]
  norm_map' J := by
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    rw [EuclideanSpace.real_norm_sq_eq, EuclideanSpace.real_norm_sq_eq]
    simp only [sq]
    exact couplingRotation_dot R (ofLp J) (ofLp J)

theorem couplingOrthogonal_apply (R : V n ≃ₗᵢ[ℝ] V n) (J : CouplingEuclidean n) :
    ofLp (couplingOrthogonal R J) = couplingRotation R (ofLp J) := rfl

/-- Independent real standard Gaussians remain independent standard
Gaussians in the same increasing-quartet indexing convention. -/
theorem measurePreserving_couplingRotation (R : V n ≃ₗᵢ[ℝ] V n) :
    MeasurePreserving (couplingRotation R) (couplingLaw n) (couplingLaw n) := by
  let e := MeasurableEquiv.toLp 2 (Quartet n → ℝ)
  have h : MeasurePreserving e (couplingLaw n) (stdGaussian (CouplingEuclidean n)) :=
    ⟨e.measurable, map_pi_eq_stdGaussian⟩
  have hg : MeasurePreserving (couplingOrthogonal R)
      (stdGaussian (CouplingEuclidean n)) (stdGaussian (CouplingEuclidean n)) :=
    ⟨(couplingOrthogonal R).continuous.measurable, stdGaussian_map _⟩
  exact (MeasurePreserving.symm e h).comp (hg.comp h)

variable {G : Type*} [MeasurableSpace G]

theorem measurable_rotatedQuartet (R : G → V n ≃ₗᵢ[ℝ] V n)
    (hR : ∀ v, Measurable fun g => R g v) (b : Quartet n) :
    Measurable fun g => rotatedQuartet (R g) b := by
  have hm (i : Fin (2 * n)) : Measurable fun g => gamma (rotatedBasis (R g) i) := by
    simp only [rotatedBasis_apply]
    exact continuous_gamma.measurable.comp (hR _)
  exact (((hm _).mul (hm _)).mul (hm _)).mul (hm _)

theorem measurable_quarticEntry (R : G → V n ≃ₗᵢ[ℝ] V n)
    (hR : ∀ v, Measurable fun g => R g v) (a b : Quartet n) :
    Measurable fun g => quarticEntry (R g) a b := by
  have hmul : Continuous (fun M : SpinMat n => quartetProduct a * M) :=
    continuous_const.matrix_mul continuous_id
  have hc : Continuous fun M : SpinMat n =>
      (quartetProduct a * M).trace.re / (2 : ℝ)^n :=
    (Complex.continuous_re.comp hmul.matrix_trace).div_const _
  exact hc.measurable.comp (measurable_rotatedQuartet R hR b)

/-- The action used in the Fubini argument is jointly measurable, even
though the almost-sure exceptional set for the selection can depend on `g`. -/
theorem measurable_couplingRotation (R : G → V n ≃ₗᵢ[ℝ] V n)
    (hR : ∀ v, Measurable fun g => R g v) :
    Measurable (fun p : (Quartet n → ℝ) × G => couplingRotation (R p.2) p.1) := by
  refine Measurable.of_eval fun a => ?_
  unfold couplingRotation
  refine Finset.measurable_sum _ fun b _ => ?_
  have hm : Measurable (fun p : (Quartet n → ℝ) × G => p.1 b) := measurable_fst.eval
  exact hm.mul ((measurable_quarticEntry R hR a b).comp measurable_snd)

end SYK
