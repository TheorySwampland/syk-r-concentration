# Fixed-column transport and normal correction

Date: 2026-10-25. Author: Lacia research team.

Status: exact affine transport of the first two fixed-column annihilator layers, an actual finite multiplier obstruction, and a factorization of the normal correction on the zero mixed-curvature locus, awaiting independent review. The transport does not automatically preserve multiplier rank. No estimate sufficient for the remaining nine columns is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$, and fix $D\in E_t$. Work on the coefficient open where $\gamma$ is balanced and

$$
D:B=H_\gamma^{q+1}\twoheadrightarrow H_\gamma^{2q-2}=A^*.
$$

Put

$$
K_D=\ker(D:B\to A^*),
\qquad
G_D=H_\gamma^{q+2}/R K_D,
\qquad
Q_D=H_\gamma/(DH_\gamma).
$$

For $0\ne b\in K_D$, use the paired kernels $J\subset E_t$ and $C\subset A$ from the [mixed-curvature note](20261025-generic-fixed-column-mixed-curvature.md#fixed-multiplier-family). Let

$$
Fb=\gamma P_F\quad(F\in J),
\qquad p=P_D.
\tag{1}
$$

These actual primitives lie in $E_{q-2}$ and are unique. All representatives below retain the actual principal boundaries.

## Exact partial transport

For an arbitrary cubic $\psi\in E_3$, define

$$
\gamma_\psi=\gamma+D\psi,
\qquad
b_\psi=b+\psi p.
\tag{2}
$$

Then the literal identities

$$
\boxed{
\gamma_\psi b_\psi=0,
\qquad
Db_\psi=\gamma_\psi p
}
\tag{3}
$$

hold. In fact, $\gamma\psi=-\psi\gamma$, $\psi^2=0$, and $Db=\gamma p$, so all mixed terms cancel. The primitive $p$ is unchanged.

If $b$ is changed to $b+\gamma x$ with $x\in R$, its primitive changes to $p+Dx$. Formula (2) then changes $b_\psi$ by $\gamma_\psi x$. Hence (2) induces a well-defined linear map on $K_D$ whenever both endpoint coefficients are balanced. Its inverse uses $-\psi$. Since the dimensions of $A$ and $B$ are constant on the balanced open, preservation of $\dim K_D$ also preserves surjectivity of the fixed column. Thus one endpoint in the stated open and a balanced second endpoint suffice. Two successive transports add their cubic parameters because $p$ stays fixed:

$$
\mathsf T_{\psi_2}\mathsf T_{\psi_1}
=\mathsf T_{\psi_1+\psi_2}.
\tag{4}
$$

The same construction is canonical on $H_\gamma^{q+2}$. Every class in that degree is killed by $D$ in cohomology, and its primitive has degree $q-1$, where multiplication by $\gamma$ is still injective. The transport also respects vector multiplication from $K_D$: for $x\in R$,

$$
P_D(xb)=-xp,
\qquad
\mathsf T_\psi(xb)=xb-\psi xp=x(b+\psi p).
$$

Consequently

$$
\boxed{
G_D(\gamma)\cong G_D(\gamma+D\psi)
}
\tag{5}
$$

canonically, with the additive compatibility (4). This is an actual flat transport of the first two generator degrees of $(0:_{H_\gamma}D)$.

For a maximal symplectic power $D=\Omega^{(q-3)/2}$, multiplication by $D$ is injective on $E_3$ by hard Lefschetz. The transport is therefore a flat partial connection along the coefficient subspace $D E_3$. For a general fixed $D$, (4) is an action of cubic parameters, and a cubic in the kernel of $D:E_3\to E_q$ can act over an unchanged coefficient; no faithfulness is asserted.

This construction is limited to the two stated degrees. Beginning in degree $q+3$, the primitive has degree at least $q$ and is no longer unique. The formula therefore does not by itself give a canonical transport of the entire annihilator module or of all multiplication maps.

## Actual multiplier obstruction

For $F\in J$, define the literal mixed primitive curvature

$$
\boxed{
V_F=Fp-DP_F\in\operatorname{Ann}(\gamma)^{2q-5}.
}
\tag{6}
$$

It is independent of the representative of $b$: the changes $p\mapsto p+Dx$ and $P_F\mapsto P_F+Fx$ cancel. Also $V_D=0$, so (6) is defined on $J/\mathbb CD$.

The exact finite obstruction under (2) is

$$
\boxed{
F b_\psi-\gamma_\psi P_F=\psi V_F.
}
\tag{7}
$$

The right side is a $\gamma_\psi$-cycle. Thus the same multiplier $F$ remains in the new annihilator precisely when $\psi V_F$ is a $\gamma_\psi$-boundary. If it is a boundary, its primitive in degree $q-2$ is unique. Neither (3) nor the flatness in (4) makes the right side of (7) vanish.

## Mixed-curvature factorization

Let

$$
\mathcal P_{D,b}
=\operatorname{im}\left[(J/\mathbb CD)\otimes C
\longrightarrow Q_D^{2q-3}\right].
$$

Suppose $z=\sum_i\bar F_i\otimes c_i$ is a relation in this projected product. Retain its actual equation

$$
Da+\sum_iF_ic_i=\gamma h
$$

and the literal map from the mixed-curvature note,

$$
\Psi_{D,b}(z)=pa+\sum_iP_{F_i}c_i+bh.
$$

Direct substitution into (6) gives

$$
\boxed{
\sum_i V_{F_i}c_i=-D\Psi_{D,b}(z).
}
\tag{8}
$$

In particular, on the generic coefficient open where $\Psi_{D,b}=0$ for every surviving $b$, the actual product in (6) descends to a canonical map

$$
\boxed{
\overline V_{D,b}:\mathcal P_{D,b}\longrightarrow E_{3q-5},
\qquad
\pi\left(\sum_iF_ic_i\right)
\longmapsto\sum_iV_{F_i}c_i.
}
\tag{9}
$$

Changing a representative of $c_i$ by $\gamma$ does not alter its image because $\gamma V_{F_i}=0$. Equation (8) proves independence of the projected product presentation. In fact, the weaker condition $D\Psi_{D,b}=0$ already suffices for (9).

The conclusion is factorization through the actual conormal product. It is not the stronger vanishing $V_Fc=0$.

## Canonical normal correction

The perfect duality $Q_D^{2q-3}=K_D^*$ identifies the annihilator of $\mathcal P_{D,b}$ with the tangent space of the fixed-coefficient rank equations inside $K_D$; denote that annihilator by $\mathcal T_{D,b}$.

For a coefficient direction $\dot\gamma=D\psi$, the flat transport has derivative $\dot b=\psi p$. The resulting normal derivative of the actual multiplier map, evaluated on its paired kernels, is

$$
(F,c)\longmapsto\operatorname{top}(\psi V_Fc).
\tag{10}
$$

To check this directly, extend $c$ as an actual cycle section. For a general variation $(\dot\gamma,\dot b)=(\xi,v)$, its derivative obeys $\gamma\dot c=-\xi c$. Using $Fb=\gamma P_F$ gives

$$
\frac{d}{d\varepsilon}\operatorname{top}(Fbc)
=\operatorname{top}\left(Fvc-\xi P_Fc\right).
$$

Substitution of $(\xi,v)=(D\psi,\psi p)$ proves (10). Allowing an additional vertical correction $w\in K_D$ changes this normal entry by $\operatorname{top}(Fwc)$.

Because (9) is well defined, there is a unique correction class

$$
\boxed{
[w_\psi]\in K_D/\mathcal T_{D,b},
\qquad
\left\langle w_\psi,\pi(Fc)\right\rangle
=-\operatorname{top}(\psi V_Fc).
}
\tag{11}
$$

It depends linearly on $\psi$ and is the negative transpose of (9), using the pairing $E_3\otimes E_{3q-5}\to\det R$. Every representative $w_\psi$ gives a variation

$$
\dot\gamma=D\psi,
\qquad
\dot b=\psi p+w_\psi
\tag{12}
$$

satisfying the cycle, fixed-column, and determinantal rank tangent equations. For the first two equations this follows from (3) and $w_\psi\in K_D$; for the rank equation it follows from (10)–(11).

Thus, on the zero mixed-curvature locus, the flat transport is itself tangent to the multiplier-rank equations in direction $\psi$ exactly when

$$
\overline V_{D,b}^{\,*}(\psi)=0.
\tag{13}
$$

Otherwise (11) gives its necessary normal correction. It supplies a class modulo the fiber tangent, not a distinguished vector in $K_D$ or a connection linear in $b$.

## Geometric limit

After finite smooth stratification and shrinking the coefficient open, every surviving stratum projection can be made a submersion. This generic smoothness statement permits coefficient jets to lift locally, but does not select a linear transport of the multiplier tensor. The explicit formulas above separate the genuinely flat transport (2) from the generally nonzero rank correction (11).

At a singular point, the determinantal tangent equations in (12) need not describe the tangent space of a reduced rank stratum, and no smoothness claim follows just from $\Psi=0$. Even on a smooth submersive stratum, choices of representatives for (11) can have nonzero curvature valued in the vertical tangent space. Commutativity of coefficient derivatives therefore does not force $\overline V_{D,b}=0$.

The remaining structural target is to control the actual map (9), or its compatibility with further exterior relations, strongly enough to bound $Q_D^{2q-3}/\mathcal P_{D,b}$. The flat transport and the vanishing of $\Psi$ alone do not give the required nine-column estimate.
