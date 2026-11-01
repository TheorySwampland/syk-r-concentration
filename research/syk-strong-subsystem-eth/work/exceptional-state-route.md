# Excluding Gaussian exceptional states with independent quartic disorder

Status: two uniform exclusion theorems below have complete derivations, not yet independently reviewed. They use the full independent Gaussian quartic law and rule out the Gaussian-vacuum mechanism of the correlated countermodel in [positivity-route.md](positivity-route.md). They do not settle strong subsystem ETH: a state with one nonthermal local marginal can lie far outside the excluded families.

The stronger exclusion covers a vacuum plus an arbitrary superposition of two quasiparticle excitations, after optimizing the fermionic basis using all the disorder. The second theorem permits an arbitrary, possibly highly entangled bath, but requires many exactly pure fermionic modes. Neither theorem assumes that the chosen basis or state is independent of the Hamiltonian.

## Setup

Write $N=2n$, $M=\binom N4$, and use the normalization of the [problem](../input/63-syk-strong-subsystem-eth.md). The sign multiplying each Hermitian quartic monomial will be irrelevant. An orthogonal Majorana basis $R$ defines fermionic creation operators $a_j^\dagger(R)$ and a Gaussian vacuum $\Omega_R$. Let $\mathcal F_r(R)$ be its $r$-quasiparticle sector and let $\Pi_r(R)$ be the corresponding projector. Orthogonal frames of either orientation can be used; their two components only change a fixed factor in the covering argument.

For a fixed frame, define

$$
V_R=\Pi_4(R)H\Pi_0(R)+\Pi_6(R)H\Pi_2(R),
\qquad
T_R=\Pi_4(R)H\Pi_2(R).
$$

The two summands of $V_R$ are the restrictions of the same pure four-creation operator. The contamination $T_R$ raises quasiparticle number by two.

The following estimates concern the physical operator norm and physical state-vector norm. No normalized-trace average appears in their conclusions.

## Uniform exclusion of the vacuum and two-excitation family

There are absolute constants $C,c>0$ such that, for all sufficiently large $N$, with probability at least $1-\exp(-cN^2\log N)$,

$$
\boxed{
\inf_R\ \inf_{\substack{\psi\in\mathcal F_0(R)\oplus\mathcal F_2(R)\\\|\psi\|=1}}\ \inf_{E\in\mathbb R}
\|(H-E)\psi\|^2
\ge 1-C\sqrt{\frac{\log N}{N}}.
}
\tag{1}
$$

In particular every vector in this family has energy variance at least the right-hand side. This excludes exact eigenvectors and approximate eigenvectors with residual $o(1)$ in the variance-one normalization, uniformly over all disorder-dependent Bogoliubov bases and all two-excitation amplitudes.

For Gaussian vacua alone the sharper estimate is

$$
\boxed{
\inf_R\operatorname{Var}_{\Omega_R}(H)
\ge 1-C\frac{\sqrt{\log N}}{N}.
}
\tag{2}
$$

The comparison is with the full order-one spectral width, not with the exponentially small level spacing.

### Pure four-creation coefficient

Fix a frame temporarily. Write the pure raising term as

$$
C^\dagger=\sum_{|I|=4}c_Ia_I^\dagger.
$$

Each $c_I$ uses exactly the sixteen Majorana quartic coefficients obtained by choosing one Majorana from each of four distinct complex modes. Eight coefficients contribute to its real part and eight to its imaginary part, with unit-modulus signs. Distinct mode sets use disjoint coefficient sets. Consequently the $c_I$ are independent circular complex Gaussians with

$$
\mathbb E|c_I|^2=\frac{16}{M},
\qquad
\operatorname{Var}(\operatorname{Re}c_I)
=\operatorname{Var}(\operatorname{Im}c_I)=\frac8M.
\tag{3}
$$

In particular

$$
\|C^\dagger\Omega\|^2\ \stackrel{d}{=}\ \frac8M\chi^2_{2\binom n4},
\qquad
\mu_0:=\mathbb E\|C^\dagger\Omega\|^2
=\frac{16\binom n4}{M}=1-O(N^{-1}).
\tag{4}
$$

For any unit $b\in\mathcal F_2$, exterior multiplication gives $C^\dagger b=c\wedge b$. The elementary coefficient Cauchy–Schwarz estimate is

