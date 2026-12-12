module

public import SYK.MomentCommutator
public import SYK.MomentMeasurement
public import SYK.Phase
public import SYK.MomentGain
public import SYK.Purity

/-!
# The two test classes in the measurement estimate

The Riesz representative lives in the real Hilbert space of row coefficients.
The phased even-word observable has the real expectation used by the purity
calculation. Odd words are replaced by zero, implementing parity averaging.
-/

@[expose] public section

noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder InnerProductSpace

namespace SYK.Quadratic

variable {m n : ℕ}

/-- Riesz representative of all normalized quadratic means at once. -/
def meanVector (ρ : SpinMat n) : Coeff n :=
  (InnerProductSpace.toDual ℝ (Coeff n)).symm
    (((Measurement.mean ρ).comp (quadratic n)).toContinuousLinearMap)

lemma inner_meanVector (ρ : SpinMat n) (B : Coeff n) :
    ⟪B, meanVector ρ⟫_ℝ = Measurement.mean ρ (quadratic n B) := by
  rw [real_inner_comm, meanVector, InnerProductSpace.toDual_symm_apply] <;> rfl

lemma meanVector_sq_le (hn : 0 < n) (ρ : SpinMat n) (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    ‖meanVector ρ‖^2 ≤ 1/2 := by
  let x := meanVector ρ
  have hx : ‖x‖ ^ 2 ≤ (√2)⁻¹ * ‖x‖ := by
    calc
      _ = ⟪x, meanVector ρ⟫_ℝ := (real_inner_self_eq_norm_sq x).symm
      _ = Measurement.mean ρ (quadratic n x) := inner_meanVector _ _
      _ ≤ ‖quadratic n x‖ := (le_abs_self _).trans
        (Measurement.abs_mean_le_norm hρ htr (quadratic_hermitian _))
      _ ≤ _ := norm_quadratic_le hn x
  have h : ‖x‖ ≤ (√2)⁻¹ := by
    rcases (norm_nonneg x).eq_or_lt with hz | hpos
    · rw [← hz]
      positivity
    rw [sq] at hx
    exact le_of_mul_le_mul_right hx hpos
  refine (pow_le_pow_left₀ (norm_nonneg x) h 2).trans_eq ?_
  rw [inv_pow, sq_sqrt (by norm_num : (0:ℝ) ≤ 2), one_div]

/-- The local parity-averaged Clifford observable supported on `s`. -/
def observable (v : Fin (2*m) → V n) (s : Finset (Fin (2*m))) : SpinMat n :=
  if Even s.card then
    (Complex.I ^ (s.card/2)) • ((s.sort (· ≤ ·)).map (gamma ∘ v)).prod
  else 0

lemma mean_observable (ρ : SpinMat n) (v : Fin (2*m) → V n) (s : Finset (Fin (2*m))) :
    Measurement.mean ρ (observable v s) = frameCoeff ρ (gamma ∘ v) s := by
  unfold frameCoeff observable
  split_ifs
  · rw [Measurement.mean_apply, Matrix.mul_smul, trace_smul, smul_eq_mul]
  · rw [map_zero]

lemma observable_hermitian {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) : (observable v s).IsHermitian := by
  obtain ⟨hβ,_,ha⟩ := gamma_orthonormal hv
  unfold observable
  split_ifs
  · rw [Matrix.IsHermitian, conjTranspose_smul, word_conjTranspose_phase (gamma ∘ v)
        hβ ha _ (s.sort_nodup _), Finset.length_sort, smul_smul,
        Complex.star_def, map_pow, Complex.conj_I, ← mul_pow, neg_mul_neg, mul_one]
  · exact Matrix.isHermitian_zero

lemma observable_norm_le {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) : ‖observable v s‖ ≤ 1 := by
  unfold observable
  split_ifs
  · rw [norm_smul, norm_pow, Complex.norm_I, one_pow, one_mul]
    exact (norm_comm_word_le v hv.1 (B := 0) (by simp) _).1
  · simp

lemma norm_comm_observable_le (hn : 0 < n) {v : Fin (2*m) → V n} (hv : Orthonormal ℝ v)
    (s : Finset (Fin (2*m))) {B : Coeff n} (hB : ‖B‖ ≤ 1) :
    ‖comm (quadratic n B) (observable v s)‖ ≤
      8 * (m:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ)) := by
  unfold observable
  split_ifs
  · rw [comm_smul_right, norm_smul, norm_pow, Complex.norm_I, one_pow, one_mul]
    refine (norm_comm_word_le v hv.1 hB _).2.trans ?_
    rw [Finset.length_sort]
    have hcard : (s.card:ℝ) ≤ 2*(m:ℝ) := by
      exact_mod_cast (Finset.card_le_univ s).trans_eq (Fintype.card_fin _)
    have h₁ := mul_le_mul_of_nonneg_right hcard (scale_nonneg n)
    have h₂ := mul_le_mul_of_nonneg_left (scale_le_rpow hn) (Nat.cast_nonneg (α := ℝ) m)
    linarith only [h₁,h₂]
  · rw [comm, Matrix.mul_zero, Matrix.zero_mul, sub_zero, norm_zero]
    positivity

