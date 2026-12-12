module

public import SYK.RotationLaw
public import SYK.RotationWedge
public import SYK.RotationAlternating

/-! Inspect every hypothesis and the kernel dependencies of the rotation results. -/

set_option pp.proofs false
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.weighted_anticommutator
#print axioms SYK.weighted_anticommutator
#check @SYK.gamma_car
#print axioms SYK.gamma_car
#check @SYK.gamma_mul_self
#print axioms SYK.gamma_mul_self
#check @SYK.norm_gamma
#print axioms SYK.norm_gamma
#check @SYK.gamma_orthonormal
#print axioms SYK.gamma_orthonormal
#check @SYK.exists_pin_lift
#print axioms SYK.exists_pin_lift
#check @SYK.exists_spin_lift
#print axioms SYK.exists_spin_lift
#check @SYK.IsPinLift.conjugate_parity
#print axioms SYK.IsPinLift.conjugate_parity
#check @SYK.gradeSum_word
#print axioms SYK.gradeSum_word
#check @SYK.IsPinLift.quartet_expansion
#print axioms SYK.IsPinLift.quartet_expansion
#check @SYK.trace_gammaProd_det
#print axioms SYK.trace_gammaProd_det
#check @SYK.quarticEntry_eq_det
#print axioms SYK.quarticEntry_eq_det
#check @SYK.couplingRotation_eq_exterior
#print axioms SYK.couplingRotation_eq_exterior
#check @SYK.couplingRotation_dot
#print axioms SYK.couplingRotation_dot
#check @SYK.IsPinLift.hamiltonian_conjugate
#print axioms SYK.IsPinLift.hamiltonian_conjugate
#check @SYK.measurePreserving_couplingRotation
#print axioms SYK.measurePreserving_couplingRotation
#check @SYK.measurable_couplingRotation
#print axioms SYK.measurable_couplingRotation
#check @SYK.gammaProd_perm
#print axioms SYK.gammaProd_perm
#check @SYK.gammaAlt_eq_gammaProd
#print axioms SYK.gammaAlt_eq_gammaProd
#check @SYK.norm_gammaAlt_le
#print axioms SYK.norm_gammaAlt_le
#check @SYK.gammaAlt_sub_le
#print axioms SYK.gammaAlt_sub_le
