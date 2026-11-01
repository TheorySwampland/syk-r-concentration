# Exceptional coherent direction

Status: this batch controls larger families of coherent bath vectors and upgrades the cubic dark/bright decomposition to every individual independent bath eigenvector. The proposed uniform positive lower bound throughout all resonant energy windows has since been disproved by [the positive-filter construction](resonant-kernel-obstruction.md). The positive results below remain valid for the actual independent Gaussian quartic/cubic model. Their derivations have not received independent review.

The subsequent [cubic coefficient identity](cubic-coefficient-norm.md) improves the restricted-isometry support size from order $\sqrt L$ to order $L$. This still permits the much larger coherent near-kernel spaces in resonant windows.

## Setup

Let $L=N-2$ and $r_3=\binom L3$. Normalize the complex cubic map between bath parity sectors as

$$
C=\frac1{\sqrt{2r_3}}\sum_{|T|=3}(x_T+i y_T)\Gamma_T,
\qquad \mathbb E C^\dagger C=I.
$$

The physical cavity coupling is $B=\sqrt{v_N}\,C$, up to the choice of adjoint and phase convention, with

$$
v_N=\frac{8(N-4)}{N(N-1)}\sim\frac8N.
$$

The two diagonal cavity blocks depend only on the independent quartic and quadratic Gaussian families. Therefore their eigenbases are independent of $C$.

## Coherent restricted isometry

**Proved.** There exist absolute constants $a,b>0$ such that, for any orthonormal basis $\{\phi_j\}_{j=1}^d$ independent of $C$, with probability at least $1-e^{-bL^{3/2}}$,

$$
\frac12\|u\|^2\le\|Cu\|^2\le\frac32\|u\|^2
$$

holds simultaneously for every vector supported on at most $\lfloor a\sqrt L\rfloor$ basis vectors.

This strengthens the earlier entrywise Gram estimate: it controls every coherent combination in every sufficiently small support, including supports chosen after seeing the cubic disorder. It applies conditionally to either actual diagonal cavity eigenbasis, and hence to both simultaneously after a union bound.

### Derivation

The odd-degree coefficient estimate in [cubic-frame-concentration.md](cubic-frame-concentration.md) gives, for a fixed unit vector $u$ and $0<t\le1$,

$$
\Pr\!\left[\left|\|Cu\|^2-1\right|>t\right]
\le2\exp(-c_0L^{3/2}t^2)
$$

for some fixed $c_0>0$. This bound is uniform over the choice of $u$ and remains valid after conditioning on an independent basis.

For a support $S$ of size $k$, take a $1/8$-net of its complex unit sphere. It has at most $17^{2k}$ elements. If a Hermitian matrix on that support has all net quadratic forms bounded by $3/8$, its operator norm is at most $(1-2/8)^{-1}(3/8)=1/2$. Apply this to the compression of $C^\dagger C-I$.

The number of supports and net points, summed over $k\le k_0$, is at most

$$
\sum_{k\le k_0}\binom dk17^{2k},
\qquad d=2^{L/2-1}.
$$

For $k_0=\lfloor a\sqrt L\rfloor$, its logarithm is at most

$$
\left(\frac{a\log2}{2}+o(1)\right)L^{3/2}.
$$

Choosing $a$ small enough relative to the fixed-vector tail exponent at $t=3/8$ leaves a positive multiple of $L^{3/2}$ in the exponent. This proves the simultaneous statement. No independence among the net tests is required.

### Consequence for a nearly dark vector

The cubic operator-norm estimate gives a fixed $K\ge1$ such that $\|C\|\le K$ with probability $1-e^{-cL}$. On this event and the restricted-isometry event, let $u$ be a unit vector and let $u_S$ be its projection onto any support of size at most $a\sqrt L$. If $t=\|u-u_S\|$, then

$$
\|Cu\|\ge\frac1{\sqrt2}\sqrt{1-t^2}-Kt.
$$

In particular, $\|Cu\|<1/2$ implies

$$
\|u-u_S\|>\frac1{8K}
$$

for every such support. Nearly dark directions therefore retain a fixed amount of Hilbert-space mass outside every approximation using $a\sqrt L$ independent bath eigenvectors. The same conclusion holds for the adjoint coupling in the opposite bath basis.

This does not give an inverse-participation-ratio bound: a vector may have a few large coordinates and still have the required dispersed tail. It also leaves the exponentially large coherent subspaces appearing in a resonant energy window.

## Exact dark-branch balance for an independent eigenvector

Let

$$
Q_x=\sqrt2\,\operatorname{Re}C,
\qquad Q_y=\sqrt2\,\operatorname{Im}C,
\qquad W=\frac i2[Q_x,Q_y],
\qquad U=\operatorname{sgn}W.
$$

Here the real and imaginary parts mean the two Hermitian Gaussian cubic summands in the definition of $C$, rather than entrywise real and imaginary matrices. The complete argument in [cubic-spectral-flattening.md](cubic-spectral-flattening.md) proves growing-moment estimates

$$
\mathbb E\tau|W^2-I|^{2p}\le\left(\frac{C_0p}{L}\right)^p,
\qquad 1\le p\le c_0L.
$$

Consequently, a fixed spectral defect threshold has an exponentially small rank fraction. Conditioning on that subspace and applying the supplied random-spin delocalization argument removes it from every individual independent bath eigenvector simultaneously. Together with cubic frame concentration, this gives

