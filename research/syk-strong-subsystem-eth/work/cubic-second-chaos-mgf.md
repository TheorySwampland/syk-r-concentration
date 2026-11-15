# A second chaos exponential bound for a Gaussian cubic

Status: complete proposed matrix-moment derivation, awaiting independent review. For a variance-one Hermitian Gaussian cubic on $L$ Majoranas, the operator norm is at most $5/2$ except with exponentially small probability, and its expected norm is at most $5/2+o(1)$. The proof keeps the factor $1/2$ from the exact second Gaussian chaos instead of first decoupling into a Gaussian series. It applies to even or odd $L$ and supplies a stronger norm input for the current-Gram argument. It does not prove cubic operator flattening or eigenstate ETH.

The [entry](../ENTRY.md) was read in full. The exact cubic covariance and coefficient norm identities are the retained inputs from [cubic-coupling.md](cubic-coupling.md) and [cubic-coefficient-norm.md](cubic-coefficient-norm.md). No earlier numerical diagnostic is rerun.

## Setup and exact derivative variance

Let $L\ge6$, $M=\binom L3$, and

$$
Q=M^{-1/2}\sum_{|T|=3}g_T\Gamma_T,\qquad
a=M^{-1}\sum_Tg_T^2,\qquad F=Q^2-I,
$$

where $\Gamma_T=i\gamma_{t_1}\gamma_{t_2}\gamma_{t_3}$ are Hermitian involutions and the $g_T$ are independent standard real Gaussians. Use the normalized trace $\tau$ on a spin representation of dimension $d_L=2^{\lceil L/2\rceil}$. For odd $L$, this is obtained by adjoining one unused Majorana; the support counts below are unchanged.

Since $\mathbb E Q^2=I$, the matrix $F$ is a pure Gaussian chaos of order two. For the Gaussian Ornstein–Uhlenbeck generator $\mathcal L=\Delta-g\cdot\nabla$,

$$
\mathcal LF=-2F.
\tag{1}
$$

The Hermitian derivatives are $A_T=\partial_{g_T}F=M^{-1/2}\{Q,\Gamma_T\}$. Their squared sum has the exact retained closure

$$
\boxed{
\mathcal V:=\sum_TA_T^2=\beta_LQ^2+\delta_LaI,
}
\tag{2}
$$

where

$$
\beta_L=\frac{12(L^2-3L-6)}{L(L-1)(L-2)},\qquad
\delta_L=\frac{24(L^2-9L+22)}{L(L-1)(L-2)}.
$$

In particular

$$
0\le\beta_L\le12/L,\qquad0\le\delta_L\le24/L.
\tag{3}
$$

For clarity, (2) follows from

$$
\mathcal V=Q^2+\Sigma_3(Q^2)+Q\Sigma_3(Q)+\Sigma_3(Q)Q,
$$

the exact square $Q^2=aI+[Q^2]_4$, and the degree-three and degree-four eigenvalues of the cubic conjugation channel. No independent-entry covariance is used.

## Integrability at the required parameter

The deterministic cubic coefficient bound gives

$$
\|Q\|^2\le\kappa_L|g|^2,\qquad
\kappa_L=\frac{3\lfloor(L-1)/2\rfloor-2}{M}=O(L^{-2}).
\tag{4}
$$

Thus $\mathbb E\tau e^{\theta F}$ and all derivatives needed below are integrable whenever $0\le\theta<(2\kappa_L)^{-1}$. In particular this contains every $\theta=tL$ for fixed $t$ once $L$ is sufficiently large. Gaussian integration by parts and differentiation under expectation are therefore justified directly, without an eigenvalue-gap or spectral cutoff.

Write

$$
m_L(\theta)=\mathbb E\tau e^{\theta F}.
$$

Then $m_L(0)=1$ and $m_L'(\theta)=\mathbb E\tau(F e^{\theta F})$.

## The pure second-chaos factor

For Hermitian matrices $A,F$ and $\theta\ge0$, the derivative of the exponential is

$$
D(e^{\theta F})[A]
=\theta\int_0^1e^{(1-s)\theta F}Ae^{s\theta F}\,ds.
$$

In an eigenbasis of $F$, convexity of the scalar exponential gives

$$
\operatorname{Tr}\!\left(Ae^{(1-s)\theta F}Ae^{s\theta F}\right)
\le\operatorname{Tr}(A^2e^{\theta F}).
\tag{5}
$$

Indeed each summand is $|A_{ij}|^2e^{\theta[(1-s)\lambda_i+s\lambda_j]}$, bounded by $|A_{ij}|^2[(1-s)e^{\theta\lambda_i}+se^{\theta\lambda_j}]$; symmetry of the summation makes its sum the right side.

Apply Gaussian integration by parts entrywise to (1), with the matrix test $e^{\theta F}$. Using (5),

$$
\begin{aligned}
2m_L'(\theta)
&=\sum_T\mathbb E\tau\!\left(A_T\,\partial_{g_T}e^{\theta F}\right)\\
&\le\theta\,\mathbb E\tau(\mathcal V e^{\theta F}).
\end{aligned}
\tag{6}
$$

