module

public import SYK.MomentGain
public import SYK.MomentWitness

/-! Statements and transitive axiom checks for the purity upper-rate argument. -/

open SYK

#check @TauCeti.cgf_tilted_mul
#print axioms TauCeti.cgf_tilted_mul
#check @isProbabilityMeasure_purityTilt
#print axioms isProbabilityMeasure_purityTilt
#check @cgf_step_of_purityTilt
#print axioms cgf_step_of_purityTilt
#check @PurityMoment.cgf_envelope
#print axioms PurityMoment.cgf_envelope
#check @purity_tail_of_tilt
#print axioms purity_tail_of_tilt
#check @purity_tail_uniform_of_tilt
#print axioms purity_tail_uniform_of_tilt
#check @purity_tail_of_cover
#print axioms purity_tail_of_cover
#check @purity_tail_tree
#print axioms purity_tail_tree
#check @uniformPurityTail_rpow
#print axioms uniformPurityTail_rpow
#check @supPurityProbability_bounds
#print axioms supPurityProbability_bounds
#check @supPurityProbability_bounds_rpow
#print axioms supPurityProbability_bounds_rpow
#check @purity_le_of_mixture
#print axioms purity_le_of_mixture
#check @purity_cover_of_mixture
#print axioms purity_cover_of_mixture
#check @binary_leaf_bound
#print axioms binary_leaf_bound
#check @purity_split_of_coefficients
#print axioms purity_split_of_coefficients
#check @PuritySplit.leaf_bound
#print axioms PuritySplit.leaf_bound
#check @purity_cover_of_split
#print axioms purity_cover_of_split
#check @purity_tail_of_variance_split
#print axioms purity_tail_of_variance_split
#check @measurement_mean_gain
#print axioms measurement_mean_gain
#check @measurement_gain_half
#print axioms measurement_gain_half
#check @puritySplit_of_measurement
#print axioms puritySplit_of_measurement
#check @purityWitnessLower_of_base
#print axioms purityWitnessLower_of_base
