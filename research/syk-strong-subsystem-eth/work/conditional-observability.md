# Conditional cubic observability

Status: complete conditional identities, a sharper independent-basis concentration bound, and a sufficient polynomial-time criterion. The required fine-scale operator-valued spectral estimate is not proved. The argument concerns an independent cubic coupling observed along the bath dynamics; no implication for full-Hamiltonian eigenstate mass balance is asserted. New deductions await independent review.

The full entry was reread, with repository baseline `1261bbe`. The purpose here is to retain the realized bath energy phases in the cubic Gaussian chaos, rather than use a nearest-gap estimate or strengthen the already known short-time near-kernel construction.

## Setup

Let $N$ denote the bath Majorana count, $M=\binom N3$, and let $A$ be any parity-preserving bath Hamiltonian independent of the cubic coefficients. It may include the independent quadratic cavity correction. Put $K=\sqrt N A$ and $U_t=e^{itK}$. On a chosen source parity sector, draw

$$
C=M^{-1/2}\sum_{\alpha:\,|\alpha|=3}z_\alpha\Gamma_\alpha,
\qquad z_\alpha\sim\mathcal N_{\mathbb C}(0,1)
$$

independently, with $\mathbb E|z_\alpha|^2=1$. The Hermitian cubic unitaries $\Gamma_\alpha$ map between the two parity sectors. Define

$$
V_T=\frac1T\int_0^T U_tC^\dagger C U_t^\dagger\,dt,
\qquad
\Psi_T(X)=\frac1T\int_0^T U_t XU_t^\dagger\,dt,
$$

and the cubic conjugation channel

$$
\Sigma(X)=\frac1M\sum_\alpha\Gamma_\alpha X\Gamma_\alpha.
$$

All statements below are conditional on the realized bath $A$. Since $\mathbb E_C C^\dagger C=I$, the conditional mean of $V_T$ is exactly $I$ for every $T$.

One may work on the whole source sector or compress to any spectral projection $\Pi$ of $A$. Write $d=\operatorname{rank}\Pi$, and regard the following coefficients as operators on $\operatorname{Ran}\Pi$:

$$
\mathcal A_{\alpha\beta}(T)
=\frac1M\Pi\Psi_T(\Gamma_\alpha\Gamma_\beta)\Pi.
$$

Then the centered compressed observable is exactly

$$
X_T=\Pi(V_T-I)\Pi
=\sum_{\alpha,\beta}(\bar z_\alpha z_\beta-\delta_{\alpha\beta})
\mathcal A_{\alpha\beta}(T),
\qquad \mathcal A_{\beta\alpha}=\mathcal A_{\alpha\beta}^\dagger.
\tag{1}
$$

## Exact conditional covariance

Complex Gaussian Wick contraction gives, for every deterministic source operator $Y$ supported in $\Pi$,

$$
\boxed{
\mathbb E_C[X_TYX_T]
=\sum_{\alpha,\beta}\mathcal A_{\alpha\beta}(T)
Y\mathcal A_{\beta\alpha}(T).
}
\tag{2}
$$

In particular the matrix variance is

$$
\mathcal W_T=\mathbb E_C X_T^2
=\sum_{\alpha,\beta}\mathcal A_{\alpha\beta}\mathcal A_{\beta\alpha}\geq0.
\tag{3}
$$

Before the time average, the covariance channel is exactly $\Sigma^2$:

$$
\mathbb E_C[(C^\dagger C-I)Y(C^\dagger C-I)]=\Sigma^2(Y).
$$

For $\Pi=I$, this gives the phase-retaining representation

$$
\boxed{
\mathcal W_T=
\frac1{T^2}\int_0^T\!\int_0^T
U_t\Sigma^2(U_{u-t})U_u^\dagger\,dt\,du.
}
\tag{4}
$$

For a compression, insert $\Pi U_{u-t}$ inside the channel and $\Pi$ on both outer sides. The double integral is positive by (3), even though its individual integrands need not be Hermitian.

