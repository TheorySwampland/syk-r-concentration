# A quartic realization of the transfer obstruction

Status: complete proposed deterministic construction and exact symmetry identity, not independently reviewed. The positive-measure obstruction in [the transfer-rank note](majorana-transfer-rank.md) can be realized by actual CAR Majoranas, a normalized quartic Hamiltonian with simple parity spectra, and an exact central eigenstate. Every positive fixed transfer moment becomes scalar, and the current generating function converges locally uniformly on the entire complex time plane, while the one-mode defect stays positive. The coefficients are correlated rather than iid Gaussian. This is an obstruction to a proof using only quartic degree, CAR, particle-hole symmetry, moment isotropy, and strip analyticity; it is not a counterexample to the original proposition.

The [entry](../ENTRY.md) was reread in full before this continuation. No existing report or handoff was modified.

## Deterministic quartic construction

Fix $0<g<3/4$. For every $N=8k+2\ge18$, put $n=N/2\ge9$ and choose $\delta_N\downarrow0$ bounded above by a sufficiently small fixed constant. There exist a deterministic Hermitian quartic Hamiltonian $H_N^*$ and a positive-parity exact eigenstate $\psi_N$ such that

$$
\tau((H_N^*)^2)=1,
\qquad H_N^*\psi_N=E_N\psi_N,
\qquad E_N=O(\delta_N/\sqrt N),
\tag{1}
$$

both parity blocks have simple spectra, and

$$
\left\|\rho_{\psi_N,\{1\}}-I_2/2\right\|_1=g.
\tag{2}
$$

Here $\tau$ is normalized full trace. Set $K_N^*=\sqrt N H_N^*$, $e_N=\sqrt N E_N$, and use the three fixed physical probes $\gamma_1,\gamma_2,\gamma_3$. Their exact transfer measure

$$
M_N(B)_{ab}=\langle\gamma_a\psi_N,
\mathbf1_{\{K_{N,-}^*-e_N\in B\}}\gamma_b\psi_N\rangle
$$

has no atom at zero. Its support lies in $[-9,9]$ for sufficiently large $N$, and, for every fixed integer $p\ge1$,

$$
\boxed{
\int\omega^p\,dM_N(\omega)
\longrightarrow\frac{8^p+(-8)^p}{8}I_3.
}
\tag{3}
$$

In particular, the second and fourth limits are $16I_3$ and $1024I_3$. The local polarization in (2) does not disappear.

### Choosing the probe geometry

Define

$$
\Gamma=\begin{pmatrix}0&g&0\\-g&0&0\\0&0&0\end{pmatrix},
\qquad R=\frac34I_3-i\Gamma.
$$

The eigenvalues of $R$ are $3/4+g,3/4,3/4-g$, so it is positive definite. Form an $n\times3$ matrix

$$
V=\begin{pmatrix}
R^{1/2}\\ I_3/\sqrt8\\ I_3/\sqrt8\\0
\end{pmatrix}.
\tag{4}
$$

Then $V^\dagger V=I_3-i\Gamma$, and $\operatorname{Re}(V^\dagger V)=I_3$.

Let $\alpha_j,\beta_j$ be standard normal-mode Majoranas, with vacuum $\Omega=|0^n\rangle$. With $|j\rangle$ denoting the one-particle occupation state, choose the usual phases so that

$$
\alpha_j\Omega=|j\rangle,
\qquad \beta_j\Omega=i|j\rangle.
$$

Define

$$
Q_a=\sum_{j=1}^n
\big((\operatorname{Re}V_{ja})\alpha_j
+(\operatorname{Im}V_{ja})\beta_j\big).
\tag{5}
$$

The three real coefficient vectors in (5) are orthonormal because their real Gram matrix is $\operatorname{Re}(V^\dagger V)$. Hence $\{Q_a,Q_b\}=2\delta_{ab}I$, and

$$
Q_a\Omega=\sum_jV_{ja}|j\rangle,
\qquad
\langle\Omega,iQ_aQ_b\Omega\rangle=\Gamma_{ab}\quad(a\ne b).
\tag{6}
$$

Complete these three real directions to an oriented orthonormal Majorana frame. A parity-preserving spin unitary $U$ then satisfies $U^\dagger\gamma_aU=Q_a$ for $a=1,2,3$.

### Prescribing the transfer frequencies

Consider the normal-mode quartic Hamiltonian

$$
K_0=\sum_{j<k}c_{jk}Z_jZ_k,
\qquad Z_j=-i\alpha_j\beta_j.
\tag{7}
$$

The vacuum and all occupation vectors are exact eigenvectors. If $\lambda_j$ is the energy of $|j\rangle$ relative to the vacuum, then

$$
\lambda_j=-2\sum_{k\ne j}c_{jk},
\qquad
e_\Omega=\sum_{j<k}c_{jk}=-\frac14\sum_j\lambda_j.
\tag{8}
$$

