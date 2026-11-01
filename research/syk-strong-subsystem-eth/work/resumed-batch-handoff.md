# Resumed batch handoff

The goal was explicitly resumed after the quota pause recorded in output/handoff.md. The earlier pause condition was fulfilled; the current goal is active. ENTRY.md was reread in full. The original strong subsystem ETH proposition remains unresolved. The resumed batch following `6acc3a1` has now been integrated into output/report.md.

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

## Active continuation

The central change is that conditional contraction now holds for the actual bath blocks, while the proposed uniform realized-coupling lower bound is false. Retain the distinction between quasimodes and exact eigenstates. Three agents have been restarted on distinct routes:

* `analytic_route`: exact eigenvalue response to a local bilinear source, including the gap between spectral rigidity and control of every derivative.
* `literature_route`: longer-time corrections to the multi-time CAR regime and whether they admit a controlled collision mechanism.
* `exceptional_state`: iid creation-noise exclusion on broader excitation sectors and the precise near-maximal-covariance regime it reaches. A subextensive Frobenius covariance bound is not by itself enough for the all-state orientation argument; orientation-criterion.md already gives a rank-two counterfamily.

No unchanged numerical check needs to be repeated. Commit only this unit, fetch and synchronize if there is no conflict. Other research units share the repository and have concurrent work. Keep the goal active: there is no new pause request or external blocker, and the original theorem is not solved.
