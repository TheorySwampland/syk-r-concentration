# Positivity and projected coercivity

Status: the original independent-coupling quartic SYK proposition remains unresolved. This note gives a complete obstruction to closing its stationary hierarchy using only the projected near-isometry already proved, even when one adds purity, positivity, Wick representability, central energy, and almost-sure simplicity. The countermodel remains quartic but has correlated Gaussian couplings supported on a proper subspace; it is not a counterexample to the specified ensemble. The new derivation awaits independent review.

## Main result

There is a sequence of centered Gaussian, parity-preserving **quartic** Hamiltonians $\widehat H_N$, for $N=8k+2$, with $\mathbb E\tau(\widehat H_N^2)=1$, such that:

* The positive-parity spectrum is simple almost surely.
* The vacuum is an exact positive-parity eigenstate at energy zero, so its first-mode discrepancy is $1$ and its covariance operator norm is $1$.
* With $\widehat{\mathscr L}=[\widehat H_N,\cdot]$, the same projected near-isometry as in the [analytic route](analytic-route.md) holds:

$$
\left\|P_2\widehat{\mathscr L}^{2}P_2-\lambda_2I\right\|_{2\to2}
=O_{\Pr}\!\left(\lambda_2N^{-1/2}\right),
\qquad
\lambda_2=\frac{32(N-4)}{N(N-1)}.
\tag{1}
$$

Consequently, a deterministic implication from (1), state positivity, and the exact quartic stationary hierarchy to small eigenstate covariance is false. Any successful use of that hierarchy for independent Gaussian SYK must retain additional information about its full coupling distribution or about the correlated higher-degree extension of the stationary state.

The countermodel eigenstate is itself a pure fermionic Gaussian state. Thus even exact Wick factorization and vanishing connected cumulants above degree two cannot repair that implication by themselves.

## One-mode positivity identity

First isolate the precise positivity limitation. Rotate a covariance-maximizing Majorana plane to the first mode and choose its sign so that $p=\langle Z_1\rangle\geq0$. A pure positive-parity state has the form

$$
\psi=\sqrt a\,|0\rangle\phi_+
+\sqrt b\,|1\rangle\phi_-,
\qquad
a=\frac{1+p}{2},\quad b=\frac{1-p}{2},
$$

where $\phi_\pm$ have the matching bath parities. The Hamiltonian in this decomposition is

$$
H=\begin{pmatrix}A_+&B\\B^\dagger&A_-\end{pmatrix},
\qquad
Z_1=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
$$

For quartic SYK, $A_\pm$ contain the common bath quartic Hamiltonian and opposite-sign bath quadratic terms; $B$ is made from the two cubic coupling operators associated with the first two Majoranas. Put $K=A_+B-BA_-$. Exact multiplication gives

$$
[H,[H,Z_1]]=
\begin{pmatrix}
4BB^\dagger&-2K\\
-2K^\dagger&-4B^\dagger B
\end{pmatrix}.
$$

Every eigenstate therefore satisfies

$$
a\,\|B^\dagger\phi_+\|^2
-b\,\|B\phi_-\|^2
=\sqrt{ab}\,\operatorname{Re}\langle\phi_+,K\phi_-\rangle.
\tag{2}
$$

Positivity supplies the bound

$$
\left|a\,\|B^\dagger\phi_+\|^2
-b\,\|B\phi_-\|^2\right|
\leq\frac{\sqrt{1-p^2}}{2}\,\|K\|_{\mathrm{op}}.
$$

It does not supply a positive state-independent lower bound on $\|B^\dagger\phi_+\|$. At $p=1$, equation (2) permits $B^\dagger\phi_+=0$. The near-isometry of $L_{42}$ controls an averaged coefficient-space norm of the coupling, rather than its action on this particular bath state.

More explicitly, write $B=D-iF$ using Hermitian odd cubic bath operators and set

$$
S=D^2+F^2,\qquad T=i[D,F].
$$

