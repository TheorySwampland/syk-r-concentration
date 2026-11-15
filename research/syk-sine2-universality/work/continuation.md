# Continuation record

Date: 2026-11-15. This records the first exploration batch. The full specified proposition is unresolved; the research goal must not be reported as proved or refuted.

## Resume

Reread [ENTRY.md](../ENTRY.md) in full, as it requires after interruption. Then read [the result](../output/RESULT.md) and this record. The authoritative problem and source boundary are in [input/README.md](../input/README.md). Do not read AGENTS2.md for this exploration, modify AGENTS.md, or edit another research unit.

## Established derivation

These are new arguments with full derivations, pending any separately commissioned independent review.

* [Finite-N foundation](finite-n-foundation.md): exact trace normalization; a diagonal quartic family with distinct parity-sector eigenvalue linear forms; almost-sure simplicity and invertibility; absolute continuity and smoothness of mean density away from zero; a strictly positive central contribution; removal of the Gaussian radius from any central point-process limit.
* [Density geometry](density-geometry.md): extended boundary-limit existence for every homogeneous Gaussian Hermitian pencil with more than one coefficient, using constructible angular integration; a coarea/root-counting lemma; finite central density at \(N=10\). In combination with the preceding note, \(c_N\in(0,\infty]\) for all target \(N\).
* [Density upper bound](density-upper-bound.md): finiteness is equivalent to a local linear mean spectral-mass bound; Hessian rank at least three suffices locally at a simple critical zero; the \(N=26\) Golay state has real quartic tangent rank \(6095\), giving conditional Hessian rank at least \(4000\). Two exact bit-arithmetic scripts preserve the code and tangent-rank calculations.
* [Microscopic route](microscopic-route.md): exact Clifford covariance eigenvalues; rank obstruction to full flatness; eigenbasis transition matrix \(T\); \(T\lambda=\kappa_4\lambda\); central-shell averaged transition variance \(64/N+o_{\mathbb P}(N^{-1})\); global annealed fourth moment \(13312/N^2+O(N^{-3})\); exact coupling OU eigenvalue equation, diagonal covariance \(K\), and radial covariance mode.
* [Collective-mode sum](collective-mode-sum.md): the normalized nonidentity sum of \([\kappa_p/(1-\kappa_p)]^2\) equals \(M^{-1}+12\binom{N-4}{2}M^{-2}+O(N^{-8})\). This is a rigorous algebraic estimate. Its interpretation as a correction to spectral statistics is conditional on an unproved spectral reduction.

## Unclosed question

1. **General finiteness:** exclude \(c_N=+\infty\) for all sufficiently large \(N\). Existence and positivity have been separated from this question. A local transverse crossing supplies a lower bound only.
2. **Uniform density control:** even finite \(c_N\) for each \(N\) would not prove \(c_N\to(2\pi)^{-1/2}\). The available mesoscopic law needs an additional uniform boundary-regularity input.
3. **Microscopic correlations:** no argument presently proves the full local point-process law. The most concrete dynamical target is matching the random-eigenbasis coefficients \(T\) and \(K\) on a growing microscopic window, with a common mobility and controlled cumulative error.
4. **Collective-mode reduction:** the quadratic sum is under control, but nonlinear terms, contours or replicas, the correct density, and full counting statistics are not.

## Failed shortcut

* The mean density being absolutely continuous or smooth away from zero does not prove a finite central boundary value.
* Polynomial-scale local laws cannot be passed to \(\eta=0\) without a uniform regularity estimate.
* Fixed-direction delocalization does not control quartic matrix elements between two random eigenvectors.
* Full one-step covariance flatness fails by rank once \(D>M\), and on any spectral shell with more than \(M\) levels.
* Global Haar-type matching of \(T\) contradicts \(T\lambda=\kappa_4\lambda\).
* Full-spectrum total-variation or entropy comparison to GUE is obstructed by the polynomial-dimensional support.
* Three Clifford Gaussian directions plus arbitrary deterministic remainder need not have a finite central density: [central density](central-density.md) gives an explicit quartically flat eigenbranch.
* The \(N=10\) uniform pure-state quartic gradient argument does not automatically extend to larger \(N\); [density upper bound](density-upper-bound.md) and the appended geometry example record the issue.

These observations limit particular routes and do not refute the SYK proposition.

## Next investigation

For the density clause, first read the final criterion and examples in [density upper bound](density-upper-bound.md). Seek a SYK-specific small-gradient or small-ball estimate, with constants integrable over all other coefficients. At a simple critical zero, the Hessian is the real restriction of the inverse complementary Hamiltonian to the span of \(Q_Au\). Its rank, together with the codimension of any further degenerate stratum, may be more useful than a uniform first-gradient bound. A high-rank critical point can be harmless for density integrability.

For microscopic universality, work directly with the coefficient estimates at the end of the microscopic-route note. A mesoscopic shell remains too large for full covariance matching. A window of at most polynomially many nearby levels is dimensionally possible, but no adaptive isotropy estimate has been proved. A finite-window Stein or stationary-generator formulation could avoid comparing the singular full spectral laws.

For the field-theory route, start from a genuinely finite-dimensional generating function and retain its exact error accounting. The collective-mode estimate already resolves the quadratic multiplicity sum; repeating it or only recomputing two-point physics will not close the missing reduction.

## Source and calculation

The bounded literature check is in [literature frontier](literature-frontier.md). Current arXiv records were retrieved successfully on 2026-11-15 and retain the supplied local-law v3 and eigenvector v1. No exact-target theorem or counterexample was found. This is not a proof of universal absence from the literature.

The only numerical checks in this batch are small exact combinatorial calculations. They support explicit algebraic identities; no finite-size spacing simulation is being used as evidence for the limiting theorem. Use uv run for Python execution. No long-running numerical job is needed to resume these arguments.

## Collaboration

The first batch separated central-density geometry, exact microscopic dynamics, literature and collective modes, and a complementary density-upper-bound route. The research lead supplied the finite-N foundation and integrated the result. Exploration took priority over repeated independent checking, in accordance with the entry.

Other research units had concurrent tracked and untracked changes in the shared worktree. Preserve them. Commit this unit by explicit paths and synchronize only without moving or clearing other work.
