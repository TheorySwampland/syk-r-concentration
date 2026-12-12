module

public import SYK.Purity
public import SYK.RotationLaw
public import SYK.SimpleCovariance
public import SYK.SimpleBand
public import SYK.BandLimit
public import SYK.SelectionRate

/-!
# From a random frame to the actual disorder sample

For each full orthogonal frame R we correct orientation on an unused column
and act on the disorder by the inverse fourth exterior power. The induced
unitary acts from the new sample to the original one. The proof uses one
representative of the simple eigenspace of the original sample for every R.
No choice of this representative as a measurable function of the disorder is
made or required.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Matrix Set Filter
open scoped Matrix TauCeti.LinearIsometryEquivOperatorNorm SYK.Haar Topology

namespace SYK

abbrev Level (n : ℕ) := Fin (Fintype.card (EvenSpin n))
abbrev Disorder (n : ℕ) := Quartet n → ℝ

variable {m n : ℕ}

/-- Each fixed rotation may have its own null exceptional set. -/
def RotationInvariant (S : Disorder n → Finset (Level n)) : Prop :=
  ∀ R : Frame n, LinearMap.det R.toLinearMap = 1 →
    ∀ᵐ J ∂couplingLaw n, S (couplingRotation R J) = S J

def turn (h : m < n) (R : Frame n) : Disorder n → Disorder n :=
  couplingRotation (oriented (spare h) R)⁻¹

theorem measurable_turn (h : m < n) :
    Measurable (fun p : Disorder n × Frame n => turn h p.2 p.1) := by
  apply measurable_couplingRotation (fun R => (oriented (spare h) R)⁻¹)
  intro v
  exact (haar_measurable_apply v).comp (measurable_oriented (spare h)).inv

theorem measurePreserving_turn (h : m < n) (R : Frame n) :
    MeasurePreserving (turn h R) (couplingLaw n) (couplingLaw n) :=
  measurePreserving_couplingRotation _

theorem RotationInvariant.turn {S : Disorder n → Finset (Level n)}
    (hs : RotationInvariant S) (h : m < n) (R : Frame n) :
    ∀ᵐ J ∂couplingLaw n, S (SYK.turn h R J) = S J := by
  apply hs (oriented (spare h) R)⁻¹
  let Q := oriented (spare h) R
  calc
    _ = (LinearMap.det Q.toLinearMap)⁻¹ := LinearEquiv.det_coe_symm Q.toLinearEquiv
    _ = 1 := by rw [det_oriented (spare_ne_zero h), inv_one]

/-- The lift carries the *whole* eigenspace back to the original sample. -/
theorem orderedStates_turn (h : m < n) (R : Frame n) {U : Matrix (Spin n) (Spin n) ℂ}
    (hU : IsPinLift (oriented (spare h) R) U) (J : Disorder n) (i : Level n) :
    (fun φ => U *ᵥ φ) '' orderedStates n i (turn h R J) = orderedStates n i J := by
  apply orderedStates_image_of_intertwine hU.unitary
    (hU.commute_parity (det_oriented (spare_ne_zero h) R))
  have he := hU.hamiltonian_conjugate (turn h R J)
  have hinv : couplingRotation (oriented (spare h) R) (turn h R J) = J := by
    rw [turn, ← couplingRotation_mul, mul_inv_cancel, couplingRotation_one]
  rw [hinv] at he
  have hv : Uᴴ * U = 1 := Unitary.star_mul_self_of_mem hU.unitary
  rw [he, Matrix.mul_assoc (U * _) Uᴴ U, hv, Matrix.mul_one]

