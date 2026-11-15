# First exploration result

Date: 2026-11-15. The complete [entry](../ENTRY.md) and [authoritative problem](../input/05-syk-sine2-universality.md) were read before starting this exploration.

**The specified proposition remains unresolved.** This batch gives partial mathematical results, an exact microscopic-dynamics formulation, and a quantitative estimate relevant to a collective-mode approach. It gives neither a proof nor a refutation of central Sine₂ universality. The new derivations below are recorded in full and remain subject to independent review.

## Requirement

Write \(M=\binom N4\), \(D=2^{N/2-1}\), and \(N=8k+2\ge10\). The target uses the exact positive-parity ensemble and the deterministic boundary-value unfolding from the input; no smoothing scale or sample unfolding is substituted.

| Target clause | Current conclusion | Evidence |
| --- | --- | --- |
| Existence of the central boundary limit | Exists as an extended real number | Angular constructibility and radial averaging in [density geometry](../work/density-geometry.md) |
| Strict positivity | \(c_N>0\), allowing \(+\infty\), for every permitted \(N\) | A simple transverse zero eigenvalue in [finite-N foundation](../work/finite-n-foundation.md) |
| Finiteness for all sufficiently large \(N\) | Unresolved; proved only for \(N=10\) | Coarea bound in [density geometry](../work/density-geometry.md); remaining issue in [density upper bound](../work/density-upper-bound.md) |
| Convergence of the unfolded counting measure to Sine₂ | Unresolved | Exact dynamics and missing coefficient estimates in [microscopic route](../work/microscopic-route.md) |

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

The bound is deliberately crude. Higher Clifford grades invalidate the Parseval lower-bound argument at large \(N\). Thus the density part of the original problem has been reduced to excluding \(+\infty\), but that exclusion is not achieved for the asymptotic sequence.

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

The exact coupling Ornstein–Uhlenbeck process gives an eigenvalue diffusion with drift coefficients \(T_{ij}/(\lambda_i-\lambda_j)\) and diagonal-noise covariance

\[
K_{ij}=M^{-1}\sum_A
\langle u_i,Q_Au_i\rangle\langle u_j,Q_Au_j\rangle.
\]

A viable local Dyson-flow argument must control these adaptive matrix elements in a growing microscopic window, match diffusion and repulsion with the same local mobility, and control the remaining drift. The fixed-direction delocalization theorem does not furnish these estimates.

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

## Source and failed approach

The [literature record](../work/literature-frontier.md) documents a bounded primary-source search and verifies the current versions of the two supplied 2026 mathematical references. No theorem or counterexample for the exact proposition was found. The supplied local law reaches approximately \(N^{-1/2}\), up to logarithms; conditional on order-one central density, the target spacing is of order \(2^{-N/2}\). The eigenvector theorem also covers integrable quadratic SYK and does not settle spectral correlations.

Two failures are retained because they constrain further work:

* A precise auxiliary example in [central density](../work/central-density.md) shows that three anticommuting Gaussian matrix directions with an arbitrary fixed remainder can have infinite central density. Conditioning on a few Clifford directions does not automatically provide a Wegner estimate. This example is not a counterexample to SYK.
* Polynomial-scale density control can coexist with an infinite central boundary value, and strong eigenvector delocalization can coexist with Poisson eigenvalues. Explicit examples in the literature record prevent either property from being used as the missing microscopic theorem.

## Next step

The most direct finite-dimensional target is a SYK-specific bound on neighborhoods of small quartic eigenvalue gradients, with integrable constants over the remaining coefficients. A finite-\(N\) density bound would settle finiteness; identifying \(c_N\) asymptotically would require additional uniform regularity.

For universality, the exact stationary coupling flow gives a concrete set of quantities to estimate: local \(T_{ij}\), local \(K_{ij}\), and their accumulated errors on the relaxation time scale. A separate promising route is a rigorous collective-mode reduction using the proved quadratic sum estimate. Neither route presently supplies its essential bridge. Resume from [the continuation record](../work/continuation.md) and reread the entry in full as required.
