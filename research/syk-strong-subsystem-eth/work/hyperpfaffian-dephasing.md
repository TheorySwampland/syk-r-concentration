# Hyperpfaffian signal and exact energy dephasing

Status: the exact first signal, the Gaussian-chaos selection rule for individual eigenstate diagonals, and the finite-spectrum reconstruction obstruction below have complete derivations, not yet independently reviewed. They do not prove strong subsystem ETH. The selection rule is a new microscopic statement for the full independent quartic ensemble; its consequence is disorder sensitivity, rather than an amplitude bound.

The [entry](../ENTRY.md) and current [report](../output/report.md) were reread for this continuation. The low spectral moment cancellation and mesoscopic signed-resolvent estimate in [spectral-coefficient.md](spectral-coefficient.md) are used without repeating their proof.

## Setup

Let

$$
N=8k+2=4p+2,\qquad p=2k,\qquad
D=2^{N/2-1}=2^{2p},\qquad M=\binom N4.
$$

Work in the positive-parity sector, with normalized trace $\tau=D^{-1}\operatorname{Tr}_+$. Fix the bilinear $A=i\gamma_1\gamma_2$. The same arguments hold for any fixed bilinear, after changing labels. Write $S=\{1,2\}$ and $U=S^c$, so $|U|=4p$.

The already established identity is

$$
\tau(AH^r)=0,\qquad 0\le r<p.
\tag{1}
$$

The selected sector has simple spectrum almost surely. Order its eigenvalues as $E_1<\cdots<E_D$ and define the phase-independent diagonal

$$
a_j(J)=\operatorname{Tr}(A\Pi_j(J)),
$$

where $\Pi_j$ is the rank-one spectral projector. In particular $|a_j|\le1$.

## First allowed coefficient

Let $\mathcal P_4(U)$ be the set of partitions of $U$ into unordered four-element blocks. For $\pi\in\mathcal P_4(U)$, let $\epsilon(\pi)$ be the sign obtained by concatenating its increasingly ordered blocks and comparing with the increasing order on $U$. Interchanging two blocks of size four has positive sign, so $\epsilon(\pi)$ is well defined. Define the hyperpfaffian polynomial

$$
\mathcal H_U(J)=\sum_{\pi\in\mathcal P_4(U)}
\epsilon(\pi)\prod_{I\in\pi}J_I.
$$

There is a deterministic convention-dependent sign $\sigma\in\{1,-1\}$ such that

$$
\boxed{
m_p:=\tau(AH^p)
=\sigma\frac{p!}{M^{p/2}}\mathcal H_U(J).
}
\tag{2}
$$

Indeed a product of $p$ quartic supports can have support $U$ only if they are disjoint and partition $U$. Their Clifford factors commute. Every unordered partition therefore occurs $p!$ times, with the exterior permutation sign. The direct grade-two contribution vanishes by the same real-Clifford argument behind (1), while the parity insertion selects grade $N-2$.

Every monomial in $\mathcal H_U$ is squarefree of degree $p$. Two different partitions give orthogonal Gaussian monomials: a quartic coefficient belonging to only one partition appears to the first power in their product. Since

$$
|\mathcal P_4(U)|=\frac{(4p)!}{(4!)^p p!},
$$

we obtain the exact variance

$$
\boxed{
\mathbb E m_p^2
=\frac{p!(4p)!}{24^p M^p}
=\frac{p!(4p)!}
{[(4p+2)(4p+1)(4p)(4p-1)]^p}.
}
\tag{3}
$$

In particular $m_p$ is a pure Gaussian Wiener-chaos polynomial of order $p$. Stirling's formula gives

$$
\frac{\mathbb E m_p^2}{p!}
=\sqrt{\frac{8\pi p}{e}}\,e^{-4p}(1+O(p^{-1})),
\tag{4}
$$

or equivalently

$$
\mathbb E m_p^2
=\frac{4\pi p}{\sqrt e}\left(\frac p{e^5}\right)^p(1+O(p^{-1})).
$$

