# Actual low-Jacobian-rank obstruction

Date: 2026-10-25. Author: Lacia research team. Status: a uniform exceptional family and an exact slice identity, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [second-variation condition](secondary-kernel-second-variation.md) is stronger than square-zero and carrier exclusions. Nevertheless, the literal secondary equations, the required lower gap, the line and three-plane exclusions after boundary changes, and that Jacobian rank inequality can all hold on a proper coefficient family. The construction below also avoids the product-output branch $d\in c\Lambda^5W$. It shows why a proof must control the coefficient projection of the low-rank incidence, rather than seek a pointwise contradiction from these listed necessary conditions alone.

## Statement

Let $q=2s+3\ge83$ be odd, let $N=3q-3$, and put $E=\Lambda W$ for $\dim W=N$. Fix a symplectic two-form $X$, and set

$$
H=X^{s-1}.
$$

Choose two disjoint three-dimensional coordinate subspaces $A_1,A_2\subset W$, with nonzero volumes $a_1,a_2$, and put

$$
a=a_1+a_2,\qquad c=aX^{s-2}.
\tag{1}
$$

There is a nonempty open of odd forms $b\in E^{q-2}$ such that

$$
\eta=-Xb,\qquad d=ab
\tag{2}
$$

has all of the following properties.

* The actual middle map $H:E^{q+1}\to E^{2q-4}$ is an isomorphism, and $\eta:E^{q-4}\to E^{2q-4}$ is injective.
* The literal equations $Hd=\eta c$, $\eta d=0$, $cd=0$, and $d^2=0$ hold.
* The source is not forced: $c\notin HW$. Every output representative $d+\eta v$ has no linear factor and belongs to no $(S)^2$ with $\dim S=3$.
* No representative is a source multiple: $d+\eta v\notin(c+Hv)E^5$ for every $v\in W$. Consequently $\eta\notin HE^5$.
* For the actual coefficient slice

$$
\Sigma_{c,d}(\theta,\Phi)
=(\theta d,\theta c-\Phi d),
\qquad
(\theta,\Phi)\in E^q\oplus E^{q-5},
\tag{3}
$$

one has

$$
\boxed{
\operatorname{rank}\Sigma_{c,d}
<\frac12\binom N{q+1}.
}
\tag{4}
$$

In particular, (4) satisfies every rank threshold

$$
\operatorname{rank}\Sigma_{c,d}
\le
\left\lfloor
\frac{\binom N{q+1}+\binom N{q-4}-h}{2}
\right\rfloor
\qquad
\left(0\le h\le\binom N{q-4}\right).
\tag{5}
$$

The construction is not a generic counterexample. Its coefficients lie in the proper linear subspace $XE^{q-2}\subset E^q$. The slice bound is for the displayed pair $(c,d)$; no full-radical second-variation identity is asserted. Nor does the construction establish the higher Schur identities, carrier avoidance after arbitrary additions from $cE^5$, or membership in the maximum-rank open of the full actual $(H,\eta)$ family.

## Literal equation and nonboundary source

The form $a$ is odd, as is $b$. Even powers of $X$ commute with both. Thus

$$
\eta c
=-Xb\,aX^{s-2}
=X^{s-1}ab
=Hd,
$$

while

$$
\eta d=-Xb\,ab=0,\qquad
cd=aX^{s-2}ab=0,\qquad
d^2=(ab)^2=0.
\tag{6}
$$

The map $X^{s-2}:E^3\to E^{q-4}$ is injective by hard Lefschetz. If $c=Hv$, it would give $a=Xv$. But $Xv$ has the linear factor $v$, whereas $a_1+a_2$ has no linear factor. For example, splitting $A_1\oplus A_2$ separates the two cross-bidegrees of $va$, and vectors outside this six-dimensional support cannot annihilate $a$. Hence $c\notin HW$.

More generally, for every $b$ the entire space

$$
X^{s-2}E^3
\subseteq
\ker(\eta H^{-1}\eta)
\qquad(\eta=-Xb)
\tag{7}
$$

is present. Formula (7) describes a special coefficient stratum, not the generic secondary radical.

## Required lower gap

