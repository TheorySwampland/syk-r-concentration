# Continuation handoff

The in-progress quota-stop batch is recorded in [current-batch-checkpoint.md](current-batch-checkpoint.md). Its new Owner stop instruction supersedes the older no-pause statement below.

## State

The goal is active. The quota pause in output/handoff.md was fulfilled and the goal was subsequently resumed; there is no new pause request. ENTRY.md was reread in full at the start of this continuation. The preceding turn was substantive progress, committed and pushed as 1261bbe, and this unit was clean on resumption.

The original strong subsystem ETH proposition remains unresolved. The current overview is [output/report.md](../output/report.md). New derivations have complete written arguments but await independent review. No completion or blocked status is warranted: the exact-eigenstate amplitude problem is still open and substantive routes remain.

## Completed batch

* [creation-derivative-bootstrap.md](creation-derivative-bootstrap.md) proves an exact square-channel closure for the three-annihilator derivative of the shared Gaussian four-form. The conditional variance is bounded by $C[W+\rho^3ZI]/n$, rather than by the column mean times $\|W\|$. A self-consistent Gaussian matrix estimate and frame concentration give $\sup_R\|A_{c_R}|_{\mathcal F_r}\|^2\le C[(r/n)\log(en/r)+r^{3/2}\log n/n^2]$. The [positive-density application](positive-density-virial.md) combines this with the existing joint current and an invariant flattening bound. Every exact eigenstate at every energy has optimized mean excitation at least $cn$, covariance at most $(1-c)n$, Gaussian-vacuum overlap at most $Cn^{-\alpha}$, and vanishing mass in every optimized sublinear excitation sector. This is a fractional covariance deficit, not subextensive covariance.
* [polarization-envelope.md](polarization-envelope.md), written by the lead, turns that deficit into a direct fixed-mode bound. For a fixed $\rho<1$, the random-plane tail rate is $\mathcal I_\rho(\epsilon)=\frac12[\mathsf D(\rho\Vert x)-\log(1-\epsilon^2/x)]$, where $x=(\rho+\sqrt{\rho^2+4(1-\rho)\epsilon^2})/2$. Union over all sector eigenstates gives a nonzero ceiling $\epsilon_\rho<1/\sqrt2$, defined by $\mathcal I_\rho(\epsilon_\rho)=(\log2)/2$. It holds for the fixed first mode and simultaneously for the fixed Jordan–Wigner mode family. It does not hold for disorder-optimized mode planes. Even the limiting covariance-only union strategy retains a nonzero ceiling, consistent with the earlier rank-two obstruction.
* [dephased-convex-flow.md](dephased-convex-flow.md) writes the exact OU generator of every convex dephased moment as a difference of two positive divided-difference-weighted squares. It includes every even moment order and retains coherent terms and microscopic inverse gaps. [dephased-mass-dirichlet.md](dephased-mass-dirichlet.md) supplies the quadratic specialization and a positive unweighted channel excess. The required quantitative comparison and cutoff-boundary estimate are still missing. The complementary-support chaos character now also applies to a signed adaptive worst central eigenstate; its switching sets obstruct a naive Sobolev argument, and high chaos rank still does not bound its amplitude.
* [dyson-spectral-regularity.md](dyson-spectral-regularity.md) proves $\int|c(t)|^4dt\le1/2$, full support and locally bounded density for the limiting one-root measure, and positive scalar damping on every compact frequency interval. It does not prove global $c\in L^2$ or $c^3\in L^1$. Fixed-degree $s\ge4$ trace relaxation improves to $O(1/\log N)$ at the established logarithmic physical times; the bilinear retains the preceding rate.
* [frequency-impurity-route.md](frequency-impurity-route.md) transfers compact scalar damping to finite-bath transforms down to $\eta=A\log\log N/\log N$. Its exact connected identity retains a full Liouvillian resolvent acting on the correlated bath bracket. This removes one scalar $\eta^{-1}$ loss, but the remaining positive spectral overlap has no sufficient estimate.
* [late-time-car-floor.md](late-time-car-floor.md) proves almost-sure nonresonance of selected-sector unordered energy-pair sums using a commuting quartic witness. At fixed $N$ followed by infinite time, the Cesàro same-flavor scalar-CAR squared error is $1/2+O(N^{-1})$; some of it remains at bounded transition frequencies. This proves eventual breakdown, but supplies no onset time. It cannot be transferred to the two-root quantity $b_N-c_N^2$ once off-flavor errors are large.
* [conditional-observability.md](conditional-observability.md) records exact conditional Gaussian-chaos covariance and Clifford incidence formulas. It proves the squared cubic channel rank-one bound $CN^{-3}$ and improves the uniform independent-bath-basis intensity error to $O(N^{-1})$. The lead added the resulting sparse distortion $O(r/N)$ on every support of size $r\le cN$ to [cubic-coefficient-norm.md](cubic-coefficient-norm.md). The observability criterion reduces polynomial-time concentration to fine-scale positive spectral-channel masses $\rho_1,\rho_2$. Hölder bounds $\rho_1(\delta)\le C(\delta^\alpha+N^{-2})$, $\rho_2(\delta)\le C(\delta^\alpha+N^{-3})$ would suffice at physical time $N^{2/\alpha+\epsilon}$, but are not proved. Full eigenstate mass balance would require another step even afterward.

All these records have been read for integration into the main report. The earlier detailed handoff is [resumed-batch-handoff.md](resumed-batch-handoff.md); its superseded rates should not be treated as current bottlenecks.

## Retained boundary

The completed impurity recursion proves full scalar CAR and covariance convergence through small-constant logarithmic physical times. The bounded-product construction proves maximal central bilinear time-average norm throughout every prescribed $t_N=o(\log N)$ while its normalized squared trace tends to zero. For each fixed subsystem and every fixed $0<c<1$, common-center polarized quasimode spaces have residual at most $C/[\sqrt N(\log N)^c]$ and dimension at least $D_NN^{-1/2-o(1)}$. These are coherent spaces, not exact eigenstates; they do not disprove the original proposition.

The conditional resonant channel gap is proved for actual mixed cavity blocks, while a uniform realized-coupling lower bound on all resonant windows is false. The local-source spectrum is uniformly even up to $C/N$, but source-odd microscopic curvature remains uncontrolled. Positive absolute curvature cannot close the argument at width $N^{-1/2}$.

## Next direction

The most concrete unresolved interfaces are:

* The comparison of the two weighted positive forms in the exact convex-moment flow, including inverse-gap and selector boundaries.
* The correlated full/bath Liouvillian overlap in the frequency-domain impurity equation, with the genuine late-time variance floor retained.
* Fine-scale operator-valued channel mass for the conditional observability criterion, and the separate connection from bath dynamics to the full eigenvalue equation.
* Additional geometry or exceptional-state counting beyond the fractional covariance deficit. Positive-density excitation exclusion is now proved; improving only covariance size cannot finish the all-state fixed-mode target.

## Worker and repository state

All research agents and their children completed this batch; no research computation or tool session remains live. No independent review was commissioned, in accordance with ENTRY.md, and unchanged numerical checks were not repeated. New low-dimensional algebra diagnostics are auxiliary to the written derivations.

Scope commits and synchronization to this research unit. Other units share the branch and have concurrent work; their files must not be staged, cleared, or moved. Exploration tasks must not read AGENTS2.md or modify AGENTS.md. On the next continuation, reread ENTRY.md in full, inspect the current worktree, and keep the goal active until the original research objective or an explicit stopping condition is actually met.
