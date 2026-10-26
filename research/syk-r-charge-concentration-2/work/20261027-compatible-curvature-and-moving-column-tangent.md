# Compatible curvature and the moving column tangent

Date: 2026-10-27. Author: Lacia. Status: exact exterior-module and tangent-space identifications, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The primitive curvatures must move as one map on the entire relation module. Retaining this compatibility identifies the actual noncycle column space with an exterior-module Hom space and gives an exact tangent equation for simultaneous coefficient and multiplier-kernel motion. The cycle condition contributes at most $r$ additional linear obstructions. The equation isolates the rank estimate still needed to turn the exponential stationary bound into an incidence bound.

## Setup

Let $q\ge5$ be odd, $n=3q-2$, $t=q-3$, and $E=\Lambda R$. Fix a balanced coefficient $\gamma\in E_q$ and a subspace $J\subset E_t$ of codimension $r$, where

$$
r<R_q:=\binom{2q-3}{q-3}.
\tag{1}
$$

Put $I=EJ$ and use the homogeneous presentation

$$
0\longrightarrow K\longrightarrow F:=E\otimes J
\xrightarrow{\ m\ }I\longrightarrow0.
\tag{2}
$$

The generators of $F$ have degree $t$. Write $Q=E/(\gamma)$, and consider the noncycle column space

$$
\mathcal C_J=\{c\in Q^{q+1}:Jc=0\text{ in }Q^{2q-2}\}.
\tag{3}
$$

For a representative of $c$, balancedness gives a unique primitive

$$
P_c:J\longrightarrow E_{q-2},\qquad
Fc=\gamma P_c(F).
\tag{4}
$$

Extend $P_c$ left $E$-linearly to $F$, with degree one. Its restriction

$$
\Theta_c=P_c|_K
$$

has values in $\operatorname{Ann}(\gamma)$. For a relation with coefficient degree $j$, this follows from

$$
0=\sum_i a_iF_ic
=(-1)^j\gamma\sum_i a_iP_c(F_i).
$$

A change $c\mapsto c+\gamma u$ adds $F\mapsto Fu$ to $P_c$, which vanishes on $K$. Thus $\Theta_c$ depends only on the class in (3).

## All compatibility in one module map

There are natural isomorphisms

$$
\boxed{
\mathcal C_J
\cong\operatorname{Hom}_E(K,\operatorname{Ann}(\gamma))_1
\cong\bigl(K/\gamma K\bigr)_{n-1}^*.
}
\tag{5}
$$

Here degree-one maps are ordinary left $E$-linear maps increasing internal degree by one.

To prove surjectivity of the first map, start with $\Theta:K\to\operatorname{Ann}(\gamma)$ of degree one. The exterior algebra is injective as a module over itself: the perfect top pairing extends a homogeneous map from a submodule of a finite free module. Hence $\Theta$ extends to $P:F\to E$ of degree one.

The left $E$-linear map specified on generators by $F\mapsto\gamma P(F)$ vanishes on $K$. The sign in moving $\gamma$ past a homogeneous coefficient does not affect this vanishing. It descends to $I\to E$ with degree $q+1$, and the same extension property gives multiplication by some $c\in E_{q+1}$. This gives (4).

Two extensions of $\Theta$ differ by a degree-one map $I\to E$, hence by multiplication by one vector $u$. Their reconstructed columns differ by $\gamma u$, apart from a form annihilated by $J$. The latter form is zero under (1), since every nonzero $(q+1)$-form has degree-$t$ multiplication rank at least $R_q$. This proves uniqueness in (3).

For the second isomorphism, the top pairing gives

$$
\operatorname{Hom}_E(K,E)_1\cong K_{n-1}^*,
\qquad\Theta\longmapsto\theta:=\operatorname{top}\circ\Theta.
$$

The image of $\Theta$ lies in $\operatorname{Ann}(\gamma)$ exactly when $\Theta$ kills $\gamma K$, or equivalently when $\theta$ annihilates $(\gamma K)_{n-1}$. Thus (5) is also