Thus the raw moment itself need not be small: it eventually grows. Its small size relative to $p!$ cannot be interpreted as a small normalized spectral coefficient until the actual degree-$p$ polynomial norm is controlled.

Gaussian hypercontractivity yields, for $r\ge2$,

$$
\|m_p\|_{L^r(J)}\le(r-1)^{p/2}\|m_p\|_{L^2(J)}.
\tag{5}
$$

Because the chaos order grows linearly with $N$, this is not a dimension-independent Gaussian tail estimate. High chaos order alone is not concentration.

## A selection rule for each exact eigenstate

**Proved.** For every deterministic eigenvalue index $j$, the Gaussian Wiener-chaos expansion of $a_j(J)$ has no term of degree less than $p$. The same conclusion holds for every square-integrable signed spectral statistic $F_A(f)=\tau(Af(H))$ with deterministic real Borel $f$.

This statement concerns the exact energy diagonal, not only polynomial spectral smoothing.

### Antiunitary sign action

Let $K$ denote complex conjugation in the Jordan–Wigner basis, and put

$$
\mathcal C=(\gamma_1\gamma_3\cdots\gamma_{N-1})K.
$$

Since $n=N/2=4k+1$ is odd,

$$
\mathcal C\gamma_r\mathcal C^{-1}=\gamma_r,
\qquad
\mathcal C H\mathcal C^{-1}=H,
\qquad
\mathcal C P\mathcal C^{-1}=-P,
\qquad
\mathcal C A\mathcal C^{-1}=-A.
$$

For each Majorana label $r$, the antiunitary $T_r=\gamma_r\mathcal C$ preserves positive parity. Let $J^{(r)}$ denote the coupling vector obtained by changing the sign of every $J_I$ with $r\in I$. Direct conjugation gives

$$
H(J^{(r)})=T_rH(J)T_r^{-1},
\qquad
T_rAT_r^{-1}=(-1)^{\mathbf1_{\{r\notin S\}}}A.
$$

The eigenvalues and their ordering are unchanged by this antiunitary equivalence. Since the diagonal expectation is real,

$$
\boxed{
a_j(J^{(r)})=(-1)^{\mathbf1_{\{r\notin S\}}}a_j(J).
}
\tag{6}
$$

The same transformation law holds for $F_A(f)$. This complementary-support sign character is stronger than the even-sign-flip character available from spin rotations alone.

### Consequence for Gaussian chaos

Write a product Hermite polynomial as

$$
\mathrm{He}_\alpha(J)=\prod_{|I|=4}\mathrm{He}_{\alpha_I}(J_I),
\qquad |\alpha|=\sum_I\alpha_I.
$$

Under $J\mapsto J^{(r)}$, its sign is $(-1)^{\sum_{I\ni r}\alpha_I}$. Invariance of the independent Gaussian law and (6) show that a nonzero coefficient $\mathbb E[a_j\mathrm{He}_\alpha]$ requires

$$
\sum_{I\ni r}\alpha_I\equiv\mathbf1_{\{r\notin S\}}\pmod2
\quad\text{for every }r.
\tag{7}
$$

Each of the $N-2$ labels outside $S$ must consequently occur at least once. The total incidence count is $4|\alpha|$, so $4|\alpha|\ge N-2$. This proves the absence of all chaos degrees below $p$.

At degree exactly $p$, equality forces the quartic supports to partition $U$: every outside label occurs once and the two inside labels never occur. Thus the first possible chaos component is supported on the same squarefree partition monomials as (2). Signed permutation covariance within $U$ makes their coefficients proportional to the exterior signs, so the degree-$p$ projection of each $a_j$ is a scalar multiple of $\mathcal H_U$. No value of that scalar has been established here.

### Exact disorder decorrelation

Let $J'$ be independent standard Gaussian disorder and

$$
J_\rho=\rho J+\sqrt{1-\rho^2}J',\qquad0\le\rho\le1.
$$

For $F=a_j$, or for any square-integrable $F_A(f)$ as above, Mehler's identity and the chaos selection rule give

$$
\boxed{
0\le\mathbb E[F(J)F(J_\rho)]
\le\rho^p\mathbb E F(J)^2.
}
\tag{8}
$$

