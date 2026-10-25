# Joint codimension at a highest source

Date: 2026-10-25. Author: Lacia.

## Status

This note gives an exact codimension for the factor-divisible output branch at every highest primitive source, then combines it with the actual free coefficient equation. The resulting bound controls the joint conditions $cd=0$ and $\eta d=0$, with $L^pd=\eta c$, and is strictly stronger than the coefficient-gradient rank alone.

This is quantitative information for a fixed highest source. It gives no new generic source coverage: for $q\ge21$, the [common isotropic factor exclusion](common-isotropic-factor-exclusion.md) already covers this moving family at every height. No conclusion is made for an arbitrary source rank stratum or the full secondary kernel. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Joint condition

Let

$$
q=2p+5,\qquad N=6p+12=2n,\qquad n=3p+6,
$$

and fix the symplectic multiplication operator $L$ on $W$. Choose $1\le a\le p$, put $r=2a+1$, and split off $r$ Darboux pairs:

$$
W=F\oplus U,\qquad
f=x_1\cdots x_r,\qquad
c=L^{p-a}f,
\qquad
M=\dim U=N-2r.
\tag{1}
$$

The coefficient space throughout is the **full actual space**
$\mathcal C=\Lambda^qW$. For $\eta\in\mathcal C$, define

$$
d_\eta=(L^p)^{-1}(\eta c)\in\Lambda^{q+1}W,
\qquad
\mathcal J_c=\{\eta:cd_\eta=0,\ \eta d_\eta=0\}.
\tag{2}
$$

The inverse is the actual middle isomorphism. The first equation is exactly the vanishing of the coefficient gradient of the diagonal quadratic form
$\int(\eta c)(L^p)^{-1}(\eta c)$. The second is the actual secondary kernel equation at $c$. Both conditions are retained.

Write $P_U^e$ for the primitive representation, interpreted as zero outside $0\le e\le M/2$, and use zero for binomial coefficients with negative lower index. Set

$$
\begin{aligned}
R_a
&=\sum_{\ell=0}^{a-1}\dim P_U^{q-r-2\ell}
=\binom M{q-r}-\binom M{q-r-2a},\\
C_a
&=\sum_{j=1}^{r}\binom rj
\sum_{\ell=\max(0,a-j)}^{a-1}
\dim P_U^{q-j-2\ell},\\
R_q^{\mathrm{free}}&=\binom{2q-5}{q-1}.
\end{aligned}
\tag{3}
$$

**Theorem.** The gradient kernel $\{\eta:cd_\eta=0\}$ is linear of codimension $R_a$. The factor-divisible output condition

$$
\mathcal D_f=\{\eta:d_\eta\in f\Lambda^{q+1-r}W\}
$$

is linear of exact codimension $C_a$ and is contained in that gradient kernel. Moreover,

$$
\boxed{
\operatorname{codim}_{\mathcal C}\mathcal J_c
\ge\min\{R_a+R_q^{\mathrm{free}},\ C_a\}.
}
\tag{4}
$$

In particular,

$$
\boxed{
\operatorname{codim}_{\mathcal C}\mathcal J_c
\ge R_a+
\min\{R_q^{\mathrm{free}},\ r\dim P_U^{q-r+1}\}
>R_a.
}
\tag{5}
$$

## Free coefficient quotient

Let

$$
\mathcal A_F=(x_1,\ldots,x_r)\cap\Lambda^qW.
\tag{6}
$$

Every coefficient in $\mathcal A_F$ annihilates $c$ literally. Thus $d_\eta$ and $cd_\eta$ depend only on $\eta$ modulo $\mathcal A_F$. Choosing the complementary monomials gives

$$
\mathcal C/\mathcal A_F
\cong\bigoplus_{J\subseteq\{1,\ldots,r\}}
y_J\Lambda^{q-|J|}U.
\tag{7}
$$

All these are components of the same actual coefficient. No copy of $\eta$ is replaced by an independent parameter.

## Gradient branch

The symplectic torus gives $c$ weight $+1$ on each of the first $r$ pairs. A nonzero coefficient pairing in its diagonal quadric therefore requires both coefficient arguments to have weight $-1$ on every such pair. Consequently the quadric is supported only on

$$
y_1\cdots y_r\,\Lambda^{q-r}U.
\tag{8}
$$

Decompose its remaining factor as $L_U^\ell\beta$, with $\beta\in P_U^{q-r-2\ell}$. The $F$ and $U$ Lefschetz strings have lengths $2a+1$ and $p+1+2\ell$. For $0\le\ell<a$, the endpoint coefficient of the actual inverse is, up to a fixed nonzero normalization,

$$
(-1)^{a+\ell+1}
\frac{D_{a+\ell+1}(p,a-\ell-1)}
{D_{a+\ell+2}(p,a-\ell)}\ne0.
\tag{9}
$$

