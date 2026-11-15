# Research progress

Status: **the specified strong subsystem ETH proposition remains unresolved**. The exploration has established several positive results for the independent Gaussian quartic model and a sharp distinction between trace relaxation and operator-norm relaxation. All new derivations below have complete arguments in the linked records but await independent review.

The strongest current all-band local conclusion is a [uniform one-mode polarization ceiling](../work/polarization-envelope.md) strictly below $1/\sqrt2$, obtained from a fixed fractional covariance deficit. This ceiling is a nonzero constant, whereas the requested theorem requires convergence to zero for every fixed subsystem. A new [selected-eigenstate theorem](../work/selected-subsystem-eth.md) proves the full fixed-subsystem conclusion uniformly over any subexponential family of indices selected invariantly under Majorana rotations; the target band has exponentially many states. The constructions of highly polarized quasimodes below concern coherent superpositions and do not provide a counterexample.

The full [entry](../ENTRY.md), [input authority statement](../input/README.md), and [problem statement](../input/63-syk-strong-subsystem-eth.md) define the unchanged target: probability of a nonthermal fixed subsystem after taking the supremum over every exact positive-parity eigenstate in $[-1,1]$, along $N=8k+2$. None of the averaged, finite-time, or restricted-family statements below replaces that target.

## Current budget closure

Owner ended this compute batch on November 15, 2026 and requested a pause. The [continuation record](../work/continuation.md) preserves the result, proof status, open gap, and next direction for every branch. The original proposition remains unresolved; the new derivations await independent review.

The [stationary recurrence](../work/stationary-krylov-grade.md), supported by [quadratic commutator control](../work/stationary-krylov-control.md), gives $\Gamma_{ab}=-\langle\mathcal Y_{ab}\rangle/10-\langle\mathcal R_{4,ab}\rangle/160+O(N^{-1/2})$ on every bounded-energy exact eigenspace. It retains the degree-six and degree-ten fourth-chaos remainder. The [cavity dressing theorem](../work/cavity-dressing-current-boundary.md) proves that the sextic current has order-one norm on broad central bands in the actual iid model. These results focus the missing estimate on exact-state expectations; a broad coherent operator bound cannot supply it.

For the odd current, [directional concentration](../work/odd-current-directional-concentration.md) controls exponentially many coefficient-independent columns at their natural $L^{-1}$ scale. The [mixed-resolvent estimate](../work/odd-square-mixed-resolvent.md) improves its noise-commutator frame to $O(L^{-3})$, but exact dephasing retains microscopic inverse-gap terms. The [operator Stein identity](../work/odd-current-resolvent-stein.md) leaves a centered divergence whose adaptive compression recovers the unresolved $L\mathcal T_{16}$ anomaly. Neither averaging nor independent-column concentration bounds the exact-state maximum.

The [Abel comparison](../work/odd-abel-breaking-comparison.md) gives a positive operator lower bound for breaking and exponentially small relative rank of near-unit singular values, uniformly as damping decreases. Its one-sided echo criterion still requires the central norm of a dynamically averaged exceptional projector. A [single positive dilation](../work/finite-dilation-feasibility.md) satisfies all current finite source-moment constraints while retaining anisotropy and collapsing-frequency mass. This witness lacks the iid Clifford structure and identifies the extra information a successful norm estimate must use.

Two [rational scalar-drift witnesses](../work/scalar-maximum-drift.md) are certified by exact characteristic polynomials, rational root isolation, and interval arithmetic. At $N=10$, the actual central one-mode defect obeys $\mathcal L(\Delta_{10,1}-1/10)_+>17/10$ near one witness, while the global absolute bilinear maximum obeys $\mathcal L(F-1/250)_+>4/5$ near the other. Both have negative pair drift overwhelmed by positive coherent drift. They exclude a universal pointwise no-forcing damping principle, including increasing convex transforms, but give no asymptotic counterexample or typical-event bound.

A fresh [replica identity](../work/replica-degree-identity.md) expresses positive bilinear and quartic diagonal weight as the expectation of a centered operator on its disorder-dependent replica kernel. Its disorder mean is zero; its selected expectations remain uncontrolled. This is a new algebraic interface, not an ETH conclusion.

## Uniform channel result

The exploration obtains a high-rank operator estimate at the resonant scale, now extended to the actual mixed cavity blocks. Let $T_\varepsilon=H_0+\varepsilon K$, $\varepsilon\in\{+1,-1\}$, be the quartic bath plus its independent physical quadratic term, let $\Sigma_3$ be conjugation averaged over all cubic Majorana monomials, and put $P^\varepsilon_{E,w}=\mathbf1_{\{|T_\varepsilon-E|\le w/\sqrt L\}}$. For every fixed $E_*<\infty$ and $w_0<\sqrt{48}$, there is a fixed $c>0$ such that, with failure probability at most $Ce^{-c'L}$,

$$
\boxed{\sup_{\varepsilon=\pm1}\sup_{|E|\le E_*,\,0\le w\le w_0}
\|\Sigma_3(P^\varepsilon_{E,w})\|\le1-c.}
$$

This controls every coherent source vector, including vectors chosen after observing the bath, in both parity directions. The [operator-channel proof](../work/operator-channel-route.md) uses a Stinespring isometry, nonzero orthogonal variance, a short-time operator-norm remainder, and a positive cosine majorant. The [mixed-block extension](../work/mixed-channel-gap.md) uses the exact [cross-variance cancellation](../work/mixed-channel-algebra.md) and direct commutator-column bounds; no local law or Jacobian theorem for a mixed ensemble is assumed. The constants are not optimized.

Two estimates provide its input. The [quartic-square calculation](../work/quartic-square-channel.md) proves $\|\mathsf P_4(G^2)\|=O(L^{-1/2})$ with exponentially small failure after choosing a fixed constant. It gives the cubic-channel second transfer moment $48/L+o(L^{-1})$ uniformly in every central eigenspace. The [fourth-moment argument](../work/channel-fourth-moment.md) reconstructs the relevant Majorana commutators from the supplied Jacobian theorem and proves a $C(w)/L^2$ operator bound on every resonant source window.

The new [fourth-chaos operator proof](../work/fourth-chaos-operator.md) closes one previously missing term in the [exact fourth-transfer algebra](../work/channel-fourth-algebra.md). Put $d_i=\tfrac12[\gamma_i,G]$, $J=\sum_i[G,d_i]^2$, and $P_R=\mathbf1_{[-R,R]}(G)$. A Hessian identity splits the degree-eight remainder into a cyclic term and a commutator-square term. A sparse Gaussian derivative estimate and a centered third-derivative Gram comparison give

$$
\boxed{\mathbb E\|J^{[4]}\|_{\mathrm{op}}^2=O(L^{-3}),\qquad
\|P_R(LJ-256I)P_R\|_{L^2(\Pr;\mathrm{op})}=O_R(L^{-1/2}).}
$$

This is uniform over coherent vectors in the fixed central band. The [overlap calculation](../work/fourth-chaos-structure.md) also identifies the leading normalized Hilbert–Schmidt variance as $3\,244\,032/L^4$. The operator limit fixes the first contribution to the rescaled fourth cubic transfer moment at $3072$, and the full single-Majorana fourth transfer moment at $1024$.

The new [second-degree calculation](../work/second-degree-fourth-transfer.md) supplies the remaining leading contribution $4608$. A contraction-graph estimate bounds the third falling-factorial degree remainder by $O_{\Pr}(\sqrt L)$ and completes the [full cubic fourth-transfer limit](../work/cubic-fourth-transfer-limit.md): for each fixed $R$, with $P_E=\mathbf1_{\{E\}}(G)$,

$$
\boxed{\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\left\|L^2P_E\Sigma_3((G-E)^4)P_E-7680P_E\right\|
=O_{\Pr,R}(L^{-1/2}).}
$$

This includes every vector in each bounded-energy bath eigenspace and both parity directions. It does not assert the same centered formula for coherent superpositions of different bath energies. Together with the second moment $48/L$, it fixes two positive transfer moments, which still allow a zero-frequency atom; spectral-channel mass decay at polynomial resolution remains open.

The new [all-order transfer estimate](../work/channel-exponential-tail.md) supplies coherent exponential tightness on one event of failure at most $2e^{-L}$. For a fixed sufficiently small $t>0$, every source window $P_{E,w}=\mathbf1_{|G-E|\le w/\sqrt L}$ obeys $P_{E,w}\Sigma_3(e^{t\sqrt L|G-E|})P_{E,w}\le C_te^{tw}P_{E,w}$, simultaneously in $E,w$; the squared channel $\Sigma_3^2$ has the same type of bound. An integral Clifford Euler reconstruction removes the constants that grow with derivative degree. This controls transfer tails for coherent vectors but not mass in short target intervals. An explicit unitary-channel example shows that even all fixed exact-eigenstate moment limits would not alone give the missing coherent interval estimate.

The [positive current hierarchy](../work/sixth-current-hierarchy.md) reduces the degree-one channel moment to $4P_EQ_rP_E/L$, where $Q_r=\frac14\sum_i(\operatorname{ad}_G^r\gamma_i)^\dagger(\operatorname{ad}_G^r\gamma_i)$. The new [complete sixth-current theorem](../work/sixth-current-concentration.md) proves, for every fixed broad central band $P_R=\mathbf1_{[-R,R]}(G)$,

$$
\boxed{\mathbb E\|P_R(L^2Q_3-37888I)P_R\|_{\mathrm{op}}^2\le C_R/L.}
$$

This controls every coherent vector in the band. The proof bounds every nonconstant Gaussian chaos: a direct central lift handles the fourth chaos, while sparse independent Gaussian slots and an exhaustive $425$-case tensor-order certificate close the sixth chaos. It gives the uniform exact-eigenspace transfer constant $L^3P_E\Sigma_1((G-E)^6)P_E\to151552P_E$. Here $\Sigma_1$ averages over the single-Majorana conjugations; this is not a separate bound for each chosen flavor. The pure-third-chaos current Gram has exact-eigenspace limit $21504$.

The [full cubic sixth-transfer reduction](../work/cubic-sixth-transfer-reduction.md) now controls all three degree-operator contributions. Uniformly over exact central eigenspaces,

$$
L^3P_E\Sigma_3((G-E)^6)P_E
=2297856P_E+960L P_EK_3^\dagger K_3P_E+O_{L^2}(L^{-1/2}),
\qquad K_3=\sum_i d_i[G,d_i].
$$

The positive correction survives the exact word algebra. Its [odd-current analysis](../work/odd-transfer-current.md) reduces it to the Hermitian pure-third-chaos degree-eight component $V_8=\mathsf P_8K_3$, up to the stated error. The correction vanishes in normalized trace, but a uniform scalar limit still requires $\sup_{|E|\le R}\|\sqrt L\,V_8P_E\|\to0$. The new [Majorana-column projection](../work/odd-current-majorana-projection.md) removes a known current component and improves the broad central bound to $L P_AV_8^2P_A\le(768+o_{\Pr}(1))P_A$. The resulting cubic-sixth bounds are $2297856+o_{\Pr}(1)$ and $3035136+o_{\Pr}(1)$. The cubic transfer identity itself still uses exact eigenspace boundaries; the positive-square cap holds on the whole broad band.

The [odd-current square reduction](../work/odd-tree-square-reduction.md) now proves $\|V_8^2-\mathcal T_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-2})$, where $\mathcal T_{16}=\Pi_6\mathsf P_{16}(V_8^2)$ is the tensor formed from two disconnected three-vertex paths. Thus the sole remaining contribution to the uniform column problem is $\sup_E\|L P_E\mathcal T_{16}P_E\|$. A [coefficient obstruction](../work/odd-current-central-lift-obstruction.md) excludes a quintic metric-covariant commutator lift and forces any exact quintic anticommutator factor to have norm at least order $L^{-1}$ with positive probability. It limits that polynomial proof method without disproving the desired central estimate. The complementary [exact trace formula](../work/odd-current-trace.md) is $\mathbb EV_8^2=t_LI$, with $t_L=(L)_8(L^2-5L+30)/(9\binom L4^3)\sim1536/L^2$; its normalized trace fluctuates by only $O_{L^p}(L^{-4})$. This strong scalar concentration still does not bound exceptional eigenstates.

