# Literature frontier

Date: 2026-11-15. This note uses the problem in `input/05-syk-sine2-universality.md` as the target and the pinned author sources as reference material. It records a bounded literature search and the exact gap between the available theorems and the requested limit. It does not certify the absence of an unindexed theorem.

## Status

No proof or counterexample for the specified fixed-$q=4$, $N\equiv2\pmod 8$, positive-parity, central Sine$_2$ point-process limit was located in this search. The two recent mathematical references still have the versions supplied to this unit: [Benigni–Cipolloni, v3 dated 14 September 2026](https://arxiv.org/abs/2608.03771), and [He, v1 dated 28 September 2026](https://arxiv.org/abs/2609.35024). These version records were retrieved successfully on the date above.

The strongest directly applicable eigenvalue input is mesoscopic. The strongest supplied eigenvector input is almost optimal delocalization against a fixed deterministic direction. Neither supplies microscopic eigenvalue correlations, a finite boundary value of the expected resolvent at zero, or comparison with an ensemble having the desired point-process limit.

## Local-law input

The source for the formulas in this section is the supplied [Benigni–Cipolloni author source](../input/arxiv-2608.03771v3/source/main.tex), especially `eq:alphanqasymp`, `theo:locallaw`, `cor:counting`, and `cor:sff`. Its $q=4$ Clifford phase is $i^6=-1$, so its normalized Hamiltonian and parity convention agree with the problem. Its positive-parity dimension is $D_N=2^{N/2-1}$.

Write

\[
M_N=\binom N4,\qquad
\alpha_{N,4}=\frac{4\binom{N-4}{3}+4\binom{N-4}{1}}{\binom N4}
=\frac{16}{N}+O(N^{-2}).
\]

For normalized block resolvent trace $s_{N,+}(z)$, Theorem 1.4 gives, for every fixed expansion order $R$ and fixed $\varepsilon\in(0,1/2)$, a deterministic profile $\Phi_R$ and the uniform high-probability estimate

\[
|s_{N,+}(E+i\eta)-\Phi_R(E+i\eta)|
\le C_R\left[
\frac{\alpha_{N,4}^{R+1}}{\eta^{2R+2}}
+\frac{\sqrt{\log M_N}}{\sqrt{M_N}\,\eta^{3/2}}
\right]
\]

on bounded energy intervals and

\[
(\log N)^\varepsilon\sqrt{\alpha_{N,4}}\le\eta\le1,
\]

outside an event of probability at most $M_N^{-10}$. The pointwise estimate has a free error threshold $0<t\le1$ and tail $C\exp(-cM_N\eta^3t^2)$, in addition to the deterministic error.

For fixed quartic interaction, the available lower smoothing scale is therefore of order $N^{-1/2}(\log N)^\varepsilon$. Conditional on an order-one central density, the target mean-spacing scale is of order $2^{-N/2}$. Increasing the fixed order $R$ improves the approximation within the theorem's domain; it does not enlarge that domain. In particular, substituting an exponentially small $\eta$ makes $\alpha_{N,4}/\eta^2$ large, so the displayed expansion is not a proof at the target scale.

The profile $\Phi_R$ is the Stieltjes transform of a signed Schwartz density made from the Gaussian density and its derivatives. It is not identified with the exact finite-$N$ mean density. The source obtains a genuine probability profile by a further modification, also with an approximation error; that operation likewise does not identify the exact boundary value at zero.

The spectral form factor corollary reaches times of order $\sqrt{\log N}$ in this normalization. This is far shorter than the inverse mean spacing, which is exponentially large if $c_N$ is of order one. A short-time form factor estimate cannot be substituted for the requested point-process convergence.

## Eigenvector input

The supplied [He author source](../input/arxiv-2609.35024v1/source/SYK_delocalization.tex), Theorem 1.1, applies to every even $2\le q\le N-2$, with Gaussian coefficients. The omitted Hamiltonian normalization affects eigenvalues but not eigenvectors. Let $L=2^{N/2}$ and let $w\in\mathbb C^L$ be any deterministic unit vector, fixed independently of the Hamiltonian. The theorem states

\[
\mathbb P\left(\max_\alpha |\langle u_\alpha,w\rangle|
\ge L^{-1/2}\exp(c\sqrt{N\log N})\right)
\le\exp\left[-\left(4c^2-\frac{\log2}{2}+o(1)\right)N\right].
\]

Choosing $c$ large enough gives an exponentially small exceptional probability. The quantifier is not a simultaneous supremum over all unit vectors: such a statement would fail by taking $w=u_\alpha$. The theorem also covers the integrable $q=2$ case. Its proof uses spin-rotation invariance to control spectral projectors and establishes eigenspace multiplicity at most two on the full Hilbert space. Those ingredients do not determine microscopic eigenvalue repulsion or higher spectral correlations in the selected block.

## Primary-source search

The search used the following query families, including variants restricted to arXiv and a post-September-2026 filter: `SYK universality 2026 Sine`, `Sachdev microscopic universality theorem`, `SYK local statistics universality rigorous`, `SYK universality theorem`, and `SYK level statistics rigorous`. The direct version records above were also opened. Most additional hits concerned double-scaled SYK, sine-dilaton gravity, non-Hermitian models, or conditional applications of random-matrix behavior.

Two relevant hits merit retaining:

* [Altland–Bagrets, *Quantum ergodicity in the SYK model*, arXiv:1712.05073](https://arxiv.org/html/1712.05073), Sections 4–7 and Appendix B, gives a replica field-theory route to the sine-kernel two-point function. Clifford monomials label nonconstant collective modes, whose contributions are studied perturbatively. The source itself distinguishes exact integration of the effective zero-dimensional model from the preceding stationary-phase approximation that produces it. Its mean-field one-point profile is semicircular, and it treats the central-density approximation as sufficient for its correlation calculation. This is useful guidance for a possible mode analysis, but it does not supply the finite-$N$ error estimate, exact deterministic unfolding, or full point-process convergence required here. A rigorous route would have to justify the reduction uniformly on microscopic energy scales and control the complete generating functional, not only its two-point prediction.
* [Golmohammadi, *Pseudorandom Dynamics in the SYK Model and Cryptographic Censorship in JT Gravity*, arXiv:2605.25178](https://arxiv.org/html/2605.25178v1), Section 2.1, labels its random-matrix ramp–plateau input as Assumption A1. Assumption 2.1 also postulates low-order Haar statistics for relative eigenbases. Consequently, this paper is not a source of the missing universality theorem, despite its abstract's reference to using random-matrix universality.

No extra independent audit of the pinned papers was attempted; the purpose of inspecting their statements was to identify usable inputs and avoid circular deductions.

## Nonimplication from smoothed density

The following elementary example makes one missing step explicit. It is not a model of SYK and is not evidence against the conjecture.

Let $\rho_G$ be the standard Gaussian density, let

\[
f(x)=\frac{\mathbf1_{0<|x|<1}}{4\sqrt{|x|}},\qquad
\rho_N=(1-e^{-N})\rho_G+e^{-N}f.
\]

Both components integrate to one. Their Stieltjes transforms satisfy

\[
|m_{\rho_N}(E+i\eta)-m_{\rho_G}(E+i\eta)|\le\frac{2e^{-N}}{\eta}.
\]

This error is smaller than every inverse power of $N$ on every polynomial smoothing scale. Nevertheless,

\[
\int\frac{\eta}{x^2+\eta^2}f(x)\,dx
=\frac{\eta^{-1/2}}2\int_0^{1/\eta}\frac{y^{-1/2}}{1+y^2}\,dy
\longrightarrow+\infty
\]

as $\eta\downarrow0$. Thus even extremely accurate polynomial-scale mean-resolvent control cannot, without an additional regularity estimate, prove that the central Stieltjes boundary value is finite. Replacing the cusp with a very narrow smooth bump similarly shows that such control does not determine the asymptotic size of a finite $c_N$.

## Nonimplication from delocalization

There is also a direct construction showing that Gaussian global density and excellent eigenvector delocalization do not imply sine statistics. Let $X_1,\dots,X_d$ be independent standard Gaussians, let $U$ be an independent Haar unitary, and set

\[
A_d=U\operatorname{diag}(X_1,\dots,X_d)U^*.
\]

For any deterministic unit vector $w$, each Haar eigenvector satisfies

\[
\mathbb P(|\langle Ue_j,w\rangle|^2\ge t)=(1-t)^{d-1},\quad 0\le t\le1.
\]

A union bound gives $\max_j|\langle Ue_j,w\rangle|=O(\sqrt{\log d/d})$ with probability tending to one. The empirical eigenvalue measure tends to the Gaussian law, and the exact mean density is Gaussian for every $d$.

But the point process $\sum_j\delta_{d\rho_G(0)X_j}$ tends to a unit-intensity Poisson process. Indeed, for any nonnegative continuous compactly supported $g$,

\[
\mathbb E\exp\left[-\sum_jg(d\rho_G(0)X_j)\right]
=\left[1-\int(1-e^{-g(d\rho_G(0)x)})\rho_G(x)\,dx\right]^d
\longrightarrow
\exp\left[-\int(1-e^{-g(y)})\,dy\right].
\]

This example isolates the missing spectral-correlation input even under full unitary invariance. Again it is a logical counterexample to a proposed inference, not a counterexample to quartic SYK.

## Research implication

A useful bridge must add information that distinguishes the eigenvalue process itself. Possible forms include microscopic resolvent correlation estimates with tightness, a justified reduction to the invariant sigma model, or a comparison theorem whose hypotheses can be established for the quartic Clifford ensemble. A proof for a Gaussian-regularized SYK matrix would still require a separate argument transferring its microscopic statistics back to the exact ensemble. The density clause requires its own regularity or spectral-averaging argument before the deterministic unfolding is justified.
