# Generic fixed-column mixed curvature

Date: 2026-10-25. Author: Lacia research team.

Status: an exact mixed primitive map and a generic-coefficient vanishing theorem, awaiting independent review. A nonzero value of this map gives a literal coefficient conormal. Its rank bounds the codimension of the coefficient image of a constant-rank stratum. For a fixed multiplier with a nonempty surjective-column coefficient open, the mixed map vanishes for every surviving class on a further nonempty coefficient open. The projected relation-rank estimate needed for nine additional columns remains unproved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This continues the actual projected relation presentation in [linear exterior presentation and the restricted conormal](20261025-linear-exterior-presentation-conormal.md).

## Fixed multiplier family

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$, and fix $D\in E_t$. Let $\mathcal U_D\subset E_q$ be the coefficient open on which $\gamma$ is balanced and

$$
D:H_\gamma^{q+1}\twoheadrightarrow H_\gamma^{2q-2}
$$

is surjective. Assume $\mathcal U_D\ne\varnothing$. A fixed maximal-rank symplectic power provides such an open by the existing maximal-power theorem.

For $\gamma\in\mathcal U_D$, write

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1},\qquad
Q_D=H/(DH),\qquad K_D=\ker(D:B\to A^*).
$$

The row $D:A\to H^{2q-3}$ is injective. For $0\ne b\in K_D$, define the paired kernels

$$
J=\ker(E_t\xrightarrow{\ b\ }H^{2q-2}),\qquad
C=\ker(A\xrightarrow{\ b\ }E_{2q+1}).
$$

Both have codimension $r=\rho(b)$, and $D\in J$. Choose a cycle representative of $b$, also denoted $b$. The actual unique primitives are

$$
Fb=\gamma P_b(F),\qquad P_b(F)\in E_{q-2},\qquad F\in J.
\tag{1}
$$

The quotient in the restricted conormal target is

$$
Z_{D,b}=\frac{Q_D^{2q-3}}{\pi(JC)}.
\tag{2}
$$

## Mixed primitive map

Consider the actual restricted product-relation space

$$
\mathcal R_{D,b}
=\ker\left[(J/\mathbb CD)\otimes C
\longrightarrow Q_D^{2q-3}\right].
\tag{3}
$$

For $z=\sum_i\bar F_i\otimes c_i\in\mathcal R_{D,b}$, choose representatives $F_i\in J$ and actual cycle representatives $c_i\in\operatorname{Ann}(\gamma)^q$. There is a unique class $a\in A$ such that $Da+\sum_iF_ic_i=0$ in $H^{2q-3}$. Choose a cycle representative of $a$. There is then a unique $h\in E_t$ satisfying

$$
Da+\sum_iF_ic_i=\gamma h.
\tag{4}
$$

Uniqueness uses the row injection for $a$ and the balanced degree-$t$ injection for $h$. Define

$$
\boxed{
\Psi_{D,b}(z)
=P_b(D)a+\sum_iP_b(F_i)c_i+bh
\in\operatorname{Ann}(\gamma)^{2q-2}.
}
\tag{5}
$$

This is a linear map on (3), independent of every representative choice. The value is a literal form, not merely a cohomology class.

First, replacing $c_i$ by $c_i+\lambda\gamma$ changes $h$ by $\lambda F_i$. Since $q-2$ is odd, its change in (5) is

$$
\lambda P_b(F_i)\gamma+\lambda bF_i
=-\lambda\gamma P_b(F_i)+\lambda bF_i=0.
$$

The same calculation treats changes in the representative of $a$. Replacing $F_i$ by $F_i+\lambda D$ is absorbed by replacing $a$ by $a-\lambda c_i$ and also leaves (5) unchanged. Thus the map is defined modulo $\mathbb CD$.

If $b$ is replaced by $b+\gamma x$, $x\in R$, then $P_b(F)$ is replaced by $P_b(F)+Fx$, because $t$ is even. The resulting change in (5) is

$$
x\left(Da+\sum_iF_ic_i\right)+\gamma xh
=x\gamma h+\gamma xh=0.
$$

Finally, every term in (5) is a $\gamma$-cycle: the factors $a,c_i,b$ are cycles. This proves the claimed target and gauge invariance. A value lying in $\gamma E_{q-2}$ is still retained; such a nonzero boundary is a nonzero coefficient covector below.

## Differential identity

Let $Y$ be a smooth locally closed stratum of pairs $(\gamma,b)$, with $\gamma\in\mathcal U_D$, $0\ne b\in K_D$, and constant multiplier rank. Refine it as needed so that the spaces in (3) have constant dimension and (5) is a bundle map. For any tangent variation

$$
\dot\gamma=\xi\in E_q,\qquad \dot b=v\in E_{q+1},
$$

chosen with actual cycle representatives, one has

$$
\gamma v+\xi b=0.
\tag{6}
$$

The fixed-column condition and (1) also give

$$
Dv=\xi P_b(D)+\gamma\dot P_b(D).
\tag{7}
$$

