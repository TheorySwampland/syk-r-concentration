# Uniform one Majorana breaking strength in exact eigenstates

Status: complete proposed iid all-eigenstate result, awaiting independent review. For every prescribed Majorana direction, every exact positive-parity eigenstate has breaking norm bounded below by one fixed positive constant, with exponentially high probability. The result is simultaneous over all coordinate Majoranas and all energies. Consequently every such eigenstate has a fixed positive mass outside a sufficiently small fixed near-zero spectral interval of its breaking block. The constants are unoptimized and may be extremely small; the theorem does not bound the mass in the larger interval $|V|<1$, nor prove vanishing phase rigidity or subsystem ETH.

The [entry](../ENTRY.md) was read in full. The inputs are the operator [quartic-square identity](quartic-square-channel.md), the supplied physical Jacobian estimate used in [cavity-imaginary-time-localization.md](cavity-imaginary-time-localization.md), and spin invariance of the actual iid law. Unlike an independent-vector estimate conditioned on a cavity, the argument below applies after selecting a full eigenstate using all coefficients.

## Probe and current Gram

Set $K=\sqrt N H_N$. For a real unit vector $v\in\mathbb R^N$, put

$$
\gamma(v)=\sum_{a=1}^Nv_a\gamma_a,
\qquad D(v)=\frac12[\gamma(v),K],
\qquad V(v)=\frac12(K-\gamma(v)K\gamma(v)).
\tag{1}
$$

Then $V(v)=\gamma(v)D(v)$ is Hermitian, and $\|V(v)\psi\|=\|D(v)\psi\|$. For a normalized state $\psi$, define the real symmetric positive Gram matrix

$$
(M_\psi)_{ab}
=\operatorname{Re}\langle D(e_a)\psi,D(e_b)\psi\rangle.
\tag{2}
$$

It satisfies

$$
\|V(v)\psi\|^2=v^{\mathsf T}M_\psi v.
\tag{3}
$$

The matrix is evaluated in the realized state. It is not replaced by its disorder mean.

## Trace and directional norm

Write $q_N=\tau(H_N^2)$ and $R_N=\mathsf P_4(H_N^2)$. The retained exact current identity gives

$$
\sum_a[H_N,\gamma_a]^\dagger[H_N,\gamma_a]
=16q_NI+8R_N.
$$

Therefore, for every normalized state,

$$
\operatorname{Tr}M_\psi
=N\bigl(4q_N+2\langle\psi,R_N\psi\rangle\bigr).
\tag{4}
$$

The coefficient chi-square concentration and $\|R_N\|=O(N^{-1/2})$ imply, with failure $Ce^{-cN}$,

$$
\operatorname{Tr}M_\psi\ge3N
\tag{5}
$$

simultaneously for every state, once $N$ is sufficiently large.

There is also a dimension-independent upper bound in every real direction. In the supplied physical normalization, $K$ has SYK parameter

$$
J_N^2=\frac{N^4}{6\binom N4}
=\frac{4N^3}{(N-1)(N-2)(N-3)}\le9\qquad(N\ge10).
$$

Choose $s_0=(532\cdot3)^{-1}$. On the Jacobian event, compress its block matrix by a real unit vector $v$. The mixed-CAR similarity gives

$$
\frac12\{\gamma(v;s),\gamma(v;s)^\dagger\}
=e^{sK}\bigl[(v^{\mathsf T}\otimes I)D\gamma(2s)(v\otimes I)\bigr]e^{-sK},
\qquad \gamma(v;s)=e^{-sK}\gamma(v)e^{sK}.
$$

For real $|s|\le s_0$, the compressed Jacobian differs from $I$ in norm by at most one. The left side is Hermitian and positive, so similarity bounds its spectrum in $[0,2]$ and gives $\|\gamma(v;s)\|\le2$. Real-time unitary conjugation extends this to $|\operatorname{Re}s|\le s_0$. Cauchy differentiation at zero yields

$$
\|D(v)\|\le B:=s_0^{-1}
\qquad\text{for every real unit }v.
\tag{6}
$$

The simultaneous statement follows by compressing the full block Jacobian; no sphere net is needed. Thus on the common event

$$
\boxed{0\le M_\psi\le B^2I,
\qquad \operatorname{Tr}M_\psi\ge3N}
\tag{7}
$$

for every state. These bounds define a spin-invariant good event with failure $Ce^{-cN}$.

## A sphere lower tail that absorbs all eigenstates

Let $M$ be any real positive matrix satisfying (7). Put

$$
a_*=\frac32,\qquad \rho=B^{-2}.
$$

At least $\rho N$ of its eigenvalues are at least $a_*$. Indeed if $k$ eigenvalues reach that threshold, $\operatorname{Tr}M\le a_*N+B^2k$, so (7) gives $k\ge(3/2)N/B^2$. Let $P_M$ be the projection onto those eigenvalues.

For uniform $v\in S^{N-1}$ and $0<x<\rho$, the standard Gaussian representation $v=g/\|g\|$ gives

$$
\Pr_v[v^{\mathsf T}Mv\le a_*x]
\le\Pr_v[\|P_Mv\|^2\le x]
\le\exp\left[-\frac N2\mathsf D(\rho\Vert x)\right],
\tag{8}
$$

where

$$
\mathsf D(\rho\Vert x)
=\rho\log\frac\rho x+(1-\rho)\log\frac{1-\rho}{1-x}.
$$

