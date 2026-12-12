module

public import SYK.EmptyBandAudit
public import SYK.EmptyBandSecondAudit
public import SYK.EmptyBandLimit

open SYK

#check @Gauss.current_sum_sq_le
#print axioms Gauss.current_sum_sq_le
#check @Gauss.sum_curvature
#print axioms Gauss.sum_curvature
#check @Gauss.partial_current
#print axioms Gauss.partial_current
#check @Gauss.partial_quartic
#print axioms Gauss.partial_quartic
#check @Gauss.integral_quartic_balance
#print axioms Gauss.integral_quartic_balance
#check @Gauss.integral_quartic_centered
#print axioms Gauss.integral_quartic_centered
#check @Gauss.quartic_variance
#print axioms Gauss.quartic_variance
#check @evenMoment_four_l2
#print axioms evenMoment_four_l2
#check @evenMoment_four_bound
#print axioms evenMoment_four_bound
#check @evenMoment_six_upper
#print axioms evenMoment_six_upper
#check @empty_band_moments
#print axioms empty_band_moments
#check @empty_band_finite
#print axioms empty_band_finite
#check @empty_band_vanishes
#print axioms empty_band_vanishes
#check @central_band_of_fullPurityRate
#print axioms central_band_of_fullPurityRate
