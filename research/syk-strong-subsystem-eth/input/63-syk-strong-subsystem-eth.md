# 63. Central-band strong subsystem ETH for fixed-q=4 SYK

[Main comparison table](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-63) · [Research and admission record](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/hep-th-expansion-smatrix-resurgence-thermalization-2026-10-09.md)

Stable problem ID: 63. Reviewed 2026-10-09. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

**Specified proposition.** Let $N=8k+2$, $k=1,2,\ldots$, and $n=N/2$. On $(\mathbb C^2)^{\otimes n}$, fix the Jordan–Wigner Majoranas

$$
\gamma_{2j-1}=Z^{\otimes(j-1)}\otimes X\otimes I^{\otimes(n-j)},\qquad
\gamma_{2j}=Z^{\otimes(j-1)}\otimes Y\otimes I^{\otimes(n-j)},
$$

where $X,Y,Z$ are the Pauli matrices. For independent real $J_{ijkl}\sim\mathcal N(0,1)$, set

$$
H_N=-\binom N4^{-1/2}\sum_{i<j<k<l}J_{ijkl}\gamma_i\gamma_j\gamma_k\gamma_l,
\qquad P_N=(-i)^n\gamma_1\cdots\gamma_N=Z^{\otimes n}.
$$

Let

$$
\mathcal E_N=\{\psi\in\ker(P_N-I):\|\psi\|=1,\ H_N\psi=E\psi
\text{ for some }E\in[-1,1]\}.
$$

For each fixed integer $m\ge1$ and $n>m$, define

$$
\Delta_{N,m}=\sup_{\psi\in\mathcal E_N}
\left\|\operatorname{Tr}_{m+1,\ldots,n}|\psi\rangle\langle\psi|-2^{-m}I_{2^m}\right\|_1
$$

when $\mathcal E_N\ne\varnothing$, and set $\Delta_{N,m}=2$ otherwise. Here $\|A\|_1=\operatorname{Tr}\sqrt{A^\dagger A}$. Prove that for every fixed $m\ge1$ and every $\varepsilon>0$,

$$
\lim_{k\to\infty}\Pr_J\!\left[\Delta_{8k+2,m}>\varepsilon\right]=0.
$$


**Precision A.** The ensemble, symmetry subsequence and sector, band, subsystem, norm and limiting probability are fixed. The supremum includes every normalized vector in every relevant eigenspace, so a choice of eigenbasis cannot change the assertion. The first $m$ tensor factors correspond to the first $m$ complex fermionic modes, or first $2m$ Majoranas. The subsystem remains fixed as $N$ grows.

**Scope: candidate formalization; subproblem.** This is an atlas formulation of strong diagonal ETH for a central high-temperature band, motivated by the SYK ETH literature. It is not an exact conjecture quoted from a source. In this variance-one spectral normalization, the band has order-one width. In the usual extensive normalization its energies are order $\sqrt N$, hence have vanishing energy per fermion; the local target is infinite temperature. Finite nonzero energy density, increasing subsystems and low-temperature black-hole microstates are excluded.

