# A uniform obstruction to the natural AFLT boundary match

Date: 2026-10-28. Status: the positive-parameter diagonal-gauge obstruction below is proved; independent review pending. It excludes this specific AFLT model, not meromorphic continuation, a regularized negative parameter, or another integral correspondence. The actual scalar $\gamma_{p-1}$ remains unresolved.

For every $p\ge4$, no positive endpoint parameter $a$ makes the natural AFLT cross-Gram matrix equal to the actual boundary matrix, even after arbitrary invertible diagonal row and column normalization. The elementary column first forces $a=3$ as the only remaining positive candidate. At that value a second partition family has a zero actual entry and a nonzero AFLT entry.

## The two matrices and permitted normalization

Put $n=k=p-1$ and use monic Jack functions $P_\lambda=P_\lambda^{(1/2)}$. The Fock inner product is the inherited form

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
$$

Let $\mathcal P_p$ be the partitions of $p$. The exact row and column index sets are

$$
\mathcal R=\mathcal P_p\setminus\{(1^p)\},
\qquad
\mathcal S=\mathcal P_p\setminus\{(p)\}.
\tag{1}
$$

Indeed, $q_p=h_p[2X]$ is a nonzero multiple of the one-row Jack function, so $K=q_p^\perp$ has the columns $\mathcal S$. The finite-output test space $U=e_p^\perp$ has the rows $\mathcal R$. This retains the actual source hyperplane and output quotient from [gaudin-boundary-hodge-pair.md](gaudin-boundary-hodge-pair.md).

The actual matrix is

$$
B_{\lambda\mu}
=\langle P_\lambda,T_nP_\mu\rangle_{1/2},
\qquad
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}
M_{e_r[2X]}D_r^+,
\quad
D_r^+F=[u^r]F[X+u].
\tag{2}
$$

Its cutoff remains $r\le n$. The proposed normalized AFLT matrix is

$$
G_{\lambda\mu}(a)
=\frac1{S_k(a,1;2)}
\int_{[0,1]^k}
P_\lambda[t]\,
P_\mu[t-1/2]\,
\prod_{i=1}^{k}t_i^{a-1}|\Delta(t)|^4\,dt,
\qquad a>0.
\tag{3}
$$