$$
\max_j\left|
\langle\phi_j,\mathbf1_{(0,\infty)}(W)\phi_j\rangle-\frac12
\right|
=O_{\Pr}\!\left(\left(\frac{\log L}{L}\right)^{1/4}\right),
$$

and the same statement for the negative sign branch. The support note also proves that $W$ is almost surely invertible by an explicit discriminant witness.

This holds for the variance-one quartic bath eigenbasis. The same random-spin argument extends to the actual quartic-plus-quadratic diagonal blocks: their law is Spin-invariant, and a generic quadratic Hamiltonian provides a simple-spectrum discriminant witness. This extension is an application of the supplied proof, not a claim that the cited theorem was stated for mixed interaction orders.

Thus the nearly dark subspace is balanced in every individual diagonal bath eigenstate. The remaining problematic vectors must be coherent combinations selected jointly with the cubic coupling.

## High-rank covariance identity

Let $P$ be any projection independent of $C$, including a spectral projection of a diagonal bath block. Put $V=C^\dagger C$ and define the cubic conjugation channel

$$
\Sigma_3(R)=r_3^{-1}\sum_{|T|=3}\Gamma_TR\Gamma_T.
$$

Complex Gaussian Wick contraction gives the exact conditional identity

$$
\boxed{\quad
\mathbb E_C\left[(P(V-I)P)^2\right]
=P\Sigma_3^2(P)P.
\quad}
$$

Indeed, writing the cubic coefficients as independent standard circular complex Gaussians, one Wick pairing gives the product of the two means and the other gives

$$
r_3^{-2}\sum_{S,T}P\Gamma_S\Gamma_TP\Gamma_T\Gamma_SP
=P\Sigma_3^2(P)P.
$$

The identity identifies the operator-valued covariance that would enter a high-rank compression estimate. It does not bound the top eigenvalue or the smallest singular value of the realized compression.

There is a concrete limitation to importing a general Gaussian singular-value theorem. For $X=CP$ with $R=\operatorname{rank}P$,

$$
\mathbb E X^\dagger X=I_{\operatorname{Ran}P},
\qquad \mathbb E XX^\dagger=\Sigma_3(P),
$$

but its entry-covariance parameter satisfies

$$
v(X)^2=\|\operatorname{Cov}(\operatorname{vec}X)\|
\ge\frac R{r_3}.
$$

The covariance has trace $R$ and rank at most $r_3$. The precise correlated-Gaussian comparison theorem and the resulting ineffective error at exponential $R$ are recorded in [gaussian-compression-source.md](gaussian-compression-source.md). That source record also gives an exact CAR diagnostic showing why small row covariance and small fixed-direction variance alone cannot be substituted for the missing correlation parameter. It is a diagnostic for that theorem shortcut, not a counterexample to the independent quartic model.

## Mixed positive operator

The proposed exceptional-direction estimate can be stated quantitatively. Let $A$ be a diagonal bath Hamiltonian, let

$$
P_{E,w}=\mathbf1_{[E-w,E+w]}(A),
\qquad
K_{E,\nu}=(A-E)^2+\nu C^\dagger C,
$$

and suppose $\|C\|\le K$. If one could prove

$$
P_{E,w}C^\dagger CP_{E,w}\ge aP_{E,w}
$$

uniformly for central $E$, then the deterministic bound

$$
\boxed{\quad
K_{E,\nu}\ge
\min\left\{\frac{a\nu}{2},
\frac{w^2}{1+2K^2/a}\right\}I
\quad}
$$

would follow. To prove it, write $\psi=u+v$ with $u=P_{E,w}\psi$. The frame bound gives

$$
\|u\|^2\le\frac2a\|C\psi\|^2+\frac{2K^2}{a}\|v\|^2,
\qquad
\|v\|^2\le w^{-2}\|(A-E)\psi\|^2,
$$

and combine these two inequalities.

Conversely, if $K_{E,\nu}\ge\kappa/L$ and $w^2<\kappa/L$, then on $\operatorname{Ran}P_{E,w}$,

$$
P_{E,w}C^\dagger CP_{E,w}
\ge\frac{\kappa/L-w^2}{\nu}P_{E,w}.
$$

Thus a lower bound of order $L^{-1}$ for this mixed positive operator is, up to fixed constants and window width, the same high-rank resonant compression question. Taking $w\asymp L^{-1/2}$ and $\nu\asymp L^{-1}$ places it at the physical cavity scale.

Neither lower bound has been proved here. Even a positive lower bound would be an intermediate estimate: excluding a nearly dark approximate bath eigenvector does not by itself prove that both components of every full cavity eigenvector have mass tending to $1/2$.

## Remaining gap

The new restriction removes sparse coherent exceptions and gives exact dark-branch balance in every independent bath eigenvector. It does not control all vectors in a central resonant window, whose expected spectral dimension is exponentially larger than $\sqrt L$.

The unresolved estimate must use the joint geometry of the independent quartic bath projection and the cubic Clifford family. Entrywise concentration, exponentially small defect rank, conditional channel averages, and generic correlated-Gaussian comparison do not yet provide this geometry. No proof or counterexample for the target strong subsystem ETH proposition follows from this batch.
