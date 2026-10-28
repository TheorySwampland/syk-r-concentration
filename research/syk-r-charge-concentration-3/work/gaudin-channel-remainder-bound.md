# The complete higher-channel remainder relative to the one-box endpoint

Date: 2026-10-28. Status: the endpoint formula, full channel-norm envelope, signed endpoint-tail coefficient, and obstruction to a norm-only comparison below are proved; independent review pending. The actual scalar remainder is not shown to dominate or cancel the endpoint.

This is a quantitative comparison for the actual operator at $p=n+1$. Every higher channel $2\le r\le n$ is retained. The conclusion concerns the specific proposal of controlling the full remainder around the $r=1$ baseline by operator or endpoint-vector norms. It does not decide $\gamma_n$.

## Actual decomposition

Use the positive Fock form at parameter $1/2$ and put

$$
q_r=h_r[2X],\qquad E_r=e_r[2X],\qquad
d_rF=[x^r]F[X+x],\qquad c_r=\binom{2n}{r}^{-1}.
$$

On the entire degree-$p$ space $\Lambda_p$, with $p=n+1$, write

$$
T=T_n=S+R,\qquad
S=I+c_1M_{q_1}d_1
=I+\frac1n p_1\partial_{p_1},
\qquad
R=\sum_{r=2}^{n}c_rM_{E_r}d_r.
\tag{1}
$$

The accepted accretivity theorem makes $T$ invertible. The baseline $S$ is positive and diagonal in the orthogonal power-sum basis. Its eigenvalue on $p_\lambda$ is $1+m_1(\lambda)/n$, so

$$
\lVert S\rVert=2+\frac1n,\qquad \lVert S^{-1}\rVert=1.
$$

Define the exact baseline endpoint

$$
\gamma_n^{(1)}=\langle q_p,S^{-1}e_p\rangle_{1/2}.
$$

## Closed form of the nonzero endpoint

Let $D_t$ multiply a power-sum monomial by $t^{m_1}$; equivalently it replaces $p_1$ by $tp_1$ and fixes the other power sums. Then

$$
S^{-1}=n\int_0^1t^{n-1}D_t\,dt.
$$

The reproducing property of $q_p$ and the elementary-function generating series give

$$
\gamma_n^{(1)}
=n\int_0^1t^{n-1}[z^p](1+z)e^{(t-1)z}\,dt.
$$

Evaluating the coefficient and the two beta integrals at $p=n+1$ proves

$$
\boxed{
\gamma_n^{(1)}
=(-1)^n\frac{2n\,n!}{(2n+1)!}\ne0.
}
\tag{2}
$$

In particular its magnitude is asymptotic to $2^{-1/2}(e/(4n))^n$. This is the actual off-diagonal endpoint scale; it is much smaller than a uniform inverse-norm scale.

## The complete norm hierarchy is not a small tail

The inherited weighted Fock estimate gives

$$
\lVert M_g^*|_{\Lambda_p}\rVert^2
\le\binom pr\lVert g\rVert^2
\quad(\deg g=r),
\qquad
\lVert q_r\rVert^2=\lVert E_r\rVert^2=r+1.
$$

Hence the complete channel norm envelope is

$$
\lVert R\rVert\le
\mathcal A_n:=\sum_{r=2}^{n}(r+1)
\frac{\binom{n+1}{r}}{\binom{2n}{r}}.
$$

This sum has the exact closed form

$$
\boxed{
\mathcal A_n
=2+\frac1n-\frac{n+2}{\binom{2n}{n+1}},
\qquad
\lVert T\rVert\le4+\frac2n.
}
\tag{3}
$$

For a direct evaluation, use the reciprocal-binomial beta integral and
$\sum_{r=0}^{p}(r+1)\binom pr x^r=(1+x)^p+px(1+x)^{p-1}$. The complete sum through $r=p$ is $4+2/n$; subtract its $r=0,1,p$ terms to obtain (3).

There is also an actual lower bound, not only an upper-envelope limitation. On the normalized vector proportional to $p_1^p$,

$$
\boxed{
\frac{\langle p_1^p,Rp_1^p\rangle}{\lVert p_1^p\rVert^2}
=\sum_{r=2}^{n}
\frac{\binom{n+1}{r}}{\binom{2n}{r}}\frac{2^r}{r!}
\ge\frac{n+1}{2n-1}.
}
\tag{4}
$$

All summands in (4) are positive. The full sum tends to $e-2$: for fixed $r$ the binomial ratio tends to $2^{-r}$, and a summable exponential majorant justifies passage to the limit. Thus the actual higher-channel remainder has order-one operator norm. It does not become a small perturbation in that norm as $n$ grows.

## A signed coefficient of the entire endpoint tail

The more relevant vector is $RS^{-1}e_p$, since $Re_p=0$. Its complete signed higher-channel sum can still be controlled in one orthogonal coordinate.

For $r\ge1$ define

$$
a_r(t)=[x^r](1+x)e^{(t-1)x}
=\frac{(t-1)^{r-1}(t+r-1)}{r!}.
$$

