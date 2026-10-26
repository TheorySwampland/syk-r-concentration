# Constant-kernel coefficient codimension

Date: 2026-10-27. Author: Lacia.

Status: a quantitative consequence of the completed diagonal mixed-detection construction, awaiting independent review. For a suitable fixed real diagonal even coefficient, the bad odd-coefficient locus has exponential codimension, including after passing to the actual coefficient quotient. This also supplies linear coefficient systems with simultaneous constant-kernel vanishing. No positive-degree polynomial-kernel vanishing is asserted.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Fixed coefficient

Use the notation and the two nonempty diagonal rank opens in [diagonal mixed detection](20261027-diagonal-mixed-constant-kernel.md). Thus

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad L=\sum_i e_if_i,\qquad D=L^s.
$$

Fix a real diagonal $\alpha\in(T_n)_{s+1}$ in their intersection. Write

$$
B=\Lambda^{2s}W/\mathbb CD,
\qquad M=(D\wedge-)^{-1}:\Lambda^{4s+3}W\longrightarrow\Lambda^{2s+3}W.
$$

The constant infinity radical is the fixed linear space

$$
K_\alpha=\{u\in B:(v\alpha)M(v\alpha)u=0\text{ for every }v\in W\}.
\tag{1}
$$

The chosen $\alpha$ has the two established properties

$$
K_\alpha\subset (T_n)_s/\mathbb CL^s,
\qquad
u\in K_\alpha,\ \mathsf M_U^\alpha(u)=0\text{ for every }U
\ \Longrightarrow\ u=0.
\tag{2}
$$

Here $|U|=s+2$, and $\mathsf M_U^\alpha(u)$ is the actual mixed-detection matrix defined in the cited construction. These are precisely its proved infinity reduction and joint detector; no new assertion about the paired multiplication kernel is needed.

For $\beta\in A:=\Lambda^qW$, let

$$
\mathcal B_\beta:K_\alpha\longrightarrow
\operatorname{Hom}(W,\Lambda^{2q}W),
\qquad
\mathcal B_\beta(u)(v)=\beta M(v\alpha u)+v\alpha M(\beta u).
\tag{3}
$$

This is linear in $\beta$ and $u$. Define the closed conic locus

$$
Y_\alpha=\{\beta\in A:\ker\mathcal B_\beta\ne0\}.
\tag{4}
$$

If $K_\alpha=0$, set $Y_\alpha=\varnothing$ and interpret its codimension as infinite.

## Codimension theorem

**Theorem.** With $\alpha$ fixed as above,

$$
\boxed{
\operatorname{codim}_A Y_\alpha\ge
k_q:=2^{q-2}-\frac{q-3}{2}.
}
\tag{5}
$$

In particular, the locus of $\beta$ for which the full pencil

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha)
$$

has a nonzero constant reduced kernel has codimension at least $k_q$ in $A$.

To prove this, retain the actual coefficient subspace

$$
Z=\bigoplus_{|S|=r}V_S\otimes F_{S^c},
\qquad r=2s+1,\quad m=s+2,
\quad \dim V_S=2^r,\quad \dim F_{S^c}=m.
\tag{6}
$$

For a coefficient block $\beta_S\in V_S\otimes F_{S^c}$, its flattening is the linear map

$$
\varphi_S(\beta_S):V_S^*\longrightarrow F_{S^c}.
$$

The mixed tensor on a paired source is $\operatorname{id}_{V_S}\otimes\mathsf M_{S^c}^\alpha(u)$, and its different blocks and orientation copies have disjoint output support. Consequently, if every $\varphi_S(\beta_S)$ is surjective, then $\mathcal B_\beta(u)=0$ forces every $\mathsf M_U^\alpha(u)$ to vanish. Equation (2) then forces $u=0$. Therefore

$$
Y_\alpha\cap Z\subset
\bigcup_{|S|=r}\{\beta\in Z:\operatorname{rank}\varphi_S(\beta_S)<m\}.
\tag{7}
$$

