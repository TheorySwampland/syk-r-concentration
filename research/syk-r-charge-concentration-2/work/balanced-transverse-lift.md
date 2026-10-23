# Balanced transverse lift and dual common kernel

Date: 2026-10-23. Author: Lacia research team. Status: exact dual map and cycle-lifting hierarchy; no upper bound on the remaining common kernel is proved. The unit entry was reread in full. No finite instance or numerical rank calculation was used.

This note supplements the [Schubert surface](fixed-syzygy-schubert-surface.md), keeping its same fixed three-space $W=\langle\beta,h,u\rangle$ and actual transverse coefficients. It identifies the degree in which the surface map is dual to a lifting obstruction, and records the higher obstructions which must be retained when comparing it with a raw degree-$q$ kernel cap.

## Balanced setup

Let $T=R\oplus A$, with $\dim A=3$ and $\dim R=3q-2$, and put $r=q-2$. Choose $A$ in the general open supplied by the [restriction-core theorem](restriction-core-quotient-cap.md#uniform-quotient-cap), so that $b=\beta_R$ gives an isomorphism
$$
B:\Lambda^{q-1}R\longrightarrow\Lambda^{2q-1}R.
$$
Choose it also in the constant-rank open used by the surface note. Use a basis $x_1,x_2,x_3$ of $A$, placing all $x_j$ factors to the left of coefficients on $R$.

Write $b_0=b$, $b_1=h_R$, $b_2=u_R$, and $c_j=c_{0j}$ for the first transverse coefficient of $\beta$. On $E=\Lambda^{q-1}R$, define the actual operators
$$
A_i=B^{-1}\circ(b_i\wedge),\qquad A_0=1.
$$
The pairing $\operatorname{top}(bef)$ on $E$ is symmetric and nondegenerate. Each $A_i$ is self-adjoint. As proved in the surface note, $W^2=0$ forces
$$
c_{ij}=A_i c_j,\qquad [A_1,A_2]c_j=0.
\tag{1}
$$
Thus the three first transverse maps share the same two operators and use three vectors in their commutator kernel.

## Dual common-kernel map

Put $J=\operatorname{Ann}(W_R)\subset\Lambda R$ and retain $M_s,Z_s,C_s$ from the surface note. A choice of volume on $R$ gives
$$
Z_r^*\cong
\frac{W^*\otimes\Lambda^{2q}R}
{\{(b_i v)_i:v\in\Lambda^qR\}},
\qquad
C_{r-1}^*\cong J^{q+1}.
\tag{2}
$$
Signs in the first identification can be absorbed in the common source coordinate. In these identifications, the transpose of the actual $j$th surface map is
$$
P_j^*:J^{q+1}\longrightarrow Z_r^*,\qquad
v\longmapsto[(c_{ij}v)_i].
\tag{3}
$$
Indeed, the pairing with $a=(a_i)\in Z_r$ is $\operatorname{top}\sum_i c_{ij}a_i v$. In particular, if $g_A=\dim\bigcap_j\ker P_j$, then
$$
\boxed{\quad
(\ker\Phi_A)^*\cong
\operatorname{coker}\left[
\Lambda^qR\oplus(J^{q+1})^3
\longrightarrow W^*\otimes\Lambda^{2q}R
\right],\quad}
\tag{4}
$$
where the map sends $(v,v_1,v_2,v_3)$ to
$$
\left(b_i v+\sum_{j=1}^3(A_i c_j)v_j\right)_{i=0}^2.
$$
The constant-rank socle identity in the surface note further shows that (3) kills $RJ^q$. Hence it factors through
$$
G=J^{q+1}/RJ^q,
$$
and (4) is equivalently the cokernel of $\bigoplus_jP_j^*:G^3\to Z_r^*$. The dimension identity on the lower annihilator degree is
$$
\dim J^q
=\binom{3q-2}{q}-3\binom{3q-2}{q-2}+\dim Z_r.
\tag{5}
$$
This follows directly by dualizing $M_r$; it does not bound the generator quotient $G$ or the rank of (3).

There is a useful literal interpretation of (3). For $v\in J^{q+1}$, multiplication by $b$ from degree $q$ is surjective, by duality with its degree-$(q-2)$ injection. Choose $p\in\Lambda^qR$ with $bp=c_jv$. The class in (3) can then be represented, after eliminating its $b$ component, by
$$
\bigl(c_{1j}v-b_1p,\ c_{2j}v-b_2p\bigr),
\tag{6}
$$
modulo $\{(b_1z,b_2z):z\in\operatorname{Ann}(b)^q\}$. It vanishes exactly when $v+x_jp$ can be chosen to annihilate all three actual generators modulo $x_j^2$. Thus the dual surface map governs the **first-order lift of degree-$(q+1)$ common annihilators**.

## Degree-$q$ cycle lift

For comparison with the raw kernel cap, expand the same coefficient fully:
$$
\beta=b+\sum_jx_jc_j+\sum_{j<k}x_jx_ke_{jk}+x_1x_2x_3f,
\tag{7}
$$
where $\deg c_j=q-1$, $\deg e_{jk}=q-2$, and $\deg f=q-3$. Put $H=\operatorname{Ann}(b)^q$. A prospective degree-$q$ cycle has the unique expansion
$$
v+\sum_jx_jv_j+\sum_{j<k}x_jx_kv_{jk}+x_1x_2x_3v_{123}.
$$
Its zero- and first-order equations are
$$
v\in H,\qquad v_j=B^{-1}(c_jv).
\tag{8}
$$
For each pair, define
$$
Q_{jk}(v)=e_{jk}v+c_jv_k-c_kv_j.
\tag{9}
$$
One has $bQ_{jk}(v)=0$. The second-order equation is
$$
bv_{jk}=-Q_{jk}(v).
$$
Consequently the second obstruction is the class
$$
\overline Q_{jk}(v)\in
H_b^{2q-2}
=\frac{\operatorname{Ann}(b)^{2q-2}}{b\Lambda^{q-2}R}.
\tag{10}
$$
All $v_{jk}$, when they exist, are unique because $b$ injects in degree $q-2$.

The pairing of (9) with $w\in H$ is alternating in $v,w$. Indeed, the $e_{jk}vw$ term is alternating, and the other two terms become
$$
\langle v_k,w_j\rangle-\langle v_j,w_k\rangle
$$
for the symmetric pairing on $E$. Moreover $b\in H$ lies in the radical of each resulting form. This describes the second obstruction using three alternating forms on $H/\mathbb Cb$; it does not make them freely chosen forms.

Let $H_2$ be the common kernel of the three maps (10). For $v\in H_2$, use the unique second primitives to define
$$
\begin{aligned}
\Omega(v)={}&c_1v_{23}-c_2v_{13}+c_3v_{12}\\
&-e_{12}v_3+e_{13}v_2-e_{23}v_1+fv.
\end{aligned}
\tag{11}
$$
The identity $\beta^2=0$, together with the already solved lower coefficients, gives $b\Omega(v)=0$. The final equation is $bv_{123}=\Omega(v)$, so the third obstruction is
$$
\overline\Omega:H_2\longrightarrow
H_b^{2q-3}
=\frac{\operatorname{Ann}(b)^{2q-3}}{b\Lambda^{q-3}R}.
\tag{12}
$$
Again the final primitive is unique when it exists. Projection to the zero-order coefficient therefore proves the exact identification
$$
\boxed{\qquad
\operatorname{Ann}(\beta)^q
\cong\ker\bigl(\overline\Omega:H_2\to H_b^{2q-3}\bigr).
\qquad}
\tag{13}
$$
Injectivity follows successively from the injectivity of $b$ in degrees $q-1,q-2,q-3$. Surjectivity follows by the displayed reconstruction. This is an identity for raw kernels, including the incoming coefficient line.

## Remaining comparison

The raw degree-$q$ cap controls the kernel in (13). The surface common kernel is instead the cokernel in (4), involving degree-$(q+1)$ annihilator generators and only first transverse coefficients. Even with the balanced inverse available, the raw cap cannot be substituted directly for a bound on $g_A$: the second-order coefficients $e_{jk}$ and the third-order coefficient $f$ still enter (10)–(13). These are coefficients of the same actual $\beta$, and the corresponding higher equations for $h,u$ must also hold.

The exact maps (4) and (13) make the missing comparison explicit. No estimate connecting their dimensions strongly enough to establish the sufficient $g_A$ bound is proved here.

## Balanced principal generation

The balanced hypothesis gives a stronger structural description of the principal annihilator on $R$:

$$
\boxed{\qquad
\operatorname{Ann}(b)=\bigl(H\bigr),
\qquad H=\operatorname{Ann}(b)^q.
\qquad}
\tag{14}
$$

Thus all its minimal generators occur in degree $q$. This is the balanced specialization of the primitive method in the [all-line socle note](all-line-socle-gap.md#primitive-proof); here the lower gap of $b$ itself suffices.

Write $\mathcal E=\Lambda R$ and $m=3q-2$. We first prove

$$
\operatorname{soc}(\mathcal E/(b))_d=0
\qquad(d\le2q-3).
\tag{15}
$$

For $d<q-1$, a socle representative $z\in\mathcal E_d$ satisfies $vz=0$ for every $v\in R$, because these products have degree below $q$. Since $d<m$, this forces $z=0$.

For $q-1\le d\le2q-3$, put $s=d+1-q\le q-2$. There are unique primitives

$$
vz=ba_v,\qquad a_v\in\Lambda^sR.
$$

Uniqueness follows from the lower gap, and makes $v\mapsto a_v$ linear. Comparing the equations after multiplication by $w$ and $v$ gives

$$
b(wa_v+va_w)=0.
$$

The coefficient degree is $s+1\le q-1$, so

$$
wa_v+va_w=0.
$$

Choose a basis $e_i$ of $R$ with dual contractions $\iota_i$. Contracting and summing this identity gives

$$
(m-s+1)a_v
=v\sum_i\iota_i a_{e_i}.
$$

Consequently $a_v=va$ for one $a\in\Lambda^{s-1}R$; at $s=0$ the contraction sum is zero and all primitives vanish. Since $q$ is odd, substitution gives $v(z+ba)=0$ for every $v$. The degree is below $m$, hence $z=-ba$. This proves (15).

Exterior duality identifies

$$
\left(
\frac{\operatorname{Ann}(b)^j}
{R\operatorname{Ann}(b)^{j-1}}
\right)^*
\cong
\operatorname{soc}(\mathcal E/(b))_{m-j}.
$$

For $j\ge q+1$, the socle degree is at most $2q-3$, so (15) eliminates these generators. For $j<q$, the annihilator vanishes by the lower gap. This proves (14).

## Relative linear relation

Principal generation makes the remaining common-annihilator generator quotient explicit. Put

$$
\theta:H\longrightarrow(\Lambda^{2q}R)^2,\qquad
\theta(z)=(b_1z,b_2z),\qquad
F=H/J^q,
$$

so $J^q=\ker\theta$. Let

$$
L_b=\ker\left(R\otimes H
\longrightarrow\Lambda^{q+1}R\right)
$$

be the principal linear-relation space, and let $\overline L_b$ denote its image in $R\otimes F$. Then

$$
\boxed{\quad
G\cong
\frac{
\ker\left[
\nu:R\otimes F\longrightarrow(\Lambda^{2q+1}R)^2
\right]}
{\overline L_b},
\qquad
\nu(\ell\otimes[z])=(\ell b_1z,\ell b_2z).
\quad}
\tag{16}
$$

Indeed, (14) makes $R\otimes H\to\operatorname{Ann}(b)^{q+1}$ surjective. Quotienting its source by $R\otimes J^q$ and then by the image of $L_b$ gives

$$
\frac{R\otimes F}{\overline L_b}
\cong
\frac{\operatorname{Ann}(b)^{q+1}}{RJ^q}.
$$

The kernel of multiplication by both $b_1,b_2$ on the right is $J^{q+1}/RJ^q=G$. The corresponding map on the left is $\nu$, up to one common sign. This also shows directly that $\overline L_b\subset\ker\nu$.

Thus $G$ measures linear relations in the pair-image module $\theta(H)$ that are not inherited from principal relations in $H$. The identities $W_R^2=0$ imply $W_R\subset J^q$, but do not prove that every relation in (16) is inherited.

## Commutator presentation

For every $z\in H$, extend the balanced operator notation by

$$
A_z=B^{-1}\circ(z\wedge):E\longrightarrow E.
$$

Given $v\in J^{q+1}$, use (14) to choose a presentation

$$
v=\sum_s\ell_s z_s,\qquad \ell_s\in R,\quad z_s\in H.
$$

A primitive of $c_jv$ is

$$
p=-\sum_s\ell_s A_{z_s}c_j,\qquad bp=c_jv.
$$

Substitution into (6) expresses the same dual surface map by

$$
\boxed{\quad
P_j^*(v)=
\left[
\left(
\sum_s\ell_s B[A_{z_s},A_1]c_j,\;
\sum_s\ell_s B[A_{z_s},A_2]c_j
\right)
\right],
\quad}
\tag{17}
$$

where the quotient is by $\{(b_1t,b_2t):t\in H\}$. The identity behind this formula is

$$
c_{ij}z-b_iA_zc_j
=B[A_z,A_i]c_j.
$$

The presentation retains the same actual operators and transverse vectors. Its independence of the chosen principal presentation follows also from the intrinsic formula (3); on the general constant-rank open, the map factors through $G$ as already proved there.

The quantitative requirement is still that these three commutator-image spaces span at least

$$
\dim Z_{q-2}-\frac12\binom{3q-1}{q-2}
$$

dimensions in $Z_{q-2}^*$. Neither principal generation nor the relative presentation (16) establishes that rank. The [small-product consequence of the principal conormal bound](principal-conormal-quotient-cap.md#small-product-and-isotropic-subspace) supplies larger actual zero-product families. For such a family containing $b$, each first transverse coefficient column is determined by one $c\in E$ and must satisfy $[A_i,A_j]c=0$ for all generator pairs. Controlling the common kernel of this actual commutator space, with its higher lifting equations retained, remains the missing step.