The normalization $S_k(a,1;2)$ is the positive Selberg integral. Formula (3) is precisely the specialization $b=1,g=2$ of [Albion--Rains--Warnaar, *AFLT-type Selberg integrals*, Theorem 1.1](https://arxiv.org/pdf/2001.05637). All its convergence hypotheses hold for $a>0$. The scalar alphabet $-1/2$ is plethystic.

A permitted diagonal identification means

$$
B_{\lambda\mu}=r_\lambda\,G_{\lambda\mu}(a)\,c_\mu
\tag{4}
$$

with every $r_\lambda,c_\mu$ finite and nonzero at the chosen parameter. Hence it preserves the zero pattern. The theorem below allows these factors to depend arbitrarily on the partition and on $p$.

## Two exact zeros of the actual operator

The column Jack function is $P_{(1^p)}=e_p$. Appending one variable gives $e_p[X+u]=e_p[X]+u e_{p-1}[X]$, so the full actual operator satisfies

$$
\boxed{T_ne_p=e_p+\frac1n p_1e_{p-1}.}
\tag{5}
$$

The product $p_1e_{p-1}$ has Jack support only in $(1^p)$ and

$$
h=(2,1^{p-2}).
$$

For example, its monomial support is only $m_{(2,1^{p-2})}$ and $m_{(1^p)}$, and Jack triangularity leaves exactly those two partitions. Consequently

$$
\boxed{B_{\lambda,(1^p)}=0
\quad\text{for }\lambda\notin\{(1^p),h\}.}
\tag{6}
$$

There is another useful zero which requires no multiplication coefficients. If $\ell(\mu)>2$, the finite Jack evaluation in two variables vanishes identically:

$$
P_\mu[1+u]=0.
$$

Since $e_r[2]=\binom2r$, literal evaluation of (2) gives

$$
(T_nP_\mu)[1]
=\sum_{r=0}^{n}\binom{2n}{r}^{-1}
\binom2r\,[u^r]P_\mu[1+u]=0.
$$

The Riesz identity $\langle q_p,F\rangle_{1/2}=F[1]$ therefore proves

$$
\boxed{B_{(p),\mu}=0\quad\text{if }\ell(\mu)>2.}
\tag{7}
$$

In particular, for every $p\ge4$,

$$
\boxed{B_{(p),h}=0.}
\tag{8}
$$

Both indices in (8) belong to the actual sets (1). The argument has kept the cutoff and used the exact two-variable evaluation, rather than an approximate Pieri band.

## Exact AFLT elementary-column factor

Let

$$
J_\lambda(a)=
\frac1{S_k(a,1;2)}
\int_{[0,1]^k}P_\lambda[t]
\prod_i t_i^{a-1}|\Delta(t)|^4\,dt.
$$

The $\mu=0$ specialization of the verified AFLT theorem gives

$$
J_\lambda(a)
=P_\lambda[k]\prod_{i=1}^{k}
\frac{(a+2(k-i))_{\lambda_i}}
{(a+4k-2i-1)_{\lambda_i}}>0
\qquad(a>0,\ \ell(\lambda)\le k).
\tag{9}
$$

The positivity follows from the evaluation product and the positive Pochhammer arguments, not from a sign assumption about the shifted integrand in (3).

For $\mu=(1^p)$, the same theorem simplifies to

$$
\boxed{
G_{\lambda,(1^p)}(a)
=J_\lambda(a)\binom{k-\tfrac12}{p}
\prod_{i=1}^{k}
\frac{a+2k-2i-3+\lambda_i}
{a+4k-2i-1+\lambda_i}.}
\tag{10}
$$

Here $p=k+1$, and the binomial coefficient is nonzero.

For clarity, the simplification can be checked without a limiting integral. Put

$$
A_{ij}=a+1+2(2k-i-j-1).
$$

In the ratio of the AFLT formulas for $\mu=(1^p)$ and $\mu=0$, the only added factors for each $i$ are

$$
\prod_{j=1}^{p}
\frac{\Gamma(A_{ij}+\lambda_i+1)}
{\Gamma(A_{ij}+2+\lambda_i+1)}
\frac{\Gamma(A_{ij}+2+\lambda_i)}
{\Gamma(A_{ij}+\lambda_i)}
=
\prod_{j=1}^{p}
\frac{A_{ij}+\lambda_i}{A_{ij}+2+\lambda_i}.
$$

Because $A_{i,j+1}=A_{ij}-2$, this telescopes to the quotient in (10). Extra zero parts allowed in the theorem cancel before specialization. Formula (10) is a regular rational expression for every $a>0$, including $a=1,3$.

Take $\lambda=(p)$. For $p\ge4$, the only possibly zero numerator factors in (10) on the positive $a$ axis are $a-1$ and $a-3$; every other factor is strictly positive. Therefore

$$
\boxed{
G_{(p),(1^p)}(a)=0
\quad\Longleftrightarrow\quad a\in\{1,3\},
\qquad a>0,\ p\ge4.}
\tag{11}
$$

This entry is zero in the actual matrix by (6), so any putative diagonal identification already requires $a=1$ or $a=3$.

The value $a=1$ is excluded by the single uniform partition

$$
\lambda^\sharp=(3,1^{p-3}).
$$

Its length is $k-1$, and the actual elementary-column entry is zero by (6). In (10) at $a=1$, the last numerator factor is $-2$, the penultimate factor is $1$, and all earlier factors are positive. Thus

$$
\boxed{B_{\lambda^\sharp,(1^p)}=0,\qquad
G_{\lambda^\sharp,(1^p)}(1)\ne0.}
\tag{12}
$$

Only $a=3$ survives this elementary-column test. In fact (10) at $a=3$ is zero exactly when $\lambda_k=0$. Among size-$p=k+1$ partitions with length at most $k$, the only one with $\lambda_k>0$ is $h$. This explains the initially promising agreement of the complete elementary column.

## The candidate at \(a=3\) fails on the next family

At $a=3$, every AFLT entry with $\ell(\lambda),\ell(\mu)\le k$ is strictly positive:

$$
\boxed{G_{\lambda\mu}(3)>0
\qquad(\ell(\lambda),\ell(\mu)\le k).}
\tag{13}
$$

To verify this directly from Theorem 1.1, cancel its extra zero parts and use the product with $k$ parts for $\mu$. The initial Gamma denominator arguments are

$$
2(k-i+1)+\lambda_i\ge2,
$$

and the double-product numerator arguments are

$$
2(2k-i-j+1)+\lambda_i+\mu_j\ge2;
$$

the corresponding denominator arguments are larger by $2$. Every remaining Gamma argument is also positive. Finally $P_\lambda[k]$ and $P_\mu[k-\tfrac12]$ are positive. The Jack evaluation product in the source's equation (2.20), equivalently

$$
P_\mu^{(1/2)}[s]
=\prod_{(i,j)\in\mu}
\frac{s-i+1+(j-1)/2}
{(\mu_i-j)/2+\mu'_j-i+1},
\tag{14}
$$

shows this: for $s=k-\tfrac12$ and $\ell(\mu)\le k$, the numerator is at least $1/2$ and the denominator is positive. Thus (13) is a product-formula conclusion, not positivity inferred from the shifted Jack integrand.

Apply (13) to $\lambda=(p)$ and $\mu=h=(2,1^{p-2})$. Both have length at most $k$, whereas $\ell(h)=p-1>2$ for $p\ge4$. Comparing with the exact actual zero (8) gives

$$
\boxed{B_{(p),h}=0,\qquad G_{(p),h}(3)>0
\qquad(p\ge4).}
\tag{15}
$$

Hence the promising parameter $a=3$ also cannot give (4).

## Scope of the obstruction

Equations (11), (12), and (15) prove:

**Theorem.** For every integer $p\ge4$ and every real $a>0$, the actual boundary matrix (2) is not diagonally equivalent to the natural AFLT cross-Gram matrix (3), with finite nonzero row and column factors.

The proof treats symbolic partition families and never enumerates finite parameters or computes ranks. It preserves the actual source $q_p^\perp$, the output test space $e_p^\perp$, the exact truncation, and the true row-Jack evaluation functional.

This does not exclude a negative or complex endpoint parameter with a separately justified continuation, a singular regularization and changed boundary space, a non-diagonal correspondence, or another integral kernel. Such a construction would require its own exact operator identification. The present positive-parameter candidate cannot evaluate $\gamma_{p-1}$ through the proposed diagonal normalization, and no sign or nonvanishing conclusion for that scalar follows.
