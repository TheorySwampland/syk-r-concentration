module

public import SYK.MomentGain
public import SYK.MomentObservable
public import SYK.Purity

/-!
# A good-state reduction on the actual spinor space

The two child states are trace-one positive matrices in the same Hilbert
space. Neither the parent nor its children need be pure or have fixed parity.
The disturbance estimate is simultaneous in the choice of frame.
-/

@[expose] public section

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
  simp only [Good, not_forall, Classical.not_imp, not_le] at hx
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
  simpa only [potential, varianceGain, stepConstant, mul_assoc] using hh

end SYK.Quadratic