end SYK.Quadratic

end

/-!
## A good-state reduction on the actual spinor space

The two child states are trace-one positive matrices in the same Hilbert
space. Neither the parent nor its children need be pure or have fixed parity.
The disturbance estimate is simultaneous in the choice of frame.
-/


noncomputable section

open Matrix Real ResearchAtlas.Foundation.SYK
open scoped Matrix Matrix.Norms.L2Operator ComplexOrder InnerProductSpace
open scoped TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Quadratic

/-- The variance cutoff (2) of angular.md, in Frobenius coordinates. -/
def Good (n : ℕ) (ρ : Density n) : Prop :=
  ∀ B : Coeff n, ‖B‖ ≤ 1 →
    Measurement.variance ρ.val (quadratic n B) ≤ (2*(n:ℝ))^(-(1/8:ℝ))

/-- State energy used only as a bounded potential for the splitting argument. -/
def potential (n : ℕ) (ρ : Density n) : ℝ := ‖meanVector ρ.val‖^2

variable {m n : ℕ}

def axes (h : m ≤ n) (R : Frame n) (i : Fin (2*m)) : V n :=
  R (axis n (i.castLE (Nat.mul_le_mul_left 2 h)))

lemma axes_orthonormal (h : m ≤ n) (R : Frame n) : Orthonormal ℝ (axes h R) := by
  have h₀ : Orthonormal ℝ (fun i : Fin (2*m) ↦
      axis n (i.castLE (Nat.mul_le_mul_left 2 h))) :=
    EuclideanSpace.orthonormal_single.comp
      (fun i : Fin (2*m) ↦ i.castLE (Nat.mul_le_mul_left 2 h))
      (fun _ _ he ↦ Fin.castLE_inj.mp he)
  exact h₀.comp_linearIsometryEquiv R

def tested (h : m ≤ n) (ρ : Density n) (R : Frame n) (s : Finset (Fin (2*m))) : ℝ :=
  Measurement.mean ρ.val (observable (axes h R) s)

lemma tested_eq (h : m ≤ n) (ρ : Density n) (R : Frame n) (s : Finset (Fin (2*m))) :
    tested h ρ R s = frameCoeff ρ.val (rotatedPrefix h R) s :=
  mean_observable _ (axes h R) s

lemma tested_bound (h : m ≤ n) (ρ : Density n) (R : Frame n) (s : Finset (Fin (2*m))) :
    |tested h ρ R s| ≤ 1 :=
  (Measurement.abs_mean_le_norm ρ.property.1 ρ.property.2
    (observable_hermitian (axes_orthonormal h R) s)).trans
      (observable_norm_le (axes_orthonormal h R) s)

lemma purity_eq_sum_tested (h : m ≤ n) (ρ : Density n) (R : Frame n) :
    samplePurity m n ρ R = ∑ s, tested h ρ R s ^ 2 := by
  simp only [samplePurity_of_le h, rotatedPurity, tested_eq]

