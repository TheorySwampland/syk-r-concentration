# Restricted pencil torsion and the principal Gram discriminant

Date: 2026-10-27. Author: Lacia research team.

Status: an exact separation of restricted-pencil torsion from actual principal saturation, and a necessary discriminant alternative for nonzero linear principal saturation, awaiting independent review. When the actual symmetric Gram map is generically nondegenerate, its determinant annihilates the entire saturation quotient, including a defect supported in higher codimension. Nonzero linear saturation therefore requires either a generic Gram radical or a nonconstant discriminant of bounded even degree. Neither alternative is excluded for every actual low-rank class.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or independent recheck of an unchanged theorem is used.

## Actual setup

Let $q\ge5$ be odd, $\dim R=3q-2$, $E=\Lambda R$, $S=\operatorname{Sym}(R^*)$, and $K=\operatorname{Frac}(S)$. Fix a balanced principal coefficient $\gamma$, and write

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1}.
$$

Choose the actual surjective column $D:B\twoheadrightarrow A^*$ of exterior degree $q-3$ on the [generic generator-vanishing open](20261027-joint-socle-generator-injection.md#generic-generator-vanishing). For its alternating pencil, put

$$
L_D(x)=Dx:A\longrightarrow A^*,
\qquad
\mathscr T_D=\ker\bigl[S\otimes A\xrightarrow{L_D}S(1)\otimes A^*\bigr].
$$

The row injection and the generator theorem give

$$
(\mathscr T_D)_0=(\mathscr T_D)_1=0.
\tag{1}
$$

For one nonzero actual $b\in\ker(D:B\to A^*)$, retain literal multiplication

$$
\widehat B=bA\subset E_{2q+1},\qquad
r=\dim\widehat B,\qquad C_b=\ker(b:A\to\widehat B),\qquad
F_b=S\otimes\widehat B.
$$

Write

$$
\begin{aligned}
\mathscr K_\gamma
&=\ker\bigl[S\otimes A\xrightarrow{x}S(1)\otimes B\bigr],\\
M&=\ker\bigl[F_b\xrightarrow{x}S(1)\otimes E_{2q+2}\bigr],\\
P&=b\mathscr K_\gamma,\qquad N=P_K\cap F_b,\qquad
h=\operatorname{rank}_K P_K.
\end{aligned}
\tag{2}
$$

All saturations in this note use every nonzero polynomial. In particular they retain torsion supported in higher codimension and at the homogeneous vertex. The actual saturation $N$ is reflexive, is contained in $M$, and has $N_0=0$.

## The restricted exact sequence

Define

$$
\begin{aligned}
Z_{D,C_b}
&=\operatorname{coker}\bigl[S(-1)\otimes C_b\xrightarrow{L_D}S\otimes A^*\bigr],\\
Z_D
&=\operatorname{coker}\bigl[S(-1)\otimes A\xrightarrow{L_D}S\otimes A^*\bigr],\\
R_D&=b\mathscr T_D\subseteq F_b,\qquad
\widetilde N_D=(R_D)_K\cap F_b.
\end{aligned}
\tag{3}
$$

There is an exact sequence of graded modules

$$
\boxed{
0\longrightarrow(F_b/R_D)(-1)
\xrightarrow{\ j\ }Z_{D,C_b}
\longrightarrow Z_D\longrightarrow0,
\qquad j([ba])=[L_Da].
}
\tag{4}
$$

Indeed, the kernel of the last surjection is the full pencil image modulo the restricted image. The map from $F_b$ is well defined because two lifts through $b$ differ by $S\otimes C_b$. Its kernel consists exactly of $ba$ with $L_Da=L_Dc$ for some $c\in S\otimes C_b$, or equivalently $a-c\in\mathscr T_D$. This is $R_D$, proving (4) with the indicated shift.

Let $\operatorname{tors}_S(V)=\ker(V\to V_K)$ denote the full torsion submodule. Since the first map in (4) is injective, its torsion is precisely its intersection with the torsion of the middle term. Thus

$$
\boxed{
\operatorname{tors}_S(Z_{D,C_b})\cap j((F_b/R_D)(-1))
=j((\widetilde N_D/R_D)(-1)).
}
\tag{5}
$$

Equation (1) gives $(R_D)_0=(R_D)_1=0$. Therefore $(F_b)_1$ injects into $(Z_{D,C_b})_2$, and

$$
\boxed{
\operatorname{tors}_S(Z_{D,C_b})_2\cap j((F_b)_1)
=j((\widetilde N_D)_1),
\qquad
N_1\subseteq(\widetilde N_D)_1\cap M_1.
}
\tag{6}
$$

This recovers the [actual linear-saturation injection](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md#actual-linear-saturation-inside-restricted-torsion), while identifying its possible excess. The inclusion in (6) is not asserted to be equality. In general $\mathscr T_D$ is larger than $\mathscr K_\gamma$: the induced alternating form on the quotient by the principal kernel has its own radical. Even the extra condition of belonging to $M_1$ does not, by itself, remove that contribution.

For example, under the separate hypothesis that this induced form has generic corank one, one obtains only

$$
\operatorname{rank}_K(R_D)_K-h\le1.
$$

No such corank hypothesis is used elsewhere in this note. Nor does (4) identify the torsion outside its left-hand submodule: that part can map to torsion of the full pencil cokernel $Z_D$.

## The actual symmetric Gram morphism

Let $\beta:\mathscr K_\gamma\to N$ be the actual multiplication map induced by $b$. Principal self-duality supplies a symmetric isomorphism

$$
\mathscr K_\gamma^*\cong\mathscr K_\gamma(2).
$$

This is the full principal kernel, including its scalar quadratic extension. Dualizing $\beta$ and composing gives the canonical symmetric morphism

$$
\boxed{
\Psi_b:N^*\xrightarrow{\beta^*}\mathscr K_\gamma^*
\xrightarrow{\sim}\mathscr K_\gamma(2)
\xrightarrow{\beta(2)}N(2).
}
\tag{7}
$$

The symmetry is inherited from the [orthogonal principal kernel](balanced-kernel-orthogonal-line-geometry.md#symmetric-quadratic-generator). The restriction of (7) to constant functionals from $\widehat B^*$ is represented by the actual quadratic Gram matrix

$$
\boxed{
F\longmapsto b\,x\Gamma^{-1}(xFb),
\qquad
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad F\in E_{q-3}/J_b.
}
\tag{8}
$$

Here $J_b=\ker(E_{q-3}\xrightarrow{b}A^*)$. Pairing (8) against another multiplier is symmetric because the principal inverse pairing is symmetric. Formula (8) retains the same actual $\gamma$ and $b$; its entries are not independent quadratic parameters.

Over $K$, the generic radical of (7) is the radical of the principal orthogonal pairing on the embedded subspace $\beta^*(N_K^*)\subset(\mathscr K_\gamma)_K^*$. It is therefore an actual isotropy condition on this projected source. Nondegeneracy is not implied by the rank $h$ of $\beta$ alone.

The [negative-functional constraint](actual-linear-saturation-reflexive-extension-20261027.md#the-principal-source-forbids-a-negative-functional) gives

$$
\boxed{(N^*)_{-1}=\operatorname{Hom}^0_S(N,S(-1))=0.}
\tag{9}
$$

It follows directly by precomposing with $\beta$: self-duality identifies a map $\mathscr K_\gamma\to S(-1)$ with an element of $(\mathscr K_\gamma)_1=0$, and $\beta$ spans $N$ over $K$.

## Determinant obstruction

Since $N$ is reflexive over a polynomial ring, write

$$
\det N:=(\Lambda^hN)^{**}\cong S(-a).
\tag{10}
$$

For a nonzero actual image,

$$
\boxed{a\ge1.}
\tag{11}
$$

Indeed, the saturated inclusion $N\subset F_b$ gives homogeneous Plücker coordinates of degree $a$, so $a\ge0$. If $a=0$, these coordinates are constant. The rational subspace $N_K\subset K\otimes\widehat B$ would then be obtained from a constant subspace $V\subset\widehat B$. Full fraction-field saturation would give $N=S\otimes V$, contrary to $N_0=0$. This proves (11).

Assume now that $\Psi_b$ is generically nondegenerate. Its determinant is a nonzero homogeneous polynomial, defined up to a nonzero scalar,

$$
\boxed{
\Delta_b=\det\Psi_b\in S_{2(h-a)}.
}
\tag{12}
$$

The degree follows from $\det N^*=S(a)$ and $\det N(2)=S(2h-a)$. In particular $a\le h$. More strongly, the actual determinant is an annihilator certificate:

$$
\boxed{\Delta_b N\subseteq P,\qquad \Delta_b(N/P)=0.}
\tag{13}
$$

To prove (13), consider the rational map $\Delta_b\Psi_b^{-1}:N(2)_K\to N_K^*$. At every height-one prime, the two reflexive modules are free, and this map is integral by the ordinary adjugate identity, up to a unit coming from the determinant trivializations. Since $N^*$ is the intersection of its height-one lattices inside $N_K^*$, the map takes $N(2)$ into $N^*$ globally. It is homogeneous of degree $\deg\Delta_b$. The composite with $\Psi_b$ equals multiplication by $\Delta_b$, while (7) factors through $P(2)\subseteq N(2)$. Thus $\Delta_bN(2)\subseteq P(2)$, proving (13).

If $a=h$, the determinant is a nonzero constant. Equation (13) then gives $N=P$, and $P$ is generated in degree two. Equivalently, (7) is an isomorphism at every height-one prime and hence everywhere by reflexivity; its degree-minus-one component and (9) give the same low-degree consequence. Thus

$$
\boxed{
\Psi_b\text{ generically nondegenerate and }a=h
\quad\Longrightarrow\quad N=P\text{ and }N_1=0.
}
\tag{14}
$$

The certificate (13) and the constant-determinant conclusion (14) control every codimension, including the vertex. They use a rational map between reflexive modules that is integral at every height-one prime; they do not infer saturation merely from the absence of a divisorial rank drop of the original image $P$.

If $\Psi_b$ is generically nondegenerate, its cokernel is torsion, and (9) gives an injection

$$
N_1\hookrightarrow(\operatorname{coker}\Psi_b)_{-1}.
$$

Consequently the necessary alternative for nonzero linear saturation is

$$
\boxed{
N_1\ne0\quad\Longrightarrow\quad
\begin{cases}
\Psi_b\text{ has a nonzero generic radical},\quad\text{or}\\
1\le a\le h-1,\quad
\Delta_b\text{ defines a nonempty divisor},\quad
2\le\deg\Delta_b=2(h-a)\le2h-2.
\end{cases}
}
\tag{15}
$$

The two cases are alternatives, not simultaneous requirements. In the small-rank interval

$$
q(q-3)+1\le r\le q^2-9,
\qquad q\ge19\text{ odd},
$$

the established [contraction-rank bound](actual-absorption-image-plane-support-20261027.md) gives $h\le2q-1$. The discriminant branch of (15) therefore has the concrete bound

$$
\boxed{2\le\deg\Delta_b\le4q-4.}
\tag{16}
$$

## Literal minor certificate

Choose a basis of $\widehat B$ and let $Q_b=b\kappa_\gamma b^*$ be the symmetric $r\times r$ matrix of quadrics in (8). Its rank is $h$ exactly when $\Psi_b$ is generically nondegenerate. Let $p_I\in S_a$ be the Plücker coordinates of the saturated inclusion $\det N\to\Lambda^hF_b$, indexed by $h$-element coordinate sets. With consistent determinant conventions, the factorization through (7) gives

$$
\boxed{
\det(Q_b)_{I,J}=\Delta_b p_Ip_J,
\qquad
\det(Q_b)_{I,I}=\Delta_b p_I^2.
}
\tag{17}
$$

Saturation of $N\subset F_b$ makes this inclusion a direct summand at every height-one prime, so its Plücker coordinates have no common nonconstant divisor. Consequently (17) identifies, up to a nonzero scalar,

$$
\boxed{
\Delta_b
=\gcd_{I,J}\det(Q_b)_{I,J}
=\gcd_I\det(Q_b)_{I,I}.
}
\tag{18}
$$

The equalities apply when $\operatorname{rank}Q_b=h$, and use its order-$h$ minors. Thus the explicit actual criterion

$$
\operatorname{rank}Q_b=h
\quad\text{and}\quad
\gcd_I\det(Q_b)_{I,I}=1
\quad\Longrightarrow\quad P=N
\tag{19}
$$

includes saturation at every codimension. The minors in (18)--(19) are those of the actual principal Gram matrix, not the original projection matrix presenting $P$.

## Remaining requirement

The exact sequence (4) retains both the excess full-pencil radical and torsion coming from the full cokernel. The Gram alternative (15) concerns the actual principal saturation $N$ and does not replace it by the larger saturation $\widetilde N_D$.

The new exclusion criterion is concrete: a generically nondegenerate actual Gram morphism supplies the determinant annihilator (13), and determinant degree zero makes the entire principal image saturated. If $N_1$ survives, the actual projected principal orthogonal form must instead have a generic radical or the positive even discriminant described in (15)--(16). No argument here excludes these alternatives uniformly in $b$, proves vanishing of all degree-two restricted-pencil torsion, or supplies the projected $9\rho$ bound.
