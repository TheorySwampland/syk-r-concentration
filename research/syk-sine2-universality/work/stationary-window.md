# Stationary window and loop criterion

Research date: 2026-11-15. Status: exact identities and a conditional reduction, pending separate review. The reduction identifies two weighted covariance estimates that would imply the full point-process limit. Neither estimate is proved at microscopic spectral resolution here.

## New bridge

The stationary coupling diffusion supplies more than a formal Dyson analogy. Gaussian integration by parts gives an exact resolvent hierarchy. A recent characterization theorem of [Bourgade–Huang, arXiv:2607.07617v1, Theorem 1.9](https://arxiv.org/html/2607.07617v1#Thmtheorem1.9) turns an approximate version of the unitary hierarchy into vague convergence of the complete point process. Thus the route need not first construct an approximate eigenvalue dynamics, prove its relaxation, or separately assume point-process tightness.

The obstacle is now explicit: two contractions of the quartic covariance in the adaptive eigenbasis must approach their unitary values after subtraction of a mesoscopic background. The subtraction is necessary because global covariance isotropy is false for SYK.

## Convention

Use \(M=\binom N4\), \(D=2^{N/2-1}\), \(H=M^{-1/2}\sum_AJ_AQ_A\), and \(\tau=D^{-1}\operatorname{Tr}\). The notation agrees with [the microscopic route](microscopic-route.md):

\[
T_{ij}=\frac1M\sum_A|\langle u_i,Q_Au_j\rangle|^2,
\qquad
K_{ij}=\frac1M\sum_A\langle u_i,Q_Au_i\rangle\langle u_j,Q_Au_j\rangle.
\]

Let \(d_N>0\) be an arbitrary deterministic candidate density and \(a_N>0\) a deterministic mobility. Set

\[
b_N=\pi Dd_N,\qquad y_i=b_N\lambda_i,\qquad
h_i(w)=\frac1{y_i-w},\qquad s_N(w)=\sum_i h_i(w),
\]

\[
U_{ij}=\frac D{a_N}T_{ij},\qquad
C_{ij}=\frac D{a_N}K_{ij},\qquad
\kappa_N=\frac{D^2}{a_Nb_N^2}=\frac1{a_N\pi^2d_N^2},\qquad
\epsilon_N=\frac D{a_Nb_N^2}=\frac{\kappa_N}{D}.
\tag{1}
\]

The factor \(\pi\) is intentional: the cited loop theorem uses Sine₂ with intensity \(1/\pi\). Dividing its limiting point locations by \(\pi\) gives the unit-intensity convention in the question.

No boundary-density existence is needed for the identities below. If the canonical \(c_N\) is not yet known to be finite, one may take \(d_N=(2\pi)^{-1/2}\) to investigate the eigenvalue limit separately. Identifying that scale with \(c_N\) remains a required step for the original proposition.

## Exact symmetric generator

For the coupling OU generator \(L_J=\tfrac12(\Delta_J-J\cdot\nabla_J)\), Gaussian reversibility gives

\[
\mathbb E[F L_JG]=-	frac12\mathbb E\langle\nabla_JF,\nabla_JG\rangle.
\tag{2}
\]

If \(F\) is a smooth symmetric function of \((y_1,\ldots,y_D)\), its generator after division by \(a_Nb_N^2/D\) is

\[
\mathcal L_NF
=\frac12\sum_{i,j}C_{ij}\partial_{ij}F
+\frac12\sum_{i\ne j}U_{ij}
\frac{\partial_iF-\partial_jF}{y_i-y_j}
-\frac{\epsilon_N}{2}\sum_i y_i\partial_iF.
\tag{3}
\]

In particular \(\mathbb E\mathcal L_NF=0\). The paired divided difference extends across a collision for smooth symmetric \(F\). For point-process cylinders \(F=f(\sum_i\phi_1(y_i),\ldots,\sum_i\phi_r(y_i))\), with smooth compactly supported \(\phi_j\), this is a collision-safe identity for smooth spectral matrix functions. Deriving it does not require a full joint eigenvalue density.

Equation (3) alone does not identify the invariant law: it still contains the random matrices \(C\) and \(U\). The resolvent identity below isolates precisely the contractions needed for a characterization theorem.

## Exact resolvent hierarchy

For \(R(w)=(b_NH-wI)^{-1}\),

\[
D+w s_N(w)=\frac{b_N}{\sqrt M}\sum_AJ_A\operatorname{Tr}(Q_AR(w)),
\qquad
\partial_{J_A}R(w)=-\frac{b_N}{\sqrt M}R(w)Q_AR(w).
\]

Take \(F=\prod_{r=2}^p s_N(w_r)\), with every \(w_r\notin\mathbb R\). Integration by parts in each Gaussian coefficient gives, exactly,

\[
\begin{aligned}
0={}&\mathbb E\left[
\left(\kappa_N+\epsilon_N w s_N(w)
+\sum_{i,j}U_{ij}h_i(w)h_j(w)\right)F\right]\\
&+\sum_{r=2}^p\mathbb E\left[
\left(\sum_{i,j}C_{ij}h_i(w)h_j(w_r)^2\right)
\prod_{\substack{\ell=2\\\ell\ne r}}^p s_N(w_\ell)\right].
\end{aligned}
\tag{4}
\]

For example,

\[
\frac1M\sum_A\operatorname{Tr}(Q_AR(w)Q_AR(w))
=\sum_{i,j}T_{ij}h_i(w)h_j(w),
\]

and the product of two traces contracts to \(\sum_{i,j}K_{ij}h_i(w)h_j(v)^2\). These formulas explain the two different covariance matrices in (4).

There are no omitted collision terms or spectral-tail cutoffs. For fixed \(N\) and nonreal arguments, all resolvent derivatives used in this calculation are bounded, so Gaussian integration by parts is legitimate on the whole probability space.

Define the defects

\[
\mathcal A_N(w)
=\kappa_N-1+\epsilon_N w s_N(w)
+\sum_{i,j}(U_{ij}-1)h_i(w)h_j(w),
\tag{5}
\]

\[
\mathcal B_N(w,v)
=\sum_{i,j}(C_{ij}-\delta_{ij})h_i(w)h_j(v)^2.
\tag{6}
\]

Since

\[
\partial_v\frac{s_N(w)-s_N(v)}{w-v}
=\sum_i h_i(w)h_i(v)^2,
\]

(4) is equivalent to

\[
\begin{aligned}
&\mathbb E[(s_N(w)^2+1)F]
+\sum_{r=2}^p\mathbb E\left[
\partial_{w_r}\frac{s_N(w)-s_N(w_r)}{w-w_r}
\prod_{\substack{\ell=2\\\ell\ne r}}^p s_N(w_\ell)\right]\\
&\qquad=-\mathbb E[\mathcal A_N(w)F]
-\sum_{r=2}^p\mathbb E\left[\mathcal B_N(w,w_r)
\prod_{\substack{\ell=2\\\ell\ne r}}^p s_N(w_\ell)\right].
\end{aligned}
\tag{7}
\]

The left side is precisely the \(\beta=2\) bulk loop hierarchy, with its prescribed constant \(+1\). Unlike a claim that \(U\) is close to the all-ones matrix globally, (5) includes the necessary scalar correction \(\kappa_N-1\). The earlier exact relation \(T\lambda=\kappa_4\lambda\) forbids such global matching without a correction.

## Conditional convergence criterion

For fixed \(p\) and a compact \(K\subset\mathbb C\setminus\mathbb R\), let

\[
\mathcal R_N=\max_{1\le r\le p}|s_N(w_r)|.
\]

Suppose, uniformly for \(w_1,\ldots,w_p\in K\),

\[
\frac{\mathbb E[|\mathcal A_N(w_1)|\mathcal R_N^{p-1}]}{1+\mathbb E\mathcal R_N^{p+1}}\longrightarrow0,
\tag{8}
\]

and, for \(p\ge2\),

\[
\frac{\sum_{r=2}^p\mathbb E[|\mathcal B_N(w_1,w_r)|\mathcal R_N^{p-2}]}{1+\mathbb E\mathcal R_N^{p+1}}\longrightarrow0.
\tag{9}
\]

Then (7) meets the approximate loop criterion in Bourgade–Huang, Theorem 1.9, using the whole sample space as its high-probability event. Each \(s_N\) is a particle-generated Nevanlinna function. Their theorem implies

\[
\sum_i\delta_{Dd_N\lambda_i}\ \Longrightarrow\ \mathrm{Sine}_2
\]

with the unit-intensity convention of the problem.

This is a sufficient condition on two weighted contractions, rather than on each matrix element of \(K\) and \(T\). It does not assume independent eigenvalue noises, a microscopic local law, or a separate convergence of correlation densities. It still requires control at microscopic resolvent arguments; (8)–(9) are not consequences of the known mesoscopic law.

To obtain the original canonical unfolding from this conclusion, it suffices additionally to prove \(0<c_N<\infty\) eventually and \(c_N/d_N\to1\). Deterministic dilation then transfers the limit. Neither assertion follows merely from the candidate-scale convergence.

The source theorem also permits a high-probability event inside its expectations. Equation (4), however, was derived without such an event. Inserting an indicator after integration by parts is not justified: its derivative can produce boundary terms. A truncated application would require smooth cutoffs and explicit control of their derivative contribution.

## Controlled mesoscopic anchor

The scalar correction in (5) can be anchored at a scale already controlled by the supplied local law. This avoids guessing the contribution of distant levels.

Assume \(d_N\to\rho_0:=(2\pi)^{-1/2}\) and \(a_N\ge a_*>0\). Choose a fixed \(\delta\in(0,1/4)\), and set

\[
\eta_0=N^{-\delta},\qquad z_0=i\eta_0,\qquad w_0=b_Nz_0.
\]

Although \(w_0\) diverges in unfolded coordinates, \(z_0\) is safely in the mesoscopic regime. Let \(G_0=(H-z_0)^{-1}\), \(m_0=\tau G_0\), and \(\mathcal S(X)=M^{-1}\sum_AQ_AXQ_A\). Direct substitution gives

\[
\mathcal A_N(w_0)
=\kappa_N\bigl[1+z_0m_0+\tau\mathcal S(G_0)G_0\bigr]
-\left[\left(\frac{m_0}{\pi d_N}\right)^2+1\right].
\tag{10}
\]

We now show \(\mathcal A_N(w_0)\to0\) in every fixed \(L^q\). First,

\[
\tau\mathcal S(G)G-\tau G^2
=\frac1{2M}\sum_A\tau[Q_A,G]^2.
\tag{11}
\]

Using \([Q_A,G]=G[H,Q_A]G\), trace orthogonality, and the fact that every quartic set anticommutes with exactly \(\alpha M\) quartic sets, one obtains the pathwise bound

\[
\left|\tau\mathcal S(G)G-\tau G^2\right|
\le\frac{2\alpha R^2}{\eta^4},
\qquad R^2=\tau H^2,\quad \eta=\operatorname{Im}z>0.
\tag{12}
\]

Here \(\tau[H,Q_A]^*[H,Q_A]=(4/M)\sum_{B:\,Q_AQ_B=-Q_BQ_A}J_B^2\). Thus the right side of (12) has size \(O_{L^q}(\alpha\eta^{-4})\).

Gaussian concentration, using orthogonality of the quartic monomials, gives for each fixed \(q\)

\[
\|m(z)-\mathbb Em(z)\|_{L^q}\le\frac{C_q}{\sqrt M\eta^2},
\qquad
\|m'(z)-\mathbb Em'(z)\|_{L^q}\le\frac{C_q}{\sqrt M\eta^3}.
\tag{13}
\]

The second estimate follows from \(\partial_{J_A}m'(z)=-2M^{-1/2}\tau(Q_AG^3)\). The exact mean IBP identity says that the bracket \(1+zm+\tau\mathcal S(G)G\) has zero expectation. Combining (11)–(13) therefore bounds its \(L^q\)-norm by

\[
C_q\left(M^{-1/2}\eta^{-3}+\alpha\eta^{-4}\right)=o(1)
\quad\text{at }\eta=\eta_0.
\tag{14}
\]

The supplied local law, or its deterministic mean estimate plus (13), gives \(m_0\to i\pi\rho_0\) in every fixed \(L^q\). Since \(d_N\to\rho_0\) and \(\kappa_N\) is bounded, (10) proves the asserted anchor convergence. This argument uses only mesoscopic control and exact Gaussian estimates.

Now define the anchored covariance defect

\[
\mathcal D_N(w)=\sum_{i,j}(U_{ij}-1)
\bigl[h_i(w)h_j(w)-h_i(w_0)h_j(w_0)\bigr].
\tag{15}
\]

Then

\[
\mathcal A_N(w)=\mathcal A_N(w_0)+\mathcal D_N(w)
+\epsilon_N\bigl[w s_N(w)-w_0s_N(w_0)\bigr].
\tag{16}
\]

The last term is negligible in the normalized moment criterion: \(\epsilon_N=O(D^{-1})\), \(\epsilon_Nw_0s_N(w_0)=O_{L^q}(\eta_0/a_N)\), and \(\mathbb E\mathcal R_N^p\le1+\mathbb E\mathcal R_N^{p+1}\). The anchor term is also negligible by Hölder, with exponent \((p+1)/2\).

Consequently, under these scale and mobility assumptions, it is enough to prove (8) with \(\mathcal A_N\) replaced by \(\mathcal D_N\), together with (9). This is the main usable reduction: the unknown one-point covariance must be compared between a microscopic argument and a controlled mesoscopic anchor, while the second covariance must reproduce the unitary contact term. No global entrywise covariance matching is required.

One stronger but simpler sufficient condition is convergence to zero of \(\mathcal D_N(w)\) and \(\mathcal B_N(w,v)\) in every fixed \(L^q\), uniformly on nonreal compact sets. Hölder then supplies all the weighted versions. Such convergence is not presently proved.

## Conditional symmetry does not close the defect

The Gaussian coupling law is invariant under \(\operatorname{Spin}(N)\), acting by conjugation on the spinor block and by \(\wedge^4\mathbb R^N\) on its coefficients. The latter real representation is irreducible for the present \(N\ge10\). Conditioning on the full eigenvalue vector preserves this invariance. Schur's lemma therefore gives

\[
\mathbb E[V_{ii}^AV_{jj}^B\mid\lambda]
=\delta_{AB}\,\mathbb E[K_{ij}\mid\lambda],
\]

\[
\mathbb E[V_{ij}^A\overline{V_{ij}^B}\mid\lambda]
=\delta_{AB}\,\mathbb E[T_{ij}\mid\lambda],
\tag{17}
\]

and

\[
\mathbb E[J_AV_{ii}^B\mid\lambda]=\delta_{AB}\frac{\lambda_i}{\sqrt M},
\qquad
\mathbb E[J_AJ_B\mid\lambda]=\delta_{AB}R^2.
\tag{18}
\]

The scalar functions on the right of (17) remain unknown. Conditional Cauchy–Schwarz recovers only the already-known radial lower bound

\[
\mathbb E[K\mid\lambda]-\frac{\lambda\lambda^\top}{MR^2}\succeq0.
\]

Gaussian integration by parts in an individual coefficient, followed by (17)–(18), reproduces the sum of the previous Stein identities divided by \(M\). It gives no additional relation that forces \(K\) and \(T\) to their local unitary values. The vanishing of the mixed moment in (18) at the center does not fix the size of either covariance.

For a finite selected eigenvalue marginal \(X=(\lambda_{i_1},\ldots,\lambda_{i_r})\), suppose a density \(p\), collision integrability, and the required weak derivatives are available. Conditional reversibility then yields

\[
\overline b_a p=\frac12\sum_b\partial_b(\overline K_{ab}p),
\qquad
\nabla\log p=\overline K^{-1}(2\overline b-\operatorname{div}\overline K)
\tag{19}
\]

where the second formula additionally assumes invertibility. The coarea expression for \(p\), on a regular locus of the marginal map, contains \((\det K^I)^{-1/2}\). Both approaches leave the conditional covariance and the conditional force from unobserved levels unknown. They therefore reformulate, rather than resolve, the same closure problem. The resolvent hierarchy (4) avoids these extra marginal regularity assumptions.

## Next estimate

The concrete next target is a bound for the anchored contraction (15) and the contact contraction (6), tested against products of microscopic resolvents. The exact channel eigenvalues, energy-width moment, and mesoscopic law are useful input, but none currently controls these adaptive contractions at \(\operatorname{Im}z\asymp D^{-1}\).

This route improves the formulation of the gap: proving the normalized weighted defects vanish would invoke an existing point-process characterization theorem. It does not yet settle that vanishing, finite large-N central density, or canonical unfolding.

## Source

* [Bourgade–Huang, *Loop Equations Characterize Random Matrix Statistics*, arXiv:2607.07617v1](https://arxiv.org/abs/2607.07617v1): Assumption 1.4 specifies the hierarchy; Theorem 1.9 turns its normalized approximate form into vague point-process convergence. Its normalization is intensity \(1/\pi\). The source was accessed on 2026-11-15.
* [Supplied Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Theorem `theo:locallaw` and the mean estimate preceding its proof: mesoscopic input for (10)–(14).
* [Microscopic route](microscopic-route.md): exact covariance channel, radial mode, and energy-local transition identities used here.

The finite-marginal and conditional Spin calculations were developed with the `dbm_coefficients` subagent. No independent review is claimed.
