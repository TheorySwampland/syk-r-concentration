module

public import SYK.QuarticTrace

public import TauCeti.Probability.Distributions.Gaussian.MomentRecursion

set_option pp.universes true


open SYK

#check @majorana_hermitian
#check @majorana_mul_self
#check @majorana_anticommute
#check @majorana_pair
#check @parity_majorana
#check @mul_wordOf_generator
#check @trace_wordOf_orthogonal
#check @trace_word_orthogonal
#check @quartic_pair
#check @exists_pair_separating
#check @quartetProduct_orthogonal
#check @parity_comm_hamiltonian
#check @hamiltonian_hermitian

#print axioms SYK.majorana_hermitian
#print axioms SYK.majorana_mul_self
#print axioms SYK.majorana_anticommute
#print axioms SYK.majorana_pair
#print axioms SYK.parity_majorana
#print axioms SYK.mul_wordOf_generator
#print axioms SYK.trace_wordOf_orthogonal
#print axioms SYK.trace_word_orthogonal
#print axioms SYK.quartic_pair
#print axioms SYK.exists_pair_separating
#print axioms SYK.quartetProduct_orthogonal
#print axioms SYK.parity_comm_hamiltonian
#print axioms SYK.hamiltonian_hermitian
#check @SYK.card_quartet
#print axioms SYK.card_quartet
#check @SYK.positiveBlock_mul
#print axioms SYK.positiveBlock_mul
#check @SYK.trace_positive_block
#print axioms SYK.trace_positive_block
#check @SYK.evenQuartic_orthogonal
#print axioms SYK.evenQuartic_orthogonal
#check @SYK.evenHamiltonian_second
#print axioms SYK.evenHamiltonian_second
#check @TauCeti.Probability.integral_eval_mul_prod_pi_gaussianReal
#print axioms TauCeti.Probability.integral_eval_mul_prod_pi_gaussianReal
#check @TauCeti.Probability.integral_clm_mul_prod_pi_gaussianReal
#print axioms TauCeti.Probability.integral_clm_mul_prod_pi_gaussianReal