The [growing Gaussian moment theorem](../work/odd-current-gaussian-moment.md) strengthens this to $\mathbb E\tau V_8^{2r}\le[CrL^{-2}(1+r/L^2)^2]^r$ for every integer $r\ge1$. A deterministic Gaussian derivative frame, a growing-moment Hessian bound, and trace integration by parts preserve the constants as $r$ grows. Positive spectral pinching then bounds the fraction of exact-source directions with $L\|V_8\psi\|^2>\epsilon$ by $Ce^{-c\epsilon L}$ in expectation. This includes full degenerate source blocks. The [trace-to-maximum analysis](../work/odd-current-central-moment-barrier.md) retains the exponential state count: the estimate still cannot force the maximum to vanish. An [extended sandwich boundary](../work/odd-current-sandwich-lift-boundary.md) limits exact degree-six polynomial lifts but leaves an approximate operator lift at the required scale open.

The [joint trace law](../work/odd-current-joint-trace-law.md) identifies every fixed mixed word of $G$ and $LV_8$: its normalized trace converges in disorder probability to that of independent classical Gaussians of variances $1$ and $1536$. Leading Wick components are pairs of the same type; every larger connected component or cross-component physical-label collision loses a power of $L$. This gives central-energy averaged column square $1536/L^2$ and a positive fraction of exact columns at that scale. It is a quenched trace statement, not independence conditioned on an eigenstate or a maximum estimate. The complementary [correlated Gaussian IBP theorem](../work/odd-current-weighted-energy.md) keeps a realized smooth spectral filter and gives annealed error $O_f(L^{-5/2})$, using an exact mixed frame with central-column size $O(L^{-3/2})$ and a centered derivative-frame Hilbert–Schmidt bound. Its explicit resolution cost still excludes exact spectral selectors.

The [complete eighth-current reduction](../work/eighth-current-reduction.md) now combines the [highest-chaos theorem](../work/eighth-highest-chaos.md) with every lower Gaussian component. For every fixed broad central band $P_A$,

$$
P_A L^3Q_4P_A
=10485760P_A+3840L P_AV_8^2P_A+O_{L^2,A}(L^{-1/2}).
$$

The new Wick-component count, central polynomial lifts, and three exact residual-graph certificates leave precisely the same positive square as the cubic sixth transfer. Broad-band scalar concentration requires $\|\sqrt L V_8P_A\|\to0$, while exact-state scalar concentration requires only the maximum over individual eigenspace columns; these are distinct conditions. The square cancels in the exact-state combination of the physical single-Majorana eighth transfer minus sixteen times the cubic sixth transfer, whose uniform scalar limit is $5177344$. This is a relation between averaged conjugation channels, not the full probe-matrix estimate needed for ETH. All-order concentration and shrinking-interval mass remain open.

The sharper positive-square cap makes the broad eighth-current upper constant $13434880$. A [positive transfer-pair construction](../work/positive-transfer-pair.md) shows that the listed moment equalities, their cancellation, positivity, and analytic upper bounds still permit nonzero anomalies. A [reversible composition construction](../work/reversible-transfer-anomaly.md) preserves the channel composition identity as well, but uses an infinite semifinite model. Neither construction has the finite iid Clifford structure of the task; they delimit those proposed deterministic implications rather than disprove the target.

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

on events of probability tending to one. Projection into the exact central band preserves its dimension, and every normalized vector in the image has subsystem trace discrepancy $2(1-2^{-m})-o(N^{-1})$. The growing-subsystem version uses a nonquantitative diagonal choice. For fixed $m$, the new [bounded-product time estimate](../work/bounded-product-endpoint.md) gives the stronger quantitative conclusion, for every fixed $0<c<1$,

$$
\dim\mathcal U_N\ge D_NN^{-1/2-o(1)},
\qquad
\|(H_N-e_N)|_{\mathcal U_N}\|
\le\frac{C_{m,c}}{\sqrt N(\log N)^c}.
$$

Here $D_N=2^{N/2-1}$. The exact-band projection has subsystem discrepancy within $O(1/[N(\log N)^{2c}])$ of its maximum. The filter proof and parameter choices are in the multiplicity record. Even this large subspace and improved residual do not force an exact energy eigenvector to lie in the polarized subspace.

The [thermal-support theorem](../work/thermal-support-quasimode.md), strengthened by the new exponential fixed-index tail, removes a possible ambiguity in this obstruction. For each fixed $\gamma>1/2$, discard every central eigenstate whose subsystem defect exceeds $\epsilon_N=\sqrt{2K_m\gamma\log N/(N-2m+1)}$, where $K_m=2^{2m-1}-1$. The expected discarded count is at most $2K_mD_NN^{-\gamma}$, negligible compared with the quasimode dimension above. Intersecting the projected quasimode space with the retained spectral space leaves dimension $D_NN^{-1/2-o(1)}$, the same residual, and the same nearly maximal subsystem defect. Every exact eigenstate used by these superpositions is already $O_m(\sqrt{\log N/N})$-thermal. Their dephased reduced states obey that bound, while their coherent reduced states remain nearly pure for times $o(\sqrt N(\log N)^c)$. Projection to an exact full-energy window of half-width $N^{-1/2}(\log N)^{-d}$, $0<d<c$, preserves dimension and asymptotically maximal defect.

On this retained thermal spectral space, the anti-Hermitian current $K_G$ solving $[H_G,K_G]=A_G-\mathcal D_H(A_G)$, for $A=Z_1$, has at least $D_NN^{-1/2-o(1)}$ singular values of size at least $C^{-1}\sqrt N(\log N)^c$. The lower bound follows from the common residual and polarization and remains valid under every energy-diagonal gauge addition. It uses no expectation of inverse gaps. Thus a small exact diagonal is compatible with a large inverse-commutator current; uniformly $O(\sqrt N)$ current bounds cannot establish the desired comparison even after removing all eigenstates that fail the threshold.

The same space has an orthonormal basis with energy effective dimension at least $D_NN^{-3/2-o(1)}$, by a conditional Haar-basis construction. Almost-sure nonresonance then gives exponentially small infinite-time subsystem fluctuations for every vector in that basis, even though each retains the initial polarized interval above. The late-time limit takes time to infinity at fixed $N$ and supplies no equilibration-time upper bound. Thus the coherent obstruction persists with large energy participation, small late-time fluctuations, and only thermal eigenstates in its support.

## Strongest dynamical result

Let $A=i\gamma_1\gamma_2=-Z_1$, let $\Pi$ be the positive-parity projector onto the prescribed central band, and set

$$
A_T=\frac1T\int_0^T e^{itH_N}Ae^{-itH_N}\,dt,
\qquad T_N=\sqrt N\,t_N
$$

for any deterministic $t_N\to\infty$ with $t_N=o(\log N)$. The new arguments give the simultaneous conclusions

$$
\boxed{
\mathbb E\tau_+(A_{T_N}^2)
=O(t_N^{-1})\longrightarrow0,
\qquad
\|\Pi A_{T_N}\Pi\|\xrightarrow{\Pr}1.
}
$$

The first statement is annealed relaxation of a positive time-average moment for static Gaussian disorder. The second states that nearly fully polarized coherent vectors survive inside the central band at those same times. They are superpositions of energy eigenstates, so this is **not** a counterexample to strong diagonal ETH. The trace estimate also holds at $T_N=a\sqrt N\log N$ for sufficiently small fixed $a>0$, with rate $O((\log N)^{-1})$. A vanishing norm-endpoint error at one fixed positive multiple of $\log N$ is not claimed.

The [two-point dynamical proof](../work/dynamical-limit.md) derives the local Liouvillian limit $\mu^{*s}$ for a fixed degree-$s$ Clifford observable. Its single-root measure satisfies

$$
m_\mu(z)=-\frac1{z+16m_{\mu^{*3}}(z)},
\qquad
\sup_x\mu^{*s}([x-\eta,x+\eta])\le(20/16)^{1/4}\sqrt\eta.
$$

