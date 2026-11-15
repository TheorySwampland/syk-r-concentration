# Orbital and Gaussian disorder noise

Status: complete finite-dimensional derivation, awaiting independent review. A stationary isospectral disorder process has exactly the same Gaussian one-time law and coefficient two-time covariance as Gaussian Ornstein–Uhlenbeck noise. Nevertheless, their exact bilinear eigenstate diagonals decorrelate at parametrically different rates. This comparison identifies information lost by replacing the actual jointly Gaussian disorder evolution with rotations; it supplies no amplitude bound for strong subsystem ETH.

The [entry](../ENTRY.md) was read in full. The construction uses only the quartic tensor representation, its quadratic Casimir, and the established [complementary-support chaos rule](hyperpfaffian-dephasing.md).

## Two stationary processes

Let $M=\binom N4$ and regard the independent coefficient vector $J$ as a standard real Gaussian in $\Lambda^4\mathbb R^N$. Write $\varrho_s(R)=\Lambda^sR$ for the orthogonal action of $R\in SO(N)$. The convention for the action on the Hamiltonian is chosen so that

$$
H(\varrho_4(R)J)=U_RH(J)U_R^\dagger,
$$

where $U_R$ is a spin lift. Its sign has no effect on conjugation, and the positive parity sector is preserved.

Let $X_{ab}$ denote infinitesimal rotation by unit angle in coordinate plane $(a,b)$, and define

$$
\mathcal C=\sum_{a<b}X_{ab}^2.
$$

For any coordinate of the exterior representation $\Lambda^s$, exactly $s(N-s)$ plane generators act nontrivially. Each such generator has square minus the identity on that coordinate. Consequently

$$
\mathcal C\varrho_s=-s(N-s)\varrho_s.
\tag{1}
$$

This fixes the Brownian normalization; a generator $\frac12\mathcal C$ would halve every displayed rate.

Take a Brownian motion $R_t$ on $SO(N)$, started at the identity and independent of $J_0$, with generator

$$
\frac{\mathcal C}{4(N-4)}.
$$

Define orbital disorder by

$$
J_t^{\mathrm{orb}}=\varrho_4(R_t)J_0,
\qquad J_0\sim\mathcal N(0,I_M).
\tag{2}
$$

Every one-time marginal in (2) is exactly standard Gaussian. The process is stationary because the Gaussian law is invariant under every orthogonal tensor action. Equation (1) with $s=4$ gives

$$
\mathbb E[J_t^{\mathrm{orb}}\mid J_0]=e^{-t}J_0,
\qquad
\boxed{\mathbb E[(J_t^{\mathrm{orb}})_I(J_0)_K]
=e^{-t}\delta_{IK}.}
\tag{3}
$$

The actual stationary Ornstein–Uhlenbeck process

$$
dJ_t^{\mathrm{OU}}=-J_t^{\mathrm{OU}}dt+\sqrt2\,dB_t
$$

has the same one-time law and the same coefficient covariance (3). In particular, both have

$$
\mathbb E\|J_t-J_0\|^2=2M(1-e^{-t}).
\tag{4}
$$

The entire ordered Hamiltonian spectrum, however, is constant along the orbital process. The processes have different joint laws. Already a fourth moment distinguishes them:

$$
\begin{aligned}
\mathbb E[\|J_t^{\mathrm{orb}}\|^2\|J_0\|^2]&=M^2+2M,\\
\mathbb E[\|J_t^{\mathrm{OU}}\|^2\|J_0\|^2]&=M^2+2Me^{-2t}.
\end{aligned}
\tag{5}
$$

The first identity uses exact preservation of coefficient radius, while the second follows from Gaussian pairings. Thus (2) is not jointly Gaussian at two distinct times, despite its Gaussian marginals.

## Exact eigenstate correlation

For the ordered positive-parity eigenprojector $P_j(J)$ and a bilinear $A=i\gamma_1\gamma_2$, put

$$
a_j(J)=\operatorname{Tr}(AP_j(J)),\qquad v_j=\mathbb E a_j(J)^2.
$$

The selected spectrum is simple almost surely. It stays simple under orbital conjugation, so its deterministic index is preserved without a gap estimate:

$$
P_j(\varrho_4(R)J)=U_RP_j(J)U_R^\dagger.
\tag{6}
$$

The full bilinear covariance vector of that exact eigenstate transforms in $\Lambda^2\mathbb R^N$. Applying (1) with $s=2$ therefore yields

$$
\mathbb E[a_j(J_t^{\mathrm{orb}})\mid J_0]
=e^{-r_Nt}a_j(J_0),
\qquad r_N=\frac{N-2}{2(N-4)}.
$$

