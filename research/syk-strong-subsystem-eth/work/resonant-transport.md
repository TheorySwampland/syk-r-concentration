# Transport of the cubic dark direction

Status: the independent quartic bath produces quantitatively nonzero transport out of the cubic dark subspace, and its commutator intensity has a positive limit in every fixed central energy interval. These are new positive statements for the actual independent Gaussian model. They do not yet control every coupled eigenstate or an energy window shrinking at the resonant scale. The derivations have not received independent review.

## Setup

Let $L=N-2=8k$, and work in either bath parity sector with normalized trace $\tau_\sigma$. Write

$$
G=\binom L4^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad
Q_x=\binom L3^{-1/2}\sum_{|T|=3}x_T\Gamma_T,
\qquad
Q_y=\binom L3^{-1/2}\sum_{|T|=3}y_T\Gamma_T,
$$

where all three Gaussian families are independent. The normalized quartic bath is $G$; the physical bath in the original cavity decomposition is $H_0=\sqrt{a_0}G$, with $a_0=\binom L4/\binom N4\to1$. All results below transfer to $H_0$ with this explicit factor.

Define

$$
W=\frac i2[Q_x,Q_y],
\qquad P_-=\mathbf1_{(-\infty,-1/2]}(W),
\qquad P_+=\mathbf1_{[1/2,\infty)}(W),
\qquad T=P_+GP_-.
$$

The cubic singular-value calculation identifies these as the two separated dark/bright branches, up to a vanishing middle spectral subspace. The choice of which branch is called dark depends on the sign convention for the complex cubic coupling and has no effect on the statements.

## A macroscopic family of transport channels

**Proved.** There are fixed constants $c_1,c_2>0$ such that, with probability tending to one,

$$
\tau_\sigma(T^\dagger T)\ge\frac{c_1}{L},
\qquad
\tau_\sigma((T^\dagger T)^2)\le\frac{c_2}{L^2}.
$$

Consequently, a fixed fraction at least $c_1^2/(4c_2)$ of all sector singular directions have singular value at least

$$
\frac{\sqrt{c_1/2}}{\sqrt L}.
$$

Thus the actual independent quartic bath transports a macroscopic family of cubic dark directions at the physical cavity scale. This is stronger than an averaged commutator identity: it is a high-probability lower bound on a positive fraction of the singular channels of the realized bath operator.

The complete proof and its supporting lemmas are in [cubic-dark-transport.md](cubic-dark-transport.md). Its main steps are:

* Cubic symmetrization and Gaussian Schatten moments give $\mathbb E\tau|W^2-I|^{2p}=O_p(L^{-p})$ for every fixed positive integer $p$. The middle spectral rank is therefore $o_{\Pr}(L^{-1})$.
* The quartic covariance channel has exact nontrivial spectral gap $16(L-4)/(L(L-1))$ on a bath parity sector. Conditional on the cubic disorder, this gives a lower bound of order $L^{-1}$ for the mean squared dark-to-bright transport. The corresponding Gaussian quadratic form concentrates with lower-tail exponent of order $L^3$.
* The conditional row and column covariance of $T$ is $O(L^{-1})$ in operator norm. This uses the exact variance of $i[G,Q_j]$ and the Sylvester inverse across the separated $W$ branches. Gaussian fourth moments, followed by Gaussian Poincaré and Clifford Bessel orthogonality, give the upper bound on the fourth singular moment with high probability.

The theorem does not assert a smallest-singular-value lower bound. It also does not identify these singular directions with eigenvectors of the full coupled Hamiltonian.

## Central energy intensity

There is a separate energy-resolved result. Let $\rho_G(x)=(2\pi)^{-1/2}e^{-x^2/2}$.

**Proved.** For every bounded Lipschitz real function $f$,

$$
\boxed{\quad
L\,\tau_\sigma\!\left([G,W]^\dagger f(G)[G,W]\right)
\xrightarrow{\Pr}
96\int_{\mathbb R}f(x)\rho_G(x)\,dx.
\quad}
$$

The same conclusion holds for the indicator of any fixed bounded interval $I$:

$$
L\,\tau_\sigma\!\left([G,W]^\dagger\mathbf1_I(G)[G,W]\right)
\xrightarrow{\Pr}96\int_I\rho_G(x)\,dx.
$$

In particular, the transport intensity in the central band $[-1,1]$ is asymptotically positive. It cannot be attributed entirely to bath energies outside that band.

In a bath energy eigenbasis, the quantity on the left is

$$
\frac L{d_\sigma}\sum_{a:E_a\in I}\sum_b
(E_a-E_b)^2\,|W_{ab}|^2.
$$

This is a positive trace-weighted energy-transfer intensity. It is not a lower bound for each individual summand or each central eigenvector.