$$
\|c\wedge b\|^2\le\binom64\|c\|^2\|b\|^2=15\|c\|^2\|b\|^2.
\tag{5}
$$

Thus, as a quadratic form in independent standard real Gaussian variables, $\|C^\dagger b\|^2$ has covariance operator norm at most $120/M$. Its mean is independent of the unit two-form $b$:

$$
\mathbb E\|C^\dagger b\|^2
=\mu_2:=\frac{16\binom{n-2}{4}}{M}=1-O(N^{-1}).
\tag{6}
$$

For completeness, the covariance of $c$ is invariant under $U(n)$, so $\mathbb E(C^\dagger)^*C^\dagger$ commutes with the irreducible representation $\Lambda^2\mathbb C^n$ and is scalar. Evaluating it at $b=e_1\wedge e_2$ gives (6). One can alternatively verify the scalar identity by expanding the independent coefficients.

A real Gaussian quadratic form with positive covariance $K$, $\|K\|\le C/M$, and $\operatorname{Tr}K=O(1)$ obeys

$$
\Pr\big[|\xi^TK\xi-\operatorname{Tr}K|>t\big]
\le2\exp(-cMt^2),\qquad 0<t<1.
\tag{7}
$$

Indeed $\operatorname{Tr}K^2\le(C/M)\operatorname{Tr}K=O(M^{-1})$, and the elementary Gaussian quadratic-form bound applies.

Apply (7) to a fixed-radius net of the unit sphere in $\Lambda^2\mathbb C^n$, with at most $\exp(CN^2)$ points. The usual Hermitian quadratic-form net inequality gives, for fixed $R$,

$$
\left\|\left(\Pi_6H\Pi_2\right)^*
\left(\Pi_6H\Pi_2\right)-\mu_2\Pi_2\right\|
\le C t
\tag{8}
$$

except with probability $2\exp(CN^2-cMt^2)$. The analogous vacuum estimate is immediate from (4).

### Raising by two is uniformly small

For a fixed frame, normal ordering yields

$$
H_{+2}
=\sum_{i<j}d_{ij}a_i^\dagger a_j^\dagger
+\sum_{i<j<k,\ell}t_{ijk;\ell}
a_i^\dagger a_j^\dagger a_k^\dagger a_\ell.
\tag{9}
$$

Repeated indices between the triple and $\ell$ are allowed. The top normal-ordered coefficient map from the Majorana quartic tensor to $t$ has Euclidean operator norm at most $C/\sqrt M$. The pair coefficient $d$ is a single contraction of that tensor and its coefficient-map norm is at most $C\sqrt N/\sqrt M$. These bounds can be seen by first making the unitary change from Majorana one-particle coordinates to creator/annihilator coordinates in the exterior fourth power. Taking a type $(3,1)$ component has bounded norm; one contraction sums at most $n$ diagonal entries and costs at most $\sqrt n$ by Cauchy–Schwarz. All expansion multiplicities are absolute constants.

It follows that the real covariance operators satisfy

$$
\operatorname{Cov}(\operatorname{vec}t)\le\frac CM I,
\qquad
\operatorname{Cov}(d)\le\frac{CN}{M}I.
\tag{10}
$$

View $t$ as a matrix from $\mathbb C^n$ to $\Lambda^3\mathbb C^n$. The annihilation map $b\mapsto(a_\ell b)_\ell$ on $\mathcal F_2$ has norm $\sqrt2$; exterior multiplication from $\Lambda^3\mathbb C^n\otimes\mathbb C^n$ to $\Lambda^4\mathbb C^n$ has norm at most $2$. Thus

$$
\|T_R\|\le\sqrt6\|d\|+2\sqrt2\|t\|_{\mathrm{op}}.
\tag{11}
$$

Equation (10) gives $\mathbb E\|d\|\le C N^{-1/2}$. It also gives

$$
\mathbb E\|t\|_{\mathrm{op}}
\le\frac C{\sqrt M}\left(\sqrt{\binom n3}+\sqrt n\right)
\le C N^{-1/2}.
\tag{12}
$$

