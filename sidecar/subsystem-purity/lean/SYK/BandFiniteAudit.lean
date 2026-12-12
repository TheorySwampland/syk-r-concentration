module
public import SYK.EmptyBandLimitAudit
public import SYK.BandFinite

set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.syk_band_finite
#print axioms SYK.syk_band_finite
#check @SYK.one_mode_band_explicit
#print axioms SYK.one_mode_band_explicit
#check @SYK.one_mode_central_band
#print axioms SYK.one_mode_central_band
