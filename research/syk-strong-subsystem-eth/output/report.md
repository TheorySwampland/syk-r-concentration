# Research progress

Status: **the specified quartic strong subsystem ETH proposition remains unresolved**. Three exploration batches give a slowly growing-time annealed relaxation estimate, positive transport results for the actual independent quartic bath, and several exact reductions and obstructions. Exceptional coherent eigenstates remain uncontrolled. The new derivations have not received independent review.

The complete [entry](../ENTRY.md), [input authority statement](../input/README.md), and [problem statement](../input/63-syk-strong-subsystem-eth.md) were read before starting. The task is to decide the stated probability-after-supremum assertion, with the exact normalization, positive-parity sector, subsequence $N=8k+2$, band $[-1,1]$, and fixed first $m$ modes. None of the weaker results below is being substituted for that goal.

## Current advance

The third batch obtains actual relaxation and transport estimates, while keeping their averaging and resolution limits explicit.

* **A positive time-average moment decays.** For a fixed even local Clifford observable $A$, let $A_T=T^{-1}\int_0^T e^{itH_N}Ae^{-itH_N}\,dt$. A complete rooted-moment argument gives, for a sufficiently small constant $c_s>0$ depending on its degree,

    $$
    \mathbb E\tau_+(A_{T_N}^2)
    =O_s((\log\log N)^{-1/2}),
    \qquad T_N=c_s\sqrt N\log\log N.
    $$

    The proof identifies the limiting local Liouvillian measure $\mu^{*s}$, derives its global Dyson equation $m_\mu(z)=-[z+16m_{\mu^{*3}}(z)]^{-1}$, bounds its interval masses by $C\sqrt\eta$, and propagates an explicit finite-$N$ moment error through a bounded analytic strip. It uses static Gaussian disorder. The resulting time scale is a slow asymptotic statement, not a practical finite-size rate. See [dynamical limit](../work/dynamical-limit.md) and its [source comparison](../work/dynamical-source.md).
* **Positive spectral transition weight is controlled below the resonant scale.** The same estimate bounds $D^{-1}\sum_{ij}|A_{ij}|^2$ in the strip $|E_i-E_j|\le1/(\sqrt N\,t_N)$ by $O_s((\log\log N)^{-1/2})$ in disorder expectation, where $t_N=c_s\log\log N$. This is a positive average over source and target states; it is not a bound for an individual row or coherent vector. Although the second-moment estimate also bounds every higher even moment, its $2p$th root is ineffective at $p\asymp N/\log N$.
* **The independent bath transports a macroscopic set of weakly coupled directions.** With $W=(i/2)[Q_x,Q_y]$, a fixed positive fraction of singular channels between its separated branches have amplitude at least $c/\sqrt N$, with probability tending to one. In addition, for every fixed interval $I$, the variance-one quartic bath $G$ on $L=N-2$ Majoranas obeys

    $$
    L\tau_\sigma([G,W]^\dagger\mathbf1_I(G)[G,W])
    \xrightarrow{\Pr}96\int_I\rho_G(x)\,dx.
    $$

    Thus transport is present in the central band, rather than only outside it. These statements permit exceptional weak channels and do not resolve shrinking energy windows. See [resonant transport](../work/resonant-transport.md) and its [singular-channel proof](../work/cubic-dark-transport.md).
* **Coarse spectral mixing has a different limit.** The joint fixed-moment law of the bath and two cubic couplings is a classical Gaussian variable commuting with two independent Clifford generators. In every fixed positive-mass bath window, the normalized coupling compression retains the half-zero, half-two limiting law. Thus uniform total strength of individual bath eigenvectors does not imply uniform strength of their coherent combinations, even after a coarse energy restriction. The [coarse joint law](../work/coarse-joint-law.md) explicitly excludes windows shrinking at scale $N^{-1/2}$.

The new [resonant numerical probe](../work/resonant-probe.md) finds minimum normalized coupling $0.557$ at $N=18$ and $0.508$ at $N=26$ across the tested windows of width $N^{-1/2}$. These sizes have no singular gap separating the two cubic branches; that window width is only about one fifth of their exact ensemble RMS transfer scale. The calculation supports studying restricted coupling but does not determine the asymptotic window geometry.

## Cavity result

The second batch pursued the previously proposed positivity and one-mode covariance routes. It yields the following more specific picture.