### Fixed Clifford observable

First fix a Hermitian even Clifford monomial $A_S$ of degree $s$, where $s$ is fixed as $L\to\infty$. Split the quartic bath into independent Gaussian families

$$
G=G_c+G_a,
\qquad
[G_c,A_S]=0,
\qquad
\{G_a,A_S\}=0.
$$

The anticommuting fraction is

$$
p_{s,L}=\binom L4^{-1}
\sum_{r\in\{1,3\}}\binom sr\binom{L-s}{4-r}
=\frac{4s}{L}+O_s(L^{-2}).
$$

Since $[G,A_S]=2G_aA_S$ and $A_S^2=I$, cyclicity gives the exact identity

$$
F_S(G):=\tau_\sigma\!\left([G,A_S]^\dagger f(G)[G,A_S]\right)
=4\tau_\sigma(f(G)G_a^2).
$$

The terms of $G_a$ contain either one or three indices of $S$. For each of the finitely many choices of one such index, the remaining factor is a normalized odd cubic on the complement, with prefactor $O_s(L^{-1/2})$. For each choice of three indices, it is a normalized linear Majorana operator with prefactor $O_s(L^{-3/2})$. The cubic operator-norm estimate from [cubic-coupling.md](cubic-coupling.md), and the exact norm formula for a linear Majorana combination, therefore imply for every fixed positive integer $r$

$$
\mathbb E\|G_a\|_{\mathrm{op}}^{2r}=O_{s,r}(L^{-r}).
$$

Also $\|G_a\|_{2,\tau_\sigma}^2$ is the coefficient chi-square divided by $\binom L4$, with mean $p_{s,L}$. In particular,

$$
\mathbb E\!\left[\|G_a\|_{\mathrm{op}}\|G_a\|_{2,\tau_\sigma}^2\right]
=O_s(L^{-3/2}).
$$

For Hermitian matrices, scalar Lipschitz continuity implies the Schatten-two inequality

$$
\|f(X)-f(Y)\|_{2,\tau_\sigma}
\le\operatorname{Lip}(f)\|X-Y\|_{2,\tau_\sigma}.
$$

One direct proof expands both sides in the two eigenbases and uses $|f(x)-f(y)|\le\operatorname{Lip}(f)|x-y|$ term by term. Hence

$$
\begin{aligned}
\left|\tau_\sigma\!\left((f(G)-f(G_c))G_a^2\right)\right|
&\le\operatorname{Lip}(f)\|G_a\|_{2,\tau_\sigma}\|G_a^2\|_{2,\tau_\sigma}\\
&\le\operatorname{Lip}(f)\|G_a\|_{\mathrm{op}}\|G_a\|_{2,\tau_\sigma}^2.
\end{aligned}
$$

The replacement error is therefore $O_s(L^{-3/2})$ in disorder $L^1$, which is $o(p_{s,L})$.

Conditional on $G_c$, the remaining expression is a real Gaussian quadratic form in the coefficients of $G_a$. Its conditional mean is exactly

$$
\mathbb E_{G_a}\tau_\sigma(f(G_c)G_a^2)
=p_{s,L}\tau_\sigma f(G_c),
$$

and its conditional variance is at most

$$
\frac{2p_{s,L}}{\binom L4}\|f\|_\infty^2=O_s(L^{-5}).
$$

Indeed, its coefficient matrix has operator norm at most $\|f\|_\infty/\binom L4$, since its absolute quadratic form is bounded by $\|f\|_\infty\tau_\sigma G_a^2$.

The supplied parity-sector global Gaussian law, together with the Schatten-two perturbation $G-G_c=G_a\to0$, gives

$$
\tau_\sigma f(G_c)\xrightarrow{L^1}\int f\rho_G.
$$

Combining these estimates proves

$$
\frac{F_S(G)}{4p_{s,L}}
\xrightarrow{L^1}\int f\rho_G.
\tag{1}
$$

This argument uses the independent quartic coefficients directly. It does not require an assumed microscopic spectral law.

### Average over the cubic observable

The Clifford decomposition of $W$ has degrees six and two only. Let

$$
b_{6,L}=\frac{\binom{L-3}{3}}{\binom L3}\longrightarrow1,
\qquad
b_{2,L}=\frac{3(L-3)}{\binom L3}=O(L^{-2}).
$$

As established in the cavity calculation,

$$
\mathbb E\|P_sW\|_{2,\tau_\sigma}^2=b_{s,L},\qquad s\in\{2,6\}.
$$