The new quantitative covariance convergence upgrades the positive averaged transition-weight bound to $|E_i-E_j|\le1/(\sqrt N\log N)$, averaging over both source and target eigenstates. The [source comparison](../work/dynamical-source.md) distinguishes the derived convergence argument from previously formal large-$N$ equations.

The [impurity recursion](../work/two-root-factorization.md) improves the original [multi-time estimate](../work/multitime-route.md) to full scalar-CAR error $Ce^{BT}/\sqrt N+Ce^{-cN}$ in annealed Hilbert–Schmidt norm, uniformly on physical time intervals of length $T$. The exact finite-$N$ scalar covariance converges to the limiting covariance at the same scale, and the two-root factorization error is $O(e^{2BT}/N)$. The proof removes one Majorana at a time, closes a recursion using an independent cubic field, and uses a bounded finite-bath Volterra Green function. It retains intrinsic matrix variance and also treats odd auxiliary dimensions in the canonical trace.

The [bounded-product construction](../work/bounded-product-endpoint.md) transfers this estimate to the norm endpoint without factorial Wick-word losses. It retains finitely many temporal modes, replaces them by bounded approximate Clifford involutions, and repeatedly halves the trace using parity-preserving conjugations. The discarded positive intensity tail retains the same subspace fraction. A smooth energy cutoff gives the exact central-band conclusion. Fixed higher covariance moments allow the quantitative residual and dimension bounds above.

Consequently, the positive finite-time moment criterion cannot prove strong ETH throughout this sublogarithmic physical-time range, regardless of the chosen moment order: its trace includes the nearly polarized coherent vectors. Longer times or an exact energy-diagonal mechanism are required.

The [correction analysis](../work/long-time-correction.md) supplies the all-time degree bound used by the impurity proof and retains a nonzero $p^2/N$ correction at fourth order in time-average moments. Its verified Taylor coefficients do not establish a finite-$N$ kinetic ladder closure, a dissipative collision gap, or behavior after the CAR error becomes order one. Those longer-time questions remain open.

The [local Dyson regularity argument](../work/dyson-spectral-regularity.md) proves $\int_{\mathbb R}|c(t)|^4dt\le1/2$ and a positive bath density at every finite frequency. The new [interval-mass bootstrap](../work/dyson-global-regularity.md) closes the tail problem using only finite variance: both densities are globally bounded and continuous, $c\in L^2$, and $c^3\in L^1$. The [causal convolution argument](../work/causal-dyson-stability.md) further proves $c\in L^1$ and then $|c(t)|\le Ce^{-\delta|t|}$ for some fixed $\delta>0$, without assuming its sign. Global bounded density gives the $O(t_N^{-1})$ positive trace-relaxation rate for every fixed Clifford degree, including the bilinear. The exponential rate is existential and concerns the limiting covariance.

The finite-bath scalar transfer function is now controlled over the whole frequency axis down to damping $A\log\log N/\log N$. It still cannot converge uniformly at all positive damping: its odd auxiliary bath has an exact zero-frequency atom, forcing $G_N(\eta)\to0$ as $\eta\downarrow0$ at fixed $N$, whereas $G(0)>0$. In particular the finite-bath scalar response cannot converge globally in $L^1$ to $c$. This does not locate the finite-size onset. The [frequency-domain impurity identity](../work/frequency-impurity-route.md) also retains a correlated full/bath Liouvillian overlap that scalar stability alone does not control.

The approximation must eventually break at finite $N$: [the late-time calculation](../work/late-time-car-floor.md) proves that the Cesàro mean of the same-flavor scalar-CAR squared error is $1/2+O(N^{-1})$ as time tends to infinity with $N$ fixed. A positive part remains at bounded transition frequencies. The proof establishes almost-sure nonresonance of sector energy-pair sums and evaluates the surviving four-point phases. It does not locate the onset time, and the floor cannot be transferred to $b_N-c_N^2$ after off-flavor CAR also becomes large.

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

The [localized virial argument](../work/low-excitation-virial.md) allows arbitrary tails outside a low-excitation sector. The new [positive-density theorem](../work/positive-density-virial.md) extends its cutoff to $R_N=\rho_0N$ for a fixed $\rho_0>0$. Let $\mathcal N_R$ be quasiparticle number in any optimized orthogonal Majorana frame. With failure at most $Ce^{-cN}$, every exact eigenstate at every energy obeys

$$
\langle\psi,\mathbf1_{\mathcal N_R\le r}\psi\rangle
\le C\left(\frac{r+24}{R_N+24}\right)^\alpha,
\qquad 0\le r\le R_N,
$$

uniformly in $R$. Thus every optimized sublinear excitation sector captures vanishing weight; the minimum mean excitation is at least $cN$, the maximum squared overlap with a fermionic Gaussian vacuum is at most $CN^{-\alpha}$, and total squared bilinear covariance is at most $(1-c)N/2$. The [exact square closure](../work/creation-derivative-bootstrap.md) for the shared random four-form removes the previous Gaussian column-variance loss. A rotation-invariant flattening bound also removes the logarithm in the degree-four remainder. The [joint derivative-current argument](../work/joint-virial-contraction.md) retains all degree-six cross terms and the localized boundary identity. The result is a fixed fractional covariance deficit, not subextensive covariance.

Combining this deficit with orthogonal invariance gives a direct [one-mode polarization ceiling](../work/polarization-envelope.md). There is a fixed $0<\epsilon_*<1/\sqrt2$ such that, for every $\delta>0$,

$$
\Pr[\Delta_{N,1}>\epsilon_*+\delta]\longrightarrow0.
$$

It also holds simultaneously for all fixed Jordan–Wigner modes. The proof optimizes the large-deviation cost of a random mode plane against the exponential eigenvalue count. The constant is not evaluated because the virial constants are unoptimized. This is a nonzero ceiling; the same covariance-size union strategy cannot suppress the discrepancy to zero even if the covariance density were further reduced.

The [common correlation envelope](../work/common-correlation-envelope.md) supplies a different geometric route. For the entire exact-eigenstate covariance family, a common real positive matrix $Q$ with $Q\pm i\Gamma_j\ge0$ gives $\mathbb E_R\max_j|(R\Gamma_jR^{\mathsf T})_{12}|\le\operatorname{Tr}Q/N$, without an eigenstate union. Combining this with a cover permits subexponentially many centers and a common residual envelope of trace $o(N)$. An exterior-power version controls all fixed even local degrees. This extends the earlier entropy criterion, but no small-envelope estimate for the iid eigenstate family is established.

The [Majorana selector lift](../work/selector-majorana-lift.md) writes that envelope exactly as $\mathfrak e/N=1-\min_\rho\operatorname{Tr}(\rho V^*V)$, where $V(e_a\otimes\psi)=\gamma_a\psi$ and $\rho$ is positive, energy/parity diagonal, central-band supported, and has label marginal $I_N/N$. An optimizer has rank at most $N^2$. The actual quartic current row obeys $WW^*=16I+O_{\Pr}(N^{-1/2})$ and $WV^*=8H$, but these range estimates do not control the adaptive selector's overlap. Its polynomial support does not make its optimized label directions a predetermined local-observable family.

The actual iid [balanced quasimode construction](../work/balanced-quasimode-selector.md) shows why exact stationarity matters here. Rank-$N$ states satisfy the exact marginal, parity, and central-support constraints, have overlap $o_{\Pr}(1)$, and have commutator trace norm $O(N^{-1/2}(\log N)^{-c})$ for every fixed $c<1$. Their exact energy dephasing instead has overlap $1+o_{\Pr}(1)$ and changes them by trace distance at least $1-o_{\Pr}(1)$. A commutator certificate for a fixed positive overlap therefore needs multiplier norm at least order $\sqrt N(\log N)^c$. The construction is compatible with thermal exact states and does not contradict ETH.

The [prescribed-frame theorem](../work/prescribed-frame-polarization.md) gives a positive restriction on exact stationary selectors. Every exact eigenstate has bounded total squared mode polarization in a prescribed fermionic frame, with exponentially high probability, so averages over any growing set of its modes are thermal. Diffuse label effects fixed on each spin orbit give selector overlap $1-O(r_{\min}^{-1/2})$, uniformly over adaptive eigenstate assignments, where $r_{\min}$ is their minimum effective rank. The full optimizer may instead use adaptive rank-one effects. These frame conclusions also hold for quadratic SYK and do not decide a fixed-mode maximum.

The quartic [conditional covariance theorem](../work/conditional-covariance-chaos.md) uses the complementary-support Gaussian chaos rule. At every fixed coefficient OU time $t>\log2$, all ordered eigenstate covariance conditional means are exponentially small simultaneously, with exponentially high probability. Every label POVM selected from the original disorder therefore has nearly thermal conditional signed payoff when transplanted by ordered index to the new eigenstates. This permits fully adaptive original effects, but controls conditional means only; fresh reoptimization and fresh central-band support remain separate.

A separate [algebraic theorem](../work/exact-pure-mode-exclusion.md) proves that, for each fixed $N=8k+2\ge42$, almost surely no selected eigenstate at any energy has an exactly pure mode in any optimized frame. A quartic stabilizer witness, a simple-spectrum perturbation, and a characteristic-polynomial resultant establish the claim. It gives no $N$-uniform distance below purity and therefore does not yield a small-defect tail estimate.

