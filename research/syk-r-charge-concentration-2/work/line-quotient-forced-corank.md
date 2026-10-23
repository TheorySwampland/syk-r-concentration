# Forced corank on a line quotient

Date: 2026-10-23. Author: Lacia research team. Status: a uniform geometric deduction using the symmetric degeneracy-class theorem, not independently reviewed. The unit entry was read in full. No finite exterior instance, enumeration, or numerical multiplication rank was used.

The actual degree-$q$ kernel of a generic coefficient on dimension $3q-1$ necessarily contains substantial pairwise zero-product subspaces. They arise from line-factor cycles at singular balanced quotients. Thus a uniform exclusion of four- or five-dimensional zero-product spaces through the coefficient cannot justify the row map in the [four-variable construction](four-variable-cubic-extension.md). The multiplication condition involving the four actual coefficients still has to be imposed.

## Statement

Let $q\ge5$ be odd, let $\dim W=3q-1$, and let $\beta\in\Lambda^qW$ be arbitrary. For a line $x\subset W$, set

$$
\gamma_x=\beta\bmod x,\qquad
k_x=\dim\ker\left[
\gamma_x:\Lambda^{q-1}(W/x)\longrightarrow\Lambda^{2q-1}(W/x)
\right].
$$

For an integer $r\ge1$, put $d=r(r+1)/2$.

**Theorem.** If

$$
\boxed{\qquad q\ge20d\log(2d),\qquad}
\tag{1}
$$

where the logarithm is natural, then there is a line $x\subset W$ with $k_x\ge r$.

In particular, the largest balanced line-quotient corank is unbounded as $q$ grows, even when $\beta$ is generic. The elementary threshold (1) gives a lower bound of order $\sqrt{q/\log q}$; no claim of optimality is made. The case $r=1$ holds for every odd $q\ge3$ by the determinant-line argument below, without (1).

If $\beta\ne0$ has no linear factor, the same line gives an actual pairwise zero-product space

$$
P_x=\mathbb C\beta\oplus x\ker\gamma_x,
\qquad P_xP_x=0,
\qquad\dim P_x\ge r+1.
\tag{2}
$$

The star summand also gives $r$ independent classes in $H_\beta^q$. A coefficient in the accepted lower-gap open has no linear factor, so (2) applies to generic full coefficients. Degree $q$ is inside the permitted RC window in dimension $3q-1$; these classes do not contradict RC.

## Symmetric bundle

On $X=\mathbb P(W)$, write

$$
0\longrightarrow\mathcal O_X(-1)
\longrightarrow W\otimes\mathcal O_X
\longrightarrow Q\longrightarrow0,
\qquad H=c_1(\mathcal O_X(1)).
$$

The quotient $Q$ has rank $3q-2$. Set

$$
E=\Lambda^{q-1}Q,
\qquad e=\operatorname{rank}E=\binom{3q-2}{q-1}.
$$

The coefficient induces a symmetric bundle map

$$
\phi_\beta:E\longrightarrow E^*\otimes\det Q,
\qquad
\langle\phi_\beta(u),v\rangle=\gamma_xuv.
\tag{3}
$$

Symmetry follows because $q-1$ is even, and $q+2(q-1)=3q-2$. Up to the fixed line $\det W$, the value line is $\det Q=\mathcal O_X(1)$. Its fiber corank at $x$ is exactly $k_x$.

Use the formal rational twist

$$
F=E^*\otimes\mathcal O_X(1/2),
$$

meaning that each Chern root of $E^*$ is increased by $H/2$. The symmetric degeneracy-class theorem gives a class universally supported on the locus $k_x\ge r$:

$$
Q_{\rho_r}(F)=2^r s_{\rho_r}(F),
\qquad \rho_r=(r,r-1,\ldots,1).
\tag{4}
$$