/-- Both posteriors use the same failed variance test `B`. Consequently a
single split controls every coordinate and every rotation. -/
theorem step_of_not_good (h : m ≤ n) (hn : 0 < n) (ρ : Density n) (hx : ¬ Good n ρ) :
    MeasurementStep ρ (fun x : Density n ↦ meanVector x.val) (tested h)
      ((2*(n:ℝ))^(-(1/8:ℝ))) (12 * (2*(n:ℝ))^(-(1/2:ℝ)))
      (12 * (m:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ))) := by
  simp only [Good, not_forall, not_le] at hx
  obtain ⟨B,hB,hV⟩ := hx
  let Q := quadratic n B
  have hQ : Q.IsHermitian := quadratic_hermitian B
  have hQn : ‖Q‖^2 ≤ 1/2 := norm_quadratic_sq_le hn hB
  have hp := Measurement.weight_mem ρ.property.1 ρ.property.2 hQ hQn
  let y : Density n := ⟨Measurement.post ρ.val Q,
    Measurement.post_density ρ.property.1 ρ.property.2 hQ hQn⟩
  let z : Density n := ⟨Measurement.post ρ.val (-Q),
    Measurement.post_density ρ.property.1 ρ.property.2 hQ.neg (by simpa using hQn)⟩
  refine ⟨y,z,B,Measurement.weight ρ.val Q, Measurement.variance ρ.val Q,
    hB, hp.1, hp.2, ?_, hV.le, ?_, ?_, ?_, ?_⟩
  · simp only [inner_meanVector, Measurement.weight, Q]
  · rw [inner_meanVector, inner_meanVector]
    exact Measurement.plus_shift ρ.property.1 ρ.property.2 hQ hQn
  · rw [inner_meanVector, inner_meanVector]
    exact Measurement.minus_shift ρ.property.1 ρ.property.2 hQ hQn
  · intro u hu
    rw [inner_meanVector, inner_meanVector, inner_meanVector]
    refine (Measurement.mean_disturbance ρ.property.1 ρ.property.2 hQ hQn
      (quadratic_hermitian u)).trans ?_
    have hh : ‖Q * quadratic n u - quadratic n u * Q‖ ≤
        8 * (2*(n:ℝ))^(-(1/2:ℝ)) := norm_comm_quadratic_le hn hB hu
    linarith only [hh]
  · intro R s
    refine (Measurement.mean_disturbance ρ.property.1 ρ.property.2 hQ hQn
      (observable_hermitian (axes_orthonormal h R) s)).trans ?_
    have hh : ‖Q * observable (axes h R) s - observable (axes h R) s * Q‖ ≤
        8 * (m:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ)) :=
      norm_comm_observable_le hn (axes_orthonormal h R) s hB
    linarith only [hh]

/-- Fixed-size error coefficient. The empty support is counted as well. -/
def stepConstant (m : ℕ) : ℝ :=
  2 * (Fintype.card (Finset (Fin (2*m))) : ℝ) * (12 * (m:ℝ))

theorem purity_split (h : m ≤ n) (hn : 0 < n)
    (hsize : 48 ≤ (2*(n:ℝ))^(1/4:ℝ)) :
    PuritySplit (samplePurity m n) (Good n) (potential n) ((2:ℝ)^m) (1/2)
      (varianceGain (2*(n:ℝ))) (stepConstant m * (2*(n:ℝ))^(-(1/2:ℝ))) := by
  have hN : 0 < 2*(n:ℝ) := by positivity
  have heq : ((2*(n:ℝ))^(-(1/8:ℝ)))^2 =
      (2*(n:ℝ))^(1/4:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ)) := by
    rw [← rpow_mul_natCast hN.le, ← rpow_add hN]
    norm_num
  have hsmall : 2*(12 * (2*(n:ℝ))^(-(1/2:ℝ))) ≤
      ((2*(n:ℝ))^(-(1/8:ℝ)))^2 / 2 := by
    rw [heq]
    linarith only [mul_le_mul_of_nonneg_right hsize (rpow_nonneg hN.le (-(1/2:ℝ)))]
  have hh := puritySplit_of_measurement (samplePurity m n) (Good n)
    (fun x : Density n ↦ meanVector x.val) (tested h)
    (purity_eq_sum_tested h) (fun x R ↦ (samplePurity_mem_Icc m n x R).2)
    (tested_bound h) (fun x ↦ meanVector_sq_le hn x.val x.property.1 x.property.2)
    (rpow_nonneg hN.le (-(1/8:ℝ))) (by positivity : 0 ≤ 12 * (m:ℝ) * (2*(n:ℝ))^(-(1/2:ℝ)))
    hsmall (step_of_not_good h hn)
  rw [show potential n = (fun x : Density n => ‖meanVector x.val‖ ^ 2) from rfl]
  simpa only [varianceGain, stepConstant, mul_assoc] using hh

