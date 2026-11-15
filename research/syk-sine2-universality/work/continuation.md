# Continuation record

Date: 2026-11-15. This records four exploration batches. The full specified proposition is unresolved; the research goal must not be reported as proved or refuted.

## Resume

Reread [ENTRY.md](../ENTRY.md) in full, as it requires after interruption. Then read [the result](../output/RESULT.md) and this record. The authoritative problem and source boundary are in [input/README.md](../input/README.md). Do not read AGENTS2.md for this exploration, modify AGENTS.md, or edit another research unit.

## Established derivation

These are new arguments with full derivations, pending any separately commissioned independent review.

* [Finite-N foundation](finite-n-foundation.md): exact trace normalization; a diagonal quartic family with distinct parity-sector eigenvalue linear forms; almost-sure simplicity and invertibility; absolute continuity and smoothness of mean density away from zero; a strictly positive central contribution; removal of the Gaussian radius from any central point-process limit.
* [Density geometry](density-geometry.md): extended boundary-limit existence for every homogeneous Gaussian Hermitian pencil with more than one coefficient, using constructible angular integration; a coarea/root-counting lemma; finite central density at \(N=10\). In combination with the preceding note, \(c_N\in(0,\infty]\) for all target \(N\).
* [Density upper bound](density-upper-bound.md): finiteness is equivalent to a local linear mean spectral-mass bound; Hessian rank at least three suffices locally at a simple critical zero; the \(N=26\) Golay state has real quartic tangent rank \(6095\), giving conditional Hessian rank at least \(4000\). Two exact bit-arithmetic scripts preserve the code and tangent-rank calculations.
* [Microscopic route](microscopic-route.md): exact Clifford covariance eigenvalues; rank obstruction to full flatness; eigenbasis transition matrix \(T\); \(T\lambda=\kappa_4\lambda\); central-shell averaged transition variance \(64/N+o_{\mathbb P}(N^{-1})\); global annealed fourth moment \(13312/N^2+O(N^{-3})\); exact coupling OU eigenvalue equation, diagonal covariance \(K\), and radial covariance mode.
* [Collective-mode sum](collective-mode-sum.md): the normalized nonidentity sum of \([\kappa_p/(1-\kappa_p)]^2\) equals \(M^{-1}+12\binom{N-4}{2}M^{-2}+O(N^{-8})\). This is a rigorous algebraic estimate. Its interpretation as a correction to spectral statistics is conditional on an unproved spectral reduction.
* [Stationary window](stationary-window.md): exact Gaussian resolvent hierarchy; a conditional Sine₂ theorem requiring two weighted covariance defects to vanish; a mesoscopic background anchor proved in every fixed \(L^q\). The point-process conclusion uses Bourgade–Huang, arXiv:2607.07617v1, Theorem 1.9. Microscopic defect control and canonical density matching remain open.
* [Generating function](generating-function.md) and [nonlinear obstruction](nonlinear-obstruction.md): an exact convergent determinant-ratio integral; an order-one character-coupled contraction despite the small quadratic sum; a specific failure of random-sign suppression in the source's fixed-order coefficient; and an exact Gaussian-reference resolvent identity. These results do not refute universality.
* [Full-space critical geometry](critical-zero-geometry.md), [critical stratum](critical-stratum.md), and [Clifford obstruction](clifford-averaging-obstruction.md): all retained Clifford directions can fail with an arbitrary traceless remainder, but the example violates the full quartic matrix partial-trace constraint. The allowed grade decomposition and resolved-eigenbranch integrability criterion are explicit.
* [Pauli averaging](pauli-averaging.md) and [heat-kernel averaging](heat-kernel-averaging.md): a bounded-density theorem for recursively commuting/anticommuting families; an explicit failure of this hypothesis for full q4; equivalence of a family-dependent heat bound with the needed spectral-mass bound; counterexamples to universal Gaussian domination.
* [Covariance probe](covariance-probe.md): 16 samples each at \(N=10,18\), with saved code and raw JSON. The gap-based mobility ratio is close to one at these sizes. An exact scalar-translation calculation shows how the full signed loop error can cancel even when separate absolute defects do not. No actual coherent-mode decomposition or asymptotic conclusion is established.
* [Nonradial coherent mode](coherent-mode.md): after removing the radius, the quartic part of \(H^2\) gives an exact positive covariance projection. Its squared Hilbert–Schmidt norm has expectation asymptotic to \(144/N^2\). A further global covariance eigenvalue is at least a constant times \(D/N^6\) with probability bounded below. The local central profile remains unknown.
* [Quartic norm concentration](quartic-norm-concentration.md): \(\operatorname{Var}Y\le14y_N^2/M\) for \(Y=\tau B_4^2\); the radius-free norm satisfies \(X/y_N\to1\). The quadratic spectral Rayleigh quotient is \((1728+o_{\mathbb P}(1))D/N^6\). The normalized cubic trace has total-variation Gaussian approximation error at most \(2\sqrt{14/M}\).
* [Quartic insertion](quartic-insertion.md): a Hermite-two profile for \(\tau[B_4f(H)]/y_N\), with concentration. In windows \(r_N=N^{-\delta}\), \(0<\delta<1/5\), the normalized central \(W\) velocity is \(-y_N/2\) in probability. Positive weights supported in that window give \(p^\top(K-K^{\rm rad})p\ge(864+o_{\mathbb P}(1))N^{-6}\). No neighboring-level constancy is proved.
* [Translation Ward](translation-ward.md): an exact radius-preserving coefficient flow with \(dH=W\), Gaussian score \(S_N=(M+1)F/R^2\), and coupling-law TV change \(O(N^3/D)\) at the candidate translation time. Cutoff-aware weighted scores are controlled at \(O((a_NN^3)^{-1})\). Microscopic velocity and adaptive direction-variation remainders remain explicit and unbounded.
* [Graded density](graded-density.md), [graded Clifford averaging](graded-clifford-averaging.md), and [graded stratum](graded-stratum.md): a uniform conditional bound in an actual quadratic sector; minimum nonzero quartic rank \(D/16\); a Gaussian-fidelity exclusion and restricted Wegner bound; and local integrability of a specified product-code simple-zero family at every sufficiently large target size. Full grade-three/four averaging and arbitrary multiple zeros remain open.
* [Projected loop](projected-loop.md): the complete radial contribution is \(O((a_NM)^{-1})\) in normalized microscopic loop moments. A general adaptive-projection IBP theorem removes coefficient directions with their divergence drift. The radius/cubic-trace residual preserves both statistics and has weighted conditional fiber measure; it is not an independent Gaussian remainder.
* [Coherent drift](coherent-drift.md): \(\|B_4\|_{\rm op},\|W\|_{\rm op}=O_{L^q}(N^{-1/2})\) by an exact decoupled covariance computation; \(\|Z_W\|_{\rm op}=O_{L^q}(\sqrt N)\). With the fixed-fraction \(X\) cutoff, an \(O(\log D)\) absolute microscopic Stieltjes-trace moment bound closes the retained coherent loop term at \(O((a_N\sqrt N)^{-1})\).
* [Quartic contraction](quartic-contraction.md) and [coherent inverse moment](coherent-inverse-moment.md): \(\|\mathsf T(J)\|_{\rm op}\le6\sqrt2\|J\|_2\); its shifted rank forces angular cubic critical rank \(r_N\sim N^2/24\). Thus \(\mathbb EX^{-p}<\infty\) when \(2p<r_N\) and \(4p<M\). This is fixed-\(N\) integrability, with no uniform normalized inverse-moment constant.
* [Full density criterion](full-density-criterion.md): \(\det H_{N,+}\) is irreducible over \(\mathbb C\) for every target \(N\). An actual quartic point of rank \(D/4\) has determinant multiplicity \(3D/4\), so an unweighted log-canonical threshold bound already fails for \(N\ge34\). Global irreducibility does not exclude local analytic nodes. The finite-family independent-Pauli heat bound remains open.

