# Harmonic restriction of a primitive paired kernel

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform kernel bound and a restriction on the harmonic support of every surviving kernel vector are proved inside the primitive paired coefficient family. In particular, its generic kernel contains no nonzero $L$-divisible reduced source, and for $s\ge5$ it also contains no nonzero pure highest-primitive source. The possible cancellation between these source pieces remains unresolved. The argument is complete below and awaits independent review.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank calculation is used. This applies the existing invariant incidence argument to the single irreducible coefficient space used by the [primitive paired constant witness](20261027-primitive-paired-constant-witness.md).

## Statement

Put

$$
p=s+1\ge2,\qquad n=3p,\qquad
T=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad L=\sum_i z_i,
$$

and let $\mathcal P_j=\ker(\Lambda:T_j\to T_{j-1})$ denote Boolean harmonics. The coefficient is restricted to $\alpha\in\mathcal P_p$. The actual paired primitive map is

$$
C_\alpha:
B=T_{p-1}/\mathbb CL^{p-1}
\longrightarrow\mathcal P_{p+1},
\tag{1}
$$

where the primitive target has been identified with its Lefschetz image in degree $2p-1$.

Write

$$
\begin{aligned}
a&=\dim\mathcal P_p,\qquad c=\dim\mathcal P_{p+1},\\
b&=\dim B=\binom{3p}{p-1}-1,\qquad
\kappa=\frac{ac}{a+c}.
\end{aligned}
\tag{2}
$$

There is one nonempty coefficient open with the following properties.

* For every subset $J\subseteq\{1,\ldots,p-1\}$ such that

    $$
    \dim U_J\le\kappa,\qquad
    U_J=\bigoplus_{j\in J}L^{p-1-j}\mathcal P_j\subset B,
    \tag{3}
    $$

    the restriction $C_\alpha|_{U_J}$ is injective.

* The full paired kernel satisfies

    $$
    \boxed{
    \dim\ker C_\alpha
    \le\left\lfloor
    \frac{p^3+2p+1}{p^2(3p+1)}\binom{3p}{p-1}-1
    \right\rfloor.
    }
    \tag{4}
    $$

The same open can be intersected with the established nonzero-singleton injection open in $\mathcal P_p$. On that intersection, (4) also bounds the entire reduced exterior primitive kernel: every kernel vector is paired.

## Irreducible coefficient tensor

The tensor dual to (1) is the actual product

$$
(\alpha,u,h)\longmapsto\operatorname{top}_T(\alpha u h),
\qquad
\alpha\in\mathcal P_p,\quad u\in B,\quad h\in\mathcal P_{p+1}.
\tag{5}
$$

It vanishes on the removed scalar source because $L^{p-1}\mathcal P_{p+1}=0$. The symmetric-group modules $\mathcal P_p$ and $\mathcal P_{p+1}$ are irreducible, while

$$
B=\bigoplus_{j=1}^{p-1}L^{p-1-j}\mathcal P_j
\tag{6}
$$

is multiplicity-free.

