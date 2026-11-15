# 5. Sine₂ limit at the spectral center of fixed-q=4 SYK

[Main comparison table](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-5) · [Review record](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 5. Reviewed 2026-09-29. **Well-posedness: Repaired. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/full-current-significance-review-2026-10-08.md#problem-5).

**Specified proposition.** For \(N=8k+2\), \(k=1,2,\ldots\), use an irreducible Hermitian Clifford representation on \(\mathbb C^{2^{N/2}}\), with \(\{\gamma_i,\gamma_j\}=2\delta_{ij}I\), and independent real \(J_{ijkl}\sim\mathcal N(0,1)\). Set
\[
H_N=-\binom N4^{-1/2}\sum_{i<j<k<l}J_{ijkl}\gamma_i\gamma_j\gamma_k\gamma_l,
\qquad P_N=(-i)^{N/2}\gamma_1\cdots\gamma_N.
\]
Let \(H_{N,+}\) be the restriction to \(\ker(P_N-I)\), of dimension \(D_N=2^{N/2-1}\), and let \(\lambda_1,\ldots,\lambda_{D_N}\) be its eigenvalues with multiplicity. Define the canonical candidate central mean density by
\[
c_N=\lim_{\eta\downarrow0}\frac{1}{\pi D_N}\mathbb E\operatorname{Tr}_{+}\frac{\eta}{H_{N,+}^2+\eta^2I}.
\]
Prove that this limit exists and lies in \((0,\infty)\) for all sufficiently large \(N=8k+2\), and that, as \(k\to\infty\),
\[
\sum_{j=1}^{D_N}\delta_{D_Nc_N\lambda_j}\ \Longrightarrow\ \mathrm{Sine}_2
\]
in distribution for the vague topology on locally finite counting measures on \(\mathbb R\). Here \(\mathrm{Sine}_2\) is the determinantal process with kernel \(K(x,y)=\sin(\pi(x-y))/[\pi(x-y)]\), extended by \(K(x,x)=1\).

**Precision A.** The original density \(\rho_N\), understood merely as a Radon–Nikodym derivative, did not specify its value at the single point zero. The Stieltjes boundary-value prescription fixes that issue, while explicitly including its positive finite existence in the claim. The restriction \(k\ge1\) removes the undefined \(N=2\) Hamiltonian. Ensemble normalization, parity operator, block dimension, energy, deterministic unfolding, target intensity, and mode of convergence are all fixed. This remains the same one-energy, one-symmetry-class subproblem.

**Scope: subproblem.** A fixed model, symmetry sector, and energy.

**Existing baseline.** The microscopic random-matrix prediction has numerical support, including [Cotler et al., revised 28 August 2018](https://arxiv.org/abs/1611.04650). [Benigni–Cipolloni, v3 dated 14 September 2026, introduction and Theorem 1.4](https://arxiv.org/html/2608.03771v3), explicitly retains the Sine-\(\beta\) prediction and proves mesoscopic local laws and delocalization, not the exponentially fine spacing limit requested here. Its \(N\bmod8\) classification assigns \(\beta=2\) to \(N\equiv2\); its parity blocks have dimension \(2^{N/2-1}\). Fresh searches through 29 September 2026 found no microscopic universality theorem or refutation for this fixed-\(q=4\) subsequence.

**Baseline refresh, 2026-10-08.** The [current arXiv record](https://arxiv.org/abs/2608.03771) still points to v3 of 14 September. Its introduction explicitly retains the microscopic Sine-β prediction, while Theorem 1.4 gives mesoscopic control. Fresh fixed-q universality searches located no theorem for the exact central Sine₂ target. The remaining gap is the point-process limit at mean-spacing scale, not the already controlled smoothed density. This is a bounded literature check, not a certification that no unindexed result exists.

**Source coverage refresh, 2026-10-09.** This review incorporates [Yukun He, *On eigenvectors of the SYK model*, v1 posted 28 September 2026, Theorem 1.1](https://arxiv.org/html/2609.35024v1). For Gaussian SYK with every even \(2\le q\le N-2\), it proves complete delocalization of all eigenvectors in any fixed deterministic unit-vector direction, at scale \(L^{-1/2+o(1)}\) with high probability, where \(L=2^{N/2}\). The direction is fixed independently of the Hamiltonian; the statement is not uniform over all unit vectors simultaneously. It includes the integrable \(q=2\) model. This eigenvector result establishes neither the Sine₂ eigenvalue limit nor ETH, so the specified proposition and current ratings remain unchanged.

**Pure theoretical physics: Tier 2, lower.** Establishes controlled eigenvalue statistics at exponentially small mean spacing in a fixed many-body chaos model, beyond the available mesoscopic density law and numerical evidence. This is new microscopic spectral information, while the one-energy, one-sector scope excludes ETH, edge statistics, low-temperature holography, and a general universality principle for chaotic Hamiltonians.

**Mathematics: Tier 2 (subdivision unresolved).** A microscopic point-process theorem for a highly correlated Clifford random-matrix sequence has independent probabilistic significance. The available mesoscopic approximation does not determine these correlations. The subdivision remains unresolved because the theorem concerns one ensemble, energy, and symmetry subsequence; no transferable universality method is assumed.

**Cross-field contribution.** Converts the RMT prediction for many-body chaos into a definite point-process limit theorem.

**Limits.** Excludes all energy regimes, ETH, dynamical chaos, a single deterministic Hamiltonian, and low-temperature holography.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium confidence. Mathematics: Tier 2 lower–upper, medium confidence. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/full-current-significance-review-2026-10-08.md#problem-5).

## Well-posedness and open-status check

**Verdict: REPAIRABLE; the repaired proposition is A and remains supported-open.** Two small literal defects deserve correction. First, \(N=8k+2\) must start at \(k=1\): at \(N=2\) the binomial normalization vanishes. Second, a density specified only through its measure is defined almost everywhere, so its value at the selected energy zero is not an invariant definition. The replacement uses the imaginary part of the expected normalized resolvent, takes its boundary value at zero, and includes finite positive existence as part of the conjecture. If the mean density is continuous there, this prescription agrees with the intended \(\rho_N(0)\). No N-dependent smoothing scale or sample-by-sample unfolding is silently substituted.

All remaining choices are consistent. The quartic Clifford products are Hermitian, and the sign matches the standard quartic convention. The chosen positive-parity block has dimension \(D_N=2^{N/2-1}\). For \(N\equiv2\pmod8\), the relevant antiunitary symmetry exchanges the two parity sectors; it does not create Kramers doublets inside the selected block. Thus the specified block, without an additional multiplicity division, belongs to the unitary class. Using the full Hilbert-space dimension in the unfolding would introduce an erroneous factor of two. Stating the parity operator and the unit-intensity sine kernel makes both conventions reviewable.

The limiting assertion is a law of random locally finite point measures in the vague topology, not only a nearest-neighbor-spacing fit or convergence of a few spectral moments. The expectation enters the deterministic scale \(c_N\); the eigenvalue process itself remains random. Global convergence to a Gaussian density does not, by itself, justify a pointwise value of the finite-N mean density or the microscopic claim. The central-density existence clause avoids assuming either fact without a specified meaning.

The source-pinned status check is particularly recent: [Benigni–Cipolloni, v3 dated 14 September 2026](https://arxiv.org/html/2608.03771v3), explicitly states the Sine-\(\beta\) prediction and supplies mesoscopic rather than exponentially microscopic control. Its refined finite-N deterministic profile is not simply the limiting Gaussian at every order. [Cotler et al.](https://arxiv.org/abs/1611.04650) provides numerical random-matrix evidence, not this mathematical limit. Searches for fixed-q SYK microscopic universality, Sine₂ proofs and subsequent 2026 developments were repeated on **29 September 2026**; no proof or counterexample was located. The unresolved step is local universality at mean-spacing scale \(D_N^{-1}\), with the stated deterministic unfolding. The current contribution and sensitivity ranges are reassessed in the 2026-10-08 paragraphs above.