The limitation of the global exclusions is concrete even within quartic models. The [rotated spectator construction](../work/rotated-spectator-countermodel.md) is spin invariant, matches the iid centered coefficient covariance exactly, has simple selected spectrum, and satisfies all the optimized excitation and Gaussian-fidelity bounds, but has a nonvanishing worst fixed-mode defect. Its law is not jointly Gaussian and it retains extensive quadratic conserved charges, so it fails the iid quadratic coercivity and is not a counterexample to the research target. The supporting [Gaussian postselection lemma](../work/projected-quartic-countermodel.md) preserves excitation cutoffs exactly and explains why global complexity alone does not exclude local purity.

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
| Every independent bath eigenbasis vector has total physical coupling strength $v_N(1+O_{\Pr}(N^{-1}))$, simultaneously, where $v_N=8(N-4)/(N(N-1))$. | The exact squared-channel rank-one bound is $O(N^{-3})$; full eigenvector components are not independent test vectors. | [Frame concentration](../work/cubic-frame-concentration.md), [exact variance refinement](../work/conditional-observability.md) |
| Restricted isometry holds for every coherent combination of up to $cN$ bath eigenvectors, with distortion at most $1/2$. | Nearly dark vectors retain fixed mass outside every such approximation; resonant windows are exponentially larger. | [Exceptional coherent direction](../work/resonant-exception.md), [linear-support extension](../work/cubic-coefficient-norm.md) |
| Every eigenvector of both actual diagonal bath blocks has mass $\frac12+O_{\Pr}((\log N/N)^{1/4})$ in each exact cubic sign branch. | This uses growing-moment defect-rank bounds and the supplied random-spin delocalization argument; it does not extend to all coherent window vectors. | [Spectral flattening](../work/cubic-spectral-flattening.md) |
| A fixed positive fraction of dark-to-bright bath singular channels have amplitude at least $c/\sqrt N$, with high probability. | Exceptional weak directions are still allowed. | [Transport proof](../work/cubic-dark-transport.md) |
| For every fixed interval $I$, $L\tau_\sigma([G,W]^\dagger\mathbf1_I(G)[G,W])\to96\int_I\rho_G$ in probability. | This places positive trace-weighted transport in central energies, but does not control each eigenstate or shrinking windows. | [Central transport](../work/resonant-transport.md) |
| Every fixed positive-mass bath window retains a half-zero, half-two normalized coupling compression law. | Coarse energy restriction does not eliminate coherent weak-coupling directions. | [Coarse joint law](../work/coarse-joint-law.md) |

The exact energy-transfer variance is $48/N+O(N^{-2})$. The self-energy identity shows that smoothing at $\eta\sqrt N\to\infty$ loses the block-mass signal, including at the supplied scalar local law's resolution.

The new [small-rank leakage theorem](../work/small-rank-bath-leakage.md) controls a different class of exceptions. Conditional on any bath-independent projection of rank fraction at most $e^{-\kappa L}$, a fixed fraction of its quartic leakage singular values exceed a positive constant, with failure at most $Ce^{-c_\kappa L^2}$. The proof uses the entropy bound on low Clifford degrees of a small projection and Gaussian concentration. A lift of the cubic singular-value outlier projections commutes exactly with the cavity coupling, so this applies to the actual coupled model. A separate polynomial observability argument excludes an exact full eigenvector supported entirely in that lifted outlier space almost surely, conditional on the cubic draw. No uniform bound on nearly supported eigenvectors follows; the half-dimensional main dark branch is not an outlier and remains outside this exclusion.

The [coherent dressing theorem](../work/cubic-outlier-dressing.md) strengthens individual bath-state avoidance. For every eigenstate of either actual mixed diagonal bath, the entire space obtained by applying Clifford polynomials of degree at most $\alpha L$ has exponentially small overlap with the cubic outlier projection, for a sufficiently small fixed $\alpha>0$. The bound is simultaneous over all eigenstate indices, even and odd dressings, and coefficients selected after observing the cubic disorder. It uses the raw random-spin overlap bound on orthonormal bases of the dressing spaces. The same note proves that arbitrary exponentially small subspaces can have an exact same-bath observability kernel through linearly many steps, so repeated rank-only leakage cannot replace this structure. Unrestricted cavity eigenvectors need not admit the controlled dressing representation.

The [full-resolvent extension](../work/outlier-resolvent-resolution.md) first controlled actual coupled spectral vectors above resonance. The [imaginary-time cavity theorem](../work/cavity-imaginary-time-localization.md) proves a bounded relative cocycle between the full Hamiltonian and its diagonal pinching. It gives two-way coherent exponential localization in physical energy, including every exact full eigenspace, and a uniform exponential source moment for every diagonal-bath eigenstate. An explicit product polynomial controls its growth on the entire real axis against that measure. Consequently normalized full resolvent columns have vanishing outlier weight whenever $\eta\sqrt L\log L\to\infty$, at bounded physical detuning from the seed and $0<\eta\sqrt L\le1$. This reaches below resonance, including $\eta=\log\log L/(\sqrt L\log L)$. The earlier global-center bound above resonance remains valid. Exact eigenstate outlier weight still requires additional diagonal or joint-spectrum information; the broad coherent-window sufficient condition has the stronger limitation below.

A [spin-invariant window construction](../work/spin-window-outlier-obstruction.md) shows why random orientation alone cannot provide that missing estimate. Independent quartic and cubic comparison ensembles match the normalized coefficient second moments and have a simple central bath window of rank fraction $\Theta(L^{-1/2})$ and a genuine cubic outlier of exponentially small rank, yet their projection overlap norm equals one almost surely. Single-eigenstate dressing avoidance still holds for this comparison distribution. Its logarithmic commuting clock violates the supplied physical Jacobian bound exponentially. Within the independent commuting-stabilizer class, the bounded imaginary-time strip forces variance to be carried by linearly many terms. The actual open route must use this stronger iid dynamical structure together with the outlier geometry.

The new [actual iid window lower bound](../work/outlier-window-lower-bound.md) shows that the stronger Jacobian input itself does not give broad-window avoidance. It bounds the commutators of the realized cubic intensity with both the full and pinched physical Hamiltonians. If a deeper outlier projection $P_{\delta+\zeta}$ is nonzero, positive filtering then gives some central bath window, and some full-Hamiltonian window, with $\|P_\delta\mathbf1_{|B-e|\le r/\sqrt L}\|^2\ge1-C_J/(\zeta^2r^2)$, on an exponentially high-probability event. Thus uniform avoidance for $r\to\infty$ would force deeper outliers to disappear in operator norm. Their existence probability remains unknown. This is a conditional coherent-quasimode conclusion, and does not imply outlier weight or polarization of any exact eigenstate.

For a narrow bath projection $P$ and normalized cubic map $C$, the exact covariance is
$\mathbb E[(P(C^\dagger C-I)P)^2]=P\Sigma_3^2(P)P$.
The channel theorem makes this covariance at most $(1-c)P$ for both actual mixed bath blocks. Nevertheless, the realized high-rank compression has near-kernel vectors in some such windows. The [correlated-Gaussian comparison analysis](../work/gaussian-compression-source.md) explains why the available general singular-value theorem was ineffective; the new obstruction shows that its hoped-for uniform positive conclusion was itself false here. Information specific to the exact full eigenvalue equation is required.

The [conditional observability calculation](../work/conditional-observability.md) retains the bath energy phases in the quadratic Gaussian chaos of $V_T=T^{-1}\int_0^T e^{it\sqrt N A}C^\dagger C e^{-it\sqrt N A}dt$. It gives exact covariance and Clifford partial-transpose formulas, and reduces polynomial-time concentration to fine-scale positive spectral-channel masses for $\Sigma_3$ and $\Sigma_3^2$. An operator-valued Hölder bound with exponent $\alpha$ and their natural atomic errors $N^{-2},N^{-3}$ would suffice at physical time $N^{2/\alpha+\epsilon}$. Those Hölder estimates are unproved. Even the independent-bath observability conclusion would still need a separate step to imply mass balance for full eigenvectors.

A new [algebraic estimate](../work/algebraic-channel-window.md) does prove uniform coherent channel masses $O(L^{-2})$ and $O(L^{-3})$ at the extremely fine physical radius $\delta_L=\exp[-CL2^L]$, with exponentially small failure. An integer squarefree discriminant and Gaussian polynomial anti-concentration isolate at most one distinct bath level per window; a multiplicity-two witness and deterministic rank-one channel bounds finish the argument. It also gives $\|V_{T_L}-I\|=O(L^{-1})$ at $T_L=\exp[C_TL2^L]$, retaining possible two-dimensional energy blocks. These scales are far from polynomial resolution or useful relaxation times and give no full-eigenstate mass balance.

The new [channel Schur reduction](../work/channel-schur-damping.md) localizes both channel images to a broad central source band with operator error $Ce^{-c\sqrt L}$. Its exact Stinespring complement has first hopping square $48rI+O_{\Pr}(L^{-1/2})$ for $\Sigma_3^r$, $r=1,2$. Uniform damping on that entire broad band is too strong: a source state separated from the target energy has complementary damping only $O(\eta/L)$ at polynomial resolution. The revised sufficient condition retains real-part detuning: if the positive imaginary part $\mathcal D$ dominates $g\mathbf1_{[-w,w]}(T)$ for the full real Schur pencil $T$, then interval mass is at most $C(\eta/g+\eta/w+w^{-2})+Ce^{-c\sqrt L}$. Proving this localized operator comparison remains open. A [radial averaging calculation](../work/radial-channel-spectral-average.md) also gives a sharp conditional bound away from zero but shows that radial noise changes the adaptive-center modulus only through a relative $O_{\Pr}(L^{-2})$ width change; the angular disorder and coherent source remain essential.

The [full Stinespring formulation](../work/gaussian-schur-reconstruction.md) now avoids the random source truncation altogether and keeps every auxiliary block linear in the quartic Gaussian coefficients. Its complementary block determines all those coefficients exactly through an orthogonal Hilbert–Schmidt reconstruction. Conditioning on that entire block leaves no independent auxiliary coupling noise; an exact Gaussian integration-by-parts formula retains the resulting mixed resolvent-current correction. The [residual-frame formulation](../work/localized-damping-frame.md) writes the damping condition as $\|P\mathcal D^{-1}P\|\le g^{-1}$, or equivalently a least-singular-value estimate after optimally removing nonresonant frame components. A depolarizing comparison model shows that this condition can coexist with large realized Gaussian near-dark subspaces, so the existing realized-cubic obstruction does not itself refute the mean-channel criterion. The correlated residual-frame estimate for SYK remains unproved.