Every summand in (6) couples nontrivially in (5). Indeed, the primitive degrees are $p,j,p+1$, so their triangle inequality is $j\ge1$, and their sum is at most $3p$. The disjoint two-variable and three-variable harmonic-block construction in the [paired stabilization theorem](20261027-diagonal-paired-stabilization.md#actual-tensor) applies. It produces a nonzero product on exactly $2p+j+1$ variables, and the remaining $p-1-j$ variables are supplied by the source power of $L$. This proves activity for every $1\le j\le p-1$, including both parities.

For any $U_J$ in (3), let $m=\dim U_J$. Rescale the invariant Hermitian metric on each of its nonzero source Gram blocks to make its source Gram operator the identity. Irreducibility of the two other slots and the total trace then give

$$
\boxed{
G_{U_J}=I,
\qquad G_{\mathcal P_p}=\frac maI,
\qquad G_{\mathcal P_{p+1}}=\frac mcI.
}
\tag{7}
$$

No independent coefficient copies are introduced: all source summands still use the same $\alpha$ in the single space $\mathcal P_p$.

## Incidence consequence

Let $Y$ be a smooth conic rank stratum in $U_J$ for the coefficient-to-target map of (5), and let its rank be $r$. Differentiating a local coefficient-kernel section and using the three commuting slot projections, as in the cited paired stabilization argument, gives

$$
\dim Y\le\left(\frac ma+\frac mc\right)r
=\frac m\kappa r.
\tag{8}
$$

If $m\le\kappa$, projectivization makes the source-stratum dimension at most $r-1$. Vanishing at a fixed nonzero source imposes $r$ independent coefficient conditions. Its incidence therefore has dimension strictly below the coefficient dimension. A finite rank stratification and proper projection over the projective source prove generic injection on $U_J$. Intersecting the finitely many resulting nonempty opens proves the simultaneous assertion (3).

Apply the same argument to the whole source $B$. If its generic kernel has dimension $k>0$, use the incidence component coming from the projectivized generic kernel bundle. If $r$ is the generic coefficient-to-target rank at its source projection, the two dimension bounds give

$$
k\le\min\left\{b-r,\left(\frac b\kappa-1\right)r\right\}
\le b-\kappa.
\tag{9}
$$

This is the generic-kernel incidence refinement already proved in [paired stabilization](20261027-diagonal-paired-stabilization.md#critical-kernel-bound), now with the smaller irreducible coefficient slot. It does not assume that every incidence component dominates coefficient space.

Let $Q=\binom{3p}{p-1}$. Adjacent-binomial ratios give

$$
a=Q\frac{p+1}{p},\qquad
c=Q\frac{(2p+1)(p-1)}{p(p+1)},\qquad
\kappa=Q\frac{(2p+1)(p^2-1)}{p^2(3p+1)}.
\tag{10}
$$

Thus

$$
b-\kappa
=Q\frac{p^3+2p+1}{p^2(3p+1)}-1,
\tag{11}
$$

proving (4). This quantity is positive: its coefficient of $Q$ exceeds $1/4$, and $Q\ge3p\ge6$. Asymptotically the bound is $(1/3+O(p^{-1}))Q$; it is a bound within the primitive paired family, not an improvement over the stronger bound available in the unrestricted diagonal coefficient space.

## Source consequence

First take the entire $L$-divisible prefix

$$
U_{\rm low}=LT_{p-2}/\mathbb CL^{p-1}
=\bigoplus_{j=1}^{p-2}L^{p-1-j}\mathcal P_j.
$$

Its dimension is $\binom{3p}{p-2}-1$. It is strictly smaller than $\kappa$ for every $p\ge2$. In fact

$$
\frac{\kappa}{Q}-\frac{p-1}{2(p+1)}
=\frac{(p-1)(p^3+9p^2+8p+2)}
{2p^2(3p+1)(p+1)}>0.
\tag{12}
$$

Consequently

$$
\boxed{\ker C_\alpha\cap
\left(LT_{p-2}/\mathbb CL^{p-1}\right)=0}
\tag{13}
$$

for generic primitive paired $\alpha$. Projection of its kernel onto the highest source harmonic $\mathcal P_{p-1}$ is therefore injective.

For the highest summand itself,

$$
\dim\mathcal P_{p-1}=Q\frac{p+3}{2(p+1)}.
$$

The numerator of the difference between $\kappa/Q$ and this ratio, after multiplication by the positive denominator $2p^2(3p+1)(p+1)$, is

$$
\begin{aligned}
p^4-4p^3-5p^2-6p-2
={}&(p-6)^4+20(p-6)^3\\
&+139(p-6)^2+366(p-6)+214.
\end{aligned}
\tag{14}
$$

It is positive for every $p\ge6$. Hence

$$
\boxed{\ker C_\alpha\cap\mathcal P_{p-1}=0
\qquad(p\ge6, \text{equivalently }s\ge5).}
\tag{15}
$$

In this range a nonzero surviving kernel vector must have both a nonzero highest primitive part and a nonzero $L$-divisible part. Both coordinate projections are injective on the kernel. More generally, (3) says that the sum of the dimensions of the harmonic summands actually supporting a nonzero kernel vector must exceed $\kappa$.

## Remaining cancellation

Equations (13) and (15) give injection on two complementary source pieces, using the same generic coefficient open. They do not show that their images in $\mathcal P_{p+1}$ are disjoint. A remaining kernel would identify a highest-primitive image with an image from the $L$-divisible prefix.

The nonzero-singleton theorem and the compact paired constant detector can hold simultaneously with all conclusions here, because they use nonempty opens in the same primitive paired coefficient space. The missing disjointness of the paired images is still needed for full $C_\alpha$ injection. No forced-kernel or RC conclusion is added by this note alone.
