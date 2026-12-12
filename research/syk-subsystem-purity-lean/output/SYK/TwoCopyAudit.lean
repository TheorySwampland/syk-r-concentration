import SYK.AmplificationCore
import SYK.TwoCopy
import SYK.RawWord

/-!
# Types and transitive axiom checks for the two-copy estimate
-/

open SYK

#check @SYK.frameCoeff
#check @SYK.phased_trace_real
#check @SYK.rawFrameCoeff
#check @SYK.norm_trace_mul_le_of_scaled_isometry
#check @SYK.norm_rawFrameCoeff_le
#check @SYK.twoCopy_raw_weighted_le
#check @SYK.twoCopy_le
#check @SYK.frameCoeff_sq_weighted_le
#check @SYK.frameCoeff_abs_le_one
#check @SYK.one_le_sum_frameCoeff_sq
#check @SYK.sum_frameCoeff_sq_le

#print axioms SYK.phased_trace_real
#print axioms SYK.ofReal_frameCoeff
#print axioms SYK.norm_trace_mul_le_of_scaled_isometry
#print axioms SYK.norm_rawFrameCoeff_le
#print axioms SYK.twoCopy_raw_weighted_le
#print axioms SYK.twoCopy_le
#print axioms SYK.frameCoeff_sq_weighted_le
#print axioms SYK.frameCoeff_abs_le_one
#print axioms SYK.one_le_sum_frameCoeff_sq
#print axioms SYK.sum_frameCoeff_sq_le

#check @SYK.amplification_stable
#print axioms SYK.amplification_stable