Put $r=q-2$. The [quadratically divisible-cycle theorem](quadratic-divisible-cycle-exclusion.md#statement), applied with interaction degree $r$, gives a coefficient $\beta_0$ on a symplectic space $W_0$ of dimension $3r-1$ such that

$$
\beta_0X_0:\Lambda^{r-2}W_0
\hookrightarrow\Lambda^{2r}W_0.
\tag{8}
$$

It also injects in every smaller source degree: a nonzero lower-degree annihilator could be multiplied to a nonzero annihilator in degree $r-2$.

Our space has dimension $3r+3$. Choose a symplectic orthogonal splitting

$$
W=W_0\oplus U,\qquad \dim U=4,\qquad X=X_0+X_U,
$$

and extend $\beta_0$ by zero. If a nonzero $u\in\Lambda^{r-2}W$ were killed by $X\beta_0$, take its least nonzero $U$-degree. The corresponding product component is $\beta_0X_0$ times that source component; the term involving $X_U$ has higher $U$-degree. Equation (8), including its smaller-degree consequence, gives a contradiction.

Thus $b=\beta_0$ witnesses injectivity of $Xb$ on $E^{q-4}=E^{r-2}$. This is a rank-open condition in the full irreducible coefficient space $E^{q-2}$, so it holds for generic $b$. No claim that $Xb$ is generic in $E^q$ is made.

## Output carrier avoidance after every boundary change

The representatives have the exact form

$$
c+Hv=X^{s-2}g_v,\qquad
d+\eta v=g_vb,\qquad
g_v=a+Xv.
\tag{9}
$$

We first show that every $g_v$ has no linear factor and belongs to no square of a three-plane ideal.

The cubic $a$ itself has neither property. To check the three-plane claim uniformly, use the diagonal torus with determinant one on $A_1,A_2$ and arbitrary diagonal action on the remaining coordinates. It fixes $a$ and has a one-parameter subgroup with distinct coordinate weights. Any putative three-plane carrier degenerates to a coordinate three-plane. Each of the two disjoint volume monomials would need at least two of its coordinates, requiring at least four carrier coordinates. A coordinate line similarly cannot divide both monomials.

For the translates, use the elementary support estimate

$$
\dim\operatorname{supp}(Yw)\ge\operatorname{rank}Y-1
\tag{10}
$$

for a two-form $Y$ and a vector $w\ne0$, whenever $\operatorname{rank}Y>2$. Indeed, split off $w$; the remaining two-form has rank at least $\operatorname{rank}Y-2$, and its product with $w$ has that support together with the line $w$.

If $g_v$ had a linear factor $x$, reduction modulo $x$ would give $\bar a=-\bar X\bar v$. The projected two-form has rank $N-2$. If $\bar v\ne0$, (10) gives support dimension at least $N-3>6$, whereas $\bar a$ has support dimension at most six. Thus $v$ is proportional to $x$, which would make $a$ itself divisible by $x$, a contradiction.

If $g_v\in(S)^2$ for a three-plane $S$ and $v\ne0$, choose a two-plane $L\subset S$ not containing $v$. Reduction modulo $L$ gives $\bar a=-\bar X\bar v$, now with $\operatorname{rank}\bar X\ge N-4$. Equation (10) gives support at least $N-5>6$, another contradiction. The case $v=0$ was handled above.

The lower-gap condition already proved implies that $b$ is injective in degree four: if $bu=0$, then $Xbu=0$. Therefore a factor $x$ of $g_vb$ would imply $b(xg_v)=0$, hence $xg_v=0$, which is impossible.

There is also a nonempty full $b$-open on which every two-plane quotient of $b$ is injective in degree three. Apply the [physical quotient staircase](exact-staircase-threshold.md#physical-space-threshold) with interaction degree $r=q-2$ on our space of dimension $3r+3$, and use its larger-quotient consequence. The relevant source degree is three, and every two-plane quotient retains $3r+1\ge r+7$ dimensions.

On this open, if $g_vb\in(S)^2$, then reduction modulo every two-plane $L\subset S$ gives $\bar g_v\bar b=0$, forcing $\bar g_v=0$. The intersection of these linear ideals is $(S)^2$: in the carrier-degree decomposition, vanishing on every one-dimensional quotient of $S$ removes both the degree-zero and degree-one parts. Hence $g_v\in(S)^2$, a contradiction. This proves output carrier avoidance for every boundary representative simultaneously.

## Source-product avoidance after every boundary change

Put

$$
G=\mathbb Ca+XW\subset E^3,\qquad \dim G=N+1.
$$

For every nonzero cubic $g$, actual multiplication satisfies

$$
\operatorname{rank}(g:E^{q-2}\to E^{q+1})
\ge R:=\binom{N-3}{q-2}.
\tag{11}
$$

A nonzero leading monomial of $g$ gives this many independent products with complementary monomials.

For fixed $[g]\in\mathbb P(G)$ and $\xi\in E^5$, the equation

$$
gb=gX^{s-2}\xi
$$

therefore imposes at least $R$ linear conditions on $b$. Its parameter cost is at most $N+\binom N5$. In the stated range,

$$
R\ge\binom{N-3}{7}
\ge\frac{(N/2)^7}{7!}
>2\binom N5
\ge N+\binom N5.
\tag{12}
$$

Here $N\ge246$, binomial unimodality applies, and the strict inequality follows from $N^2>10752=2^8\cdot42$. Thus the bad incidence has projection with proper closure. Generic $b$ satisfies

$$
gb\notin gX^{s-2}E^5
\qquad\text{for every }0\ne g\in G.
\tag{13}
$$

All these nonempty opens meet the lower-gap and quotient opens. Taking $g=g_v$ proves the asserted representative-level product exclusion. Finally, if $\eta=H\xi$, then $Hd=\eta c=H\xi c$ and the middle isomorphism force $d=-c\xi$, contrary to (13).

## Uniform coefficient-slice kernel

Set

$$
M=\binom Nq,\qquad P=\binom N{q-5},\qquad
A=\binom N{q+1},\qquad B=\binom N{q-4}.
$$

Both $c$ and $d$ have the common odd factor $a$. Therefore

$$
(aE^{q-3},0)\subseteq\ker\Sigma_{c,d}.
\tag{14}
$$

This is an actual exterior subspace, independent of any generic-matrix model.

On the six-dimensional support of $a=a_1+a_2$, multiplication by $a$ has ranks $1,6,6,1$ in source degrees $0,1,2,3$, and rank zero in larger degrees. The two pure-block summands give the middle ranks; the mixed-block summands vanish. Tensoring with the exterior algebra of the complementary $N-6$ coordinates gives

$$
\dim aE^{q-3}
=
\binom{N-6}{q-3}
+6\binom{N-6}{q-4}
+6\binom{N-6}{q-5}
+\binom{N-6}{q-6}.
\tag{15}
$$

For $N=3q-3$, factorial cancellation yields

$$
\dim aE^{q-3}
=\tau_qM,\qquad
\tau_q=
\frac{q(5q^2-22q+23)}
{3(3q-7)(3q-5)(3q-4)}.
\tag{16}
$$

This ratio satisfies $\tau_q>5/81$ for every $q\ge5$: the numerator after clearing the positive denominator of $\tau_q-5/81$ is a positive multiple of

$$
63q^2-312q+350
=63(q-5)^2+318(q-5)+365.
\tag{17}
$$

The adjacent-binomial identities from the second-variation note give

$$
\frac AM=2-\frac5{q+1},\qquad
\frac PM<\frac1{32}.
\tag{18}
$$

For $q\ge83$,

$$
\frac1{32}+\frac5{2(q+1)}<\frac5{81}<\tau_q.
\tag{19}
$$

For example, clearing the positive denominator in the first inequality leaves $158(q-83)+312>0$. Combining (14)--(19),

$$
\begin{aligned}
\operatorname{rank}\Sigma_{c,d}
&\le M+P-\tau_qM
\\
&<M-\frac{5M}{2(q+1)}
=\frac A2.
\end{aligned}
\tag{20}
$$

Since $A/2\le(A+B-h)/2$ for every $h\le B$, this proves (4)--(5), including the integer floor formulation.

## Exact compression for a different product branch

There is a useful separate identity for the already distinguished branch $d=c\xi$, where $\xi\in E^5$ is odd. For every odd $c\in E^{q-4}$,

$$
\boxed{
\ker\Sigma_{c,c\xi}
=
\{(\psi-\Phi\xi,\Phi):
\psi\in\operatorname{Ann}(c)^q,\quad
\Phi\in E^{q-5}\}.
}
\tag{21}
$$

Indeed, the second coefficient equation is

$$
(\theta+\Phi\xi)c=0,
$$

and then the first is automatic because $\xi^2=0$. Consequently

$$
\boxed{
\operatorname{rank}\Sigma_{c,c\xi}
=\operatorname{rank}(c:E^q\to E^{2q-4}).
}
\tag{22}
$$

This compression explains one mechanism for low Jacobian rank, but it does not apply to the nongauge outputs in the theorem, which satisfy $d\notin cE^5$. The separate [gauge-saturation argument](secondary-gauge-saturation-exclusion.md) excludes this product branch on its own generic coefficient open.

## Consequence and limit

The constructed pairs satisfy the required lower gap, all four literal product and secondary equations, the line and three-plane output exclusions, exclusion of $d\in cE^5$, and the actual coefficient-slice rank threshold. Hence none of these conditions, even taken together pointwise, forces the desired lower rank contradiction.

The coefficient location is explicit: $\eta\in XE^{q-2}$, a proper linear subspace of $E^q$ for fixed $X$. Even after allowing $X$ to vary, the coefficient image has dimension at most

$$
\binom N2+\binom N{q-2},
\qquad
\frac{\binom N{q-2}}{M}
=\frac{q}{2(2q-1)}.
\tag{23}
$$

Its codimension is therefore at least $M-\binom N{q-2}-\binom N2$, which is positive throughout the stated range and asymptotically $3M/4$. The example does not obstruct eliminating the incidence over generic full coefficients. Rather, it exhibits a concrete low-rank stratum that an incidence proof must separate from the generic parameter space. It supplies no generic extra secondary kernel and no RC counterexample.