## Unclosed question

1. **General finiteness:** exclude \(c_N=+\infty\) for all sufficiently large \(N\). Existence and positivity have been separated from this question. A local transverse crossing supplies a lower bound only.
2. **Uniform density control:** even finite \(c_N\) for each \(N\) would not prove \(c_N\to(2\pi)^{-1/2}\). The available mesoscopic law needs an additional uniform boundary-regularity input.
3. **Microscopic correlations:** the sufficient target is now the anchored \(T\) contraction and the \(K\) contact contraction in the stationary-window note, in its normalized weighted resolvent moments. Entrywise matching and a separate relaxation theorem are not necessary for that route.
4. **Collective-mode reduction:** the quadratic sum is under control, but specific nonlinear contractions remain order one. The exact finite-regulator integral is established; a microscopic resummation around the correct Gaussian background is not.

## Failed shortcut

* The mean density being absolutely continuous or smooth away from zero does not prove a finite central boundary value.
* Polynomial-scale local laws cannot be passed to \(\eta=0\) without a uniform regularity estimate.
* Fixed-direction delocalization does not control quartic matrix elements between two random eigenvectors.
* Full one-step covariance flatness fails by rank once \(D>M\), and on any spectral shell with more than \(M\) levels.
* Global Haar-type matching of \(T\) contradicts \(T\lambda=\kappa_4\lambda\).
* Full-spectrum total-variation or entropy comparison to GUE is obstructed by the polynomial-dimensional support.
* Three Clifford Gaussian directions plus arbitrary deterministic remainder need not have a finite central density: [central density](central-density.md) gives an explicit quartically flat eigenbranch.
* Increasing this conditional subfamily to all \(N-3\) directions does not repair arbitrary-remainder averaging, even with a traceless remainder. The actual q4 partial-trace and grade restrictions must be used.
* Powered covariance flatness does not suffice: the divergent three-dimensional Gaussian triangle already has a strongly flat second covariance power.
* The \(N=10\) uniform pure-state quartic gradient argument does not automatically extend to larger \(N\); [density upper bound](density-upper-bound.md) and the appended geometry example record the issue.
* The small diagonal collective-mode sum does not control nonlinear mode contractions. Fixed-order quartic commutation signs are predominantly positive and can leave order-one terms.
* Inserting a high-probability event into the exact Gaussian IBP identity is not free: derivative terms from a cutoff need explicit control.
* Finite inverse moments of \(X\) at each \(N\) do not supply uniform normalized inverse moments or microscopic exceptional-event control.
* Determinant irreducibility does not prove a finite spectral density. The actual full-q4 determinant has high-multiplicity points with unweighted threshold below one, while the spectral measure uses additive branch weights.
* A universal Hessian-rank-three claim for independent Pauli families is false. The exact nine-Pauli example in pauli-density-bridge.md has a simple critical zero of Hessian rank one and nonzero higher terms; it is not a density counterexample.