Extend each $c_i$ locally as a section of the constant-rank kernel bundle $C$. Its derivative $\dot c_i$ satisfies

$$
\gamma\dot c_i+\xi c_i=0,
\qquad
b\dot c_i+vc_i=0.
\tag{8}
$$

Using (1), (8), and the odd degrees of $\gamma,P_b(F_i),\xi$, one obtains

$$
F_i vc_i
=-\gamma P_b(F_i)\dot c_i
=\xi P_b(F_i)c_i.
\tag{9}
$$

Likewise, pairing (7) with the cycle $a$ gives $Dva=\xi P_b(D)a$. Multiply (4) by $v$, use these identities, and then apply (6). The result is

$$
\boxed{
\operatorname{top}\bigl(\xi\Psi_{D,b}(z)\bigr)=0
\quad\text{for every }z\in\mathcal R_{D,b}
\text{ and every tangent vector to }Y.
}
\tag{10}
$$

All products in this calculation are actual exterior products. In particular, (10) tests the full form (5), including any incoming boundary component.

## Coefficient codimension

Let $\operatorname{pr}:Y\to\mathcal U_D$ be coefficient projection. Perfect top-wedge pairing identifies $E_{2q-2}$ with $E_q^*$. Equation (10) gives

$$
\boxed{
\operatorname{im}\Psi_{D,b}
\subseteq\operatorname{Ann}\bigl(\operatorname{im}(d\operatorname{pr})_{(\gamma,b)}\bigr).
}
\tag{11}
$$

If $\Psi$ has constant rank $s$ on a stratum, the differential of its coefficient projection has rank at most $\dim E_q-s$. Over $\mathbb C$, the dimension of the image equals the generic differential rank on each smooth irreducible piece. Hence

$$
\boxed{
\operatorname{codim}_{E_q}\overline{\operatorname{pr}(Y)}
\ge s.
}
\tag{12}
$$

In particular, on a stratum whose projection dominates the coefficient open, the map (5) vanishes identically at its general point.

There is a simultaneous generic version.

**Theorem.** For each fixed $D$ with $\mathcal U_D\ne\varnothing$, there is a nonempty coefficient open $\mathcal U_D'\subset\mathcal U_D$ such that

$$
\boxed{
\Psi_{D,b}=0
\quad\text{for every }\gamma\in\mathcal U_D'
\text{ and every }0\ne b\in K_D.
}
\tag{13}
$$

To prove this, stratify the algebraic family of nonzero pairs into finitely many smooth locally closed pieces on which the multiplier rank, the rank of the product in (3), and the rank of (5) are constant. The relevant maps are algebraic: all principal primitives are unique inverses on constant-rank subbundles, and the gauge invariance above makes them glue across choices of cycle representatives. Every stratum with positive rank in (5) has coefficient image of positive codimension by (12). Remove the finitely many proper image closures. What remains is the required nonempty coefficient open.

This argument does not assume that the individual rank strata are smooth everywhere or that their projections are proper. Finite algebraic stratification and the image-dimension bound suffice.

## Relation to the projected rank

At a fixed coefficient, the determinantal conormal inside $K_D$ is the image of

$$
(J/\mathbb CD)\otimes C\longrightarrow Q_D^{2q-3}.
$$

Its relation space is exactly (3). In the total family over coefficient space, eliminating a relation among these fiber conormals produces the coefficient covector (5). Thus (11) describes the pure coefficient part of the conormals generated by the actual rank equations; it need not exhaust every conormal of a singular or nonreduced stratum.

The [linear exterior presentation](20261025-linear-exterior-presentation-conormal.md#fixed-column-presentation) gives, with $a=\dim A$ and $m=\dim E_t$,

$$
Z_{D,b}\cong
\operatorname{coker}\left[
E_{t-1}\otimes\mathcal R_H
\xrightarrow{\Phi_{D,b}}
\frac{E_t\otimes A}{\mathbb CD\otimes A+J\otimes C}
\right],
$$

and

$$
\dim Z_{D,b}\le9r
\quad\Longleftrightarrow\quad
\operatorname{rank}\Phi_{D,b}\ge r(a+m-r-10).
\tag{14}
$$

The new conclusion is that, for a generic coefficient and fixed $D$, this estimate only needs to be proved on the actual zero-curvature locus (13). On that locus every cohomological relation (4) has the coherent literal companion

$$
\boxed{
P_b(D)a+\sum_iP_b(F_i)c_i=-bh.
}
\tag{15}
$$

Neither the two Tor strands nor (15) presently gives a lower bound on the rank of $\Phi_{D,b}$ strong enough for (14). The map (5) is also distinct from the earlier primitive syzygy map $\Theta_b$: it uses both paired kernels $J$ and $C$, the fixed column, and variation of the coefficient. Thus (13) does not assert that all primitive curvature vanishes or that all primitives admit one common linear factor.

The remaining task is quantitative control of the projected actual linear relations subject to (15). A nonzero mixed obstruction has now been excluded from generic coefficients; the zero-curvature rank estimate remains open.
