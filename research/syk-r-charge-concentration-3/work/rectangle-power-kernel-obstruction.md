# The wide rectangle kernel differs from the square ideal

Date: 2026-10-28. Status: the uniform kernel-separation theorem below is proved. It concerns an exact candidate bridge between two complete operators, not a finite parameter example. The original width-$n$ rectangle map and RC remain unresolved.

The [corrected homotopy note](corrected-dunkl-homotopy.md) extends the same fixed moment row to the full equivariant map

$$
\widehat\Psi_n:
\operatorname{Sym}^{n+1}(\operatorname{Sym}^{2n}\mathbb C^2)
\longrightarrow
\operatorname{Sym}^{n}(\operatorname{Sym}^{2n+2}\mathbb C^2),
$$

$$
\widehat\Psi_nP(Y)
=\sum_{r=0}^{2n}\mu_r(Y)[x^r]P(Y,x),
\qquad
\mu_r(Y)=\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}}.
\tag{1}
$$

In this note $n\ge2$ and $N=n+1$. The source has $N$ symmetric root variables, each of degree at most $2n$. The original source is its subspace of separate degree at most $n$.

## Why kernel comparison was a sufficient target

Let

$$
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
A(z)=\sum_{i=0}^{n}a_i z^i,\qquad
A(z)^2=\sum_{r=0}^{2n}b_r(a)z^r,
$$

and let $I$ be the kernel of the actual square restriction $B_r\mapsto b_r(a)$. The [binary-form theorem interface](binary-form-theorem-bridge.md) identifies $I_N$ as the minimal equation space of the binary-square locus. Its ambient source $S_N$ is the same binary plethysm as the source of (1), after the standard self-dual normalization.

That normalization sends the coefficient variable $B_r$ to

$$
\iota(B_r)=(-1)^r\binom{2n}{r}x^r
\in\operatorname{Sym}^{2n}\mathbb C^2.
\tag{2}
$$

Indeed, applying the apolar square row to the right side gives $b_r(a)$ when $A(z)=\prod_i(1-Y_i z)$. We use normalized averaging to pass from symmetric tensors to symmetric polynomials in $N$ variables.

The coordinates $b_0,\ldots,b_n$ are algebraically independent. On $a_0\ne0$, their Jacobian with respect to $a_0,\ldots,a_n$ is lower triangular with diagonal entries $2a_0$, because

$$
b_j=2a_0a_j+\sum_{1\le i\le j-1}a_i a_{j-i}
\qquad(j\ge1),\qquad b_0=a_0^2.
$$

Thus $I\cap\mathbb C[B_0,\ldots,B_n]=0$. Under (2), the degree-$N$ part of this polynomial subalgebra is precisely the original width-$n$ source. Consequently an equality $\ker\widehat\Psi_n=\iota(I_N)$ would have proved the entire original rectangle injectivity. The following theorem rules out that equality uniformly.

## A complete square-root equation

Define the homogeneous degree-$N$ polynomial

$$
\boxed{
R_N(B)=B_0^N[t^N]
\left(1+\sum_{j=1}^{2n}\frac{B_j}{B_0}t^j\right)^{1/2}.}
\tag{3}
$$

The coefficient is polynomial after multiplication by $B_0^N$, because at most $N$ nonconstant factors contribute to $[t^N]$. It is nonzero: its $B_0^{N-1}B_N$ coefficient is $1/2$.

Moreover $R_N\in I_N$. On the dense chart $a_0\ne0$,

$$
\left(\frac{A(t)^2}{a_0^2}\right)^{1/2}=\frac{A(t)}{a_0}
$$

as formal series with constant term one. The right side has degree $n<N$, so substitution into (3) gives zero. Polynomial continuation proves the vanishing on the whole square locus.

Let $P_N=\iota(R_N)$ denote its normalized symmetric-polynomial realization. Every term of $R_N$ has root weight $N$, so (2) contributes the same harmless global sign $(-1)^N$. Remove that sign temporarily and write $\overline P_N=(-1)^NP_N$.

Only the length-one and length-two root monomials of $\overline P_N$ will be needed. Their coefficients are exactly

$$
[X_i^N]\overline P_N=\frac1{2N}\binom{2n}{N},
\tag{4}
$$

$$
[X_i^aX_j^b]\overline P_N
=-\frac1{4nN}\binom{2n}{a}\binom{2n}{b},
\qquad i\ne j,\quad a,b\ge1,\quad a+b=N.
\tag{5}
$$

For completeness, a term of length $\ell$ in the square-root series has coefficient $\binom{1/2}{\ell}\ell!/\prod_r m_r!$, where $m_r$ counts equal positive parts. Normalized symmetrization divides by $N!/((N-\ell)!\prod_r m_r!)$. Hence the coefficient of each resulting distinct root monomial is

$$
\binom{1/2}{\ell}\frac{\ell!(N-\ell)!}{N!}
\prod_{j=1}^{\ell}\binom{2n}{\lambda_j}.
$$

Taking $\ell=1,2$ gives (4)–(5), including the case $a=b$.

## Uniform separation of the two kernels

**Theorem.** For every $n\ge3$,

$$
\boxed{
\widehat\Psi_nP_N(u,0^{n-1})
=(-1)^N\frac{\binom{2n}{n}(2n+1)(n-2)}{4n(n+1)^2}\,u^{n+1}
\ne0.}
\tag{6}
$$

Consequently $\iota(I_N)$ is not contained in $\ker\widehat\Psi_n$. In particular the two kernels are different, and no linear change of the target can factor $\widehat\Psi_n$ through the degree-$N$ square restriction.

**Proof.** Set $Y=(u,0^{n-1})$. The only nonzero moments are

$$
\mu_0=1,\qquad \mu_1=\frac un,\qquad
\mu_2=\frac{u^2}{n(2n-1)}.
\tag{7}
$$

There are at most two nonzero source variables, namely $u$ and the distinguished $x$. Thus every root monomial of length greater than two vanishes. Combining (4)–(5) with (7), the coefficient of $u^N$ in $\widehat\Psi_n\overline P_N$ is

$$
\frac{\binom{2n}{n+1}}{2N}
-\frac{\binom{2n}{n}}{2nN}
-\frac{\binom{2n}{n-1}}{4nN}.
\tag{8}
$$

Here the first term comes from distinguished exponent zero, the second from exponent one, and the third from exponent two. Terms with distinguished exponent greater than two have zero moment. Using

$$
\binom{2n}{n+1}=\binom{2n}{n-1}
=\frac n{n+1}\binom{2n}{n},
$$

expression (8) simplifies to the positive scalar in (6), before reinstating $(-1)^N$. This proves the formula for every $n\ge2$; it is nonzero for every $n\ge3$. $\square$

The vector $P_N$ has separate degree $n+1$ by (4). It therefore lies just beyond the original width-$n$ source. Equation (6) is a method obstruction and does not give a kernel vector for that original source, much less a counterexample to RC.

## Corrected continuation

The exact wide-source equivariance is retained. The failed step is the identification of its kernel with the known square-locus ideal. The [polarized comparison construction](square-equation-intersection.md) keeps the additional Hermite/power comparison operator instead of dropping it; any further rank argument must control that operator and its action on the width constraint.

The square-root equation (3) and scalar (6) are new uniform deductions specific to the actual moment operator. The square-power maximal-rank theorem and ordinary Hermite reciprocity remain inherited inputs. No full fixed-map rank theorem is asserted.