These observations limit particular routes and do not refute the SYK proposition.

## Next investigation

For the density clause, start with [full density criterion](full-density-criterion.md), then use [graded density](graded-density.md) and [critical-zero geometry](critical-zero-geometry.md) as structural input. The actual conditional subspace is
\(I_2\otimes(\mathcal C_1\oplus\mathcal C_4)\oplus\operatorname{span}\{\sigma_a\}\otimes(\mathcal C_2\oplus\mathcal C_3)\)
with zero matrix partial trace. The retained field plus a multiplicity-collinear quadratic remainder is now handled. The next useful bound must involve the actual grade-three/four Gaussian terms, noncollinear quadratic coupling, or general multiple-zero strata. The rank \(D/16\) bound excludes low-rank Pfaffian repairs but is not itself an integrability estimate. Repeating an isolated quadratic or commuting case will not close the target.

For microscopic universality, work directly with equations (6), (8)–(9), and (15) in [stationary window](stationary-window.md). The scalar background is already anchored at \(z_0=iN^{-\delta}\), \(\delta<1/4\). The remaining task is to transport the weighted \(T\) contraction to microscopic \(z\) and identify the \(K\) contact term. Every-fixed-\(L^q\) convergence is sufficient but may be stronger than necessary; the normalized weighted expectations are the actual criterion. The deterministic candidate \(d_N=\rho_0\) separates this question from the unresolved canonical-density match.