One elementary proof of (12) uses fixed-radius nets in the domain and range unit spheres. Every scalar matrix element has real and imaginary variance at most $C/M$; a union bound over $\exp(C(n+\binom n3))$ tests and integration of the Gaussian tail gives the displayed expectation. Independence of matrix entries is not assumed.

Moreover, (11) and the coefficient-map bounds show that $\|T_R\|$, as a function of the standard real Gaussian vector $J$, is $C\sqrt N/\sqrt M$-Lipschitz. Gaussian concentration therefore gives

$$
\Pr\left[\|T_R\|>CN^{-1/2}+u\right]
\le2\exp(-cMu^2/N).
\tag{13}
$$

### Optimization over the fermionic basis

Take a net of $O(N)$ in Frobenius distance $N^{-6}$, with at most $\exp(CN^2\log N)$ elements. On the coefficient event $\|J\|_2\le2\sqrt M$, whose complement has probability $\exp(-cM)$, the crude deterministic bound $\|H\|\le\|J\|_2=O(N^2)$ suffices.

Nearby orthogonal matrices have compatible local spin lifts obeying

$$
\|U_R-U_S\|\le C\sqrt N\|R-S\|_{\mathrm F}.
\tag{14}
$$

To see this, write $R^{-1}S=e^X$ for a small real skew matrix. The spin generator is a quadratic Majorana operator whose norm is bounded by the sum of its canonical rotation angles, at most $C\sqrt N\|X\|_{\mathrm F}$. The possible sign of a lift has no effect on any conjugated block. Hence every block $\Pi_jU_R^*HU_R\Pi_i$ changes by at most $C\sqrt N\|H\|\|R-S\|_{\mathrm F}$; the chosen mesh makes this error negligible below.

Use

$$
t=K\frac{\sqrt{\log N}}N,
\qquad
u=K\sqrt{\frac{\log N}N}
$$

in (8) and (13), respectively. For a fixed sufficiently large $K$, both failure exponents dominate the frame-net entropy. Extending from the net with (14) gives, simultaneously for every frame,

$$
\begin{aligned}
\left|\|C_R^\dagger\Omega_R\|^2-1\right|
&\le C\frac{\sqrt{\log N}}N,\\
\left\|\left(C_R^\dagger|_{\mathcal F_2(R)}\right)^*
\left(C_R^\dagger|_{\mathcal F_2(R)}\right)-I\right\|
&\le C\frac{\sqrt{\log N}}N,\\
\|T_R\|&\le C\sqrt{\frac{\log N}N}.
\end{aligned}
\tag{15}
$$

For the second line the net-extension error in the Gram matrix is bounded by the block difference times the sum of block norms. Even using the crude $O(N^2)$ norms, the mesh $N^{-6}$ makes this $O(N^{-3/2})$, below the stated tolerance.

### Leakage completes the proof

Write $\psi=a\Omega_R+b$ with $b\in\mathcal F_2(R)$ and $|a|^2+\|b\|^2=1$. The four- and six-excitation components are

$$
\Pi_4H\psi=aC_R^\dagger\Omega_R+T_Rb,
\qquad
\Pi_6H\psi=C_R^\dagger b.
$$

Both sectors are orthogonal to $\psi$, so subtracting any scalar $E$ does not change these components. With $\delta=C\sqrt{\log N}/N$ and $\eta=C\sqrt{\log N/N}$, (15) implies

$$
\begin{aligned}
\|(H-E)\psi\|^2
&\ge\|aC_R^\dagger\Omega_R+T_Rb\|^2+\|C_R^\dagger b\|^2\\
&\ge(1-\delta)(|a|^2+\|b\|^2)
-2\sqrt{1+\delta}\,\eta|a|\|b\|\\
&\ge1-\delta-\sqrt{1+\delta}\,\eta.
\end{aligned}
$$

This proves (1). Setting $b=0$ proves (2).

## Many exactly pure modes with an arbitrary bath

There are absolute $C,c>0$ with the following property. If

$$
4\le k\le n,\qquad k^3\ge C N\log N,
\tag{16}
$$

then with probability at least $1-\exp(-ck^4)$, every normalized state with $k$ exactly pure fermionic modes in any orthogonal Majorana frame satisfies