In particular

$$
\mathbb E|F(J_\rho)-F(J)|^2
\ge2(1-\rho^p)\mathbb E F(J)^2.
\tag{9}
$$

At $\rho=e^{-t}$, the normalized covariance is at most $e^{-pt}$. A disorder time of order $N^{-1}$ already changes a fixed fraction of the mean squared diagonal signal. If $F$ belongs to Gaussian Sobolev space, one also has the necessary sensitivity inequality

$$
\mathbb E\|\nabla_JF\|_2^2\ge p\,\mathbb EF^2.
$$

No Sobolev integrability of individual eigenprojector derivatives is assumed in (8)–(9).

The distinction from amplitude control is essential. Bounded functions can have arbitrarily high Hermite rank and still have modulus one; a product of signs of independent Gaussian coordinates is a simple functional example. Also $\max_j|a_j|$ and $a_j^2$ no longer carry the odd complementary-support character, so the argument does not directly apply to the target supremum or its positive moments.

## Exact spectral polynomial reconstruction

For each realized simple spectrum, let

$$
\mu_H=\frac1D\sum_{j=1}^D\delta_{E_j}.
$$

Let $\pi_r$ be its monic orthogonal polynomial of degree $r$, set $h_r=\int\pi_r^2\,d\mu_H$, and put $q_r=\pi_r/\sqrt{h_r}$, for $0\le r<D$. These are the actual random orthogonal polynomials of the empirical spectrum. No Hermite approximation is imposed at degree proportional to $N$.

The exact dephasing has the finite expansion

$$
\mathcal D_H(A)=\sum_{r=0}^{D-1}b_rq_r(H),
\qquad b_r=\tau(Aq_r(H)).
\tag{10}
$$

By (1)–(2),

$$
b_0=\cdots=b_{p-1}=0,
\qquad
\boxed{b_p=\frac{m_p}{\sqrt{h_p}}.}
\tag{11}
$$

The exact positive identities are

$$
\tau(\mathcal D_H(A)^2)=\sum_{r=p}^{D-1}b_r^2,
\qquad
\sum_{r=0}^{D-1}q_r(E_j)^2=D.
\tag{12}
$$

Consequently, with $K_{p-1}(x,x)=\sum_{r<p}q_r(x)^2$,

$$
|a_j|^2
\le\big[D-K_{p-1}(E_j,E_j)\big]
\sum_{r=p}^{D-1}b_r^2.
\tag{13}
$$

Removing the first $p$ modes does not generally reduce the exponential evaluation factor $D$: the mean of $K_{p-1}(E_j,E_j)$ over eigenvalues is only $p$.

### What a denominator estimate would accomplish

Suppose, as an additional unproved hypothesis, that for some fixed $\beta<4-2\log2$,

$$
\Pr[h_p<p!e^{-\beta p}]\longrightarrow0.
\tag{14}
$$

Since $\max_jq_p(E_j)^2\le D$, (3)–(4) would give

$$
\begin{aligned}
\Pr\left[\max_j|b_pq_p(E_j)|>\varepsilon\right]
&\le\Pr[h_p<p!e^{-\beta p}]
+\frac{D\,\mathbb Em_p^2}{\varepsilon^2p!e^{-\beta p}}\\
&\le o(1)+C\varepsilon^{-2}\sqrt p\,
e^{-(4-2\log2-\beta)p}.
\end{aligned}
\tag{15}
$$

Thus a sufficiently strong actual norm bound would make the first nonzero polynomial component uniformly negligible. Such a bound is not supplied by fixed-degree Gaussian moments or by a central mesoscopic local law: $h_p$ depends on spectral behavior at polynomial degree $p\asymp N$, including the large-energy tail. Replacing $h_p$ by $p!$ would be an unsupported step.

Even establishing (14) would leave all coefficients $b_{p+1},\ldots,b_{D-1}$ in (10) uncontrolled. There are exponentially many of them.

## Christoffel obstruction to extracting a worst diagonal

The limitation of finitely many signed moments can be made exact for any simple spectrum, without any asymptotic polynomial approximation.

