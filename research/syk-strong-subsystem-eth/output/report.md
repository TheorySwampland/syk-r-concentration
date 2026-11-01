# Research progress

Status: **the specified strong subsystem ETH proposition remains unresolved**. The exploration has established several positive results for the independent Gaussian quartic model and a sharp distinction between trace relaxation and operator-norm relaxation. All new derivations below have complete arguments in the linked records but await independent review.

The full [entry](../ENTRY.md), [input authority statement](../input/README.md), and [problem statement](../input/63-syk-strong-subsystem-eth.md) define the unchanged target: probability of a nonthermal fixed subsystem after taking the supremum over every exact positive-parity eigenstate in $[-1,1]$, along $N=8k+2$. None of the averaged, finite-time, or restricted-family statements below replaces that target.

## Uniform channel result

The exploration obtains a high-rank operator estimate at the resonant scale, now extended to the actual mixed cavity blocks. Let $T_\varepsilon=H_0+\varepsilon K$, $\varepsilon\in\{+1,-1\}$, be the quartic bath plus its independent physical quadratic term, let $\Sigma_3$ be conjugation averaged over all cubic Majorana monomials, and put $P^\varepsilon_{E,w}=\mathbf1_{\{|T_\varepsilon-E|\le w/\sqrt L\}}$. For every fixed $E_*<\infty$ and $w_0<\sqrt{48}$, there is a fixed $c>0$ such that, with failure probability at most $Ce^{-c'L}$,

$$
\boxed{\sup_{\varepsilon=\pm1}\sup_{|E|\le E_*,\,0\le w\le w_0}
\|\Sigma_3(P^\varepsilon_{E,w})\|\le1-c.}
$$

This controls every coherent source vector, including vectors chosen after observing the bath, in both parity directions. The [operator-channel proof](../work/operator-channel-route.md) uses a Stinespring isometry, nonzero orthogonal variance, a short-time operator-norm remainder, and a positive cosine majorant. The [mixed-block extension](../work/mixed-channel-gap.md) uses the exact [cross-variance cancellation](../work/mixed-channel-algebra.md) and direct commutator-column bounds; no local law or Jacobian theorem for a mixed ensemble is assumed. The constants are not optimized.

Two new estimates provide its input. The [quartic-square calculation](../work/quartic-square-channel.md) proves $\|\mathsf P_4(G^2)\|=O(L^{-1/2})$ with exponentially small failure after choosing a fixed constant. It gives the cubic-channel second transfer moment $48/L+o(L^{-1})$ uniformly in every central eigenspace. The [fourth-moment argument](../work/channel-fourth-moment.md) reconstructs the relevant Majorana commutators from the supplied Jacobian theorem and proves a $C(w)/L^2$ operator bound on every resonant source window. Convergence of the fourth moment to $7680$ is still unproved; [the exact remainder](../work/channel-fourth-algebra.md) is retained for continuation.

The channel is the conditional mean covariance of the independent cubic coupling. Its strict contraction does **not** imply a lower singular-value bound for a realized cubic matrix. The proposed uniform positive lower bound on resonant windows is now proved false for this same independent quartic/cubic ensemble, as described next.

## Realized-coupling obstruction

Let $G_L$ be the normalized pure quartic bath, let $C_L$ be the independent normalized complex cubic map, and let $P_{E,w}=\mathbf1_{|G_L-E|\le w/\sqrt L}$. For every fixed $w>0$ and every bounded open central interval $J$,

$$
\boxed{\inf_{\substack{E\in J\\\operatorname{rank}P_{E,w}>0}}
s_{\min}(C_L|_{\operatorname{Ran}P_{E,w}})
\xrightarrow{\Pr}0.}
$$

The [cubic dynamical theorem](../work/cubic-dynamical-compression.md) first gives near-kernel vectors for every fixed-time positive intensity average inside a fixed central bath interval. The [positive energy-filter argument](../work/resonant-kernel-obstruction.md) places such a vector in a resonant window. The order of limits keeps the averaging time fixed before taking $L\to\infty$. Gaussian concentration also permits the bad window center to be selected from the bath alone, independently of the cubic draw. This is an infimum-over-centers theorem, not a statement about every predetermined center.

A diagonal shrinking-width choice and independence of the quadratic term give positive-parity vectors $\psi_N$ with an exactly pure first mode and energy centers in the interior of the prescribed band such that

$$
\|(H_N-e_N)\psi_N\|=o_{\Pr}(N^{-1/2}),
\qquad \langle\psi_N,Z_1\psi_N\rangle=1.
$$

Projection into the exact central band preserves the residual order and yields polarization $1-o_{\Pr}(N^{-1})$. The same construction disproves a uniform $\kappa/L$ lower bound for $(A_{\rm b}-e)^2+(\beta/L)C_L^\dagger C_L$, for every fixed $\kappa,\beta>0$, and supplies near-kernel vectors in actual mixed bath windows. These are coherent quasimodes. Their residual is not controlled relative to microscopic spacings, so none is a counterexample to the exact eigenstate assertion.

The [subsystem extension](../work/subsystem-quasimode.md) permits every fixed $m$, and a sufficiently slowly increasing $m_N\to\infty$. The [multiplicity argument](../work/quasimode-multiplicity.md) strengthens existence to a whole subspace $\mathcal U_N$ at one common central energy:

$$
\mathcal U_N\subset |0^m\rangle\otimes\mathcal H_{\mathrm{bath},+},
\quad \|(H_N-e_N)|_{\mathcal U_N}\|=o(N^{-1/2}),
\quad \log\dim\mathcal U_N=\frac{\log2}{2}N-o(N),
$$

on events of probability tending to one. Projection into the exact central band preserves its dimension, and every normalized vector in the image has subsystem trace discrepancy $2(1-2^{-m})-o(N^{-1})$. For each fixed residual coefficient $r>0$, the unprojected dimension can be at least $c_{m,r,J}D_N/\sqrt N$ with residual at most $r/\sqrt N$. The vanishing-residual and growing-subsystem versions use a nonquantitative diagonal choice. Even this exponential multiplicity does not force an exact energy eigenvector to lie in the polarized subspace.

## Strongest dynamical result

Let $A=i\gamma_1\gamma_2=-Z_1$, let $\Pi$ be the positive-parity projector onto the prescribed central band, and set

$$
A_T=\frac1T\int_0^T e^{itH_N}Ae^{-itH_N}\,dt,
\qquad T_N=a\sqrt N\log\log N
$$

for a sufficiently small fixed $a>0$. The new arguments give the simultaneous conclusions

$$
\boxed{
\mathbb E\tau_+(A_{T_N}^2)
=O((\log\log N)^{-1/2})\longrightarrow0,
\qquad
\|\Pi A_{T_N}\Pi\|\xrightarrow{\Pr}1.
}
$$

The first statement is genuine annealed relaxation of a positive time-average moment for static Gaussian disorder. The second states that nearly fully polarized coherent vectors survive inside the central band at those same times. They are superpositions of energy eigenstates, so this is **not** a counterexample to strong diagonal ETH.

The [two-point dynamical proof](../work/dynamical-limit.md) derives the local Liouvillian limit $\mu^{*s}$ for a fixed degree-$s$ Clifford observable. Its single-root measure satisfies

$$
m_\mu(z)=-\frac1{z+16m_{\mu^{*3}}(z)},
\qquad
\sup_x\mu^{*s}([x-\eta,x+\eta])\le(20/16)^{1/4}\sqrt\eta.
$$

An explicit rooted-moment error and analytic propagation give the slowly growing-time estimate. A positive averaged transition-weight bound follows in $|E_i-E_j|\le1/(\sqrt N\log\log N)$. This averages over both source and target eigenstates. The [source comparison](../work/dynamical-source.md) distinguishes the derived convergence argument from previously formal large-$N$ equations.

The [multi-time proof](../work/multitime-route.md) establishes scalar CAR in annealed Hilbert–Schmidt norm, with error
$\delta_N(t)\le C\exp[-c\log N\,e^{-Ct}]$.
The resulting $2p$th time-average moment has error at most $3(4p-1)!!\delta_N(t)$ relative to a weighted Rademacher law $\sum_j\lambda_j(t)\varepsilon_j$, where $\lambda_j\ge0$ and $\sum_j\lambda_j=1$. Its variance decays while its support reaches both $-1$ and $1$. A smooth central-energy cutoff and trace concentration transfer that norm conclusion to the exact band and parity sector.

Consequently, the positive finite-time moment criterion cannot prove strong ETH at these times, regardless of the chosen moment order: its trace includes the nearly polarized coherent vectors. Longer times or a genuinely energy-diagonal mechanism are required. The available increasing-word control remains far below the $p\asymp N/\log N$ range originally sought.

The [longer-time correction analysis](../work/long-time-correction.md) proves a separate extension for distinct Majorana flavors. The supplied Jacobian event gives an all-time Clifford-degree bound, hence an off-flavor anticommutator mean square of at most $e^{2\kappa_N|t-u|}/(N-1)+O(e^{-N})$, where physical time is used and $\kappa_N\to266$. This tends to zero through a sufficiently small constant times $\log N$. It does not extend the full scalar-CAR endpoint theorem: the exact remaining same-flavor term is the two-root factorization error $b_N(t)-c_N(t)^2$. A new scalar covariance limit is optional because the finite-$N$ covariance already defines a positive time kernel. The same record computes a nonzero $p^2/N$ correction at fourth order in time and distinguishes its verified Taylor coefficients from an unproved kinetic ladder closure.

## Exclusion of a concrete exceptional-state mechanism

The full independent quartic law supplies a restriction absent from the correlated countermodel. With probability at least $1-\exp(-cN^2\log N)$, uniformly over every disorder-dependent Bogoliubov frame and every normalized state in its vacuum-plus-two-excitation sector,

$$
\inf_{E\in\mathbb R}\|(H_N-E)\psi\|^2
\ge1-C\sqrt{\frac{\log N}{N}}.
$$

For Gaussian vacua alone, the error improves to $C\sqrt{\log N}/N$. Thus none of these optimized states can be an exact eigenvector or an $o(1)$-residual quasimode in the variance-one normalization.

A second result permits an arbitrary entangled bath. If $k^3\ge CN\log N$, then uniformly over states with $k$ exactly pure optimized fermionic modes,

$$
\inf_E\|(H_N-E)\psi\|^2
\ge\frac{8\binom k4}{\binom N4}
$$

with failure probability at most $\exp(-ck^4)$. The [complete exclusion proof](../work/exceptional-state-route.md) uses independent four-creation coefficients and nets over fermionic frames, without a bath-state net.

These are actual iid-ensemble results. They do not exclude a state with only a fixed nonzero local polarization and an exponentially large excitation-space support.

The [localized virial extension](../work/low-excitation-virial.md) now allows arbitrary tails outside a low-excitation sector. Let $\mathcal N_R$ be quasiparticle number in any optimized orthogonal Majorana frame. With failure at most $C\exp(-cN^2\log N)$, every exact eigenstate at every energy obeys

$$
\langle\psi,\mathbf1_{\mathcal N_R\le r}\psi\rangle
\le C\left(\frac{r+24}{cN^{1/3}+24}\right)^\alpha,
\qquad 0\le r\le cN^{1/3},
$$

uniformly in $R$. In particular, its minimum mean excitation is at least $cN^{1/3}$, and its maximum squared overlap with any fermionic Gaussian vacuum is at most $CN^{-\alpha/3}$. Its total squared bilinear covariance is therefore at most $N/2-cN^{1/3}$. This is a growing deficit from the Gaussian maximum, not subextensive covariance. The proof uses a positive creation commutator and a number cutoff whose boundary only probes a fixed-width excitation layer. Degree-six contraction terms limit the current cutoff to order $N^{1/3}$.

## Cavity result

The one-mode block decomposition is

$$
H_+=\begin{pmatrix}A_{\rm b}&B\\B^\dagger&D_{\rm b}\end{pmatrix},
\qquad
A_{\rm b}=(H_0+K)_+,\quad D_{\rm b}=(H_0-K)_-.
$$

Here the quartic bath $H_0$, quadratic $K$, and two cubic coefficient families in $B$ are independent. For a full eigenvector $(u,v)$, the one-mode defect is $|\|u\|^2-\|v\|^2|$.

| Result | Scope | Record |
| --- | --- | --- |
| One-mode removal is $O_{\Pr}(N^{-1/2})$ in physical operator norm. | This is much larger than microscopic spacings and gives no eigenvector perturbation bound. | [Cavity route](../work/cavity-route.md) |
| The normalized complex cubic coupling has squared-singular-value law $\frac12\delta_0+\frac12\delta_2$ and bounded operator norm. | Its covariance channel preserves low Clifford degrees; it cannot be replaced by an independent-entry matrix. | [Cubic coupling](../work/cubic-coupling.md) |
| Every independent bath eigenbasis vector has total physical coupling strength $v_N(1+O_{\Pr}(N^{-1/4}))$, simultaneously, where $v_N=8(N-4)/(N(N-1))$. | The full eigenvector components depend on the coupling and are not independent test vectors. | [Frame concentration](../work/cubic-frame-concentration.md) |
| Restricted isometry holds for every coherent combination of up to $c\sqrt N$ bath eigenvectors, with distortion at most $1/2$. | Nearly dark vectors retain fixed mass outside every such approximation; resonant windows are exponentially larger. | [Exceptional coherent direction](../work/resonant-exception.md) |
| Every eigenvector of both actual diagonal bath blocks has mass $\frac12+O_{\Pr}((\log N/N)^{1/4})$ in each exact cubic sign branch. | This uses growing-moment defect-rank bounds and the supplied random-spin delocalization argument; it does not extend to all coherent window vectors. | [Spectral flattening](../work/cubic-spectral-flattening.md) |
| A fixed positive fraction of dark-to-bright bath singular channels have amplitude at least $c/\sqrt N$, with high probability. | Exceptional weak directions are still allowed. | [Transport proof](../work/cubic-dark-transport.md) |
| For every fixed interval $I$, $L\tau_\sigma([G,W]^\dagger\mathbf1_I(G)[G,W])\to96\int_I\rho_G$ in probability. | This places positive trace-weighted transport in central energies, but does not control each eigenstate or shrinking windows. | [Central transport](../work/resonant-transport.md) |
| Every fixed positive-mass bath window retains a half-zero, half-two normalized coupling compression law. | Coarse energy restriction does not eliminate coherent weak-coupling directions. | [Coarse joint law](../work/coarse-joint-law.md) |

The exact energy-transfer variance is $48/N+O(N^{-2})$. The self-energy identity shows that smoothing at $\eta\sqrt N\to\infty$ loses the block-mass signal, including at the supplied scalar local law's resolution.

For a narrow bath projection $P$ and normalized cubic map $C$, the exact covariance is
$\mathbb E[(P(C^\dagger C-I)P)^2]=P\Sigma_3^2(P)P$.
The channel theorem makes this covariance at most $(1-c)P$ for both actual mixed bath blocks. Nevertheless, the realized high-rank compression has near-kernel vectors in some such windows. The [correlated-Gaussian comparison analysis](../work/gaussian-compression-source.md) explains why the available general singular-value theorem was ineffective; the new obstruction shows that its hoped-for uniform positive conclusion was itself false here. Information specific to the exact full eigenvalue equation is required.

## Exact diagonal constraint

For every fixed ordered positive-parity eigenvalue index, the bilinear diagonal $a_j(J)=\langle\psi_j,i\gamma_1\gamma_2\psi_j\rangle$ has Gaussian Wiener-chaos rank at least $p=(N-2)/4$. For correlated Gaussian disorders $J_\rho=\rho J+\sqrt{1-\rho^2}J'$,

$$
0\le\mathbb E[a_j(J)a_j(J_\rho)]
\le\rho^p\mathbb E a_j(J)^2.
$$

This is a microscopic statement about exact eigenstates, obtained from the antiunitary complementary-support sign character. It forces disorder sensitivity on Gaussian time scale $N^{-1}$, but does not bound the amplitude. The [dephasing record](../work/hyperpfaffian-dephasing.md) also computes the first allowed hyperpfaffian moment exactly and shows why polynomial cancellation and a small averaged diagonal square can still permit a unit diagonal spike. The actual random orthogonal-polynomial norm and the remaining dephasing tail are not replaced by a Hermite approximation.

The [quartic-disorder flow calculation](../work/diagonal-noise-flow.md) gives a second uniform constraint. Writing $c_{jk}=\binom N4^{-1}\sum_I|\langle\psi_k,\Gamma_I\psi_j\rangle|^2$, every exact central eigenstate satisfies, with failure at most $Ce^{-cN}$,

$$
\sum_{k\ne j}\frac{c_{jk}}{(E_j-E_k)^2}
\ge\frac N{64}(1-O(N^{-1/2})).
$$

Moreover, a positive fraction of its quartic-noise transition weight lies on at least order $N^2$ eigenstates within an $O(N^{-1/2})$ energy window. The proof combines the deterministic transition-frame bound with the uniform noise energy-transfer variance $64/N+O(N^{-3/2})$. The exact stochastic generator retains coherent drift terms and inverse-gap boundary terms; it does not close into a positive eigenvector averaging flow. Fast eigenprojector motion alone gives no local-amplitude bound.

The [local-source theorem](../work/local-source-spectral-flow.md) gives uniform information about all ordered eigenvalues themselves. For every fixed nontrivial even local Clifford observable $A$ and fixed $h_0<\infty$, with failure at most $Ce^{-cN}$,

$$
\sup_{|t|\le h_0}\max_j
|\lambda_j(H+tA)-\lambda_j(H-tA)|\le CN^{-3/4}.
$$

An incident quartic coefficient block factors into a cubic sum with Gaussian Lipschitz constant $CN^{-5/4}$; the antiunitary sign action centers the source-odd response conditionally, and concentration absorbs the exponential eigenvalue count. Symmetric secant slopes at $t\asymp N^{-1/2}$ are consequently $O_{\Pr}(N^{-1/4})$. The desired local diagonals are the exact derivatives at zero. The [source-curvature identity](../work/source-curvature.md) retains the integrated source-odd curvature needed to pass from secants to derivatives, including its microscopic gap denominators. That remainder remains uncontrolled.

## Supporting result

| Finding | Consequence and limit | Record |
| --- | --- | --- |
| The selected parity block has simple spectrum almost surely. | Accidental degeneracy is not the obstacle. The supplied global law also makes the empty-band probability vanish. | [Obstruction route](../work/obstruction-route.md) |
| Each deterministic eigenvalue index has expected squared fixed-subsystem defect $O_m(N^{-1})$. | The fraction of bad band eigenstates vanishes, but their number may remain exponential. | [Weak subsystem theorem](../work/literature-route.md) |
| For a fixed local quartic $\Gamma_S$ and fixed admissible spectral test $f$, $\sqrt{\binom N4}\tau_+(\Gamma_Sf(H))-J_S\int xf(x)\rho_G(x)\,dx\to0$ in $L^2$. | An asymmetric subwindow gives $\Delta_{N,m}\ne o_{\Pr}(N^{-2})$ for $m\ge2$, compatible with the target convergence. | [Spectral coefficient](../work/spectral-coefficient.md) |
| Degree-$2\bmod4$ spectral coefficients have exact low-moment cancellation. | Signed mesoscopic averages can be extremely small without controlling individual diagonals. | [Spectral coefficient](../work/spectral-coefficient.md) |
| The quadratic control satisfies $\Delta^{(2)}_{N,1}\to1/2$ in probability. | Rotation invariance and rank-one delocalization alone cannot prove the quartic claim. | [Quadratic control](../work/obstruction-route.md) |
| The projected bilinear Liouvillian square is $\lambda_2(I+O_{\Pr}(N^{-1/2}))$. | A correlated quartic ensemble has the same near-isometry and a polarized central Gaussian eigenstate; positivity alone does not close the hierarchy. | [Analytic route](../work/analytic-route.md), [countermodel](../work/positivity-route.md) |
| The degree-six double-commutator remainder remains order one relative to its mean. | A one-step replacement by the Gaussian mean is invalid. | [Double commutator](../work/double-commutator.md) |
| Exact finite-observable, high-moment, positive-resolvent, and covariance-covering criteria are available. | Their sufficient estimates have not been proved at the required scale. | [Moment interface](../work/moment-interface.md), [orientation criterion](../work/orientation-criterion.md) |

The [entropy source constraint](../work/entanglement-rate-obstruction.md), [uniform commutator bound](../work/time-moment-route.md), and [operator-growth source assessment](../work/operator-growth-source.md) record additional useful limits. None is being promoted to an all-eigenstate theorem.

## Numerical evidence

Exact diagonalization followed the specified normalization, positive parity, central band, and trace norm without a factor $1/2$.

| Quartic size | Disorder sample count | Worst one-mode defect | Worst two-mode defect | Largest central-eigenstate covariance norm |
| --- | --- | --- | --- | --- |
| $N=18$ | 10 | Mean $0.1920$, range $0.1552$–$0.2404$ | Mean $0.2862$, range $0.2570$–$0.3005$ | Mean $0.5466$ |
| $N=26$ | 1 | $0.0652819$ | $0.0886394$ | $0.2003217$ |

The [numerical record](../work/numerical-route.md) specifies implementation checks, seeds, data, and limitations, including the exceptional five-mode covariance geometry at $N=10$. A [time-average probe](../work/time-average-route.md) separates the quartic and quadratic samples at $N=18$; it cannot establish a large-$N$ decay rate.

The [resonant-window probe](../work/resonant-probe.md) finds minimum normalized coupling $0.557$ at $N=18$ and $0.508$ at $N=26$ across the tested windows of width $N^{-1/2}$. At these sizes there is no singular gap separating the two cubic halves, and that window width is only about one fifth of the exact ensemble RMS transfer scale. The data do not determine the asymptotic window geometry or rare-disorder behavior.

## Remaining target

The band contains $D\asymp\exp((\log2)N/2)$ eigenstates. The weak diagonal bound cannot absorb this count, while the new multi-time result proves that finite-time positive moments at $T=a\sqrt N\log\log N$ still include nearly polarized coherent vectors. Simply increasing the moment order at those times cannot fix the method.

The current continuation focuses on exact-eigenstate mechanisms:

* Control the exact energy-diagonal part, or prove two-root factorization at logarithmic physical times to accompany the new off-flavor bound. The finite-$N$ covariance kernel suffices for a possible extension of the endpoint argument. Any high-moment continuation must retain the explicit nonleading corrections; no kinetic closure is yet proved.
* Use the exact block eigenvalue equation, local-source spectral response, or correlated-disorder evolution to constrain full eigenvectors without assuming uniform realized-coupling invertibility. That proposed window bound is false. The new uniform source secant estimate leaves its source-odd curvature remainder; the disorder-flow formula leaves coherent drift and microscopic denominators. Neither is replaced by isotropic matrix noise.
* Extend the new positive creation commutator beyond excitation number of order $N^{1/3}$ by improving the degree-six contraction estimates. The localized virial theorem already handles arbitrary high-excitation tails. A small total bilinear covariance alone would still not imply the all-state orientation criterion.

The iid exceptional-state exclusions rule out concrete low-complexity mechanisms, but a fixed local defect does not imply low quasiparticle complexity or many exactly pure modes. No proof or counterexample for the original probability-after-eigenstate-supremum assertion has been obtained.

The [pause handoff](handoff.md) records the earlier requested quota pause. The goal was subsequently resumed; the [resumed-batch record](../work/resumed-batch-handoff.md) records the completed continuation and the active research direction.