The new [width obstruction](../work/schur-width-obstruction.md) narrows its permissible parameter range. At polynomial damping resolution, every polynomially growing real-pencil width includes detuned vectors for which the maximal coefficient satisfies $g_*/\eta=1+O(L^{-2\alpha})$. Such widths cannot amplify damping. The present upper estimate $C(\eta/g+\eta/w+w^{-2})$ therefore cannot certify polynomially small channel mass at polynomial resolution: reducing its $w^{-2}$ term forces a polynomial width where its first term remains order one. Slower widths may still give qualitative decay, and a sharper resolvent estimate could bypass this particular obstruction.

The new [positive source-localization estimate](../work/poisson-source-localization.md) provides that sharper inference. For the Poisson observable it replaces the off-resonant error by $Ce^{-cw}+4\eta^2/w^2$, and for a sharp target window the error is exponential. Positivity adds the source diagonal-block norms without a square-root loss. Recomputing the Schur complement on the original-energy source window then avoids the former resolution-independent remainder. The [complementary exponential-transfer theorem](../work/complementary-exponential-transfer.md) also shows that sufficiently large multiples of $\log L$ defeat either the full real-pencil or recompressed uniform damping condition at polynomial resolution. Narrower logarithmic windows remain viable, but their required correlated damping gain is unproved.

The [exact channel-atom argument](../work/channel-atom-damping-obstruction.md) imposes a second restriction, valid even for those narrower windows. At every target eigenvalue and every source radius above a fixed physical constant, the minimum recompressed damping is at most $C\eta L^3$ for both channels. The cubic channel has at least $cL^2$ such weak directions. Uniform constant damping is therefore impossible at $\eta=L^{-\beta}$ with $\beta>3$, although weaker polynomial gains compatible with the atom floor remain possible. The same positive trace-and-norm argument forces at least $cL^2$ opposite-parity and $cL^3$ same-parity source levels within a fixed physical radius of every target eigenvalue, without a local law. A separate [radial scalar-damping bound](../work/radial-scalar-damping.md) preserves the actual angular correlations and improves the logarithmic-width obstruction at each fixed nonzero center: its tail contribution has factor $L^{3/2}$ instead of $\eta^{-1}$. It does not cover the zero center or all narrower windows.

## Exact diagonal constraint

The [selected-eigenstate concentration theorem](../work/selected-subsystem-eth.md) gives an explicit tail for the subsystem defect itself. With $K_m=2^{2m-1}-1$, any rotation-invariant selection of at most $k_N$ ordered indices satisfies

$$
\Pr\!\left[\max_{j\in\mathcal J_N}\|\rho_{j,[m]}-2^{-m}I\|_1>\varepsilon\right]
\le2K_mk_N\exp\left[-\frac{(N-2m+1)\varepsilon^2}{2K_m}\right].
$$

Conditioning on the first $s-1$ vectors of a rotated degree-$s$ observable leaves one uniform sphere coordinate; its anticommuting coefficient vector has norm at most one. A union over the finite local Clifford family proves the bound. Thus every subexponential selected family has uniform subsystem convergence, and a fixed-defect exceptional fraction is exponentially small with exponentially high probability. The fixed-subsystem maximizing selector is not rotation invariant, and the full band count is exponential. The same estimate holds for the quadratic control, so an interaction-specific argument remains necessary.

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

Moreover, a positive fraction of its quartic-noise transition weight lies on at least order $N^2$ eigenstates within an $O(N^{-1/2})$ energy window. The proof combines the deterministic transition-frame bound with the uniform noise energy-transfer variance $64/N+O(N^{-3/2})$. The exact stochastic generator retains coherent drift terms; it does not close into a positive eigenvector averaging flow. Fast eigenprojector motion alone gives no local-amplitude bound.

The [convex dephased-moment identity](../work/dephased-convex-flow.md) completes that generator into a difference of two positive divided-difference-weighted squares for every convex $C^2$ function, including every even moment order. Its [quadratic specialization](../work/dephased-mass-dirichlet.md) identifies an exact positive unweighted channel excess. The [noise comparison](../work/dephased-noise-comparison.md) bounds diagonal-value noise by $C/N$ times the total unweighted quartic commutator current, deterministically and with every inverse gap retained. The mixed coherent comparison remains uncontrolled. An explicit [quartic avoided crossing](../work/dephased-comparison-obstruction.md) rules out pointwise damping with forcing bounded only by macroscopic data; it does not rule out a high-probability iid comparison on suitable typical events. The complementary-support chaos character also extends to a signed adaptive worst central eigenstate, but high chaos rank does not suppress its amplitude and its switching sets add boundaries.

The [Gaussian diffusion cutoff theorem](../work/ou-degeneracy-cutoff.md) now removes the degeneracy and coefficient-norm boundary for bounded smooth dephased moments. Codimension at least two permits cutoffs $\chi_k\to1$ with $\mathbb E|\mathcal L\chi_k|\to0$, so $\mathbb E[\chi_k\mathcal L\Phi]=\mathbb E[\Phi\mathcal L\chi_k]\to0$. This remains a cutoff balance if the separate positive forms are nonintegrable; if either form is integrable, both are and their expectations agree. A global local-generator inequality $\mathcal L\Phi\le-\kappa\Phi+r$ with integrable $r$ consequently gives $\mathbb E\Phi\le\mathbb Er/\kappa$ without a separate squared-gap hypothesis. The theorem also proves pathwise OU noncollision from every nondegenerate initial point. It supplies neither the needed positive-form comparison nor control of additional typical-event or selector boundaries. Explicit [codimension countermodels](../work/codimension-and-squared-gap.md) show why the existing geometry does not imply codimension three or squared-gap integrability.

The [buffered Gaussian cutoff](../work/buffered-gaussian-cutoff.md) quantifies one class of typical-event boundaries. If the $r$-neighborhood of a bad set has Gaussian mass $p$, a smooth cutoff off that set has absolute-generator cost $C\sqrt p/t$ plus a Gaussian norm tail, with $t$ of order $\min(1,r^2/M,r/\sqrt M)$. It therefore integrates a bounded moment comparison on the good event with an explicit additional error. For the actual cubic-norm event, a fixed norm margin gives Euclidean buffer $r\asymp\sqrt N$; smoothing only its cubic coefficient blocks gives exponentially small cost with polynomial prefactor $N^2$. Microscopic-gap events need their own buffer estimate; small failure probability alone does not suffice.

The [regularized coherent-current identity](../work/regularized-coherent-current.md) gives new positive iid information at finite resolution. For $K_\eta=\operatorname{ad}_H(\operatorname{ad}_H^2+\eta^2)^{-1}A$ and $f_\eta=\langle A,\eta^2(\operatorname{ad}_H^2+\eta^2)^{-1}A\rangle$, its exact first Gaussian chaos is $K_\eta^{[1]}=[(1-\mathbb Ef_\eta)/\kappa_N][H,A]$, where $\kappa_N=32(N-4)/(N(N-1))$. A variational Hessian and Gaussian stationarity give a positive averaged difference of commutator and response currents, retaining the actual covariance. At physical resolution $r_N=b\log\log N/\log N$ and $\eta_N=r_N/\sqrt N$, the established dynamical comparison yields $\mathbb Ef_{\eta_N}\sim g r_N$, $\mathbb E\|K_{\eta_N}\|_2^2\sim gN/(2r_N)$, but first-chaos energy only $N/32$, with $g=\int_0^\infty c(t)^2dt>0$. Higher chaos therefore carries almost all of the current energy and mean commutator current. Replacing it by its first regression cannot justify the unresolved diagonal-moment damping or an unregularized inverse-gap limit.

The [weighted regression hierarchy](../work/weighted-current-regression.md) now uses the exact diagonal $B=\mathcal D_H(A)$ inside $Q=\{w(H)h(B^2),K_\eta\}/2$. Its first Gaussian chaos remains $\alpha[H,A]$, even for a hard central band and an amplitude indicator, without selector derivatives. A positive measure identity expresses every exact moment decrement as $\kappa_N\alpha_p$ plus a nonnegative, explicitly bounded Lorentzian residual. Across all orders $p\ge2$, the total first-chaos energy is $O(N^{-1})$, uniformly in resolution and bounded spectral weight. The residual bounds retain their high-moment dependence, but the higher chaos and exponential eigenstate count still prevent a strong-ETH conclusion.

The [finite coefficient-noise comparison](../work/finite-noise-dephasing.md) controls the entire adaptive threshold current after dephasing in a new Hamiltonian. The averaged dephasing channel contracts every traceless operator by $O(N^{-1})$ in squared Hilbert–Schmidt norm, and the supplied fixed-direction theorem gives a stronger trace-norm estimate with factor $\exp[O(\sqrt{N\log N})]$. A conditional Gaussian likelihood bound preserves this estimate for every operator chosen from the original disorder after coefficient OU time $\frac52\log N+O(1)$. For the exponentially sparse threshold projector, full weighted current, and positive residual, retained diagonal energy is then exponentially small with high probability. This keeps all higher chaos, but it neither compares the two adaptive selectors nor reduces the residual's trace; the same-Hamiltonian amplitude problem remains.

The [two-time spectral-selector theorem](../work/two-time-spectral-selector.md) now compares the same low-rank selection rule at both disorder times. A subexponential likelihood cost and positive OU chaos correlations give decorrelation rate $(\log2/6+o(1))N/\log N$ for every measurable rank-one exact-eigenstate selector. Thus ordered eigenprojectors, including a selected worst local state, decorrelate at vanishing noise times $s\gg\log N/N$. Applied to the least-index state violating the full fixed-subsystem trace-norm condition, it makes the original ETH assertion equivalent to selector noise energy $o(D^{-1})$, with the empty-band and coefficient-norm tails retained. An exact positive OU-smoothed Dirichlet integral represents that energy without differentiating the hard selector. Its required upper bound is still unproved, and off-diagonal currents are outside the theorem's commuting-operator hypothesis.