Before committing to separate absolute defect estimates, examine the combined signed right-hand side of equation (7). The common-translation calculation at the end of covariance-probe.md shows an exact Ward cancellation available in a translation-stationary setting. Establishing the relevant local stationarity or a controlled coherent-mode subtraction could be more appropriate than trying to remove each term separately. The 32 small-size samples only motivate this question; they do not establish its premise. No larger run is queued, and merely repeating these small sizes will not close the analytic gap.

The mesoscopic description of \(W=B_4-(\tau H^3/R^2)H\) and its operator norm are now proved. Do not redo them. The most direct next scalar target is the counting or absolute-trace bound in coherent-drift.md, equations (4), (19), and (22). Uniform count moments with a factor \(g_N=o(a_N\sqrt N)\) already suffice for the retained coherent component. A one-point fixed-\(N\) density bound does not supply these higher moments or their uniform constants.

The coherent contribution must be treated as a combined signed contraction of \(T^W\) and \(K^W\), not merely a diagonal covariance. The exact drift decomposition isolates explicitly harmless \(H\) and \(I\) terms; the remaining single-resolvent insertions are in coherent-drift.md, equation (21). A microscopic velocity/Ward argument remains an alternative if the scalar counting route stalls. Neither route alone handles the residual covariance, which must still reproduce the unitary loop contact term.

The radial microscopic loop term is already negligible and should not be re-proved. For the residual after radial and cubic-trace removal, projected-loop.md gives the exact moment-fiber diffusion and drift. Direct Cauchy–Schwarz still loses \(D^2/(a_NM)\) in the contact term. An improvement must exploit actual adaptive correlations or signed cancellation.

The inverse-\(X\) theorem now legitimizes uncut identities at fixed \(N\), but its compact-chart constants are uncontrolled as \(N\) grows. The limiting estimates retain a fixed-fraction cutoff in \(X\). Removing it requires uniform normalized inverse moments or a direct weighted exceptional-event bound; relative concentration of \(X\) alone is insufficient.

For the field-theory route, the exact finite-dimensional generating function is now recorded. A useful next step must resum the order-one crossing contractions before estimating the residual retarded/advanced fluctuations. Repeating the quadratic multiplicity sum or a semicircle saddle with only vanishing corrections cannot close the gap.

## Source and calculation

The bounded literature check is in [literature frontier](literature-frontier.md). Current arXiv records were retrieved successfully on 2026-11-15 and retain the supplied local-law v3 and eigenvector v1. The second batch adds the primary-source loop characterization theorem. Later batches use Tropp's Gaussian matrix-series bound and Nourdin–Peccati's scalar Stein bound, with primary citations in the relevant notes. A targeted determinantal-singularity search in batch four did not supply an applicable spectral-weight theorem; the actual multiplicity witness explains why an unweighted route fails. No new broad open-status survey was performed.

The algebraic checks use small exact combinatorial calculations. Use uv run for Python execution. The covariance probe at \(N=10,18\) completed in the second batch with 16 samples per size, approximately one second runtime and 63.9 MiB peak resident memory. The third batch used analytic derivations only. The fourth added two executed exact checks: the nine-Pauli rational Taylor jet and one nonproduct binary-code tangent rank; scripts and outcomes are in pauli-density-bridge.md and full-quartic-critical.md. No numerical process remains live. None of these checks proves a limiting spectral theorem.

## Collaboration

The first batch separated central-density geometry, exact microscopic dynamics, literature and collective modes, and a complementary density-upper-bound route. The second focused on actual conditional geometry, Pauli averaging, weighted loop equations, and the nonlinear generating function. The third connected coefficient norm concentration, the central insertion profile, and a near-invariant Ward flow. The fourth controlled the radial loop term, reduced coherent drift to spectral counting, proved fixed-dimensional inverse moments, and established determinant irreducibility and its actual singularity limitation. Exploration took priority over repeated independent checking.

Other research units had concurrent tracked and untracked changes in the shared worktree. Preserve them. Commit this unit by explicit paths and synchronize only without moving or clearing other work.
