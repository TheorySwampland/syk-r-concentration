# Positive phase transport under Gaussian breaking

Status: complete proposed conditional positive-measure identity and finite-resolution consequence, not independently reviewed. Convex spectral weighting exactly compares phase-overlap transport with the susceptibility of the actual independent cubic breaking block. It removes the explicit three-level coherence without discarding the Gaussian radius response. The comparison holds conditionally on the entire real cavity and has an explicit diagonal correction bounded by $C/(N^2\eta)$ at physical resolution $\eta$. Its unconditional macroscopic transport profile converges in total variation to the Gaussian density after normalization. These are averaged transport statements; the maximum exact-eigenstate rigidity remains unresolved.

The [entry](../ENTRY.md) was reread in full. This continues [radial phase flow](radial-phase-flow.md) through a positive weighted identity, retaining the actual covariance rather than making it diagonal in the instantaneous eigenbasis.

## Setup

Use physical normalization $K=\sqrt N H_N$, fix a coordinate Majorana $\gamma_a$, and set

$$
K=K_0+V,\qquad
K_0=\frac12(K+\gamma_aK\gamma_a),\qquad
V=\frac12(K-\gamma_aK\gamma_a),\qquad
\mathsf T=\gamma_aC.
$$

On the selected parity sector, $\mathsf T^2=1$. In a $\mathsf T$-real basis, $K_0$ is real symmetric and $V$ is imaginary antisymmetric and Hermitian. Conditional on $K_0$,

$$
V=\sum_{\alpha=1}^{m}g_\alpha X_\alpha,
\qquad g_\alpha\sim\mathcal N(0,1),
\qquad m=\binom{N-1}{3},
\qquad \sum_\alpha X_\alpha^2=4I.
\tag{1}
$$

The matrices $X_\alpha$ are the actual physical incident-quartic coefficient matrices, with magnitude $\sqrt{N/\binom N4}$. They are not replaced by independent matrix entries.

Let $K\psi_j=\lambda_j\psi_j$, $U=(\psi_1,\ldots,\psi_D)$, $D=2^{N/2-1}$, and write

$$
\mathcal S=U^{\mathsf T}U,\qquad
p_{jk}=|\mathcal S_{jk}|^2,
\qquad f_j=p_{jj},
$$

$$
c_{jk}=\sum_\alpha|\langle\psi_j,X_\alpha\psi_k\rangle|^2,
\qquad \Delta_{jk}=\lambda_j-\lambda_k.
\tag{2}
$$

Both $p$ and $c$ are symmetric and nonnegative. Unitarity of $\mathcal S$ and (1) give

$$
\sum_kp_{jk}=1,\qquad \sum_kc_{jk}=4.
\tag{3}
$$

Almost-sure simplicity gives unambiguous ordered rays. Smooth trace identities below remain valid at degeneracy through continuous divided differences; no lower gap estimate is needed for them.

## Convex spectral weighting cancels the coherence

Let $\Phi\in C^2(\mathbb R)$ be convex, with bounded second derivative and at most quadratic growth. First hold a deterministic cavity and breaking direction fixed, and write $K(s)=K_0+sV_\theta$. The exact transposition identity from the radial note is

$$
2s\,U^\dagger V_\theta U
=\Lambda-\mathcal S^\dagger\Lambda\mathcal S.
$$

Symmetry of $p_{jk}$ therefore gives

$$
\boxed{
4s\frac{d}{ds}\operatorname{Tr}\Phi(K(s))
=\sum_{j,k}\Delta_{jk}
\bigl(\Phi'(\lambda_j)-\Phi'(\lambda_k)\bigr)p_{jk}
\ge0.
}
\tag{4}
$$

This is a deterministic positive identity for the actual eigenstate overlap matrix. The three-level term in the individual phase-flow equation is absent because (4) differentiates a trace spectral potential. It does not assert that any individual $f_j$ decreases.