* **Uniform total coupling is established.** In any eigenbasis of the diagonal bath blocks, independent of the cubic coupling $B$, every basis vector has total coupling strength $\|B\phi_j\|^2=(8/N)(1+O_{\Pr}(N^{-1/4}))$, uniformly over the exponential number of bath eigenvectors. The precise mean is $8(N-4)/(N(N-1))$. The proof extends the supplied fermionic reduced-density-matrix estimate to odd degree three and uses Gaussian quadratic-form concentration strong enough for the union bound. This is a positive interaction-dependent estimate, but the bath components of the full eigenvectors depend on $B$ and need not be individual bath eigenvectors. See [cubic frame concentration](../work/cubic-frame-concentration.md).
* **The coupling has coherent directions with almost zero strength.** For independent variance-one cubic operators $Q_x,Q_y$, the squared-singular-value measure of $Q_x+iQ_y$ tends to $\tfrac12\delta_0+\tfrac12\delta_4$. Its operator norm remains bounded in probability. This is consistent with the preceding entrywise result: the weakly coupled directions are coherent superpositions in an independent basis. The exact covariance channel preserves low-degree bath operators to leading order and is not a scalar trace map. See [cubic coupling](../work/cubic-coupling.md).
* **The relevant energy scale is now explicit.** Removing one mode changes $H$ by $O_{\Pr}(N^{-1/2})$ in physical operator norm. The ratio of the averaged second energy-transfer moment to averaged total cubic coupling weight is $48/N+O(N^{-2})$. The exact self-energy identity shows that its smoothed block-mass signal vanishes when $\eta\sqrt N\to\infty$, including the supplied local law's resolution. A law at the resonant scale, followed by uniform control of the coupled eigenvectors, is needed; a scalar law above that scale cannot recover the block masses. See [cavity route](../work/cavity-route.md).
* **Near-isometry plus state positivity is insufficient.** A correlated Gaussian quartic countermodel has the same asymptotic bilinear near-isometry, simple positive-parity spectrum, and an exactly polarized vacuum eigenstate at zero energy. It even has exact Wick factorization in that state. This is not the independent-coupling ensemble in the problem, but it rules out an implication using only the established near-isometry and pure-state constraints. See [positivity route](../work/positivity-route.md).

The [time-moment route](../work/time-moment-route.md) gives an explicit Gaussian nested-commutator bound for every moment and expansion order, and compares it with the stronger short-time Jacobian regularity in the supplied fast-mixing paper. Those bounds alone do not give long-time attenuation; the third batch's rooted resummation supplies a separate second-moment result. The [operator-growth source record](../work/operator-growth-source.md) distinguishes existing upper bounds on growth from decay.

## Initial result

| Finding | Status and relevance | Record |
| --- | --- | --- |
| Almost-sure simplicity of the selected parity block | Complete elementary discriminant argument. Accidental degeneracy is not an obstruction on the specified subsequence. | [Obstruction route](../work/obstruction-route.md) |
| Quantitative weak subsystem ETH | For every deterministic eigenvalue index, the expected squared subsystem defect is $O_m(N^{-1})$. The fraction of bad central-band states tends to zero in probability. This still allows exponentially many exceptions. | [Literature route](../work/literature-route.md) |
| Smoothed microcanonical local thermalization | A high-rank signed resolvent observable obeys a Gaussian tail with exponent of order $\binom N4\eta^4t^2$. Combined with the supplied local law, this controls local marginals of spectral mixtures at mesoscopic resolution. | [Literature route](../work/literature-route.md) |
| Leading local quartic spectral signal | For a fixed admissible spectral test $f$, including a fixed interval indicator, $\sqrt{\binom N4}\,\tau_+(\Gamma_Af(H))-J_A\int xf(x)\rho_G(x)\,dx\to0$ in disorder $L^2$. It implies $\Delta_{N,m}\ne o_{\Pr}(N^{-2})$ for $m\ge2$. This is a rate obstruction, not a counterexample to convergence. | [Spectral coefficient](../work/spectral-coefficient.md) |
| Exact low-moment cancellation for bilinears | More generally, if $s\equiv2\pmod4$, then $\tau_+(\Gamma_SH^r)=0$ for $4r<N-s$. A norm bound converts this to exponentially small signed mesoscopic resolvent coefficients. It still allows cancellation among eigenstates. | [Spectral coefficient](../work/spectral-coefficient.md) |
| Broad-band compression is maximally nonthermal | With probability tending to one, $\|\Pi_{[-1,1]}Z_1\Pi_{[-1,1]}\|=1$ exactly: the band has more than half the sector dimension. Polarized quasimodes extend the obstruction to suitable windows of width much greater than $N^{-1/2}$. These vectors are superpositions of energy eigenstates. | [Obstruction route](../work/obstruction-route.md), [time-average route](../work/time-average-route.md) |
| Sharp quadratic control | For the separately defined $q=2$ ensemble, the worst central-band one-mode defect tends to $1/2$ in probability. Rotation invariance and fixed-direction delocalization therefore cannot supply the missing quartic mechanism. | [Obstruction route](../work/obstruction-route.md) |
| Coercivity on quadratic observables | The coefficient-space operator $P_2[H,[H,\cdot]]P_2$ equals $\lambda_2(I+O_{\Pr}(N^{-1/2}))$, where $\lambda_2=32(N-4)/(N(N-1))$, with exponentially small failure in $N^2$. In particular, no nonzero quadratic observable is conserved with high probability. | [Analytic route](../work/analytic-route.md) |
| Higher-degree leakage prevents a one-step commutator proof | For a fixed bilinear, the degree-six remainder has normalized mean squared size asymptotic to $(5/2)\lambda_2^2$. Replacing the entire double commutator by its disorder mean is invalid. An exact conditioned quartic example has a polarized central eigenstate despite no quadratic conserved charge. | [Double commutator](../work/double-commutator.md), [analytic route](../work/analytic-route.md) |
| Exact sufficient criteria for the strong target | A finite family of even local Clifford observables suffices. Finite-time moments of order comparable to $N/\log N$, or an appropriately strong positive two-resolvent estimate, would control the exponential eigenstate count. Neither estimate has been proved. | [Moment interface](../work/moment-interface.md) |
| A weaker geometric route for one mode | A subexponential covering number of the eigenstate covariance family in operator norm suffices. Uniform covariance Frobenius norm $o(\sqrt N)$ alone does not: an explicit spin-invariant nonquartic countermodel fails strong ETH despite bounded Frobenius norms. | [Orientation criterion](../work/orientation-criterion.md) |

