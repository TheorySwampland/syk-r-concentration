# One-mode cavity route

The strong subsystem ETH proposition remains unresolved. This route gives an exact one-mode decomposition, a quantitative operator-norm decoupling theorem, an energy-transfer identity for the cubic coupling, and a precise explanation of why the supplied mesoscopic bath law does not resolve the eigenstate block masses.

The results below are complete derivations within this exploration, except where explicitly identified as an unproved continuation. Their new ingredient is the odd-cubic Clifford structure; treating the cavity coupling as an independent-entry matrix would give the wrong leading picture.

## Block decomposition

Let $L=N-2=8k$ and $M=\binom N4$. Use bath Majoranas $\eta_1,\ldots,\eta_L$ so that

$$
\gamma_1=X\otimes I,\quad
\gamma_2=Y\otimes I,\quad
\gamma_{a+2}=Z\otimes\eta_a.
$$

Absorbing harmless signs and an interchange of two independent Gaussian families into their names, the Hamiltonian has the exact distributional representation

$$
H=I\otimes H_0+\alpha X\otimes Q_x+\alpha Y\otimes Q_y+Z\otimes K,
\qquad
\alpha^2=\frac{\binom L3}{M}.
$$

Here the four coefficient families are mutually independent:

* $H_0$ is the quartic bath Hamiltonian with coefficient variance $M^{-1}$.
* $Q_x,Q_y$ are independent Hermitian odd-cubic Gaussian Hamiltonians, each normalized by $\binom L3^{-1/2}$ so that $\mathbb E\tau_b(Q_j^2)=1$.
* $K$ is a Hermitian quadratic bath Hamiltonian with coefficient variance $M^{-1}$.

With $\tau_b=2^{-L/2}\operatorname{Tr}$, set

$$
a_0=\mathbb E\tau_b(H_0^2)=\frac{\binom L4}{M},
\qquad
a_2=\mathbb E\tau_b(K^2)=\frac{\binom L2}{M}.
$$

Then

$$
a_0+2\alpha^2+a_2=1,
\qquad
\alpha^2\sim\frac4N,
\qquad
a_2\sim\frac{12}{N^2}.
$$

The bath parity $P_b$ gives the positive total-parity decomposition

$$
\mathcal H_N^+
=(|0\rangle\otimes\mathcal H_b^+)
\oplus(|1\rangle\otimes\mathcal H_b^-),
\qquad
H_+=\begin{pmatrix}A&B\\B^\dagger&D\end{pmatrix},
$$

where

$$
A=(H_0+K)_+,
\quad D=(H_0-K)_-,
\quad B=\alpha P_b^+(Q_x-iQ_y)P_b^-.
$$

For a normalized vector $\psi=(u,v)$ in this sector, the reduced state of the first mode is diagonal and

$$
\left\|\rho_1-\frac{I_2}{2}\right\|_1
=\left|\|u\|^2-\|v\|^2\right|.
$$

Thus the one-mode target asks for asymptotically equal block masses of every central eigenvector.

## Operator-norm decoupling

**Proved.** There is an absolute constant $C$ such that

$$
\mathbb E\left\|H-I\otimes H_0\right\|^2\le\frac CN.
$$

In particular, $\|B\|=O_{\Pr}(N^{-1/2})$. This is a physical operator-norm statement, stronger than a normalized trace estimate.

The cubic estimate proved in [cubic-coupling.md](cubic-coupling.md) is

$$
\sup_{L\ge6}\mathbb E\|Q_j\|^2\le 7+6\sqrt2.
$$

For the quadratic term, orthogonal diagonalization of its coefficient matrix gives

$$
K=\sum_{r=1}^{L/2}\kappa_r\,i\widetilde\eta_{2r-1}\widetilde\eta_{2r},
\qquad
\|K\|=\sum_r|\kappa_r|,
\qquad
\tau_b(K^2)=\sum_r\kappa_r^2.
$$

Consequently,