/-- Pointwise orbit identification after fixing a sample of simple spectrum. -/
theorem ordered_frameCoeff_turn (h : m < n) {J : Disorder n}
    (hj : Function.Injective (evenHamiltonian_hermitian J).eigenvalues₀)
    {i : Level n} {ψ : Spin n → ℂ} (hψ : ψ ∈ orderedStates n i J)
    (R : Frame n) {φ : Spin n → ℂ} (hφ : φ ∈ orderedStates n i (turn h R J))
    (s : Finset (Fin (2 * m))) :
    frameCoeff (vecMulVec φ (star φ)) (prefixMajorana h.le) s =
      frameCoeff (vecMulVec ψ (star ψ)) (rotatedPrefix h.le R) s := by
  obtain ⟨U, hU⟩ := exists_pin_lift (oriented (spare h) R)
  have hmem : U *ᵥ φ ∈ orderedStates n i J := by
    rw [← orderedStates_turn h R hU J i]
    exact ⟨φ, hφ, rfl⟩
  obtain ⟨c, hc, hcφ⟩ := orderedStates_phase_same hj i hψ hmem
  have hproj : vecMulVec ψ (star ψ) = vecMulVec (U *ᵥ φ) (star (U *ᵥ φ)) := by
    rw [hcφ, vecMulVec_smul_phase hc]
  have hv : Uᴴ * U = 1 := Unitary.star_mul_self_of_mem hU.unitary
  have hback : Uᴴ *ᵥ (U *ᵥ φ) = φ := by rw [mulVec_mulVec, hv, one_mulVec]
  have he : Uᴴ * vecMulVec ψ (star ψ) * U = vecMulVec φ (star φ) := by
    rw [hproj, mul_vecMulVec, vecMulVec_mul, hback]
    have ht := congrArg star hback
    rw [star_mulVec, conjTranspose_conjTranspose] at ht
    rw [ht]
  rw [← rotatedPrefix_oriented h R, hU.frameCoeff_rotatedPrefix, he]

theorem ordered_purity_turn (h : m < n) {J : Disorder n}
    (hj : Function.Injective (evenHamiltonian_hermitian J).eigenvalues₀)
    {i : Level n} {ψ : Spin n → ℂ} (hψ : ψ ∈ orderedStates n i J)
    (R : Frame n) {φ : Spin n → ℂ} (hφ : φ ∈ orderedStates n i (turn h R J)) :
    localPurity m n h.le φ = samplePurity m n (vectorDensity ψ hψ.1) R := by
  rw [localPurity_eq_sum_frameCoeff_sq h.le φ hφ.2.1, samplePurity_of_le h.le]
  exact Finset.sum_congr rfl fun s _ => congrArg (fun a : ℝ => a ^ 2)
    (ordered_frameCoeff_turn h hj hψ R hφ s)

/-- A fixed sample may be chosen first, then all representatives, then the
independent rotation. The samplewise choices are not integrated. -/
theorem fullPurityBad_le_frame (j : ℕ) (h : m < spinCount j)
    {r b : ℝ} (hb : 0 ≤ b)
    (htail : ∀ ρ : Density (spinCount j),
      (frameLaw (spinCount j)).real {R | r < samplePurity m (spinCount j) ρ R} ≤ b) :
    (couplingLaw (spinCount j)).real (fullPurityBad m (spinCount j) r) ≤
      (2 : ℝ) ^ (spinCount j - 1) * b := by
  rw [fullPurityBad_eq_iUnion_ordered h]
  have hc : (Fintype.card (Fin (Fintype.card (EvenSpin (spinCount j)))) : ℝ) = (2 : ℝ) ^ (spinCount j - 1) := by
    rw [Fintype.card_fin, card_evenSpin (spinCount_pos j), Nat.cast_pow, Nat.cast_ofNat]
  rw [← hc]
  refine invariant_spectrum_bound (couplingLaw (spinCount j)) (frameLaw (spinCount j))
    (turn h) (measurable_turn h) (measurePreserving_turn h)
    (fun i => {J | ∃ φ ∈ orderedStates (spinCount j) i J,
      r < localPurity m (spinCount j) h.le φ})
    (fun i => measurableSet_exists_ordered_gt i (continuous_localPurity h.le) r) hb ?_
  filter_upwards [ae_simple_spinCount j] with J hj
  intro i
  obtain ⟨ψ, hψ⟩ := orderedStates_nonempty _ i J
  refine (measureReal_mono ?_ (measure_ne_top _ _)).trans (htail (vectorDensity ψ hψ.1))
  rintro R ⟨φ, hφ, hr⟩
  exact hr.trans_eq (ordered_purity_turn h hj hψ R hφ)

end SYK
