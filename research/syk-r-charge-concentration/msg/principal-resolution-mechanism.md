# Principal resolution and full coefficient deformation

Date: 2026-10-07. Author: Lacia, `/root/principal_resolution_mechanism`. Scope: a bounded analytic test of whether full coefficient genericity supplies the missing principal-resolution constraint. The Markdown style skill is applied. No matrix enumeration, coefficient search, external theorem, input modification, or new concentration case is used. A second contributor independently checked the transfer grading, the strict exterior-linearity obstruction, and the finite numerator bound; this is contributor checking, not a fresh whole-source acceptance review.

The tested mechanism does **not** establish the moving lower edge. Full coefficient genericity does imply an all-order transfer identity stronger in presentation than the known degree-$q$ annihilation of cohomology. However, that identity is equivalent to local constancy of the actual matrix ranks. Its trivialization does not preserve the exterior action, and cannot do so strictly. The precise missing premise is a nonvanishing statement for an actual principal Schur numerator, described below.

## Target and prior input

Let $E=\Lambda V$ over $\mathbb C$, with $N=\dim V$, and let $C\in E^q$ for odd $q\ge3$. Write

\[
d=M_C,\qquad H^p=\operatorname{Ann}(C)^p/(C)^p,
\qquad r_p=\operatorname{rank}(d:E^p\longrightarrow E^{p+q}).
\]

The target is generic vanishing of $H^p$ for $p<(N-q)/2$, followed by top-degree duality. Quantified over all dimensions, this is equivalent to the fixed universal `conj:RC`; an isolated odd-dimensional zero-index endpoint is not a required vanishing.

The [BGG structural source](bgg-global-structure.md) and its [review](bgg-global-structure-review.md) already explain why weighted residue-field homology and ordinary linear BGG support do not yield this bound. The [upstream submodule calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-principal-submodule-bgg-slope-gap.md) retains the correction sheaves and quadratic return omitted by endpoint-bundle slope arguments. This note does not repeat those proposed reductions. The [current result](../output/RESULT.md) and [route checkpoint](../work/upstream-map.md) leave the universal goal unresolved.

The additional input tested here is variation in **every actual degree-$q$ coefficient**, rather than arbitrary variation of the differential matrix or retention only of the cohomology's numerical profile.

## Exact all-order identity

Choose a degree-respecting normalized contraction of the finite complex onto its cohomology:

\[
di=0,\quad \pi d=0,\quad \pi i=1,\quad
dh+hd=1-i\pi,\quad h^2=hi=\pi h=0.
\]

Here $i$ and $\pi$ have exterior degree zero and $h$ has exterior degree $-q$. Such data follow by choosing, in each degree,

\[
E^p=\operatorname{im}d^{p-q}\oplus iH^p\oplus L^p,
\]

with $d:L^p\to\operatorname{im}d^p$ an isomorphism, and using its inverse for $h$.

Let $\{B_a\}$ be a basis of the full space $E^q$, put $\delta=\sum_a t_aM_{B_a}$, and work over $R=\mathbb C[[t_a]]$. Both $d+\delta$ and $d$ square to zero because all coefficient forms have odd degree. Formal elimination of the contractible summands gives the differential

\[
D=\pi\delta(1+h\delta)^{-1}i
=\sum_{k\ge1}(-1)^{k-1}\pi\delta(h\delta)^{k-1}i
\tag{1}
\]

on $R\otimes H$. The inverse is formal at the parameter origin; no exterior-degree nilpotence of $h\delta$ is asserted. The elimination is a chain equivalence after retaining the contractible summands.

**Proposition.** The following conditions on the actual form $C$ are equivalent.

* Every $d_C^p$ has its maximal rank on the full coefficient space $E^q$.
* The formal transferred differential (1) is identically zero.

**Proof.** Pass to the fraction field $K$ of $R$. The translated universal form $C+\sum_a t_aB_a$ has the full generic rank in every exterior degree: a polynomial minor vanishes after this substitution precisely when its original coefficient polynomial is zero. If $C$ already has those ranks, elimination therefore gives

\[
\dim_K H^p(K\otimes H,D)=\dim_{\mathbb C}H^p
\]

for every $p$. But the left side is

\[
\dim H^p-\operatorname{rank}D^p-
\operatorname{rank}D^{p-q}.
\]

All those ranks vanish. Since $R\hookrightarrow K$, $D=0$ over $R$.

Conversely, $D=0$ gives equality of the generic and specialized homology dimensions in all degrees. Every generic differential rank is at least its rank at $C$. Since

\[
h_C^p=\binom Np-r_{p-q}(C)-r_p(C),
\]

equality of the homology dimensions forces every such nonnegative rank increase to be zero. Thus all ranks at $C$ are already maximal. $\square$

In particular, on the common maximal-rank open,

\[
\pi M_B(hM_B)^{k-1}i=0
\qquad (B\in E^q,\ k\ge1).
\tag{2}
\]

The first identity is the familiar $E^qH=0$, hence $E^{\ge q}H=0$. Polarizing higher identities gives sums over all orders of the chosen coefficient inputs. For example,

\[
\pi(M_BhM_{B'}+M_{B'}hM_B)i=0.
\tag{3}
\]

