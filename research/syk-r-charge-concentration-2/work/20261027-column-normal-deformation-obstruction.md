# Column normal deformation obstruction

Date: 2026-10-27. Author: Lacia research team.

Status: exact first-order obstruction for the actual degree-two BGG column kernel, with its full principal quadratic kernel removed, generic factorization through the normal space to the symplectic-power orbit, and an actual exterior-product description of the conormal image. The obstruction target is identified with a specific linear Tor group. No nonzero normal obstruction, rank improvement, or cubic vanishing is proved. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual kernel

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $E=\Lambda R$, $t=q-3$, and $S=\operatorname{Sym}(R^*)$. Let $x\in S_1\otimes R$ denote the universal vector. Fix a balanced coefficient $\gamma\in E_q$, and write

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1}.
$$

The exterior pairing identifies $H^{2q-2}=A^*$. Fix an actual multiplier $D\in E_t$ such that $D:B\twoheadrightarrow A^*$, and set

$$
K_D=\ker(D:B\to A^*),\qquad
L_{D,2}:S_2\otimes A\longrightarrow S_3\otimes A^*,\quad a\longmapsto Dxa.
\tag{1}
$$

Retain the actual spaces

$$
\mathcal T_{D,2}=\ker L_{D,2},\qquad
\mathscr K_{\gamma,2}=\ker[x:S_2\otimes A\to S_3\otimes B],
$$

$$
\mathcal U_{D,3}=\ker[x:S_3\otimes K_D\to S_4\otimes H^{q+2}].
$$