Then $BB^\dagger=S+T$ and $B^\dagger B=S-T$. The leading bath-only degree-six leakage is contained in $T$; the remaining piece of $T$ has degree two. Positivity gives exactly

$$
-S\leq T\leq S,
\qquad
|\langle T\rangle_\phi|
\leq2\|D\phi\|\,\|F\phi\|
\leq\langle S\rangle_\phi.
\tag{3}
$$

The bound permits cancellation of the entire leading positive term. Equality is attained when $D\phi=\pm iF\phi$, equivalently when one of $B\phi$ or $B^\dagger\phi$ vanishes. There is no factor tending to zero in (3). In contrast, terms with exactly one first-mode Majorana carry the Schmidt-coherence factor $\sqrt{1-p^2}$.

Putting the first covariance block in canonical form also sets its cross-covariances with the bath to zero. For $ab>0$ this imposes linear-Majorana transition constraints on $\langle\phi_+,\gamma_j\phi_-\rangle$. It does not bound the cubic transition operators or the bath-only six-body expectation in (3). The construction below realizes the allowed cancellation with an exact central eigenstate while keeping (1).

## Vacuum-annihilating quartic subspace

Write $N=2n$ and

$$
c_j=\frac{\gamma_{2j-1}+i\gamma_{2j}}2,
\qquad c_j|0\rangle=0.
$$

Under the number-preserving $U(n)$ rotations, consider tensors of type $(3,1)$,

$$
T\in\Lambda^3\mathbb C^n\otimes\overline{\mathbb C^n},
$$

with vanishing contraction onto $\Lambda^2\mathbb C^n$. In components this is $\sum_dT_{dab;d}=0$. The associated Hermitian operators are

$$
H_T=\sum_{a<b<c,\ d}T_{abc;d}\,
c_a^\dagger c_b^\dagger c_c^\dagger c_d+\mathrm{h.c.}
\tag{4}
$$

The contraction condition removes the degree-two part produced when normal ordering is translated into Clifford degree. Thus (4) is purely quartic. Both terms annihilate the vacuum. Let $\mathcal A_n$ be this real space of Hermitian quartics. It is $U(n)$-invariant and has dimension

$$
d_A=2\left[n\binom n3-\binom n2\right]
=\frac{n(n-1)(n-3)(n+1)}3.
\tag{5}
$$

The contraction map is surjective: inserting a two-form into $\sum_d e_d\wedge(\cdot)\otimes\bar e_d$ has contraction $(n-2)$ times that two-form. Hence the subtraction in (5) is exact.

Choose an orthonormal real basis $F_\alpha$ of $\mathcal A_n$ in normalized Hilbert–Schmidt inner product and define

$$
H_A=d_A^{-1/2}\sum_{\alpha=1}^{d_A}g_\alpha F_\alpha,
\qquad g_\alpha\sim\mathcal N(0,1)
$$

independently. Then $H_A|0\rangle=0$ exactly and $\mathbb E\tau(H_A^2)=1$.

## Exact mean of the quadratic block

For a unit coefficient bilinear $B_a$, let $R_a=i[B_a,\cdot]$ act on real quartic coefficients, as in the analytic route. Gaussian averaging gives

$$
\mathbb E\|[H_A,B_a]\|_{2,\tau}^2
=d_A^{-1}\operatorname{Tr}_{\mathcal A_n}(R_a^TR_a).
$$

The mean quadratic form is $U(n)$-invariant. The real bilinear space splits into the center of $\mathfrak u(n)$, its traceless adjoint part, and the real pairing part. These are inequivalent irreducible real $U(n)$ representations, so the mean acts as a scalar on each. The scalars are:

| Bilinear component | Dimension | Eigenvalue of $\mathbb E(P_2\mathscr L_A^2P_2)$ |
| --- | --- | --- |
| Center $n^{-1/2}\sum_j Z_j$ | $1$ | $\lambda_0=16/n$ |
| Traceless number-preserving part | $n^2-1$ | $\lambda_{\mathrm{su}}=(16n-24-16/n)/(n^2-1)$ |
| Pair creation and annihilation part | $n(n-1)$ | $\lambda_{\mathrm{pair}}=(16n-40)/(n(n-1))$ |

