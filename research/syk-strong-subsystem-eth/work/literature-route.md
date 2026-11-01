# Literature route and derived baseline

Status: the supplied theorems do not settle the strong subsystem statement. This note derives a quantitative weak subsystem statement, a concentration estimate for a high-rank signed resolvent observable, and a polynomial lower bound on the disorder second moment of the target defect. These derivations have not received independent review.

## Source

The version-locked local source is the reference for the first three entries. The research target remains [the specified proposition](../input/63-syk-strong-subsystem-eth.md).

| Source | Precise result | Consequence and limit |
| --- | --- | --- |
| [He, *On eigenvectors of the SYK model*](../input/arxiv-2609.35024v1/source/SYK_delocalization.tex), Theorem 1.1, lines 302–307 | With $L=2^{N/2}$, a deterministic unit vector $w$ satisfies $\Pr(\max_\alpha|\langle u_\alpha,w\rangle|\ge L^{-1/2}e^{c\sqrt{N\log N}})\le e^{-(4c^2-(\log2)/2+o(1))N}$. | Applies to every even $2\le q\le N-2$, including $q=2$. It controls rank-one probes, not the weight of a projector of rank proportional to $L$. |
| [Benigni–Cipolloni, *Local law and delocalization for the Sachdev–Ye–Kitaev model*](../input/arxiv-2608.03771v3/source/main.tex), Theorem 1.4 (`theo:locallaw`), lines 614–641; counting corollary, lines 659–688 | The normalized sector resolvent follows a Gaussian-based profile down to $\eta\ge (\log N)^\varepsilon\alpha_{N,q}^{1/2}$, where $\alpha_{N,4}\asymp N^{-1}$. | Establishes positive central-band mass with probability tending to one, including a polynomial quantitative error. This resolves the empty-band convention asymptotically. |
| Same source, Theorem 1.10 (`theo:isolaw`), lines 751–773 | For deterministic $x,y$, fixed $q\ge4$, and $\eta\ge N^{-1/2+\delta}$, the probability of error exceeding the deterministic profile error plus $t$ is at most $C(1+(\eta^2t)^{-1})e^{-cN^{q/2}\eta^2t^2}$. | This is an isotropic mesoscopic law. Its spectral scale is polynomial in $N$, while the sector dimension is exponential in $N$. |
| Same source, Proposition `pro:maincliffpro`, lines 1902–1914 | For fixed even $s$, $\binom Ns^{-1}\sum_{|S|=s}|\langle v,\Gamma_Sw\rangle|^2\le C_sN^{-s/2}\|v\|^2\|w\|^2$. | Gives a stronger general coefficient estimate than the elementary bound below when $s\ge4$. Its use is optional for the weak theorem, whose leading degree-two term is already $O(N^{-1})$. |
| [Cai–Zhan–Zlokapa, *Fast mixing of the SYK model at high temperatures*](../input/arxiv-2610.05953v1/source/main.tex), Theorem 1, lines 133–135; generator, lines 333–365 | A specifically constructed Gibbs-sampling Lindbladian has a constant gap and $O(N+\log(1/\epsilon))$ mixing time at sufficiently small constant inverse temperature in its normalization. | At $\beta=0$ the generator is $\mathcal L(X)=\sum_i(\gamma_iX\gamma_i-X)$ and is independent of $H$. Its rapid mixing therefore contains no isolated-eigenstate information at infinite temperature. |
| [Huang–Tan–Yao, arXiv:2409.07043v1](https://arxiv.org/html/2409.07043v1), Theorem 3, equation (8) | Every eigenstate has a coordinate-subsystem-averaged entropy deficit at least $\Omega(L^8/N^8)$ for even $8\le L\le N/2$, with the stated high probability. | Gives a compatible polynomial moment floor even for states near zero energy; see [the separate derivation](entanglement-rate-obstruction.md). The simpler energy witness below is stronger for the entire specified band. |

For example, summing He's squared coordinate bound over a subsystem projector of rank $r\asymp L$ gives only $rL^{-1}e^{2c\sqrt{N\log N}}$, which eventually exceeds one. No information about deviation from the thermal weight follows from this summation.

## Quantitative weak subsystem statement

Write $D=2^{N/2-1}$ for the positive-parity dimension and $d=2^m$. Use Hermitian unitary Majorana monomials $\Gamma_S$ with phases chosen so that $\Gamma_S^2=I$. For a positive-parity pure state $\psi$, set $a_S(\psi)=\langle\psi,\Gamma_S\psi\rangle$ and $\delta_m(\psi)=\|\rho_{\psi,[m]}-I_d/d\|_1$.

Odd-degree coefficients vanish by parity. Orthogonality of the local Majorana basis and $\|X\|_1^2\le d\|X\|_2^2$ give

$$
\delta_m(\psi)^2
\le \sum_{\substack{\varnothing\ne S\subset[2m]\\|S|\text{ even}}}a_S(\psi)^2.
\tag{1}
$$

### Deterministic coefficient bound

Fix even $s$ and a set $T\subset[N]$ of size $s-1$. The $N-s+1$ Hermitian unitaries $\Gamma_{T\cup\{i\}}$, $i\notin T$, anticommute pairwise, since distinct supports intersect in the odd number $s-1$ of indices. For any pairwise anticommuting Hermitian unitaries $A_i$ and real numbers $b_i=\langle\psi,A_i\psi\rangle$, the operator $B=\sum_i b_iA_i$ has $B^2=(\sum_i b_i^2)I$, while $\langle B\rangle=\sum_i b_i^2$. Hence $\sum_i b_i^2\le1$. Applying this to each $T$ and counting each $s$-set $s$ times yields

$$
\sum_{|S|=s}a_S(\psi)^2
\le \frac1s\binom N{s-1}
=\frac{\binom Ns}{N-s+1}.
\tag{2}
$$

This holds for every state, without an eigenvector or disorder assumption.

### Fixed eigenvalue index

For the target subsequence the positive-parity spectrum is almost surely simple. One direct reason is that a superincreasing linear combination of commuting quartics $Z_iZ_j$ has distinct energies within the positive-parity sector when $n=N/2$ is odd: equality of all pair products permits only $z'=z$ or $z'=-z$, and the latter has the opposite parity. The corresponding discriminant is thus a nonzero polynomial in the continuous Gaussian couplings.

Let $\psi_j(J)$ be the eigenstate at any fixed ordered index in this sector. A determinant-one signed permutation of the Majoranas preserves the ensemble, the sector, and the ordered eigenvalue index. Such permutations act transitively on the $s$-sets, so (2) implies

$$
\mathbb E_J a_S(\psi_j)^2\le\frac1{N-s+1}.
\tag{3}
$$

Consequently, uniformly in the deterministic index $j$,

$$
\mathbb E_J\delta_m(\psi_j)^2
\le K_m(N):=\sum_{r=1}^m\frac{\binom{2m}{2r}}{N-2r+1}
\le\frac{2^{2m-1}-1}{N-2m+1}.
\tag{4}
$$

In particular, any deterministic set of $o(N)$ eigenvalue indices has all its subsystem defects tend to zero in probability by a union bound. This is a genuine uniformity statement over a growing set, but its cardinality is far smaller than the exponentially large central band. Taking the maximum over all eigenstates in (3) is not justified.

### Central-band fraction

Let $B_N$ be the number of positive-parity eigenvalues in $[-1,1]$. The supplied counting theorem gives

$$
\Pr(B_N<p_0D)\longrightarrow0,
\qquad p_0=\frac12\int_{-1}^1\frac{e^{-x^2/2}}{\sqrt{2\pi}}\,dx>0.
$$

On the nonempty-band event define $b_N(\epsilon)$ as the fraction of band eigenstates with $\delta_m>\epsilon$. Set it to one if the band is empty. Since the full-sector averaged squared defect has expectation at most $K_m(N)$, Markov's inequality gives, for $\epsilon,\alpha>0$,

$$
\Pr\bigl(b_N(\epsilon)>\alpha\bigr)
\le \Pr(B_N<p_0D)+\frac{K_m(N)}{p_0\alpha\epsilon^2}.
\tag{5}
$$

Thus the fraction of bad central-band eigenstates tends to zero in probability. The estimate permits exponentially many bad eigenstates and cannot decide whether their number is zero. Its elementary mechanism also applies to the free ensemble, which is why it cannot supply the missing interacting argument.

## Signed resolvent concentration

The rank-one limitation does not prevent a useful high-rank *averaged* result. Let $A$ be a deterministic even Hermitian operator restricted to the positive-parity sector, normalized by

$$
\tau_+(A)=0,\qquad \tau_+(A^2)\le1,
\qquad \tau_+(X)=D^{-1}\operatorname{Tr}_{+}X.
$$

Write $M=\binom N4$, $G(z)=(H_+-z)^{-1}$ and $F_A(z)=\tau_+(A G(z))$. Sign-flip invariance under even Clifford conjugations implies $\mathbb E G(z)=g_N(z)I$; this is also the supplied source's Lemma `lem:exptrick`, lines 1917–1941. Hence $\mathbb E F_A(z)=0$.

The derivative is

$$
\partial_{J_S}F_A(z)=-M^{-1/2}\tau_+\bigl(G(z)A G(z)\Gamma_S\bigr).
$$

For $N>8$, the quartic monomials remain orthonormal in the positive-parity normalized Hilbert–Schmidt inner product: the symmetric difference of two quartic supports cannot equal $[N]$. Bessel's inequality, followed by $\|G\|\le\eta^{-1}$, gives the global gradient bound

$$
\sum_{|S|=4}|\partial_{J_S}F_A(z)|^2
\le M^{-1}\|G A G\|_{2,\tau_+}^2
\le \frac1{M\eta^4},
\qquad z=E+i\eta.
\tag{6}
$$

Applying Gaussian concentration separately to real and imaginary parts proves, with a universal $c>0$,

$$
\Pr\bigl(|F_A(E+i\eta)|>t\bigr)
\le4\exp(-cM\eta^4t^2).
\tag{7}
$$

This does not lose a factor of $D$ and applies to a local Pauli or even Majorana observable of rank $D$. Finite unions give simultaneous control over the fixed subsystem operator basis. Polynomial grids in $E$ can be interpolated using $|\partial_E F_A|\le\eta^{-2}$.

Combining (7) with the supplied density law at $\eta\ge N^{-1/2+\delta}$, the positive normalized state

$$
\omega_{E,\eta}=\frac{\operatorname{Im}G(E+i\eta)}{\operatorname{Tr}_{+}\operatorname{Im}G(E+i\eta)}
$$

has a local marginal converging to $I_d/d$ for $E\in[-1,1]$, uniformly on a polynomial grid and then by continuity. Indeed, for traceless $A$,

$$
\operatorname{Tr}(\omega_{E,\eta}A)
=\frac{\operatorname{Im}F_A(E+i\eta)}{\tau_+(\operatorname{Im}G(E+i\eta))},
$$

and the denominator is bounded below on this band by the Gaussian profile for sufficiently small fixed $\delta\in(0,1/2)$ and large $N$. This conclusion concerns a smoothed microcanonical mixture. Its numerator is a signed sum of diagonal matrix elements, so cancellations can conceal the worst eigenstate.

## Polynomial disorder-moment floor

For the specified *whole band* there is a stronger elementary rate obstruction than the entropy theorem. Define

$$
b_S(J)=\sup_{\psi\in\mathcal E_N}|\langle\psi,\Gamma_S\psi\rangle|
\quad (|S|=4),
$$

with value zero when the band is empty. Set $Q(J)=M^{-1}\sum_{|S|=4}J_S^2$. The supplied counting theorem and elementary chi-squared concentration show that the event

$$
\mathcal G_N=\{\text{there is an eigenvalue }E\in[1/2,1]\text{ in the selected sector},\ Q\le2\}
$$

has probability tending to one. For an associated eigenstate, the energy identity and Cauchy–Schwarz give

$$
E^2=\left|M^{-1/2}\sum_{|S|=4}J_Sa_S(\psi)\right|^2
\le Q\sum_{|S|=4}a_S(\psi)^2.
$$

Therefore on $\mathcal G_N$,

$$
\sum_{|S|=4}b_S(J)^2\ge\frac18.
\tag{8}
$$

The $b_S$ have identical distributions by determinant-one signed-permutation invariance. For every $m\ge2$, the local observable $\Gamma_{\{1,2,3,4\}}$ has operator norm one, so duality of trace and operator norms gives $\Delta_{N,m}\ge b_{\{1,2,3,4\}}$. Averaging (8) proves

$$
\boxed{\mathbb E_J\Delta_{N,m}^2
\ge\frac{\Pr(\mathcal G_N)}{8\binom N4}
\ge cN^{-4},\qquad m\ge2.}
\tag{9}
$$

This is a second-moment lower bound, not a typical lower bound. In particular, it does not exclude an exponentially small defect outside a polynomially rare exceptional event. It is compatible with the requested convergence in probability. It does rule out an exponentially small *disorder second moment* for the full deviation from the maximally mixed target. A proposed exponentially small ETH fluctuation estimate must distinguish smooth energy/disorder-dependent corrections from that full deviation.

## Missing input

The concrete gap is uniform control over the diagonal matrix elements of a fixed even local observable after the eigenstate supremum. Neither signed spectral averages such as (7), the bad-state fraction (5), nor rank-one delocalization closes it. A useful interacting theorem would bound the operator norm of the long-time average of a local observable after accounting for its smooth energy-dependent component, or control sufficiently high moments of the eigenstate-diagonal values with tails strong enough to cover $D\asymp e^{(\log2)N/2}$ indices.

The standard multi-resolvent route also needs care. At exponentially small imaginary part, a polynomial smooth diagonal component produces a contribution proportional to an inverse power of $\eta$; an unconditional $O(1)$ bound on $\tau_+(A\operatorname{Im}G A\operatorname{Im}G)$ would therefore be stronger than the physical full-defect statement and can fail. A useful two-resolvent estimate must either retain the diagonal thermal term or subtract it explicitly.