The [actual iid local-motion obstruction](../work/local-motion-selector-gap.md) rules out controlling this budget by local stability alone. At those vanishing noise times, deterministic median central eigenstates have reduced-state noise energy $O_m(N^{-1})$ while their full projector energy tends to $2/D$. The bad-selector budget splits positively into threshold switching and rotation while both endpoints remain bad; threshold stability leaves the latter uncontrolled. The [switching-surface theorem](../work/selector-jump-noise.md) separately identifies the exact fixed-$N$ leading $\sqrt s$ noise coefficient from zero-to-state and state-to-state jump faces, and gives a threshold-coarea bound using finite first-gradient integrals. Its remainder is not uniform in $N$, so it cannot be substituted at the ETH noise scale.

The [local-source theorem](../work/local-source-spectral-flow.md), improved by an exact [cubic square identity](../work/cubic-coefficient-norm.md), gives uniform information about all ordered eigenvalues themselves. For every fixed nontrivial even local Clifford observable $A$ and fixed $h_0<\infty$, with failure at most $Ce^{-cN}$,

$$
\sup_{|t|\le h_0}\max_j
|\lambda_j(H+tA)-\lambda_j(H-tA)|\le C/N.
$$

An incident quartic coefficient block factors into a cubic sum with Gaussian Lipschitz constant $CN^{-3/2}$; the antiunitary sign action centers the source-odd response conditionally, and concentration absorbs the exponential eigenvalue count. The sharper cubic coefficient-to-operator norm is $O(\sqrt N)$ and has the optimal power of $N$. Symmetric secant slopes at $t\asymp N^{-1/2}$ are consequently $O_{\Pr}(N^{-1/2})$. The desired local diagonals are the exact derivatives at zero. The [source-curvature identity](../work/source-curvature.md) retains the integrated source-odd curvature needed to pass from secants to derivatives, including its microscopic gap denominators. That signed remainder remains uncontrolled.

The [source-regularization analysis](../work/source-regularization.md) proves that replacing this remainder by positive absolute curvature cannot work at widths $h\asymp N^{-1/2}$: its cost is bounded below by a fixed positive constant on every simple branch. A [finite-size susceptibility argument](../work/susceptibility-lower-bound.md) also proves a central weighted-average lower bound $c\sqrt N\log N$ at zero source, with high probability. Smaller widths remain possible, but a positive-curvature approach must at least have $N^{-1}\ll h\ll N^{-1/2}$. Random bilinear-source smoothing changes the ensemble to a mutually singular law; it bounds signed averaged slopes without resolving the original exact derivative.

The [quartic source identity](../work/quartic-source-noise-identity.md) uses the fact that a quartic observable is a derivative in the actual Gaussian coefficient space. For a deterministic ordered index $j$, set $v_{j,p}=\mathbb E|\lambda_j^{[p]}|^2$, with the superscript denoting Gaussian chaos degree, and let $a_{I,j}$ be its quartic diagonal. Its exact OU correlation satisfies

$$
C_j(t)=\mathbb E[a_{I,j}(J)a_{I,j}(J_t)]
=\sum_{p\ge2}p e^{-(p-1)t}v_{j,p},
\qquad
\operatorname{Var}\lambda_j=\int_0^\infty e^{-t}C_j(t)\,dt.
$$

The first diagonal chaos is exactly $(\mathbb E\lambda_j)J_I/\sqrt{\binom N4}$, and a positive radial decomposition gives $\mathbb E a_{I,j}^2\ge\mathbb E\lambda_j^2/\binom N4$. Global Lipschitz continuity of the eigenvalue justifies these formulas without differentiating a spectral projector. The gap is a weighted high-chaos tail: eigenvalue variance controls $\sum_pv_{j,p}$, whereas diagonal variance requires $\sum_ppv_{j,p}$, before any worst-index estimate.

The [convex tail bound](../work/quartic-chaos-tail-bound.md) first bounded that remainder by $CB_j/\sqrt\ell$, where $f_r=-\sum_{i\le r}\lambda_i$ and $B_j=\mathbb E f_j+\mathbb E f_{j-1}$. Gaussian smoothing avoids inverse-gap-square integrability and permits removal of the entire known radial fluctuation. Its central-rank cost is $B_j\asymp D_N$.

The new [adjacent-cut cancellation](../work/adjacent-cut-cancellation.md) removes the positive Hessian measure shared by those cuts before smoothing. The same finite-noise and weighted-chaos estimates hold with the reduced budget

$$
\mathcal B_j
=2\mathbb E\sum_{k\ne j}\frac{c_{jk}}{|E_j-E_k|}
+\sigma_{j-1}+\sigma_j\le B_j,
$$

where $c_{jk}$ is the quartic-noise transition weight above. The singular terms $\sigma_r$ in this general formula are now proved zero for the specified ensemble, as described below. The weighted first inverse-gap moment is finite at each fixed $N$; squared or unweighted inverse-gap integrability is not asserted. The note also proves that $B_j$ is optimal among all convex homogeneous spectral-function decompositions, and smoothing $r$ central indices still costs order $D_N/r$ in that class. The remaining quantitative target is the reduced row susceptibility itself, whose required large-$N$ upper bound is unproved.

The [susceptibility-resolution theorem](../work/quartic-susceptibility-resolution.md) locates that unresolved cost. With high probability, the normalized mean row contribution from $|E_j-E_k|\ge C/(\sqrt N\log N)$ is at most $C\sqrt N\log\log N$, while a fixed central weighted mean of the full punctured row is at least $c\sqrt N\log N$. The latter follows from the finite Clifford-character inequality $Z_4\ge Z_1^4/(2q_f^3)-36q_f/N^2$, with the exact diagonal pole removed. Therefore the larger contribution is forced below the currently controlled logarithmic-time resolution. This is a lower bound on the missing small-gap cost, not an upper bound on it.

The [virtual unfolding argument](../work/virtual-quartic-unfolding.md) handles diagonal occupation crossings at every size: a pair at distance $r$ acquires both virtual off-diagonal quadratures at order $\lceil r/4\rceil$, excluding a local hypersurface of degeneracy. The new [global discriminant argument](../work/global-degeneracy-curvature.md) extends this to the whole coefficient space. Every diagonal gap form is distinct, and each occurs exactly twice in the restricted discriminant. Nonnegativity would force any real hypersurface factor to occur with even multiplicity; restriction then makes it simple at a generic diagonal crossing, contradicting virtual unfolding. Thus the selected-sector degeneracy set has codimension at least two for every $N=8k+2\ge10$, and **all singular Ky Fan curvature vanishes**.

The same argument for a fixed Hermitian extension proves that $H(J)+tA$ has simple selected-sector spectrum for every real $t$, almost surely, for each fixed $A$ or finite predetermined source family. The source route's simple-branch interval assumption is therefore automatic; no quantitative minimum-gap or curvature bound follows. Ordered eigenvalues belong to Gaussian $W^{2,1}$, quartic diagonals to $W^{1,1}$, and the exact mean drift is $2\mathbb E\sum_{k\ne j}c_{jk}/(E_j-E_k)=\mathbb E E_j$. This does not establish squared-gap integrability or remove all boundaries from the separate dephased-moment generator.

A new [exact transfer-rank criterion](../work/majorana-transfer-rank.md) uses a different microscopic feature. The zero-frequency opposite-parity transition matrix of an exact eigenstate has rank at most one. For three odd CAR probes, a positive current-resolvent Gram $F_\eta$ and its Lorentzian residual $R_\eta$ satisfy $F_\eta+R_\eta=I-i\Gamma$ and

$$
\|\Gamma\|\le2\|\operatorname{Re}F_\eta-cI\|
+\|\operatorname{Im}F_\eta\|+\lambda_2(R_\eta).
$$

A finite probe family covers every fixed-subsystem even observable and retains the full central exact-eigenstate supremum. The required isotropy and residual-rank estimates remain unproved. The [quartic realization](../work/transfer-realization.md) strengthens the earlier positive-measure obstruction: a normalized correlated quartic Hamiltonian has a simple spectrum and an exact polarized central eigenstate despite scalar positive transfer moments, second/fourth limits $16I$ and $1024I$, and entire analytic current convergence. Its exact zero atom is absent, while nonzero frequencies collapse toward zero. This is a non-iid construction, excluded by the established Gaussian-vacuum virial bound, and is not a counterexample to the target.

The [positive-polynomial criterion](../work/transfer-christoffel-criterion.md) makes the limiting-law distinction precise. For two CAR probes, positive polynomial transfer Grams bound their covariance by the product of Christoffel constants at zero, plus explicit finite matrix-moment errors. Those constants decrease to zero for the actual atom-free Dyson convolution laws. Therefore convergence of every fixed full probe-matrix even moment, uniformly over exact central eigenstates, would imply the original fixed-subsystem result without coherent-window control. Such matrix estimates are stronger than the proved flavor-averaged moments and remain unproved. Exact rational scalar certificates through frequency order $64$ quantify the criterion; a finite-list quadrature construction proves its positivity-only bound is sharp. The earlier collapsing-frequency counterexamples retain a limiting zero mass and do not contradict this sufficient criterion.

The new [fixed-probe reductions](../work/fixed-probe-stationary-corrector.md) retain the first two entire matrix moments. Their positive polynomial remainder is the Gram of a five-form current; a [cubic-probe extension](../work/fixed-cubic-probe-corrector.md) adds a seven-form current for local quartic observables. Exact stationarity also gives $\langle i\gamma_a\gamma_b\rangle=\langle Z_{ab}\rangle+O_{L^p}(N^{-1/2})$ uniformly in exact eigenspaces, for a specified sextic tensor with squared trace size tending to $5/2$. The [conditional current theorem](../work/fixed-probe-current-noise.md) gives full complex Gram error $O(N^{-1})$ on exponentially many vectors independent of the incident coefficients. Full eigenstates have that dependence, and their leading sextic imaginary tensor has nonvanishing uncompressed size; neither conditional concentration nor a global small-operator estimate closes the adaptive expectation.

