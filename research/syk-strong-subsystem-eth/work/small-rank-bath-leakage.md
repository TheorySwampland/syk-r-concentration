# Bath leakage from an exponentially small subspace

Status: complete proposed derivation, awaiting independent review. An independent quartic bath transports a fixed fraction of every exponentially small subspace out of that subspace with order-one amplitude. Applying this to a coupling-invariant lift of cubic singular-value defects gives a quantitative statement for the actual cavity Hamiltonian. A separate algebraic argument excludes an exact full eigenvector supported entirely in that defect space, almost surely. Neither result bounds the weight of an arbitrary full eigenvector in the defect space uniformly in $N$, and neither decides strong subsystem ETH.

The [entry](../ENTRY.md) was read in full. The starting inputs are the cubic moment bounds in [spectral flattening](cubic-spectral-flattening.md), the actual [cavity decomposition](cavity-route.md), and the deterministic cubic coefficient estimate in [cubic-coefficient-norm.md](cubic-coefficient-norm.md). The previously constructed [thermal-support quasimodes](thermal-support-quasimode.md) remain compatible with all conclusions below.

## Rank forces Clifford degree

Work in one parity sector of $L=8k$ bath Majoranas, with dimension $d=2^{L/2-1}$ and normalized trace $\tau=d^{-1}\operatorname{Tr}$. Let

$$
G=\binom L4^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad
\Sigma_4(X)=\binom L4^{-1}\sum_{|I|=4}\Gamma_IX\Gamma_I.
$$

Let $P$ be any projection independent of $G$, and put $r=\tau P$. A rank-zero projection can be omitted. Choose one representative from each complementary pair of even Clifford supports, with representative degree at most $L/2$. The corresponding Hermitian monomials form an orthonormal operator basis in this parity sector. Write

$$
P=\sum_Sp_S\Gamma_S,
\qquad
\sum_S|p_S|^2=r,
\qquad |p_S|=|\tau(P\Gamma_S)|\le r.
\tag{1}
$$

The last inequality uses positivity of $P$ and $\|\Gamma_S\|=1$. If $0<\alpha<1/2$, the number of representatives of degree at most $\alpha L$ is at most $\exp[Lh(\alpha)]$, where

$$
h(\alpha)=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha).
$$

Thus

$$
\sum_{|S|\le\alpha L}|p_S|^2
\le r^2e^{Lh(\alpha)}.
\tag{2}
$$

For the quartic channel, the exact eigenvalue at degree $s$ is

$$
\mu_s=
\frac{x^4-(6L-8)x^2+3L(L-2)}{L(L-1)(L-2)(L-3)},
\qquad x=L-2s.
\tag{3}
$$

Uniformly for $\alpha L\le s\le L/2$,

$$
1-\mu_s\ge1-(1-2\alpha)^4-O(L^{-1}).
\tag{4}
$$

Complementary degrees have the same eigenvalue, so use of sector representatives does not change this estimate.

**Entropy-rank leakage bound.** Fix $\kappa>0$. If $0<r\le e^{-\kappa L}$, choose $\alpha$ with $h(\alpha)<\kappa$. Then, for all sufficiently large $L$,

$$
\boxed{
\frac1r\mathbb E_G\tau\big(PG(I-P)GP\big)
=\frac1r\langle P,(I-\Sigma_4)P\rangle_{2,\tau}
\ge c_\kappa>0.
}
\tag{5}
$$

Indeed, (2) puts all but a fraction $e^{-[\kappa-h(\alpha)]L}$ of the squared coefficient mass at degrees covered by (4). One may take any fixed $c_\kappa<1-(1-2\alpha)^4$ once $L$ is sufficiently large. This improves the ordinary channel-gap bound of order $L^{-1}$ because an exponentially small projection cannot have most of its Clifford mass at bounded degree.

The projection may be random; (5) is conditional on every realization obeying the rank hypothesis. No eigenbasis or bath-energy independence beyond $P\perp\!\!\perp G$ is used.

## Realized leakage through a positive fraction

Put $R=\operatorname{rank}P=rd$ and $T=(I-P)GP$. There are constants $b_\kappa,\theta_\kappa,c_\kappa'>0$ such that, conditionally on any projection satisfying (5),