The factor two on the left is the exact chaos eigenvalue. It is responsible for the improvement over the earlier Gaussian-decoupling estimate.

## Closing the radial coefficient exactly

For $f(g)=\tau e^{\theta F(g)}$, scalar Gaussian integration by parts gives

$$
\mathbb E[a f]=\mathbb E f+\frac1M\mathbb E(g\cdot\nabla f).
$$

Homogeneity of $Q$ implies $g\cdot\nabla F=2Q^2=2(F+I)$. Taking the trace of the exponential derivative, with cyclicity, therefore gives the exact radial identity

$$
\boxed{
\mathbb E[a\,\tau e^{\theta F}]
=m_L(\theta)+\frac{2\theta}{M}\bigl(m_L'(\theta)+m_L(\theta)\bigr).
}
\tag{7}
$$

Substitute (2) and (7) into (6). The resulting closed differential inequality is

$$
\boxed{
\left(1-\frac{\beta_L\theta}{2}
-\frac{\delta_L\theta^2}{M}\right)m_L'(\theta)
\le\frac{\theta}{2}
\left(\beta_L+\delta_L+\frac{2\delta_L\theta}{M}\right)m_L(\theta).
}
\tag{8}
$$

Consequently, throughout the interval where the prefactor is positive,

$$
\log m_L(\theta)
\le
\int_0^\theta
\frac{(s/2)(\beta_L+\delta_L+2\delta_Ls/M)}
{1-\beta_Ls/2-\delta_Ls^2/M}\,ds.
\tag{9}
$$

No replacement of the random scalar $a$ by its expectation has occurred.

## Exponential moment at scale \(L\)

Fix $0<t<1/6$. By (3), the denominator in (8) is positive on $[0,tL]$ for sufficiently large $L$. Changing variables $s=Lr$ in (9) gives

$$
\frac1L\log m_L(tL)
\le
\int_0^t
\frac{18r+O_t(L^{-2})}{1-6r-O_t(L^{-2})}\,dr.
$$

The constants in this display are uniform for $t$ in a compact subinterval of $[0,1/6)$. Hence

$$
\boxed{
\log m_L(tL)
\le L\Lambda(t)+O_t(L^{-1}),
\qquad
\Lambda(t)=\frac12[-6t-\log(1-6t)].
}
\tag{10}
$$

The finite integral (9) remains the nonasymptotic statement.

For every fixed $x>0$, matrix exponential Markov gives

$$
\Pr[\|Q\|^2\ge1+x]
\le d_L\exp[-tLx]\,m_L(tL).
$$

Optimizing at $t=x/[6(x+3)]$ in (10) proves

$$
\boxed{
\limsup_{L\to\infty}\frac1L
\log\Pr[\|Q\|^2\ge1+x]
\le
\frac{\log2}{2}
-\frac12\left[\frac x3-\log\left(1+\frac x3\right)\right].
}
\tag{11}
$$

This upper-tail statement allows either parity of $L$. The unused Majorana for odd $L$ only contributes an $O(1)$ term to $\log d_L$.

## An explicit improved norm bound

Choose $x=21/4$, so $1+x=25/4$. The rate beyond the dimension entropy is

$$
c_*=\frac12\left[\frac74-\log\frac{11}{2}\right]>0.
$$

Its strict positivity needs no numerical evaluation: the first five terms in the exponential series give

$$
e^{7/4}>
\sum_{j=0}^4\frac{(7/4)^j}{j!}
=\frac{34193}{6144}
>\frac{11}{2}.
$$

It follows from (9)–(11), after changing absolute constants, that

$$
\boxed{
\Pr[\|Q\|>5/2]\le Ce^{-c_*L}
}
\tag{12}
$$

for sufficiently large $L$. A smaller positive exponent may of course be used to absorb all finite-size prefactors.

The expectation also improves. From (4),

$$
\mathbb E\|Q\|^4
\le\kappa_L^2\mathbb E|g|^4
=O(L^2).
$$

Cauchy–Schwarz on the exceptional event in (12) therefore gives, for some $c>0$,

$$
\boxed{
\mathbb E\|Q\|^2\le\frac{25}{4}+Ce^{-cL},
\qquad
\mathbb E\|Q\|\le\frac52+Ce^{-cL}.
}
\tag{13}
$$

The polynomial prefactor from the crude fourth moment is absorbed by reducing the exponent. This step does not require an assumed uniform fourth norm moment.

## Scope for the current Gram

For a prescribed one-Majorana direction in the original model, its physical incident cubic has exactly the distribution $2Q$ on $L=N-1$ complementary labels. Thus (13) supplies mean norm at most $5+o(1)$ for that direction. The sharper cubic coefficient Lipschitz constant is $O(N^{-1})$, so a fixed positive deviation above this mean has Gaussian probability $e^{-cN^2}$; this concentration remains separate from the dimension-counting tail in (12).

The parent direction argument can combine that stronger concentration with a fixed real-sphere net to obtain uniform directional bounds below the previous large Jacobian constant. This note establishes the cubic exponential and mean bounds themselves. It does not assert concentration of the adaptive quartic Hessian remainder or suppression of its eigenstate expectation merely from a better norm constant.