The coefficient-to-row-sum map is onto for $n\ge3$. For arbitrary desired row sums $r_j$, an explicit solution is

$$
c_{jk}=\frac{r_j+r_k}{n-2}
-\frac{\sum_\ell r_\ell}{(n-1)(n-2)}.
\tag{9}
$$

Choose coefficients in the nonempty open set specified by

$$
\begin{array}{ll}
\delta_N<\lambda_j<2\delta_N,&1\le j\le3,\\
|\lambda_j+8|<\delta_N,&4\le j\le6,\\
|\lambda_j-8|<\delta_N,&7\le j\le9,\\
|\lambda_j|<\delta_N/n,&j\ge10.
\end{array}
\tag{10}
$$

Consequently $|e_\Omega|\le13\delta_N/4$. Only the first nine modes have nonzero rows in $V$, so all active transfer frequencies lie in $[-9,9]$ for large $N$.

The variance normalization in (1) can be imposed without changing this construction. The minimal-norm coefficient vector with the row sums in (10), given by (9), has squared norm $O(1/n)$. The kernel of the row-sum map has positive dimension for $n\ge4$. Add a row-zero vector orthogonal to the minimal-norm solution until

$$
\sum_{j<k}c_{jk}^2=N.
\tag{11}
$$

Thus the sphere (11) meets the open set (10) in a nonempty relatively open set. The Clifford monomials $Z_jZ_k$ are orthonormal for $\tau$, so (11) gives $\tau(K_0^2)=N$.

One may simultaneously demand simple parity spectra. For odd $n$, distinct occupation strings in the same parity sector have different vectors of pair products $(z_jz_k)_{j<k}$; equality of their energies therefore defines a proper linear hyperplane in the $c$ coordinates, as in [the original simplicity witness](obstruction-route.md). A finite union of such hyperplanes cannot cover a relatively open subset of the sphere (11). Choose coefficients outside that union. Particle-hole symmetry matches the two simple sector spectra.

Finally set

$$
H_N^*=\frac1{\sqrt N}UK_0U^\dagger,
\qquad \psi_N=U\Omega.
\tag{12}
$$

Spin conjugation preserves quartic degree, parity, and normalized trace. Equations (8), (10), and (11) prove (1), with an exact central eigenstate for all sufficiently large $N$. The first physical covariance entry is $\Gamma_{12}=g$. Since $Z_1=-i\gamma_1\gamma_2$ and odd expectations vanish by parity, the one-mode trace defect is exactly $g$, proving (2).

### Exact transfer calculation

The measure is

$$
M_N=\sum_{j=1}^{9}(\overline{V_{ja}}V_{jb})_{a,b=1}^3\,\delta_{\lambda_j}.
\tag{13}
$$

The first three weights sum to $R$, the next three sum to $I_3/8$, and the next three sum to $I_3/8$. Conditions (10) prove (3). The exact particle-hole partner of $\Omega$ is the fully occupied state. It is orthogonal to every one-particle vector because $n\ge9$, so the zero atom is identically zero, consistently with the chosen nonzero active frequencies.

This uses actual CAR operators and an actual quartic eigenstate. No dilation to an unrestricted even Hamiltonian is required. The eigenstate is Gaussian, so the iid [positive-density virial theorem](positive-density-virial.md) already excludes this particular mechanism with high probability in the original ensemble. The role of the construction is to identify which structural hypotheses do not exclude it.

## Analytic current data still miss the collapsing mass

The bounded support in (13) gives more than fixed moment convergence. Define the matrix current generating function

$$
G_N(z)=\int\omega^2e^{z\omega}\,dM_N(\omega),
\qquad z\in\mathbb C.
$$

For every fixed $L<\infty$, the finite-atom formula and (10) give

$$
\boxed{
\sup_{|z|\le L}\|G_N(z)-16\cosh(8z)I_3\|\longrightarrow0.
}
\tag{14}
$$

All fixed derivatives converge locally uniformly as well. Thus imaginary-time strip control, bounded transfer support, and scalar positive-current moments can coexist with the persistent defect (2). Integration of the current data leaves an undetermined matrix constant, carried here by the frequencies approaching zero.

For the positive resolvent matrices $F_{\psi,\eta}$ and $R_{\psi,\eta}$ defined in [the transfer-rank note](majorana-transfer-rank.md), any sequence satisfying $\delta_N\ll\eta_N\ll1$ obeys

$$
F_{\psi_N,\eta_N}\longrightarrow\frac14I_3,
\qquad R_{\psi_N,\eta_N}\longrightarrow R,
\qquad\lambda_2(R_{\psi_N,\eta_N})\longrightarrow\frac34.
\tag{15}
$$

The current Gram is isotropic at this resolution, but its complementary matrix is not close to rank one. At the exact zero atom its rank is zero. This is a realizable failure of exchanging the large-$N$ limit with zero-frequency resolution.

