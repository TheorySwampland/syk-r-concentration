# Research result

Date: 2026-11-15. The complete [entry](../ENTRY.md) and [authoritative problem](../input/05-syk-sine2-universality.md) were read before starting this exploration.

**The specified proposition remains unresolved.** Fifteen exploration batches establish finite positive central density at \(N=10,18\), transfer conditioning down to \((\log N)^2/\sqrt N\), and a continuous smooth-cutoff mobility-weighted density at zero. The remaining fifth-moment direction now has a polynomial central-window profile and covariance lower bound of order \(N^{-10}\). Growing regularization preserves the five exact invariants with controlled centered drift, but still retains exponentially large total mobility. Density coverage includes all isolated double product-block resonances with simple local blocks and stronger conditional rank-one criteria. All-state Clifford identities, exact quartic zero bias, and an extensive complex-zero cloud sharpen the remaining structural questions without settling them. The unitary-scale fixed-center comparison, eventual unweighted density finiteness, and canonical unfolding remain open. No proof or refutation of Sine₂ universality is claimed. New derivations remain subject to independent review; Owner requested a compute-budget pause after this batch.

## Requirement

Write \(M=\binom N4\), \(D=2^{N/2-1}\), and \(N=8k+2\ge10\). The target uses the exact positive-parity ensemble and the deterministic boundary-value unfolding from the input; no smoothing scale or sample unfolding is substituted.

| Target clause | Current conclusion | Evidence |
| --- | --- | --- |
| Existence of the central boundary limit | Exists as an extended real number | Angular constructibility and radial averaging in [density geometry](../work/density-geometry.md) |
| Strict positivity | \(c_N>0\), allowing \(+\infty\), for every permitted \(N\) | A simple transverse zero eigenvalue in [finite-N foundation](../work/finite-n-foundation.md) |
| Finiteness for all sufficiently large \(N\) | Unresolved; proved for \(N=10,18\) | Coarea bound in [density geometry](../work/density-geometry.md) and the [star Gram bound](../work/star-gram-density.md) |
| Convergence of the unfolded counting measure to Sine₂ | Reduced conditionally to two weighted microscopic covariance estimates; these remain unproved | Exact hierarchy, controlled mesoscopic anchor, and characterization theorem in [stationary window](../work/stationary-window.md) |

## Density result

For every \(N=8k+2\ge10\), the block has simple spectrum almost surely. Its mean spectral measure is absolutely continuous on \(\mathbb R\) and has a smooth density away from zero. These conclusions follow from a diagonal quartic subfamily, nonzero discriminant and determinant polynomials, and Gaussian radial averaging.

The commuting quartics \(Z_aZ_b\), where \(Z_a=-i\gamma_{2a-1}\gamma_{2a}\), also exhibit an isolated eigenvalue crossing zero with nonzero derivative. A neighborhood of that crossing contributes a smooth density strictly positive at zero. Consequently the central Poisson average has a strictly positive lower limit. The constants in this argument depend on \(N\); no uniform positive lower bound is asserted.

A separate argument applies to every homogeneous finite-dimensional Gaussian Hermitian pencil with more than one coefficient. Its angular Poisson average is constructible by the parameterized integration theorem of Cluckers–Miller. O-minimal monotonicity gives an extended limit at zero; Gaussian radial averaging preserves it. Together these arguments establish

\[
c_N\in(0,+\infty]
\quad\text{for every }N=8k+2\ge10.
\]

At \(N=10\), the chiral Hermitian operator basis consists exactly of grades zero, two, and four. Pure-state Parseval and the fermionic covariance bound imply

\[
\sum_{|A|=4}|\langle u,Q_Au\rangle|^2\ge10.
\]

One-dimensional coarea, with the determinant polynomial bounding the number of crossings, then gives

\[
\frac1{16}\mathbb E\operatorname{Tr}_{+}\mathbf1_I(H_{10,+})
\le\frac{210^2}{\sqrt{20\pi}}\,|I|,
\qquad
0<c_{10}\le\frac{210^2}{\sqrt{20\pi}}<\infty.
\]

The bound is deliberately crude. Higher Clifford grades invalidate this Parseval argument at large \(N\).

The seventh batch extends finiteness to the next target size. The [star Gram estimate](../work/star-gram-density.md) considers quartics containing one fixed Majorana index, so its Gram entries involve only quartic expectations. A real-rank bound gives, for every pure state in the \(N=18\) parity block,
\[
\sum_{|A|=4}\langle\psi,Q_A\psi\rangle^2
\ge\frac{13260}{3577}.
\]
Thus every simple eigenvalue has squared coefficient-gradient norm at least \(13/10731\). The same coarea argument gives a global bounded mean density and proves \(0<c_{18}<\infty\), including control near multiple-zero configurations. This also excludes every simple critical eigenvalue at that size. The bound ceases to be positive at \(N=26\), where quartic-flat states already exist. Excluding \(+\infty\) along the entire asymptotic sequence remains open.

The [upper-bound investigation](../work/density-upper-bound.md) identifies a useful second-order criterion. At a simple critical zero, if the real span of \(Q_Au\) has dimension \(r\), the eigenvalue Hessian has rank at least \(2r-2(D-1)\). Rank at least three makes that point's local spectral mass \(O(t)\) in an interval of radius \(t\). An exact stabilizer-code calculation at \(N=26\) gives a state with every quartic expectation zero but \(r=6095\); any associated simple critical zero would have Hessian rank at least \(4000\), and therefore be locally harmless for density finiteness. This treats one conditional family, not all critical or multiple-zero strata.

## Exact reduction and dynamics

Gaussian coefficients split as \(J=RU\), with \(R\sim\chi_M\), \(U\) uniform on the coefficient sphere, and independence. Setting \(r=R/\sqrt M\) gives

\[
H=rK(U),\qquad D^{-1}\operatorname{Tr}K^2=1,\qquad r\longrightarrow1
\quad\text{in probability}.
\]

At the spectral center, dilation continuity transfers any locally finite point-process limit between these ensembles. When the canonical densities are finite, their ratio is

\[
\mathbb E r^{-1}
=\sqrt{M/2}\frac{\Gamma((M-1)/2)}{\Gamma(M/2)}
=1+\frac{3}{4M}+O(M^{-2}).
\]

Hence radial norm fluctuation is removable from the precise central universality question. The remaining problem concerns the angular spectrum.

For the covariance map

\[
\mathcal S(X)=M^{-1}\sum_{|A|=4}Q_AXQ_A,
\]

each even Clifford grade \(p\) has eigenvalue

\[
\kappa_p=M^{-1}\sum_{j=0}^4(-1)^j\binom pj\binom{N-p}{4-j}.
\]

In the eigenbasis of \(H\), define the symmetric stochastic transition matrix

\[
T_{ij}=M^{-1}\sum_A|\langle u_i,Q_Au_j\rangle|^2.
\]

It obeys \(T\lambda=\kappa_4\lambda\), so, with
\(\alpha_{N,4}=(1-\kappa_4)/2\sim16/N\),

\[
\frac1D\sum_{i,j}T_{ij}(\lambda_i-\lambda_j)^2
=4\alpha_{N,4}\frac1D\operatorname{Tr}H^2.
\]

The coupling noise therefore transfers spectral weight predominantly over a polynomial energy width; it cannot be globally replaced by Haar-isotropic matrix noise. Moreover, \(\mathcal S(vv^*)\) has rank at most \(M\), precluding the usual full positive-matrix flatness estimate on a block whose dimension is exponential in \(N\). Neither obstruction rules out local sine statistics.

The [fixed-grade transfer theorem](../work/liouvillian-limit.md) now identifies a full annealed weak limit at that polynomial scale. For a deterministic Clifford monomial of fixed grade \(p\), its transition measure for \(\sqrt N(\lambda_j-\lambda_i)\) converges to a determinate law \(\mu_p=\mu_1^{*p}\). A finite Wick-forest rule gives all its moments and proves exponential integrability. For \(p=4\), the second and fourth moments are \(64\) and \(13312\), and the sixth and eighth are \(5029888\) and \(2909274112\). Exact integer enumeration checks these values and the component-convolution formula.

The joint annealed law of the initial macroscopic energy and scaled transfer converges to \(\rho_{\rm G}(E)\,dE\otimes\mu_p\). This factorization applies to fixed macroscopic tests. It gives neither uniform conditioning on shrinking central intervals nor individual microscopic matrix elements, and it does not determine the diagonal covariance \(K\).

The [first-return recursion](../work/liouvillian-recursion.md) now proves that all surviving leading recipes have positive sign and gives a closed equation for \(f(t)=\int e^{itx}\mu_1(dx)\):
\[
f'(t)=-16\int_0^t f(s)f(t-s)^3\,ds.
\]
Its [analytic consequence](../work/liouvillian-regularity.md) is
\[
-\frac1{m_{\mu_1}(z)}=z+16m_{\mu_1^{*3}}(z),
\qquad
\sup_x\mu_p([x-r,x+r])\le\min(1,\sqrt r).
\]
Thus the limiting transfer laws are atomless, with uniform Hölder distribution functions and finite fractional singular integrals below exponent \(1/2\). This also gives decay of the limiting return amplitude in time average. No bounded density or finite-\(N\) singular-integral bound is asserted; finite-\(N\) transition measures can still have diagonal atoms at zero.

The [quantitative transfer theorem](../work/quantitative-transfer.md) now gives the explicit Kolmogorov rate
\[
d_{\mathrm K}(\mu_{N,p},\mu_p)
=O_p((\log\log N)^{-1/2}).
\]
It uses an all-order Wick-counting error, a uniform exponential-moment strip, analytic continuation, and Fourier smoothing. Characteristic functions are controlled for scaled times up to \(c_p\log\log N\). This supplies a genuine finite-\(N\) estimate, but its error is vastly larger than the expected mean-spacing transition weight and it does not condition on a shrinking initial-energy window.

