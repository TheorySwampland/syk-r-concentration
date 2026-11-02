# Cubic coupling in an independent bath basis

Status: a uniform, interaction-dependent concentration statement is proved below. Every vector of an independent bath eigenbasis has asymptotically the same total cubic coupling strength, simultaneously over exponentially many basis vectors. This is a positive partial result for the cavity route, but it does not control coherent combinations of those vectors or energy-resolved coupling. The derivation has not received independent review.

The cubic-specific [square identity](cubic-coefficient-norm.md) improves the coefficient-to-operator bound below to $O(\sqrt L)$ at degree three and gives restricted isometry on $cL$ basis coordinates. The later [exact variance refinement](conditional-observability.md) upgrades the independent-basis relative strength error to $O(L^{-1})$. The general-degree bounds and derivations in this record remain valid.

## Deterministic odd-degree coefficient estimate

Let $L$ be an even number of bath Majoranas and let $\Gamma_S$ be Hermitian Clifford monomials with unit square. For every fixed integer $q\ge1$, including odd $q$, there is a constant $C_q$ such that

$$
\left\|\sum_{|S|=q}c_S\Gamma_S\right\|_{\mathrm{op}}
\le C_q L^{q/4}\left(\sum_S|c_S|^2\right)^{1/2}.
\tag{1}
$$

The constant is independent of $L$, and complex coefficients are allowed. By duality this also gives

$$
\sum_{|S|=q}|\langle v,\Gamma_Su\rangle|^2
\le C_q^2L^{q/2}\|v\|^2\|u\|^2.
\tag{2}
$$

The even-$q$ version is Proposition `pro:maincliffpro` in the supplied [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), with proof at lines 2307–2460. The extension to odd $q$ uses the same argument, detailed here so that an unstated odd-degree theorem is not being assumed.

Write the bath Fock space as the direct sum of particle-number sectors. For a fixed-particle-number vector $\psi$, the fermionic reduced-density-matrix input used in that source is

$$
\|R_{a,\psi}\|_{\mathrm{HS}}\le C_a L^{a/2}\|\psi\|^2,
\qquad (R_{a,\psi})_{I,J}=\langle a_I\psi,a_J\psi\rangle.
$$

For a normally ordered operator $Q_{a,b}(T)=\sum_{I,J}T_{I,J}a_I^*a_J$, factor its transition matrix as $X_{a,v}^*X_{b,u}$. Hilbert–Schmidt Cauchy–Schwarz then gives

$$
|\langle v,Q_{a,b}(T)u\rangle|
\le C_{a,b}L^{(a+b)/4}\|T\|_{\mathrm{HS}}\|v\|\|u\|.
\tag{3}
$$

Expanding each Majorana into a creator and annihilator increases the coefficient Euclidean norm only by a constant depending on $q$. In a term with $\ell$ normal-ordering contractions, $a+b=q-2\ell$, while the coefficient Hilbert–Schmidt norm increases by at most $C_qL^{\ell/2}$. Indeed one contraction is a sum of $L/2$ diagonal tensor entries and costs at most $\sqrt{L/2}$ by Cauchy–Schwarz. Thus its contribution in (3) is bounded by

$$
C_qL^{(q-2\ell)/4}L^{\ell/2}\|c\|_2\|v\|\|u\|
=C_qL^{q/4}\|c\|_2\|v\|\|u\|.
$$

Only finitely many ordering patterns occur for fixed $q$, and $0\le\ell\le\lfloor q/2\rfloor$. For arbitrary vectors, each normal-ordered term shifts particle number by one of $q+1$ possible values, and $\sum_m\|v_{m+a-b}\|\|u_m\|\le\|v\|\|u\|$. Summing proves (1), with no evenness requirement. Restricting domain and range to opposite parity sectors for odd $q$ preserves the bound.

## A complex Gaussian cubic map

Put $r=\binom L3$. Let $g_S,h_S$ be independent standard real Gaussians and define the normalized map from one bath parity sector to the other by

$$
C=\frac1{\sqrt{2r}}\sum_{|S|=3}(g_S+i h_S)\Gamma_S.
\tag{4}
$$

In particular, $\mathbb E C^*C=I$. Let $u$ be a fixed unit vector in its domain. Regard $Cu$ as a real-linear image of the standard Gaussian vector $\xi=(g,h)\in\mathbb R^{2r}$. Then

$$
\|Cu\|^2=\xi^TK_u\xi,
\qquad K_u\ge0,\qquad \operatorname{Tr}K_u=1.
$$

