# Constant secondary kernel and quadratic Schur reduction

Date: 2026-10-27. Author: Lacia.

Status: exact description of the constant kernel by actual $\beta$-cohomology, an exact reduction of the first-compatible quadratic equations, and a conditional one-dimensional bound. No generic corank bound for the constant matrix is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. This note retains the same actual coefficient pair in every equation and uses the [compatible cubic normal form](20261027-compatible-cubic-quadratic-normal-form.md) as an established input.

## Constant kernel

Put

$$
q=2s+3\ge5,\quad N=6s+6,\quad E=\Lambda W,\quad
D=L^s,\quad V=E^{q-3}/\mathbb CD,\quad
M=(D:E^q\xrightarrow{\sim}E^{2q-3})^{-1}.
$$

Fix $\alpha\in E^{q-1}$ and $\beta\in E^q$. A top exterior volume identifies the annihilator of $D$ in $E^{2q}$ with $V^*$. The actual constant matrix and its kernel are

$$
A_\beta=\beta M\beta:V\longrightarrow V^*,
\qquad K_\beta=\ker A_\beta.
\tag{1}
$$

Indeed, $A_\beta D=\beta^2=0$ and $DA_\beta=0$. For representatives $x,y$, writing $w_x=M(\beta x)$ gives

$$
\langle x,A_\beta y\rangle
=\int_W Dw_xw_y
=-\langle y,A_\beta x\rangle.
\tag{2}
$$

Thus $A_\beta$ is alternating. Its corank has the parity of $\dim V$; injectivity is impossible whenever $\dim V$ is odd.

Define the actual cohomology

$$
H_\beta^r=
\frac{\ker[\beta:E^r\longrightarrow E^{r+q}]}
{\beta E^{r-q}},
$$

with negative exterior degrees zero. For $\beta\ne0$, there is a canonical exact sequence

$$
\boxed{
0\longrightarrow
\operatorname{Ann}(\beta)_{q-3}
\longrightarrow K_\beta
\xrightarrow{\ [c]\mapsto[M(\beta c)]\ }
\ker[D:H_\beta^q\longrightarrow H_\beta^{2q-3}]
\longrightarrow0.
}
\tag{3}
$$

The first arrow is the quotient map to $V$ and is injective because $D\beta\ne0$. For $c\in K_\beta$, $w_c=M(\beta c)$ is a $\beta$-cycle and $Dw_c=\beta c$. Changing $c$ by $tD$ changes $w_c$ by $t\beta$, so the middle arrow is well defined. Its kernel consists precisely of $c$ such that $w_c=t\beta$, equivalently $c-tD\in\operatorname{Ann}(\beta)_{q-3}$. Conversely, if a $\beta$-cycle $w\in E^q$ has $Dw=\beta c$, then $w=M(\beta c)$ and $c\in K_\beta$. This proves (3).

In particular, identifying $K_\beta$ with the displayed cohomological kernel requires the additional hypothesis $\operatorname{Ann}(\beta)_{q-3}=0$.

That hypothesis holds on a nonempty generic odd-coefficient open. Indeed, apply the established [actual-tensor Gram incidence criterion](20261027-full-even-primitive-injection.md#actual-rank-stratum) to ordinary exterior multiplication

$$
E^q\times E^{q-3}\longrightarrow E^{2q-3}.
$$

All three spaces are irreducible under the compact unitary group, and the tensor is nonzero. After normalizing the source Gram to the identity, put

$$
a=\binom{3q-3}{q}
=\binom{3q-3}{2q-3},
\qquad
b=\binom{3q-3}{q-3}.
$$

Both coefficient and target Grams are $(b/a)I$, so their incidence slope is

$$
\frac{2b}{a}
=\frac{q-2}{2(2q-1)}<\frac14<1.
$$

Thus a generic actual $\beta$ acts injectively in degree $q-3$. On this open, (3) identifies $K_\beta$ exactly with the odd-degree mirror Lefschetz defect

$$
K_\beta\simeq
\ker[D:H_\beta^q\longrightarrow H_\beta^{2q-3}].
$$

The two cohomological degrees sum to $\dim W$. This generic lower injection removes the left term of (3); it supplies no bound for the remaining mirror defect.

The matrix also has the exact gauge invariance

$$
A_{\beta+D\eta}=A_\beta\qquad(\eta\in E^3).
\tag{4}
$$

Indeed $M((\beta+D\eta)c)=M(\beta c)+\eta c$, and the cross terms cancel because $\beta\eta=-\eta\beta$; the remaining term contains $\eta^2=0$. Thus this gauge cannot improve the constant corank.

## Actual compressed cross row

Write the full reduced matrix as

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha)
=\tau^2A_\beta-\tau B_v+C_v,
$$

where

$$
B_v=\beta M(v\alpha)+(v\alpha)M\beta,
\qquad C_v=(v\alpha)M(v\alpha).
\tag{5}
$$

All three matrices are alternating maps $V\to V^*$. If a reduced quadratic has the form

$$
\chi(\tau,v)=\tau^2c+\tau b(v)+d(v),
$$

its top two equations are $c\in K_\beta$ and $A_\beta b=B_vc$. For $k,c\in K_\beta$, the necessary compression of the latter equation is the actual form

