# The conormal comparison for two relative ternary quadrics

Date: 2026-10-28. Status: the scalar ideal-square identity, actual conormal resolution, critical derived comparison, and residual intersection formula below are proved. They do not bound the remaining intersection. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. The collision lead supplied the all-factor filename [spin-compound-factor-inverse.md](spin-compound-factor-inverse.md) and the exact remaining target in [spin-compound-next-tor.md](spin-compound-next-tor.md). This branch uses a distinct conormal-module comparison. It preserves the actual inverse-system image, the fixed body quadratic, all relative coefficient maps, and all derived corrections.

## The two quadrics and the image correction

Let $h\ge2$, $q=2h+1$, $S=\mathbb C[x_1,x_2,x_3]$, and $\mathfrak m=S_+$. Standard S degree one has physical exterior degree two. For the actual relative spin plane write

$$
\Omega=\Omega_g,\qquad P=P_g,\qquad I=I_g=(P_1,\ldots,P_q),\qquad A=A_g=S/I.
$$

The scalar inverse system is the $(h-1)$st power of the relative dual quadratic. The complete exterior body $\mathcal B=\Lambda W$ is held fixed; its ternary quadratic and all Cartan relation maps are those of the body decomposition. No simultaneous change of these two quadrics is made.

Let $F=M_{1,g}$ without its later shift. The accepted image theorem is the actual map

$$
F\xrightarrow{\sim}\operatorname{im}
\bigl[\Omega:A\otimes U\to A(1)\otimes U\bigr].
\tag{1}
$$

Define the actual cokernel and kernel correction

$$
C=\operatorname{coker}\bigl[\Omega:A\otimes U\to A(1)\otimes U\bigr],
\qquad K_A=\ker(A\otimes U\to F).
\tag{2}
$$

Thus $0\to F\to A(1)\otimes U\to C\to0$ and $0\to K_A\to A\otimes U\to F\to0$ are genuine short exact sequences. Taking images after derived tensor is not asserted.

## A common infinitesimal thickening for every relative quadric

The scalar Pfaffian resolution identifies

$$
\operatorname{coker}\bigl[\Omega:S(-1)\otimes U\to S\otimes U\bigr]
\cong I(h),\qquad [v]\mapsto P^{\mathsf T}v.
$$

Tensoring this cokernel presentation with A is right exact. Hence, with $C_0=C(-1)$,

$$
\boxed{C_0\cong(I/I^2)(h),\qquad C\cong(I/I^2)(h+1).}
\tag{3}
$$

This is a cokernel identification, so it uses no image/base-change interchange.

The scalar apolar Hilbert function is

$$
\dim A_j=\min\left\{\binom{j+2}{2},\binom{2h-j}{2}\right\}
\quad(0\le j\le2h-2).
$$

The proved first-factor inverse system gives

$$
\dim F_j=q\min\left\{\binom{j+2}{2},\binom{2h-j-1}{2}\right\}
\quad(0\le j\le2h-3).
$$

Equation (1) therefore yields the exact cokernel profile

$$
\boxed{\dim(C_0)_j=
\begin{cases}q(j+1),&0\le j\le h-1,\\0,&\text{otherwise}.\end{cases}}
\tag{4}
$$

Indeed $(C_0)_j$ has dimension $q\dim A_j-\dim F_{j-1}$, with the negative piece zero.

By (3)--(4), $(I/I^2)_j=0$ for $j\ge2h$. Since $A_j=0$ there and $I^2$ has no degree below $2h$, this proves

$$
\boxed{I_g^2=\mathfrak m^{2h}\qquad\text{for every invertible relative }g.}
\tag{5}
$$

Moreover $\dim\operatorname{Sym}^2U=\binom{2h+2}{2}=\dim S_{2h}$, so the actual product map

$$
\boxed{\operatorname{Sym}^2\operatorname{span}(P_g)\xrightarrow{\sim}S_{2h}}
\tag{6}
$$

is an isomorphism. In particular every relative scalar quadric is presented inside the same ring

$$
T=S/\mathfrak m^{2h},\qquad
0\longrightarrow I_g/\mathfrak m^{2h}\longrightarrow T\longrightarrow A_g\longrightarrow0.
\tag{7}
$$

The kernel is square-zero. Its embedding still depends on g. Replacing it by an abstract vector space would lose the relative-quadric information that (7) retains.

## An actual conormal resolution

Fix the invariant orthogonal spin basis, so $\Omega^{\mathsf T}=-\Omega$. For matrices put

