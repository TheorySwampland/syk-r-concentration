module
public import SYK.Consequence
public import SYK.LogSpectrum
/-! Public declarations for the rate and full-band reduction. -/
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.rotatedPurity_eq_trace
#print axioms SYK.rotatedPurity_eq_trace

#check @SYK.samplePurity_mem_Icc
#print axioms SYK.samplePurity_mem_Icc

#check @SYK.measurableSet_purity_event
#print axioms SYK.measurableSet_purity_event

#check @SYK.rotatedPurity_oriented
#print axioms SYK.rotatedPurity_oriented

#check @SYK.band_probability_le
#print axioms SYK.band_probability_le

#check @SYK.central_band_of_spectrum_rate
#print axioms SYK.central_band_of_spectrum_rate

#check @SYK.fullPurityBad_le_frame
#print axioms SYK.fullPurityBad_le_frame

#check @SYK.fullPurityBad_le_worstAngular
#print axioms SYK.fullPurityBad_le_worstAngular

#check @SYK.haar_upper_of_split_and_tilt
#print axioms SYK.haar_upper_of_split_and_tilt

#check @SYK.haar_extremum_of_bounds
#print axioms SYK.haar_extremum_of_bounds

#check @SYK.syk_spectrum_of_haar
#print axioms SYK.syk_spectrum_of_haar

#check @SYK.syk_band_of_haar
#print axioms SYK.syk_band_of_haar

#check @SYK.limsup_log_of_expUpper
#print axioms SYK.limsup_log_of_expUpper

#check @SYK.FullSpectrumRate.limsup
#print axioms SYK.FullSpectrumRate.limsup
