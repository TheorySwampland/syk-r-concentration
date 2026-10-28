# The boundary scalar and the negative HCIZ moment transform

Date: 2026-10-28. Status: the primary-source HCIZ identification and exact complex quadrature below are proved; independent review pending. The verified Selberg and Jack integral formulas do not yet evaluate the actual inverse boundary scalar. No finite parameter enumeration or numerical rank calculation is used.

The literal forward moments belong to the negative-parameter rank-one HCIZ polynomial, with the selected alphabet doubled. This gives an exact complex quadrature for the finite boundary map. It does not turn its inverse matrix element into a positive Selberg average: the published inverse Markov--Krein transform acts on spectral data, while the required inverse acts on a symmetric polynomial whose coefficients depend on that spectral data.

The formal negative-Dirichlet interpretation, apolar family, and rank-one cutoff completion are inherited setup. They are not claimed as new results here; see [dirichlet-structure.md](dirichlet-structure.md) and [gaudin-boundary-screening-pair.md](gaudin-boundary-screening-pair.md).

## Actual operator and boundary

Put $n=p-1\ge1$ and use the actual stable operator

$$
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}
M_{e_r[2X]}D_r^+,\qquad
D_r^+F=[u^r]F[X+u].
\tag{1}
$$

The upper limit is $n$, even on degree $p=n+1$. Its inherited strict accretivity makes its restriction to $\Lambda_p$ invertible. The unresolved scalar remains

$$
\boxed{
\gamma_n=(T_n^{-1}e_p)[1]
=(-1)^p\bigl((T_n^*)^{-1}q_p\bigr)[-1/2],
\qquad q_p=h_p[2X].}
\tag{2}
$$

A scalar alphabet $[c]$ means $p_m[c]=c$ for every $m$. The exact source and finite output are

$$
K=\{F\in\Lambda_p:F[1]=0\}=q_p^\perp,\qquad
\Lambda_p/\mathbb Ce_p,
$$

$$
\boxed{\Pi_\partial F=F-\frac{F[1]}{p+1}q_p.}
\tag{3}
$$

These are the actual boundary spaces. None of the transforms below replaces them.

For an $n$-letter alphabet $Y$, write

$$
\mu_r(Y)=\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}},
\qquad 0\le r\le2n.
$$

Evaluation of (1) is the inherited finite map

$$
\Psi_nF(Y)=\sum_{r=0}^{n}\mu_r(Y)[x^r]F(Y,x).
\tag{4}
$$

## Verified negative HCIZ identification

Use $M=2n$ as an auxiliary matrix size; it is unrelated to the physical ambient dimension. For a multiset $A$ of $M$ numbers, define

$$
\mathcal I_A(t)=
\sum_{r=0}^{M}\frac{(M-r)!}{M!}e_r(A)t^r.
\tag{5}
$$