$$
\operatorname{Sym}Z=(Z+Z^{\mathsf T})/2,
\quad\operatorname{Alt}Z=(Z-Z^{\mathsf T})/2,
\quad c_\Omega X=-\tfrac12\operatorname{tr}(X\Omega)
\quad(X^{\mathsf T}=-X).
$$

The convention agrees with $c_\Omega\alpha_i=hP_i$ and the saved one-factor identity
$\alpha_i\Omega=Pe_i^{\mathsf T}-P_iI_U$.

**Theorem.** The actual module C in (2) has the minimal free resolution

$$
\boxed{
\begin{aligned}
0\longrightarrow&S(-h-1)\otimes\Lambda^2U
\xrightarrow{d_3}S(-h)\otimes\operatorname{End}U\\
\xrightarrow{d_2}&
\bigl(S\otimes U\bigr)\oplus
\bigl(S(1-h)\otimes\operatorname{Sym}^2U\bigr)
\xrightarrow{d_1}S(1)\otimes U\longrightarrow C\longrightarrow0,
\end{aligned}}
\tag{8}
$$

with literal polynomial maps

$$
\boxed{
d_3(X)=X\Omega,\qquad
d_2(Z)=(ZP,-\Omega Z+Z^{\mathsf T}\Omega),\qquad
d_1(u,S)=\Omega u+SP.
}
\tag{9}
$$

**Proof.** First consider the presentation of $\mathfrak m^{2h}$ in the actual basis (6). Its linear relation map is

$$
\operatorname{End}U/\mathbb CI_U\longrightarrow
S_1\otimes\operatorname{Sym}^2U,
\qquad Z\longmapsto\Omega Z-Z^{\mathsf T}\Omega.
\tag{10}
$$

It is injective on constant matrices. If $\Omega Z=Z^{\mathsf T}\Omega$, then $\Omega ZP=0$, so the exact polynomial kernel $\ker\Omega=SP$ gives $ZP=aP$ with a constant scalar a. Linear independence of the Pfaffian coordinates gives $Z=aI_U$.

The dimension of (10) is $q^2-1$, exactly the dimension of the linear relations among all degree-$2h$ monomials. The maximal-ideal power is generated with linear relations: in a monomial basis, every least-common-multiple relation decomposes along successive exchanges of one variable between degree-$2h$ monomials. Thus (10) generates its entire relation module.

Its next syzygies are $X\mapsto X\Omega\bmod\mathbb CI_U$ for skew X. This map is injective over S: if $X\Omega=aI_U$, multiplication by P gives $a=0$; over the fraction field a skew X annihilating the rank-$(q-1)$ image of $\Omega$ has rank at most one, hence is zero. The Hilbert numerator

$$
1-q(h+1)t^{2h}+(q^2-1)t^{2h+1}-qh,t^{2h+2}
$$

of $S/\mathfrak m^{2h}$ shows that these syzygies exhaust the kernel. This proves the required exact presentation of the common truncation, without choosing independent Pfaffian products.

For C, any skew-matrix multiple of P is already an $\Omega$ image, because $\Omega DP(B)=-BP$. Hence the symmetric P multiples, together with $\Omega$, give the presentation $d_1$ in (9).

If $\Omega u+SP=0$, multiplication by $P^{\mathsf T}$ gives a relation among the products (6). The preceding relation calculation writes $S=-\Omega Z+Z^{\mathsf T}\Omega$ for some polynomial Z. Then $\Omega(u-ZP)=0$, so $u-ZP=aP$; adding $aI_U$ to Z gives $(u,S)=d_2Z$.

If $d_2Z=0$, the same relation calculation writes $Z=X\Omega+aI_U$. The equation $ZP=0$ forces $a=0$. Thus $Z=d_3X$. The preceding fraction-field argument proves injectivity of $d_3$. All nonzero entries have positive degree for $h\ge2$, proving minimality. $\square$

## Critical comparison with the next scalar Tor

Put

$$
n=2h+2,\qquad d=2h,\qquad D=2h+4,\qquad e=4h+2.
\tag{11}
$$

The critical pure-factor groups in the next-Tor note are

$$
\mathcal H_i=\operatorname{Tor}_i^S(F,\mathcal B)_e
=\operatorname{Tor}_i^S(F(h-1),\mathcal B)_D.
$$

Use the common nonempty relative open from the product-kernel note, where the first factor is injective on $\Lambda^2U\otimes\mathcal B_d$. Intersect also the scalar-Tor vanishing opens inherited from the matched body calculation. In particular,

