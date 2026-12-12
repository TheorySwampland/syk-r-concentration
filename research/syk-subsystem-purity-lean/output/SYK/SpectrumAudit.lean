module

public import SYK.SpectrumOrdered

/-! # Statement and transitive axiom inspection -/

set_option pp.proofs false
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @MvPolynomial.measure_pi_setOfPred_eval_eq_zero
#print axioms MvPolynomial.measure_pi_setOfPred_eval_eq_zero

#check @Matrix.IsHermitian.abs_eigenvalues₀_sub_le_norm
#print axioms Matrix.IsHermitian.abs_eigenvalues₀_sub_le_norm

#check @Matrix.continuous_eigenvalues₀
#print axioms Matrix.continuous_eigenvalues₀

#check @Matrix.measurable_eigenvalues₀
#print axioms Matrix.measurable_eigenvalues₀

#check @SYK.EvenSpin
#print axioms SYK.EvenSpin
#check @SYK.evenSpinFintype
#print axioms SYK.evenSpinFintype
#check @SYK.evenHamiltonian
#print axioms SYK.evenHamiltonian
#check @SYK.evenHamiltonian_apply
#print axioms SYK.evenHamiltonian_apply
#check @SYK.evenSpin_tail_bijective
#print axioms SYK.evenSpin_tail_bijective
#check @SYK.card_evenSpin
#print axioms SYK.card_evenSpin

#check @SYK.pencil
#print axioms SYK.pencil
#check @SYK.pencil_hermitian
#print axioms SYK.pencil_hermitian
#check @SYK.continuous_pencil
#print axioms SYK.continuous_pencil
#check @SYK.ae_complex_eval_ne_zero
#print axioms SYK.ae_complex_eval_ne_zero
#check @SYK.simple_iff_separable
#print axioms SYK.simple_iff_separable
#check @SYK.simple_of_eq_diagonal
#print axioms SYK.simple_of_eq_diagonal
#check @SYK.ae_simple_pencil
#print axioms SYK.ae_simple_pencil
#check @SYK.ae_simple_gaussianPencil
#print axioms SYK.ae_simple_gaussianPencil

#check @SYK.exists_injective_diag
#print axioms SYK.exists_injective_diag
#check @SYK.exists_simple_pencil_of_diagonal_separation
#print axioms SYK.exists_simple_pencil_of_diagonal_separation

#check @SYK.continuous_ordered_eigenvalues
#print axioms SYK.continuous_ordered_eigenvalues
#check @SYK.exists_ordered_index
#print axioms SYK.exists_ordered_index
#check @SYK.exists_ordered_unit
#print axioms SYK.exists_ordered_unit
#check @SYK.ordered_eigenvector_span
#print axioms SYK.ordered_eigenvector_span
