module

public import SYK.Band

/-! Complete statement and transitive axiom inspection of the Atlas marginal
and whole-eigenspace event lemmas. The check is separate from the proofs. -/

set_option pp.proofs false
set_option pp.universes true
set_option pp.funBinderTypes true
set_option pp.piBinderTypes true
set_option pp.fullNames true

#check @SYK.joinSpin
#print axioms SYK.joinSpin
#check @SYK.joinSpin_apply
#print axioms SYK.joinSpin_apply
#check @SYK.reduceSpin
#print axioms SYK.reduceSpin
#check @SYK.reduceSpin_apply
#print axioms SYK.reduceSpin_apply
#check @SYK.marginal_eq_reduceSpin
#print axioms SYK.marginal_eq_reduceSpin
#check @SYK.trace_reduceSpin
#print axioms SYK.trace_reduceSpin
#check @SYK.posSemidef_reduceSpin
#print axioms SYK.posSemidef_reduceSpin
#check @SYK.posSemidef_marginal
#print axioms SYK.posSemidef_marginal
#check @SYK.isHermitian_marginal
#print axioms SYK.isHermitian_marginal
#check @SYK.trace_marginal
#print axioms SYK.trace_marginal
#check @SYK.continuous_reduceSpin
#print axioms SYK.continuous_reduceSpin
#check @SYK.continuous_marginal
#print axioms SYK.continuous_marginal
#check @SYK.localPurity
#print axioms SYK.localPurity
#check @SYK.continuous_localPurity
#print axioms SYK.continuous_localPurity
#check @SYK.sum_sq_singularValues_eq_trace
#print axioms SYK.sum_sq_singularValues_eq_trace
#check @SYK.traceNorm_eq_re_trace_abs
#print axioms SYK.traceNorm_eq_re_trace_abs
#check @SYK.continuous_traceNorm
#print axioms SYK.continuous_traceNorm
#check @SYK.continuous_defect
#print axioms SYK.continuous_defect
#check @SYK.traceNorm_sq_le
#print axioms SYK.traceNorm_sq_le
#check @SYK.centered_traceNorm_sq_le
#print axioms SYK.centered_traceNorm_sq_le
#check @SYK.defect_sq_le_localPurity_sub_one
#print axioms SYK.defect_sq_le_localPurity_sub_one
#check @SYK.isClosed_exists_compact
#print axioms SYK.isClosed_exists_compact
#check @SYK.continuous_atlas_hamiltonian
#print axioms SYK.continuous_atlas_hamiltonian
#check @SYK.normalized_mem_closedBall
#print axioms SYK.normalized_mem_closedBall
#check @SYK.allStates
#print axioms SYK.allStates
#check @SYK.fullPurityBad
#print axioms SYK.fullPurityBad
#check @SYK.energyMean
#print axioms SYK.energyMean
#check @SYK.continuous_energyMean
#print axioms SYK.continuous_energyMean
#check @SYK.energyMean_eq
#print axioms SYK.energyMean_eq
#check @SYK.mem_allStates_iff
#print axioms SYK.mem_allStates_iff
#check @SYK.mem_bandStates_iff
#print axioms SYK.mem_bandStates_iff
#check @SYK.bandStates_subset_allStates
#print axioms SYK.bandStates_subset_allStates
#check @SYK.isClosed_allGraph
#print axioms SYK.isClosed_allGraph
#check @SYK.isClosed_bandGraph
#print axioms SYK.isClosed_bandGraph
#check @SYK.isCompact_allStates
#print axioms SYK.isCompact_allStates
#check @SYK.isCompact_bandStates
#print axioms SYK.isCompact_bandStates
#check @SYK.isClosed_exists_band
#print axioms SYK.isClosed_exists_band
#check @SYK.isClosed_exists_all
#print axioms SYK.isClosed_exists_all
#check @SYK.isClosed_band_nonempty
#print axioms SYK.isClosed_band_nonempty
#check @SYK.measurableSet_empty_band
#print axioms SYK.measurableSet_empty_band
#check @SYK.measurableSet_exists_band_gt
#print axioms SYK.measurableSet_exists_band_gt
#check @SYK.measurableSet_exists_all_gt
#print axioms SYK.measurableSet_exists_all_gt
#check @SYK.measurableSet_exists_eigen_gt
#print axioms SYK.measurableSet_exists_eigen_gt
#check @SYK.mem_fullPurityBad_iff_lt_sSup
#print axioms SYK.mem_fullPurityBad_iff_lt_sSup
#check @SYK.measurableSet_fullPurityBad
#print axioms SYK.measurableSet_fullPurityBad
#check @SYK.exists_worstDefect
#print axioms SYK.exists_worstDefect
#check @SYK.lt_worstDefect_iff
#print axioms SYK.lt_worstDefect_iff
#check @SYK.measurable_worstDefect
#print axioms SYK.measurable_worstDefect
#check @SYK.band_bad_subset
#print axioms SYK.band_bad_subset
#check @SYK.band_bad_subset_full
#print axioms SYK.band_bad_subset_full
#check @SYK.trace_sq_le_one_of_density
#print axioms SYK.trace_sq_le_one_of_density
#check @SYK.normalizedPurity_mem_Icc
#print axioms SYK.normalizedPurity_mem_Icc
#check @SYK.localPurity_mem_Icc
#print axioms SYK.localPurity_mem_Icc
