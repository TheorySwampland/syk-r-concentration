# Sampler escape and energy resolution

Status: exact sampler identities and a uniform iid eigenstate escape estimate, awaiting independent review. Energy dephasing of the infinite-temperature Majorana sampler still gives a classical chain with gap between $4$ and $8$ for every nonzero quartic Hamiltonian. The actual filtered Gibbs sampler expels every central iid eigenstate at total jump rate of order $N$. Narrowing an unbiased filter to vanishing physical energy width forces its gap to vanish. These facts isolate a missing energy-resolution step; none proves strong subsystem ETH.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [problem](../input/63-syk-strong-subsystem-eth.md) were read in full. The sampler formula below is from the supplied [Cai–Zhan–Zlokapa source](../input/arxiv-2610.05953v1/source/main.tex), its definition `eq:lindblad` and the following jump formula. The existing [quartic-square theorem](quartic-square-channel.md) is used at its stated operator-norm scope. The derivations here do not repeat its proof or the source's mixing proof.

## Normalization and jump

Keep the task's variance-one $H=H_N$, and set $K=\sqrt N H$. Energies of $H$ are denoted by $E$, and physical transition energies of $K$ by $\omega$. Write

$$
q=\tau H^2,\qquad R=\mathsf P_4(H^2),\qquad \tau=2^{-N/2}\operatorname{Tr}.
$$

The source construction applied to $K$ has odd jumps

$$
A_i(\beta)=e^{-\beta K/4}
e^{-\beta^2\operatorname{ad}_K^2/8}(\gamma_i)e^{\beta K/4},
$$

and generator

$$
\mathcal L_\beta(\rho)=-i[B_\beta,\rho]
+\sum_i\left(A_i\rho A_i^\dagger-\tfrac12\{A_i^\dagger A_i,\rho\}\right).
\tag{1}
$$

The correction $B_\beta$ in the source is even. A transition of physical energy $\omega$ has jump-amplitude multiplier $\exp(-\beta\omega/4-\beta^2\omega^2/8)$. At $\beta=0$, $A_i=\gamma_i$ and $B_0=0$.

The statements below use this explicit generator for bounded $\beta$. Their validity does not require extending the source's fast-mixing theorem beyond its stated high-temperature range.

## Uniform departure of exact eigenstates

For a normalized parity eigenstate $H\psi=E\psi$, define its positive Majorana transition measure

$$
\nu_\psi=\frac1N\sum_i\sum_a
|\langle\phi_a,\gamma_i\psi\rangle|^2
\delta_{\sqrt N(E_a-E)},
\tag{2}
$$

where the sum includes an orthonormal eigenbasis in both parity sectors. This is a probability measure, independently of the choice of basis in degenerate eigenspaces. Quartic conjugation and the exact derivative-current identity give

$$
\boxed{
\int\omega\,d\nu_\psi=-\frac{8E}{\sqrt N},
\qquad
\int\omega^2\,d\nu_\psi=16q+8\langle\psi,R\psi\rangle.
}
\tag{3}
$$

For the first identity use $\sum_i\gamma_iH\gamma_i=(N-8)H$. For the second use

$$
\sum_i[H,\gamma_i]^\dagger[H,\gamma_i]=16qI+8R,
$$

which holds on the full spin space. Thus (3) is uniform over every vector in every energy eigenspace.

The total jump rate out of $\psi$ is

$$
r_\psi(\beta)=\sum_i\|A_i(\beta)\psi\|^2
=N\int e^{-\beta\omega/2-\beta^2\omega^2/4}\,d\nu_\psi(\omega).
$$

Jensen's inequality for the exponential, followed by (3), yields the deterministic bound

$$
\boxed{
N\exp\left(\frac{4\beta E}{\sqrt N}-4\beta^2q
-2\beta^2\langle R\rangle_\psi\right)
\le r_\psi(\beta)\le e^{1/4}N.
}
\tag{4}
$$

The upper bound follows by completing the scalar square:
$-\beta\omega/2-\beta^2\omega^2/4=1/4-(\beta\omega+1)^2/4$.