$$
\mathcal C_J\cong
\operatorname{coker}\left[
\gamma:K_{2q-3}\longrightarrow K_{3q-3}
\right]^*.
\tag{6}
$$

This is compatible with the [principal-kernel identification](actual-first-strand-and-principal-gamma-kernel-20261027.md), but describes its column space entirely in terms of the actual exterior ideal presentation. It retains the relations among curvature values; a list of independent curvature vectors would be a larger space.

## Fixed kernel with a moving distinguished class

Let $0\ne b\in H_\gamma^{q+1}$ have multiplier kernel $J$, and write $\Theta=\Theta_b$. Define

$$
\mathcal W=\ker\left[
\gamma:K_{2q-3}\longrightarrow K_{3q-3}\right],
\qquad
\mathcal U_b=\Theta(\mathcal W)\subset E_{2q-2}.
\tag{7}
$$

Allow $\gamma$ and the noncycle column $c$ to move while keeping $J$ fixed. A coefficient direction $\xi\in E_q$ admits such a first-order lift at $c=b$ if and only if

$$
\boxed{\operatorname{top}(\xi u)=0\qquad(u\in\mathcal U_b).}
\tag{8}
$$

Indeed, (6) describes the column by a functional $\theta$ annihilating the image of the matrix $m_\gamma:K_{2q-3}\to K_{3q-3}$. A derivative $\dot\theta$ exists exactly when the functional

$$
w\longmapsto-\theta(\xi w)
$$

vanishes on $\ker m_\gamma$. By $E$-linearity this is precisely (8). Consequently the coefficient tangent space of this noncycle incidence has codimension

$$
\boxed{\dim\mathcal U_b.}
\tag{9}
$$

The [stationary coefficient bound](20261027-stationary-coefficient-curvature-codimension.md) freezes the whole map $\Theta$, equivalently the primitive or distinguished class. Formula (8) allows that class to move. Its obstruction uses only values on the coefficient-closed part $\mathcal W$ of the relation module. No lower bound for (9) follows merely from a nonzero low-degree curvature value.

## Actual kernel motion

Work on a locally closed stratum of the Grassmannian where the graded dimensions of $E/EJ$ are constant. The relevant pieces of $I$ and $K$ are then vector bundles. This is a harmless finite stratification for an actual algebraic incidence family; no generic Grassmannian dimension estimate is used.

Let

$$
h:J\longrightarrow E_t/J
$$

be the derivative of an allowed kernel motion on this stratum. Choose any lift $\widetilde h:J\to E_t$ and extend it left $E$-linearly to $F$. Every $w\in\mathcal W$ has a unique expression in a chosen basis of $J$ as

$$
w=\sum_i a_i\otimes F_i,
\qquad a_i\in\operatorname{Ann}(\gamma)^q,
\qquad\sum_i a_iF_i=0.
\tag{10}
$$

The condition on the coefficients follows because $\gamma w=0$ in the free module. Put $\widehat B=J^\perp=bH_\gamma^q$, and define

$$
\nu_b:\mathcal W\longrightarrow J\otimes\widehat B,
\qquad
\nu_b(w)=\sum_i F_i\otimes(ba_i).
\tag{11}
$$

The products $ba_i$ are literal elements of $\widehat B$: for $F\in J$, equation (4) gives $Fba_i=\gamma P(F)a_i=0$. Formula (11) is independent of the chosen basis. Pair $h$ with $J\otimes\widehat B$ using the perfect duality $\widehat B\cong(E_t/J)^*$.

Then a pair $(\xi,h)$ admits a first-order noncycle column lift if and only if

$$
\boxed{
\operatorname{top}\bigl(\xi\Theta(w)\bigr)
+\langle h,\nu_b(w)\rangle=0
\qquad(w\in\mathcal W).
}
\tag{12}
$$

To verify the correction, lift $w$ along $K$ to $w+\varepsilon\dot w$. Differentiating its relation gives