$$
\operatorname{Tor}_1^S(A,\mathcal B)_{e+2}=0.
\tag{12}
$$

The matched body first Tor ends at $4h+2$, and its spectator copy at $4h+3$, so (12) follows there and hence on a nonempty relative open.

The conormal resolution gives the exact actual space

$$
\boxed{
\mathcal C:=\operatorname{Tor}_2^S(C,\mathcal B)_e
=
\frac{\{Z\in\operatorname{End}U\otimes\mathcal B_n:
ZP=0,\ \Omega Z=Z^{\mathsf T}\Omega\}}
{\{X\Omega:X\in\Lambda^2U\otimes\mathcal B_d\}}.}
\tag{13}
$$

Its third Tor in degree e is zero, since it is the kernel of $X\mapsto X\Omega$ on precisely the alternating source where the first factor is injective.

Write the next scalar Tor with an external U factor in row-matrix convention:

$$
\mathcal V=
\frac{\{Y\in\operatorname{End}U\otimes\mathcal B_n:Y\Omega=0\}}
{\{vP^{\mathsf T}:v\in U\otimes\mathcal B_2\}}.
\tag{14}
$$

This is the transpose convention for the actual next scalar kernel in the product note; no generic subspace is substituted. The short exact sequence $0\to F\to A(1)\otimes U\to C\to0$ yields

$$
\boxed{0\longrightarrow\mathcal H_2
\xrightarrow{j}\mathcal V
\xrightarrow{\theta}\mathcal C
\xrightarrow{\zeta}\mathcal H_1
\longrightarrow0.}
\tag{15}
$$

Every map has a concrete representative. Let
$\mathcal K=\Lambda^2\Omega-\Omega c_\Omega/h$
be the actual corrected pure-factor map. Then

$$
\boxed{
j([X])=\left[\Omega X+\frac{c_\Omega X}{h}I_U\right],
\qquad
\theta([Y])=\left[\frac{Y^{\mathsf T}-\operatorname{tr}(Y)I_U}{2}\right].}
\tag{16}
$$

The first expression is a scalar Tor cycle when $\mathcal KX=0$, and an $\alpha v$ boundary maps to $vP^{\mathsf T}$. The second sends a scalar boundary to the conormal boundary $\alpha_v\Omega/2$.

For completeness, a chain lift of the actual quotient $A(1)\otimes U\to C$ has successive components

$$
I_U,\quad
Z\mapsto(-DP(\operatorname{Alt}Z),\operatorname{Sym}Z),\quad
Y\mapsto(Y^{\mathsf T}-\operatorname{tr}Y,I_U)/2,\quad
v\mapsto\alpha_v/2.
\tag{17}
$$

The only further identity required to verify the middle square is the differentiated Pfaffian covariance
$DP(Y\Omega+\Omega Y^{\mathsf T})=(\operatorname{tr}Y)P-Y^{\mathsf T}P$.
Thus (15) is an actual derived comparison, rather than the image of a chosen operator on scalar Tor.

The injection j also has a direct proof. If its displayed representative is $vP^{\mathsf T}$, trace gives $c_\Omega X/h=P^{\mathsf T}v$. Transposition and the one-factor identity then give $X\Omega=\alpha_v\Omega$. First-factor injectivity forces $X=\alpha_v$, so the pure-factor class is zero. This proves, in this degree, the vanishing of the correction that could otherwise lie in the kernel of the image-induced Tor map.

## The scalar-matrix map and the retained inhomogeneous term

Set

$$
\mathcal P_n=\{\chi\in\mathcal B_n:P\chi=0\},
\qquad
\mathcal A_n=(A\otimes_S\mathcal B)_n.
$$

There is an actual scalar-matrix map, not asserted to be injective,

$$
\iota:\mathcal P_n\longrightarrow\mathcal C,\qquad
\chi\longmapsto[\chi I_U].
\tag{18}
$$

The inverse of the trace transformation in (16) is

$$
Y_Z=2Z^{\mathsf T}-\frac{\operatorname{tr}Z}{h}I_U.
$$

Normalize the connecting sign in (15) by
$\zeta[Z]=-[Y_Z\Omega]$.
This is a genuine $DP$-cycle by the two equations in (13). For a scalar matrix it gives

$$
\boxed{\kappa=h\,\zeta\iota,\qquad
\kappa(\chi)=[\Omega\chi]\in\mathcal H_1.}
\tag{19}
$$

Consequently the next-Tor note's two actual spaces have the exact conormal description

