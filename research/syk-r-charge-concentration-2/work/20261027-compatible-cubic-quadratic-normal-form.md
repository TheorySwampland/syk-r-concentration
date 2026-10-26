# Compatible cubic and quadratic normal form

Date: 2026-10-27. Author: Lacia research team.

Status: an exact generic normal form for compatible raw cubics, valid for every odd $q\ge5$, and an exact identification of their quotient with the remaining second-infinity obstruction of first-compatible raw quadratics. The leading cubic coefficient is eliminated using the established fixed-vector joint divisibility theorem. The remaining obstruction is retained; its vanishing is not proved.

The [unit entry](../ENTRY.md) and the [actual fixed-column transfer](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md) were read in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. This note concerns compatible polynomial degree three, not the separate unrestricted degree-one theorem.

## Literal compatibility

Let

$$
q=2s+3\ge5,\qquad \dim W=6s+6,\qquad E=\Lambda W,
\qquad D=L^s,
\qquad M=(D:E^q\xrightarrow{\sim}E^{2q-3})^{-1}.
$$

Use the actual coefficients $\alpha\in E^{q-1}$ and $\beta\in E^q$, and put

$$
\delta_{\tau,v}=\tau\beta-v\alpha,\qquad
T_{\tau,v}=\delta_{\tau,v}M\delta_{\tau,v},
\qquad S=\mathbb C[\tau]\otimes\operatorname{Sym}(W^*).
$$

All coefficient spaces in this note are literal exterior spaces, before dividing out scalar multiples of $D$. For $m=2,3$, define

$$
\mathcal Z_m=
\left\{\xi\in S_m\otimes E^{q-3}:
T\xi=0,\quad v\xi(0,v)=0,\quad vh_\xi(0,v)=0\right\},
\qquad
h_\xi=-\frac{M(\delta\xi)}{\tau}.
\tag{1}
$$

The first infinity condition makes $h_\xi$ polynomial. Since the coefficients of $M$ are constant, its polynomial degree is $m$. Also

$$
T\xi=-\tau\delta h_\xi,
$$

so $T\xi=0$ is equivalent to $\delta h_\xi=0$ once the first infinity condition holds.

The scalar subspaces $\tau D S_{m-1}$ belong to $\mathcal Z_m$. Under the scalar change

$$
\xi' =\xi+\tau Df,
\qquad f\in S_{m-1},
$$

the companion changes by