For any real coefficient vector $\xi$, (1) gives

$$
\|Cu\|^2\le\frac{C_3^2L^{3/2}}{2r}\|\xi\|_2^2.
$$

Consequently, for a fixed constant $a>0$ independent of $u$ and $L$,

$$
\|K_u\|\le aL^{-3/2},
\qquad \operatorname{Tr}K_u^2\le aL^{-3/2}.
\tag{5}
$$

The elementary Gaussian quadratic-form tail bound therefore yields, for every $x>0$,

$$
\Pr\left[\left|\|Cu\|^2-1\right|
>2\sqrt{aL^{-3/2}x}+2aL^{-3/2}x\right]\le2e^{-x}.
\tag{6}
$$

This estimate is uniform over the choice of the fixed unit vector. It is also valid conditionally when that vector is random but independent of $(g,h)$.

## Simultaneous statement in a bath eigenbasis

Let $\{\phi_j\}_{j=1}^d$ be any orthonormal basis of one bath parity sector, independent of the cubic couplings. Here $d=2^{L/2-1}$. It may be a measurable eigenbasis of a random bath Hamiltonian using other independent coupling families. Conditional on that basis, take $x=bL$ in (6) and union bound over $d$ vectors. Choosing a fixed sufficiently large $b$ proves

$$
\boxed{\max_{j\le d}\left|\|C\phi_j\|^2-1\right|
=O_{\Pr}(L^{-1/4}).}
\tag{7}
$$

The constant can be chosen so that failure probability is at most $e^{-cL}$. This controls every basis vector, rather than a typical one or a subexponential selection.

There is also an entrywise Gram statement:

$$
\boxed{\max_{i,j\le d}
|\langle C\phi_i,C\phi_j\rangle-\delta_{ij}|
=O_{\Pr}(L^{-1/4}).}
\tag{8}
$$

To prove it, apply (6) to the basis vectors and, for each $i\ne j$, the four unit vectors $(\phi_i\pm\phi_j)/\sqrt2$ and $(\phi_i\pm i\phi_j)/\sqrt2$. Complex polarization recovers every Gram entry. There are at most $5d^2$ tests, still $\exp(O(L))$, so increasing $b$ in the same union bound proves (8). No independence between these tests is required.

## Consequence for the one-mode cavity

In the target quartic model, set $L=N-2$ and $M=\binom N4$. The off-diagonal one-mode block can be written, up to harmless phase conventions, as

$$
B=M^{-1/2}\sum_{|S|=3}(g_S+i h_S)\Gamma_S,
\qquad v_N=\frac{2\binom{N-2}{3}}{\binom N4}
=\frac{8(N-4)}{N(N-1)}.
$$

It is independent of the two diagonal bath blocks. Since $B/\sqrt{v_N}$ has law (4), either diagonal bath block's eigenbasis obeys

$$
\max_j\left|\frac{\|B\phi_j\|^2}{v_N}-1\right|
=O_{\Pr}(N^{-1/4}),
\tag{9}
$$

with $B^*$ substituted when the eigenbasis lies in the opposite domain. The result also holds for both bases simultaneously. Thus every independent bath eigenstate sees the same leading total interblock coupling strength $8/N$.

This use of cubic degree is substantive. For a linear Majorana Gaussian coupling, the best general Gaussian quadratic-form concentration has exponent only of order $L$ at a fixed relative deviation, and the exponential basis count does not yield a vanishing relative error by this argument. Cubic degree supplies an $L^{3/2}$ exponent through (5), leaving enough room for the union over all bath eigenstates.

## What is still missing

Equations (7)–(9) are entrywise statements in an independent basis. They do not imply $C^*C\approx I$ in operator norm. In fact the [cubic coupling calculation](cubic-coupling.md) gives an asymptotic half-zero, half-two empirical law for $C^*C$. The nearly dark subspace consists of coherent combinations of the independent basis vectors, each of which individually has almost unit coupling norm.

The bath component of an exact eigenvector of the coupled Hamiltonian depends on $B$ and is such a coherent combination. Applying (6) to that component would violate independence. Moreover, (9) integrates over all target bath energies; it says nothing about how the coupling strength is distributed inside an energy window of width $N^{-1/2}$. The [cavity identity](cavity-route.md) shows that this is precisely the resolution where the missing mass-balance estimate must operate. The theorem here removes weak total coupling of individual bath eigenvectors as an explanation, while leaving coherent resonant mixing unresolved.