In particular all three are $(32/N)(1+O(N^{-1}))$, uniformly over bilinears.

### Weight calculation

The centered generator $n^{-1/2}\sum Z_j$ acts with magnitude $4/\sqrt n$ on type $(3,1)$ and its conjugate, proving $\lambda_0$.

For the traceless part, take a diagonal generator with real weights $t_j$ satisfying $\sum t_j=0$ and $\sum t_j^2=1$. The weights on $\Lambda^3\mathbb C^n\otimes\overline{\mathbb C^n}$ are $t_a+t_b+t_c-t_d$. Their squared sum is

$$
n\binom{n-2}{2}+\binom n3.
$$

The contracted $\Lambda^2\mathbb C^n$ subspace has squared-weight sum $n-2$. The infinitesimal Clifford action contributes a factor $4$, and passing to the real Hermitian space contributes a factor $2$. Therefore

$$
\operatorname{Tr}_{\mathcal A_n}(R_a^TR_a)
=8\left[n\binom{n-2}{2}+\binom n3-(n-2)\right].
$$

Division by (5) gives $\lambda_{\mathrm{su}}$ in the table. This derives the normalization directly, without importing a Lie-algebra Casimir convention.

Finally, on quartic coefficient space the sum over an orthonormal bilinear basis obeys

$$
\sum_aR_a^TR_a=16(N-4)I.
\tag{6}
$$

For a coordinate quartic, exactly $4(N-4)$ coordinate rotations act nontrivially, each with squared coefficient $4$; the sum is rotation invariant. Taking the trace on $\mathcal A_n$ in (6), subtracting the center and traceless contributions, and dividing by the pairing dimension gives the remaining eigenvalue in the table.

Equivalently,

$$
\frac{\lambda_{\mathrm{su}}}{\lambda_0}
=1-\frac{3n}{2(n^2-1)},
\qquad
\frac{\lambda_{\mathrm{pair}}}{\lambda_0}
=1-\frac3{2(n-1)}.
$$

The anisotropy is relative order $N^{-1}$, smaller than the relative $N^{-1/2}$ fluctuation scale of the available near-isometry theorem.

## Uniform concentration

For every unit bilinear coefficient vector, the quadratic form in $g$ has matrix

$$
K_a=P_{\mathcal A_n}R_a^TR_aP_{\mathcal A_n}\big|_{\mathcal A_n},
\qquad
\|K_a\|\leq64,
\qquad
\operatorname{Tr}K_a\asymp N^3
$$

uniformly in $a$. The bound $\|R_a\|\leq8$ is the same exterior-power estimate used in the analytic route. Gaussian quadratic-form concentration on a $1/4$-net in the $\binom N2$-dimensional bilinear coefficient sphere gives

$$
\left\|P_2\mathscr L_A^2P_2-
\mathbb E(P_2\mathscr L_A^2P_2)\right\|_{2\to2}
=O_{\Pr}(N^{-3/2}).
$$

Indeed the individual quadratic-form deviation is of order $\sqrt{N^3x}+x$ before division by $d_A\asymp N^4$, and one can take $x\asymp N^2$ to absorb the net. The failure probability can be made exponentially small in $N^2$ by choosing a fixed sufficiently large constant. Combining this with the exact mean yields (1) for $H_A$, because the specified $\lambda_2$ differs from $32/N$ by only $O(N^{-2})$.

## Removing degeneracy while preserving the vacuum

The space $\mathcal A_n$ alone has a particle-number-modulo-four chiral symmetry and can have forced zero modes. This feature is unnecessary for the obstruction.

Let $\mathcal D_n$ consist of diagonal quartics

