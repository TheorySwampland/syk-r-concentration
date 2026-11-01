# Resumed batch handoff

The goal was explicitly resumed after the quota pause recorded in output/handoff.md. The earlier pause condition was fulfilled; the current goal is active. ENTRY.md was reread in full. The original strong subsystem ETH proposition remains unresolved. The first resumed batch was integrated into output/report.md and committed and pushed as `ec9467f`. A subsequent natural batch is also integrated into that report as described below.

## New result

[resonant-kernel-obstruction.md](resonant-kernel-obstruction.md), written by the research lead, supplies the positive time-frequency localization proof. It uses [cubic-dynamical-compression.md](cubic-dynamical-compression.md), which has already been read in full for integration: for every fixed physical averaging time and fixed central bath interval, the minimum Rayleigh quotient of the positive realized intensity average tends to zero in probability.

The filter uses a real compactly supported smooth function $h$ with unit squared integral. The energy-localized operators $H_{a,w}=w^{-1/2}h((\sqrt L G-a)/w)$ satisfy $\int H_{a,w}^2da=I$, and their pinching map is a positive time average with kernel $k_w(t)=w|\widehat h(wt)|^2/(2\pi)$. A fixed long averaging interval followed by $L\to\infty$ therefore gives a near-kernel vector in some central window of half-width $w/\sqrt L$, for every fixed $w>0$.

This disproves the proposed uniform positive lower bound for the realized cubic coupling on all resonant windows. It does not disprove the conditional channel gap or the original strong diagonal ETH assertion. Gaussian concentration of least singular values on a polynomial grid also permits the bad window center to be selected from the bath alone, independently of the cubic draw.

A diagonal choice of shrinking widths gives bath vectors $u(G,C)$ with energy residual $o(L^{-1/2})$ and $Cu=o(1)$. The independent quadratic cavity term satisfies $\mathbb E_K\|Ku\|^2=O(L^{-2})$. Thus the original full positive-parity Hamiltonian has exactly first-mode-pure quasimodes with residual $o_{\Pr}(N^{-1/2})$. Projection into the exact central band preserves that residual order and gives polarization $1-o_{\Pr}(N^{-1})$. The residual is not controlled against microscopic spacings, so no exact eigenstate conclusion follows. The proposed uniform $\kappa/L$ lower bound for the mixed positive operator also fails.

## Completed parallel result

* Analytic route: [mixed-channel-gap.md](mixed-channel-gap.md) and supporting mixed-channel-algebra.md extend the uniform conditional channel contraction to both actual diagonal cavity blocks $H_0\pm K$. The proof uses cross-variance cancellation and direct commutator-column bounds, without assuming a mixed local law or mixed Jacobian theorem. These files have been read and integrated.
* Dynamical route: [cubic-dynamical-compression.md](cubic-dynamical-compression.md) proves the fixed-time near-dark input. Cubic coefficient pairing plus the fundamental multi-time CAR law gives covariance $C_\gamma(t)^3$, and the limiting positive intensity average has law $1+\sum_j\lambda_j\varepsilon_j$, with zero in its support. A smooth central cutoff and fixed-moment concentration provide an actual central vector. No resonant localization is claimed there; that is the research lead's filter argument above.
* Exact-diagonal route: [diagonal-noise-flow.md](diagonal-noise-flow.md) proves a uniform lower bound $(1-o(1))N/64$ for the OU eigenprojector rotation susceptibility $\sum_{k\ne j}c_{jk}/(E_j-E_k)^2$, where $c_{jk}=\binom N4^{-1}\sum_I|\Gamma_{I,kj}|^2$. It also forces positive noise weight onto order $N^2$ nearby eigenstates. The exact generator retains coherent drift and inverse-gap boundary terms. This file has been read and integrated.

All three primary agents reported completion. No new numerical run was requested in this batch. Every new derivation remains awaiting independent review.

## Subsequent completed batch

The central change remains that conditional contraction holds for the actual bath blocks, while the proposed uniform realized-coupling lower bound is false. Retain the distinction between quasimodes and exact eigenstates. The subsequent batch adds:

* [local-source-spectral-flow.md](local-source-spectral-flow.md) and [source-curvature.md](source-curvature.md): the whole ordered spectrum is uniformly source-even up to $CN^{-3/4}$, with failure $Ce^{-cN}$, for every fixed even local Clifford source and bounded source interval. Secants at $h\asymp N^{-1/2}$ vanish as $O(N^{-1/4})$. Exact slopes still require control of the integrated source-odd curvature, with microscopic denominators retained.
* [long-time-correction.md](long-time-correction.md): an all-time operator-degree Dirichlet bound yields off-flavor CAR control through small-constant logarithmic physical times. It does not yield full scalar CAR: the missing intrinsic term is $b_N-c_N^2$. The finite-$N$ covariance kernel itself is sufficient for a possible endpoint extension. Exact fourth-order time-average moments expose a nonzero $p^2/N$ correction. The retarded ladder is explicitly formal beyond the verified Taylor jets. Supporting code and data are collision_moment.py and collision-moment.json; computations are finished.
* [low-excitation-virial.md](low-excitation-virial.md): every exact eigenstate at every energy has optimized mean excitation at least $cN^{1/3}$ and uniformly vanishing Gaussian-vacuum overlap. A localized virial identity handles arbitrary high-excitation tails. The corresponding covariance deficit is only $N/2-\sum_{a<b}|\Gamma_{ab}|^2\ge cN^{1/3}$, not subextensive covariance. The bottleneck is degree-six single-contraction terms with low-sector norm $O(r^{3/2}/\sqrt N)$.
* [subsystem-quasimode.md](subsystem-quasimode.md): the pure first-mode quasimode extends to every fixed subsystem and to a sufficiently slowly increasing subsystem by a diagonal choice.
* [quasimode-multiplicity.md](quasimode-multiplicity.md), written by the lead: fixed-time endpoint mass supplies a central dark subspace of dimension $\alpha d_L$; the positive filter then gives one resonant window containing at least $c d_L/\sqrt L$ small-intensity directions. Cutting the independent remainder on a large subspace produces exactly pure-subsystem quasimode spaces at a common energy, with residual $o(N^{-1/2})$ and logarithmic dimension $(\log2)N/2-o(N)$. Exact-band projection preserves dimension and maximal subsystem discrepancy up to $o(N^{-1})$. Exponential multiplicity still gives no exact eigenvector.

All new records have been read for integration into the main report. No independent review was commissioned, consistent with ENTRY.md. The agents and their children have finished this batch, and no research computation remains live.

## Next direction

The most concrete open mechanisms are the source-odd curvature remainder, the two-root factorization error at logarithmic physical time, and sharper lifted degree-six contraction bounds in the virial argument. A small covariance Frobenius norm alone would not close the all-state orientation route; orientation-criterion.md already gives a rank-two counterfamily. The polarized subspace result rules out residual-only exclusion at order $N^{-1/2}$ even for every fixed subsystem.

No unchanged numerical check needs to be repeated. Scope commits to this unit, fetch and synchronize if there is no conflict. Other research units share the repository and have concurrent work. Keep the goal active: there is no new pause request or external blocker, and the original theorem is not solved.