The exact coupling Ornstein–Uhlenbeck process gives an eigenvalue diffusion with drift coefficients \(T_{ij}/(\lambda_i-\lambda_j)\) and diagonal-noise covariance

\[
K_{ij}=M^{-1}\sum_A
\langle u_i,Q_Au_i\rangle\langle u_j,Q_Au_j\rangle.
\]

A viable local Dyson-flow argument must control these adaptive matrix elements in a growing microscopic window, match diffusion and repulsion with the same local mobility, and control the remaining drift. The fixed-direction delocalization theorem does not furnish these estimates.

## Microscopic loop criterion

The second batch gives a more direct sufficient route than a separate dynamical relaxation argument. [Bourgade–Huang, Theorem 1.9](https://arxiv.org/abs/2607.07617v1) characterizes the full Sine process through approximate resolvent loop equations. The [stationary-window note](../work/stationary-window.md) derives the exact Gaussian SYK hierarchy and isolates its two errors.

Take a deterministic candidate density \(d_N\to\rho_0=(2\pi)^{-1/2}\) and mobility \(a_N\ge a_*>0\). Put

\[
b_N=\pi Dd_N,\quad h_i(w)=(b_N\lambda_i-w)^{-1},\quad
U_{ij}=DT_{ij}/a_N,\quad C_{ij}=DK_{ij}/a_N.
\]

Choose \(w_0=ib_NN^{-\delta}\), with \(0<\delta<1/4\). The two remaining contractions are

\[
\mathfrak D_N(w)=\sum_{i,j}(U_{ij}-1)
\bigl[h_i(w)h_j(w)-h_i(w_0)h_j(w_0)\bigr],
\]

\[
\mathfrak B_N(w,v)=\sum_{i,j}(C_{ij}-\delta_{ij})h_i(w)h_j(v)^2.
\]

Their normalized weighted-moment convergence, stated precisely in the note, suffices to prove
\(\sum_i\delta_{Dd_N\lambda_i}\Rightarrow\mathrm{Sine}_2\).
A stronger sufficient condition is convergence of both contractions to zero in every fixed \(L^q\), uniformly on compact sets of nonreal arguments. No separate tightness or eigenvalue-relaxation assumption is needed for this application.

The background at \(w_0\) has been proved to converge in every fixed \(L^q\), using the supplied mesoscopic law, Gaussian concentration, and a pathwise commutator estimate. Global entrywise covariance matching is neither assumed nor valid. The two microscopic contraction estimates themselves remain open.

For the original proposition one must additionally prove eventual finite positive \(c_N\) and \(c_N/d_N\to1\). Candidate-scale point-process convergence alone does not supply those density facts.

### Covariance diagnostic

A [bounded numerical probe](../work/covariance-probe.md), with reproducible code and raw JSON, used 16 Gaussian samples each at \(N=10,18\). For adjacent central pairs, the ratio of interaction mobility \(T_{ij}\) to gap-diffusion mobility
\(g_{ij}=(K_{ii}+K_{jj}-2K_{ij})/2\)
averaged \(1.00248\pm0.00747\) and \(0.99865\pm0.00462\), respectively; uncertainties are sample-based standard errors. The representation and normalization checks passed. Both sizes have anticommutation probability close to one half, so the data do not calibrate the large-\(N\) regime or prove a limiting law.

An exact auxiliary calculation explains why shared noise deserves attention. A scalar-translation covariance component has \(\Delta C=r\,\mathbf1\mathbf1^\top\) and \(\Delta U=rI\). Its combined loop contribution is
\[
r\left(\sum_{\ell=1}^p\partial_{w_\ell}\right)
\mathbb E\prod_{\ell=1}^p s_N(w_\ell).
\]
Translation stationarity would cancel this expression while its separate terms need not be small. Such a component has not been proved to describe local SYK noise, and a literal global scalar direction is absent from the trace-zero ensemble. The calculation motivates estimating the full signed loop error, including any coherent-mode cancellation, alongside the stronger sufficient conditions above.

A subsequent [exact covariance projection](../work/coherent-mode.md) identifies a concrete nonradial direction. Set \(W=B_4-(\tau H^3/R^2)H\), where \(B_4\) is the quartic part of \(H^2\). Then
\[
K-K^{\mathrm{rad}}\succeq
\frac{\operatorname{diag}(W)\operatorname{diag}(W)^\top}{M\,\tau W^2}.
\]
The [quartic norm concentration](../work/quartic-norm-concentration.md) proves relative concentration of \(\tau W^2\) about \(y_N\sim144/N^2\). The centered quadratic spectral direction has covariance Rayleigh quotient \((1728+o_{\mathbb P}(1))D/N^6\), orthogonal to both trace and radius. A byproduct is a total-variation Gaussian limit, with error \(O(N^{-2})\), for the normalized cubic trace \(\tau H^3\). That scalar limit is not an independence statement about the microscopic spectrum.

### Central profile and translation flow

The third batch locates this mode near the center. For any fixed nonnegative smooth \(\varphi\) supported in \((-1,1)\), \(r_N=N^{-\delta}\), and \(0<\delta<1/5\), the [quartic insertion calculation](../work/quartic-insertion.md) proves

\[
\frac{\tau[W\varphi(H/r_N)]}{\tau\varphi(H/r_N)}
=-\frac{y_N}{2}\bigl(1+o_{\mathbb P}(1)\bigr).
\]

The proof combines double Gaussian integration by parts, a Hermite-two mean profile, and concentration in the polynomial-sized coefficient space. If
\(p_i=\varphi(\lambda_i/r_N)/(D\tau\varphi(H/r_N))\),
then these weights are supported in the shrinking central window and

\[
p^\top(K-K^{\mathrm{rad}})p
\ge\frac{864+o_{\mathbb P}(1)}{N^6}.
\]

This is a high-probability mesoscopic covariance lower bound. It does not establish constancy of the velocity on adjacent microscopic levels.

The [translation Ward identity](../work/translation-ward.md) constructs a coefficient vector field \(V\) with \(dH[V]=W\) and \(V\cdot J=0\). Its Gaussian integration-by-parts score is exactly
\[
S_N=(M+1)\frac{\tau H^3}{R^2},\qquad \|S_N\|_{L^q}=O_q(N).
\]
The associated flow is complete on each coefficient sphere. At time \(t=\theta/(b_N\beta_N)\), \(\beta_N=y_N/2\), its pushforward changes the full Gaussian coupling law by at most \(O(|\theta|N^3/D)\) in total variation. If the central velocity were nearly \(-\beta_N\) at microscopic resolution, this would produce local translation stationarity.

For a cutoff-aware covariance weighting, the remaining measure score is \(O((a_NN^3)^{-1})\); derivatives of the cutoff are included. The note also combines the actual adaptive \(T^W\) and \(K^W\) contributions into an exact direction-variation drift. The following estimates control its operator norm and isolate the unresolved microscopic background. Translation stationarity alone would not determine the sine process.

### Microscopic drift bound

The fourth batch controls the radial contribution directly: its complete normalized microscopic loop term is \(O((a_NM)^{-1})\), without assuming a microscopic local law. The [projected-loop identity](../work/projected-loop.md) also gives exact adaptive removal of \(W\), including its direction derivatives. The residual diffusion preserves both the radius and cubic trace. The [regular-fiber argument](../work/regular-fiber.md) now establishes global existence for almost every Gaussian initial coupling: its entire compact moment fiber is regular. Each connected component has invariant density proportional to \(X^{-1/2}\) and a positive fixed-dimensional spectral gap. No uniform mixing rate is proved.

The [coherent drift estimate](../work/coherent-drift.md) proves
\[
\|B_4\|_{\mathrm{op}},\ \|W\|_{\mathrm{op}}
=O_{L^q}(N^{-1/2}),\qquad
\|Z_W\|_{\mathrm{op}}=O_{L^q}(N^{1/2})
\]
for every fixed \(q\), using an exact conditional variance formula and Gaussian decoupling. With the fixed-fraction cutoff in \(X\), its signed \(p\)-th loop contribution satisfies
\[
\frac{|\mathcal C^W_{N,p}|}{1+\mathbb E\mathcal R_N^{p+1}}
\le
\frac{C_{p,K}}{a_NN^{3/2}}
\left\|\operatorname{Tr}|(b_NH-w_1)^{-1}|\right\|_{L^{p+1}}.
\]
An \(O(\log D)=O(N)\) bound on these absolute-trace moments would therefore make this component vanish. This approach does not require pointwise constancy of neighboring eigenvalue velocities. The sufficient counting bound permits Poisson-size fluctuations, but is not yet proved for SYK at the required resolution.

A separate [quartic contraction bound](../work/quartic-contraction.md) gives a dimension-independent coefficient-operator norm. It forces the angular Hessian of the cubic trace to have rank of order \(N^2\) at every critical point. The resulting [inverse-moment theorem](../work/coherent-inverse-moment.md) proves \(\mathbb E X^{-q}<\infty\) for every fixed \(q\) at sufficiently large \(N\), justifying uncut identities at fixed dimension. Its constants are not uniform in \(N\).

The fifth batch bypasses that lack of uniform inverse moments. The [coherent-cutoff estimate](../work/coherent-cutoff.md) combines a deterministic angular Lipschitz bound with sphere concentration to prove
\[
\mathbb P(X<y_N/16)\le Ce^{-cN^2}.
\]
The original projected covariance contractions have deterministic bounds by fixed powers of \(D\). Their omitted contribution is therefore at most \(a_N^{-1}e^{-cN^2+O_p(N)}\). The preceding absolute-trace estimate now applies to the full coherent term, with this negligible addition.

The [resolvent-mass analysis](../work/resolvent-mass.md) makes a further reduction without assuming the counting bound. Every fixed positive-order derivative in the distinguished source variable, and finite differences on fixed nonreal compact sets, are \(O((a_NN^{3/2})^{-1})\) after the appropriate loop-moment normalization, plus the same negligible cutoff error. A resolvent identity isolates the remaining insertion as
\[
B_N=\operatorname{Re}\operatorname{Tr}\!\left[A_N(b_NH-i)^{-1}\right],
\qquad
A_N=\frac{\chi_NZ_W+(V\chi_N)W}{X}.
\]
Only its mixed moments with the other resolvent traces remain in this coherent reduction. They are independent of the distinguished source variable, but are not known to vanish. The mesoscopic anchor lies an exponentially large unfolded distance away and does not determine this background from the compact-set derivative estimate. An explicit non-SYK spectrum in the same note shows that polynomial-scale laws and fixed moments alone cannot supply the absolute-trace bound.

The sixth batch shows that this background need not vanish separately. [Background cancellation](../work/background-cancellation.md) proves the sharper pathwise estimate
\[
|\operatorname{Tr}(A_NR_w)-B_N|
\le\frac{1+|w|^2}{|\operatorname{Im}w|}
\|A_N\|\,|\operatorname{Im}s_N(w)|.
\]
It uses only the original source moments in the loop normalization. The resulting centered coherent error is \(O((a_NN^{3/2})^{-1})\). Meanwhile the residual adaptive drift contains \(+A_N/M\), exactly opposite to the coherent drift \(-A_N/M\). The background therefore cancels in their sum before expectation.

The new sufficient criterion includes the explicit real counterterm \(D B_N/(a_NMb_N)\) in the residual one-point comparison and retains the residual contact comparison in a combined signed estimate. It allows the background to be nonzero and correlated with local resolvents. This closes its algebraic accounting; it does not prove the residual contraction has the required unitary value. The full constant in the loop hierarchy is retained.

The [positive-measure representation](../work/positive-loop-bootstrap.md) supplies additional first-loop structure. There is an exact even probability measure \(\widehat\nu_N\), formed by distributing the normalized \(|W_{ij}|^2\) weights along spectral intervals, such that
\[
\mathcal C^W_{N,1}(w)=
\frac{D^2}{a_NM}\int\frac{\widehat\nu_N(dx)}{(b_Nx-w)^2}.
\]
Its contribution from \(|x|\ge r\) is bounded by \(C/(a_NMr^2)\). Thus any nonvanishing annealed background must come from \(|x|\lesssim N^{-2+\delta}\), for every fixed \(\delta>0\). Positivity and finitely many moments do not control the measure inside this window; an explicit interval-mixture example demonstrates that limitation. A separate simple-spectrum commuting Gaussian pencil shows that generic Gaussian integration by parts, covariance positivity, and even an exact Gaussian mean density do not imply bounded microscopic counting moments. Both examples delimit proposed shortcuts, rather than refute SYK universality.

The [coherent-transfer calculation](../work/coherent-transfer.md) gives endpoint \(L^2\) domination and an exact commutator identity for the actual \(W\) field. The [adaptive endpoint profile](../work/coherent-endpoint.md) then bounds its Stieltjes-transform difference from the ordinary mean transform by \(C y_N\eta^{-5}\), where \(y_N\asymp N^{-2}\). The endpoint law converges to Gaussian, with smooth central profiles at widths \(N^{-\delta}\), \(\delta<2/5\). Linear endpoint counts down to \(N^{-2/5}\) give
\[
\widehat\nu_N([-r,r])\le C\left(\sqrt r+N^{-2/5}\right).
\]
The interval measure itself has the Gaussian central profile for \(\delta<1/3\). These are direct calculations for the adaptive field.

The [adaptive transfer theorem](../work/adaptive-transfer-limit.md) now identifies its \(\sqrt N\)-scaled transfer law as the same \(\mu_4\) obtained for a deterministic quartic. A seeded Wick expansion retains the dependence of \(W\) on the couplings. Its [uniform-order refinement](../work/adaptive-transfer-rate.md) proves the same \(O((\log\log N)^{-1/2})\) Kolmogorov rate. Consequently the diagonal fraction and every \(o(N^{-1/2})\) short-transfer mass vanish. Nevertheless, the diagonal atom has the polynomial lower bound \(\liminf N^2\omega_N^W(\{0\})\ge72\), so it cannot be discarded at exponential resolution.

The [joint endpoint/transfer estimate](../work/adaptive-joint-transfer.md) strengthens this to central conditioning. For the actual normalized \(W\)-weighted pair law, with endpoint \(E=\lambda_i\) and transfer \(T=\sqrt N(\lambda_j-\lambda_i)\),
\[
\mathbb P_W\{|E|\le h,\ |T|\le s\}
\le C\bigl(h+(\log N)^{-1/2}\bigr)
\bigl(\sqrt s+(\log\log N)^{-1/2}\bigr)
+Ce^{-c\sqrt{\log N}}.
\]
Joint mixed-moment counting and finite-frequency factorization prove this without assuming independence. Dividing by the actual Gaussian central endpoint profile makes the conditional short-transfer weight vanish whenever \(h_N\gtrsim(\log N)^{-1/2}\) and \(s_N\to0\), even for a mean-spacing transfer window.

The [Poisson-conditioned transfer theorem](../work/poisson-conditioned-transfer.md) now improves the endpoint width to a polynomial scale. Leaving the endpoint resolvent intact in the seeded Wick expansion gives
\[
\left|\mathbb E_{\pi_N^W}
\frac{\cos(t\sqrt N(E_2-E_1))}{E_1-z}
-m_N(z)\phi_4(t)\right|
\le\frac{C}{N(\operatorname{Im}z)^3}
\]
on a fixed small complex \(t\)-disk. Positivity at imaginary transfer time gives a uniform exponential moment for the Poisson-conditioned law. Its Kolmogorov distance to \(\mu_4\) is \(O((\log\log N)^{-1/2})\), uniformly at \(\operatorname{Im}z\ge N^{-\delta}\), \(\delta<1/3\), and bounded real energy. A positive-kernel inequality then proves
\[
\mathbb P_W\{|T|\le s\mid |E_1|\le h\}
\le C_\delta\bigl(\sqrt s+(\log\log N)^{-1/2}\bigr),
\qquad h\ge N^{-\delta}.
\]
This is derived conditioning under the actual adaptive pair law. The transfer window may be microscopic, but its endpoint conditioning remains polynomial.

The [conjugated-resolvent expansion](../work/conjugated-resolvent-expansion.md) extends this threshold to every fixed \(\delta<1/2\). An exact Gaussian integration-by-parts recursion replaces words of conjugated resolvents by mean-resolvent derivatives, with one factor \(O(N^{-1})\) for each additional pair of resolvents. At extraction depth \(K\), the remainder is \(O_K(N^{-K-1}\eta^{-2K-3})\). The supplied higher-order mean expansion, rather than the leading local law alone, bounds the finitely many required derivatives. This reaches \(\eta\ge N^{-\delta}\) for each fixed \(\delta<1/2\); constants and extraction order are not uniform at the boundary.

The resulting sharp central-window short-transfer theorem holds at those same widths. The transfer-law error remains logarithmic. The interval measure bound improves to \(\widehat\nu_N([-r,r])\le C_\delta(\sqrt r+N^{-\delta})\), which extends the annealed coherent first-loop bound to physical heights \(N^{-s}\) for every fixed \(s<9/4\), when the mobility is bounded below. None of these statements supplies a mean-spacing endpoint law.

The [growing-order estimate](../work/growing-order-control.md) now reaches the explicit height
\[
\eta_N=(\log N)^2/\sqrt N.
\]
A connected Wick-graph/tree bound controls all mean spectral cumulants and gives actual Gaussian characteristic-function decay up to time \(c\sqrt N\). This supplies mean-resolvent power bounds through order \(O(\log N/\log\log N)\). Combining them with an explicit factorial-cubed word-recursion bound proves adaptive insertion error \(O(\log^3N/N)\) uniformly for \(\eta\ge\eta_N\). Poisson-conditioned transfer convergence follows there, and sharp central conditioning holds for \(h\ge C_0\eta_N\). The interval plateau becomes \(\eta_N\), giving a vanishing coherent first loop even at \(N^{-9/4}(\log N)^{1+\epsilon}\), \(\epsilon>0\).

This argument bypasses the unquantified growing-order use of the supplied mean-law induction. Its own absolute recursion still fails to gain when \(N\eta^2=O(1)\); it gives no continuation to mean spacing.

The [annealed crossover theorem](../work/annealed-crossover.md) identifies an actual limitation of cumulant continuation. If \(R_N\) is the nearest complex zero of \(\mathcal M_N(z)=\mathbb E\tau e^{zH}\), then
\[
(e\alpha_N)^{-1/2}\le R_N\le\sqrt{12/\alpha_N},\qquad \alpha_N\sim16/N.
\]
The lower bound uses the connected-Wick estimate; the upper bound follows from the entire-function growth and exact fourth cumulant. The actual scaled logarithm converges on a fixed small disk to \(s^2/2-4s^4/3+352s^6/45+O(s^8)\). Its sixth coefficient includes a leading common-Majorana triangle correction. This proves a non-Gaussian crossover at time \(\sqrt N\), but neither locates a zero on the real-time axis nor rules out stronger real-time decay. No finer endpoint regulator is obtained.

The [extensive-zero estimate](../work/extensive-annealed-zero.md) strengthens this to order \(N\) actual complex zeros in a fixed annulus after rescaling by \(\sqrt{\alpha_N}\). Explicitly, the number inside radius \(\sqrt{50/\alpha_N}\) lies between \((32\alpha_N)^{-1}\) and \(100/(\alpha_N\log2)\). Finite-disk factorization and the exact fourth coefficient prove the lower bound. The obstruction cannot be discarded as finitely many logarithmic singularities, but its angular distribution still does not determine real-time decay.

There is a separate exact [quartic zero-bias identity](../work/quartic-zero-bias.md). For the original transition law with weights \(D^{-1}T_{ij}\), let \(X\) be uniform between its endpoints and \(d=(\lambda_i-\lambda_j)/2\). Then \(\mathbb E[d^2\mid X]=\alpha_N\) at every energy in the occupation-measure sense. Its continuous density is \(q_N(x)=\int_x^\infty y\,\rho_N(dy)\le1/2\), uniformly positive on a fixed central interval. The positive flux formula, with diagonal occupation retained, gives transition-crossing probability at most \(\sqrt{\alpha_N}\) uniformly in the crossing energy. This controls a spectral-projection Dirichlet form, not the unweighted density; the real-time identity remains signed and the calculation does not transfer automatically to adaptive \(W\).

The interval-mass bound also gives
\[
|\mathcal C^W_{N,1}(b_Ni\eta)|
\le\frac C{a_NM}
\left(\eta^{-3/2}+y_N^{1/5}\eta^{-2}+1\right).
\]
The new endpoint expansion replaces \(y_N^{1/5}\) here by \(N^{-\delta}\), for any fixed \(\delta<1/2\), with a constant depending on \(\delta\). Thus the full coherent first-loop term vanishes at physical heights \(\eta=N^{-s}\) for every fixed \(s<9/4\), when the mobility is bounded below. This is an annealed first-loop estimate at an escaping unfolded source, not a microscopic local law or a bound for all mixed loop moments.

### Residual contact

Removing radius and cubic trace forces the residual diagonal covariance to annihilate \(\mathbf1,\lambda,\lambda^2\). The [residual-contact calculation](../work/residual-contact.md) proves that replacing the unitary contact target \(\delta_{ij}\) by its orthogonal projection away from this three-dimensional span costs only
\[
O\!\left(D^{-1}+M^{-2/(p+1)}\right)
\]
in the normalized fixed-order loop moments. These exact moment constraints therefore pose no obstruction to the desired contact term.

The remaining estimate is an adaptive covariance comparison on projected resolvent vectors. It cannot hold uniformly over coefficient space: an actual quartic Cartan family has arbitrarily close adjacent central levels with zero off-diagonal quartic transition noise and positive gap diffusion, even along a fixed radius/cubic-trace fiber. This rules out a deterministic two-level isotropy shortcut. The construction does not have a probability bound uniform in \(N\), so it does not refute typical Gaussian universality.

The [polynomial-contact theorem](../work/polynomial-contact.md) extends the negligible target correction to projection onto \(\operatorname{span}\{\mathbf1,\lambda,\ldots,\lambda^r\}\), for every fixed \(r\). Its normalized error is
\[
O_{r,p,K}(D^{-1})+
O_{r,p,K}\!\left(e^{-c_{r,p}M^{1/(2r)}}\right).
\]
Gaussian polynomial concentration controls the empirical moment matrix, and the projection norm controls the exceptional event without inverse moment assumptions. Thus removing any fixed number of global spectral moments is compatible with the unitary contact target. This does not establish the corresponding adaptive covariance estimate.

The [quartic cavity identity](../work/quartic-cavity.md) identifies the removed components more precisely. If \(q_A(z)=\tau[Q_A(H-z)^{-1}]\) and \(b_A=\tau(Q_AH^2)\), its exact first and second Gaussian-chaos projections are
\[
q_A^{[1]}(z)=\frac{1+zm_N(z)}{\sqrt M}J_A,\qquad
q_A^{[2]}(z)=\frac{\mathbb E\tau[B_4(H-z)^{-1}]}{y_N}\,b_A.
\]
The residual coefficient projection annihilates both at every nonreal parameter. Its contact contraction therefore depends only on the projected chaos orders at least three. This is not independence or isotropy, because the projection itself is random.

Deleting one Gaussian coefficient also gives explicit cavity expansions whose absolute remainders tend to zero at any fixed polynomial regulator \(N^{-\delta}\), \(\delta<2\), after sufficiently many terms. The leading cavity contractions remain unevaluated, so this does not extend the local law to those scales. In particular, the triangle coefficient \(b_A\) survives deletion and is exactly independent of the deleted \(J_A\); coefficient independence cannot justify discarding it.

The [third-chaos calculation](../work/third-chaos-structure.md) shows that simply adding the gradient of \(\tau H^4\) does not remove the next chaos order. An exact sixth-moment contraction introduces \(Y=\tau(P_4H^2)^2\) with nonzero coefficient, and an explicit full-quartic witness proves its gradient is independent of the preceding spectral gradients. Four quartic tensor-contraction types span the scalar invariant space, so at most five coefficient directions, including the existing two, remove all chaos through order three algebraically. The added directions need not be spectral-moment gradients, so the earlier polynomial-contact theorem does not apply automatically.

The [third-direction estimate](../work/third-direction-control.md) now controls one of these additions. Orthogonalizing the cubic coefficient field \(C_3=(\sqrt M/2)\nabla Y^{[4]}\) against \(H,W\) leaves a direction with squared norm concentrated about
\[
\zeta_N=\mathbb E\tau C_3^2
\sim\frac{55296}{N^4}.
\]
Its lower tail is \(O(e^{-cN^{4/3}})\), enough to remove its cutoff against fixed powers of \(D\). Its Gaussian drift matrix has operator moments \(O(N^{-1})\), and its full signed microscopic loop contribution, after its own real-background subtraction, is \(O((a_NN)^{-1})\) in the required normalization. The counterterm cancels against the remaining residual drift.

The tenth batch completes this degree-three subtraction. The [pair-invariant estimate](../work/pair-invariant-control.md) controls \(F_{22}=\operatorname{Tr}_{\Lambda^2}\Phi(h)^4\), where \(h=J/\sqrt M\). Its cubic gradient and \(C_3\) have the joint scaled Gram limit
\[
M\,\operatorname{Gram}(C_3,d_{22})
\longrightarrow
\begin{pmatrix}2304&288\\288&72\end{pmatrix},
\]
so the fourth orthogonal direction has squared norm asymptotic to \(36/M\). The [one-body calculation](../work/one-body-contraction.md) identifies the remaining invariant \(F=\operatorname{Tr}(L-4R^2I/N)^2\), where \(L_{ij}=\langle\iota_i h,\iota_jh\rangle\). Its [projection theorem](../work/one-body-control.md) gives a fifth orthogonal direction of squared norm asymptotic to \(64/M\). Both have lower tails \(Ce^{-cN^{4/3}}\), physical drift norms \(O_{L^q}(N^{-1})\), and centered loop errors \(O((a_NN)^{-1})\).

The exact identity
\[
\tau H^4=(3-32/N)R^4+Y+F_{22}-2F
\]
identifies the fifth direction with the remaining fourth spectral-moment gradient, up to sign. Together the five directions annihilate the coefficient-frame chaoses \(q^{[0]},q^{[1]},q^{[2]},q^{[3]}\) at every nonreal spectral parameter. The sum of their centered errors is \(O((a_NN)^{-1})\), with exponentially negligible cutoff error. Their cutoff-defined real counterterms remain in the complementary drift.

The residual frame now consists exactly of the adaptively projected chaos orders at least four. The [equivariant-module theorem](../work/residual-chaos-gap.md) strengthens this: the actual field \(\Psi Q_4q(z)\) itself has no Gaussian chaos below degree four for every square-integrable invariant scalar multiplier \(\Psi\), including resolvent trace products and invariant cutoffs. A tensor-sign calculation shows that every cubic equivariant covariant is a quartic-invariant gradient, so pointwise orthogonality to the removed span proves this actual-frame statement. No commutation of a random projector with Gaussian chaos projection is assumed.

The [adaptive Mehler estimate](../work/mehler-bound.md) gives dimension-independent projector derivative energy and frame Dirichlet bound \(C(\mu_N(z)\eta^{-3}+\eta^{-2})\). It legitimizes Gaussian smoothing and an exact signed fourth-derivative interpolation formula for the contact. However, its certified stability requires \(1-\rho=o(\eta^2)\); at \(\eta\asymp D^{-1}\), this leaves too little noise to damp a fixed chaos gap. The signed correlation in the layer \(1-\rho\asymp D^{-2}\) remains unestimated. The direct normalized contact envelope is still \(D^2/(a_NM)\). Also, \(Y,F_{22}\) remain general coefficient invariants, so their constraints do not automatically have the polynomial-contact target correction.

The [regularized removal theorem](../work/regularized-chaos-removal.md) now permits a growing polynomial degree without pointwise Gram conditioning. For an \(L^2\)-orthonormal family of equivariant pure-chaos polynomial columns \(U\) through degree \(L\), set
\[
P_\epsilon=U(U^\top U+\epsilon I)^{-1}U^\top,\qquad Q_\epsilon=I-P_\epsilon.
\]
Under the established candidate unfolding, with \(D/b_N\) bounded, its centered fixed-order loop drift costs at most
\[
\frac C{a_N}\left[\frac{r}{N^3}+\frac{p^{(L-1)/2}\sqrt{rL}}{N\sqrt\epsilon}\right],
\]
and the low-chaos part of the actual invariantly weighted field \(\Psi Q_\epsilon q\) has norm at most \(\sqrt\epsilon\|\Psi q\|_2/2\). The equivariant dimension bound \(r_L\le(L+1)(4L+4)^{2L+2}\) allows \(L=\lfloor c\log N/\log\log N\rfloor\), \(\epsilon=N^{c-1}\), \(0<c<1\). Both errors then vanish as \(N^{-(1-c)/2+o(1)}\), for mobility bounded below and fixed loop order. The real counterterm remains in the signed comparison. This is a smooth covariance contraction, not an exact projection onto a statistic fiber, and the growing chaos gap still does not overcome the microscopic Mehler stability layer.

For the original five exact directions, the nondegenerate Gram calculation extends the global residual diffusion to almost every compact five-statistic fiber. Its conditional invariant density is proportional to \(1/(R\sqrt{XZ_2Z_3Z_4})\). Each connected component has a positive fixed-\(N\) gap; no uniform mixing estimate follows.

The [fiber-compatible regularization](../work/fiber-compatible-removal.md) now places the growing family inside that exact tangent space. With the established Gram cutoff \(\chi\), set \(V=\chi Q_4U\), \(P_\epsilon=V(V^\top V+\epsilon I)^{-1}V^\top\), and \(\widehat Q_\epsilon=Q_4-P_\epsilon\). The five invariants are preserved exactly, and every regular compact fiber carries a global diffusion with the same conditional invariant measure. At the preceding degree and regularization choices, centered drift and relative low-chaos leakage have the same vanishing asymptotic orders. The actual-frame estimate includes \(\chi\); its removal has a negligible error for fixed microscopic resolvent products, not for an arbitrary \(L^2\) multiplier without further control. No uniform fiber gap or curvature theorem for the changed covariance follows.

Polynomial regularization still leaves total coherent mobility at least \(cDN^{-10}\epsilon/(\epsilon+Cr)\), by the refined fifth-mode norm below and a pathwise covariance comparison. At the chosen growing degree this is \(DN^{-11-c-o(1)}\), hence exponentially large. Making this stronger global target order one would require \(\epsilon/(\epsilon+Cr)\lesssim N^{10}/D\), where the available drift upper bound ceases to be small. This is a limitation of the current estimates for global mobility, not a central-contact obstruction or a lower bound on the actual drift.

The [quantitative fiber estimate](../work/fiber-geometry.md) now controls whole stationary paths: the probability of encountering a fixed-fraction small normalization before time \(T\) is at most \(C(1+T)e^{-cN^{4/3}}\). This remains negligible for every \(T\le D^A\), with fixed \(A\). The weighted Ricci tensor also differs from the identity by \(O_{L^q}(\log N/N)\) at a Gaussian point on the normalization cutoff. This typical curvature bound is not a global bound on a fiber; neither it nor the path cutoff proves a uniform spectral gap or the unitary eigenvalue covariance.

The [fiber curvature path theorem](../work/fiber-curvature-path.md) strengthens this to deterministic positive weighted curvature throughout the well-conditioned part of a typical invariant fiber. The conserved pair and one-body contractions bound its derivative operators; all tangent traces are controlled by the conserved values. With probability at least \(1-C(1+T)e^{-cN^{4/3}}\), weighted Ricci stays above \(1/2\) along the entire stationary path up to \(T\). Stopped damped parallel transport contracts there. Exceptional transport contributions still prevent a global semigroup-gradient or scalar spectral-gap conclusion.

There is a separate exact [conditional frame gap](../work/orbit-frame-gap.md). Every equivariant \(V=\Lambda^4\)-valued field on a regular fiber obeys a conditional Poincaré bound with rate
\[
\lambda_\Sigma\ge\frac{N-4}{4M(4r/N+\sqrt F)},
\]
which is of order \(N^{-2}\) on typical fibers. This applies to invariant-weighted residual frames, but not to invariant scalar spectral functions. Pure Spin-orbit diffusion already has frame decay while keeping every eigenvalue fixed, so the restricted gap cannot be interpreted as eigenvalue relaxation.

The [horizontal diffusion theorem](../work/spin-horizontal-diffusion.md) removes that orientation mechanism exactly. The \(N(N-1)/2\)-column orbit Gram matrix has fixed-fraction lower tail \(Ce^{-cN^3}\), and the cutoff orbit projector can be subtracted from \(Q_4\) without changing its semigroup on any invariant scalar or its full eigenvalue-path law. The resolvent contact is unchanged pointwise because the frame was already orthogonal to orbit tangents. The removed drift is
\[
\frac{12}{(N-2)(N-3)}H+O_{L^q}(N^{-3/2})
\]
in physical operator norm, giving a controlled centered loop contribution and exponentially negligible cutoff error. Thus the frame-orientation gap is separated from the remaining spectral comparison rather than treated as evidence for it.

The [signed same-half-plane estimate](../work/same-half-contact.md) gives a genuine contact bound at microscopic regulator after averaging the common physical energy with a smooth width-\(\ell\) kernel. For \(p\) sources in one half-plane, the averaged defect is bounded by
\[
C_{p,\phi}\left(\frac1{a_NM}+\frac1{D^2}\right)\ell^{-p-1}.
\]
For two sources this vanishes at every \(\ell\gg N^{-4/3}\), and the estimate is pathwise and uniform in the Gaussian noise interpolation. It does not transfer to the specified center.

For opposite-half-plane sources, [the exact time representation](../work/noise-resolvent-contact.md) instead retains
\[
-2\pi i\int_0^\infty t e^{-2\eta t}V_\rho(t)\,dt,
\qquad V_\rho(t)\ge0.
\]
The cubic subtraction gives \(V_\rho(t)\le\rho^4\min(1,105t^8/576)\). At \(\eta\asymp D^{-1}\), the unknown correlation at \(t\asymp D\) remains. The signed interpolation error is linear in \(1-\rho\), but its current bound still requires \(1-\rho=o(D^{-2})\). Thus the mixed-half-plane and fixed-center requirements remain substantive.

The [Gaussian-circle crossing theorem](../work/weighted-density-circle.md) supplies a fixed-center result for the diagonal mobility measure. For a smooth invariant normalization cutoff, its density
\[
\kappa_\chi(E)=
\frac{d}{dE}\mathbb E\sum_i
\chi^2\langle\nabla\lambda_i,Q_4\nabla\lambda_i\rangle
\mathbf1_{\{\lambda_i\le E\}}
\]
is continuous on the real line and bounded by \(CD/N\), including at zero. Weighted crossing speeds cancel the singular coarea denominator; this mechanism does not apply to the unweighted density. The full mobility measure differs in \(L^\infty\) by at most \(CDN e^{-cN^{4/3}}\), uniformly after any Poisson regularization. Continuity or the exact finite-\(N\) boundary value of the uncut measure is not inferred from that small fixed error.

This bounds the fixed-center opposite-half diagonal contact by \(CD/(a_NN)\), improving its previous envelope by an exponential factor but still leaving an exponentially large gap to the unitary scale. The off-diagonal contact remains uncontrolled. The [spectral Dirichlet identities](../work/spectral-dirichlet-energy.md) express the full contact through energies of smoothed counts and logarithmic moduli, and identify their fixed-\(N\), energy-integrated boundary limits. A lower dynamical gap gives an energy lower bound, not the upper bound needed here. The infinite-time plateau has bound \(CN^2/D\), without a rate applicable at time \(D\).

There is now a quantitative reason to retain further coherent directions. The [five-cycle witness](../work/remaining-coherent-mobility.md) proves that \(Q_4\nabla\tau H^5\) is nonzero and, with probability bounded below, has squared norm at least \(cM^{-17}\). Thus \(\lambda_{\max}(K^{Q_4})\ge cDM^{-17}\) on that event, and the total cutoff mobility mass is at least \(cDM^{-17}\). The exponent is coarse, but this disproves a global order-one mobility comparison after five projections. It does not locate that mass at the center or exclude cancellation in the complete signed hierarchy.

The [fifth-chaos calculation](../work/fifth-chaos-insertion.md) replaces that coarse norm with its leading scale. If \(T_h\) is the homogeneous harmonic degree-five part of \(\tau H^5\) and \(C_h=(\sqrt M/5)\nabla T_h\), then
\[
\zeta_h=\mathbb E\|C_h\|^2\sim8{,}515{,}584N^{-6},\qquad
\|Q_4C_h\|^2/\zeta_h\longrightarrow1\quad\text{in }L^1.
\]
An exact enumeration of 158 five-vertex contraction graphs supplies the constant; derivative and overlap estimates control the actual old projection. The unprojected resolvent insertion has a Hermite-four profile with error \(O(\alpha_N\eta^{-7})\) after normalization. This quantitative norm also supplies the sharper global floor for the fiber-compatible regularization above.

The [actual projected central profile](../work/central-fifth-mode.md) is now proved. Set \(U=\sum_A(Q_4C_h)_AQ_A\), \(r_N=N^{-\delta}\), and \(0<\delta<1/7\). For every fixed smooth compactly supported \(\phi\),
\[
\frac{\tau[U\phi(H/r_N)]}{\zeta_h r_N}
\longrightarrow\frac{\rho_G(0)}8\int\phi
\quad\text{in }L^1.
\]
For nonzero nonnegative \(\phi\) supported in \((-1,1)\), the normalized central weights consequently satisfy \(p^\top K^{Q_4}p\ge(3{,}193{,}344+o_{\mathbb P}(1))N^{-10}\). The fourth-Hermite spectral Rayleigh quotient is \((8{,}515{,}584+o_{\mathbb P}(1))D/N^{10}\). Thus this coherent direction is present near zero, not merely somewhere in the spectrum. High-chaos frame estimates justify the projection and improve noise stability at polynomial heights; they do not extend to microscopic height. A single-column soft removal with \(\epsilon=N^{-1}\) has centered signed-loop cost \(O((a_N\sqrt N)^{-1})\), with its real counterterm retained, even though a polynomial central covariance floor remains. Neighboring-level constancy and microscopic unitary matching are not inferred.

The [mobility-wedge Rice theorem](../work/mobility-wedge-rice.md) controls a different multi-level quantity. For any measurable coefficient contraction \(0\le B\le I\), the determinant-weighted factorial density of \(r\) distinct levels is bounded by \(L_N^r(D)_r/(2\pi)^{r/2}\), where \(L_N=O(N^{-1})\) bounds eigenvalue gradients. At two microscopic intervals this gives an \(O(N^{-2})\) bound on their weighted coincidence count, including for uncut residual covariance. The determinant vanishes on collinear gradients even when their linear contact is large, so it supplies neither the off-diagonal contact estimate nor unweighted microscopic level repulsion.

## Collective-mode result

On one parity block, take even grades \(p<N/2\), with multiplicity \(\binom Np\), and exclude the identity mode \(p=0\). A complete combinatorial calculation gives, for \(N\ge18\),

\[
\frac1{D^2}\sum_{\substack{0<p<N/2\\p\ {\rm even}}}
\binom Np\left(\frac{\kappa_p}{1-\kappa_p}\right)^2
=\frac1M+\frac{12\binom{N-4}{2}}{M^2}+O(N^{-8})
\sim\frac{24}{N^4}.
\]

The [collective-mode note](../work/collective-mode-sum.md) supplies the exact moment identities, gap and multiplicity bounds, and a uniform real-frequency bound. Six small exact-rational grade-sum checks agree with those identities.

This calculation removes a particular concern in a proposed sigma-model route: the exponentially many modes and the polynomially small low-grade gap do not themselves produce an order-one normalized quadratic correction at microscopic frequency. Applying it to the actual spectral process still requires a justified reduction, nonlinear error control, the correct central density, and control of the full local counting law. A two-point calculation alone does not prove point-process convergence.

The second batch proves that this nonlinear issue is substantive. With \(\chi(\mu,\nu)\) the Clifford commutation sign,

\[
\frac1{D^2}\sum_{\mu,\nu}\kappa_\mu\kappa_\nu\chi(\mu,\nu)
=\kappa_4\longrightarrow1,
\qquad
\frac1{D^2}\sum_\mu\kappa_\mu^2=M^{-1}\longrightarrow0.
\]

Thus the small diagonal mode sum cannot control all interacting contractions. The [nonlinear-obstruction note](../work/nonlinear-obstruction.md) also identifies a fixed-order sign average in the source's approximation that tends to one, including for nonzero fixed external grade. This contradicts the stated random-sign suppression for that coefficient; it does not refute the physical sine prediction.

An [exact generating-function note](../work/generating-function.md) supplies a convergent finite-regulator determinant-ratio integral on ordinary bosonic contours and derives the Gaussian-reference identity

\[
m_N'(z)+zm_N(z)+1
=-\frac1{2M}\sum_A\mathbb E\tau[Q_A,(H-z)^{-1}]^2.
\]

The elementary residual bound is \(2\alpha_{N,4}(\operatorname{Im}z)^{-4}\). It controls fixed smoothing, but grows at microscopic resolution. A useful collective-mode approach must first retain or resum the order-one crossing contributions responsible for the Gaussian bulk profile.

## Full-space density constraint

The second density batch strengthens the conditional counterexample: even all \(N-3\) anticommuting directions sharing a fixed triple can have infinite central density with an arbitrary traceless remainder. A Pfaffian-square eigenbranch gives divergence of order \(\eta^{-1/2}\). The [full-space geometry note](../work/critical-zero-geometry.md) proves that this remainder violates a matrix partial-trace constraint obeyed by every actual quartic SYK Hamiltonian, and gives the exact allowed Clifford-grade decomposition. Thus it does not furnish a SYK counterexample.

The same note and [critical-stratum analysis](../work/critical-stratum.md) express general finiteness as bounds on resolved individual eigenvalue branches, including multiple zeros. Resolving the determinant alone loses the spectral weight and is insufficient.

A complementary [Pauli averaging theorem](../work/pauli-averaging.md) proves bounded mean density for families admitting a recursive commuting/anticommuting decomposition. The full quartic family contains an explicit four-vertex path that prevents this decomposition. The equivalent family-dependent bound
\(\mathbb E\tau e^{-tH^2}\le A_N(1+t)^{-1/2}\), with finite \(A_N\), remains a concrete sufficient target. Sharp Gaussian domination and dimension-free replacements are false for general independent Pauli families.

The third density investigation uses the actual allowed grades. [Graded density](../work/graded-density.md) proves a uniform conditional bound when the remainder lies in a multiplicity-collinear quadratic sector, and a rank bound \(D/16\) for every nonzero quartic block. It also gives a restricted spectral-mass bound for eigenvectors with sufficiently large overlap with a pure Gaussian state, and shows that a specified family of product-code simple-zero strata is locally integrable at every sufficiently large target size. General grade-three/four remainders and multiple-zero strata are still outside these results.

The fourth batch gives a full-model algebraic result: [the determinant \(\det H_{N,+}\) is irreducible over \(\mathbb C\)](../work/full-density-criterion.md) for every target \(N\). Its Cartan restriction has distinct nonproportional linear factors; adding quartic two-bit flips forces any proposed factor to contain all or none of them.

This does not settle local density integrability. The actual quartic point
\[
H_0=(Z_1-Z_2)(Z_3-Z_4)
\]
has rank \(D/4\) and determinant multiplicity \(3D/4\). Its unweighted determinant log-canonical threshold is at most \(4M/(3D)<1\) for \(N\ge34\). Thus a blanket determinant-singularity estimate cannot prove the spectral-density clause. The spectral measure counts individual eigenvalue branches additively, so this is not a counterexample to finite \(c_N\). The same note separates the fixed-\(N\) density bound from the uniform higher counting moments required by the coherent-loop estimate.

### Orthogonal-pencil criterion

The fifth density investigation gives another sufficient route. A chiral representation rewrites the mean spectral law using singular values of \(tI+A(y)\), where \(t\) is an independent Gaussian scalar and \(A(y)\) is a real orthogonal Pauli pencil. The [orthogonal-pencil theorem](../work/orthogonal-pencil-density.md) proves, uniformly for every Poisson regulator \(\eta>0\),
\[
q_\eta(A)\le\|f_0\|_\infty\,\kappa_*(A),
\qquad
\kappa_*(A)=\inf_{A=V\Lambda V^{-1}}\|V\|_{\rm op}\|V^{-1}\|_{\rm op}.
\]
The pencil is diagonalizable almost surely. Thus \(\mathbb E\kappa_*(A)<\infty\) would prove finite central density, with constants allowed to depend on \(N\). This integrability near defective coefficient strata remains unproved.

For a fixed generic pencil, the exact boundary is a sum over real eigenvalues weighted by the nuclear norms of their spectral projectors. Averaging that pointwise formula requires additional control: exceptional neighborhoods can carry regulator-dependent mass. The uniform condition-number bound supplies a sufficient domination if its expectation is finite; almost-sure diagonalizability alone does not.

The next investigation identifies a genuine limitation of stronger moment methods. An [explicit two-coefficient orthogonal Pauli pencil](../work/complex-rotation-density.md) has finite condition-number moments precisely below order two. Squared projector norms are not integrable, and rotation from its Hermitian form has a logarithmically divergent second moment. Thus an \(L^2\) estimate cannot be inserted into the proposed \(L^1\) density argument. A [tensor-family calculation](../work/condition-number-angular.md) nevertheless proves integrability with arbitrarily long Jordan chains when their reverse coefficient directions vary independently. It does not cover the coupled full quartic graph.

The [regulator-displacement identity](../work/regulator-displacement.md) gives a sufficient target that avoids eigenbasis conditioning altogether. For
\[
Z_\eta=\begin{pmatrix}-A&-i\eta I\\-i\eta I&-A^*\end{pmatrix},
\qquad
S_\eta=\sum_{\zeta\in\operatorname{spec}Z_\eta}|\operatorname{Im}\zeta|,
\]
the unweighted scalar-shift Poisson integral equals \((\pi/2)\partial_\eta S_\eta\), and concavity of the log determinant in \(\eta^2\) bounds it by \(\pi(S_\eta-S_0)/\eta\). A bound \(\mathbb E(S_\eta-S_0)\le L_N\eta\), with finite \(L_N\), would therefore prove finite central density. This averaged Lipschitz bound is unproved. The same note sharpens the alternative first-moment criterion to \(\kappa_*(A)\le\sum_\lambda\|P_\lambda\|_{\rm op}\), without squared projector norms.

A new [four-path theorem](../work/orthogonal-exception.md) does prove \(\mathbb E\kappa_*(A)<\infty\) when the four coefficient matrices have the path anticommutation graph, for every symmetric/skew signature and positive Gaussian variance. Its explicit quartic characteristic polynomial permits a complete treatment of angular exceptional intersections, including the deepest nilpotent stratum. This extends the earlier recursive graph class to a noncograph example. Adding further coupled Pauli directions is not covered, so the full quartic density problem remains open.

The [density-composition theorem](../work/density-composition.md) supplies a genuine extension mechanism. A central linear-mass bound for any homogeneous Gaussian Hermitian pencil upgrades to a global Gaussian density envelope. Exact substitution of graph modules then propagates such envelopes through admissible quotient graphs, including a five-cycle supplied by the four-path theorem. This covers arbitrarily large noncograph families. However, the [quartic module obstruction](../work/quartic-module-obstruction.md) proves that both the full quartic graph and its orthogonal-pivot graph have no nontrivial modules for every \(N\ge10\). The new induction therefore cannot reach the target family without a rule for growing prime components.

A separate [Lie-closure criterion](../work/pauli-lie-closure.md) proves globally bounded density for independent Gaussian Pauli coordinates whose real span is closed under \(i[A,B]\). Compact Cartan conjugacy forces every generic eigenvalue-gradient norm to be at least the smallest coefficient standard deviation, including persistent weight multiplicities. Coarea gives the explicit bound \(m^{3/2}/(\sigma_{\min}\sqrt{2\pi})\). The actual quartic span is not Lie closed; adding the missing directions changes the ensemble and provides no comparison. An independent Gaussian sum of three traceless Hermitian involutions with non-Pauli commutation has a logarithmically divergent density, showing why individual involutivity alone is insufficient.

### Symmetry averaging in the actual model

The [orbit comparison](../work/symmetry-density-reduction.md) now works across nonuniform cross commutation. Spin rotations collapse the \(N-3\) Gaussian coefficients sharing a fixed Majorana triple to one signed chi coefficient while preserving the full independent remainder law. Pointwise Gaussian domination then replaces that coefficient by variance \((N-3)/M\), deletes \(N-4\) directions, and transfers every nonnegative spectral observable with cost \(K_{N-3}\sim\sqrt{e(N-3)/2}\). This includes all count moments, not only mean density. A related fixed-pair Cartan reduction deletes more directions with a finite comparison constant.

These are sufficient comparisons to explicit reduced ensembles; a density or counting estimate for those ensembles remains unproved. Iteration must preserve the modified covariance. A separate [paired-sector decomposition](../work/paired-quartic-averaging.md) gives actual independent Gaussian noises in the two sectors of a quartic involution and an exact Schur-complement response formula. Flat vectors for that very noise rule out bounds uniform over arbitrary offsets or arbitrary positive matrix regulators. A valid averaging argument must retain the true joint self-energy distribution.

The [weighted-remainder analysis](../work/weighted-remainder-bound.md) now quantifies part of that problem. A signed-chi weight with exponent \(r=N-3\) regularizes a zero crossing of contact order \(k\) precisely up to \(k\le r\). Actual allowed remainders exhibit growing-order nilpotent contacts that it suppresses, but also shifted defective contacts where the conditional Poisson average diverges. Releasing the genuine independent reverse coefficients repairs the constructed family with an explicit all-regulator bound. This rules out a bound for every fixed allowed remainder while retaining a concrete joint-averaging mechanism.

The [self-energy damping estimate](../work/self-energy-damping.md) uses actual quartic Gram identities: a sector vector with small diagonal-noise gradient has many independent off-diagonal coupling directions. It gives negative moments and simultaneous bounds over eligible bare or cavity eigenvectors. For a cubic-size deleted family, the failure probability is \(e^{-cN^3+O(N^2)}\), and the worst eligible inverse-coupling expectation is \(O(N)\). The vectors must be independent of the deleted coefficients. Their resonant spectral projections and the fully adapted Schur vectors remain uncontrolled.

The [resonant and adapted refinement](../work/resonant-adapted-control.md) permits vector selection depending on those Gaussian coefficients inside an independent complex subspace of dimension \(\ell\). If the selected real Gram rank is \(r\), inverse coupling moments of order \(2p\) are finite for \(p<r/2-\ell+1\), with polynomial dependence on the conditioned Gaussian remainder. A common-triple family has \(r=N-4\) for every unit vector, without a flatness assumption. Exact scalar-pivot identities also average the resonant Gram at bare on-shell energies despite shared disorder.

There is a matching obstruction: on a positive-probability actual bare-gap event, the Schur absorption satisfies \(Y_+\le C\eta I\). Thus every adapted unit vector obeys \(\mathbb E\langle\psi,Y_+\psi\rangle^{-p}\ge c\eta^{-p}\). Uniform inverse absorption alone is impossible. The density estimate must instead control its joint occurrence with a near-zero Hermitian Schur eigenvalue. That joint bound remains open.

The [joint Schur normalization](../work/joint-schur-coarea.md) makes that remaining criterion exact. Writing the Schur complement as \(K_\eta-i\eta Z_\eta\), define \(F_\eta=Z_\eta^{-1/2}K_\eta Z_\eta^{-1/2}\). This is a compression of \(\operatorname{diag}(B_+-E,-B_-+E)\) by an isometry, so its norm has no bare-pole blowup. Its expected Poisson trace is bounded uniformly in \(\eta\) if and only if the full model's is, up to the already bounded bare-block contribution. At real crossings, the scalar-pivot coarea weight is \((1+w)/|1-w|\), where \(w\) is the squared opposite-sector component before normalization. The unbalanced part has a uniform conditional density bound \(3\sqrt{M/(2\pi)}\); only nearly equal sector weights remain dangerous. Certified actual critical zeros lie in that balanced regime, so uniform transversality there is false.

The [joint pole estimate](../work/joint-schur-pole.md) controls a further actual observable. For a bare mode \(B_-v=\mu v\), its coupling \(w=Vv\) satisfies
\[
0\le\operatorname{Im}\langle w,G_{++}(E+i\eta)w\rangle
\le\frac{(\mu-E)^2+\eta^2}{\eta}.
\]
After the actual Gaussian coupling and pivot averages, the normalized sum of resonant pole-direction responses is \(O_N(\eta^2)\). Other poles remain in the formula throughout. This does not bound the full trace on the complementary subspace. The [combined Schur result](../work/joint-schur-regularization.md) also proves an offset-independent Wegner bound for complete Gaussian cross-block noise, while identifying exactly why its uniform bilinear frame condition fails at the actual quartic critical witnesses.

### Resolved low-rank Hessian example

The earlier nine-Pauli example has a simple critical zero with Hessian rank one. The [new complete determinant identity](../work/pauli-product-integrability.md) now resolves its local density, including all nine independent coefficient directions. An invertible analytic coordinate change puts its small eigenvalue in the exact form
\[
\lambda=z^2+\alpha bc.
\]
The product \(\alpha bc\) has only a squared-logarithmic density singularity, which is integrable against the square-coordinate density. Young's convolution inequality gives a bounded local eigenvalue density. The symbolic determinant identity was checked exactly by the accompanying script.

This point remains a counterexample to a universal Hessian-rank-three argument, but is no longer an unresolved candidate for divergent density. General simple-zero and multiple-zero strata of full quartic SYK remain outside this local result.

The [annihilator criterion](../work/annihilator-cubic-test.md) adds an eigenstate-specific exclusion for the actual full quartic space. A nonzero third-order compression detects a nonconstant residual germ at an indefinite rank-two critical point. More globally, one high-Hessian-rank simple-zero witness in a fixed state's complete quartic annihilator rules out persistent product nodes throughout that annihilator, by polynomial identities for the Hessian minors.

An octad construction supplies such a witness under an explicit sector-compression hypothesis. In particular, a simple critical zero commuting with an octad that stabilizes its eigenvector cannot be a persistent indefinite rank-two product node. The construction makes no product-state assumption. It does not cover general critical states without that hypothesis, rank-zero or rank-one branches, or all multiple zeros.

The [Schur-rank extension](../work/annihilator-schur-rank.md) now permits an extra compressed kernel of complex dimension \(z\): an \(m\)-dimensional protected real tangent space gives a witness of Hessian rank at least \(m-2z\). For an octad, \(m=6(N-8)\). The construction also covers specified nonmonomial stabilizing involutions. In the relevant stabilizer setting, the compressed annihilator has no additional common kernel and every other syndrome vertex lies in a four-clique. A generic-corank conclusion requires a nonvanishing minor.

The [exact rank certificate](../work/stabilizer-rank-witness.md) supplies that minor for both the Golay-plus-pair and nonproduct \([26,13,6]\) states at \(N=26\). Their \(2048\)-dimensional octad compressions have exact rank \(2047\) over \(\mathbb F_{257}\). Integer completions make the opposite sector invertible, giving full simple critical zeros and generic full corank one. Thus the earlier Hessian bounds \(4000\) and \(5096\) apply to actual nonempty strata. A block-sum construction extends simple-zero and generic compressed-corank-one existence to the Golay family at every \(N=24m+2\).

A separate [peeling certificate](../work/annihilator-peeling.md) proves the Golay minor by nine exact octad reductions and a terminal three-state triangle with real phase product. The saved bit verifier passed. The earlier Reed–Muller obstructions at eight and sixteen retained states are now resolved by retaining additional actual sector couplings. The [RM32 rank lift](../work/rm32-rank-lift.md) finds a \(63\times63\) minor equal to \(36\bmod257\) in a sixty-four-state compression. Nine peels lift it to generic compressed corank one at \(N=34\), without forming a larger matrix.

Generic weighted sums of the resulting twenty-four- and thirty-two-Majorana blocks provide quartic-flat simple critical zeros at every \(N=8k+2\) with \(k\ge6\), and generic full and selected-octad corank one for those fixed-state annihilators. The [cross-sector Schur criterion](../work/annihilator-cross-sector.md) also gives a reusable exact cubic-return mechanism when an anticommutation cancels the quadratic return. These results establish specified nonempty critical strata at all sufficiently large sizes; they do not classify arbitrary critical states or control neighborhoods of multiple zeros.

The [critical-tube theorem](../work/critical-tube-bound.md) now supplies uniform full-neighborhood estimates around compact, gapped critical families with Hessian rank at least \(r\ge3\):
\[
\mathbb P_{\mathrm{local}}\{|\lambda-E|\le t,\ \|\nabla\lambda\|\le\epsilon\}
\le Ct\epsilon^{r-2}.
\]
It includes nonstabilizer perturbations and gives energy-local inverse-gradient moments below order \(r-2\). A [double-zero criterion](../work/multiple-zero-regularization.md) also proves bounded local density when one kernel vector is quartic-flat and the actual transition map to its partner has real rank two in \(\mathbb C\). Compact families can therefore include qualifying double collisions; low-rank transitions and higher multiplicities remain outside that cover.

For simple Hessian-rank-zero or rank-one points, [balanced critical averaging](../work/balanced-critical-average.md) identifies an exact forced radical from Spin symmetry. After removing those orbit directions by a full analytic coefficient chart, a definite annihilator compression on the remaining inverse-tangent radical yields \(O(t)\) local spectral mass, provided its dimension is at least three in rank zero or two in rank one. The availability of that definite form is not proved generally; failure has an explicit positive-semidefinite moment certificate. General linear-pencil examples in [the annihilator obstruction](../work/balanced-annihilator-average.md) and the tube note show why a remote high-rank witness alone cannot settle the low-rank boundary.

Finally, [multiple-pivot averaging](../work/multiple-pivot-density.md) constructs four actual joint sectors with independent \(O(N)\) noise in each, and proves a conditional partial Wegner bound away from simultaneous four-way balance and sector flatness. A constant-weight-code calculation shows that a closed quartic pivot group has rank at most three, and rank three permits no quartic noise supported in just one sector. Repeating the same sector pairing therefore cannot provide an unlimited averaging scheme.

The [real-form rank theorem](../work/quotient-moment-identity.md) now handles every simple zero in the complete annihilator of a state with \(a\) Golay and \(b\) Reed–Muller blocks:
\[
\operatorname{rank}_{\mathbb R}\operatorname{Hess}\lambda
\ge5495a+2263b.
\]
The complete real annihilator splits into block annihilators because all code octads lie in a single block. Real parity-sector inverse forms give the stated additive bound, rather than only a generic witness. Thus rank zero or one cannot occur at a simple zero in this family, including pure Reed–Muller products.

An [exact actual-model certificate](../work/quotient-compression-obstruction.md) nevertheless shows that strict quotient definiteness is not automatic after Spin reduction. A filtered Golay annihilator has compressed rank \(2047\) modulo \(257\); its explicit completion gives a simple zero and a non-Spin, quartic-flat inverse-tangent vector annihilating every quotient quadratic form. The [block extension](../work/quotient-positivity-scope.md) supplies this obstruction at every target \(k\ge9\). These examples have the high Hessian rank above and bounded local density. They disprove unrestricted quotient positivity, not the sufficient criterion specifically for rank-zero or rank-one points, whose general applicability remains open.

The [virtual double-transition criterion](../work/rank-one-virtual-regularization.md) treats some real rank-one double zeros: an independent partner-diagonal shift and two nondegenerate actual virtual self-energy channels suffice. The determinant's weighted leading form degenerates to \(x^2+suv\); its finite-quotient rational singularity, weighted degeneration, and real pushforward regularity give a full-neighborhood density bound. The virtual rank is not automatic at actual block collisions.

The [higher-cluster theorem](../work/higher-cluster-regularization.md) handles an isolated \(m\)-fold zero when the quartic compression supplies every Hermitian kernel entry except one flat diagonal, a rank-\((m^2-1)\) condition. A weighted Schur bound followed by independent diagonal-coordinate integration controls the whole cluster, including nearby repeated eigenvalues. Deficient kernel compressions and the remaining low-rank simple strata are not covered universally.

The [filtered Clifford frame](../work/filtered-clifford-rank.md) removes the stabilizer assumption in one complete real sector. At twenty-four Majoranas, the quadratic and quartic error spaces saturate the real parity space, forcing Hessian rank exactly \(1495\) at every simple critical zero. A real quartic-flat core with a final parity pair consequently has target-model Hessian rank at least \(5495\) at every globally simple \(N=26\) zero. Larger real-block products inherit the corresponding bounds. General nonreal target states and multiple zeros are not classified by this saturation.

An explicit [non-Spin deformation](../work/non-spin-core-family.md) also leaves the protected product-code orbits: its degree-six expectation is nonzero. Except at finitely many angles, every simple member of its complete annihilator has Hessian rank at least \(4000\). A spectator-block splitting extends actual nonempty families and this bound to every target \(k\ge9\). These are additional covered critical neighborhoods, not a classification of all critical states.

For Hessian rank one, [indefinite curvature averaging](../work/indefinite-curvature-average.md) replaces the old definite-quotient hypothesis by the existence of any annihilator compression of rank at least two. A binary cubic slice and a uniform discriminant integral prove bounded density on a full coefficient neighborhood. Failure of this sufficient condition forces all quotient compression forms to vanish or to be multiples of one fixed rank-one form. Excluding that common-radical case in the actual full model remains open; rank-zero branches require a separate argument.

The [common-radical refinement](../work/common-radical-jet.md) now needs only one nonzero quotient compression if the complete annihilator of the same critical state contains a simple zero of Hessian rank at least three. A higher-contact cubic estimate removes the remaining nonzero rank-one compression line. Under that witness assumption, the main residual case has every quotient compression zero; zero or pure-cube residual jets can still require new control. The note supplies robust corrected fourth-jet criteria and proves why the Morse correction cannot be omitted. Their universal applicability, rank-zero branches, and states without a same-state witness remain open.

The [all-state Clifford reduction](../work/rank-zero-clifford.md) extends the complementary-compression identity to every target-parity state, including nonreal, nonproduct states. With quartic error rank \(r\), projective Spin-tangent dimension \(p_{\rm eff}\), and residual compression \(C_Z\),
\[
\operatorname{rank}\operatorname{Hess}\lambda
=r-p_{\rm eff}-\dim\ker C_Z.
\]
The exact quadratic-moment bound \(\|\mu_2\|^2\le1\) determines whether the phase removes one Spin direction. Rank zero additionally forces a zero Jordan block of size at least three in every invertible quartic pivot \(A^{-1}H\). These identities locate the residual difficulty but do not bound its kernel or exclude rank zero; the positive covariance identity for \(HW\) cannot be transferred to \(H^{-1}W\).

In the equality case, [saturated quadratic states](../work/saturated-quadratic-state.md) have only finitely many possible rational canonical quadratic-stabilizer coefficient lists at each fixed \(N\). They provide an actual quartic annihilator \(B^2-I\), a nonresonant gap, and an exact weight decomposition of the complete annihilator. The spinor fibers within those lists remain unclassified; finiteness of the lists neither implies finitely many Spin orbits nor supplies a universal high-rank witness or density bound.

The earlier [block-collision regularization](../work/block-collision-regularization.md) verifies the virtual rank for Golay/RM block sums whose local blocks have unique zeros. An isolated global double zero with any nonzero quartic transition has virtual rank at least \(5495a+2263b-2\), and hence bounded local density even for a real-rank-one transition. At an \(m\)-fold collision the same construction gives rank at least \(5495a+2263b-2(m-1)^2\), but that bound alone is not a higher-collision density theorem. That argument does not cover zero transition maps, locally multiple blocks, or general deficient clusters; the next result removes the first restriction.

The [zero-transition collision theorem](../work/zero-transition-collision.md) removes that transition hypothesis: every isolated double product-block resonance with unique local zeros now has bounded density on a full coefficient neighborhood. Five nondegenerate far-curvature directions retain three uniformly large Hessian singular values after the resonant partner contributes a rank-two correction; no common-sign condition is required. A curvature-minor/Bézout band estimate works without a lower bound on the internal gap. At multiplicity \(m\), a positive partner-diagonal direction and \(5495a+2263b\ge2m+1\) suffice. This includes a deficient fourfold composition conditional on its two constituent double resonances. General larger clusters and locally multiple blocks remain outside the theorem.

## Source and failed approach

The [literature record](../work/literature-frontier.md) documents a bounded primary-source search and verifies the current versions of the two supplied 2026 mathematical references. No theorem or counterexample for the exact proposition was found. The supplied local law reaches approximately \(N^{-1/2}\), up to logarithms; conditional on order-one central density, the target spacing is of order \(2^{-N/2}\). The eigenvector theorem also covers integrable quadratic SYK and does not settle spectral correlations.

Two failures are retained because they constrain further work:

* A precise auxiliary example in [central density](../work/central-density.md) shows that three anticommuting Gaussian matrix directions with an arbitrary fixed remainder can have infinite central density. Conditioning on a few Clifford directions does not automatically provide a Wegner estimate. This example is not a counterexample to SYK.
* Polynomial-scale density control can coexist with an infinite central boundary value, and strong eigenvector delocalization can coexist with Poisson eigenvalues. Explicit examples in the literature record prevent either property from being used as the missing microscopic theorem.

## Next step

For density finiteness beyond \(N=18\), the remaining local cover must handle rank-zero branches, rank-one states with all quotient curvature forms zero or without a same-state witness, and general higher or locally multiple collisions. All isolated double product-block resonances with simple local blocks are now covered. The all-state filtered formula leaves a residual kernel to control, and the saturated quadratic-stabilizer lists leave their spinor fibers unclassified. The joint normalized-Schur, regulator-displacement, and condition-number criteria remain alternatives. Canonical density matching still needs unweighted boundary regularity; the continuous mobility-weighted density does not supply it.

For universality, retain the real counterterms and separate horizontal spectral evolution from Spin-orientation relaxation. Growing-degree removal is now compatible with exact moment fibers, but needs signed microscopic stability beyond the proved polynomial-height estimates. The fifth-mode profile establishes central coherent noise only on polynomial windows; its signed removal does not determine the remaining contact. Exact zero-bias occupation and extensive complex zeros do not extend real-time damping or the endpoint regulator. Long-time correlation or an equivalent spectral-generator estimate remains necessary. Owner requested wrap-up and a compute-budget pause; a later session must reread the entry in full and resume the unresolved proposition from [the continuation record](../work/continuation.md).
