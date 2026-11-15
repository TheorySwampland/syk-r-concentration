# Radial phase flow in the real cavity

Status: complete proposed exact flow identities and positive iid response estimates, not independently reviewed. Rescaling the independent imaginary breaking block gives logistic phase damping plus an explicit three-level coherent term. The actual iid ensemble also satisfies a uniform lower bound on radial eigenvector susceptibility proportional to the fourth power of phase rigidity, while eigenvalue diffusion has a factor proportional to its deficit. These results do not control the coherent term or prove vanishing rigidity.

The [entry](../ENTRY.md) was reread in full. This is a forward continuation of [the phase-rigidity reduction](phase-rigidity-reduction.md), with the cavity held fixed while its independent cubic breaking amplitude changes. It does not repeat the geometric ceiling or assume microscopic gaps have a deterministic lower bound.

## A genuine radial eigenvector parameter

Fix $a$ and write the selected positive-parity physical Hamiltonian as

$$
K=\sqrt N H_N=K_0+V,
\qquad \mathsf T=\gamma_aC,
\qquad \mathsf T^2=1.
$$

In a fixed $\mathsf T$-real basis, $K_0$ is real symmetric, and $V$ is imaginary antisymmetric and Hermitian. The two coefficient blocks are independent. There are

$$
m=\binom{N-1}{3}
$$

independent real standard Gaussian incident coefficients $g$. Write $g=R\theta$, $R=|g|$, and define

$$
s=R/\sqrt m,\qquad
V_\theta=\sqrt{\frac N{\binom N4}}\sqrt m
\sum_T\theta_T\Gamma_{aT},
\qquad K(s)=K_0+sV_\theta,
\tag{1}
$$

with harmless overall signs absorbed into the Hermitian quartics $\Gamma_{aT}$. The radius, direction, and cavity are mutually independent. The actual ensemble is evaluated at the random $s$, whose conditional density is

$$
\rho_m(s)=Z_m^{-1}s^{m-1}e^{-ms^2/2},\qquad s>0.
\tag{2}
$$

Only the breaking block is rescaled in (1). Thus $s$ changes eigenvectors and is not the global Gaussian radius of the entire Hamiltonian. Although $s\to1$ in probability, replacing the actual random $s$ by one inside an eigenprojector would require additional quantitative continuity; it is not done here.

The [global degeneracy theorem](global-degeneracy-curvature.md) also removes crossing boundaries for almost every such pencil. On $s>0$, the map from full coefficient coordinates and $s$ to $(J_{\rm even},sJ_{\rm odd})$ is a submersion. The preimage of the codimension-at-least-two degeneracy set has dimension at most $M-1$ in the $M+1$ dimensional domain. Its projection onto the $M$ coefficient coordinates has measure zero. Together with the almost-sure simple cavity at $s=0$, this gives smooth ordered eigenbranches for every $s\ge0$, almost surely. This statement supplies no quantitative gap bound.

## Exact phase-flow equation

On a simple interval choose normalized eigenvectors in parallel gauge, and write

$$
K(s)U(s)=U(s)\Lambda(s),\qquad
\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_D),
\qquad \mathcal S=U^{\mathsf T}U.
$$

The matrix $\mathcal S$ is symmetric and unitary. Put

$$
b_j=\mathcal S_{jj},\qquad f_j=|b_j|^2,
\qquad X=U^\dagger V_\theta U.
$$

Here $\sqrt{f_j}$ is the phase rigidity $|\langle\psi_j,\mathsf T\psi_j\rangle|$. Because $K_0^{\mathsf T}=K_0$ and $V_\theta^{\mathsf T}=-V_\theta$,

$$
\boxed{2s\,\mathcal S X=\mathcal S\Lambda-\Lambda\mathcal S.}
\tag{3}
$$

Indeed $K(s)-K(s)^{\mathsf T}=2sV_\theta$, and multiplication by $U^{\mathsf T}$ and $U$ gives (3). The eigenvector generator $G=U^\dagger U'$ satisfies

$$
G_{kj}=\frac{X_{kj}}{\lambda_j-\lambda_k}\quad(k\ne j),
\qquad G_{jj}=0,
\qquad \mathcal S'=G^{\mathsf T}\mathcal S+\mathcal SG.
$$

Substituting (3) yields

$$
\boxed{
s b_j'=-b_j(1-|b_j|^2)-\mathcal C_j,
}
\tag{4}
$$

where the retained coherent term is

$$
\boxed{
\mathcal C_j=
\sum_{\substack{k\ne j\\\ell\ne j,k}}
\mathcal S_{jk}\overline{\mathcal S_{\ell k}}\mathcal S_{\ell j}
\frac{\lambda_\ell-\lambda_k}{\lambda_j-\lambda_k}.
}
\tag{5}
$$

To obtain the separated first term, use

$$
2sX_{kj}
=-\sum_\ell\overline{\mathcal S_{\ell k}}
(\lambda_\ell-\lambda_k)\mathcal S_{\ell j}
\qquad(k\ne j).
$$