$$
\boxed{
\langle k,B_vc\rangle
=\int_W v\alpha\bigl(k w_c-c w_k\bigr),
\qquad w_k=M(\beta k),\quad\beta w_k=0.
}
\tag{6}
$$

To check the sign, the first summand of $B_v$ pairs as
$\int_W\beta k\,M(v\alpha c)=\int_Ww_kv\alpha c=-\int_Wv\alpha c w_k$.
Changing either representative by a multiple of $D$ leaves $k w_c-c w_k$ unchanged, using $Dw_k=\beta k$. Consequently (6) is a well-defined $W^*$-valued alternating form on $K_\beta$. Every actual $c$ lies in its common radical over all $v$. No independence of these forms as $v$ varies is asserted.

## Exact quadratic reduction

The fixed leading-coefficient space is

$$
\mathcal F_2=
\{va(v):a\in W^*\otimes E^{q-4}\}
\subset\operatorname{Sym}^2(W^*)\otimes V.
\tag{7}
$$

The displayed quotient map is injective on this space: if $va(v)=Df(v)$, multiplication by $v$ gives $vD f(v)=0$, hence $f=0$. The compatible normal form identifies $\mathcal Y_2/(\tau D S_1)$ with the reduced quadratics satisfying $T\chi=0$ and $d\in\mathcal F_2$. In this space $C_vd(v)=0$ automatically, so the exact remaining rows are

$$
A_\beta c=0,\qquad
A_\beta b=B_vc,\qquad
A_\beta d=B_vb-C_vc,\qquad
C_vb-B_vd=0.
\tag{8}
$$

Choose $V=K_\beta\oplus H$. Let $\pi_K,\pi_H$ denote restriction of a covector to the two summands; $A_H:H\to H^*$ is invertible. Define

$$
R_v=A_H^{-1}\pi_H B_v:V\longrightarrow H,
\qquad
S_v=A_H^{-1}\pi_H(B_vR_v-C_v):V\longrightarrow H.
\tag{9}
$$

Then (8) is equivalent to choosing

$$
c\in K_\beta,\qquad
k_1\in W^*\otimes K_\beta,\qquad
k_2\in\operatorname{Sym}^2(W^*)\otimes K_\beta
$$

and setting

$$
\boxed{
b=k_1+R_vc,\qquad
d=k_2+R_vk_1+S_vc,
}
\tag{10}
$$

subject to all four conditions

$$
\boxed{\begin{aligned}
\pi_KB_vc&=0,\\
\pi_K\bigl[B_vk_1+(B_vR_v-C_v)c\bigr]&=0,\\
C_v(k_1+R_vc)-B_v(k_2+R_vk_1+S_vc)&=0,\\
k_2+R_vk_1+S_vc&\in\mathcal F_2.
\end{aligned}}
\tag{11}
$$

This is an exact parametrization by the first three coefficients at the $\tau$-axis. The first two lines are the solvability conditions for the two applications of $A_H^{-1}$; the third is the last nonautomatic row; the fourth retains the actual infinity condition. The parameters are recovered as $c$, the $K_\beta$ component of $b$, and the $K_\beta$ component of $d$.

If $\dim K_\beta=1$, both compressed conditions in the first two lines of (11) vanish identically. The restrictions of $B_v$ and $C_v$ to a line are zero, and

$$
\left.B_v\right|_{K\times H}
A_H^{-1}
\left.B_v\right|_{H\times K}=0
\tag{12}
$$

because the middle inverse is alternating and the result is a scalar alternating form. Thus a hypothetical minimal odd corank supplies no obstruction in these first two compressed rows. The last two conditions in (11) remain essential.

## Conditional one-dimensional bound

Suppose the same actual pair satisfies

$$
\dim K_\beta=1,
\qquad
\ker[T:S_1\otimes V\longrightarrow S_3\otimes V^*]=0.
\tag{13}
$$

Then the reduced polynomial kernel is a free rank-one module over $S=\mathbb C[\tau]\otimes\operatorname{Sym}(W^*)$. Indeed $\dim V$ is odd, so the alternating matrix $T$ has corank at least one over the fraction field of $S$. Its specialization $T_{1,0}=A_\beta$ has corank one, so its fraction-field corank is exactly one. Choose a nonzero homogeneous polynomial kernel vector and divide its entries by their greatest common divisor to obtain a primitive vector $\omega$. Any other kernel vector is a rational multiple of $\omega$; writing that multiple in coprime numerator and denominator shows that its denominator divides every entry of $\omega$. Thus the multiple is polynomial and

$$
\ker_S T=S\omega.
$$

Condition (13) forces $\deg\omega\ge2$. Therefore

$$
\boxed{
\dim_\mathbb C\ker[T:S_2\otimes V\longrightarrow S_4\otimes V^*]\le1,
\qquad
\dim_\mathbb C\mathcal U_{D,3}\le1
}
\tag{14}
$$

in the fixed-column setting where the compatible cubic normal form applies. The second inequality follows from its injection into the reduced raw quadratic kernel, with no assertion that the latter's generator satisfies the infinity condition.

The [raw degree-one theorem](20261027-unrestricted-odd-linear-kernel-vanishing.md) supplies the second condition in (13) generically for odd $q\ge23$. The first condition is unproved: neither (3), the Schur reduction, nor that theorem supplies a generic corank-one witness. Thus (14) is conditional, and no new cutoff or cubic vanishing follows here.