For the actual iid quartic model, the established bound $\|R\|\le C/\sqrt N$ and coefficient chi-square concentration therefore imply, with failure at most $Ce^{-cN}$, simultaneously for all $|E|\le1$, all corresponding parity eigenvectors, and $0\le\beta\le\beta_*$ with fixed $\beta_*<\infty$,

$$
\boxed{
r_\psi(\beta)\ge
N\exp\left[-4\beta^2-\frac{C_{\beta_*}}{\sqrt N}\right].
}
\tag{5}
$$

This is a statement about every exact eigenstate, rather than a normalized-trace average. At $\beta=0$, $r_\psi=N$ exactly, for every parity eigenstate of any even Hamiltonian.

Let $P_\psi=|\psi\rangle\langle\psi|$ and $\rho_s=e^{s\mathcal L_\beta}P_\psi$, with $s$ the dissipative time. Oddness gives $\langle\psi,A_i\psi\rangle=0$, so

$$
\boxed{
\left.\frac d{ds}\langle\psi,\rho_s\psi\rangle\right|_{s=0}=-r_\psi,
\qquad
\left.\frac d{ds}\operatorname{Tr}\rho_s^2\right|_{s=0}=-2r_\psi.
}
\tag{6}
$$

If $\psi$ has positive parity, its positive-sector probability also has derivative $-r_\psi$. The coherent correction contributes zero to these derivatives. In particular

$$
\|\mathcal L_\beta(P_\psi)\|_1\ge2r_\psi.
\tag{7}
$$

An exact Hamiltonian eigenprojector is therefore not approximately stationary for this sampler, even at bounded central energy. Its dissipative residual is extensive although its Hamiltonian commutator vanishes.

This can also be read directly in the source's discriminant. If $\pi_\psi=\langle\psi,\rho_\beta\psi\rangle$, then

$$
X_\psi=P_\psi-\sqrt{\pi_\psi}\sqrt{\rho_\beta},
\qquad
\|X_\psi\|_2^2=1-\pi_\psi,
\qquad
\langle X_\psi,\mathcal D_\beta X_\psi\rangle=r_\psi.
\tag{8}
$$

The source's gap inequality applied to this test gives only $r_\psi\ge\lambda(1-\pi_\psi)$, already much weaker than (5). It supplies no bound on the local polarization of $\psi$.

## Energy dephasing does not provide the missing implication

Choose any complete energy-and-parity eigenbasis $\{\phi_a\}_{a=1}^d$, $d=2^{N/2}$, and let $\mathcal P$ be the rank-one dephasing in this basis. At $\beta=0$, the compressed generator $\mathcal P\mathcal L_0\mathcal P$ acts on diagonal observables as the classical generator

$$
(Qf)_a=\sum_b w_{ab}(f_b-f_a),
\qquad
w_{ab}=\sum_i|\langle\phi_a,\gamma_i\phi_b\rangle|^2.
\tag{9}
$$

The rates are symmetric, their row sums equal $N$, and they connect only opposite parities. The uniform law is stationary. For the even diagonal operator $F=\sum_af_a|\phi_a\rangle\langle\phi_a|$, its Dirichlet form is exactly

$$
-\langle f,Qf\rangle_{d^{-1}}
=\frac1{2d}\sum_{a,b}w_{ab}|f_a-f_b|^2
=\frac12\sum_i\|[\gamma_i,F]\|_{2,\tau}^2
=2\sum_{r\ {m even}}r\|\mathsf P_rF\|_{2,\tau}^2.
\tag{10}
$$

The smallest nonzero even degree is two. Consequently $Q$ has gap at least $4$, for every even Hamiltonian and every such eigenbasis. If $H$ is nonzero and purely quartic, its eigenvalue vector is nonconstant and satisfies

$$
Q(E_a)_a=-8(E_a)_a.
$$

Thus the exact energy-dephased sampler has

$$
\boxed{4\le\operatorname{gap}(-Q)\le8}
\tag{11}
$$

