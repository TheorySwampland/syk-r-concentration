module

public import SYK.PairBeta
public import SYK.VacuumMaximumAudit
public import SYK.SphereAudit

/-! Exact one-mode identity, independent of the full-spectrum reduction. -/

open SYK

#check @Pair.skew_square_law
#print axioms Pair.skew_square_law
#check @vacuum_one_tail_beta
#print axioms vacuum_one_tail_beta
#check @one_mode_sup_beta
#print axioms one_mode_sup_beta
