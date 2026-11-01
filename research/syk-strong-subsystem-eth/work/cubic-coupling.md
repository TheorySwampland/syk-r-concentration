# Cubic coupling and its covariance channel

Status: the square identity, bounded operator norm, covariance formula, and limiting singular-value measure below have complete derivations within this exploration. They do not establish eigenstate thermalization. Independent review has not been performed.

## Setup

Let $L\ge6$ be even, let $\eta_1,\ldots,\eta_L$ be Majoranas, and put $d=2^{L/2}$ and $M=\binom L3$. For a triple $T=\{a<b<c\}$, write $\Gamma_T=i\eta_a\eta_b\eta_c$, so $\Gamma_T$ is a Hermitian involution. Define

$$
Q=\frac1{\sqrt M}\sum_{|T|=3}g_T\Gamma_T,
\qquad
a=\frac1M\sum_Tg_T^2,
\qquad
\tau=d^{-1}\operatorname{Tr},
$$

with independent real standard Gaussians $g_T$. The normalized Schatten norms are denoted $\|X\|_{p,\tau}$. All operator norms below are unnormalized spectral norms.

The local-mode cavity coupling uses two independent copies $Q_1,Q_2$ through $B=Q_1+iQ_2$ or its complex conjugate. The two signs have identical distributions. Each $Q_j$, and hence $B$, reverses bath fermion parity.

## Square identity

For cubic supports $T,U$,

$$
\Gamma_T\Gamma_U=(-1)^{9-|T\cap U|}\Gamma_U\Gamma_T.
$$

Disjoint triples and triples sharing two indices anticommute. Distinct triples sharing one index commute. Therefore

$$
\boxed{\quad
Q^2=aI+R_4,
\qquad
R_4=\frac2M\sum_{\substack{T<U\\|T\cap U|=1}}g_Tg_U\Gamma_T\Gamma_U.
\quad}
$$

The remainder has only Clifford degree $4$. In particular, this is a correlated quartic Hamiltonian, rather than a quartic Hamiltonian with independent Gaussian coefficients.

For a fixed triple $T$, there are $3\binom{L-3}{2}$ triples intersecting it in exactly one index. Define

$$
p_L=\Pr_{T,U}\bigl[|T\cap U|\text{ is odd}\bigr]
=\frac{3\binom{L-3}{2}+1}{M}
=\frac9L+O(L^{-2}).
$$

Orthogonality of the Gaussian products gives

$$
\mathbb E\|R_4\|_{2,\tau}^2
=\frac{6\binom{L-3}{2}}M,
\qquad
\mathbb E(a-1)^2=\frac2M,
$$

and hence

$$
\boxed{\quad
\mathbb E\|Q^2-I\|_{2,\tau}^2=2p_L.
\quad}
$$

For independent copies,

$$
\mathbb E\|\{Q_1,Q_2\}\|_{2,\tau}^2=4p_L.
$$

Thus normalized cubic operators become involutions and mutually anticommute in normalized Hilbert–Schmidt norm. These statements alone do not bound extreme singular values.

## Covariance channel

Define the completely positive, trace-preserving, unital map

$$
\Sigma_3(X)=\frac1M\sum_{|T|=3}\Gamma_TX\Gamma_T.
$$

For any Clifford monomial $A_S$ of degree $s$, conjugation gives

$$
\Sigma_3(A_S)=\lambda_s A_S,
\qquad
\lambda_s=
\frac{(-1)^s}{\binom L3}
\sum_{r=0}^3(-1)^r\binom sr\binom{L-s}{3-r}.
$$

Equivalently, putting $x=L-2s$,

$$
\boxed{\quad
\lambda_s=(-1)^s
\frac{x^3-(3L-2)x}{L(L-1)(L-2)}.
\quad}
$$

This follows by extracting the coefficient of $z^3$ in $(1-z)^s(1+z)^{L-s}$. The values needed below are

$$
\lambda_3=-1+2p_L,
\qquad
\lambda_4=1-\frac{24(L^2-9L+22)}{L(L-1)(L-2)}.
$$

The cubic and quartic subspaces are therefore exact eigenspaces of the channel.

## Uniform operator norm

There is an absolute bound

$$
\boxed{\quad
\mathbb E\|Q\|_{\mathrm{op}}^2\le7+6\sqrt2
\qquad (L\ge6\text{ even}).
\quad}
$$

The argument uses the square identity and the exact channel, rather than treating $Q$ as an arbitrary matrix Gaussian series.