The same note proves an actual symmetry simplification. For a local monomial $A$ of degree divisible by four, the probe $Q_2=i\gamma_aA$ is odd under particle-hole conjugation and has identically zero partner matrix element. Its residual diagonal $(R_\eta)_{22}$ is therefore exactly pole-free, and $|\langle A\rangle-\operatorname{Im}(F_\eta)_{12}|\le\sqrt{(R_\eta)_{22}}$. This replaces full Gram isotropy by a single cross-entry and residual estimate for that grade class. Bilinears do not have this cancellation, and nonzero frequencies near zero still need quantitative control.

The [Kramers cavity theorem](../work/kramers-cavity-leakage.md) gives an independent iid decomposition for each fixed odd probe of degree $d\equiv3\pmod4$. The symmetry-preserving cavity has exactly double eigenvalues almost surely; its independent breaking $V$ has variance $4d+O(N^{-1})$. Uniformly over every doublet, $\|PVP\|=O(N^{-1/2})$ while $PV(I-P)VP=(4d+O(N^{-1}))P$ in physical normalization. Contiguous cavity windows of rank $o(N^2)$ have the same nonvanishing outgoing strength. The pole-free residual is exactly an overlap between the correlated sign-reversed matrices $K_0+V$ and $K_0-V$. Their full eigenvectors depend on the breaking, so the conditional cavity estimates do not yet bound that residual or its imaginary current cross entry.

The [exact-state extension](../work/kramers-window-mass.md) uses the fixed-probe imaginary-time cocycle to overcome that dependence for a participation bound. Every exact full eigenstate has a uniform exponential moment of $K_0-e$; a discarded component of norm $q$ therefore has energy residual at most $C_dq\log(\mathrm e/q)$. Exact stationarity and the operator leakage bound force a fixed mass $\beta_d>0$ outside every cavity interval of rank at most $\kappa_dN^2$, uniformly over all full eigenstates at every energy. A separate union over arbitrary collections of at most $\widetilde\kappa_dN$ doublets gives the same missing mass and cavity measurement entropy at least $\beta_d\log N-O_d(1)$. This is an actual all-eigenstate mixing result, but it does not imply vanishing local defect or an inverse-participation-ratio bound.

The [breaking-block law](../work/breaking-tracial-law.md) gives another actual iid distinction between cavities. For fixed odd support size $d$, its normalized spectral law tends to $2\sum_{a=1}^d\varepsilon_a$ with independent signs; growing polynomial-defect moments make the fraction of $|V|<1$ exponentially small. For $d=3$ the limiting atoms are $-6,-2,2,6$, with weights $1/8,3/8,3/8,1/8$. This is not an operator gap. The same note proves that the one-Majorana cavity has simple spectrum and exact compression $P_jVP_j=0$, with outgoing strength $4+O(N^{-1})$. The full-eigenstate mass and logarithmic cavity-entropy bounds extend to its rank-one levels. Its full-state antiunitary partner overlap need not vanish and remains part of the bilinear problem.

The [uniform breaking-strength theorem](../work/uniform-breaking-strength.md) adds a direct all-eigenstate estimate. The real current Gram in any state has trace at least $3N$ and uniformly bounded norm on the iid good event. Its small sphere-projection tail absorbs the full eigenstate count, giving $\|V_a\psi\|^2\ge t_*>0$ simultaneously for every exact selected eigenstate, every coordinate Majorana, and every energy. Hence each state retains fixed positive mass outside $|V_a|\le\delta_*$ for a sufficiently small fixed $\delta_*<1$. The constants may be extremely small. The result does not control the larger interval $|V_a|<1$ or make its weight vanish.

The [prescribed-frame extension](../work/frame-breaking-escape.md) reaches the cutoff $|V_a|<1$ for an average over sufficiently many fixed orthonormal probes. A shared Gaussian frame normalization permits the quadratic-form tail to absorb the entire eigenstate count. For a fixed sufficiently large frame, every exact eigenstate has positive average mass outside that interval. For $m_N\to\infty$, $m_N=o(N)$, average squared breaking strength converges uniformly to $4$, giving positive average escape at every fixed cutoff below $2$. The theorem does not exchange the eigenstate maximum and probe average or supply one-direction near-zero-mass control.

The [central second-moment theorem](../work/central-breaking-second-moment.md) now improves a single prescribed direction. Real-isometric compression of the proved fourth transfer gives $N^{-1}\operatorname{Tr}M_\psi^2\le64+o_{\Pr}(1)$, alongside mean $4+o_{\Pr}(1)$. A sharp two-moment sphere bound yields $\|V_a\psi\|^2\ge1/10$ for every bounded-energy exact state and every coordinate Majorana, with failure $O_R(N^{-1})+Ce^{-cN}$. In particular all such states have fixed positive mass outside $|V_a|<1/4$. The [scalar Hessian Gram](../work/scalar-hessian-gram.md) is uniformly isotropic to error $O(N^{-1})$; its remaining degree-four state expectation is uncontrolled. The cutoff one and vanishing near-zero weight remain open for one direction.

The [second-chaos cubic exponential bound](../work/cubic-second-chaos-mgf.md) and [current-dilation argument](../work/current-dilation-defect.md) now give $\sup_v\|V(v)\|^2\le25+o(1)$ and the strict central ceiling $N^{-1}\operatorname{Tr}M_\psi^2\le12544/205+o_{\Pr}(1)$. The latter uses the sixth lower moment and the proved eighth upper bound from the same positive dilation; no scalar eighth limit is assumed. The corresponding quartic anisotropy ceiling is $9264/205$. Every central state has mass at least $3/2080$ outside $|V_a|<1/4$, and a prescribed $400$-probe frame gives average cutoff-one outside mass at least $1/50$. These remain fixed positive bounds, not Gram isotropy or individual cutoff-one avoidance.

The [phase-rigidity reduction](../work/phase-rigidity-reduction.md) separately proves a uniform geometric ceiling $|\langle\psi,\gamma_aC\psi\rangle|\le1/\sqrt2+o_{\Pr}(1)$ from the rank-two real partner Gram and spin invariance. An exact real/imaginary decomposition and exponential cavity-energy tails show that rigidity approaching one would force almost all mass into the breaking block's near-zero projection; the new strength theorem supplies an interaction-specific exclusion of that regime. Neither constant ceiling gives vanishing rigidity. At the pure-state level, small rigidity and subsystem thermalization have no implication in either direction, so the overlap remains an auxiliary target whose resolvent connection must be retained.

The [radial phase-flow identity](../work/radial-phase-flow.md) varies the independent imaginary breaking amplitude with the real cavity fixed. It gives logistic damping of squared rigidity plus an explicit three-level coherence term. Actual iid estimates imply logarithmic radial susceptibility at least $c$ times rigidity to the fourth power, uniformly in every eigenstate, while incident eigenvalue-gradient energy is at most $CN^{-2}$ times the squared-rigidity deficit in physical normalization. Radial integration retains a nontrivial score correlation, and the odd covariance channel does not preserve the instantaneous spectral algebra. These terms prevent a monotone-decay inference from the positive response bound alone.

The [convex phase-transport identity](../work/convex-phase-transport.md) removes the explicit three-level coherence by comparing positive spectral potentials. Conditional on the real cavity, it equates a gap-squared phase-overlap measure with an actual Gaussian-noise susceptibility measure, each of total mass four. Removing diagonal noise leaves a positive correction of mass $O(N^{-2})$, hence uniform-center Poisson error $O((N^2\eta)^{-1})$ at physical resolution $\eta$. Quartic Euler calibration and the global law give a Gaussian macroscopic transport profile in total variation. The gap weighting annihilates diagonal rigidity, so this averaged comparison still does not control its maximum.