The $\ell=j$ part contributes $-b_j\sum_{k\ne j}|\mathcal S_{jk}|^2=-b_j(1-|b_j|^2)$, and the $\ell=k$ part vanishes. Thus no gap ratio has been discarded. The gauge-invariant form is

$$
\boxed{
s f_j'=-2f_j(1-f_j)
-2\operatorname{Re}(\overline b_j\mathcal C_j).
}
\tag{6}
$$

At two-dimensional matrix size the coherent term is absent. In the many-body problem it contains actual three-level phase correlations, with no established sign.

For comparison, a sufficient dynamical estimate on an interval $[s_0,s_1]$ would be

$$
\operatorname{Re}(\overline b_j\mathcal C_j)
\ge-\theta f_j(1-f_j),\qquad\theta<1.
\tag{7}
$$

Where $0<f_j<1$, integration of (6) would then give

$$
\frac{f_j(s_1)}{1-f_j(s_1)}
\le\left(\frac{s_0}{s_1}\right)^{2(1-\theta)}
\frac{f_j(s_0)}{1-f_j(s_0)}.
\tag{8}
$$

Neither (7) nor a uniform departure from $f_j(0)=1$ at a shrinking initial amplitude has been proved for the iid model. Formula (8) specifies a possible interaction-specific route; it is not being used as an established comparison.

## Positive radial susceptibility in every exact state

There is a positive all-eigenstate consequence that does not require controlling $\mathcal C_j$. At the actual Gaussian amplitude, use $V=sV_\theta$ and let $K\psi_j=e_j\psi_j$. Antisymmetry in the real structure gives the exact Ward identity

$$
\boxed{\langle\mathsf T\psi_j,V\psi_j\rangle=0.}
\tag{9}
$$

Since $V\psi_j$ is orthogonal to $\mathsf T\psi_j$, projection of $\psi_j$ onto the complement of that line gives

$$
|\langle\psi_j,V\psi_j\rangle|^2
\le(1-f_j)\|V\psi_j\|^2.
$$

Equivalently,

$$
\boxed{
\operatorname{Var}_{\psi_j}(V)
\ge f_j\|V\psi_j\|^2.
}
\tag{10}
$$

Define the susceptibility to logarithmic breaking amplitude,

$$
\chi_j^{\log}
=\sum_{k\ne j}\frac{|\langle\psi_k,V\psi_j\rangle|^2}
{(e_j-e_k)^2}.
\tag{11}
$$

It is the squared norm of the parallel eigenvector derivative under $K(\tau)=K_0+e^\tau V$ at $\tau=0$. Cauchy–Schwarz on the spectral transition weights gives

$$
\chi_j^{\log}\,\|[K,V]\psi_j\|^2
\ge\operatorname{Var}_{\psi_j}(V)^2.
\tag{12}
$$

The [uniform breaking-strength theorem](uniform-breaking-strength.md) supplies $\|V\psi_j\|^2\ge t_*>0$ for every selected eigenstate, with exponentially small failure probability. The same actual-Hamiltonian cocycle as in [the mass theorem](kramers-window-mass.md) bounds

$$
\|e^{-zK}Ve^{zK}\|\le B_1=4/s_0
\qquad(|\operatorname{Re}z|\le s_0/2),
\qquad s_0=(532\cdot3)^{-1}.
$$

One additional Cauchy derivative gives

$$
\|[K,V]\|\le C_1:=8/s_0^2.
$$

Combining these estimates proves the actual iid statement

$$
\boxed{
\chi_j^{\log}\ge\frac{t_*^2}{C_1^2}f_j^2
=\frac{t_*^2}{C_1^2}
|\langle\psi_j,\mathsf T\psi_j\rangle|^4,
}
\tag{13}
$$

simultaneously for every exact selected eigenstate at every energy, on an event of probability at least $1-Ce^{-cN}$. A finite union includes all coordinate Majorana cavities. This is a constant-scale lower response bound, not a growing-in-$N$ rate. It shows that an appreciably rigid state cannot remain stationary under radial breaking changes; it does not turn that motion into monotone phase decay.

All denominators in (11) remain in the statement. No expectation of an unregularized inverse-gap square is asserted. The same susceptibility is obtained in variance-one normalization because both perturbation matrix elements and gaps are divided by $\sqrt N$.

## Eigenvalue diffusion has the complementary phase factor

The actual incident coefficients provide a second exact relation. Write

$$
V=\sum_\mu g_\mu V_\mu,
\qquad V_\mu=iB_\mu,
\qquad B_\mu\text{ real antisymmetric}.
$$

For a simple eigenstate, choose its phase and write

$$
\psi=\alpha_0x+i\beta_0y,
\qquad x,y\text{ real orthonormal},
\qquad \alpha_0^2+\beta_0^2=1,
\qquad \alpha_0^2-\beta_0^2=\sqrt f.
$$