Here $D_m(p,k)$ is the positive binomial Toeplitz determinant proved in [the primitive-tail note](secondary-primitive-tail-nondegeneracy.md#inverse-endpoint-coefficient). Equation (9) follows from the same comparison of coefficients, now with source polynomial degree $a+\ell+1$ and Toeplitz parameter $a-\ell$.

The resulting form on each displayed primitive representation is a nonzero multiple of its nondegenerate primitive pairing. Distinct $\ell$ have distinct primitive degrees, so their pairings vanish by symplectic equivariance. When $\ell\ge a$, the actual inverse is

$$
(L^p)^{-1}\bigl[(y_1\cdots y_r)fL_U^{p-a+\ell}\beta\bigr]
=(y_1\cdots y_r)fL_U^{\ell-a}\beta.
$$

Its product with $c$ is zero. Thus exactly the components $0\le\ell<a$ contribute to the gradient rank. This proves the codimension $R_a$ in (3), including its binomial expression.

## Factor-divisible branch

Consider one term $y_JL_U^\ell\beta$ of (7), with $j=|J|$ and
$\beta\in P_U^{q-j-2\ell}$. Multiplication by $c$ gives, up to sign,

$$
fy_JL_U^{p-a+\ell}\beta.
\tag{10}
$$

The $U$ string of $\beta$ has length

$$
\frac M2-(q-j-2\ell)=p-2a+j+2\ell.
\tag{11}
$$

There are three possibilities.

* If $\ell<a-j$, (10) vanishes by (11), so its output is zero.
* If $\ell\ge a$, its actual inverse is $fy_JL_U^{\ell-a}\beta$, which is divisible by $f$.
* If $\max(0,a-j)\le\ell<a$, (10) is nonzero and has no $f$-divisible inverse. Indeed, its $F$ torus weight forces such an inverse to have the form $fy_J\gamma$ with $\gamma\in\Lambda U$. On this subspace $L^p$ acts as $L_U^p$. Preservation of the primitive $U$ type would require the negative power $L_U^{\ell-a}\beta$, which is impossible.

The coefficient decomposition (7), followed by the primitive $U$ decomposition, makes these conditions independent. For a fixed $j$ there are $\binom rj$ choices of $J$. Exactly the third case must therefore vanish, proving the formula $C_a$ in (3).

Since $c$ and every $f$-divisible output share the exterior factor $f$, one has $\mathcal D_f\subseteq\{cd_\eta=0\}$. Hence its additional codimension inside the gradient kernel is exactly $C_a-R_a$. This also explains directly why the $j=r$ summand in $C_a$ is $R_a$.

## Actual free equation

Work first on the complementary branch $d_\eta\notin(f)$. The exterior identity
$\bigcap_i\operatorname{Ann}(x_i)=(f)$ gives an index $i$ with $x_id_\eta\ne0$. Keeping the quotient (7) fixed leaves $d_\eta$ and the gradient condition fixed while allowing the coefficient to vary by every element of $\mathcal A_F$.

The equation $\eta d_\eta=0$ is affine linear on this free fiber. Restrict its linear part to $x_i\Lambda^{q-1}W\subseteq\mathcal A_F$. Its image is that of multiplication by the nonzero $(q+2)$-form $x_id_\eta$ on $\Lambda^{q-1}W$, and therefore has rank at least

$$
\binom{N-(q+2)}{q-1}=R_q^{\mathrm{free}}.
\tag{12}
$$

For this elementary exterior bound, choose a nonzero leading coordinate monomial of the form and multiply by coordinate monomials on its complement; their distinct leading products are independent.

The gradient kernel in the quotient (7) has codimension $R_a$, since the entire free space $\mathcal A_F$ already lies in it. Over its non-divisible-output branch, every nonempty affine solution fiber loses at least the additional $R_q^{\mathrm{free}}$ dimensions in (12). Thus this part of the joint locus has codimension at least $R_a+R_q^{\mathrm{free}}$ in $\mathcal C$.

On the divisible-output branch, ignoring the remaining cycle equation already gives codimension $C_a$. Taking the union of the two branches proves (4). Finally, the $j=r-1$, $\ell=0$ terms in (3) give

$$
C_a-R_a\ge r\dim P_U^{q-r+1}>0.
\tag{13}
$$

The primitive degree is valid because $M/2-(q-r+1)=p$. Equations (4) and (13) prove (5).

## Scope

The additive estimate comes from quotienting by a genuine coefficient annihilator of the fixed source. On each quotient fiber the output is fixed, so the free cycle equations can be counted without dropping the already imposed gradient condition. The exceptional branch is kept explicitly and measured by $C_a$.

For $q\ge21$, every source (1) lies in a family already excluded generically by [common-isotropic-factor-exclusion.md](common-isotropic-factor-exclusion.md): split its $2a+1$ isotropic factors into $a+2$ fixed factors and $a-1$ residual factors at height $p-a$. The present result supplies a quantitative joint-locus calculation for future local incidence arguments, rather than enlarging that generic exclusion. It does not apply to arbitrary sources in the severe dual-rank cone, which can lack the required factor geometry.