$$
\boxed{h_{\xi'}=h_\xi-\delta f.}
\tag{2}
$$

## Cubic coefficient equation

Expand a compatible cubic as

$$
\xi(\tau,v)=\xi_0(v)+\tau\xi_1(v)
+\tau^2\xi_2(v)+\tau^3\xi_3,
\qquad \deg_v\xi_i=3-i.
$$

The first infinity condition gives a polynomial Koszul lift

$$
\xi_0(v)=v\lambda(v),
\qquad
\lambda\in\operatorname{Sym}^2W^*\otimes E^{q-4}.
$$

The lift is defined modulo $\lambda\mapsto\lambda+v\mu(v)$ with $\mu$ linear and of exterior degree $q-5$. Set

$$
A_2(v)=\alpha\xi_1(v)+\beta\lambda(v).
$$

Direct multiplication, including the odd sign $\beta v=-v\beta$, gives

$$
\boxed{
\begin{aligned}
h_0&=M(vA_2),\\
h_1&=M(v\alpha\xi_2-\beta\xi_1),\\
h_2&=M(v\alpha\xi_3-\beta\xi_2),\\
h_3&=-M(\beta\xi_3),
\end{aligned}
\qquad
h_\xi=h_0+\tau h_1+\tau^2h_2+\tau^3h_3.
}
\tag{3}
$$

The second infinity condition is $vh_0=0$. The full cubic equation, after that condition, is exactly

$$
\boxed{
\beta h_0=v\alpha h_1,\qquad
\beta h_1=v\alpha h_2,\qquad
\beta h_2=v\alpha h_3,\qquad
\beta h_3=0.
}
\tag{4}
$$

The remaining coefficient $v\alpha h_0=0$ is already implied by $vh_0=0$. Every row in (3)--(4) uses the same actual pair.

## Eliminating the leading coefficient

Use the [fixed-vector divisibility theorem](20261027-joint-strong-symbol-socle.md#fixed-vector-divisibility): for every prescribed nonzero $e\in W$, there is a nonempty open in the full coefficient-pair space such that

$$
\boxed{
\alpha u+\beta w\in(e,D)
\quad\Longrightarrow\quad
u\in eE^{q-4}+\mathbb CD,\qquad
w\in eE^{q-5}.
}
\tag{5}
$$

Only this fixed-vector assertion is needed here. No vanishing of a new vector-Koszul cohomology group is assumed.

Choose finitely many nonzero vectors whose evaluations determine homogeneous polynomials of degrees three and four on $W$, and intersect the corresponding nonempty opens (5). Such evaluation sets exist by finite-dimensional polynomial interpolation in arbitrary dimension. Their use is not a finite exterior instance calculation. The coefficient-pair space is irreducible, so the resulting open is nonempty.

For a compatible cubic, $vh_0=0$ gives a quadratic family $r_2(v)\in E^{q-1}$ with $h_0=vr_2$. Equation (3) then yields

$$
v\bigl(A_2-Dr_2\bigr)=0,
$$

and therefore $A_2(v)\in(v,D)$ for every prescribed vector. Apply (5) with $u=\xi_1(v)$ and $w=\lambda(v)$. At each interpolation vector,

$$
v\lambda(v)=0,\qquad
v\xi_1(v)\in\mathbb C vD.
$$

The first polynomial has degree three. The second proportionality is detected by the degree-four polynomial

$$
\bigl(v\xi_1(v)\bigr)\otimes(vD)
-(vD)\otimes\bigl(v\xi_1(v)\bigr).
$$

Interpolation makes both assertions valid identically. Multiplication by $D$ is injective on $W$, so $vD\ne0$ for $v\ne0$. The proportionality factor in the second assertion is a scalar quadratic polynomial $c_2(v)$. Indeed, choosing linear functionals that send $vD$ to the individual coordinates of $v$ shows that its rational proportionality factor times every coordinate is polynomial; their greatest common divisor is one. Homogeneity then gives degree two.

Polynomial Koszul exactness now gives linear families $a_1(v)\in E^{q-4}$ and $b_1(v)\in E^{q-5}$ with

$$
\boxed{
\lambda(v)=vb_1(v),\qquad
\xi_0(v)=0,\qquad
\xi_1(v)=va_1(v)+Dc_2(v).
}
\tag{6}
$$

In particular, the actual leading cubic coefficient vanishes; it has not been removed by a scalar boundary. The scalar $c_2$ in (6) is uniquely determined by $\xi_1$.

Subtract the allowed boundary $\tau Dc_2(v)$. The resulting cubic has the exact form

$$
\boxed{
\xi-\tau Dc_2=\tau\chi,
\qquad
\chi(\tau,v)=va_1(v)+\tau\xi_2(v)+\tau^2\xi_3.
}
\tag{7}
$$

It satisfies $T\chi=0$ and $v\chi(0,v)=0$. In this normalization, $h_{\xi-\tau Dc_2}(0,v)=0$ identically.

## Exact quotient and scalar gauge

Define the first-compatible raw quadratic space

$$
\mathcal Y_2=
\{\chi\in S_2\otimes E^{q-3}:T\chi=0,\quad v\chi(0,v)=0\}.
\tag{8}
$$

The second infinity condition is deliberately not included in this definition.

**Theorem.** On the nonempty coefficient open used above, multiplication by $\tau$ induces a canonical linear isomorphism

$$
\boxed{
\mathcal Y_2/(\tau D S_1)
\xrightarrow{\sim}
\mathcal Z_3/(\tau D S_2),
\qquad [\chi]\longmapsto[\tau\chi].
}
\tag{9}
$$

First, if $\chi\in\mathcal Y_2$, its companion $h_\chi$ is polynomial and

$$
h_{\tau\chi}=\tau h_\chi.
$$

Thus $\tau\chi$ satisfies both infinity conditions and belongs to $\mathcal Z_3$. Formula (7) proves surjectivity after the scalar quotient.

For the kernel, if $\tau\chi=\tau Df_2$ with $f_2\in S_2$, then $\chi=Df_2$. The first compatibility condition gives

$$
vD\,f_2(0,v)=0,
$$

so $f_2(0,v)=0$, and hence $f_2=\tau f_1$ for $f_1\in S_1$. Consequently

$$
\mathcal Y_2\cap D S_2=\tau D S_1,
$$

which proves injectivity in (9). An ordinary quotient of $\mathcal Y_2$ by $D S_2$ would be incorrect: $D S_2$ is not a subspace of $\mathcal Y_2$.

The inverse class is explicitly

$$
\boxed{[\xi]\longmapsto[\xi/\tau-Dc_2(v)].}
\tag{10}
$$

Division is legitimate because (6) proves $\xi_0=0$. If the representative changes by $\xi\mapsto\xi+\tau Df_2$, then $c_2$ changes by $f_2(0,v)$. The expression in (10) therefore changes by

$$
D\bigl(f_2(\tau,v)-f_2(0,v)\bigr)\in\tau D S_1.
$$

This verifies the full scalar gauge rather than discarding its pure-$v$ quadratic part.

## Remaining second-infinity obstruction

For $\chi\in\mathcal Y_2$, define the canonical map

$$
\Theta(\chi)=vh_\chi(0,v).
\tag{11}
$$

Its kernel is exactly $\mathcal Z_2$, by the literal definitions. The established [compatible quadratic theorem through the fixed-column transfer](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md#exact-transfer-to-the-homogeneous-secondary-matrix) gives, on its generic coefficient open,

$$
\mathcal Z_2=\tau D S_1.
$$

Intersect this open with the one used for (5)--(7). Then (9) and (11) give the exact identification

$$
\boxed{
\mathcal Z_3/(\tau D S_2)
\simeq\mathcal Y_2/\mathcal Z_2
\simeq\Theta(\mathcal Y_2).
}
\tag{12}
$$

The last space is the actual image with all quadratic rows retained. It is not a freely varying space of primitive cubic forms. In the balanced fixed-column setting of the transfer theorem, the same space is canonically identified with $\mathcal U_{D,3}$.

For an explicit formula, write

$$
\chi(\tau,v)=va(v)+\tau b(v)+\tau^2c,
$$

where $a,b$ are linear, of exterior degrees $q-4,q-3$, and $c\in E^{q-3}$ is constant. Define

$$
\begin{aligned}
g_0&=M\bigl(v(\alpha b+\beta a)\bigr),\\
g_1&=M(v\alpha c-\beta b),\\
g_2&=-M(\beta c).
\end{aligned}
\tag{13}
$$

Then $h_\chi=g_0+\tau g_1+\tau^2g_2$, and the exact raw quadratic equation is

$$
\boxed{
v\alpha g_0=0,\qquad
\beta g_0=v\alpha g_1,\qquad
\beta g_1=v\alpha g_2,\qquad
\beta g_2=0.
}
\tag{14}
$$

Let

$$
\alpha b(v)+\beta a(v)=Dr(v)+L^{s-1}p(v),
\qquad p(v)\in P_L^{q+1}W.
$$

Here $p$ is linear and is the actual joint primitive image of the same $a,b$. The Lefschetz formula gives

$$
\boxed{
\Theta(\chi)=\frac1s\rho_vp(v),
\qquad p(v)=C_\alpha(b(v))+C_\beta(a(v)).
}
\tag{15}
$$

In particular $\Theta(\chi)$ is a cubic polynomial with primitive exterior values. The first equation of (14), and the second after multiplication by $v$, imply

$$
\boxed{
\alpha\Theta(\chi)=0,\qquad
\beta\Theta(\chi)=0.
}
\tag{16}
$$

The last two rows of (14), and the actual definitions (13), remain part of the image condition in (12). Equations (15)--(16) alone are not asserted to characterize that image.

## Gauge of the normalized quadratic

The representation $\chi_0=va(v)$ permits

$$
a(v)\longmapsto a(v)+vb_0,
\qquad b_0\in E^{q-5}.
$$

This does not change $g_0$, because $v\beta v=0$, and therefore does not change $\Theta$. Thus the particular primitive representative $p(v)$ in (15) need not be unique, but its cubic symbol is canonical.

The remaining scalar gauge is exactly

$$
\chi\longmapsto\chi+\tau D\bigl(\ell(v)+\tau t\bigr),
$$

where $\ell$ is a scalar linear form and $t$ is a scalar. It fixes $\chi_0$, changes $b$ by $D\ell$ and $c$ by $Dt$, and changes $h_\chi$ by $-\delta(\ell+\tau t)$. Its value at $\tau=0$ changes by a multiple of $v\alpha$, so $vh_\chi(0,v)$ is unchanged. This checks directly that (11) descends to (9).

## Common-annihilator cycle

Let

$$
\mathcal C=\operatorname{Ann}_E(D,\alpha,\beta).
\tag{17}
$$

The primitive exterior degree of $\Theta(\chi)$ is $q+1=2s+4$. Therefore $D\Theta(\chi)=L^s\Theta(\chi)=0$. Together with (16), this puts its values in $\mathcal C_{q+1}$. Its definition $\Theta(\chi)=vh_\chi(0,v)$ also gives $v\Theta(\chi)=0$. Thus the remaining actual image has the canonical placement

$$
\boxed{
\Theta(\mathcal Y_2)\subseteq
\ker\!\left[
v:\operatorname{Sym}^3(W^*)\otimes\mathcal C_{q+1}
\longrightarrow
\operatorname{Sym}^4(W^*)\otimes\mathcal C_{q+2}
\right].
}
\tag{18}
$$

Since $D:E^q\to E^{2q-3}$ is an isomorphism, $\mathcal C_q=0$. Consequently there are no incoming Koszul boundaries from $\operatorname{Sym}^2(W^*)\otimes\mathcal C_q$ at (18). This records the actual obstruction as a common-annihilator cycle; it does not assert that every cycle in (18) lifts to $\mathcal Y_2$.

More precisely, put $Q=E/(D,\alpha,\beta)$ and fix a top exterior volume. Exterior duality identifies $\mathcal C_j$ with $Q_{N-j}^*$, where $N=\dim W=3q-3$. Dualizing the universal $v$-complex then gives

$$
H_d^j(\mathcal C)
\simeq
\operatorname{Tor}_d^E(Q,\mathbb C)_{N-j+d}^*.
$$

Here symmetric powers and Cartan divided powers are identified over $\mathbb C$. Since there are no incoming boundaries at (18), the fixed-column identification in (12) yields the canonical embedding

$$
\boxed{
\mathcal U_{D,3}
\simeq\Theta(\mathcal Y_2)
\lhook\joinrel\longrightarrow
\operatorname{Tor}_3^E(Q,\mathbb C)_{2q-1}^*.
}
\tag{19}
$$

The embedding does not assert that every Tor class lifts to an actual compatible cubic. The [penultimate quotient-cohomology theorem](20261027-penultimate-koszul-cubic-bridge.md#every-fixed-degree-of-the-joint-quotient) concerns $Q_{2q-5}$; its dual concerns $\operatorname{Tor}_i^E(\mathcal C,\mathbb C)_{q+2+i}$. This is a different module and strand from (19), so that theorem does not directly imply vanishing of the remaining obstruction.

## Scope

The leading cubic coefficient has been eliminated on a nonempty generic coefficient open for every odd $q\ge5$. Compatible cubic classes are now exactly first-compatible raw quadratic classes modulo their compatible quadratic subspace, with the explicit obstruction (15). Although $p(v)$ is linear, it is the joint image $C_\alpha b+C_\beta a$ of a quadratic source $\chi$; the prior raw degree-one vanishing theorem does not apply to $\Theta(\mathcal Y_2)$ or $\mathcal Y_2$.

The second infinity condition does not descend automatically when a cubic is divided by $\tau$: $h_{\tau\chi}=\tau h_\chi$ makes the cubic condition automatic even when $vh_\chi(0,v)\ne0$. Accordingly the known equality $\mathcal Z_2=\tau D S_1$ does not eliminate $\mathcal Y_2/\mathcal Z_2$. The remaining task is vanishing of the actual image in (12), with all same-coefficient rows (14) retained. No cubic vanishing or RC conclusion is drawn here.
