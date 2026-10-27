# Bottom Cartan test and mixed lift

Date: 2026-10-27. Author: Lacia research team.

Status: an exact limitation of the bottom joint-annihilator Cartan test, together with a two-stage criterion for completing an actual mixed Cartan cycle. The bottom test recovers only the established leading normal obstruction. A lift of contracted crossproducts into the full conormal image is not proved. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual setup

Let $q=2s+3\ge5$ be odd and write

$$
R=W\oplus\mathbb Cz,\qquad \dim W=3q-3,\qquad
D=L^s,\qquad \gamma=\beta+z\alpha.
$$

The exterior degrees of $\alpha,\beta$ are $q-1,q$. Retain the same actual coefficient pair throughout. Put

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1},
\qquad K_D=\ker[D:B\to H^{2q-2}],
$$

$$
J=\operatorname{Ann}_{\Lambda W}(D,\alpha,\beta),
\qquad S=\operatorname{Sym}(R^*),\qquad x=v+\tau z.
$$

Assume the established balanced and actual column opens. The generic compatible cubic has a representative in the [two-pencil normal form](20261027-leading-normal-tor-obstruction.md#actual-residual-and-quotient)

$$
h=\tau g,\qquad
g=g_0(v)+\tau g_1(v)+\tau^2g_2,
\qquad \Theta=vg_0\in\operatorname{Sym}^3(W^*)\otimes J_{q+1}.
\tag{1}
$$

The associated class $b\in\mathcal U_{D,3}$ has the literal cycle representative

$$
\boxed{b=xg.}
\tag{2}
$$

Indeed, in the full-column transfer the $z$-component of $b$ is $h=\tau g$, while $xb=0$. Its pure-$W$ component is therefore $vg$.

## Literal balanced correction

The polynomial $g$ need not itself be a $\gamma$-cycle. Since $\gamma xg=0$, one has $x\gamma g=0$. Ambient polynomial Koszul exactness gives

$$
\gamma g=xr,\qquad
r\in S_1\otimes\Lambda^{2q-1}R.
$$

Use the balanced isomorphism

$$
\Gamma=\gamma:\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R
$$

and set $k=\Gamma^{-1}r$. Then

$$
\boxed{a=g+xk,\qquad \gamma a=0,\qquad xa=xg=b.}
\tag{3}
$$

The sign follows from $\gamma x=-x\gamma$. Thus $a\in S_2\otimes A$ is an actual quadratic source for the cubic class.

Split $k=k_0+zk_1$, with exterior degrees $q-1,q-2$. The two components of the literal cycle (3) are

$$
a_W=g+vk_0,\qquad
a_z=\tau k_0-vk_1.
\tag{4}
$$

In particular,

$$
a_W(0,v)=g_0(v)+vk_0(0,v),\qquad
a_z(0,v)=-vk_1(0,v).
\tag{5}
$$

Different choices of $r$ change $a$ by a member of the full principal quadratic kernel. The conormal product below is already defined modulo that kernel.

## Bottom joint-annihilator test

Use Cartan divided powers, dual to ordinary polynomial powers. Write $\partial_W$ and $\partial_R$ for the Cartan differentials. The actual conormal test space is

$$
\mathcal W_D
=\operatorname{im}\!\left[
\partial_R:\Gamma^3R\otimes A\to\Gamma^2R\otimes B
\right]\cap(\Gamma^2R\otimes K_D).
\tag{6}
$$

The [two-strand Tor theorem](20261025-linear-exterior-presentation-conormal.md#two-tor-strands) gives $\operatorname{Tor}_2^{\Lambda R}(H,\mathbb C)_{q+3}=0$. Consequently

$$
\boxed{
\mathcal W_D=
\ker\!\left[
\partial_R:\Gamma^2R\otimes K_D
\longrightarrow R\otimes H^{q+2}
\right].
}
\tag{7}
$$

Every literal bottom Cartan cycle

$$
w\in Z_2^W(J)_{q+1}
=\ker\!\left[
\partial_W:\Gamma^2W\otimes J_{q+1}
\to W\otimes J_{q+2}
\right]
$$

maps into (7). An injection of this literal cycle space into cohomology is not required.

The [full conormal formula](20261027-column-normal-deformation-obstruction.md#actual-conormal-product) is

$$
\Pi_b(w)=-\langle a,w\rangle_{\mathrm{pol},\wedge}
\in\Lambda^{2q+1}R.
$$

For the bottom test just specified, the polynomial contraction sees only the $\tau^0$ coefficient of $a$. Both correction terms in (5) pair to zero by Cartan adjunction and $\partial_Ww=0$. Therefore

$$
\boxed{
\Pi_b(w)=-\langle g_0,w\rangle_{\mathrm{pol},\wedge}
\in\Lambda^{2q+1}W,
\qquad [\Pi_b(w)]_z=0.
}
\tag{8}
$$

This is a literal exterior-product identity. In the original pairing with $a$, boundaries in either cohomology factor disappear because the other factor is a $\gamma$-cycle.

For a multiplier direction $\Delta=D_1+z\eta$, with $D_1\in\Lambda^{q-3}W$ and $\eta\in\Lambda^{q-4}W$, equation (8) gives

$$
\operatorname{top}_R(D_1\Pi_b(w))=0,\qquad
\operatorname{top}_R(z\eta\Pi_b(w))
=-\operatorname{top}_W\!\left(\eta\langle g_0,w\rangle_{\mathrm{pol},\wedge}\right),
\tag{9}
$$

using the volume convention $\operatorname{top}_R(zu)=\operatorname{top}_W(u)$. The first equality also follows from degree: its pure-$W$ product would have degree $3q-2>\dim W$.

Thus this entire bottom test supplies exactly the dual pairing for the [leading normal map](20261027-leading-normal-tor-obstruction.md), and supplies no pure-$W$ conormal component.

## Exact mixed completion

Let $y_z^{[i]}$ denote the divided powers dual to $\tau^i$. Every candidate in $\Gamma^2R\otimes K_D$ has a unique expansion

$$
w=w_0+y_z w_1+y_z^{[2]}w_2,
\qquad
w_0\in\Gamma^2W\otimes K_D,\quad
w_1\in W\otimes K_D,\quad
w_2\in K_D.
$$

Since $\partial_R=\partial_W+z\partial_{y_z}$, equation (7) is exactly

$$
\boxed{
\partial_Ww_0+zw_1=0,\qquad
\partial_Ww_1+zw_2=0.
}
\tag{10}
$$

The equalities take values in $W\otimes H^{q+2}$ and $H^{q+2}$, respectively. All coefficients must belong to the actual $K_D$. Conversely, every triple satisfying (10) belongs to $\mathcal W_D$ and has an actual lift in $\Gamma^3R\otimes A$, by the Tor vanishing used in (7).

For a prescribed $w_0$, this gives a precise two-stage obstruction. Put

$$
U=H^{q+2},\qquad K_z=\ker[z:K_D\to U].
$$

The first obstruction is

$$
[\partial_Ww_0]\in W\otimes(U/zK_D).
\tag{11}
$$

If it vanishes, choose $w_1$ satisfying the first equation in (10). Then $\partial_Ww_1$ lies in $\ker[z:U\to H^{q+3}]$, because $z\partial_W=-\partial_Wz$. The second obstruction is the well-defined class

$$
\boxed{
[\partial_Ww_1]\in
\frac{\ker[z:U\to H^{q+3}]}{zK_D+WK_z}.
}
\tag{12}
$$

Indeed, changing $w_1$ by an element of $W\otimes K_z$ changes its differential by $WK_z$. The denominator in (12) lies in $\ker z$. Vanishing of (12) is equivalent to adjusting $w_1$ and then choosing $w_2$ to solve the second equation in (10).

Both (11) and (12) concern the full column kernel. The linear resolution of $J$ does not by itself solve these lifting equations.

## Crossproduct still requires a lift

The [potential-elimination theorem](20261027-actual-invisible-potential-elimination.md) and the [Cartan boundary pairing](20261027-cartan-cycle-generator-and-detection-gap.md#boundary-pairing) imply that a nonzero actual residual missed by the leading map has $\Theta J_{q+1}\ne0$. Its crossproducts have exterior degree $2q+2$ on $W$. Double contraction gives the degree $2q$ appropriate to the $z$-component of a pure-$W$ conormal product.

That degree match does not supply a member of (7). In particular, for $j\in J_{q+1}$ and a contraction $\iota_u$, the exact identity is

$$
\gamma\,\iota_u j=(\iota_u\gamma)j,
\tag{13}
$$

so a contracted coefficient need not be a $\gamma$-cycle. Nor does an arbitrary Cartan boundary in $\Gamma^2W\otimes J_{q+2}$ have coefficients in $K_D\subset H^{q+1}$.

The required bridge must construct corrected coefficients in $K_D$, satisfy (10), and preserve the proposed projected crossproduct under the actual conormal pairing. Equation (8) shows why retaining only the original bottom-$J$ cycles cannot establish that bridge. At $q=5$, the normal multiplier quotient is empty, as in the full conormal theorem. No inclusion of double-contracted crossproducts in $\Pi_b(\mathcal W_D)$, no normal-rank bound, and no new cubic vanishing are asserted here.