For completeness, if $\rho'=\operatorname{rank}P_M/N$, the event is $(1-x)\sum_{i\le\rho'N}g_i^2-x\sum_{i>\rho'N}g_i^2\le0$. Its Gaussian Chernoff bound, optimized at $t=(\rho'-x)/(2x(1-x))$, is $\exp[-N\mathsf D(\rho'\Vert x)/2]$. Since $\rho'\ge\rho>x$, this is at most the right side of (8).

The rate diverges as $x\downarrow0$. One explicit choice is

$$
x_*:=\rho\exp\left[-1-\frac{\log2+2}{\rho}\right],
\qquad t_*:=a_*x_*>0.
\tag{9}
$$

The elementary inequality $(1-\rho)\log(1-\rho)\ge-\rho$ gives $\mathsf D(\rho\Vert x_*)\ge\log2+2$.

Condition now on any iid quartic realization on the good event. Its selected spectrum is simple almost surely, so there are $D_N=2^{N/2-1}$ eigenstate rays. Apply (8) to their realized Gram matrices and take a union bound:

$$
\Pr_v\left[\min_{j\le D_N}\|V(v)\psi_j\|^2<t_*\ \middle|\ H_N\right]
\le D_Ne^{-N(\log2+2)/2}\le\tfrac12e^{-N}.
\tag{10}
$$

Finally rotate the conditioned Hamiltonian by an independent Haar spin rotation. For a prescribed direction $v_0$, its breaking action on the rotated eigenstate equals the unrotated breaking action in the uniform direction $R^{-1}v_0$. The iid law and the good event are invariant under this conjugation. Removing the conditioning proves the following actual all-state theorem:

$$
\boxed{
\Pr\left[
\min_{\substack{K\psi=e\psi\\P_N\psi=\psi,\ \|\psi\|=1}}
\|V(v_0)\psi\|^2\ge t_*
\right]\ge1-Ce^{-cN}.
}
\tag{11}
$$

No energy restriction is needed. A further finite union makes (11) simultaneous over all $N$ coordinate directions, or any prescribed $\exp(o(N))$ family of real unit directions. It is not uniform over directions optimized after seeing the disorder.

## Exact-state escape from a smaller near-zero interval

Let

$$
\delta_*:=\sqrt{t_*/2}<1,
\qquad \beta_*:=\frac{t_*}{2B^2}>0,
\qquad P_{a,\delta_*}=\mathbf1_{\{|V(e_a)|\le\delta_*\}}.
$$

On the same event, (6) and (11) give, for every exact selected eigenstate,

$$
t_*\le\|V(e_a)\psi\|^2
\le\delta_*^2+B^2\|(I-P_{a,\delta_*})\psi\|^2.
$$

Hence

$$
\boxed{
\langle\psi,P_{a,\delta_*}\psi\rangle\le1-\beta_*
}
\tag{12}
$$

simultaneously for every coordinate $a$, every selected exact eigenstate and every energy. More generally, any fixed $0\le\delta<\sqrt{t_*}$ has outside mass at least $(t_*-\delta^2)/B^2$.

The [breaking tracial law](breaking-tracial-law.md) says these near-zero projections have exponentially small rank fraction. Equation (12) adds a genuinely uniform full-eigenstate statement for a sufficiently small cutoff. It does not follow just by multiplying that rank fraction by a delocalization bound: both the state and projection depend on the same breaking coefficients.

The larger cutoff $|V|<1$ remains unproved by this argument because $t_*$ is not shown to exceed one. In particular, (12) is not a claim that the maximum near-zero mass tends to zero.

## Cavity energy consequence

For $K_0^{(a)}=K-V(e_a)$, the full eigenvalue equation gives exactly

$$
\|(K_0^{(a)}-e)\psi\|^2=\|V(e_a)\psi\|^2\ge t_*.
\tag{13}
$$

This is a second moment about the full energy $e$, not necessarily the variance about the cavity measurement mean. The general fixed-probe cocycle from [kramers-window-mass.md](kramers-window-mass.md) gives a uniform fourth-moment bound $M_4$ for that same cavity energy measure in every full eigenstate. Consequently

$$
\Pr_\psi\left[|K_0^{(a)}-e|>\sqrt{t_*/2}\right]
\ge\frac{t_*^2}{4M_4}>0.
\tag{14}
$$

Indeed split the second moment at $t_*/2$ and use Cauchy–Schwarz on the complement. This is an all-state escape estimate from a fixed physical-width interval centered at the full energy; it does not assert escape from every possible center of that width.

## Scope for phase rigidity

The simultaneous breaking-strength lower bound is interaction-specific: it uses the iid quartic-square operator estimate as well as the physical Jacobian. It rules out exact states whose action under a prescribed odd breaking block tends to zero. Combined with the exact phase-rigidity reduction in [phase-rigidity-reduction.md](phase-rigidity-reduction.md), it excludes rigidity approaching one by a fixed amount.

Its constants can be much weaker than the separate rotation-only rigidity ceiling in that note. Neither fixed ceiling gives the desired vanishing partner overlap or local ETH. The new result is the quantitative all-state lower current and the smaller-cutoff near-zero escape (11)–(12); controlling the whole $|V|<1$ projection, or driving its mass to zero, remains an additional problem.

The subsequent [prescribed-frame theorem](frame-breaking-escape.md) proves positive average escape at cutoff one for a sufficiently large fixed orthonormal family, and uniform mean squared strength tending to four for a growing sublinear family. The same state is used throughout each average. It does not give a one-direction lower bound or exchange the probe average with separate eigenstate maxima.

The later [central second-moment theorem](central-breaking-second-moment.md) improves the one-direction strength to the explicit value $1/10$ on every fixed central band, with probability tending to one, simultaneously for all coordinate probes. It uses the fourth transfer current to control the label-Gram second moment. Its guaranteed cutoff includes $1/4$, while cutoff one and vanishing near-zero mass remain open for an individual direction.
