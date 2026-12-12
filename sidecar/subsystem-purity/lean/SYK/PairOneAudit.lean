module

public import SYK.PairOneRate

/-! Statement and axiom checks independent of the general multi-pair induction. -/

open SYK

#check @Pair.one_pair
#print axioms Pair.one_pair
#check @one_purity_lower
#print axioms one_purity_lower
#check @one_mode_haar_rate
#print axioms one_mode_haar_rate
#check @one_mode_spectrum_finite
#print axioms one_mode_spectrum_finite
#check @one_mode_spectrum_rate
#print axioms one_mode_spectrum_rate
#check @one_mode_band_finite
#print axioms one_mode_band_finite
#check @one_mode_band_of_empty
#print axioms one_mode_band_of_empty