The [sign-reversed resolvent theorem](../work/sign-reversed-resolvent.md) retains that atom. Its positive operator $\mathcal D_\eta=(\eta/\pi)\int(\operatorname{Im}G-\operatorname{Im}G')^2dx$ has exact eigenstate diagonal $1-\mathcal R_j(2\eta)$, where the Lorentzian row includes phase rigidity. A smooth central norm bounding every such row is $C/(N\eta)$-Lipschitz in the independent breaking coefficients and has conditional Gaussian concentration with no eigenstate-count factor. Its conditional mean remains unproved. The exact row loop keeps a projector-derivative correction whose sum vanishes samplewise, explaining the difference from the closed trace identity. Coefficient coercivity does not remove the protected zero modes of the realized two-Hamiltonian Liouvillian.

The [orbit-tangent calculation](../work/orbital-transverse-noise.md) separates the isospectral rotation directions of actual Gaussian coefficient noise. Their Gram matrix is $s_N(I+O_{\Pr}(N^{-1/2}))$, $s_N=2\binom{N-2}{3}$, with an integrable inverse. For the bilinear diagonal it gives the gap-free bound $\mathbb E\max_j\|\nabla_{\mathrm{tan}}a_j\|^2=O(N^{-3})$. The exact orbit Casimir supplies all even moments but reproduces a nonzero ceiling after the eigenstate union. A smooth maximum has an additional nonnegative gradient-variance term, explicitly retaining the cost of changing the maximizing eigenstate. Under finite Sobolev energy the high-chaos rule forces transverse energy at least $(N-2)\mathbb E a_j^2/4-O(N^{-3})$; this is a necessary sensitivity bound, not amplitude control.

An [exact noise-process comparison](../work/orbital-noise-comparison.md) shows why the full joint disorder law matters. Spin Brownian motion can preserve the iid Gaussian marginal law and match the OU coefficient covariance $e^{-t}I$ exactly. Its bilinear diagonal correlation nevertheless decays at rate $(N-2)/[2(N-4)]$, whereas the true OU rate is at least $(N-2)/4$. At time $b\log N/N$ the first retains asymptotically all normalized diagonal correlation and the second retains at most $N^{-b/4+o(1)}$. Their conditional diffusion matrices have different ranks; averaging them before applying correlated eigenprojector derivatives loses this distinction. Neither correlation estimate controls the diagonal amplitude.

## Supporting result

| Finding | Consequence and limit | Record |
| --- | --- | --- |
| The selected parity block has simple spectrum and distinct unordered energy-pair sums almost surely. | Accidental degeneracy is not the obstacle; the pair-sum witness also permits exact late-time phase averaging. The supplied global law makes the empty-band probability vanish. | [Obstruction route](../work/obstruction-route.md), [nonresonance witness](../work/late-time-car-floor.md) |
| Every subexponential, rotation-invariant selected family has vanishing fixed-subsystem defect; a fixed-defect exceptional fraction is exponentially small. | The full band still has exponential size, and the exceptional number need not vanish. | [Selected eigenstate theorem](../work/selected-subsystem-eth.md), [weak baseline](../work/literature-route.md) |
| For a fixed local quartic $\Gamma_S$ and fixed admissible spectral test $f$, $\sqrt{\binom N4}\tau_+(\Gamma_Sf(H))-J_S\int xf(x)\rho_G(x)\,dx\to0$ in $L^2$. | An asymmetric subwindow gives $\Delta_{N,m}\ne o_{\Pr}(N^{-2})$ for $m\ge2$, compatible with the target convergence. | [Spectral coefficient](../work/spectral-coefficient.md) |
| Degree-$2\bmod4$ spectral coefficients have exact low-moment cancellation. | Signed mesoscopic averages can be extremely small without controlling individual diagonals. | [Spectral coefficient](../work/spectral-coefficient.md) |
| The quadratic control satisfies $\Delta^{(2)}_{N,1}\to1/2$ in probability. | Rotation invariance and rank-one delocalization alone cannot prove the quartic claim. | [Quadratic control](../work/obstruction-route.md) |
| The projected bilinear Liouvillian square is $\lambda_2(I+O_{\Pr}(N^{-1/2}))$. | A correlated quartic ensemble has the same near-isometry and a polarized central Gaussian eigenstate; positivity alone does not close the hierarchy. | [Analytic route](../work/analytic-route.md), [countermodel](../work/positivity-route.md) |
| The degree-six double-commutator remainder remains order one relative to its mean. | A one-step replacement by the Gaussian mean is invalid. | [Double commutator](../work/double-commutator.md) |
| Exact finite-observable, high-moment, positive-resolvent, and covariance-covering criteria are available. | Their sufficient estimates have not been proved at the required scale. | [Moment interface](../work/moment-interface.md), [orientation criterion](../work/orientation-criterion.md) |

The [entropy source constraint](../work/entanglement-rate-obstruction.md), [uniform commutator bound](../work/time-moment-route.md), and [operator-growth source assessment](../work/operator-growth-source.md) record additional useful limits. None is being promoted to an all-eigenstate theorem.

The [sampler energy-resolution analysis](../work/sampler-energy-resolution.md) gives a separate exact-eigenstate statement. For the supplied filtered Gibbs sampler in physical normalization $K=\sqrt N H$, every central iid eigenstate has total jump rate $r_\psi\ge N e^{-4\beta^2-O(N^{-1/2})}$ uniformly over bounded $\beta$, purity derivative $-2r_\psi$, and trace-norm dissipative residual at least $2r_\psi$. It is far from a stationary sampler state. At infinite temperature, energy dephasing of the Majorana sampler gives a classical gap in $[4,8]$ for every nonzero quartic Hamiltonian, including explicit product-eigenstate examples. Conversely, unbiased jumps restricted to physical transition frequencies $|\omega|\le h$ have gap at most $h^2/(2\tau H^2)$. These identities expose the energy-resolution cost in trying to transfer sampler coercivity to isolated-eigenstate ETH.

## Numerical evidence

Exact diagonalization followed the specified normalization, positive parity, central band, and trace norm without a factor $1/2$.

| Quartic size | Disorder sample count | Worst one-mode defect | Worst two-mode defect | Largest central-eigenstate covariance norm |
| --- | --- | --- | --- | --- |
| $N=18$ | 10 | Mean $0.1920$, range $0.1552$–$0.2404$ | Mean $0.2862$, range $0.2570$–$0.3005$ | Mean $0.5466$ |
| $N=26$ | 1 | $0.0652819$ | $0.0886394$ | $0.2003217$ |

The [numerical record](../work/numerical-route.md) specifies implementation checks, seeds, data, and limitations, including the exceptional five-mode covariance geometry at $N=10$. A [time-average probe](../work/time-average-route.md) separates the quartic and quadratic samples at $N=18$; it cannot establish a large-$N$ decay rate.

The [resonant-window probe](../work/resonant-probe.md) finds minimum normalized coupling $0.557$ at $N=18$ and $0.508$ at $N=26$ across the tested windows of width $N^{-1/2}$. At these sizes there is no singular gap separating the two cubic halves, and that window width is only about one fifth of the exact ensemble RMS transfer scale. The data do not determine the asymptotic window geometry or rare-disorder behavior.

The [quartic-noise susceptibility probe](../work/noise-susceptibility-probe.md) measures the row cost $s_j=2\sum_{k\ne j}c_{jk}/|E_j-E_k|$, whose expectation is now the full reduced curvature budget because the singular term vanishes. Across $10,10,1$ disorder samples at $N=10,18,26$, the pooled central medians are $3.29,6.78,10.99$, while realized cumulative Ky Fan costs are much larger at the larger sizes. The smallest size uses an exact coefficient sum; the others use $16$ independent Gaussian noise probes per draw, with median pointwise relative standard errors $4.58\%$ and $3.06\%$. These errors are not simultaneous confidence bounds, and the single $N=26$ draw gives no rare-disorder control. The unchanged data establish no asymptotic upper bound.

The new [current transfer probe](../work/transfer-rank-probe.md) uses a separate $10,10,1$ draws at those sizes and exact spectral sums for a Majorana triplet and a quartic-target triplet. At $N=26$ and physical $\eta=0.01$, the bilinear criterion's median real spread, imaginary current norm, and second residual eigenvalue are $0.002826,0.026979,0.003178$. At exact resolution the largest bound is $0.08464$, compared with the largest three-probe covariance norm $0.08236$. At physical $\eta=1$, residual medians remain near $0.26$ across the tested sizes. The $C$-odd partner cancellation is verified to numerical precision. These observations identify the fine-resolution imaginary current as the dominant tested term, but exact-zero rows use microscopic spectral information and the single largest-size draw cannot control rare disorder or asymptotic rates.

The [odd-current probe](../work/odd-current-trace.md) uses fresh $8,8,1$ draws at $N=10,18,26$ and exact spectral columns of $V_8$. At $N=26$, the largest central $N\|V_8\psi_j\|^2$ is $31.7926$, versus largest squared diagonal $1.7487$, normalized trace $30.0026$, and full squared operator norm $161.863$. The exact disorder mean of the normalized trace is $31.3695$ there and is nonmonotone across these three sizes before its asymptotic $1536/N$ decay. The data distinguish the remaining column problem from diagonal or trace control; one largest-size draw gives no rare-event or asymptotic uniform bound.

## Remaining target

The band contains $D\asymp\exp((\log2)N/2)$ eigenstates. The new fixed-index exponential tail still cannot absorb this count for every arbitrarily small defect threshold, while the bounded-product result proves that finite-time positive moments at every $T_N=\sqrt N\,t_N$ with $t_N=o(\log N)$ still include nearly polarized coherent vectors. Simply increasing the moment order at those times cannot fix the method.

The next continuation should focus on exact-eigenstate mechanisms, with the refinements in the current budget closure above:

* Control the compression $L P_E\mathcal T_{16}P_E$ of the two-path tensor shared by the complete cubic sixth-transfer and eighth-current reductions. The full-column cap is now $768$, and the joint Gaussian trace law fixes its central average, but neither gives a vanishing maximum. For full probe matrices, the explicit quartic, sextic, five-form, and seven-form correctors now identify the adaptive expectations that the positive-polynomial criterion still needs.
* Estimate the correlated full/bath Liouvillian overlap in the frequency-domain impurity identity beyond logarithmic physical times. Compact-frequency scalar damping is now proved, but the finite-size CAR floor rules out a uniformly small all-time replacement. Its onset and any later mixing mechanism remain unknown.
* Bound the positive OU-smoothed Dirichlet budget of the bad-state selector at $o(D^{-1})$ scale using badness-dependent information. Local reduced-state stability and threshold stability do not control its persistent-bad rotation term. The exact fixed-size switching-area formula also needs a size-uniform remainder before use at the decorrelation scale. A scalar-drift approach must retain positive forcing or a justified typical-event restriction: the new finite-size certificates exclude universal pointwise no-forcing damping.
* Prove a correlated source-window damping estimate compatible with exact channel atoms and with the width obstruction. Its gain cannot exceed $C\eta L^3$ uniformly at spectral centers; sufficiently wide logarithmic windows lose even a gain over $\eta$. The complementary block contains every coupling coefficient, so an independent auxiliary cavity replacement remains unavailable. Full-eigenstate mass balance is a separate step.
* Bound the conditional mean of the smooth central operator norm in the sign-reversed resolvent criterion, or its retained row-loop correction. Conditional concentration has no eigenstate-count loss, and the positive operator keeps the phase atom, but trace closure and coefficient coercivity do not supply the missing mean bound. The improved current dilation gives definite anisotropy and escape bounds, while individual cutoff-one mass and vanishing rigidity remain open.
* Obtain a diagonal or joint-spectrum outlier estimate for exact states, or prove operator-level disappearance of deeper cubic outliers. Actual iid commutator control shows that a persisting deeper outlier produces nearly fully outlying coherent windows, so broad-window avoidance is a substantially stronger target.
* Bound the universal Majorana-projection overlap against the exactly energy-diagonal balanced selector with adaptive rank-one label effects. Prescribed diffuse effects are controlled, and frozen original effects have thermal conditional payoff after quartic noise; neither result controls fresh reoptimization. The balanced quasimode construction still prevents replacing exact stationarity by a bounded commutator penalty.

The iid exceptional-state exclusions rule out concrete low-complexity mechanisms, but a fixed local defect does not imply low quasiparticle complexity or many exactly pure modes. No proof or counterexample for the original probability-after-eigenstate-supremum assertion has been obtained.

The [pause handoff](handoff.md) retains the earlier quota-pause history. The [current continuation](../work/continuation.md) records Owner's November 15 compute-budget pause, the completed batch, and the most concrete next directions.
