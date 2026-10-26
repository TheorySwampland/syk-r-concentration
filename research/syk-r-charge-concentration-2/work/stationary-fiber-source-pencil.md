# Source pencil on a stationary radical fiber

Date: 2026-10-27. Author: Lacia research team. Status: an exact reduction and a symmetry statement, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The stationary-direction theorem identifies a first-equation constraint on the primitive correction, but its motion cost is not yet controlled. This note integrates the stationary directions exactly. On their entire linear fiber, the radical representatives are fixed, their sources depend linearly on the actual even coefficient, and the primitive correction is the kernel of one fixed-domain linear multiplication pencil. This provides an exact injective-witness criterion. It does not provide such a witness or an upper bound for the correction dimension.

## General point

Use the notation of [secondary-shadow-stationary-direction.md](secondary-shadow-stationary-direction.md). Let $q\ge29$ be odd, $N=3q-3$, and $E=\Lambda W$. Fix generic $\eta\in E^q$ such that multiplication by $\eta$ is injective through degree $q-2$. Choose a general actual $H\in E^{q-5}$ for which

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

Put

$$
\mathcal C=\mathsf H_\eta^{q+1},\qquad
R=\ker\overline H,\qquad
K_H=\ker(\eta H^{-1}\eta).
\tag{2}
$$

Take the general point on an open where the dimensions of $R$, its linear cohomology shadow, and its primitive correction are constant. Fix a linear choice of literal cycle representatives $\widetilde R$ and set

$$
F_R=W\widetilde R+\eta E^2,
\qquad
D_H=F_R\cap\ker H.
\tag{3}
$$

The space $F_R$ does not depend on the choice of representatives. The space $D_H$ is the unique literal correction $\mathcal D_1$ in [the primitive-correction sequence](secondary-shadow-primitive-correction.md#exact-shadow-sequence).

Let $b_\Phi$ be the symmetric form on $\mathcal C$ defined by

$$
b_\Phi([d],[e])=\int\Phi de,
\qquad \Phi\in E^{q-5}.
\tag{4}
$$

The stationary coefficient space is

$$
T_R=\{\Phi:b_\Phi(R,\mathcal C)=0\}
=\bigl(\widetilde R\,Z_\eta^{q+1}\bigr)^\perp.
\tag{5}
$$

It contains $H$. It is also the kernel of the differential of the radical Grassmannian map at the general point, as proved in the stationary-direction note.

## Exact fiber

**Proposition.** The coefficients $\Phi$ satisfying $\ker b_\Phi=R$ form a nonempty open subset of the linear space $T_R$. Its intersection with the middle-isomorphism open is nonempty. Consequently the fiber of the actual radical map through $H$ is an open subset of $T_R$.

Indeed, every $\Phi\in T_R$ kills $R$. The form $b_\Phi$ descends to $\mathcal C/R$, and its nondegeneracy is an open determinant condition. This condition holds at $H$. The middle-isomorphism condition likewise holds at $H$. Their intersection therefore is a nonempty open subset of $T_R$.

Conversely, if $\ker b_\Phi=R$, then $\Phi\in T_R$ by definition. This proves the assertion, including equality with the fiber on the constant-radical-rank open.

Thus the kernel of the Gauss map here is integrable by an actual linear coefficient family. No formal approximation to the fiber is needed.

## Linear source tensor

For every $\Phi\in T_R$ and $d\in\widetilde R$, the cohomology class of $\Phi d$ is zero. Lower-degree injectivity of $\eta$ therefore gives a unique form

$$
A_\Phi(d)\in E^{q-4},
\qquad
\eta A_\Phi(d)=\Phi d.
\tag{6}
$$

The assignment

$$
T_R\otimes\widetilde R\longrightarrow E^{q-4},
\qquad \Phi\otimes d\longmapsto A_\Phi(d)
\tag{7}
$$

is bilinear. It is the actual source tensor on the stationary fiber, rather than a freely chosen matrix tensor.

For $\Phi$ on the open from the preceding proposition, all secondary sources are

$$
\boxed{K_\Phi=A_\Phi(\widetilde R)+\Phi W.}
\tag{8}
$$

To see this, any secondary output is a cycle whose class belongs to $R$, so it can be written as $d+\eta v$ with $d\in\widetilde R$. Its source is $A_\Phi(d)+\Phi v$ by (6) and injectivity of $\eta$ in source degree. Conversely those pairs solve both actual equations. The two summands in (8) have trivial intersection: a relation $A_\Phi(d)=\Phi v$ gives $\Phi(d-\eta v)=0$, and the middle isomorphism gives $d=\eta v$, hence $d=0$ in the chosen lift.

The full-pair source conormal equation also extends along this fiber. At the general point it says $ce+c_ed=0$ for actual radical pairs. Since the good open meets $T_R$ and the resulting expression is linear in $\Phi$, one gets

$$
\boxed{A_\Phi(d)e+A_\Phi(e)d=0
\quad\text{for all }\Phi\in T_R,
\ d,e\in\widetilde R.}
\tag{9}
$$

The literal relation $\widetilde R^{\,2}=0$ is retained as well. Equation (9) imposes the actual source-matrix relation on the entire restricted coefficient space. No lower bound on the dimension of that space follows here.

## Fixed-domain correction pencil

For $\Phi\in T_R$, multiplication by $\Phi$ sends $F_R$ into the boundary space $\eta E^{q-3}$. Define

$$
L_\Phi:F_R\longrightarrow E^{q-3},
\qquad
\eta L_\Phi(z)=\Phi z.
\tag{10}
$$

The division in (10) is unique because $\eta:E^{q-3}\to E^{2q-3}$ is injective. Both the domain and target are fixed, and $\Phi\mapsto L_\Phi$ is linear.

More explicitly, if

$$
z=\sum_i v_i d_i+\eta b,
\qquad v_i\in W,\quad b\in E^2,
$$

then

$$
L_\Phi(z)=-\sum_i v_iA_\Phi(d_i)+\Phi b.
\tag{11}
$$

The minus sign comes from moving $v_i$ past odd $\eta$. Equation (10) shows that (11) is independent of the chosen presentation of $z$. In particular the boundary repair $\Phi b$ is part of the actual pencil.

For $\Phi$ on the stationary fiber's middle-isomorphism open,

$$
\boxed{D_\Phi=\ker L_\Phi,
\qquad
\operatorname{im}L_\Phi
=WA_\Phi(\widetilde R)+\Phi E^2
=WK_\Phi.}
\tag{12}
$$

The final equality uses (8). Thus this is simultaneously an output-kernel pencil and the actual linear source-shadow pencil.

At the general base point, its maximal rank gives an exact formula:

$$
\boxed{
\delta_1=\dim F_R-\max_{\Phi\in T_R}\operatorname{rank}L_\Phi.
}
\tag{13}
$$

For completeness, maximal rank is attained on a nonempty open subset of $T_R$. That open meets the stationary middle-isomorphism fiber and the original generic open, since all are nonempty opens in the same linear space. On their intersection $R$ and $F_R$ are fixed and the primitive-correction dimension equals its generic base-point value. This proves (13).

**Injective-witness criterion.** If there exists even one $\Phi\in T_R$ such that multiplication by $\Phi$ is injective on $F_R$, then $\delta_1=0$. The witness $\Phi$ itself need not satisfy the middle-isomorphism condition.

Indeed, injectivity on the fixed space $F_R$ is a rank-open condition on $T_R$. If nonempty, it meets the nonempty stationary middle-isomorphism open. Equation (13) then gives the conclusion. More generally, a single witness with nullity at most $a$ gives the upper bound $\delta_1\le a$.

This criterion removes the requirement that a proposed stationary witness itself have an invertible middle block. It does not construct the witness.

## Gauge invariance of the correction

There is another exact family, now changing $\eta$. For any $\tau\in E^5$, let

$$
\eta'=\eta+H\tau.
\tag{14}
$$

The secondary map is unchanged:

$$
\boxed{\eta'H^{-1}\eta'=\eta H^{-1}\eta.}
\tag{15}
$$

For a source $c$, the first output changes by

$$
d'=H^{-1}(\eta'c)=d+\tau c.
\tag{16}
$$