Appending a root to $D_te_p$ gives

$$
d_rD_te_p=a_r(t)D_te_{p-r}.
$$

The coefficient of $p_1^{p-r}$ in $D_te_{p-r}$ is $t^{p-r}/(p-r)!$. Beta integration therefore yields

$$
[p_1^{p-r}]\,d_rS^{-1}e_p
=(-1)^{r-1}
\frac{2n^2(2n-r)!}{(2n+1)!(n+1-r)!}.
$$

Using the coefficient $2^r/r!$ of $p_1^r$ in $E_r$ and the actual weight $c_r$, one obtains

$$
\boxed{
[p_1^p]RS^{-1}e_p
=\sum_{r=2}^{n}(-1)^{r-1}A_{n,r},
\qquad
A_{n,r}
=\frac{2n^2\,2^r((2n-r)!)^2}
{(2n)!(2n+1)!(n+1-r)!}.
}
\tag{5}
$$

This formula includes every channel in $R$. Their magnitudes satisfy

$$
\frac{A_{n,r+1}}{A_{n,r}}
=\frac{2(n+1-r)}{(2n-r)^2}
\le\frac1{2(n-1)},
$$

and

$$
A_{n,2}=\frac2{(2n+1)(2n-1)^2(n-1)!}.
$$

The alternating sum in (5) is therefore strictly negative for $n\ge2$, and its full cancellation is bounded by

$$
\boxed{
\lVert RS^{-1}e_p\rVert
\ge
\frac{2\left(1-\frac1{2(n-1)}\right)}
{(2n+1)(2n-1)^2(n-1)!}
\sqrt{\frac{(n+1)!}{2^{n+1}}}.
}
\tag{6}
$$

The square-root factor is $\lVert p_1^p\rVert$. Orthogonality of power sums makes one nonzero coefficient a legitimate norm lower bound. This does not infer the sign of its pairing with the inverse row endpoint.

## The endpoint Cauchy–Schwarz bound is already too large

The exact resolvent identity gives

$$
\gamma_n-\gamma_n^{(1)}
=-\langle T^{-*}q_p,RS^{-1}e_p\rangle.
\tag{7}
$$

Its direct norm majorant is

$$
\mathcal M_n=\lVert T^{-*}q_p\rVert\,
\lVert RS^{-1}e_p\rVert.
$$

This is the product of the actual endpoint-vector norms, not the cruder product using $\lVert R\rVert$. Since $\lVert q_p\rVert=\sqrt{n+2}$, equation (3) implies

$$
\lVert T^{-*}q_p\rVert
\ge\frac{\sqrt{n+2}}{4+2/n}.
$$

Combine this with (2) and (6). The result is the explicit relative lower bound

$$
\boxed{
\frac{\mathcal M_n}{|\gamma_n^{(1)}|}
\ge
\mathcal R_n,
\qquad
\mathcal R_n=
\frac{\sqrt{n+2}}{4+2/n}
\left(1-\frac1{2(n-1)}\right)
\frac{\binom{2n}{n}}{(2n-1)^2}
\sqrt{\frac{(n+1)!}{2^{n+1}}}.
}
\tag{8}
$$

For a clean uniform comparison, the first three scalar factors in (8) are increasing with $n\ge2$. If

$$
b_n=\frac{\binom{2n}{n}}{(2n-1)^2}
\sqrt{\frac{(n+1)!}{2^{n+1}}},
$$

then

$$
\frac{b_{n+1}}{b_n}
=\frac{2(2n-1)^2}{(n+1)(2n+1)}
\sqrt{\frac{n+2}{2}}
\ge\frac{6\sqrt2}{5}>1.
$$

These elementary inequalities give

$$
\boxed{
\mathcal R_n\ge\frac{25\sqrt{10}}{63}>1
\qquad(n\ge4),
}
\tag{9}
$$

and $\mathcal R_n$ grows without bound. Thus, for every $n\ge4$, even the endpoint-vector Cauchy–Schwarz majorant in (7) is larger than the known nonzero baseline. Replacing its row inverse norm by an accretivity upper bound cannot fix this problem.

The conclusion is deliberately limited: (9) is not a lower bound on $|\gamma_n-\gamma_n^{(1)}|$. The two actual vectors in (7) may have substantial angular cancellation. A successful relative estimate must control that pairing, rather than only the separate vector or channel norms.

## Remaining quantitative target

Equations (2)--(6) retain the actual reciprocal-binomial weights and the complete higher-channel remainder. They give a precise obstruction to the proposed one-box-baseline norm argument: its endpoint scale is factorially small, while even an endpoint-aware norm bound remains too large.

An estimate on the signed pairing in (7), or a packet comparison preserving the final inverse observation, could still prove noncancellation. No such estimate is obtained here. The first uncovered block scalar, the full determinant, and universal RC remain unresolved. No finite physical instance, numerical rank, result-record edit, or repository commit was used.