$$
H_D=\sum_{j<\ell}c_{j\ell}Z_jZ_\ell,
\qquad\sum_{j<\ell}c_{j\ell}=0.
$$

Every such operator annihilates the vacuum. Choose an independent centered Gaussian on this space, normalized so that $\mathbb E\tau(H_D^2)=1$, and put

$$
\widehat H_N=
\frac{H_A+\delta_NH_D}{\sqrt{1+\delta_N^2}},
\qquad\delta_N=N^{-2}.
\tag{7}
$$

The two coefficient subspaces are orthogonal, so (7) has the stated expected spectral variance. Both terms annihilate the vacuum.

For odd $n$, a generic $H_D$ has simple spectrum within positive parity even with the displayed coefficient constraint. To prove this, label the diagonal eigenvectors by signs $z$ with $\prod_jz_j=1$. A possible equality of two energies is identically enforced on the coefficient hyperplane only if the vector $(z_jz_\ell-z'_jz'_\ell)_{j<\ell}$ is proportional to the all-ones vector. If its constant is zero, the pair products imply $z'=\pm z$, and odd $n$ excludes the negative choice in the same parity. If its constant is $\pm2$, one sign configuration would have all pair products $-1$, which is impossible already on a triangle. Thus each possible degeneracy cuts out a proper hyperplane. A generic allowed diagonal Hamiltonian has distinct eigenvalues, including its unique vacuum eigenvalue zero.

The positive-sector discriminant for (7) is consequently a nonzero polynomial on $\mathcal A_n\oplus\mathcal D_n$, as witnessed by setting $H_A=0$ and choosing such an $H_D$. It vanishes with Gaussian probability zero for each $\delta_N>0$.

Finally,

$$
\|L_{42}(H_D)\|_{2\to2}\leq8\|H_D\|_{2,\tau}=O_{\Pr}(1),
\qquad
\|L_{42}(H_A)\|_{2\to2}=O_{\Pr}(N^{-1/2}).
$$

The perturbation of $G_{22}=L_{42}^*L_{42}$ is therefore $O_{\Pr}(\delta_NN^{-1/2}+\delta_N^2)=O_{\Pr}(N^{-5/2})$, much smaller than the allowed $N^{-3/2}$ fluctuation. Equation (1) survives, and the central polarized eigenstate is now nondegenerate almost surely.

## Numerical diagnostic and exact boundary

A direct Clifford-coefficient calculation at $n=5$, $N=10$, obtained a charge-$\pm2$ quartic space of real dimension $100$, a vacuum-action constraint rank of $20$, and hence $d_A=80$. The averaged quadratic block had eigenvalues $3.2$ with multiplicity $1$, $2.2$ with multiplicity $24$, and $2.0$ with multiplicity $20$, agreeing with the exact table. This finite calculation supports the formulas; the weight derivation and concentration argument are the proof.

For the vacuum in (7), every mode is pure, so the fixed-$m$ subsystem discrepancy is exactly $2(1-2^{-m})$. Its degree-six coefficients are Wick products of its covariance. The exact stationary identity $G_{22}r_2+T_{26}r_6=0$ therefore realizes a full, positivity-compatible cancellation of the coercive term even when $G_{22}$ is uniformly close to the specified SYK value.

The countermodel does not have independent coefficients in the full quartic Clifford basis: its support is the chosen $(3,1)+(1,3)$ primitive subspace plus a small diagonal perturbation. That distinction is the essential remaining boundary. The independent-coupling problem may still suppress such stationary cancellations overwhelmingly, but this suppression cannot be inferred from the near-isometry event or from state positivity alone.

Fourth-batch update: [exceptional-state-route.md](exceptional-state-route.md) proves that the full independent quartic law uniformly excludes Gaussian vacua and even optimized vacuum-plus-two-excitation states as $o(1)$-residual quasimodes. This rules out the present countermodel's Gaussian-vacuum mechanism for iid SYK. It does not exclude arbitrary states with a fixed local polarization.