The supplied global law already makes the empty-band failure probability tend to zero. The unresolved issue is the maximum over individual eigenstates, rather than the existence of a populated central band or a choice of eigenbasis.

The spectral-coefficient theorem gives a particularly concrete restriction on any eventual upper bound. For a fixed interval $I\subset[1/2,1]$, write $\mu_I=\mathbb E[Z\mid Z\in I]>0$ for a standard Gaussian $Z$. For every $m\ge2$ and every $t>0$,

$$
\liminf_{N\to\infty}\Pr\!\left[\sqrt{\binom N4}\,\Delta_{N,m}>t\right]
\ge\Pr(|\mu_IZ|>t).
$$

Thus a uniform exponentially small full defect would be the wrong target. An exponentially small fluctuating component could only be sought after retaining the polynomial energy- and disorder-dependent contribution. The symmetric whole-band spectral average cancels this leading contribution, which is another reason that thermalization of that mixture alone does not decide strong ETH.

## Numerical evidence

Exact diagonalization used the positive-parity block and checked the Jordan–Wigner implementation, Hermiticity, normalization, and the observable convention. The [numerical record](../work/numerical-route.md) specifies the checks actually applied to each data batch, including the limitation of the $N=26$ batch. The code, seed, library version, and machine-readable output are retained in the unit.

| Quartic size | Disorder sample count | Worst one-mode distance | Worst two-mode distance | Largest central-eigenstate covariance norm |
| --- | --- | --- | --- | --- |
| $N=18$ | 10 | Mean $0.1920$, range $0.1552$–$0.2404$ | Mean $0.2862$, range $0.2570$–$0.3005$ | Mean $0.5466$ |
| $N=26$ | 1 | $0.0652819$ | $0.0886394$ | $0.2003217$ |

The $N=26$ sample contains $2579$ central-band states in a sector of dimension $4096$. These results support the target and suggest suppression of the full covariance norm as a stronger route to the $m=1$ case. One sample at the largest size cannot support a rate or a rare-disorder conclusion. The exceptional $N=10$ covariance norm of one has a separate five-mode kinematic explanation in the numerical record.

A targeted finite-time calculation at $N=18$ gives

$$
\left\|\Pi\left(\frac1T\int_0^T e^{itH}Z_1e^{-itH}\,dt\right)\Pi\right\|
=0.4806\quad(q=4),\qquad 0.7931\quad(q=2)
$$

at $T=8\sqrt N$. This distinguishes the two samples before typical neighboring levels are resolved. It does not establish a polynomial relaxation scale in the large-$N$ limit. The [time-average record](../work/time-average-route.md) retains the full comparison and high moments.

## Remaining obstacle

The available weak diagonal bound costs $O(N^{-1})$ per deterministic eigenstate, while the band contains $D\asymp\exp((\log2)N/2)$ eigenstates. A union bound therefore fails. The new dynamical estimate controls a positive trace average, but not the moment-order dependence needed to absorb this exponential count. Rank-one delocalization concerns a different observable class, signed spectral traces allow cancellation, and the whole-band operator norm is exactly obstructed by dimension counting.

The stationary equation couples degree two to degree six with no small coefficient after inversion. The second batch proves that even the full near-isometry statement together with state positivity cannot close this equation by itself. A norm-controlled elimination must retain additional information about the independent Gaussian coupling law. The cavity formulation exposes the same issue through coherent, nearly dark cubic-coupling directions selected jointly with the bath Hamiltonian.

## Continuation

The first continuation is to strengthen positive-fraction bath transport into control of exceptional coherent directions inside an energy strip of width $N^{-1/2}$. Uniform total strength in an independent basis and nonzero central transport are proved; their conjunction still does not bound the components selected by the full eigenvalue equation. This could provide a route to the one-mode case, although resolving this scale alone would not yet prove the final eigenstate supremum.

The second continuation starts from the now-established two-point rooted expansion and seeks positive multi-time moments with useful dependence on $p\asymp N/\log N$. The present limiting measure and slow-time propagation do not control those high moments or the operator norm of the time average. Nonleading overlap graphs can no longer be discarded at that moment order. Extending a one-resolvent law by summing coordinates or replacing signed averages with maxima would not address this gap.

All statements above keep the fixed quartic ensemble and the original supremum as the final target. No proof or counterexample for that target has been obtained.