In particular,

$$
\boxed{\mathbb E[a_j(J_t^{\mathrm{orb}})a_j(J_0)]
=e^{-r_Nt}v_j.}
\tag{7}
$$

The mean of $a_j$ vanishes by rotation symmetry. More generally, an even degree-$s$ Clifford coordinate has orbital decay rate $s(N-s)/[4(N-4)]$. Multiplying it by a bounded function of the ordered eigenvalue preserves the same formula, because that eigenvalue is invariant along the orbit.

For the true OU process, the [exact chaos selection rule](hyperpfaffian-dephasing.md) instead gives

$$
\boxed{0\le\mathbb E[a_j(J_t^{\mathrm{OU}})a_j(J_0)]
\le e^{-p_0t}v_j,
\qquad p_0=\frac{N-2}{4}.}
\tag{8}
$$

No eigenprojector derivative or inverse-gap integrability is required for (7) or (8). The ratio of their spectral rates is

$$
\frac{p_0}{r_N}=\frac{N-4}{2}.
\tag{9}
$$

At $t_N=b\log N/N$, with any fixed $b>0$, their normalized correlations satisfy

$$
\frac{\mathbb E[a_j(J_{t_N}^{\mathrm{orb}})a_j(J_0)]}{v_j}
\longrightarrow1,
\qquad
\frac{\mathbb E[a_j(J_{t_N}^{\mathrm{OU}})a_j(J_0)]}{v_j}
\le N^{-b/4+o(1)}\longrightarrow0.
\tag{10}
$$

The formulas hold uniformly in the deterministic choice of index $j=j_N$. Their unnormalized versions remain valid when $v_j=0$. In fact $v_j>0$ for each index here: the simple commuting quartic witness in [late-time-car-floor.md](late-time-car-floor.md) has computational-basis eigenvectors with $|a_j|=1$ at every index. Continuity in a sufficiently small coefficient neighborhood and the positive Gaussian density give strictly positive $v_j$. No lower bound uniform in $N$ follows from that observation.

Equivalently, stationarity gives a direct comparison of the changes:

$$
\begin{aligned}
\mathbb E|a_j(J_t^{\mathrm{orb}})-a_j(J_0)|^2
&=2(1-e^{-r_Nt})v_j,\\
\mathbb E|a_j(J_t^{\mathrm{OU}})-a_j(J_0)|^2
&\ge2(1-e^{-p_0t})v_j.
\end{aligned}
\tag{11}
$$

At the time in (10), the first is $o(v_j)$ and the second is $(2-o(1))v_j$, despite the identical coefficient displacement (4).

## Generator distinction

Let $L_{ab}$ be the skew matrix of the plane generator on $\Lambda^4\mathbb R^N$, so $X_{ab}=(L_{ab}J)\cdot\nabla_J$. Since $\sum_{a<b}L_{ab}^2=-4(N-4)I$, the orbital coefficient diffusion has drift $-J$, just as OU, but its second-order coefficient is

$$
Q(J)=\frac1{4(N-4)}\sum_{a<b}(L_{ab}J)(L_{ab}J)^\mathsf T.
$$

Its generator is

$$
\mathcal L_{\mathrm{orb}}=Q(J):\nabla^2-J\cdot\nabla,
\qquad \mathbb E Q(J)=I_M.
\tag{12}
$$

The covariance identity follows from the skewness of $L_{ab}$ and the preceding Casimir sum. At every realization, $Q(J)$ has rank at most $\binom N2$, whereas $M=\binom N4$. OU has the full coefficient $I_M$ at every realization. Averaging $Q$ before applying it to a correlated eigenprojector derivative discards precisely this distinction.

In particular, the equality of Gaussian marginals, coefficient covariances, mean quadratic variation, and radial drift does not justify replacing the two generators on an eigenstate statistic. Equations (7)–(10) give an exact failure of that replacement within the actual iid quartic marginal ensemble.

## Consequence for the target

The much faster OU decorrelation uses changes outside a fixed spin orbit. It is not captured by a rotation process with the same low-order disorder statistics. The [orbital derivative analysis](orbital-transverse-noise.md) quantifies the contribution from the Euclidean projection of actual Gaussian noise onto orbit tangents; its normalization differs from the covariance-matched process (2).

Neither rate controls $v_j$, and neither bounds the maximum over central eigenstates. The target still requires an amplitude estimate, an exceptional-state count, or a comparison for the correlated transverse disorder flow. This result explains why the full joint noise law matters without substituting temporal decorrelation for strong ETH.