**Existing baseline, checked 2026-10-09.** [Hunter-Jones–Liu–Zhou, arXiv:1710.03012v3, §§3.2–3.6 and Appendix A](https://arxiv.org/pdf/1710.03012v3) supplies numerical evidence for few-body observables in Majorana SYK and identifies symmetry-forced trivial tests. [Benigni–Cipolloni, arXiv:2608.03771v3, Theorems 1.4/1.10 and introduction](https://arxiv.org/html/2608.03771v3) establishes mesoscopic local laws and weak delocalization. The newer [He, arXiv:2609.35024v1, Theorem 1.1](https://arxiv.org/html/2609.35024v1) gives near-optimal fixed-direction delocalization for every eigenvector, even for integrable $q=2$. It does not control reduced states or high-rank subsystem projectors. [Cai–Zhan–Zlokapa, arXiv:2610.05953v1, Theorem 1 and Eq. (2.20)](https://arxiv.org/html/2610.05953v1) proves fast mixing for a constructed Lindbladian Gibbs sampler, not this isolated-Hamiltonian eigenstate property.

**Pure theoretical physics: Tier 2, lower.** Establishes local thermal behavior uniformly over the worst eigenstate in a specified band of a genuine fixed-interaction-order many-body ensemble. This is additional state information beyond spectral statistics, numerical ETH tests and rank-one delocalization. It closes a substantive gap between typical-state and all-eigenstate statements, with a restricted infinite-temperature scope.

**Mathematics: Tier 2 (subdivision unresolved).** Provides uniform reduced-density-matrix concentration for eigenstates of a strongly correlated Clifford random Hamiltonian. The tier reflects this additional operator-level control; it does not assume a general universality method or elevate the result merely because the number of eigenvectors is exponential. The subdivision remains sensitive to the fixed-subsystem and central-band scope.

**Cross-field contribution.** Turns a definite many-body ETH prediction into a uniform statement about reduced density matrices. It complements [#5](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/05-syk-sine2-universality.md), which concerns eigenvalue correlations; neither conclusion follows from the other alone.

**Limits.** The probability is taken after the eigenvector supremum, not after averaging the reduced state over disorder. The result would imply thermal local values for energy-dephased states supported in this band. Off-diagonal ETH, equilibration around those values, relaxation times, entropy-suppressed fluctuation rates and Gaussian matrix-element statistics require additional results.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium confidence. Mathematics: Tier 2 lower–upper, medium confidence.

## Well-posedness and open-status check

**Verdict: PASS for the specified candidate formulation; supported open.** Quartic Clifford monomials are Hermitian, and $P_N$ is a commuting Hermitian involution. For $N\equiv2\pmod8$, particle-hole symmetry exchanges parity sectors, so it does not produce Kramers doublets inside the selected sector. The formulation nevertheless handles any accidental degeneracy by taking all normalized vectors in that eigenspace. For $n>m$, tracing the normalized positive-parity identity over the remaining factors gives exactly $I_{2^m}/2^m$, so global parity is compatible with the local thermal target.

The failure convention for an empty band prevents vacuity. The known parity-sector Gaussian global law gives positive limiting spectral mass to $[-1,1]$, so this band contains exponentially many states with probability tending to one. No density at a single energy or sample-dependent unfolding is needed.

Fixed-direction delocalization is insufficient: a local operator acts as $O_A\otimes I$ and generally has rank proportional to the full Hilbert-space dimension. Summing He's coordinatewise upper bounds over a subsystem projector does not control its weight relative to its thermal fraction. Spin-rotation invariance also does not make every eigenstate a Haar vector. A free-model control confirms the distinction: in normalized Gaussian $q=2$ SYK, occupation signs can be selected to produce a fixed one-mode polarization tending to $1/2$, while the selected energy has a Gaussian limit. Enforcing positive parity costs only $o(1)$ in both quantities. Thus a central-band state with nonthermal one-mode reduction exists with probability bounded away from zero, despite the same spin-rotation invariance. This is a derived admission diagnostic, not a quoted theorem; the $q=4$ statement requires information about interacting eigenstates.

Other apparent resolutions have different quantifiers or dynamics. [Pilatowsky-Cameo–Choi, arXiv:2409.07516v3, Theorem 1 and Proposition 1](https://arxiv.org/html/2409.07516v3) treats typical low-complexity initial states and uses averaged weak ETH under locality, translation invariance and nondegenerate energy-gap assumptions. [Sugimoto et al., arXiv:2304.04213, published Theorem 3.1](https://arxiv.org/abs/2304.04213) concerns a different ensemble with system-size-body interactions. The October SYK fast-mixing result concerns dissipative Gibbs sampling. None supplies this supremum over eigenstates of the fixed quartic Hamiltonian.

Searches through **2026-10-09**, including these current primary results and the locally cached OpenAI release catalog, located no proof or counterexample for this exact target. The ETH sources support the physical expectation; the exact central-band/subsystem prescription is authored here. This is a bounded literature and logical-scope check, not an exhaustive absence theorem or an independent verification of all cited proofs.
