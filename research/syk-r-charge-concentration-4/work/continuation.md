# Exploration continuation

Started 2026-11-01. The exact generic RC proposition for every odd $q\ge3$ and every $N\ge q$ remains the objective. The [entry](../ENTRY.md) was read in full before work began. No finite parameter enumeration or numerical rank certificate is planned.

## Starting point

The [problem](../input/39-syk-r-charge-concentration.md) and [input authority](../input/README.md) govern the task. The preceding unit's [result](../../syk-r-charge-concentration-3/output/RESULT.md) and the cache result at commit `e2eebb6`, attempt `20261029-pfaffian-borel-closure`, are accepted starting points. The other units and cache are read-only.

The current strongest cache result excludes every actual raw second-compound source whose full body quadratic shadow has dimension at most five, for odd $q\ge9$. For coefficient rank two, the remaining necessary pairs of auxiliary response dimension and body shadow dimension are $(6,6),(5,6),(5,7)$ for odd $q\ge11$. The first uniform missing RC group is still $H_C^{q+1}$ at $N=3q+3$. Completing the second compound alone would leave higher corrected transfer terms and the all-dimension induction.

## Active direction

* Actual rank-two source geometry: use the same alternating net, retain singular pencils, and investigate equivariant fixed tensors as an alternative to general pencil classification.
* Body growth: use the critical quadratic isomorphism $\Delta=xz-y^2$ to constrain the next shadow stratum, with all body labels and multiplicities retained.
* Uniform construction: seek a general witness or exact transfer mechanism that bypasses the current compound bottleneck.
* Global obstruction: exploit the full hyperplane family or a new uniform matching mechanism to constrain a first failure in arbitrary dimension.

The team is assigned exploration rather than independent review. Each branch must distinguish a proved statement from a candidate mechanism and must preserve incoming boundaries and coefficient-dependent sources.

## Route already available

A proposed torsor argument for an all-dimension arithmetic lower bound on a generic defect duplicates the stronger elementary [generic defect divisibility theorem](../../syk-r-charge-concentration-2/work/generic-defect-divisibility.md). At a possible first failure $N=2p+q+1$, the entire factor of $N$ supported on primes dividing $q$ already divides $\dim H_C^p$. This is retained as an available constraint; it is not a new result of this unit, and no separate reproof is commissioned.

## Recording rule

Completed derivations will be linked from `output/RESULT.md` after synthesis. A new support range, generic counterexample, or universal proof is not claimed by starting these routes. Commit only changes in this unit, in natural batches, and synchronize when there is no conflict with parallel work.