$$
\boxed{
\ker\kappa=\iota^{-1}(\operatorname{im}\theta),
\qquad
\operatorname{coker}\kappa
\cong\frac{\mathcal C}{\operatorname{im}\theta+\operatorname{im}\iota}.}
\tag{20}
$$

These images are supplied by the same $\Omega_g,P_g$ and the fixed body; they are not allowed to move independently.

Let $\chi\in\ker\kappa$. Choose $[Y]\in\mathcal V$ lifting $\iota\chi$, and choose representatives with

$$
\frac{Y^{\mathsf T}-\operatorname{tr}Y,I_U}{2}
=\chi I_U+X\Omega.
\tag{21}
$$

Then literal matrix multiplication and trace give

$$
\mathcal K(2hX)=-\Omega\chi,
\qquad
\chi-\frac{c_\Omega(2hX)}h
=-h(\operatorname{tr}Y+2\chi).
\tag{22}
$$

Thus the full inhomogeneous connecting map is retained as

$$
\boxed{
\bar\delta(\chi)=-h[\operatorname{tr}Y+2\chi]
\quad\text{in}\quad
\mathcal A_n/\operatorname{im}\ell,}
\tag{23}
$$

where $\ell[X]=[c_\Omega X/h]$ is the actual pure-factor contraction. Formula (22) constructs an allowed lift, so independence of choices is exactly the established connecting-map independence, not a choice of a new complement.

## One exact intersection for the whole noncanonical source

Trace defines a well-defined map $\tau:\mathcal V\to\mathcal A_n$, because $\operatorname{tr}(vP^{\mathsf T})$ is an I multiple. On the same common open where the next-Tor note identifies $\mathcal T_{\rm alt}=\ker\delta$, there is an exact isomorphism

$$
\boxed{
\mathcal T_{\rm alt}\cong
\left\{([Y],\chi)\in\mathcal V\oplus\mathcal P_n:
\theta[Y]=\iota\chi,\quad
\tau[Y]+2[\chi]=0\text{ in }\mathcal A_n\right\}.}
\tag{24}
$$

To prove it, an actual R-cycle $(X_0,\chi)$ from the next-Tor note gives

$$
Y=\frac1h\left(\Omega X_0-
\left(\chi-\frac{c_\Omega X_0}{h}\right)I_U\right).
\tag{25}
$$

It satisfies $Y\Omega=0$. Its conormal class satisfies (21) with $X=X_0/(2h)$, and its trace equation is exactly $\delta=0$ by (22). A gradient boundary changes Y by a scalar canonical boundary.

Conversely, a pair in (24) admits (21); then $(2hX,\chi)$ is an actual R-cycle with zero connecting class. For fixed representatives, X is unique because $X\mapsto X\Omega$ is injective on the actual alternating source. Changing the representative Y by $vP^{\mathsf T}$ changes X by $\alpha_v/2$, hence changes the R-cycle by a gradient boundary. This proves (24).

In the even body sector, the perfect pairings in the next-Tor note rewrite its symmetric residual form as

$$
\mathscr B(\psi,\chi)
=-h\int_Z\psi\bigl(\operatorname{tr}Y_\chi+2\chi\bigr),
\tag{26}
$$

where $Y_\chi$ is any conormal lift in (21). It is the same lift-independent symmetric form, now expressed through the actual conormal intersection. In particular its other term is exactly the quotient in (20). No positivity or generic transversality of these images is inferred.

## The spectator gain and the remaining comparison

The companion [relative-quadric jet interface](relative-quadric-jet-interface.md) proves the new uniform vanishing

$$
\operatorname{Tor}_2^S(F(h-1),z\Lambda Z)_D=0
$$

on a nonempty relative-g open for every $h\ge2$. In that sector, (15) makes $\theta$ injective. Therefore a scalar class $\iota\chi$ lying in its image has a unique next-scalar-Tor lift $[Y]$, and the remaining noncanonical source is exactly the trace condition in (24). The inhomogeneous term has not disappeared.

The even body sector still requires control of both the actual quotient $\mathcal C/(\operatorname{im}\theta+\operatorname{im}\iota)$ and the radical of (26). The fixed thickening (7) and the explicit resolution (8) give a commutative-algebra comparison for the two relative quadrics, while keeping every image map and derived correction. They do not yet give an upper bound for either remaining space.

No full second-compound rank, RC conclusion, numerical rank calculation, finite parameter enumeration, RESULT edit, or commit is asserted here.
