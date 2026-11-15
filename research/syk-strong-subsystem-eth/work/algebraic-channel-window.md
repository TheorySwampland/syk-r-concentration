# Algebraic channel mass at a very fine resolution

Status: the actual Gaussian quartic bath has a deterministic shrinking physical resolution at which both cubic channel masses vanish uniformly over every window center and every coherent source vector. The proved resolution is only $\delta_L=\exp[-CL2^L]$, far below the many-body spacing scale and far from the polynomial resolution sought by the residual-frame route. The proof uses an integer squarefree characteristic discriminant, Gaussian polynomial anti-concentration, and the established deterministic rank-one channel bounds. It allows two-dimensional bath eigenspaces and does not presume simplicity for $L=8k$. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. No localized Schur lower bound or strong subsystem ETH conclusion is asserted.

## Statement

Let $L$ be even and sufficiently large, let $M=\binom L4$, and let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad
K=\sqrt L\,G,\qquad g_I\sim N(0,1)
$$

be the pure quartic bath. Fix either parity sector for the spectral projection. There are absolute constants $C,c,C_1,C_2>0$ such that, with

$$
\delta_L=\exp[-CL2^L],
$$

one has

$$
\boxed{\quad
\Pr\!\left[
\sup_{a\in\mathbb R}
\left\|\Sigma_3\!\left(\mathbf1_{[a-\delta_L,a+\delta_L]}(K)\right)\right\|
>C_1L^{-2}
\right]\le Ce^{-cL},
\quad}
\tag{1}
$$

and

$$
\boxed{\quad
\Pr\!\left[
\sup_{a\in\mathbb R}
\left\|\Sigma_3^2\!\left(\mathbf1_{[a-\delta_L,a+\delta_L]}(K)\right)\right\|
>C_2L^{-3}
\right]\le Ce^{-cL}.
\quad}
\tag{2}
$$

The two inequalities hold simultaneously, and a finite union gives the same assertion for both target parity sectors. Every smaller window radius is included by positivity. These are full operator-norm bounds, not merely fixed-direction or averaged estimates.

## Integer characteristic polynomial

Use the prescribed Jordan–Wigner representation and restrict to one parity sector of dimension

$$
D=2^{L/2-1}.
$$

Set $\widetilde H=\sum_I g_I\Gamma_I$, so $K=\sqrt{L/M}\,\widetilde H$. Each restricted quartic matrix has entries in $\{0,\pm1,\pm i\}$. Therefore

$$
p(g,x)=\det(xI-\widetilde H(g))
$$

initially has coefficients in $\mathbb Z[i]$. It is real for every real $g,x$ because $\widetilde H(g)$ is Hermitian, so its imaginary coefficient polynomial vanishes identically. Thus

$$
p\in\mathbb Z[g,x].
$$

It is monic of degree $D$ in $x$ and homogeneous of total degree $D$ in $(g,x)$.

Over the field $\mathbb Q(g)$, write its monic factorization as

$$
p=\prod_{\nu=1}^{q}h_\nu^{\,e_\nu},
$$

where the $h_\nu$ are distinct monic irreducible polynomials of positive $x$ degree. Each $h_\nu$ belongs to $\mathbb Z[g,x]$: monic factors over the fraction field of the integrally closed ring $\mathbb Z[g]$ have coefficients in that ring. Each factor is also homogeneous. Indeed, highest and lowest total degrees are additive under multiplication in an integral domain, and the homogeneous product has equal highest and lowest degrees. Since $h_\nu$ is monic in $x$, its total degree equals its $x$ degree.

## A multiplicity-two witness

The quartic family contains the commuting diagonal Hamiltonian

$$
H_{\rm diag}=\sum_{1\le j<k\le L/2}c_{jk}Z_jZ_k.
$$

Choose the coefficients outside the finite collection of hyperplanes equating two distinct pair-product vectors. If $z_jz_k=z'_jz'_k$ for all pairs, then $z'=z$ or $z'=-z$. Consequently every eigenvalue of this witness has multiplicity at most two in a fixed parity sector. When $L/2$ is odd, global sign reversal changes parity, and the witness is simple in that sector.