Each locus on the right is an ordinary maximal-minor determinantal locus in one independent block. Its codimension in $Z$ is

$$
(2^r-(m-1))(m-(m-1))=2^r-m+1=k_q.
\tag{8}
$$

The finite union has the same codimension. Thus $\operatorname{codim}_Z(Y_\alpha\cap Z)\ge k_q$.

We use the elementary cone-section inequality

$$
\operatorname{codim}_A Y\ge
\operatorname{codim}_Z(Y\cap Z)
\tag{9}
$$

for a nonempty closed cone $Y$ in a vector space $A$ and a linear subspace $Z$. Indeed, every irreducible component of the cone contains the origin. Intersecting a component of dimension $d$ with the $\dim A-\dim Z$ linear equations defining $Z$ leaves dimension at least $d-\dim A+\dim Z$. Taking a largest component proves (9); when that lower bound is negative, the inequality follows already from $\operatorname{codim}_Z(Y\cap Z)\le\dim Z$. Applying (9) proves (5).

A constant kernel of $T_{\tau,v}$ belongs to $K_\alpha$ by its $\tau^0$ coefficient and is killed by (3) by its mixed coefficient. Its bad locus is therefore a subset of (4), proving the final assertion. The quadratic $\tau^2$ equation is retained as an additional restriction and is not needed for this lower bound.

## Actual quotient

On $K_\alpha$, the mixed map factors through

$$
\overline A_\alpha
=\frac{\Lambda^qW}{D\Lambda^3W+\alpha W}.
\tag{10}
$$

For the first summand, the mixed terms cancel by oddness. For the second, they are a polarization of the infinity equation (1). These are the exact coefficient-quotient identities from the mixed-detection proof.

Thus $Y_\alpha$ is the inverse image of a closed cone $\overline Y_\alpha\subset\overline A_\alpha$. A surjective linear quotient preserves codimension of inverse images, so

$$
\boxed{
\operatorname{codim}_{\overline A_\alpha}\overline Y_\alpha\ge k_q.
}
\tag{11}
$$

This conclusion does not require the subspace $Z$ in (6) to inject into the quotient. The cone-section argument is applied in the original coefficient space before descending.

## Simultaneous coefficient system

Let $d\le k_q$ and $d\le\dim\overline A_\alpha$. A generic $d$-dimensional vector subspace $P\subset\overline A_\alpha$ satisfies

$$
\boxed{
P\cap\overline Y_\alpha\subset\{0\}.
}
\tag{12}
$$

Indeed, the projectivized bad cone has codimension at least $k_q$, while $\mathbb P(P)$ has dimension $d-1<k_q$. The standard Grassmannian incidence dimension bound makes the locus of subspaces meeting that bad cone proper. If the projectivized bad cone is empty, the conclusion is immediate.

For every nonzero coefficient class in such a $P$, every representative $\beta$ makes (3) injective and the full pencil has no nonzero constant reduced kernel. This is a simultaneous statement over an entire linear system of actual coefficient classes, rather than a list of parameter instances.

More generally, if an algebraic family of the permitted diagonal coefficients has dimension $e$, the incidence of its bad odd coefficients has codimension at least $k_q-e$ after projection to $A$. This follows fiberwise from (5), provided (2) holds at every parameter in that family. In particular a family of dimension less than $k_q$ admits a generic common good $\beta$. This last assertion concerns such a specified family; it does not assert a bound for the entire even-coefficient space.

## Scope

The even coefficient is fixed in the stated diagonal open. The theorem does not give the same codimension for bad pairs in the unrestricted $(\alpha,\beta)$ space, because additional components can lie over exceptional even coefficients. Nor does it establish balancedness within this restricted family, polynomial-kernel vanishing in positive degree, pointwise generic corank, or RC. Its content is the exponential bad-locus bound and the resulting simultaneous constant-kernel exclusion in actual odd-coefficient systems.