This is exactly the negative-parameter rank-one HCIZ polynomial $\mathcal I_A^{(-2)}(t)$ in [Mergny--Potters, *Rank one HCIZ at high temperature*, arXiv:2101.01810v2, Section 3, equation (65)](https://arxiv.org/pdf/2101.01810v2). Their negative Markov--Krein representation is given in equations (77)--(78) of that version. The equation numbering differs from the later journal version.

Taking $A=Y\sqcup Y$ gives the precise moment match

$$
\boxed{
\mathcal I_{Y\sqcup Y}^{(r)}(0)
=r!\frac{(2n-r)!}{(2n)!}e_r(Y\sqcup Y)
=\mu_r(Y).}
\tag{6}
$$

Thus the relevant auxiliary HCIZ parameter is $-2$. This is not an identification of the stable positive Fock Jack parameter $1/2$ with a negative Jack scalar product.

There is a direct algebraic construction of the quadrature, avoiding an assumption of positivity. Define the power sums of a multiset $\zeta_1,\ldots,\zeta_M$ by

$$
\sum_{j=1}^{M}\zeta_j^r=M\mu_r(Y),
\qquad 1\le r\le M.
\tag{7}
$$

Newton identities determine a monic degree-$M$ polynomial with those power sums, and its roots over $\mathbb C$ give the multiset. Their order is irrelevant. Expanding a binomial proves

$$
\boxed{
\frac1M\sum_{j=1}^{M}(z-\zeta_j)^M
=\prod_{y\in Y}(z-y)^2,}
\tag{8}
$$

because the coefficient of $z^{M-r}$ is
$(-1)^r\binom Mr\mu_r=(-1)^re_r(Y\sqcup Y)$.
This is precisely the negative Markov--Krein relation. It also yields

$$
\frac1M\sum_{j=1}^{M}e^{t\zeta_j}
=\mathcal I_{Y\sqcup Y}(t)\pmod{t^{M+1}}.
\tag{9}
$$

The repeated sites in $Y\sqcup Y$ cause no issue: (5)--(9) are polynomial identities, and the Newton construction does not divide by pair differences.

## Exact quadrature for the finite boundary map

For $F\in\Lambda_p$, define its literal appended-variable truncation

$$
F_{\le n}(Y,x)=\sum_{r=0}^{n}[x^r]F(Y,x)\,x^r
=F(Y,x)-x^pF[1].
\tag{10}
$$

Equations (4), (6), and (9) give the exact identities

$$
\boxed{
\Psi_nF(Y)
=\left.
F_{\le n}(Y,\partial_t)\mathcal I_{Y\sqcup Y}(t)
\right|_{t=0}
=\frac1{2n}\sum_{j=1}^{2n}
F_{\le n}(Y,\zeta_j(Y)).}
\tag{11}
$$

For the actual source $K$, the truncation in (10) is already automatic. Therefore

$$
\boxed{
\Psi_n\bigm|_K:
F\longmapsto
\frac1{2n}\sum_{j=1}^{2n}F(Y,\zeta_j(Y)).}
\tag{12}
$$

The output remains the $n$-variable evaluation quotient by $\mathbb Ce_p$. Conversely, (11), not an untruncated average, is the correct identity when testing the unrestricted stable degree-$p$ inverse in (2).

Formula (12) is an exact operator identification. It does not assert that the complex nodes are real, that the quadrature is positive, or that a single quadrature component has the faithful reconstruction property of the full apolar family.

## The positive-measure hypothesis fails for these moments

For real $Y$ and $n\ge2$, let $s_j=\sum_i y_i^j$. The first two literal moments satisfy

$$
\mu_1=\frac{s_1}{n},\qquad
\mu_2=\frac{2s_1^2-s_2}{n(2n-1)},
$$

$$
\boxed{
\mu_2-\mu_1^2
=\frac{s_1^2-ns_2}{n^2(2n-1)}<0
}
\tag{13}
$$

whenever the $y_i$ are not all equal. Thus no positive measure on the real line has these first two moments. This is a uniform hypothesis check, not a finite instance calculation. In particular (12) cannot be interpreted as a positive real conditional Selberg average of the appended variable.

The underlying Dirichlet formula has the same restriction. [Kuznetsov--Mangazeev--Sklyanin, *Q-operator and factorised separation chain for Jack polynomials*, Theorem 3.1](https://arxiv.org/pdf/math/0306242) proves the simplex integral for parameters with positive real parts. Analytically continuing its polynomial moments to $n$ parameters equal to $-2$ gives $\mu_r$, but does not continue its positive measure. The paper's Jack-diagonal $Q$-operator, Theorem 4.1, is built from a different interlacing-root transform; matching the Dirichlet moments does not identify (12) with that operator.

## Why the published inverse transform does not invert this map

The negative HCIZ relation determines a transform of the spectral multiset:

$$
Y\sqcup Y
\longmapsto
\{\mu_r(Y)\}_{r=0}^{2n}
\longmapsto
\{\zeta_j(Y)\}_{j=1}^{2n}.
\tag{14}
$$

At this finite level, (8) recovers the original doubled characteristic polynomial from all the quadrature moments. This inverts spectral data. Our unknown, however, is the polynomial $F$ in (11), including its dependence on $Y$; the datum $\Psi_nF$ is only one contraction against those moments. The inverse in (14) is therefore a different map from $T_n^{-1}$.

The fractional-Stieltjes inverse formulas in [Mergny--Potters, Section 4.2, equations (91)--(105)](https://arxiv.org/pdf/2101.01810v2) are formulated for positive transform order. The present order is $-2n$: its kernel $(z-\zeta)^{2n}$ is polynomial and retains only finitely many moments. Those positive-order integral inversions cannot be substituted at this negative integer to obtain an inverse for arbitrary inputs.

Nor does reciprocating the scalar polynomial (5) compute the stable inverse. The normal-ordered factors of (1) do not commute; already

$$
[D_1^+,M_{e_1[2X]}]=2I.
\tag{15}
$$

Consequently a scalar reciprocal-kernel identity would require a separate proof of all contraction corrections before it could act as the inverse in (2).

## What the verified Selberg--Jack formula actually supplies

The closest verified cross-integral is [Albion--Rains--Warnaar, *AFLT-type Selberg integrals*, Theorem 1.1](https://arxiv.org/pdf/2001.05637). It evaluates

$$
\int_{[0,1]^k}
P_\lambda^{(1/g)}[t]\,
P_\mu^{(1/g)}[t+b/g-1]\,
\prod_i t_i^{a-1}(1-t_i)^{b-1}
|\Delta(t)|^{2g}\,dt.
\tag{16}
$$

The theorem permits $a>0$, $b=1$, $g=2$ and any positive integer $k$: these satisfy its stated convergence inequalities. Then the Jack parameter is $1/2$ and the plethystic shift is $-1/2$, so both visible parameters of (2) occur in a legitimate convergent formula.

That match is not yet an operator identification. In (16), the shifted alphabet is $t-1/2$, with $t$ integrated; in (2), an unknown inverse vector is evaluated at the scalar alphabet $[-1/2]$. The theorem evaluates prescribed Jack products. It does not identify their cross-Gram matrix with the truncated operator (1), and it does not state an inverse-matrix formula for the boundary pair. No choice of the remaining parameter $a$ or variable count $k$ making those matrices equal has been established here.

## Exact continuation gap

The new source identification is (11)--(12): the actual admissible forward map is a negative-HCIZ complex quadrature, with its cutoff and finite boundaries retained. The negative moment calculation explains why a positive real Selberg conditional expectation cannot supply the missing rank argument.

A usable continuation would need an identity for the inverse of the dependent-input quadrature (12), or an exact equality between the full actual operator and a Selberg cross-Gram operator whose inverse boundary entry is known. The verified primary formulas currently provide neither. In particular the source remains $q_p^\perp$, the output remains the quotient by $\mathbb Ce_p$, and the projection is still (3).

The sign and nonvanishing of $\gamma_n$ remain open in this note. No new constant-block rank, full determinant nonvanishing, or RC conclusion is claimed.