This implies

$$
e_\nu\le2\qquad\text{for every }\nu.
\tag{3}
$$

If an exponent were at least three, its monic factor would retain positive degree after specialization to the witness, and every root of that factor would occur in the specialized $p$ at least three times. That contradicts the witness. This argument does not require the witness to avoid collisions between different specialized factors.

Define the monic squarefree part

$$
f(g,x)=\prod_\nu h_\nu(g,x),\qquad s=\deg_x f.
$$

Then $D/2\le s\le D$. Its discriminant

$$
\Delta(g)=\operatorname{disc}_x f(g,x)
$$

is a nonzero integer polynomial. Nonvanishing follows from separability in characteristic zero and the distinct irreducible factors. Homogeneity gives

$$
\deg_g\Delta=\kappa=s(s-1)\le D(D-1)<D^2.
\tag{4}
$$

Whenever $\Delta(g)\ne0$, the distinct eigenvalues of $\widetilde H(g)$ are exactly the $s$ simple roots of $f(g,x)$, and their multiplicities as roots of $p$ are the fixed exponents $e_\nu\le2$. Thus every eigenspace then has dimension at most two.

## A scale-free lower norm for the discriminant

Because $\Delta$ is a nonzero integer polynomial of degree $\kappa$,

$$
\|\Delta\|_{L^2(\gamma_M)}\ge1,
\tag{5}
$$

where $\gamma_M$ is the standard Gaussian coefficient law. To see this, expand in products of monic probabilists' Hermite polynomials. For a nonzero top-degree monomial $g^\alpha$ with integer coefficient $c_\alpha$, the corresponding top-degree Hermite coefficient is the same integer. Orthogonality contributes $c_\alpha^2\alpha!\ge1$ to the squared norm. No height bound on the other coefficients, and no computation of the characteristic polynomial, is needed.

