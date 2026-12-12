module

public import SYK.PairVacuum
public import SYK.VacuumAudit

/-! Reproducible checks for the probability part of the vacuum lower bound. -/

open SYK

#check @Pair.gain
#print axioms Pair.gain
#check @Pair.small_coordinates
#print axioms Pair.small_coordinates
#check @Pair.cap_mass
#print axioms Pair.cap_mass
#check @Pair.one_pair
#print axioms Pair.one_pair
#check @Pair.projection_loss
#print axioms Pair.projection_loss
#check @Pair.add_guard
#print axioms Pair.add_guard
#check @Pair.add_hit
#print axioms Pair.add_hit
#check @Pair.pair_probability
#print axioms Pair.pair_probability
#check @one_purity_lower
#print axioms one_purity_lower
#check @vacuum_purity_base
#print axioms vacuum_purity_base
#check @vacuum_purity_exp_lower
#print axioms vacuum_purity_exp_lower
#check @vacuum_purity_witness
#print axioms vacuum_purity_witness
