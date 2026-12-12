module

public import SYK.SphereCoefficient
public import SYK.SphereBeta

/-! Reproducible statement and axiom checks for the intrinsic sphere estimates. -/
open SYK

#check @sphere_moment_recurrence
#print axioms sphere_moment_recurrence
#check @sphere_moment_le
#print axioms sphere_moment_le
#check @sphere_tail
#print axioms sphere_tail
#check @sphere_inner_sq_law
#print axioms sphere_inner_sq_law
#check @sphere_interval_mass
#print axioms sphere_interval_mass
#check @RightFrame.radial
#print axioms RightFrame.radial
#check @RightFrame.independent_integral
#print axioms RightFrame.independent_integral
#check @frame_tail_of_auxiliary_sphere
#print axioms frame_tail_of_auxiliary_sphere
#check @frame_tail_of_last_linear
#print axioms frame_tail_of_last_linear
#check @frame_tail_of_component
#print axioms frame_tail_of_component
#check @frame_multilinear_tail
#print axioms frame_multilinear_tail
#check @haar_direction_map
#print axioms haar_direction_map
#check @frameCoeff_gamma_tail
#print axioms frameCoeff_gamma_tail
#check @rotatedPrefix_tail
#print axioms rotatedPrefix_tail