for every nonzero quartic Hamiltonian, independently of disorder and system size. Energy dephasing has retained energy transitions, rather than converting the dissipator into isolated Hamiltonian dynamics.

There is a quartic counterexample to inferring local eigenstate thermalization from (11). Take $H_0=\sum_{a<b}h_{ab}Z_aZ_b$ with generic coefficients giving simple spectrum within each parity sector, and scale its norm below one. Simplicity follows because all pair products $z_az_b$ determine a spin string up to its global sign; $N/2$ is odd, so the two signs have opposite parity. Distinct strings in a sector therefore give distinct energies off a finite union of coefficient hyperplanes. Every selected eigenstate is a computational basis vector with one-mode trace defect exactly one. The rates (9) nevertheless give the hypercube generator

$$
Qf(z)=2\sum_{a=1}^{N/2}[f(z^{(a)})-f(z)],
$$

whose gap is exactly $4$. Its stationary state is maximally mixed. This deterministic coefficient family is not the iid Gaussian law, so it is not a counterexample to the research proposition; it disproves the proposed implication from a uniform energy-dephased sampler gap alone, even within quartic Hamiltonians and the prescribed symmetry subsequence.

## The cost of narrow energy filtering

Consider the unbiased, infinite-temperature filtered jumps

$$
Y_i^{(h)}=g(\operatorname{ad}_K/h)(\gamma_i),
\qquad
\mathcal L_h(X)=\sum_i\left(Y_i^{(h)}XY_i^{(h)}
-\tfrac12\{(Y_i^{(h)})^2,X\}\right),
\tag{12}
$$

where $g$ is real and even, $|g|\le1$, and supported in $[-1,1]$. These jumps are Hermitian and odd. Define the gap relative to constants to be zero when the generator has additional stationary observables. Testing its Dirichlet form on the centered quartic $K$, whose variance is $Nq$, gives

$$
\begin{aligned}
\operatorname{gap}(-\mathcal L_h)
&\le\frac{\sum_i\|[K,Y_i^{(h)}]\|_{2,\tau}^2}{2Nq}\\
&=\frac1{2q}\int\omega^2|g(\omega/h)|^2\,d\nu_N(\omega)
\le\frac{h^2}{2q},
\end{aligned}
\tag{13}
$$

where

$$
\nu_N=\frac1{Nd}\sum_{i,a,b}|\langle\phi_a,\gamma_i\phi_b\rangle|^2
\delta_{\kappa_a-\kappa_b}
$$

is the normalized positive transition measure for $K$. The same Rayleigh bound applies to the energy-dephased classical generator made from these jumps. Thus any such filter with $h_N\to0$ loses its constant gap for the iid ensemble, since $q\to1$. No estimate of microscopic spacings is needed for this obstruction.

At exactly zero frequency, every jump commutes with $K$, so every energy spectral projection is stationary and no gap relative to a single global stationary state is possible. Along $N=8k+2$, an odd zero-frequency jump can still exchange the two parity partners at one energy. Individual positive-parity eigenprojectors need not be stationary under those full-space odd jumps; the total energy-pair projector is stationary. Compressing odd jumps into the selected parity sector annihilates them. Alternatively, any parity-preserving zero-frequency jump is diagonal in the almost-surely simple selected-sector spectrum and leaves each of its eigenprojectors stationary.

## Remaining bridge

The sampler's established coercivity controls relaxation after allowing substantial transitions between energy eigenstates and parity sectors. Exact eigenstate purity does not make that dissipative motion small: (5)–(8) quantify the opposite. Exact energy dephasing retains a universal fast classical chain, while energy-preserving filtering destroys primitive mixing and increasingly narrow filters have the gap upper bound (13).

A sampler-based ETH proof would therefore need information beyond its gap: an estimate tying the local diagonal signal to fine, actual transition weights or to the coherence discarded by energy dephasing. It cannot identify an exact eigenstate with an approximately stationary sampler state, or transfer the constant gap unchanged to a vanishing energy width. The uniform escape theorem uses the actual iid law, while the dephased-chain and filter statements are deterministic identities that specify this remaining interface.