The [interior polynomial exactness and degree-transfer theorem](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md#the-first-remaining-kernel-degree) gives the exact identification

$$
\mathcal T_{D,2}/\mathscr K_{\gamma,2}
\xrightarrow{\ \cong\ }\mathcal U_{D,3},\qquad [a]\longmapsto xa.
\tag{2}
$$

For a symplectic-power column this is also the compatible raw cubic quotient. In particular, the scalar quadratic extension in $\mathscr K_{\gamma,2}$ is included in the denominator of (2).

## Exact obstruction

Define

$$
\mathcal C_{D,3}
=\operatorname{coker}L_{D,2}
=\frac{S_3\otimes H^{2q-2}}{D x(S_2\otimes H^q)}.
\tag{3}
$$

For every actual direction $\Delta\in E_t$, there is a canonical linear map

$$
\boxed{
\nu_{D,\Delta}:\mathcal U_{D,3}\longrightarrow\mathcal C_{D,3},
\qquad z\longmapsto[\Delta z].
}
\tag{4}
$$

**Proposition.** A class $z=xa\in\mathcal U_{D,3}$ has a first-order lift at fixed $\gamma$ under $D_\varepsilon=D+\varepsilon\Delta$, with $\varepsilon^2=0$, if and only if $\nu_{D,\Delta}(z)=0$.

Indeed, a quadratic correction $a_1\in S_2\otimes A$ must satisfy

$$
D x a_1+\Delta x a=0\quad\text{in }S_3\otimes H^{2q-2}.
\tag{5}
$$

This is exactly the vanishing of (4). The resulting $z_\varepsilon=x(a+\varepsilon a_1)$ satisfies both $xz_\varepsilon=0$ and $D_\varepsilon z_\varepsilon=0$. Conversely, a cubic lift $z+\varepsilon z_1$ has $xz_1=0$; interior polynomial exactness gives $z_1=xa_1$, and its multiplier equation is (5). The quotient by $\mathscr K_{\gamma,2}$ causes no further condition because $x\mathscr K_{\gamma,2}=0$ in cohomology.

Thus (4) is a bilinear map in the actual multiplier direction and the actual compatible cubic class. The target is the quotient (3), not the full tensor space $S_3\otimes A^*$. A nonzero product $\Delta z$ before passing to (3) need not obstruct a lift.

## Literal representative and gauge

Choose a literal cycle representative

$$
\widetilde a\in S_2\otimes\operatorname{Ann}(\gamma)^q
$$

for $a\in\mathcal T_{D,2}$. Balancedness supplies a unique

$$
p\in S_3\otimes E_{q-2},\qquad D x\widetilde a=\gamma p.
\tag{6}
$$

Multiplying by $x$ and using the balanced injection in exterior degree $q-1$ gives $xp=0$. Polynomial Koszul exactness therefore writes

$$
p=xu,\qquad u\in S_2\otimes E_{q-3}.
\tag{7}
$$

The ambiguity in $u$ is $u\mapsto u+xv$, with $v\in S_1\otimes E_{q-4}$. Changing the cycle representative by $\widetilde a\mapsto\widetilde a+\gamma\lambda$, $\lambda\in S_2$, changes $p$ by $-D x\lambda$. These changes leave (4) unchanged.

A lift exists precisely when there are

$$
\widetilde a_1\in S_2\otimes\operatorname{Ann}(\gamma)^q,
\qquad p_1\in S_3\otimes E_{q-2}
$$

such that

$$
\boxed{D x\widetilde a_1+\Delta x\widetilde a=\gamma p_1.}
\tag{8}
$$

Again $xp_1=0$, so $p_1=xu_1$ for a quadratic $u_1$ of exterior degree $q-3$. There is no independent omitted infinity condition: (8) is the BGG lifting equation at fixed $\gamma$, and (2) transfers it to the full compatible cubic quotient when the symplectic secondary presentation is used.

## Cohomological degree of the target

Put

$$
M_D=H/\operatorname{Ann}_H(D).
$$

The actual column surjectivity and its dual row injection give

$$
(M_D)^q=A,\qquad (M_D)^{q+1}\cong A^*,
$$

and no other nonzero degrees. The action of $x$ between these two layers is $L_D(x)=Dx$. The pairing induced by

$$
(a,b)\longmapsto\operatorname{top}(Dab)
$$

pairs the two layers perfectly; its total exterior degree before multiplication by $D$ is $2q+1$.

In internal degree $q+3$, the Cartan complex computing $\operatorname{Tor}_3^E(M_D,\mathbb C)$ has the portion

$$
0\longrightarrow \operatorname{Sym}^3R\otimes A
\longrightarrow \operatorname{Sym}^2R\otimes A^*.
$$

Dualizing by the displayed pairing identifies the differential, up to a fixed transpose sign, with (1). Consequently

$$
\boxed{
\mathcal C_{D,3}
\cong\operatorname{Tor}_3^E(M_D,\mathbb C)_{q+3}^{\,*}.
}
\tag{9}
$$

This is the linear Tor strand of the two-layer module. It differs from the nonlinear strand whose dual is $\mathcal T_{D,2}$, as recorded in the [column quotient theorem](20261027-level-column-quotient-and-nonlinear-strand.md#exact-nonlinear-strand). Formula (9) only identifies the first-order target; it does not assert its vanishing.

## Generic orbit direction

Write $q=2s+3$, $R=W\oplus\mathbb Cz$, $\dim W=6s+6$, and let $L\in\Lambda^2W$ be symplectic. Take $D_0=L^s$, and let $\mathcal O=\operatorname{GL}(R)D_0\subset E_{2s}$.

**Proposition.** There is a nonempty open of balanced coefficients $\gamma$, intersecting the established surjective-column and generator opens, such that

$$
\nu_{D_0,\Delta}=0
\qquad\text{for every }\Delta\in T_{D_0}\mathcal O.
\tag{10}
$$

To prove this, let $r_*$ be the maximum rank of $L_{D,2}$ on $\mathcal O\times\mathcal B$, where $\mathcal B$ is the balanced coefficient open. The cohomology spaces form vector bundles on $\mathcal B$, so rank conditions here are algebraic. The diagonal action of $\operatorname{GL}(R)$ preserves the rank. Transitivity on $\mathcal O$ therefore shows that, for the fixed $D_0$, a nonempty coefficient open achieves $r_*$.

Fix such a $\gamma$. The rank of $L_{D,2}$, with this $\gamma$ fixed and $D\in\mathcal O$, is at most $r_*$ everywhere and is $r_*$ on a neighborhood of $D_0$. Hence its kernel is a vector bundle there. Every kernel vector has a first-order lift in every orbit tangent direction. The exact obstruction criterion proves (10). All additional nonempty coefficient opens may be intersected with this one.

The genericity in this argument matters. Equivariance alone moves $\gamma$ together with $D$, and therefore does not prove (10) at an arbitrary fixed balanced coefficient.

## Normal multiplier component

The orbit of the corank-one two-form $L$ is open in $\Lambda^2R$. Differentiating its $s$-th power gives

$$
T_{D_0}\mathcal O=L^{s-1}\Lambda^2R.
\tag{11}
$$

The omitted scalar $s$ is nonzero. Multiplication by $L^{s-1}$ is injective on $\Lambda^2R=\Lambda^2W\oplus zW$, by symplectic Lefschetz injection on each summand. Thus the tangent space in (11) has dimension $\binom{3q-2}{2}$.

Equations (4) and (10) give the actual factorization

$$
\boxed{
\frac{\Lambda^{q-3}R}{L^{s-1}\Lambda^2R}
\otimes\mathcal U_{D_0,3}
\longrightarrow
\operatorname{Tor}_3^E(M_{D_0},\mathbb C)_{q+3}^{\,*}.
}
\tag{12}
$$

Write $P_W^j$ for the symplectic primitive $j$-forms on $W$. Lefschetz decomposition makes the coefficient quotient in (12) explicit:

$$
\boxed{
\frac{\Lambda^{2s}R}{L^{s-1}\Lambda^2R}
\cong
\bigoplus_{r=0}^{s-2}L^rP_W^{2s-2r}
\;\oplus\;
z\bigoplus_{r=0}^{s-2}L^rP_W^{2s-1-2r}.
}
\tag{13}
$$

For $s=1$, both sums are empty. Thus unrestricted multiplier variation adds no generic direction beyond the symplectic orbit when $q=5$; the maximum rank over the full multiplier space already occurs on that orbit. For $s\ge2$, the first new components are $L^{s-2}P_W^4$ and $zL^{s-2}P_W^3$, together with the higher primitive components displayed in (13).

## Actual conormal product

Use the canonical perfect pairing of $S_j$ with $\operatorname{Sym}^jR$, normalized so that multiplication by a coordinate is adjoint to differentiation in its dual variable. Let

$$
\partial=\sum_i e_i\wedge\frac{\partial}{\partial y_i}:
\operatorname{Sym}^3R\otimes A
\longrightarrow
\operatorname{Sym}^2R\otimes B
$$

be the actual Cartan differential. Dualizing (1) gives

$$
\mathcal C_{D,3}^*
=\{\eta\in\operatorname{Sym}^3R\otimes A:D\partial\eta=0\}.
\tag{14}
$$

Set

$$
\mathcal W_D
=\operatorname{im}\partial
\cap(\operatorname{Sym}^2R\otimes K_D).
\tag{15}
$$

Thus $\partial$ maps (14) onto $\mathcal W_D$. Both the image condition and the requirement that every coefficient lie in the actual column kernel are retained in (15).

Let $z=xa\in\mathcal U_{D,3}$. For $w\in\mathcal W_D$, define

$$
\Pi_z(w)=-\langle a,w\rangle_{\mathrm{pol},\wedge}
\in E_{2q+1}.
\tag{16}
$$

The notation means contraction of the polynomial factors followed by exterior multiplication of the cohomology coefficients. In dual polynomial bases it is minus the sum of the products of corresponding coefficients. Each coefficient of $a$ has exterior degree $q$ and each coefficient of $w$ has degree $q+1$.

These products have literal, representative-independent values in $E_{2q+1}$. Indeed, changing either cycle representative by a $\gamma$-boundary gives zero when multiplied by the other cycle. If $a$ is changed by $k\in\mathscr K_{\gamma,2}$, choose $\eta$ with $\partial\eta=w$. Polynomial adjunction and the odd exterior degree of $k$ give

$$
-\langle k,\partial\eta\rangle_{\mathrm{pol},\wedge}
=\langle xk,\eta\rangle_{\mathrm{pol},\wedge}=0:
$$

every coefficient of $xk$ is a $\gamma$-boundary and every coefficient of $\eta$ is a $\gamma$-cycle. Consequently (16) depends only on $z$, with the entire principal quadratic kernel removed.

For $\eta\in\mathcal C_{D,3}^*$, the exact pairing identity is

$$
\boxed{
\langle\nu_{D,\Delta}(z),\eta\rangle
=\operatorname{top}\!\left(\Delta\,\Pi_z(\partial\eta)\right).
}
\tag{17}
$$

The minus sign in (16) comes from moving the exterior vector past the degree-$q$ coefficient of $a$. A different fixed Cartan sign convention changes that sign but not any image or annihilator below.

Let $\mathcal L_z\subset E_t$ be the space of multiplier directions admitting a first-order lift of this particular $z$, with $\gamma$ fixed. Equations (4) and (17), together with the perfect exterior pairing $E_t\times E_{2q+1}\to E_n$, yield

$$
\boxed{
\mathcal L_z=\Pi_z(\mathcal W_D)^\perp,
\qquad
\operatorname{codim}_{E_t}\mathcal L_z
=\dim\Pi_z(\mathcal W_D).
}
\tag{18}
$$

This gives the exact conormal image of the actual moving-syzygy incidence. It uses the Cartan image in (15), rather than independent choices of the quadratic coefficients in $K_D$.

At the generic symplectic-power point of (10), every orbit tangent direction belongs to $\mathcal L_z$. Thus

$$
\boxed{
\Pi_z(\mathcal W_{D_0})
\subseteq
\ker\!\left[
L^{s-1}:E_{2q+1}\longrightarrow E_{n-2}
\right].
}
\tag{19}
$$

Indeed, annihilation by all $L^{s-1}\eta_2$, $\eta_2\in E_2$, is equivalent by the perfect $E_2$ pairing to $L^{s-1}\Pi_z(w)=0$. The target degree is exactly $(2q+1)+(2s-2)=n-2$. The kernel in (19) is the dual of the normal coefficient quotient in (12).

The remaining task is to show that the actual product image in (18) is nonzero for a nonzero residual class, or to control its dimension uniformly. A multiplication-rank bound before quotienting by $D_0x(S_2\otimes A)$, or before imposing (15), does not provide that conclusion. No such rank bound is established here.