The ensemble in the problem has independent Gaussian coefficients. Construction (12) imposes extensive coefficient correlations and does not meet that assumption. It supplies no lower bound for the probability of a nonthermal eigenstate in iid quartic SYK.

## A grade-sensitive exact pairing identity

There is a genuine simplification for the current-resolvent criterion of local observables whose Clifford degree is divisible by four. It follows from particle-hole symmetry and applies to the actual iid ensemble, without the construction above.

Let $A$ be an even Hermitian Clifford monomial of degree $s$, choose $a$ in its support and $b$ outside it, and use

$$
Q_1=\gamma_a,
\qquad Q_2=i\gamma_aA,
\qquad Q_3=\gamma_b.
\tag{16}
$$

As before, these are odd CAR probes and $iQ_1Q_2=-A$. An odd Hermitian monomial of degree $d$ satisfies

$$
CQ C^{-1}=(-1)^{d(d-1)/2}Q,
\tag{17}
$$

because $C$ fixes each Majorana and conjugates its Hermitian phase. The second probe has degree $d=s-1$. Hence $Q_2$ is $C$-odd precisely when $s\equiv0\pmod4$.

For a Hermitian $Q$ with $CQC^{-1}=-Q$ and $C^2=1$, the complex bilinear form

$$
B_Q(\phi,\psi)=\langle C\phi,Q\psi\rangle
$$

is antisymmetric. For example, in a basis with $C$ equal to complex conjugation, $Q$ is purely imaginary Hermitian, so $Q^{\mathsf T}=-Q$. Consequently

$$
\boxed{\langle C\psi,Q_2\psi\rangle=0
\quad\text{if }|A|\equiv0\pmod4.}
\tag{18}
$$

On the almost-sure simple-spectrum event, the exact zero transfer atom therefore has zero second row and column. Let $F_\eta,R_\eta$ be the $3\times3$ current and residual matrices for (16). Since their total $(1,2)$ entry is $i\langle A\rangle_\psi$,

$$
\langle A\rangle_\psi
=\operatorname{Im}(F_\eta)_{12}
+\operatorname{Im}(R_\eta)_{12}.
$$

Positivity and $(R_\eta)_{11}\le1$ give the target-specific bound

$$
\boxed{
\big|\langle A\rangle_\psi-\operatorname{Im}(F_\eta)_{12}\big|
\le\sqrt{(R_\eta)_{22}}.
}
\tag{19}
$$

For $|A|\equiv0\pmod4$, (18) removes the exact pole in $(R_\eta)_{22}$:

$$
(R_\eta)_{22}
=\sum_{k\ne j}
\frac{\eta^2}{(e_k-e_j)^2+\eta^2}
|\langle C\psi_k,Q_2\psi_j\rangle|^2.
\tag{20}
$$

In particular, if $g_\psi$ denotes the nearest nonzero opposite-sector gap,

$$
\big|\langle A\rangle_\psi-\operatorname{Im}(F_\eta)_{12}\big|
\le\frac{\eta}{\sqrt{g_\psi^2+\eta^2}},
\tag{21}
$$

and at exact resolution,

$$
\boxed{\langle A\rangle_\psi=\operatorname{Im}(F_0)_{12},
\qquad |A|\equiv0\pmod4.}
\tag{22}
$$

Here $F_0$ uses the squared Moore–Penrose inverse of $K_--e$. A sufficient estimate for this grade class is therefore uniform smallness of the single current cross entry $\operatorname{Im}(F_\eta)_{12}$ and the single residual diagonal $(R_\eta)_{22}$. Full real Gram isotropy and a second-eigenvalue bound are unnecessary for that target. Neither uniform estimate has been established in iid SYK at a useful resolution.

For $|A|\equiv2\pmod4$, $Q_2$ is $C$-even and (18) need not hold. This includes the bilinear observable underlying one-mode ETH. At exact resolution its expectation can include the particle-hole partner contribution; the general rank criterion remains relevant.

Equation (18) removes only the exact atom. It does not exclude an accumulation of nonzero transition frequencies in (20), and does not turn (21) into a polynomial-scale estimate. Likewise, matched-sector transition matrices are symmetric for $C$-even probes and antisymmetric for $C$-odd probes. Their resulting edge-reversal cancellations concern sums over source eigenstates and do not bound one row uniformly.

## Consequence for the iid route

The quartic realization rules out a purely algebraic repair of the scalar-moment argument, even after adding the full CAR representation, exact particle-hole pairing, a simple selected spectrum, variance-one normalization, and entire current-generating-function convergence. A successful iid argument must quantitatively prevent the near-zero matrix mass in (15), or show that its source eigenstates are excluded using independence of the coefficient tensor.

The grade-sensitive identity (18) narrows the required statistic for degree-$0\bmod4$ local observables, but it leaves the bilinear class and the nonzero near-zero mass untouched. No uniform large-$N$ current-resolvent or residual estimate for the original iid model is claimed.