$$
m(\dot w)=-\widetilde h(w).
$$

Since $\gamma w=0$, the derivative of its coefficient product, viewed in $K_{3q-3}$, is $\xi w+\gamma\dot w$. Applying $\theta$ gives

$$
\theta(\xi w+\gamma\dot w)
=\operatorname{top}\bigl(\xi\Theta(w)\bigr)
+\operatorname{top}\bigl(b\widetilde h(w)\bigr).
$$

For the second term, the coefficient degree of $\dot w\in F_{2q-3}$ is $q$, which is odd. Thus $m(\dot w)b=-\gamma P(\dot w)$, producing the displayed plus sign after using $m(\dot w)=-\widetilde h(w)$. The last top product equals $\langle h,\nu_b(w)\rangle$.

Changing the lift of $h$ adds values in $J$; their products with $ba_i\in J^\perp$ vanish. Changing $\dot w$ adds a member of $K_{2q-3}$, whose coefficient product is killed by $\Theta$. Therefore the formula is intrinsic. The same elementary matrix-kernel criterion as in (8) proves sufficiency. The extension argument in (5) persists over the dual numbers on the stated flat stratum, so the functional lift reconstructs the column lift.

## The cycle condition costs at most the column rank

A noncycle lift has a column derivative $\beta$. Its remaining cycle defect is

$$
d=\gamma\beta+\xi b.
\tag{13}
$$

Differentiating $J\gamma c=0$ at the actual cycle $b$ shows $Jd=0$, hence $d\in\widehat B$. Two column lifts for the same $(\xi,h)$ differ by an element of $\mathcal C_J$, so their defects differ by $\gamma\mathcal C_J$.

Thus there is a well-defined linear obstruction with target

$$
\widehat B/\gamma\mathcal C_J,
\tag{14}
$$

and its vanishing is exactly the existence of an actual cycle lift. Its dimension is at most $r$. In particular, with $J$ fixed, if $T_{\mathrm{coeff}}$ denotes the coefficient directions admitting actual cycle-column lifts, then

$$
\boxed{
\dim\mathcal U_b
\le\operatorname{codim}_{E_q}T_{\mathrm{coeff}}
\le\dim\mathcal U_b+r.
}
\tag{15}
$$

No surjectivity onto (14) is asserted. The exact column sequence is $0\to V_J\to\mathcal C_J\xrightarrow{\gamma}\widehat B$, as in the principal-kernel note.

## Generic mixed curvature and the remaining rank

The kernel of (11) has the concrete description

$$
\ker\nu_b
=K_{2q-3}\cap
\bigl(\operatorname{Ann}(\gamma)^q\cap\operatorname{Ann}(b)^q\bigr)\otimes J,
\tag{16}
$$

where the tensor factors are placed in the free presentation order. On a smooth point of a component of the actual incidence that dominates coefficient space, every $\xi$ occurs with some allowed $h$. Equations (12) and (16) then force

$$
\Theta(\ker\nu_b)=0.
\tag{17}
$$

Hence the compatible curvature map on $\mathcal W$ factors through $\nu_b(\mathcal W)\subset J\otimes\widehat B$. This recovers the actual mixed-curvature vanishing in the [generic fixed-column analysis](20261025-generic-fixed-column-mixed-curvature.md), now as the coefficient-normal equation of the full relation-module column incidence.

Neither (12) nor (17) bounds the rank of this projected relation image or the dimension of its annihilator in the allowed kernel tangent. Those are precisely the quantities that must control motion in a projected $9\rho$ argument. The [companion obstruction note](20261027-kernel-motion-and-curvature-absorption.md) shows that the direct normal correction on low-degree generators has polynomial parameter cost, but also shows why independent curvature values and intrinsic ideal-tail data lose the compatibility needed here.

The new formulation therefore supplies an exact actual tangent operator and an at-most-$r$ correction for the cycle condition. It does not establish a projected $9\rho$ bound or exclude a coefficient-dominating low-rank family.
