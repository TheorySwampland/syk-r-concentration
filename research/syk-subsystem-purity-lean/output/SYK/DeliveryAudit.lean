module

public import SYK

/-! Check the user-facing declarations through the public module alone. -/

set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true
set_option pp.proofs true

#check @SYK.haar_purity_extremum
#print axioms SYK.haar_purity_extremum

#check @SYK.vacuum_purity_rate
#print axioms SYK.vacuum_purity_rate

#check @SYK.syk_full_spectrum_rate
#print axioms SYK.syk_full_spectrum_rate

#check @SYK.syk_full_spectrum_purity
#print axioms SYK.syk_full_spectrum_purity

#check @SYK.syk_central_band_bound
#print axioms SYK.syk_central_band_bound

#check @SYK.syk_central_band_constant
#print axioms SYK.syk_central_band_constant

#check @SYK.Tilt.haar_purity_upper
#print axioms SYK.Tilt.haar_purity_upper

#check @SYK.vacuum_lower
#print axioms SYK.vacuum_lower

#check @SYK.haar_purity_trace_limit
#print axioms SYK.haar_purity_trace_limit

#check @SYK.syk_full_spectrum_sup
#print axioms SYK.syk_full_spectrum_sup

#check @SYK.empty_band_vanishes
#print axioms SYK.empty_band_vanishes

#check @SYK.syk_selected_tail
#print axioms SYK.syk_selected_tail

#check @SYK.syk_selected_tendsto
#print axioms SYK.syk_selected_tendsto

#check @SYK.syk_selected_growth
#print axioms SYK.syk_selected_growth

#check @SYK.syk_selected_quantile
#print axioms SYK.syk_selected_quantile

#check @SYK.syk_band_finite
#print axioms SYK.syk_band_finite

#check @SYK.one_mode_sup_beta
#print axioms SYK.one_mode_sup_beta

#check @SYK.one_mode_central_band
#print axioms SYK.one_mode_central_band

#check @SYK.band_exceedance_iff_selection
#print axioms SYK.band_exceedance_iff_selection

#check @SYK.measurable_worstDefect
#print axioms SYK.measurable_worstDefect