$$
\mathbb E\|K\|^2\le\frac L2a_2=O(N^{-1}).
$$

The triangle inequality and $(x+y+z)^2\le3(x^2+y^2+z^2)$ now give

$$
\mathbb E\|H-I\otimes H_0\|^2
\le3\left(2\alpha^2(7+6\sqrt2)+\frac L2a_2\right)=O(N^{-1}).
$$

Small operator-norm perturbation does not imply small eigenvector perturbation: the bath spacings are exponentially smaller than $N^{-1/2}$. Conversely, an operator-norm approximation of resolvents at $\eta\gg N^{-1/2}$ can remain insensitive to the cavity mixing, since

$$
\left\|(H-z)^{-1}-(I\otimes H_0-z)^{-1}\right\|
\le\frac{\|H-I\otimes H_0\|}{\eta^2}.
$$

Relative to the universal resolvent bound $\eta^{-1}$, this difference is $o_{\Pr}(1)$ when $\eta\sqrt N\to\infty$.

## Cubic covariance

For a bath operator mapping the negative-parity sector to itself, define

$$
\mathcal T_3(R)=\binom L3^{-1}
\sum_{|T|=3}\Gamma_T R\Gamma_T,
\qquad \Gamma_T=i\eta_T.
$$

Its output acts on the positive-parity sector. Conditional on $H_0,K$,

$$
\mathbb E_B[B R B^\dagger]=2\alpha^2\mathcal T_3(R).
$$

On a fixed even Clifford degree $s$, this channel has multiplier

$$
\lambda_s=\binom L3^{-1}
\sum_{r=0}^3(-1)^r\binom sr\binom{L-s}{3-r}
=1-\frac{6s}{L}+O_s(L^{-2}).
$$

In particular, it preserves rather than suppresses fixed low-degree bath structure to leading order. For example,

$$
\mathcal T_3((H_0)_-)=\lambda_4(H_0)_+,
\qquad
\mathcal T_3(K_-)=\lambda_2K_+.
$$

Thus Gaussianity and independence of the cubic coefficients do not supply a scalar covariance map. A cavity replacement by $2\alpha^2m_D(z)I$ would require additional information about the bath resolvent inside this channel.

There is another important distinction from an independent-entry block. The normalized coupling $\widetilde B=Q_x-iQ_y$ satisfies

$$
\|\widetilde B^2\|_{2,\tau_b}\xrightarrow{\Pr}0,
$$

and its singular-value-squared empirical law, including restriction to either bath parity block, converges in probability to

$$
\frac12\delta_0+\frac12\delta_4.
$$

The full proof is in [cubic-coupling.md](cubic-coupling.md). It follows from approximate anticommutation of the independent odd cubics. Accordingly, a uniform inverse-coupling or smallest-singular-value bound cannot be inferred from their normalized variance. This law does not itself produce an eigenstate obstruction, because the nearly dark singular directions need not be invariant under the bath Hamiltonian.

There is nevertheless positive information about their orientation: [cubic-frame-concentration.md](cubic-frame-concentration.md) proves that, in any bath eigenbasis independent of the cubic disorder, every basis vector has total coupling strength equal to its mean up to relative $O_{\Pr}(N^{-1/4})$, uniformly over the exponential basis size. Thus the nearly dark directions require coherent superpositions in such a basis. Total-strength concentration does not yet control coherent mixing inside a resonant energy window or the disorder-dependent components of the full eigenvectors.

## Energy-transfer scale

The coupling is concentrated in a bath-energy strip of width $N^{-1/2}$, rather than being spectrally homogeneous across an order-one band.

Define the combinatorial probabilities

$$
p_{43}=\frac{4\binom{L-4}{2}+4}{\binom L3}
=\frac{12}{L}+O(L^{-2}),
$$

$$
p_{23}^{\mathrm{even}}
=\frac{\binom{L-3}{2}+3}{\binom L2}
=1+O(L^{-1}).
$$

The first is the probability that a quartic and a cubic support intersect oddly; the second is the probability that a quadratic and a cubic support intersect evenly.