$$
\boxed{
\inf_{E\in\mathbb R}\|(H-E)\psi\|^2
\ge\frac{8\binom k4}{\binom N4}.
}
\tag{17}
$$

Here “exactly pure modes” means that, after choosing occupations and a Bogoliubov frame, $\psi=\Omega_k\otimes\phi$; the bath vector $\phi$ is arbitrary and can depend on all the disorder. A pure joint state whose individual fermionic modes are pure factors in this way. Occupied modes may be converted to vacuum modes by changing the frame, with either orientation allowed.

### Projection eliminates bath dependence

Project $H(\Omega_k\otimes\phi)$ onto the sector with exactly four excitations among the $k$ frozen modes. A quartic term involving any bath Majorana can create at most three such excitations. Therefore the projection is exactly

$$
\left(\sum_{I\subset\{1,\ldots,k\},\ |I|=4}c_I|I\rangle\right)\otimes\phi.
\tag{18}
$$

Its squared norm is independent of $\phi$ and has law

$$
X_R\ \stackrel{d}{=}\ \frac8M\chi^2_{2\binom k4},
\qquad
\mathbb EX_R=\mu_k:=\frac{16\binom k4}{M}.
\tag{19}
$$

For each fixed frozen-mode frame,

$$
\Pr[X_R<\tfrac34\mu_k]\le\exp(-ck^4).
\tag{20}
$$

Only a real orthonormal $2k$-frame must be covered; the bath basis does not enter (18). Such frames have a Frobenius $\varepsilon$-net of cardinality at most $(C\sqrt k/\varepsilon)^{2Nk}$. On $\|J\|_2\le2\sqrt M$, the coefficient vector in (18) is $C$-Lipschitz in that frame. Indeed it is the normalized quartic tensor contracted against an exterior-four product of the frame vectors, and telescoping that product costs only its fixed degree. Choose $\varepsilon=c_0\sqrt{\mu_k}\asymp k^2/N^2$ with a sufficiently small absolute $c_0$. The net has logarithmic size at most $C Nk\log N$ and passing from the net to all frames changes the vector norm by at most a small fixed fraction of $\sqrt{\mu_k}$.

Under (16), the union bound in (20) therefore gives $X_R\ge\mu_k/2$ for every frame, with failure at most $\exp(-ck^4)$. The projected component is orthogonal to $\psi$, so it is also a component of $(H-E)\psi$. This proves (17).

If $k^3/(N\log N)\to\infty$, the same argument with a vanishing relative tolerance strengthens the right-hand side to $(1-o(1))\mu_k$. At $k\asymp N$ the residual lower bound is order one. The threshold in (16) is the point where the independent four-creation coefficient count $\asymp k^4$ dominates the optimized frame entropy $O(Nk\log N)$; no bath Hilbert-space net is used.

## Relation to the ETH obstacle

The correlated construction in [positivity-route.md](positivity-route.md) arranged a Gaussian vacuum at a central eigenvalue. Equations (1)–(2) show that independent quartic disorder forbids this mechanism with an order-one residual, even if the basis is chosen after seeing the entire Hamiltonian and an arbitrary two-excitation correction is added. Equation (17) permits an arbitrary bath and rules out simultaneous exact purity of sufficiently many optimized fermionic modes.

These statements are stronger than a finite-dimensional genericity assertion or exclusion of a fixed deterministic vector. Their Gaussian tail exponents absorb the entire continuous basis family, and the conclusion is a uniform lower bound on energy uncertainty.

They still leave the central issue open. A state can have a fixed nonzero first-mode polarization while occupying an exponentially large quasiparticle subspace and having no exactly pure modes. Neither a local defect $|\langle Z_1\rangle|>\varepsilon$ nor a fixed subsystem trace-distance defect implies membership in either excluded family. Thus these results identify a genuinely iid-specific obstruction to one exceptional-state mechanism; they are not a proof of the required eigenstate supremum.

The initial alternatives based only on eigenvalue concentration or Gaussian interpolation were not promoted to claims. Ordered middle eigenvalues are not convex, and scalar rigidity does not bound their parameter derivatives. A route from these exclusions to strong ETH would need an additional reason why a locally polarized eigenstate has limited quasiparticle complexity, or a new concentration estimate that remains effective on a family of exponentially large excitation dimension. No such implication has been established here.