It does not separately assert that either ordered summand vanishes. Every term in (1), at every parameter order, has exterior-degree change

\[
kq-(k-1)q=q.
\tag{4}
\]

Thus higher parameter order does not reach successively more distant physical degrees. This differs from transfer of the degree-one BGG perturbation, whose order-$k$ term has degree $q-k(q-1)$.

## Why this does not descend to a principal resolution

At a common maximal-rank $C$, choosing bases of boundaries, representatives, and complements on a sufficiently small rank chart trivializes the complexes as graded vector-space complexes:

\[
d_{C+tB}=T(t)d_CT(t)^{-1},\qquad T(0)=1.
\]

For $\Gamma_B=T'(0)$, differentiation gives

\[
M_B=[\Gamma_B,M_C].
\tag{5}
\]

This statement uses ordinary degree-zero endomorphisms of the whole exterior vector space. It cannot hold with $\Gamma_B$ graded $E$-linear when $B\ne0$. Indeed, a degree-zero $E$-linear endomorphism of the rank-one module $E$ is determined by its value on $1$, which lies in $E^0=\mathbb C$. It is scalar and its commutator with $M_C$ is zero.

Equivalently, a rank-chart trivialization preserving every fixed exterior multiplication operator $M_v$ would satisfy

\[
T M_v=M_vT\quad(v\in V).
\]

Since $1$ generates $E$, such a degree-preserving $T$ is scalar, and cannot change $M_C$. This obstruction applies even to the nonzero radial direction $B=C$.

Allowing a varying linear coordinate system on $V$ does not solve the full-family problem. The infinitesimal changes then have the form $B=A\cdot C$ with $A\in\operatorname{End}(V)$, a space of dimension at most $N^2$. Whenever $\binom Nq>N^2$, these cannot cover all coefficient directions. This dimension statement only tests that stricter proposed construction; it makes no assertion about the dimensions of generic cohomology.

The actual rank-chart trivialization instead transports the exterior generators to

\[
T(t)^{-1}M_vT(t).
\tag{6}
\]

They still satisfy the exterior relations and anticommute with $d_C$, but they are moving operators. Those operators, or their complete transferred higher action, contain the principal-module compatibility lost by treating (1) as a resolution over a fixed exterior quotient.

There is also an immediate quotient check. The first-order identity makes $H$ a module over $A=E/E^{\ge q}$. But reducing the original rank-one complex modulo this ideal gives $(A,0)$, because $C$ becomes zero. Its homology is $A$, and no identification with the actual $H$ follows. The all-order vector-space identities do not repair this missing identification. This does not rule out a derived construction retaining (6); no support estimate for that construction is supplied here.

## Finite actual premise still needed

The unresolved nonvanishing can be isolated without discarding boundaries or replacing the coefficient matrices by independent entries. Fix an exterior degree $p$, and use the complement $L^p$ above, of dimension $r=r_p$. Introduce the actual parameter-linear maps

\[
\begin{aligned}
P&=\pi\delta i:H^p\to H^{p+q},&
U&=(\pi\delta)|_{L^p}:L^p\to H^{p+q},\\
W&=h\delta i:H^p\to L^p,&
T_L&=(h\delta)|_{L^p}:L^p\to L^p.
\end{aligned}
\]

Because $h\delta$ takes values in $L^p$, (1) becomes the exact Schur complement

\[
D^p=P-U(1+T_L)^{-1}W.
\tag{7}
\]

Consequently

\[
\mathcal N_{C,p}
=P\det(1+T_L)-U\operatorname{adj}(1+T_L)W
\tag{8}
\]

is a polynomial matrix of parameter degree at most $r+1$, with

\[
\det(1+T_L)D^p=\mathcal N_{C,p}.
\tag{9}
\]

For $r=0$, take $\mathcal N_{C,p}=P$. The denominator has constant term one. Therefore $D^p=0$ if and only if its homogeneous parameter terms of orders $1,\ldots,r+1$ vanish. This bound is finite but large; it is not a uniform small-order control.

A sufficient uniform principal repair statement would be:

> For every actual odd form $C$ whose lowest nonzero cohomology degree is $p<(N-q)/2$, the polynomial matrix $\mathcal N_{C,p}$ in (8) is nonzero.

To verify sufficiency, choose $C$ in the common maximal-rank open. If its lowest class violated the window, the proposition would give $D^p=0$, contradicting the displayed premise. Duality would then prove GCW for every such pair. This uses the full incoming-aware quotient $H$, not an abstract self-dual module.

The premise is substantive and unproved. In fact generic GCW would imply the stronger assertion that (7) is injective over the coefficient fraction field at every such $C$: the incoming transferred source $H^{p-q}$ is zero, while the generic degree-$p$ homology is zero. Thus the sufficient premise is an exact repair formulation of the outstanding problem, not an independently established route around it.

The all-order generic identity supplies the opposite conclusion, $\mathcal N_{C,p}=0$, at a point already known only to have maximal ranks. It does not say which physical degrees of $H$ occur there. A new theorem must force nonvanishing of (8) below the moving edge using the actual principal multiplication and the transported exterior action (6). Neither rank-chart triviality, strict exterior-linear descent, nor the existing BGG slope result supplies that theorem. This pass establishes the stated identity and its exact limitation, with no new RC claim.