The two mixed terms in the expansion of (15) cancel because both $\eta$ and $\tau$ are odd, and the quadratic term is zero because $\tau^2=0$. Consequently $K_H$ is unchanged.

A primitive correction has a presentation

$$
z=\sum_i v_id_i+\eta b,
\qquad \sum_i v_ic_i=Hb.
\tag{17}
$$

Using the same sources and repair $b$ after the gauge change gives

$$
\begin{aligned}
z'&=\sum_i v_i(d_i+\tau c_i)+(\eta+H\tau)b\\
&=z-\tau\sum_i v_ic_i+H\tau b=z.
\end{aligned}
\tag{18}
$$

Thus, on the common open where the cohomological identifications are valid,

$$
\boxed{D_1(H,\eta+H\tau)=D_1(H,\eta)
\quad\text{as literal exterior subspaces}.}
\tag{19}
$$

The cancellation in (18) is essential: the separate output shadow changes, whereas its uniquely repaired primitive correction does not. This gauge family has dimension $\binom N5$, since low-degree injectivity of $H$ makes $\tau\mapsto H\tau$ injective. It produces no additional stationary $H$ directions. Its cycle preservation for the correction is already explained by $HD_1=0$.

## Remaining obstruction

No usable upper bound on $g_R$ or $\delta_1$ follows from the above reduction alone. In particular, current estimates do not rule out

$$
T_R=\mathbb C H.
\tag{20}
$$

This is an unresolved case, not a constructed generic exterior example. If it occurs, the entire restricted pencil is $L_{tH}=tL_H$. Its nonzero members have the same kernel, so integration of the stationary direction supplies no further rank improvement. Equation (9) then only repeats the base source relation, and the gauge family (19) fixes the correction itself.

The concrete next requirement on this route is therefore a rank witness for the actual pencil (10), or an exterior argument that gives enough structure to its coefficient space $T_R$ to force such a witness. Neither a new motion lower bound nor the mere existence of the integrated stationary fiber supplies that missing upper bound.