end SYK.Quadratic

end

/-!
## One remaining input for the uniform upper tail

The input is the scalar tilted concentration statement (9) only for the
low-variance states. The reduction to these states is proved in this chain.
-/


noncomputable section

open Filter MeasureTheory Real
open scoped Topology TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK.Quadratic

/-- Uniform concentration under the tilt restricted to states satisfying (2). -/
def GoodTilt (m : ℕ) : Prop :=
  UniformTiltedPurityCutoff (G := fun n ↦ {ρ // Good n ρ}) frameLaw
    (fun n ρ ↦ samplePurity m n ρ.1) (fun n ↦ 2*(n:ℝ)) m atTop

theorem uniform_purity_tail_of_good_tilt (m : ℕ) (hm : 0 < m) (htilt : GoodTilt m) :
    UniformPurityTail frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ)) m atTop := by
  have hN : Tendsto (fun n : ℕ ↦ 2 * (n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  refine purity_tail_of_variance_split frameLaw (samplePurity m) Good potential m hm
    (K := stepConstant m) hN ?_ ?_ htilt
  · exact Eventually.of_forall fun n ρ ↦
      ⟨(continuous_samplePurity m n ρ).measurable, samplePurity_mem_Icc m n ρ⟩
  · have hsize := ((tendsto_rpow_atTop (by norm_num : (0:ℝ) < 1/4)).comp hN).eventually_ge_atTop 48
    filter_upwards [eventually_ge_atTop m,hsize] with n hmn hn
    exact purity_split hmn (hm.trans_le hmn) hn

/-- At each size the supremum runs over the actual density matrices. This
sandwich excludes zero probabilities eventually whenever the witness lower
bound has been supplied. -/
theorem angular_probability_bounds (m : ℕ) (hm : 0 < m) (htilt : GoodTilt m)
    {r : ℝ} (hr : 1 < r) (hr' : r < (2:ℝ)^m)
    (hlow : PurityWitnessLower frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ))
      m atTop (r ^ (1/(m:ℝ)))) :
    ∀ δ : ℝ, 0 < δ → ∀ᶠ n : ℕ in atTop,
      supPurityProbability (frameLaw n) (samplePurity m n) r ∈
        Set.Icc (exp (2*(n:ℝ) * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) - δ)))
          (exp (2*(n:ℝ) * ((m:ℝ)/2 * log (2 - r ^ (1/(m:ℝ))) + δ))) :=
  supPurityProbability_bounds_rpow frameLaw (samplePurity m) (fun n ↦ 2*(n:ℝ)) m hm
    (tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num))
    (uniform_purity_tail_of_good_tilt m hm htilt) hr hr' hlow

end SYK.Quadratic

end

/-! # Equivalence of the variance predicate with the upper-triangle convention -/


noncomputable section

namespace SYK.Quadratic

theorem good_iff_upper {n : ℕ} (ρ : Density n) :
    Good n ρ ↔ ∀ U : Upper n, upperSq n U ≤ 1 →
      Measurement.variance ρ.val (upperQuadratic n U) ≤ (2*(n:ℝ))^(-(1/8:ℝ)) := by
  constructor
  · intro h U hU
    have hnorm : ‖liftUpper n U‖ ≤ 1 := by
      rw [← sq_le_sq₀ (norm_nonneg _) zero_le_one, one_pow, liftUpper_isometric]
      exact hU
    rw [← quadratic_liftUpper U]
    exact h _ hnorm
  · intro h B hB
    rw [quadratic_eq_upper]
    exact h _ ((project_contracts B).trans
      ((pow_le_pow_left₀ (norm_nonneg B) hB 2).trans_eq (one_pow _)))

end SYK.Quadratic