Universal support, rather than an expected-codimension assertion, is what is needed: if the locus is empty, this class vanishes. The relevant source is [Pragacz, Theorem 1.1(ii)](https://arxiv.org/pdf/alg-geom/9605014), together with the symmetric specialization discussed by [Lascoux–Pragacz](https://arxiv.org/pdf/math/9901126). The staircase identity $P_{\rho_r}=s_{\rho_r}$ and $Q_{\rho_r}=2^rP_{\rho_r}$ are recorded in [Shaw–van Willigenburg, Theorem 3.2](https://www.math.ubc.ca/~steph/papers/aocschurpfinal.pdf).

The half twist causes no geometric assumption. Pull back to $\mathbb P(W)$ by the finite map $[z_i]\mapsto[z_i^2]$, so the value line in (3) becomes $\mathcal O(2)$, and twist the domain by $\mathcal O(-1)$. This produces an ordinary symmetric map from a bundle to its dual. Its degeneracy class is the pullback of (4), and a nonzero multiple of $H^d$ remains nonzero under that pullback. Therefore nonvanishing of the formal class (4) proves nonemptiness for the original map.

## Power-sum estimate

Write $m=3q-1$ and $k=q-1$. The dual universal sequence gives the $K$-theory identity

$$
[E^*]=\sum_{i=0}^{k}(-1)^i\binom m{k-i}[\mathcal O_X(i)].
$$

Consequently, if $p_j(F)=a_jH^j$ is the $j$th power sum of its formal Chern roots, then

$$
a_j=\sum_{i=0}^{q-1}(-1)^i\binom{3q-1}{q-1-i}\left(i+\frac12\right)^j.
\tag{5}
$$

In particular,

$$
a_1=\frac e2-\binom{3q-3}{q-2}
=\frac{eq}{2(3q-2)}>\frac e6.
\tag{6}
$$

For every $j\ge1$, there is the uniform absolute bound

$$
\boxed{\qquad |a_j|<3eq^j.\qquad}
\tag{7}
$$

Indeed, the successive binomial coefficients in (5) have ratio less than $1/2$, their first member is $\binom m{k}<3e/2$, and $i+1/2<q$. Thus the sum of their absolute coefficients is less than $3e$.

The determinant class in the case $r=1$ is $2a_1H\ne0$. This already proves the all-$q$ assertion for corank at least one, recovering the one-line version of the [determinant obstruction](two-plane-normal-rank.md#the-uniform-gap-has-a-sharp-geometric-depth-limit).

## Uniform Schur nonvanishing

Let $\lambda$ be any partition of $d$, and let $f^\lambda>0$ be the dimension of the corresponding irreducible symmetric-group representation. Frobenius' formula gives

$$
s_\lambda(F)=
\left(\sum_{\mu\vdash d}\frac{\chi^\lambda(\mu)}{z_\mu}
\prod_{j\in\mu}a_j\right)H^d.
\tag{8}
$$

The identity partition $\mu=(1^d)$ contributes $f^\lambda a_1^d/d!$. For every other partition, its length $\ell(\mu)$ is at most $d-1$. Equations (6) and (7), the character bound $|\chi^\lambda(\mu)|\le f^\lambda$, and $\sum_{\mu\vdash d}1/z_\mu=1$ show that the absolute remainder relative to this positive leading term is at most

$$
\begin{aligned}
d!\sum_{\mu\ne(1^d)}\frac1{z_\mu}
\frac{3^{\ell(\mu)}e^{\ell(\mu)}q^d}{(e/6)^d}
&\le\frac{d!\,18^d q^d}{3e}.
\end{aligned}
\tag{9}
$$

Condition (1) makes the last quantity less than $1/3$. To verify this without checking any parameter instances, first note that

$$
e=\binom{3q-2}{q-1}>3^{q-1}.
$$

For $q\ge q_0:=20d\log(2d)$, the function

$$
(q-1)\log3-d\log(18dq)
$$

is increasing. At $q_0$, division by $d$, followed by $\log3>1$, $\log3<2$, $\log360<6$, and $\log\log(2d)\le\log(2d)$, bounds it from below by

$$
17\log(2d)-8>0.
$$

Here $\log2>1/2$ suffices for the last inequality. Thus

$$
e>3^{q-1}>(18dq)^d\ge d!\,18^d q^d,
$$

as required. Hence every Schur class of degree $d$ has strictly positive coefficient of $H^d$ under (1). In particular $s_{\rho_r}(F)\ne0$. Also $d<3q-1$, so $H^d$ is nonzero on $X$. Equation (4) now proves the theorem for every coefficient $\beta$.

## Actual cycle space and row scope

Fix a line supplied by the theorem and choose $0\ne x\in W$ spanning it. For $v\in\ker\gamma_x$, the form $xv\in\Lambda^qW$ is well-defined independently of its lift from $W/x$. It satisfies

$$
\beta(xv)=-x\gamma_xv=0,
\qquad
(xv)(xw)=0.
$$

If $\beta$ has no linear factor, it does not belong to $x\Lambda^{q-1}(W/x)$. Adjoining it therefore gives the direct sum (2), and quotienting the degree-$q$ boundary line $\mathbb C\beta$ leaves all $k_x$ star cycles independent.

For four row inputs of this kind, write $h_i=xv_i$. If $\beta\bmod x$ is injective in degree $q-3$, the actual boundary equation

$$
\sum_iD_ih_i\in\beta\Lambda^{q-3}W
$$

reduces to

$$
\sum_i(D_i\bmod x)v_i\in\gamma_x\Lambda^{q-4}(W/x).
\tag{10}
$$

Indeed, reduction modulo $x$ forces the primitive to have the factor $x$, and then one cancels that factor in the remaining equation. The quotient coefficient and all four multiplier restrictions in (10) are the same actual ones. No independent genericity for $\gamma_x$ at the exceptional line is implied.

The theorem does not produce a tuple satisfying (10). It proves that the line-factor zero-product stratum is unavoidable and has no bounded dimension as $q$ grows. A row exclusion must control its multiplier action or its incidence dimension, rather than remove it by a blanket bound on the dimension of zero-product subspaces.

The [scalar row-action theorem](row-action-and-line-carrier.md) supplies a positive complementary statement: generic unrestricted four multipliers exclude every such tuple on a carrier whose corank is below an explicit exponential threshold. The present theorem is a lower bound on the maximum corank and does not show that a carrier attaining the forced lower bound also lies below that threshold. An upper bound on the exceptional line coranks remains necessary for a complete exclusion of this stratum.