Let $d_b=2^{L/2-1}$ be a bath-sector dimension, and use $\tau_+$ for its normalized trace. Independence and Clifford orthogonality give the exact identities

$$
\mathbb E\tau_+(BB^\dagger)=2\alpha^2,
$$

$$
\mathbb E\tau_+\!\left((AB-BD)(AB-BD)^\dagger\right)
=8\alpha^2\left(a_0p_{43}+a_2p_{23}^{\mathrm{even}}\right).
$$

To see the second identity, write $AB-BD=[H_0,B]+\{K,B\}$. The cross term has zero expectation by independence and centering of $H_0$ and $K$. A quartic-cubic commutator has squared coefficient $4$ precisely for an odd intersection, while a quadratic-cubic anticommutator has squared coefficient $4$ precisely for an even intersection. Averaging each contributing Gaussian pair leaves the identity operator, giving the formula in each parity sector.

Therefore the ratio of the averaged second energy-transfer moment to the averaged total coupling weight is

$$
\frac{\mathbb E\tau_+\!\left((AB-BD)(AB-BD)^\dagger\right)}{\mathbb E\tau_+(BB^\dagger)}
=4\left(a_0p_{43}+a_2p_{23}^{\mathrm{even}}\right)
=\frac{48}{N}+O(N^{-2}).
$$

More explicitly, diagonalize $A$ and $D$ with eigenvalues $a_i,d_j$. Then

$$
\tau_+\!\left((AB-BD)(AB-BD)^\dagger\right)
=d_b^{-1}\sum_{i,j}(a_i-d_j)^2|B_{ij}|^2.
$$

Hence, for deterministic $w>0$,

$$
\mathbb E\!\left[d_b^{-1}\sum_{|a_i-d_j|>w}|B_{ij}|^2\right]
\le\frac{8\alpha^2(a_0p_{43}+a_2p_{23}^{\mathrm{even}})}{w^2}.
$$

For $w\sqrt N\to\infty$, the expected off-strip weight is negligible compared with $\mathbb E\tau_+(BB^\dagger)$. This is a trace-weight statement; it does not assert uniform control of every bath eigenvector.

### Transport of the nearly dark direction

Define the Hermitian bath observable

$$
W=\frac i2[Q_x,Q_y],
\qquad
\widetilde B\widetilde B^\dagger=Q_x^2+Q_y^2+2W.
$$

Since $Q_x^2,Q_y^2$ tend to the identity in normalized $L^2$, $W$ is the leading dark/bright observable. Its Clifford components have degrees six and two only. For two independent uniformly chosen triple supports, set

$$
p_0=\frac{\binom{L-3}{3}}{\binom L3},
\qquad
p_2=\frac{3(L-3)}{\binom L3}.
$$

Gaussian independence gives exactly

$$
\mathbb E\|P_6W\|_{2,\tau_b}^2=p_0,
\qquad
\mathbb E\|P_2W\|_{2,\tau_b}^2=p_2.
$$

Indeed, the commutator of two cubic monomials is nonzero for even support intersection, and each surviving ordered Gaussian pair has unit squared coefficient in $W$. Here $p_0\to1$ and $p_2=O(L^{-2})$.

For any fixed degree $s$, let

$$
p_{4,s}=\binom L4^{-1}
\sum_{r\in\{1,3\}}\binom sr\binom{L-s}{4-r}.
$$

Conditional on $W$, averaging the independent quartic bath gives $4a_0p_{4,s}$ times the squared coefficient norm on degree $s$. Therefore

$$
\mathbb E\|[H_0,W]\|_{2,\tau_b}^2
=4a_0\bigl(p_0p_{4,6}+p_2p_{4,2}\bigr)
=\frac{96}{N}+O(N^{-2}).
$$

The nearly dark observable is consequently transported by the bath on the same $\sqrt N$ time scale as the physical cavity coupling. Its approximate fermionic structure does not supply a further adiabatic small parameter at the resonant scale. The displayed second moment neither proves actual relaxation nor excludes unusually persistent dark directions.