Let $Q'$ be an independent copy and set $x_L=\mathbb E\|Q^2-I\|_{\mathrm{op}}$. Since $\mathbb E(Q')^2=I$, convexity and a Gaussian rotation yield

$$
x_L\le\mathbb E\|Q^2-(Q')^2\|_{\mathrm{op}}
=\mathbb E\|\{Q,Q'\}\|_{\mathrm{op}}.
$$

For the equality, replace $(Q,Q')$ by the independent pair $((Q+Q')/\sqrt2,(Q-Q')/\sqrt2)$. Conditional on $Q$, the anticommutator is a Hermitian Gaussian series with variance matrix

$$
\begin{aligned}
V(Q)
&=\frac1M\sum_T\{Q,\Gamma_T\}^2\\
&=Q^2+\Sigma_3(Q^2)+Q\Sigma_3(Q)+\Sigma_3(Q)Q\\
&=(1+2\lambda_3+\lambda_4)Q^2+(1-\lambda_4)aI.
\end{aligned}
$$

Writing $D_L=L(L-1)(L-2)$, the two coefficients are

$$
\beta_L=1+2\lambda_3+\lambda_4
=\frac{12(L^2-3L-6)}{D_L},
\qquad
\delta_L=1-\lambda_4
=\frac{24(L^2-9L+22)}{D_L}.
$$

For $L\ge6$, both are nonnegative and satisfy $\beta_L\le12/L$ and $\delta_L\le24/L$.

The standard Gaussian matrix-series expectation inequality gives

$$
\mathbb E_{Q'}\|\{Q,Q'\}\|_{\mathrm{op}}
\le\sqrt{2\log(2d)}\,\|V(Q)\|_{\mathrm{op}}^{1/2}.
$$

This inequality is [Tropp, *An Introduction to Matrix Concentration Inequalities*, Theorem 4.1.1](https://tropp.caltech.edu/books/Tro14-Introduction-Matrix-FnTML-rev.pdf), specialized to a square Hermitian Gaussian series.

Jensen's inequality, $\mathbb Ea=1$, and $\mathbb E\|Q\|_{\mathrm{op}}^2\le1+x_L$ imply

$$
x_L^2
\le\frac{2\log(2d)}L\bigl(12x_L+36\bigr)
\le12x_L+36,
$$

because $2\log(2d)/L=(1+2/L)\log2<1$ for $L\ge6$. Solving this quadratic inequality gives $x_L\le6+6\sqrt2$, proving the displayed bound.

There is also concentration around a bounded mean. For any fixed pair of indices $A$, the $L-2$ monomials $\Gamma_{A\cup\{j\}}$ mutually anticommute. For every unit vector $\psi$, the standard anticommuting-involution inequality gives

$$
\sum_{j\notin A}\langle\psi,\Gamma_{A\cup\{j\}}\psi\rangle^2\le1.
$$

Summing over all pairs, with each triple counted three times, gives

$$
\sum_T\langle\psi,\Gamma_T\psi\rangle^2
\le\frac13\binom L2=\frac M{L-2}.
$$

The variational formula for the operator norm now shows that $g\mapsto\|Q(g)\|_{\mathrm{op}}$ is $(L-2)^{-1/2}$-Lipschitz. Gaussian concentration therefore yields, with $c_0=\sqrt{7+6\sqrt2}$,

$$
\Pr\bigl[\|Q\|_{\mathrm{op}}>c_0+t\bigr]
\le\exp\left(-\frac{(L-2)t^2}{2}\right),
\qquad t>0.
$$

In particular $\|Q\|_{\mathrm{op}}=O_p(1)$ with an exponential upper tail beyond a fixed constant. The triangle inequality gives the same conclusion for $B$, for example

$$
\Pr\bigl[\|B\|_{\mathrm{op}}>2c_0+t\bigr]
\le2\exp\left(-\frac{(L-2)t^2}{8}\right).
$$

These estimates do not provide a lower bound on the smallest singular value of $Q$.

## Singular-value measure of the complex coupling

The empirical squared-singular-value measure of $B=Q_1+iQ_2$ converges in probability to

$$
\boxed{\quad
\frac12\delta_0+\frac12\delta_4.
\quad}
$$

The same limit holds for either square block mapping one bath parity sector to the other. Thus the complex cubic coupling is far from a uniformly invertible or iid Ginibre-type coupling.

A proof does not need the operator-norm theorem. Define

$$
C=BB^\dagger,
\qquad D=B^\dagger B,
\qquad E=C+D-4I=2(Q_1^2+Q_2^2-2I).
$$

Wick contraction and the identities above give

$$
\mathbb E\|B^2\|_{2,\tau}^2=8p_L,
\qquad
\mathbb E\|E\|_{2,\tau}^2=16p_L,
\qquad
\mathbb E\tau(C^2)=\mathbb E\tau(D^2)=8.
$$

For the first identity, write $B^2=Q_1^2-Q_2^2+i\{Q_1,Q_2\}$. The two terms contribute $4p_L$ each to the squared Hilbert–Schmidt norm. For the third identity, expand $C^2$: the contributions $2\mathbb E\tau Q^4+2=4+4p_L$ from $(Q_1^2+Q_2^2)^2$ and $4-4p_L$ from the commutator square sum to $8$; the mixed terms have zero Gaussian expectation.

The exact algebraic identity

$$
C^2-4C=BEB^\dagger-B^2(B^\dagger)^2
$$

and Schatten Hölder imply

$$
\|C^2-4C\|_{1,\tau}
\le\|D\|_{2,\tau}\|E\|_{2,\tau}+\|B^2\|_{2,\tau}^2.
$$

Consequently,

$$
\mathbb E\|C^2-4C\|_{1,\tau}
\le8\sqrt{2p_L}+8p_L\longrightarrow0.
$$

Also $\tau C=a_1+a_2\to2$ in probability. Because $C\ge0$, the vanishing mean of $|C(C-4)|$ forces its empirical spectral mass to concentrate at $0$ and $4$, while the limiting first moment fixes both weights to $1/2$. The same polynomial bound controls the first-moment tail, so no spectral mass can evade this argument by escaping to infinity.

For a bath parity sector, the normalized Schatten $1$ and squared Schatten $2$ quantities are at most twice their full-space values. Moreover $C$ has only degrees $0,2,4,6$, so for $L>6$ its normalized trace in either sector equals $\tau C$. The preceding argument therefore applies to each block separately.

For every fixed $\varepsilon>0$, the smallest singular value of either parity-changing block tends to zero in probability. Indeed, asymptotically half its squared singular values lie near zero. This does not assert an exact kernel at finite $L$ or determine the rate of the smallest singular value.

## Failure of one-step flatness

For any matrix $R$ independent of the coupling,

$$
\mathbb E_B[BRB^\dagger]=2\Sigma_3(R),
\qquad
\mathbb E_B[BRB]=0.
$$

The factor $2$ disappears if the coupling is normalized as $B/\sqrt2$. The first covariance map is not the scalar trace map.

Two exact obstructions are relevant.

* For a positive rank-one input, $\Sigma_3(R)$ has rank at most $M=\binom L3$. Once the target parity-sector dimension $2^{L/2-1}$ exceeds $M$, no positive constant $c$ can make $\Sigma_3(R)\ge c\,\tau_{\mathrm{source}}(R)I$ hold for every positive input. A bounded number of channel iterations has the analogous rank bound $M^k$.
* For every fixed degree $s$, $\lambda_s=(-1)^s(1-6s/L+O_s(L^{-2}))$. In particular, the channel nearly preserves low even Clifford degrees. Explicitly,

$$
\lambda_2=1-\frac{12(L-3)}{L(L-1)},
\qquad
\lambda_4=1-\frac{24}{L}+O(L^{-2}).
$$

The parity operator itself has eigenvalue $-1$, because cubic conjugation exchanges sectors. After two steps, low even degrees still have eigenvalues close to one, with $\lambda_2^2=1-24/L+O(L^{-2})$. Thus neither a size-independent mixing gap nor instantaneous scalar covariance is available.

If $H_0$ is the quartic bath Hamiltonian, then $\Sigma_3(H_0)=\lambda_4H_0$ exactly. For a bath resolvent $G_0(z)$ independent of the cubic disorder, its conditional covariance is therefore exactly $2\Sigma_3(G_0(z))$, and replacing this by $2\tau(G_0(z))I$ requires an additional estimate about that resolvent. The covariance formula by itself does not provide such an estimate.

## Consequence for the cavity route

The bounded cubic norm controls the size of the local-mode coupling at its explicit prefactor. The limiting singular-value measure and exact channel show why a uniformly elliptic iid-block argument cannot simply be imported. A successful argument must exploit how the quartic bath eigenvectors meet the nearly singular cubic coupling and how the nonscalar covariance acts on bath resolvents. Neither the singular-value law nor the operator-norm bound supplies the required uniform control over the central-band eigenvectors.