At a vanishing component, interpret the formula by continuity. Hellmann–Feynman gives

$$
\partial_{g_\mu}e_j
=-2\alpha_0\beta_0\,x^{\mathsf T}B_\mu y.
$$

Therefore

$$
\boxed{
\|\nabla_g e_j\|_2^2
=(1-f_j)\sum_\mu|x^{\mathsf T}B_\mu y|^2
\le\frac C{N^2}(1-f_j).
}
\tag{14}
$$

The last inequality is deterministic: the [sharp cubic coefficient bound](cubic-coefficient-norm.md) gives coefficient-to-operator norm $C/N$ for the physical incident block, and duality bounds the displayed transition sum. The vectors may depend on every coupling; independence is not used in (14).

Ordered eigenvalues are globally Lipschitz in $g$, so conditional Gaussian Poincaré is applicable without differentiating a spectral projector through a gap. For every fixed ordered index,

$$
\boxed{
\operatorname{Var}_g(e_j\mid K_0)
\le\frac C{N^2}\mathbb E_g(1-f_j\mid K_0).
}
\tag{15}
$$

In variance-one normalization the right side has $N^{-3}$ in place of $N^{-2}$. The phase-rigidity factor improves the ordinary conditional eigenvalue Lipschitz estimate, but Poincaré is one-sided: small eigenvalue variance cannot be inverted into small rigidity. The positive response statement (13) and the conditional insensitivity (14) concern different, off-diagonal and diagonal, parts of the same perturbation.

## What radial averaging retains

Condition on $K_0$ and $\theta$ in (1). For $f_j(s)=|b_j(s)|^2$, integration by parts against the actual radius density gives

$$
\boxed{
\mathbb E_s[s f_j'(s)]
=m\,\mathbb E_s[(s^2-1)f_j(s)].
}
\tag{16}
$$

For almost every fixed pencil, $f_j$ is bounded and semialgebraic on $s>0$, hence has finite variation. The factor $s\rho_m(s)$ vanishes at both endpoints, so the conditional integration is legitimate without an averaged inverse-gap hypothesis. Equivalently one may first use compact radial cutoffs and then pass to the limit in this one-dimensional integral.

Combining (16) with (6) yields

$$
\boxed{
2\mathbb E_s\left[
f_j(1-f_j)+\operatorname{Re}(\overline b_j\mathcal C_j)
\right]
=-m\mathbb E_s[(s^2-1)f_j].
}
\tag{17}
$$

The score on the right is not small merely because the radius is concentrated. Since $\mathbb E s^2=1$ and $\operatorname{Var}(s^2)=2/m$,

$$
\left|m\mathbb E_s[(s^2-1)f_j]\right|
\le\sqrt{2m\operatorname{Var}_s(f_j)}.
\tag{18}
$$

Here $m\asymp N^3$. A small unscaled fluctuation of the radius does not remove either the score correlation or the coherent term. Equation (17) retains both, rather than treating the breaking radius like an irrelevant global energy rescaling.

## The actual odd covariance is not spectral

For a possible Gaussian-flow continuation, the covariance of the incident block is also explicit. With $L=N-1$, define its normalized channel

$$
\Sigma_{\rm odd}(X)=\binom L3^{-1}
\sum_{|T|=3}\Gamma_{aT}X\Gamma_{aT},
$$

and let

$$
\lambda_s=\binom L3^{-1}
\sum_{r=0}^3(-1)^r\binom sr\binom{L-s}{3-r}.
$$

The physical Gaussian covariance map is $4\Sigma_{\rm odd}$. The disjoint coefficient decomposition gives the exact identity

$$
\Sigma_{\rm odd}(K)=\lambda_4K_0-\lambda_3V,
\qquad
[K,\Sigma_{\rm odd}(K)]
=-(\lambda_4+\lambda_3)[K_0,V].
\tag{19}
$$

Here $\lambda_4+\lambda_3=2-42/L+O(L^{-2})$. Thus the actual covariance channel does not preserve the instantaneous spectral algebra. Independence of the two Gaussian coefficient blocks is not a justification for replacing covariance terms in a phase-flow generator by diagonal functions of $K$.

The new reduction is (4)–(6), with the positive iid response bounds (13)–(15) and the exact radial balance (17). The unresolved estimate is quantitative control of the three-level coherence, or an alternative comparison that keeps the same covariance and score terms. No monotonicity, microscopic gap bound, vanishing phase rigidity, or strong subsystem ETH conclusion is claimed.

The subsequent [convex phase-transport theorem](convex-phase-transport.md) evaluates that radial response through Gaussian integration by parts and removes the explicit three-level coherence in a positive spectral-potential comparison. It equates conditional phase and noise energy measures, with finite-resolution diagonal error $O((N^2\eta)^{-1})$. The gap-squared phase weight annihilates the diagonal rigidity; the averaged transport comparison does not replace the missing maximum estimate.