## Exact mass identity

For $z\notin\operatorname{spec}D$, introduce the self-energy

$$
\Sigma(z)=B(D-z)^{-1}B^\dagger.
$$

The upper-left block of the full resolvent is

$$
G_{++}(z)=\bigl(A-z-\Sigma(z)\bigr)^{-1}.
$$

If $\psi=(u,v)$ is an eigenvector of energy $E$ and $E\notin\operatorname{spec}D$, then

$$
v=-(D-E)^{-1}B^\dagger u,
\qquad
\frac{\|v\|^2}{\|u\|^2}
=\left\langle\widehat u,\Sigma'(E)\widehat u\right\rangle,
\qquad \widehat u=\frac{u}{\|u\|}.
$$

Thus a sufficient one-mode statement would be the uniform on-shell estimate

$$
\left\langle\widehat u, B(D-E)^{-2}B^\dagger\widehat u\right\rangle
=1+o_{\Pr}(1)
$$

over all central eigenvectors. This is unproved. The direction $\widehat u$ is selected by the same cubic coupling through the nonlinear eigenvalue equation, so conditioning on $H_0,K$ does not make it an independent test vector.

At positive imaginary part there is an exact identity valid for every eigenvector, without the condition $E\notin\operatorname{spec}D$:

$$
\begin{aligned}
\frac1\eta\langle u,\operatorname{Im}\Sigma(E+i\eta)u\rangle
&=\langle u,B((D-E)^2+\eta^2)^{-1}B^\dagger u\rangle\\
&=\|v\|^2-\eta^2\langle v,((D-E)^2+\eta^2)^{-1}v\rangle.
\end{aligned}
$$

Using $B^\dagger u=-(D-E)v$, it also obeys the uniform bound

$$
0\le\frac1\eta\langle u,\operatorname{Im}\Sigma(E+i\eta)u\rangle
\le\frac{\|B\|^2}{\eta^2}\|u\|^2.
$$

When $\eta\sqrt N\to\infty$, the right side is $o_{\Pr}(1)$ uniformly over eigenvectors. Therefore, at such a resolution, this smoothed expression does not approximate the block mass $\|v\|^2$: almost the entire mass is in the explicitly subtracted term. This is true even if the desired balanced-mass statement holds.

## Comparison with the supplied bath law

Theorem 1.4 of the supplied [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), labeled `theo:locallaw` in the source, starts at

$$
\eta\ge(\log L)^\varepsilon\sqrt{\alpha_{L,4}},
\qquad \alpha_{L,4}\asymp L^{-1}.
$$

Thus its lower resolution is larger than $N^{-1/2}$ by a growing logarithmic factor. It controls normalized bath spectral traces on scales where the preceding cavity mass signal is already $o_{\Pr}(1)$. Even an operator-valued replacement at those scales would not by itself recover the missing subtraction term.

There is also a direct model mismatch: the available theorem applies to $H_0$ in either bath parity sector, whereas the blocks $A,D$ contain the independent quadratic perturbation $\pm K$. Its operator norm is comparable to the resonant $N^{-1/2}$ scale. One cannot simply cite the quartic theorem for the mixed blocks at that scale. Resolvent perturbation estimates are available above the scale, but do not address the on-shell mass identity.

## Remaining estimate

The concrete unresolved problem is eigenvector mixing within the resonant bath-energy strip of width $N^{-1/2}$, with a cubic coupling that has approximately fermionic, partly dark singular structure. The existing bath trace law neither estimates the disorder-dependent on-shell direction in $\Sigma'(E)$ nor controls how the bath Hamiltonian transports vectors out of the nearly dark singular subspace.

A proof could seek a joint local law for the bath Hamiltonian and the cubic-generated fermionic mode at this resonant scale, followed by a bound that is uniform over the coupled eigenvectors. This is a more specific target than scalar self-energy concentration. No such estimate has been established here.