The covariance of distinct Clifford coefficients of $W$ vanishes, and the variance is constant within each degree. To see this, use signed Majorana rotations to change the sign of one coefficient product but not the other, and permutations to equate diagonal variances. For fixed degrees and sufficiently large $L$, an even number of sign changes suffices, so the argument preserves the chosen parity sector.

It follows, conditional on $G$, that

$$
\mathbb E_Q F(G,W)
=\sum_{s\in\{2,6\}}\frac{b_{s,L}}{\binom Ls}
\sum_{|S|=s}F_S(G),
$$

where $F(G,W)=\tau_\sigma([G,W]^\dagger f(G)[G,W])$. The $L^1$ convergence (1), permutation symmetry, and the triangle inequality apply to the average over all $S$ without requiring independence among those terms. Therefore

$$
L\,\mathbb E_QF(G,W)
\xrightarrow{L^1}
96\int f\rho_G.
\tag{2}
$$

The constant is $4\lim Lp_{6,L}=4\cdot24=96$; the degree-two contribution vanishes.

### Concentration around the conditional mean

The remaining cubic fluctuations are smaller than $L^{-1}$. Gaussian Poincaré in the two cubic coefficient families gives

$$
\mathbb E_G\operatorname{Var}_Q F(G,W)=O_f(L^{-5}).
\tag{3}
$$

Here is a derivation. Let $\mathscr L_G=[G,\cdot]$ and $r=\binom L3$. Differentiating $W$ with respect to a coefficient of $Q_x$ gives

$$
\partial_{x_T}W=\frac{i}{2\sqrt r}[\Gamma_T,Q_y].
$$

Since $f(G)$ commutes with $G$, moving the commutator through the Hilbert–Schmidt inner product shows that the gradient of $F$ is tested against $f(G)\mathscr L_G^2W$. Clifford Bessel orthogonality and $\|[Q,Z]\|_2\le2\|Q\|_{\mathrm{op}}\|Z\|_2$ yield

$$
\sum_T\left(|\partial_{x_T}F|^2+|\partial_{y_T}F|^2\right)
\le\frac{C\|f\|_\infty^2}{r}
\left(\|Q_x\|_{\mathrm{op}}^2+\|Q_y\|_{\mathrm{op}}^2\right)
\|\mathscr L_G^2W\|_{2,\tau}^2.
\tag{4}
$$

One may first apply Bessel on the full bath algebra; restriction to a parity sector changes only the fixed constant. This avoids treating odd monomials as endomorphisms of a single sector.

The exact fixed-degree double-commutator calculation gives

$$
\mathbb E\|\mathscr L_G^2W\|_{2,\tau}^2=O(L^{-2}).
$$

Indeed, after averaging over the independent cubic coefficients, only the degree-two and degree-six diagonal coefficient covariances remain, and each fixed-degree monomial has this bound by [double-commutator.md](double-commutator.md). The random Hilbert-space vector $\mathscr L_G^2W$ is a polynomial of total Gaussian degree at most four. Componentwise Gaussian hypercontractivity and Cauchy–Schwarz consequently imply

$$
\mathbb E\|\mathscr L_G^2W\|_{2,\tau}^4=O(L^{-4}).
$$

The bounded fourth operator-norm moments of $Q_x,Q_y$, followed by Cauchy–Schwarz in (4), give an expected gradient square of order $r^{-1}L^{-2}=O(L^{-5})$. Gaussian Poincaré proves (3).

Equations (2) and (3) prove the stated convergence in probability for bounded Lipschitz $f$.

### Fixed interval

Define the finite positive random measure

$$
\nu_L(I)=L\,\tau_\sigma\!\left([G,W]^\dagger\mathbf1_I(G)[G,W]\right).
$$

The preceding result applies to bounded Lipschitz test functions and to the constant function $1$, so the total mass tends to $96$. For a fixed interval, bounded Lipschitz functions can bracket its indicator with arbitrarily small Gaussian integral discrepancy. Positivity then gives convergence to $96\int_I\rho_G$, because the Gaussian law has no atoms at the endpoints. This extension makes no claim about intervals whose endpoints or width depend on $L$.

## What this resolves

The independent bath cannot leave all cubic dark directions dynamically isolated: a macroscopic set of realized dark-to-bright transport channels has the same $L^{-1/2}$ amplitude scale as the physical cavity coupling. The commutator activity also remains present in every fixed central bath band.

The remaining issue is sharper. These positive trace and singular-fraction statements allow exceptional coherent directions. They do not control the conditional geometry of every eigenvector of the full cavity Hamiltonian, nor do they establish a joint law inside a shrinking bath-energy window of width $L^{-1/2}$. The [coarse joint law](coarse-joint-law.md) and the present first nonzero transport intensity are compatible: coarse spectral observables commute at leading order, while the transport appears at the next order in $L^{-1}$.
