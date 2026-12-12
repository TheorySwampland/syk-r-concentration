module

public import SYK.RotationForm

/-! The real coefficient form and the bridge to the ordered coefficient. -/

set_option pp.proofs false
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.angularForm_apply
#print axioms SYK.angularForm_apply
#check @SYK.angularForm_of_orthogonal
#print axioms SYK.angularForm_of_orthogonal
#check @SYK.angularForm_eq_frameCoeff
#print axioms SYK.angularForm_eq_frameCoeff
#check @SYK.abs_angularForm_le
#print axioms SYK.abs_angularForm_le
#check @SYK.angularForm_sub_le
#print axioms SYK.angularForm_sub_le
