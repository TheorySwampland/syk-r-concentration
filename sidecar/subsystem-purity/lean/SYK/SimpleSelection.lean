module

public import SYK.SimpleCovariance
public import SYK.SimpleBand

/-!
# Coordinatewise measurable selections from the ordered spectrum

These lemmas deliberately separate choice of indices from any samplewise
cardinality bound. Ties are retained. The event that a selection includes
an index is Borel without choosing an eigenvector.
-/

@[expose] public section

noncomputable section

open ResearchAtlas.Foundation.SYK ResearchAtlas.Atlas0063SykStrongSubsystemEth
open MeasureTheory Matrix Set
open scoped Classical Matrix

namespace SYK

variable {n : ℕ} {G : Type*}

/-- The full ordered energy list in descending order. -/
def energyList (n : ℕ) (J : Quartet n → ℝ) : Fin (Fintype.card (EvenSpin n)) → ℝ :=
  fun i => orderedEnergy n i J

theorem continuous_energyList (n : ℕ) : Continuous (energyList n) :=
  continuous_pi fun i => continuous_orderedEnergy n i

/-- Apply any deterministic rule to the energy list. -/
def spectralSelection (n : ℕ)
    (S : (Fin (Fintype.card (EvenSpin n)) → ℝ) → Finset (Fin (Fintype.card (EvenSpin n))))
    (J : Quartet n → ℝ) : Finset (Fin (Fintype.card (EvenSpin n))) := S (energyList n J)

theorem measurable_spectralSelection
    (S : (Fin (Fintype.card (EvenSpin n)) → ℝ) → Finset (Fin (Fintype.card (EvenSpin n))))
    (hS : ∀ i, MeasurableSet {e | i ∈ S e}) :
    ∀ i, MeasurableSet {J | i ∈ spectralSelection n S J} :=
  fun i => (continuous_energyList n).measurable (hS i)

/-- Conditioning on a separate symmetry at each sample is allowed for this
identity. The exceptional event may depend on the fixed transformation. -/
theorem invariant_spectralSelection (T : G → (Quartet n → ℝ) → (Quartet n → ℝ))
    (hT : ∀ g, ∀ᵐ J ∂couplingLaw n, ∃ U : Matrix (Spin n) (Spin n) ℂ,
      U ∈ Matrix.unitaryGroup (Spin n) ℂ ∧ U * parity n = parity n * U ∧
      U * hamiltonian n J = hamiltonian n (T g J) * U)
    (S : (Fin (Fintype.card (EvenSpin n)) → ℝ) → Finset (Fin (Fintype.card (EvenSpin n)))) :
    ∀ g, ∀ᵐ J ∂couplingLaw n, spectralSelection n S (T g J) = spectralSelection n S J := by
  intro g
  filter_upwards [hT g] with J hJ
  obtain ⟨U,hU,hP,hH⟩ := hJ
  exact congrArg S (funext (fun i => (orderedEnergy_eq_of_intertwine hU hP hH i).symm))

/-- An arbitrary Borel energy window. It may contain exponentially many indices. -/
def energyWindow (n : ℕ) (W : Set ℝ) : (Quartet n → ℝ) → Finset (Fin (Fintype.card (EvenSpin n))) :=
  spectralSelection n (fun e => Finset.univ.filter (fun i => e i ∈ W))

@[simp] theorem mem_energyWindow (W : Set ℝ) (J : Quartet n → ℝ)
    (i : Fin (Fintype.card (EvenSpin n))) :
    i ∈ energyWindow n W J ↔ orderedEnergy n i J ∈ W := by
  change i ∈ (Finset.univ.filter fun k => orderedEnergy n k J ∈ W) ↔ orderedEnergy n i J ∈ W
  exact (Finset.mem_filter (s := Finset.univ) (a := i)
    (p := fun k => orderedEnergy n k J ∈ W)).trans (and_iff_right (Finset.mem_univ i))

theorem measurable_energyWindow (n : ℕ) {W : Set ℝ} (hW : MeasurableSet W) :
    ∀ i, MeasurableSet {J | i ∈ energyWindow n W J} := by
  intro i
  simp only [mem_energyWindow]
  exact (measurable_orderedEnergy n i) hW

theorem invariant_energyWindow (T : G → (Quartet n → ℝ) → (Quartet n → ℝ))
    (hT : ∀ g, ∀ᵐ J ∂couplingLaw n, ∃ U : Matrix (Spin n) (Spin n) ℂ,
      U ∈ Matrix.unitaryGroup (Spin n) ℂ ∧ U * parity n = parity n * U ∧
      U * hamiltonian n J = hamiltonian n (T g J) * U)
    (W : Set ℝ) :
    ∀ g, ∀ᵐ J ∂couplingLaw n, energyWindow n W (T g J) = energyWindow n W J :=
  invariant_spectralSelection T hT _

/-- Specializing to the actual central band gives equality of sets of states.
The Atlas value 2 on the empty set is handled separately by `worstDefect`. -/
theorem bandStates_eq_iUnion_window (n : ℕ) (J : Quartet n → ℝ) :
    bandStates n J = ⋃ i ∈ energyWindow n (Icc (-1) 1) J, orderedStates n i J := by
  ext ψ
  simp only [mem_bandStates_iff_ordered, mem_iUnion, mem_energyWindow, exists_prop]

end SYK
