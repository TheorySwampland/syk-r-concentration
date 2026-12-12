module

public import SYK.SimpleSelection
public import SYK.SpectrumAudit

/-! # Statement and transitive axiom inspection -/

set_option pp.proofs true
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true
#check @SYK.evenHamiltonian_hermitian
#print axioms SYK.evenHamiltonian_hermitian
#check @SYK.evenQuartet
#print axioms SYK.evenQuartet
#check @SYK.evenHamiltonian_eq_pencil
#print axioms SYK.evenHamiltonian_eq_pencil
#check @SYK.continuous_evenHamiltonian
#print axioms SYK.continuous_evenHamiltonian
#check @SYK.evenQuartet_separates
#print axioms SYK.evenQuartet_separates
#check @SYK.ae_simple_evenHamiltonian
#print axioms SYK.ae_simple_evenHamiltonian
#check @SYK.ae_simple_spinCount
#print axioms SYK.ae_simple_spinCount
#check @SYK.orderedEnergy
#print axioms SYK.orderedEnergy
#check @SYK.orderedEnergy_antitone
#print axioms SYK.orderedEnergy_antitone
#check @SYK.continuous_orderedEnergy
#print axioms SYK.continuous_orderedEnergy
#check @SYK.measurable_orderedEnergy
#print axioms SYK.measurable_orderedEnergy
#check @SYK.orderedStates
#print axioms SYK.orderedStates
#check @SYK.normSq_restrict_even
#print axioms SYK.normSq_restrict_even
#check @SYK.mulVec_restrict_even
#print axioms SYK.mulVec_restrict_even
#check @SYK.restrict_even_ne_zero
#print axioms SYK.restrict_even_ne_zero
#check @SYK.exists_orderedEnergy_eq
#print axioms SYK.exists_orderedEnergy_eq
#check @SYK.evenExtend
#print axioms SYK.evenExtend
#check @SYK.evenExtend_val
#print axioms SYK.evenExtend_val
#check @SYK.evenExtend_parity
#print axioms SYK.evenExtend_parity
#check @SYK.hamiltonian_mulVec_parity
#print axioms SYK.hamiltonian_mulVec_parity
#check @SYK.hamiltonian_evenExtend
#print axioms SYK.hamiltonian_evenExtend
#check @SYK.orderedStates_nonempty
#print axioms SYK.orderedStates_nonempty
#check @SYK.orderedStates_phase_same
#print axioms SYK.orderedStates_phase_same
#check @SYK.ae_orderedStates_phase_same
#print axioms SYK.ae_orderedStates_phase_same
#check @SYK.normSq_sum_mulVec_unitary
#print axioms SYK.normSq_sum_mulVec_unitary
#check @SYK.parity_intertwine_adjoint
#print axioms SYK.parity_intertwine_adjoint
#check @SYK.hamiltonian_intertwine_adjoint
#print axioms SYK.hamiltonian_intertwine_adjoint
#check @SYK.evenHamiltonian_charpoly_eq_of_intertwine
#print axioms SYK.evenHamiltonian_charpoly_eq_of_intertwine
#check @SYK.orderedEnergy_eq_of_charpoly_eq
#print axioms SYK.orderedEnergy_eq_of_charpoly_eq
#check @SYK.orderedEnergy_eq_of_intertwine
#print axioms SYK.orderedEnergy_eq_of_intertwine
#check @SYK.orderedStates_map_of_intertwine
#print axioms SYK.orderedStates_map_of_intertwine
#check @SYK.orderedStates_image_of_intertwine
#print axioms SYK.orderedStates_image_of_intertwine
#check @SYK.orderedStates_subset_allStates
#print axioms SYK.orderedStates_subset_allStates
#check @SYK.allStates_eq_iUnion_orderedStates
#print axioms SYK.allStates_eq_iUnion_orderedStates
#check @SYK.mem_bandStates_iff_ordered
#print axioms SYK.mem_bandStates_iff_ordered
#check @SYK.bandStates_nonempty_iff_ordered
#print axioms SYK.bandStates_nonempty_iff_ordered
#check @SYK.measurableSet_exists_ordered_gt
#print axioms SYK.measurableSet_exists_ordered_gt
#check @SYK.fullPurityBad_eq_iUnion_ordered
#print axioms SYK.fullPurityBad_eq_iUnion_ordered
#check @SYK.energyList
#print axioms SYK.energyList
#check @SYK.continuous_energyList
#print axioms SYK.continuous_energyList
#check @SYK.spectralSelection
#print axioms SYK.spectralSelection
#check @SYK.measurable_spectralSelection
#print axioms SYK.measurable_spectralSelection
#check @SYK.invariant_spectralSelection
#print axioms SYK.invariant_spectralSelection
#check @SYK.energyWindow
#print axioms SYK.energyWindow
#check @SYK.mem_energyWindow
#print axioms SYK.mem_energyWindow
#check @SYK.measurable_energyWindow
#print axioms SYK.measurable_energyWindow
#check @SYK.invariant_energyWindow
#print axioms SYK.invariant_energyWindow
#check @SYK.bandStates_eq_iUnion_window
#print axioms SYK.bandStates_eq_iUnion_window
#check @SYK.vecMulVec_smul_phase
#print axioms SYK.vecMulVec_smul_phase
#check @SYK.marginal_smul_phase
#print axioms SYK.marginal_smul_phase
#check @SYK.defect_smul_phase
#print axioms SYK.defect_smul_phase
#check @SYK.localPurity_smul_phase
#print axioms SYK.localPurity_smul_phase