$$
\boxed{
\Pr_G\left[
\#\{\ell\le R:s_\ell(T)\ge b_\kappa\}
\ge\theta_\kappa R
\right]
\ge1-Ce^{-c_\kappa' L^2}.
}
\tag{6}
$$

The singular values are those of the map from $\operatorname{Ran}P$ to its orthogonal complement. The constants are independent of its rank and orientation.

### Coefficient Lipschitz scale

For a deterministic Hermitian quartic sum $F=\sum_Ic_I\Gamma_I$, the cubic coefficient estimate implies

$$
\|F\|\le C L\Big(\sum_Ic_I^2\Big)^{1/2}.
\tag{7}
$$

To derive it, let $d_a=[\eta_a,F]/2$. Each $d_a$ is an anti-Hermitian cubic sum, $\sum_a\|\operatorname{coeff}(d_a)\|_2^2=4\|c\|_2^2$, and Clifford Euler reconstruction gives $\sum_a\eta_ad_a=4F$. Column Cauchy–Schwarz and the cubic bound $\|d_a\|^2\le CL\|\operatorname{coeff}(d_a)\|_2^2$ yield (7). Consequently

$$
\|G(g)-G(g')\|\le\frac C L|g-g'|.
\tag{8}
$$

Both normalized Schatten functions

$$
f_2(g)=\left(\frac1R\operatorname{Tr}T^*T\right)^{1/2},
\qquad
f_4(g)=\left(\frac1R\operatorname{Tr}(T^*T)^2\right)^{1/4}
$$

are therefore $C/L$-Lipschitz. Their differences are bounded by the corresponding Schatten norm of $T(g)-T(g')$, which is at most its operator norm since the source rank is $R$.

Equation (5), Gaussian Poincaré and concentration give

$$
\mathbb E f_2^2\ge c_\kappa,
\quad \operatorname{Var}f_2\le C/L^2,
\quad
\Pr(f_2^2<c_\kappa/4)\le Ce^{-c_\kappa''L^2}.
\tag{9}
$$

The Gaussian row and column covariances satisfy

$$
\mathbb E(T^*T)=P\Sigma_4(I-P)P\le P,
\qquad
\mathbb E(TT^*)=(I-P)\Sigma_4(P)(I-P)\le I-P.
$$

Wick pairing, or the fourth Schatten moment of the Hermitian dilation, gives $\mathbb E\operatorname{Tr}(T^*T)^2\le3R$. Thus $\mathbb E f_4\le3^{1/4}$, and (8) gives $f_4^4\le C_4$ except with probability $Ce^{-cL^2}$, for an absolute constant $C_4$.

On the intersection of these events, let $\theta$ be the fraction of squared singular values at least $c_\kappa/8$. Then

$$
\frac{c_\kappa}{4}
\le\frac1R\sum_{\ell=1}^R s_\ell(T)^2
\le\frac{c_\kappa}{8}
+\sqrt{\theta\,\frac1R\sum_{\ell=1}^R s_\ell(T)^4}.
$$

Hence $\theta\ge c_\kappa^2/(64C_4)$, proving (6). In particular, a subspace on which every vector has leakage norm less than $b_\kappa$ has dimension at most $(1-\theta_\kappa)R$. The statement controls a positive fraction, not the least singular value.

## A coupling-invariant cubic defect

The sign-branch defect of $W=(i/2)[X,Y]$ is convenient for moments but does not commute exactly with the cavity coupling. For an exact reduction, put $C=(X+iY)/\sqrt2$ in the appropriate parity direction and use the squared singular-value operators

$$
R_-=C^*C,\qquad R_+=CC^*.
$$

For a fixed $0<\delta<1$, define

$$
P_-=\mathbf1_{\{\operatorname{dist}(R_-,\{0,2\})>\delta\}},
\qquad
P_+=\mathbf1_{\{\operatorname{dist}(R_+,\{0,2\})>\delta\}}.
\tag{10}
$$

These are outlier projections relative to the limiting cubic squared-singular-value atoms. They are different from the main dark branch near zero, whose rank is close to half the bath dimension.

The growing-moment proof in [spectral flattening](cubic-spectral-flattening.md) also gives

$$
\mathbb E\tau|R_-(R_--2I)|^{2p}
\le(Cp/L)^p,\qquad 1\le p\le cL,
\tag{11}
$$

and the same bound for $R_+$. To see this without assuming operator-norm flattening, set

$$
D_0=\frac{X^2+Y^2}{2}-I,
\qquad R_-=I+W+D_0.
$$

Then

$$
R_-(R_--2I)=W^2-I+\{W,D_0\}+D_0^2.
$$

The existing $2p$ Schatten bounds for $W^2-I$ and $D_0$, and bounded $L^{O(p)}$ operator moments of $X,Y$, control this finite sum by Schatten Hölder at a fixed multiple of $p$. Reducing the absolute allowed constant in $p\le cL$ gives (11). The $R_+$ formula changes $W$ to $-W$.

For $x\ge0$, $\operatorname{dist}(x,\{0,2\})>\delta$ implies $|x(x-2)|>\delta$ when $\delta<1$. Optimizing (11) at $p\asymp L\delta^2$ therefore gives

$$
\mathbb E\tau P_\pm\le C_\delta e^{-c_\delta L}.
\tag{12}
$$

With exponentially high probability their rank fractions are at most $e^{-\kappa_\delta L}$ for some fixed $\kappa_\delta>0$. Fixed parity restrictions change only an absolute factor in this estimate. The two projections have the same rank and satisfy $P_+C=CP_-$ exactly, by singular-value functional calculus.

In the full positive-parity cavity space write

$$
H=\begin{pmatrix}H_0+K&\sqrt v\,C\\
\sqrt v\,C^*&H_0-K\end{pmatrix},
\qquad v\asymp L^{-1},
\qquad \mathsf P=\begin{pmatrix}P_+&0\\0&P_-\end{pmatrix}.
\tag{13}
$$

Restrictions of the diagonal blocks to their respective bath parities are implicit. The harmless choice of which normalized complex cubic is called $C$ follows the [cavity convention](cavity-route.md). Since $\mathsf P$ commutes with the off-diagonal coupling,

$$
\mathsf P^\perp H\mathsf P
=\operatorname{diag}\big(
P_+^\perp(H_0+K)P_+,
P_-^\perp(H_0-K)P_-
\big).
\tag{14}
$$

Conditional on the cubic disorder, (6) applies to each independent quartic bath block. Their dependence on each other does not affect a two-event union bound. The physical quartic normalization differs by a factor tending to one, while $\|K\|=O_{\Pr}(L^{-1/2})$. Singular-value perturbation therefore proves that, with probability tending to one, a fixed fraction of the singular values of (14) are bounded below by a positive constant depending only on $\delta$, whenever the defect rank is nonzero.

For every energy $E$ and vector $x\in\operatorname{Ran}\mathsf P$,

$$
\|(H-E)x\|\ge\|\mathsf P^\perp H\mathsf P x\|.
\tag{15}
$$

Thus an entire positive fraction of the defect directions cannot support a small energy residual at any energy. This does not assert the same lower bound for every defect direction.

## Exact support exclusion for the full cavity

There is a qualitative statement that does allow the eigenvector to adapt to the full coupled Hamiltonian. Conditional on any fixed cubic coupling and any fixed block projection $\mathsf P=\operatorname{diag}(P_+,P_-)$ for which both $P_+$ and $P_-$ are proper subspaces, almost surely over the independent quartic and quadratic bath coefficients,

$$
\boxed{
\text{no eigenvector of the full }H\text{ is contained in }\operatorname{Ran}\mathsf P.
}
\tag{16}
$$

Commutation with the coupling is not required for this qualitative assertion. The singular-defect lift satisfies the properness requirement on the high-probability rank event above.

### Polynomial observability criterion

Put $q=\operatorname{rank}\mathsf P$,

$$
B=\mathsf P H\mathsf P\big|_{\operatorname{Ran}\mathsf P},
\qquad T=\mathsf P^\perp H\mathsf P,
\qquad
\mathcal O=\sum_{j=0}^{q-1}B^jT^*TB^j.
\tag{17}
$$

For $q=0$, (16) is immediate. Otherwise $\mathcal O\ge0$ and

$$
\ker\mathcal O=\bigcap_{j=0}^{q-1}\ker(TB^j).
$$

Cayley–Hamilton makes this kernel $B$-invariant. It is nonzero exactly when it contains a $B$ eigenvector $x$ satisfying $Tx=0$, which is exactly a full $H$ eigenvector supported in $\mathsf P$. Thus (16) is equivalent to $\det\mathcal O\ne0$. After fixing the cubic disorder and $\mathsf P$, this determinant is a polynomial in the real bath coefficients.

### A nonzero witness

Set the quartic bath to zero. Choose a quadratic $K_0=\sum_{j=1}^{L/2}\kappa_j i\eta_{2j-1}\eta_{2j}$ with rationally independent real coefficients. The diagonal full cavity operator $\operatorname{diag}((K_0)_+,-(K_0)_-)$ has simple spectrum. Within a block, distinct sign patterns give distinct signed sums. Equality between the blocks would require opposite sign patterns, but $L/2$ is even, so global sign reversal preserves bath parity and cannot connect the two blocks.

A bath spin rotation can be chosen so that every one of these finitely many occupation eigenvectors lies outside its respective $P_+$ or $P_-$. Indeed the orbit of any nonzero chiral spinor spans its parity sector: the spin group contains products of pairs of Majoranas, and their linear span is the full even-Clifford matrix algebra in that sector. An orbit therefore cannot lie in a proper linear subspace. For each fixed eigenvector, membership in that subspace is the zero set of a nonzero real-analytic function of the rotation; a finite union of these sets does not exhaust the group.

Fix such a rotation and replace $K_0$ by its rotated quadratic form. For $t\to\infty$, the eigenvectors of

$$
t\operatorname{diag}((K_0)_+,-(K_0)_-)
+\begin{pmatrix}0&\sqrt v\,C\\\sqrt v\,C^*&0\end{pmatrix}
$$

converge to those of the simple diagonal reference. Each has a fixed positive distance from $\operatorname{Ran}\mathsf P$. For sufficiently large finite $t$, none lies in $\mathsf P$. Hence $\det\mathcal O$ is not the zero polynomial. Its zero set has Lebesgue measure zero, and the independent bath Gaussian law has a density. Conditioning and Fubini prove (16), including when $\mathsf P$ was chosen from the cubic disorder.

This witness is deliberately only qualitative. It does not furnish a useful large-$L$ lower bound on $\lambda_{\min}(\mathcal O)$, and its use of large quadratic coefficients does not assert that such coefficients are typical.

## Why a least-leakage estimate is still unavailable

Independence and exponentially small rank do not by themselves permit a uniform lower bound on $T^*T$. For any fixed unit vector $u$ in a parity sector, let

$$
\operatorname{Ran}P=\operatorname{span}\big\{u,\Gamma_Iu:|I|=4\big\}.
\tag{18}
$$

This projection is deterministic, has rank at most $1+\binom L4$, and is exponentially small relative to the sector. Nevertheless $(I-P)Gu=0$ for every quartic bath realization, so its leakage operator has a zero singular value identically. This does not give a bath eigenvector in $P$: the compressed operator $PGP$ need not preserve that kernel. It directly shows why the joint condition in (17), rather than leakage alone, is necessary even for an independent tiny subspace.

At a specified energy the exact residual criterion is

$$
\inf_{\substack{x\in\operatorname{Ran}\mathsf P\\\|x\|=1}}
\|(H-E)x\|^2
=\lambda_{\min}\big((B-E)^2+T^*T\big).
\tag{19}
$$

Both terms use the same realized bath. The entropy-rank theorem controls a positive fraction of $T$'s singular values; the polynomial argument excludes an exact common eigenvector in its kernel. Neither supplies a uniform lower bound in (19), or a quantitative bound on full eigenvector weight in $\mathsf P$. Such a bound would require joint compressed-spectrum information, with the small singular directions retained.

The established polarized quasimodes primarily use the half-dimensional near-zero cubic branch, not the exponentially small outlier space (10). The present result therefore does not conflict with their existence, including their realization entirely inside the span of already-controlled thermal exact eigenstates. Removing the outlier mechanism still leaves the main coherent dark branch and the original exact-eigenstate supremum unresolved.