At the actual Gaussian draw, $s\,d/ds$ is the incident coefficient Euler derivative, and its action on the trace potential is $\operatorname{Tr}(\Phi'(K)V)$. Gaussian integration by parts gives, conditionally on $K_0$,

$$
\mathbb E_g\operatorname{Tr}(\Phi'(K)V)
=\mathbb E_g\sum_\alpha
\operatorname{Tr}\bigl(X_\alpha D\Phi'(K)[X_\alpha]\bigr).
$$

The spectral Hessian formula then proves

$$
\boxed{
\begin{aligned}
\frac14\mathbb E_g\sum_{j,k}
\Delta_{jk}\bigl(\Phi'(\lambda_j)-\Phi'(\lambda_k)\bigr)p_{jk}
={}&\mathbb E_g\sum_j\Phi''(\lambda_j)c_{jj}\\
&+\mathbb E_g\sum_{j\ne k}
\frac{\Phi'(\lambda_j)-\Phi'(\lambda_k)}{\Delta_{jk}}c_{jk}.
\end{aligned}
}
\tag{5}
$$

Every term on both sides is nonnegative. At a coincident eigenvalue the divided difference is $\Phi''$, its continuous value. Bounded $\Phi''$ makes (5) integrable without an inverse-gap hypothesis.

The actual radius score has not been set to zero. It has been evaluated by Gaussian integration by parts as the positive Hessian on the right of (5). The matrix elements $c_{jk}$ still depend on the same full eigenvectors as $p_{jk}$.

## Equality of positive energy measures

Let $\ell_{x,y}$ be the probability measure obtained by pushing uniform $t\in[0,1]$ to $(1-t)y+tx$; set $\ell_{x,x}=\delta_x$. Conditional on $K_0$, define

$$
\mu_{\rm ph}
=\frac1{4D}\mathbb E_g\sum_{j,k}
\Delta_{jk}^2p_{jk}\,\ell_{\lambda_j,\lambda_k},
\qquad
\mu_{\rm noise}
=\frac1D\mathbb E_g\sum_{j,k}
c_{jk}\,\ell_{\lambda_j,\lambda_k}.
\tag{6}
$$

These are finite positive measures. Since

$$
\frac{\Phi'(x)-\Phi'(y)}{x-y}
=\int_0^1\Phi''((1-t)y+tx)\,dt,
$$

equation (5), applied to arbitrary nonnegative compactly supported continuous $\Phi''$, is precisely

$$
\boxed{\mu_{\rm ph}=\mu_{\rm noise}.}
\tag{7}
$$

Both measures have total mass four. For the noise side this follows directly from (3). For the phase side it also follows from the pointwise identity $\sum_{j,k}\Delta_{jk}^2p_{jk}=4\operatorname{Tr}V^2$ and $\mathbb E_gV^2=4I$.

Split the noise measure into its $j\ne k$ and $j=k$ parts:

$$
\mu_{\rm noise}=\mu_{\rm noise}^{\rm off}+\mu_{\rm noise}^{\rm diag},
\qquad
\mu_{\rm noise}^{\rm diag}
=\frac1D\mathbb E_g\sum_jc_{jj}\delta_{\lambda_j}.
$$

The deterministic phase-gradient estimate in [radial phase flow](radial-phase-flow.md) is

$$
c_{jj}=\|\nabla_g\lambda_j\|_2^2
\le\frac C{N^2}(1-f_j).
$$

Consequently the discrepancy after dropping diagonal noise is itself a positive measure, with a controlled total mass:

$$
\boxed{
\mu_{\rm ph}-\mu_{\rm noise}^{\rm off}
=\mu_{\rm noise}^{\rm diag}\ge0,
\qquad
\|\mu_{\rm noise}^{\rm diag}\|_{m TV}
\le\frac C{N^2}\mathbb E_g\left[1-\frac1D\sum_jf_j\right]
\le\frac C{N^2}.
}
\tag{8}
$$

This bound holds conditionally on the real cavity. It uses the cubic coefficient transition estimate and does not require the eigenvectors to be independent of the breaking coefficients.

## A finite-resolution comparison

Use the positive Poisson kernel

$$
h_\eta(x)=\frac{\eta}{\pi(x^2+\eta^2)},
\qquad\eta>0,
$$

and define the continuous divided-difference kernel

$$
\mathcal K_{E,\eta}(x,y)
=\int_0^1h_\eta((1-t)y+tx-E)\,dt.
\tag{9}
$$

For $x\ne y$ this equals

$$
\frac{\arctan((x-E)/\eta)-\arctan((y-E)/\eta)}{\pi(x-y)},
$$

and on the diagonal it is $h_\eta(x-E)$. In every case $0\le\mathcal K_{E,\eta}\le1/(\pi\eta)$.

Put

$$
\mathcal T_\eta(E)
=\frac1{4D}\mathbb E_g\sum_{j,k}
\Delta_{jk}^2p_{jk}\mathcal K_{E,\eta}(\lambda_j,\lambda_k),
$$

$$
\mathcal Q_\eta^{\rm off}(E)
=\frac1D\mathbb E_g\sum_{j\ne k}
c_{jk}\mathcal K_{E,\eta}(\lambda_j,\lambda_k).
$$

Convolving (8) with the kernel proves, simultaneously for every real center $E$ and every $\eta>0$,

$$
\boxed{
\begin{aligned}
\mathcal T_\eta(E)-\mathcal Q_\eta^{\rm off}(E)
&=\frac1D\mathbb E_g\sum_jc_{jj}h_\eta(\lambda_j-E)\ge0,\\
\sup_E\bigl|\mathcal T_\eta(E)-\mathcal Q_\eta^{\rm off}(E)\bigr|
&\le\frac C{N^2\eta}
\mathbb E_g\left[1-\frac1D\sum_jf_j\right]
\le\frac C{N^2\eta}.
\end{aligned}
}
\tag{10}
$$

Thus the absolute comparison error tends to zero at every physical resolution $\eta_N\gg N^{-2}$. This is an identity between conditional mean transport statistics, not a local law or a relative-error estimate for either statistic. In variance-one energy units the smoothing width is $\eta_N/\sqrt N$. No claim about the maximum eigenstate follows from averaging before this comparison.

## A rank-cut susceptibility identity

There is a complementary nonsmooth version for a fixed ordered cut $r$. Let $F_r(K)=\sum_{j>r}\lambda_j(K)$ be the upper Ky Fan sum. The radial identity becomes

$$
2\operatorname{Tr}(P_{>r}V)
=\sum_{j>r,\,k\le r}(\lambda_j-\lambda_k)p_{jk}.
$$

Convex Gaussian integration by parts, together with [the absence of singular Ky Fan curvature](global-degeneracy-curvature.md), therefore gives

$$
\boxed{
\mathbb E_g\sum_{j>r,\,k\le r}
(\lambda_j-\lambda_k)p_{jk}
=4\mathbb E_g\sum_{j>r,\,k\le r}
\frac{c_{jk}}{\lambda_j-\lambda_k}.
}
\tag{11}
$$

The statement holds for almost every cavity, and hence unconditionally. The global degeneracy codimension result gives the corresponding conditional statement by slicing the coefficient space; the convex spectral Hessian has no singular mass on these almost-everywhere slices. The finite Gaussian Hessian mass supplies the required weighted first inverse-gap integrability. Unweighted or squared inverse-gap integrability is not asserted.

Nonnegative deterministic combinations of cuts preserve positivity. Equation (11) compares phase transport across an ordered spectral cut with the actual incident-noise susceptibility. It does not identify the two individual edge weights $p_{jk}$ and $c_{jk}$.

## Unconditional calibration from the quartic Euler identity

The resulting energy profile has an exact unconditional normalization in terms of the ordinary spectral law. This part is an Euler consequence, related to the degree-four sampler identity already recorded in [sampler energy resolution](sampler-energy-resolution.md); it is a calibration of the new comparison rather than a separate mixing mechanism.

For the $N$ coordinate breaking blocks, every quartic term is incident to exactly four labels, so

$$
\sum_{a=1}^NV_a=4K.
$$

Permutation invariance of the iid ensemble then gives, for each fixed coordinate and deterministic spectral test,

$$
\mathbb E\tau(\Phi'(K)V_a)
=\frac4N\mathbb E\tau(K\Phi'(K)).
\tag{12}
$$

Here $\tau=D^{-1}\operatorname{Tr}$ is the selected-sector normalized trace. Let $\overline\mu_{\rm ph}$ denote (6) after averaging over the cavity as well. Taking $\Phi''=h$ and an antiderivative with derivative zero at $-\infty$ gives

$$
\boxed{
\overline\mu_{\rm ph}(dE)
=\frac4N\mathbb E\tau\bigl(K\mathbf1_{\{K\ge E\}}\bigr)\,dE.
}
\tag{13}
$$

The density is nonnegative because $\tau K=0$. Its integral is four because $\mathbb E\tau K^2=N$.

Push $\overline\mu_{\rm ph}/4$ forward under $E\mapsto E/\sqrt N$. Its density in variance-one units is exactly

$$
a_N(x)=\mathbb E\tau\bigl(H_N\mathbf1_{\{H_N\ge x\}}\bigr).
\tag{14}
$$

The supplied parity-sector Gaussian global law and the uniform second-moment bound imply, at every fixed $x$,

$$
a_N(x)\longrightarrow\int_x^\infty u\rho_G(u)\,du=\rho_G(x).
$$

Indeed first-moment uniform integrability controls the unbounded factor $u$, and the limiting Gaussian measure has no atom at the cutoff. Since $a_N\ge0$ and $\int a_N=\mathbb E\tau H_N^2=1$, Scheffé's lemma gives

$$
\boxed{\int_{\mathbb R}|a_N(x)-\rho_G(x)|\,dx\longrightarrow0.}
\tag{15}
$$

Thus this normalized, annealed phase-transport energy measure converges to the Gaussian profile in total variation. The ordinary discrete spectral measure itself is not being claimed to converge in total variation.

## Remaining diagonal distinction

Equations (5), (7), and (10) are positive comparisons with the actual independent breaking covariance and no microscopic gap assumption. They remove the explicit three-level coherence by changing the observable to convex spectral transport. The actual Gaussian score is retained through its Hessian counterpart.

The price is the factor $\Delta_{jk}^2$ on the phase side. It annihilates every diagonal $p_{jj}=f_j$, and the segment average further combines different pairs of endpoint energies. A family of one-energy convex tests does not supply an edgewise two-energy comparison or control the unresolved near-zero-frequency mass. Recovering the original rigidity maximum requires additional information at that level, with disorder-dependent eigenstate selection retained. Neither the positive measure equality nor its Gaussian macroscopic profile is promoted to vanishing phase rigidity or strong subsystem ETH.

The later [two-resolvent comparison](sign-reversed-resolvent.md) retains the phase atom and both endpoint energies. Its positive operator criterion controls every exact row and has dimension-free conditional concentration after a smooth central cutoff. The conditional mean remains unproved, and the individual row loop retains a projector-derivative correction that disappears only after summing all rows.