## A sharper rank-one covariance bound

Two independent uniform triples intersect in $r$ positions with probability

$$
p_r=\frac{\binom3r\binom{N-3}{3-r}}{\binom N3},
\qquad 0\leq r\leq3.
$$

Their product, up to a phase irrelevant to conjugation, is a uniform even Clifford monomial of degree $6-2r$. Consequently the following channel identity is exact:

$$
\boxed{\Sigma_3^2=\sum_{r=0}^3p_r\Sigma_{6-2r}.}
\tag{5}
$$

The supplied fixed-even-degree coefficient estimate in the [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Proposition `pro:maincliffpro`, implies for fixed even $s$ and any unit $v$ that

$$
\|\Sigma_s(|v\rangle\langle v|)\|\leq C_sN^{-s/2}.
$$

Use $p_r=O(N^{-r})$ in (5), treating $s=0$ directly. This proves the deterministic estimate

$$
\boxed{
\Sigma_3^2(|v\rangle\langle v|)\leq C N^{-3}I
\quad\text{for every unit }v.
}
\tag{6}
$$

It is stronger than the $O(N^{-2})$ rank-one estimate for a single cubic channel furnished by [cubic-coefficient-norm.md](cubic-coefficient-norm.md).

For a unit vector $v$ independent of the cubic draw, let

$$
\mathsf K_v=\frac1M
\bigl[\langle\Gamma_\alpha v,\Gamma_\beta v\rangle\bigr]_{\alpha,\beta}.
$$

It is positive with trace one. The sharp cubic coefficient bound gives $\|\mathsf K_v\|\leq C N^{-2}$, while (6) gives

$$
\operatorname{Tr}\mathsf K_v^2
=\langle v,\Sigma_3^2(|v\rangle\langle v|)v\rangle
\leq C N^{-3}.
\tag{7}
$$

The lower bound $\operatorname{Tr}\mathsf K_v^2\geq1/M$ follows from its size and trace. Thus the fixed-direction cubic intensity variance is uniformly of order $N^{-3}$, up to constants.

Since $\|Cv\|^2=z^\dagger\mathsf K_vz$, the elementary exponential-variable quadratic-form bound gives

$$
\Pr_C\!\left[
\left|\|Cv\|^2-1\right|>
C\left(\sqrt{\frac{x}{N^3}}+\frac{x}{N^2}\right)
\right]\leq2e^{-x}.
\tag{8}
$$

For example, diagonalize $\mathsf K_v$ and use the logarithmic moment generating function of $\sum_j\lambda_j(|z_j|^2-1)$; its quadratic term is controlled by $\operatorname{Tr}\mathsf K_v^2$ and its convergence radius by $\|\mathsf K_v\|$.

Taking $x$ a sufficiently large multiple of $N$ and union bounding any orthonormal basis independent of $C$ proves the improved statement

$$
\boxed{
\max_i\left|\|Ce_i\|^2-1\right|\leq C/N
}
\tag{9}
$$

with failure at most $Ce^{-cN}$. In particular, if the source bath spectrum is simple, the infinite-time average satisfies $\|V_\infty-I\|=O_{\Pr}(N^{-1})$. Simplicity is relevant here: an unresolved degenerate eigenspace would retain a matrix block, not just the displayed diagonal entries.

The same fixed-vector tail (8) holds for $\langle v,V_Tv\rangle$ at any fixed $T$, conditionally on the bath. Its coefficient Gram matrix is the time average of $\mathsf K_{U_t^\dagger v}$; positivity and convexity preserve the bounds on its norm, trace, and squared Hilbert–Schmidt norm. This does not permit a union over every coherent direction.

## The weighted energy-transfer statistic

Let $Ke_i=\lambda_i e_i$, and define

$$
w_{ij}=\langle e_i,\Sigma_3^2(|e_j\rangle\langle e_j|)e_i\rangle.
$$

These weights are nonnegative, symmetric, and doubly stochastic on a complete source-sector basis. Equation (6) gives $w_{ij}\leq C N^{-3}$. In that basis,

$$
\boxed{
(\mathcal W_T)_{ii}
=\sum_{j:\,e_j\in\operatorname{Ran}\Pi}
\operatorname{sinc}^2\!\left(\frac{T(\lambda_i-\lambda_j)}2\right)w_{ij},
\qquad e_i\in\operatorname{Ran}\Pi.
}
\tag{10}
$$

The full variance also has coherent off-diagonal entries; the maximum in (10) is not an operator-norm upper bound. Equation (10) nevertheless identifies an unavoidable statistic: cubic-channel-weighted energy transfer at resolution $1/T$, predominantly the six-body channel because $p_0=1-O(N^{-1})$ in (5). An unweighted nearest gap is not the relevant object.

## Three deterministic chaos parameters

Form two block matrices on $\mathbb C^M\otimes\operatorname{Ran}\Pi$:

$$
\mathcal F_T=[\mathcal A_{\alpha\beta}(T)],
\qquad
\mathcal G_T=[\mathcal A_{\beta\alpha}(T)].
$$

The second is the coefficient-index partial transpose of the first. The first is positive. Indeed, with

$$
Sv=M^{-1/2}(\Pi\Gamma_\alpha v)_\alpha,
$$

one has

$$
\mathcal F_T=
\frac1T\int_0^T(I_M\otimes U_t)SS^\dagger
(I_M\otimes U_t^\dagger)\,dt.
\tag{11}
$$

For $\Pi=I$, $S$ is an isometry and $SS^\dagger$ is a projection. Also $\mathcal W_T$ is the coefficient partial trace of $\mathcal F_T^2$. In particular $\mathcal W_T\leq\|\mathcal F_T\|I$ on the full source sector, though this bound alone loses useful scale information.

Degree-two Gaussian decoupling followed by two rectangular matrix Khintchine inequalities gives

$$
\left(\mathbb E_C\|X_T\|^{2q}\right)^{1/(2q)}
\leq Cq(2Md)^{1/(2q)}
\max\{\|\mathcal W_T\|^{1/2},\|\mathcal F_T\|,\|\mathcal G_T\|\}.
\tag{12}
$$

This standard flattening inequality is stated in Appendix B, Theorems B.2–B.4, of [Chiu–Demanet, *Matrix probing and its conditioning*](https://math.mit.edu/icg/papers/matrix-probing-theory.pdf). Complex coefficients are handled by splitting $z$ into its independent real and imaginary parts; this changes only absolute constants. The two square-function flattenings coincide with $\mathcal W_T$ because $\mathcal A_{\beta\alpha}=\mathcal A_{\alpha\beta}^\dagger$; the remaining two are exactly the displayed block matrices.

Since $\log(2Md)=O(N)$, choose $q$ a sufficiently large multiple of $N$. Markov then gives, with conditional failure $Ce^{-cN}$,

$$
\boxed{
\|X_T\|\leq CN
\max\{\|\mathcal W_T\|^{1/2},\|\mathcal F_T\|,\|\mathcal G_T\|\}.
}
\tag{13}
$$

At infinite time with simple spectrum, (7) gives $\|\mathcal W_\infty\|=O(N^{-3})$, and the coefficient Gram bound gives $\|\mathcal F_\infty\|,\|\mathcal G_\infty\|=O(N^{-2})$. Thus even this non-sharp general inequality is consistent with concentration. The direct diagonal argument (9) gives the better rate.

## Reduction to positive spectral-channel mass

For physical-energy windows define

$$
P_{a,\delta}=\Pi\mathbf1_{[a-\delta,a+\delta]}(K),
\qquad
\rho_r(\delta)=\sup_{a\in\mathbb R}\|\Sigma_3^r(P_{a,\delta})\|,
\quad r=1,2.
\tag{14}
$$

Only windows inside the chosen source band contribute. The norm for $r=1$ is on the opposite parity sector; for $r=2$ it is on the source sector. These are positive operator-valued spectral statistics, conditional on the actual bath.

### Positive frame estimate

For any map $S$ and self-adjoint $B$, the norm of
$T^{-1}\int_0^T e^{itB}SS^\dagger e^{-itB}dt$
is at most a universal constant times
$\sup_a\|S^\dagger\mathbf1_{[a-1/T,a+1/T]}(B)S\|$.

Here is a dimension-free proof. Its nonzero spectrum agrees with that of the temporal Gram kernel $T^{-1}S^\dagger e^{i(t-u)B}S$. For $f\in L^2([0,T])$ valued in the input Hilbert space, its quadratic form is

$$
\frac1T\int\langle\widehat f(\lambda),\mathsf M(d\lambda)
\widehat f(\lambda)\rangle,
\qquad \mathsf M(d\lambda)=S^\dagger E_B(d\lambda)S.
$$

Partition the energy line into intervals of length $1/T$. On each interval write $\widehat f(\lambda)$ as its value at a fixed point plus an integral of its derivative. Positivity of $\mathsf M$ and Cauchy–Schwarz bound the integral by a constant times its maximal interval mass multiplied by
$T\|\widehat f\|_{L^2}^2+T^{-1}\|\widehat f'\|_{L^2}^2$.
Plancherel and the time support give $\|\widehat f'\|_{L^2}\leq T\|\widehat f\|_{L^2}$. Dividing by $T$ proves the claim. Conversely, a constant-modulus temporal exponential gives a lower bound by a fixed positive multiple of the maximal window mass.

For the map in (11), this proves

$$
\boxed{\|\mathcal F_T\|\leq C\rho_1(1/T).}
\tag{15}
$$

### Cubic partial transpose

The partial transpose has extra Clifford structure. First take $\Pi=I$ and conjugate coefficient block $\alpha$ by $\Gamma_\alpha$. Then $M\mathcal F_0$ becomes the all-ones matrix tensored with the spin identity, while $M\mathcal G_0$ becomes the sign matrix

$$
(-1)^{9-|\alpha\cap\beta|}.
$$

Let $J_1$ and $J_2$ be the positive incidence Gram matrices with entries $|\alpha\cap\beta|$ and $\binom{|\alpha\cap\beta|}{2}$. Since
$\mathbf1_{r\text{ odd}}=r-2\binom r2+4\binom r3$
for $0\leq r\leq3$, undoing the conjugation gives

$$
\mathcal G_0=-\mathcal F_0+2\mathcal B_1-4\mathcal B_2+\frac8M I,
\tag{16}
$$

where $\mathcal B_s$ is the conjugate of $J_s/M$ and is positive. The identity remains valid after source compression and time averaging. Before compression, row sums give

$$
\|\mathcal B_1\|=9/N,
\qquad
\|\mathcal B_2\|=18/[N(N-1)].
$$

After compression these remain valid upper bounds.

The leading incidence term factors through $N$ copies of the opposite parity space:

$$
(\widetilde S(v_1,\ldots,v_N))_\alpha
=M^{-1/2}\Pi\Gamma_\alpha\sum_{i\in\alpha}v_i,
\qquad \mathcal B_1=\widetilde S\widetilde S^\dagger.
$$

For every positive spectral projection $P$ inside $\Pi$, three-vector Cauchy–Schwarz gives

$$
\|\widetilde S^\dagger(I\otimes P)\widetilde S\|
\leq3\|\Sigma_3(P)\|.
$$

Apply the positive frame estimate to this factorization and use the $O(N^{-2})$ bound on $\mathcal B_2$. Thus the second flattening obeys

$$
\boxed{\|\mathcal G_T\|\leq C\rho_1(1/T)+C N^{-2}.}
\tag{17}
$$

This step uses the actual cubic incidence algebra; positivity of $\mathcal F_T$ alone would not control its partial transpose.

### Variance as an averaged intertwiner

Regard the coefficient row

$$
\mathcal R_0=(M^{-1}\Pi\Gamma_\alpha\Gamma_\beta\Pi)_{\alpha,\beta}
$$

as a map from $M^2$ copies of $\operatorname{Ran}\Pi$ to $\operatorname{Ran}\Pi$. Its time average is

$$
\mathcal R_T=\frac1T\int_0^T U_t\mathcal R_0
(I_{M^2}\otimes U_t^\dagger)\,dt,
\qquad \mathcal W_T=\mathcal R_T\mathcal R_T^\dagger.
$$

Partition the source energy band into bins of width $1/T$. For an input bin $P_j$,

$$
\|\mathcal R_0(I\otimes P_j)\|^2
=\|\Pi\Sigma_3^2(P_j)\Pi\|\leq\rho_2(1/T).
$$

The same bound holds after an output-bin restriction. For bins separated by at least one intervening bin, the inverse Sylvester map has norm at most the reciprocal of their spectral separation. Integrating the evolution therefore bounds the corresponding block of $\mathcal R_T$ by
$C\sqrt{\rho_2(1/T)}/(1+|i-j|)$.
Adjacent blocks are bounded directly. The row and column Schur test, summing this harmonic bound across at most $O(1+T\|K\Pi\|)$ bins, proves

$$
\boxed{
\|\mathcal W_T\|
\leq C\rho_2(1/T)\log^2(2+T\|K\Pi\|).
}
\tag{18}
$$

This argument uses separation between deterministic energy bins, never a smallest individual level spacing.

## A polynomial-time sufficient condition

Combining (13), (15), (17), and (18) gives, with conditional cubic failure at most $Ce^{-cN}$,

$$
\boxed{
\|\Pi(V_T-I)\Pi\|
\leq CN\left[
\log(2+T\|K\Pi\|)\sqrt{\rho_2(1/T)}
+\rho_1(1/T)+N^{-2}
\right].
}
\tag{19}
$$

Consequently concentration to the identity follows if the first two terms on the right, including the factor $N$, tend to zero in bath probability. This is a conditional theorem; it does not assert that the actual bath already satisfies those conditions.

For a concrete target, suppose one could prove, on a fixed variance-normalized central band, the operator-valued Hölder estimates

$$
\rho_1(\delta)\leq C(\delta^\alpha+N^{-2}),
\qquad
\rho_2(\delta)\leq C(\delta^\alpha+N^{-3})
\tag{20}
$$

at the required polynomially small physical resolutions, with some fixed $\alpha>0$. The atom terms match the deterministic rank-one bounds above. Since $\|K\Pi\|=O(\sqrt N)$ in such a band, (19) would imply

$$
\|\Pi(V_T-I)\Pi\|\xrightarrow{\Pr}0
\qquad\text{at }T=N^{2/\alpha+\varepsilon}
$$

for every fixed $\varepsilon>0$. For example, an operator-valued square-root interval bound would suffice at physical times $N^{4+\varepsilon}$. This gives a polynomial observability scale without resolving exponential nearest gaps.

## Remaining gap and scope

The existing [uniform channel contraction](operator-channel-route.md) bounds $\rho_1(\delta)$ below one at an order-one physical width. It does not give its decay as $\delta\downarrow0$. The known positive tracial Liouvillian limit and its anti-concentration control disorder-averaged transition weights, not the operator norms in (20). Summing rank-one bounds over the exponentially many states in a polynomial-width window also does not establish (20).

Thus (20), or a weaker estimate sufficient for (19), is the precise unresolved spectral-channel input. Its two channels have different natural atomic scales, $N^{-2}$ and $N^{-3}$. The quadratic-chaos calculation makes those scales and the coherence cost explicit.

Even a future proof of this independent-bath observability statement would still require an additional argument to control the coupled full-Hamiltonian eigenstate equations. Nothing here identifies a bath-evolved vector with a full-system eigenstate or derives equal cavity block weights from (19).
