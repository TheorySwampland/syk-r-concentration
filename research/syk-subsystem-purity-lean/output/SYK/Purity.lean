module

public import SYK.Haar
public import SYK.ParsevalFrame
public import SYK.Band

/-!
# The normalized purity of a Haar-rotated subsystem

A state is an arbitrary positive semidefinite complex matrix of trace one.
Its frame coefficients include the empty word and vanish at odd degree.
Their squared sum equals the normalized purity of the parity-averaged density
matrix restricted to the first modes. Orthonormal frames are represented by
the first columns of a Haar element of O(2n).
-/

@[expose] public section

noncomputable section

open MeasureTheory Matrix ResearchAtlas.Foundation.SYK
open scoped InnerProductSpace Matrix ComplexOrder TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar

namespace SYK

/-- Neither a purity nor a parity condition is placed on the input. -/
abbrev Density (n : ℕ) :=
  {ρ : Matrix (Spin n) (Spin n) ℂ // ρ.PosSemidef ∧ ρ.trace = 1}

abbrev Frame (n : ℕ) := V n ≃ₗᵢ[ℝ] V n

abbrev frameLaw (n : ℕ) : Measure (Frame n) := orthogonalHaar (V n)

variable {m n : ℕ}

/-- The pure state associated with a unit vector in the Atlas coordinates. -/
def vectorDensity (ψ : Spin n → ℂ) (hψ : ∑ w, Complex.normSq (ψ w) = 1) : Density n :=
  ⟨vecMulVec ψ (star ψ), posSemidef_vecMulVec_self_star ψ, by
    rw [← trace_reduceSpin (le_refl n), ← marginal_eq_reduceSpin,
        trace_marginal, hψ, Complex.ofReal_one]⟩

/-- The random-frame observable, a finite sum of continuous functions. -/
def rotatedPurity (h : m ≤ n) (ρ : Matrix (Spin n) (Spin n) ℂ) (R : Frame n) : ℝ :=
  ∑ s : Finset (Fin (2*m)), frameCoeff ρ (rotatedPrefix h R) s ^ 2

/-- Only dimensions below the subsystem size need the default value. -/
def samplePurity (m n : ℕ) (ρ : Density n) (R : Frame n) : ℝ :=
  if h : m ≤ n then rotatedPurity h ρ.val R else 1

theorem samplePurity_of_le (h : m ≤ n) (ρ : Density n) :
    samplePurity m n ρ = rotatedPurity h ρ.val := by
  funext R
  rw [samplePurity, dite_eq_left h]

theorem continuous_rotatedPrefix (h : m ≤ n) (i : Fin (2 * m)) :
    Continuous fun R : Frame n => rotatedPrefix h R i :=
  continuous_gamma.comp (LinearIsometryEquiv.continuous_operatorNorm_iff_apply.mp
    continuous_id (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h)) 1))

theorem continuous_rotatedPurity (h : m ≤ n) (ρ : Matrix (Spin n) (Spin n) ℂ) :
    Continuous (rotatedPurity h ρ) := by
  unfold rotatedPurity
  refine continuous_finsetSum _ fun s _ => ?_
  exact (continuous_frameCoeff (A := fun _ : Frame n => ρ) (β := rotatedPrefix h)
    continuous_const (continuous_rotatedPrefix h) s).pow 2

theorem continuous_samplePurity (m n : ℕ) (ρ : Density n) :
    Continuous (samplePurity m n ρ) := by
  by_cases h : m ≤ n
  · rw [samplePurity_of_le h]
    exact continuous_rotatedPurity h _
  · unfold samplePurity
    simp only [dite_eq_right h]
    exact continuous_const

/-- The same reduced matrix for any choice of spin implementer. -/
theorem rotatedPurity_eq_trace (h : m ≤ n) (ρ : Density n) (R : Frame n) :
    rotatedPurity h ρ.val R =
      (2 : ℝ)^m * (frameReduction ρ.val (rotatedPrefix h R) *
        frameReduction ρ.val (rotatedPrefix h R)).trace.re := by
  obtain ⟨U, hU⟩ := exists_pin_lift R
  rw [hU.frameReduction_eq_averagedReduction h _ ρ.property.1]
  unfold rotatedPurity
  simp_rw [hU.frameCoeff_rotatedPrefix h ρ.val]
  exact (mixedLocalPurity_eq_sum_frameCoeff_sq h _
    (ρ.property.1.conjTranspose_mul_mul_same U)).symm

theorem samplePurity_mem_Icc (m n : ℕ) (ρ : Density n) (R : Frame n) :
    samplePurity m n ρ R ∈ Set.Icc 1 ((2 : ℝ)^m) := by
  by_cases h : m ≤ n
  · obtain ⟨U, hU⟩ := exists_pin_lift R
    rw [samplePurity_of_le h, rotatedPurity_eq_trace,
      hU.frameReduction_eq_averagedReduction h _ ρ.property.1]
    refine normalizedPurity_mem_Icc
      (posSemidef_averagedReduction h (ρ.property.1.conjTranspose_mul_mul_same U)) ?_
    have hu : U * Uᴴ = 1 := Unitary.mul_star_self_of_mem hU.unitary
    rw [trace_averagedReduction, trace_mul_cycle, hu, one_mul, ρ.property.2]
  · rw [samplePurity, dite_eq_right h]
    exact ⟨le_rfl, one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2)⟩

theorem measurableSet_purity_event (m n : ℕ) (ρ : Density n) (r : ℝ) :
    MeasurableSet {R | r < samplePurity m n ρ R} :=
  measurableSet_lt measurable_const (continuous_samplePurity m n ρ).measurable

/-- An unused real basis vector is available for every proper subsystem. -/
def spare (h : m < n) : V n :=
  EuclideanSpace.single (⟨2*m, by omega⟩ : Fin (2*n)) 1

lemma spare_ne_zero (h : m < n) : spare h ≠ 0 := by
  have hu : ‖spare h‖ = 1 := by simp [spare]
  exact norm_ne_zero_iff.mp (hu.trans_ne one_ne_zero)

lemma rotatedPrefix_oriented (h : m < n) (R : Frame n) :
    rotatedPrefix h.le (oriented (spare h) R) = rotatedPrefix h.le R := by
  funext i
  let a : Fin (2*n) := ⟨2*m, by omega⟩
  have hne : a ≠ i.castLE (Nat.mul_le_mul_left 2 h.le) := by
    intro hi
    have hj : 2*m = i.val := congrArg Fin.val hi
    omega
  have hi : inner ℝ (spare h)
      (EuclideanSpace.single (i.castLE (Nat.mul_le_mul_left 2 h.le)) 1 : V n) = 0 := by
    change inner ℝ (EuclideanSpace.single a 1 : V n) _ = 0
    simp [EuclideanSpace.inner_single_left, hne]
  rw [rotatedPrefix, rotatedPrefix, oriented_apply_of_inner_eq_zero _ _ hi]

/-- Changing the orientation never changes any observable on the prescribed
first modes. In particular the corrected law has the same observable tails. -/
lemma rotatedPurity_oriented (h : m < n) (ρ : Matrix (Spin n) (Spin n) ℂ) (R : Frame n) :
    rotatedPurity h.le ρ (oriented (spare h) R) = rotatedPurity h.le ρ R := by
  unfold rotatedPurity
  rw [rotatedPrefix_oriented h]

end SYK
