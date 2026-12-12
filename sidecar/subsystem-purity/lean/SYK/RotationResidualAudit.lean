module

public import SYK.RotationGradient
public import SYK.RotationOrdered
public import SYK.RotationFormAudit

/-! Audit of the projected and full two-slot residual, order conventions and fibre estimate. -/

set_option pp.proofs false
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.angularForm_eq_orderedCoeff
#print axioms SYK.angularForm_eq_orderedCoeff
#check @SYK.angularForm_frontCoeff
#print axioms SYK.angularForm_frontCoeff
#check @SYK.angularForm_pairCoeff
#print axioms SYK.angularForm_pairCoeff
#check @SYK.Measurement.rightCov_sq_le_variance
#print axioms SYK.Measurement.rightCov_sq_le_variance
#check @SYK.Measurement.sum_rightCov_sq_le
#print axioms SYK.Measurement.sum_rightCov_sq_le
#check @SYK.quadraticResidual_eq_slotResidual
#print axioms SYK.quadraticResidual_eq_slotResidual
#check @SYK.minorTwo_inner
#print axioms SYK.minorTwo_inner
#check @SYK.coordinate_variance_of_good
#print axioms SYK.coordinate_variance_of_good
#check @SYK.slotResidual_frob_of_good
#print axioms SYK.slotResidual_frob_of_good
#check @SYK.full_slotResidual_frob_of_good
#print axioms SYK.full_slotResidual_frob_of_good
#check @SYK.inner_slotOperator
#print axioms SYK.inner_slotOperator
#check @SYK.slotOperator_norm_le
#print axioms SYK.slotOperator_norm_le
#check @SYK.slotOperator_frob
#print axioms SYK.slotOperator_frob
#check @SYK.slot_row_sum_eq
#print axioms SYK.slot_row_sum_eq
#check @SYK.slotOperator_frob_in_basis
#print axioms SYK.slotOperator_frob_in_basis
#check @SYK.slotOperator_column_tail
#print axioms SYK.slotOperator_column_tail
#check @SYK.Tilt.measurable_slot_apply
#print axioms SYK.Tilt.measurable_slot_apply
#check @SYK.Tilt.tilted_slotOperator_tail
#print axioms SYK.Tilt.tilted_slotOperator_tail
#check @SYK.Tilt.exists_front_order
#print axioms SYK.Tilt.exists_front_order
#check @SYK.Tilt.gammaResponse_inner
#print axioms SYK.Tilt.gammaResponse_inner
#check @SYK.Tilt.norm_gammaResponse_le
#print axioms SYK.Tilt.norm_gammaResponse_le
#check @SYK.Tilt.measurable_gammaResponse
#print axioms SYK.Tilt.measurable_gammaResponse
#check @SYK.Tilt.colRep_inner_pair_front
#print axioms SYK.Tilt.colRep_inner_pair_front
#check @SYK.Tilt.colRep_change_front
#print axioms SYK.Tilt.colRep_change_front
