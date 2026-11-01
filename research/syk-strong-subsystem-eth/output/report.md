# Research progress

Status: **the specified strong subsystem ETH proposition remains unresolved**. The exploration has established several positive results for the independent Gaussian quartic model and a sharp distinction between trace relaxation and operator-norm relaxation. All new derivations below have complete arguments in the linked records but await independent review.

The full [entry](../ENTRY.md), [input authority statement](../input/README.md), and [problem statement](../input/63-syk-strong-subsystem-eth.md) define the unchanged target: probability of a nonthermal fixed subsystem after taking the supremum over every exact positive-parity eigenstate in $[-1,1]$, along $N=8k+2$. None of the averaged, finite-time, or restricted-family statements below replaces that target.

## Uniform channel result

The latest batch obtains a genuinely high-rank operator estimate at the resonant scale. Let $G$ be variance-one quartic SYK on $L$ bath Majoranas, let $\Sigma_3$ be conjugation averaged over all cubic Majorana monomials, and put $P_{E,w}=\mathbf1_{\{|G-E|\le w/\sqrt L\}}$. For every fixed $E_*<\infty$ and $w_0<\sqrt{48}$, there is a fixed $c>0$ such that, with probability tending to one,

$$
\boxed{\sup_{|E|\le E_*,\,0\le w\le w_0}
\|\Sigma_3(P_{E,w})\|\le1-c.}
$$

This controls every coherent source vector, including vectors chosen after observing the bath, in both parity directions. The [operator-channel proof](../work/operator-channel-route.md) uses a Stinespring isometry, nonzero orthogonal variance, a short-time operator-norm remainder, and a positive cosine majorant. The constants are not optimized.

Two new estimates provide its input. The [quartic-square calculation](../work/quartic-square-channel.md) proves $\|\mathsf P_4(G^2)\|=O(L^{-1/2})$ with exponentially small failure after choosing a fixed constant. It gives the cubic-channel second transfer moment $48/L+o(L^{-1})$ uniformly in every central eigenspace. The [fourth-moment argument](../work/channel-fourth-moment.md) reconstructs the relevant Majorana commutators from the supplied Jacobian theorem and proves a $C(w)/L^2$ operator bound on every resonant source window. Convergence of the fourth moment to $7680$ is still unproved; [the exact remainder](../work/channel-fourth-algebra.md) is retained for continuation.

The channel is the conditional mean covariance of the independent cubic coupling. Its strict contraction does **not** imply a lower singular-value bound for a realized cubic matrix. That distinction remains the immediate gap between this result and eigenvector mass balance.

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
The new channel theorem makes this covariance at most $(1-c)P$ for the stated pure-quartic bath windows. No adequate lower bound for the realized high-rank compression has been obtained. The [correlated-Gaussian comparison analysis](../work/gaussian-compression-source.md) explains why small fixed-direction variances do not make the available singular-value theorem effective. The new theorem is for the pure quartic bath; extending its full uniform conclusion to the actual mixed diagonal cavity blocks is also a separate step.

## Exact diagonal constraint

For every fixed ordered positive-parity eigenvalue index, the bilinear diagonal $a_j(J)=\langle\psi_j,i\gamma_1\gamma_2\psi_j\rangle$ has Gaussian Wiener-chaos rank at least $p=(N-2)/4$. For correlated Gaussian disorders $J_\rho=\rho J+\sqrt{1-\rho^2}J'$,

$$
0\le\mathbb E[a_j(J)a_j(J_\rho)]
\le\rho^p\mathbb E a_j(J)^2.
$$

This is a microscopic statement about exact eigenstates, obtained from the antiunitary complementary-support sign character. It forces disorder sensitivity on Gaussian time scale $N^{-1}$, but does not bound the amplitude. The [dephasing record](../work/hyperpfaffian-dephasing.md) also computes the first allowed hyperpfaffian moment exactly and shows why polynomial cancellation and a small averaged diagonal square can still permit a unit diagonal spike. The actual random orthogonal-polynomial norm and the remaining dephasing tail are not replaced by a Hermite approximation.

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

Two substantive routes remain:

* Control the exact energy-diagonal part, or reach genuinely longer times with estimates that retain the nonleading multi-time corrections. The finite-flavor CAR limit is now a quantified starting point and a limitation, rather than an assumed relaxation mechanism.
* Convert the now-proved conditional channel contraction into information about the realized cubic map throughout an exponentially large resonant window, and then into mass balance for the full eigenvectors. Sparse-superposition exclusion, sign-branch balance, and positive-fraction transport do not close this step. Generic correlated-Gaussian singular-value comparison remains ineffective at the relevant rank.

The iid exceptional-state exclusions rule out concrete low-complexity mechanisms, but a fixed local defect does not imply low quasiparticle complexity or many exactly pure modes. No proof or counterexample for the original probability-after-eigenstate-supremum assertion has been obtained.

The [pause handoff](handoff.md) records the stopping point requested by Owner and the most concrete continuation questions.