Fix $L<D-1$ and define the orthogonal projection matrix on the sampled polynomial space by

$$
P_{ij}=\frac1D\sum_{r=0}^Lq_r(E_i)q_r(E_j).
$$

Its rank is $L+1$, so its leverage values $\ell_j=P_{jj}$ satisfy $\sum_j\ell_j=L+1$. Choose a node with $\ell_j\le1/2$ and let

$$
v=\frac{(I-P)e_j}{1-\ell_j}.
\tag{16}
$$

Then

$$
v_j=1,\qquad
\sum_i v_iq_r(E_i)=0\quad(0\le r\le L),
\qquad
\frac1D\sum_i v_i^2=\frac1{D(1-\ell_j)}.
\tag{17}
$$

Moreover $|v_i|\le1$ for all $i$. For $i\ne j$, use

$$
\sum_{i\ne j}|P_{ij}|^2=\ell_j(1-\ell_j)
$$

to get

$$
|v_i|\le\sqrt{\frac{\ell_j}{1-\ell_j}}\le1.
$$

There are at most $2(L+1)$ nodes with $\ell_j>1/2$. Therefore whenever the central band contains more than $2(L+1)$ eigenvalues, a central unit spike of the form (16) exists. With $L=p$ or any polynomially growing $L$, this condition holds with high probability in the target ensemble by the positive central-band spectral mass.

This bounded diagonal vector is also compatible with the spectrum of the actual local involution $A$. It has zero sum because the constant polynomial belongs to the projected space. To give a direct realization, set $x_i=(1+v_i)/2\in[0,1]$, so $\sum_i x_i=D/2$. Any such vector is the diagonal of a rank-$D/2$ orthogonal projection. An elementary induction proves this: choose two fractional entries with sum $s$ and replace them by $(s,0)$ if $s\le1$, or by $(1,s-1)$ if $s\ge1$. This reduces the number of fractional entries. For a projection realizing the more extreme vector, an entry equal to zero has a zero row and column, and an entry equal to one has no off-diagonal entries in its row and column. A two-dimensional unitary rotation can therefore restore the original two diagonal entries without changing any other diagonal entry. Starting from a zero-one diagonal projection and undoing these steps completes the induction. If $Q$ is the resulting projection, $2Q-I$ is a Hermitian involution with diagonal $v$ and equal positive and negative multiplicities, hence a unitary conjugate of the sector restriction of $A$.

This construction is not a quartic-ensemble counterexample. It proves that low-moment cancellation, the involution constraint $A^2=I$, and even an exponentially small positive averaged diagonal square are jointly compatible with a worst diagonal equal to one. In (17), that positive average is only about $D^{-1}$.

The example sets the first allowed coefficient to zero as well. A small prescribed low-degree contribution does not remove the obstruction: if $u$ lies in the polynomial subspace and has small supremum norm, replace (16) by

$$
w=u+(1-u_j)v.
$$

Then $w_j=1$, its polynomial projection remains exactly $u$, and all other entries stay in $[-1,1]$ whenever

$$
\|u\|_\infty+(1+\|u\|_\infty)
\sqrt{\frac{\ell_j}{1-\ell_j}}\le1.
$$

Thus even a successful uniform estimate for the hyperpfaffian component in (15) could coexist with a unit diagonal spike carried by higher polynomial degrees.

## Consequence for the research target

The first allowed bilinear spectral coefficient is exactly computable in disorder $L^2$, and each individual eigenstate diagonal obeys a high Gaussian-chaos selection rule. The latter forces sensitivity to an independent disorder perturbation on Gaussian time scale $N^{-1}$, a microscopic constraint that uses the quartic law and the specified symmetry class.

Neither mechanism controls the worst eigenstate amplitude. The spectral route requires both an actual high-degree polynomial norm estimate and control of the entire remaining dephasing tail. The chaos route requires an additional argument turning disorder sensitivity into an amplitude or exceptional-state-count bound; high Hermite rank itself cannot do that. Equations (13), (16), and (17) identify the precise loss that prevents signed polynomial data from giving the required probability-after-supremum conclusion.