The Gaussian case of [Carbery–Wright, Theorem 8](https://webhomes.maths.ed.ac.uk/~carbery/analysis/papers/cw-dim_final.pdf), applied with its moment parameter $q=2\kappa$, states

$$
\Pr(|P(g)|\le t)
\le C\kappa\left(\frac{t}{\|P\|_2}\right)^{1/\kappa}
\tag{6}
$$

for every real polynomial of degree at most $\kappa$. The primary author PDF was inspected at Theorem 8, page 13 of that version; its general log-concave statement includes the standard Gaussian law. Applying (5) gives

$$
\Pr(|\Delta(g)|\le t)\le C\kappa t^{1/\kappa}.
\tag{7}
$$

Take $t_L=\exp[-4LD^2]$. Since $\kappa\le D^2$ and $D^2=2^{L-2}$,

$$
\Pr(|\Delta|\le t_L)
\le CD^2e^{-4L}\le Ce^{-cL}.
\tag{8}
$$

## Quantitative separation of distinct levels

The elementary Gaussian norm event $\|g\|_2\le2\sqrt M$ has failure at most $e^{-cM}$. On it,

$$
\|\widetilde H\|
\le\sum_I|g_I|
\le\sqrt M\,\|g\|_2
\le2M.
\tag{9}
$$

On the event $\Delta\ne0$, let $\epsilon_1,\ldots,\epsilon_s$ be the distinct eigenvalues of $\widetilde H$. If their minimum separation is $h$, then

$$
|\Delta|
=\prod_{j<k}|\epsilon_j-\epsilon_k|^2
\le h^2(4M)^{\kappa-2}.
\tag{10}
$$

On $|\Delta|>t_L$ and (9), this yields

$$
h>t_L^{1/2}(4M)^{-(\kappa-2)/2}
\ge\exp[-C_0LD^2]
\tag{11}
$$

for an absolute $C_0$ and all sufficiently large $L$. The polynomial physical normalization $\sqrt{L/M}$ can be absorbed by increasing the constant. Therefore, with failure at most $Ce^{-cL}$, distinct physical eigenvalues of $K$ have separation at least

$$
\operatorname{gap}_{\rm distinct}(K)
\ge\exp[-C_3LD^2].
\tag{12}
$$

This is separation between distinct levels; symmetry-protected multiplicities, if present, are retained. Choose the constant $C$ in $\delta_L=\exp[-CL2^L]$ large enough that $2\delta_L$ is smaller than (12). Every such interval then contains at most one distinct eigenvalue and has spectral rank at most two.

## From rank to the channel

For every unit target vector $v$, the established [cubic coefficient bound](cubic-coefficient-norm.md) gives, deterministically,

$$
\|\Sigma_3(|v\rangle\langle v|)\|\le C L^{-2}.
$$

The exact channel-square decomposition and even-degree coefficient estimate in [conditional-observability.md](conditional-observability.md) give

$$
\|\Sigma_3^2(|v\rangle\langle v|)\|\le C L^{-3}.
$$

Both estimates are uniform in $v$ and require no independence from the bath. A rank-at-most-two spectral projection is a sum of at most two orthogonal rank-one projections, so positivity and the triangle inequality give (1)–(2) on the single event established above. The event controls all centers simultaneously; no center net or eigenvector union bound is used.

## A finite but extremely long observability time

There is also a direct finite-time consequence for the independent normalized complex cubic map $C_L$. Define

$$
V_T=\frac1T\int_0^T e^{itK}C_L^\dagger C_Le^{-itK}\,dt.
$$

For a sufficiently large fixed constant $C_T$, let $T_L=\exp[C_TL2^L]$. Then

$$
\boxed{\qquad
\Pr\!\left[\|V_{T_L}-I\|>C/L\right]\le Ce^{-cL}.
\qquad}
\tag{13}
$$

This statement does not require a simple bath spectrum. Conditional on a bath in the event above, every energy eigenspace has complex dimension at most two. The fixed-vector intensity estimate (8) in [conditional-observability.md](conditional-observability.md), applied to a fixed-radius net in each such eigenspace, gives

$$
\max_E\|P_E(C_L^\dagger C_L-I)P_E\|\le C/L
$$

with conditional failure $Ce^{-cL}$. Each net has bounded size and there are at most $D$ eigenspaces, so choosing the Gaussian tail parameter as a sufficiently large multiple of $L$ absorbs the union. Thus the infinite-time pinching is within $C/L$ of $I$, including every degenerate block.

In an orthonormal bath eigenbasis, the same event gives $(C_L^\dagger C_L)_{ii}\le2$. Positivity then bounds every matrix entry of $C_L^\dagger C_L$ in modulus by $2$. A matrix element between distinct energies receives time-average multiplier of modulus at most $2/(T\operatorname{gap}_{\rm distinct}(K))$. The Frobenius bound therefore gives

$$
\left\|V_T-\sum_EP_EC_L^\dagger C_LP_E\right\|
\le\frac{4D}{T\operatorname{gap}_{\rm distinct}(K)}.
$$

The gap bound (12) and sufficiently large $C_T$ make this at most $1/L$, proving (13). The argument does not insert the enormous $T_L$ into the logarithmic-loss bound of the earlier observability criterion; it uses the explicitly isolated eigenspaces directly.

This is only an extremely long-time conditional-bath observability theorem. It does not imply component mass balance for exact eigenvectors of the coupled Hamiltonian.

## Scope of the improvement

This is an actual shrinking-resolution channel estimate for the iid quartic model, including the $L=8k$ bath subsequence. It is stronger in quantifiers than an annealed spectral average, but extremely weak in resolution. Its logarithmic inverse width is of order $L2^L$, rather than $\log L$ or a power of $L$. It does not prove a Hölder modulus at polynomial widths, a useful localized residual-frame estimate, or the requested exact-eigenstate mass balance.

The argument does not resolve symmetry classes or prove simple bath spectrum. The multiplicity-two algebraic witness is enough. It also does not use interacting dynamics: the severe resolution loss comes from applying a degree-$O(D^2)$ polynomial small-ball inequality to the squarefree discriminant. Any physically useful improvement must control a much smaller effective set of spectral data or the correlated positive channel directly.
