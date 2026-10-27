# Matching row of the projected-power multiplier

Date: 2026-10-27. Author: Lacia research team.

Status: the entries of the actual projected-power multiplier admit an exact finite matching-sum formula. For every $p\ge3$, one entry in the standard matching and monomial bases changes sign inside the strictly ordered real chamber. Thus fixed signs on those rows and columns cannot turn this matrix into an entrywise nonnegative matrix throughout that chamber. This does not decide the determinant scalar or rule out another basis, a configuration-dependent transformation, or a different positivity argument.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The notation and unresolved determinant scalar are those of the [projected-power note](20261027-projected-power-vandermonde.md).

## Exact row

Put $m=3p-1$ and

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
V=P_p(T),\qquad
h(a)=\pi_p\left(\sum_i a_i z_i\right)^p.
$$

Here $P_p$ is the kernel of Boolean lowering, and $\pi_p$ is orthogonal projection for the coefficient inner product. Let $S$ denote monomial complementation, and let $\operatorname{top}$ extract the coefficient of $z_1\cdots z_m$.

Choose a matching $\mathcal M$ of $p$ disjoint pairs, orient each pair $(i,j)$, and write

$$
g_{\mathcal M}=\prod_{(i,j)\in\mathcal M}(z_i-z_j)\in V.
$$

Its unmatched set $U$ has size $p-1$. For a monomial row $z_R$, where $|R|=p-1$, the reproducing identity gives

$$
\operatorname{top}\bigl(z_Rh(a)g_{\mathcal M}\bigr)
=p!\,\bigl[\pi_pS(z_Rg_{\mathcal M})\bigr](a).
\tag{1}
$$

If $R$ contains both endpoints of any matched pair, this entry vanishes. Otherwise let $r$ be the number of pairs hit by $R$, let $\mathcal M_0$ be the unhit matching, and put

$$
K=U\setminus R,\qquad
J=[m]\setminus\bigcup_{e\in\mathcal M_0}e.
$$

Then $|K|=r$ and $|J|=p+2r-1$. Complementation gives, for an orientation sign $\varepsilon\in\{1,-1\}$,

$$
S(z_Rg_{\mathcal M})=\varepsilon g_{\mathcal M_0}z_K.
\tag{2}
$$

Each unhit difference is a middle primitive on its two-variable block: both raising and lowering kill it. The tensor product of these one-dimensional blocks is therefore a reducing subspace for the global raising and lowering operators. Consequently

$$
\pi_p\bigl(g_{\mathcal M_0}z_K\bigr)
=g_{\mathcal M_0}\,\pi_r^J(z_K),
\tag{3}
$$

where $\pi_r^J$ is primitive projection in the Boolean algebra on $J$.

The remaining projection is explicitly

$$
\boxed{
\pi_r^J(z_K)
=\frac{p!}{(p+r)!}
\sum_{\substack{\phi:K\hookrightarrow J\setminus K}}
\prod_{k\in K}(z_k-z_{\phi(k)}).
}
\tag{4}
$$

To prove (4), both sides are invariant under permutations within $K$ and within $J\setminus K$. The invariant primitive subspace in degree $r$ is one-dimensional: the invariant algebra is the tensor product of the two Lefschetz strings of lengths $r+1$ and $|J\setminus K|+1$, whose degree-$r$ primitive component has multiplicity one. Every summand on the right is primitive, since its differences have disjoint support. The coefficient of $z_K$ in their sum is

$$
(|J|-r)_r=\frac{(p+r-1)!}{(p-1)!}.
$$

On the other hand, permutation symmetry and the trace of the projection give

$$
[z_K]\pi_r^J(z_K)
=\frac{\dim P_r(T_J)}{\dim (T_J)_r}
=\frac{p}{p+r}.
$$

These two coefficients give precisely the factor in (4). The convention for $r=0$ is the empty matching sum $1$.

Combining (1)--(4) yields the actual matrix entry

$$
\boxed{
\operatorname{top}\bigl(z_Rh(a)g_{\mathcal M}\bigr)
=\varepsilon\frac{(p!)^2}{(p+r)!}
\prod_{(i,j)\in\mathcal M_0}(a_i-a_j)
\sum_{\phi:K\hookrightarrow J\setminus K}
\prod_{k\in K}(a_k-a_{\phi(k)}).
}
\tag{5}
$$

This includes the terms lost by replacing the primitive projection with a highest-derivative approximation. Formula (5) is an exact row expression, not an inversion or a nonvanishing theorem for the full determinant.

## Sign change in the ordered chamber

Suppose $p\ge3$. Use the standard matching column

$$
g=\prod_{j=1}^p(z_{2j-1}-z_{2j}),\qquad
U=\{2p+1,\ldots,3p-1\}.
$$

Set $k=2p+1$ and choose

$$
R=\{1\}\cup\bigl(U\setminus\{k\}\bigr).
$$

This row has $r=1$. Formula (5) specializes to

$$
\boxed{
\operatorname{top}\bigl(z_Rh(a)g\bigr)
=\frac{(-1)^p p!}{p+1}
\prod_{j=2}^p(a_{2j-1}-a_{2j})
\left(pa_k-a_1-a_2-\sum_{u\in U\setminus\{k\}}a_u\right).
}
\tag{6}
$$

On the chamber $a_1<\cdots<a_m$, the product of pair differences is nonzero with fixed sign. The last parenthesis takes both signs. For a positive value, take $a_i=i$ for $i\le2p$, take $a_k=2p+1$, and choose all remaining unmatched weights increasingly inside $(a_k,a_k+1)$. The parenthesis is then greater than $3p+1$. Keeping every other weight fixed and sending the last unmatched weight to $+\infty$ makes it negative. Such a last weight exists because $p\ge3$.

Thus this single actual entry changes sign while all weights remain distinct and ordered. Multiplying any fixed collection of rows and columns by signs preserves that sign change. In particular, the standard matching and monomial matrix has no entrywise nonnegative normalization by fixed row and column signs valid throughout the chamber.

The result only excludes this specific entrywise positivity route. It neither proves $c_p=0$ nor proves $c_p\ne0$ in the Vandermonde determinant formula.
