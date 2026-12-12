module

public import SYK.SphereOne

/-! Reproducible checks for the one-column cap and the one-mode purity. -/

open SYK

#check @beta_half_upper_mass
#print axioms beta_half_upper_mass
#check @sphere_sq_tail
#print axioms sphere_sq_tail
#check @frame_sq_tail_of_last_linear
#print axioms frame_sq_tail_of_last_linear
#check @frame_sq_tail_of_component
#print axioms frame_sq_tail_of_component
#check @frameCoeff_gamma_sq_tail
#print axioms frameCoeff_gamma_sq_tail
#check @samplePurity_one_eq
#print axioms samplePurity_one_eq
#check @one_purity_finite
#print axioms one_purity_finite
#check @one_purity_upper
#print axioms one_purity_upper
