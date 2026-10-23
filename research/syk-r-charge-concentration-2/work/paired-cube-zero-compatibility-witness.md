# A paired-cube witness for zero compatibility

Date: 2026-10-23. Author: Lacia research team. Status: uniform theoretical witness, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

This note constructs an actual coefficient slice on which the projected tensor governing [zero compatibility](four-column-compatibility-net.md#zero-compatibility-and-the-remaining-alternative) is injective. It uses the [four-row and mixed-row primitive injection lemmas](primitive-row-compatibility-injection.md), together with explicit Lefschetz projection coefficients. The resulting open intersects the generic quartet and coefficient opens used in the compatibility argument.

## Statement

Let $q=2s+3\ge7$, $\dim W=6s+8$, and fix a symplectic form $\omega$ with multiplication operator $L$. Put

$$
B=\Lambda^{q-4}W/L^{s-1}W,\qquad
T=\ker\!\left[L:\Lambda^{2q-4}W\to\Lambda^{2q-2}W\right]
=L^{s-2}P_W^{q+3}.
$$

The Lefschetz decomposition is the direct sum

$$
\Lambda^{2q-4}W=L^{s-1}\Lambda^{q+1}W\oplus T.
$$

Write $\pi_T$ for projection along this decomposition. For $\beta\in\Lambda^qW$ define the actual map

$$
M_\beta:B\longrightarrow T,\qquad
[h]\longmapsto\pi_T(\beta h).
\tag{1}
$$

**Theorem.** There is a nonempty Zariski open of $(\beta,Q_2,Q_3,Q_4)$ for which

$$
\boxed{\qquad
[h]\longmapsto
\bigl(Q_2M_\beta[h],Q_3M_\beta[h],Q_4M_\beta[h]\bigr)
\quad\text{is injective.}
\qquad}
\tag{2}
$$

Thus one can first fix a generic quartet $Q_1=\omega,Q_2,Q_3,Q_4$ on the compatibility parameter open and then choose $\beta$ on a nonempty coefficient open. On the intersection with the accepted coefficient opens, the zero-compatibility subspace of the four-column kernel is zero.

For $q=5$, the same zero-compatibility conclusion follows directly from ambient injectivity of $L$ in degree $2q-4$. The theorem concerns zero compatibility; it does not eliminate the other compatibility types or prove the full four-column assertion.

## Coefficient slice

Split

$$
W=H\oplus U_1\oplus U_2\oplus U_3,
\qquad \dim H=6s+2,\qquad \dim U_i=2.
$$

Choose symplectic forms $x=\omega_H$ on $H$ and $\eta_i$ on $U_i$, so

$$
\omega=x+\eta_1+\eta_2+\eta_3.
$$

Take $Q_{i+1}=\eta_i$ for the witness. These quadrics are allowed to be special: the rank conclusion will subsequently be passed to a generic quartet by openness.

For each choice of one basis vector from every $U_i$, let $t_\sigma$ be the corresponding degree-three monomial. There are eight such monomials. Use actual coefficients

$$
\gamma_0,\gamma_1,\gamma_2,\gamma_3\in P_H^{2s+1},
\qquad
\delta_\sigma\in P_H^{2s},
$$

and set

$$
\boxed{\qquad
\beta=x\gamma_0+\eta_1\gamma_1+\eta_2\gamma_2+\eta_3\gamma_3
+\sum_\sigma t_\sigma\delta_\sigma.
\qquad}
\tag{3}
$$

All coefficients in this affine slice remain the same in every map and projection below.

Under the symplectic star, multiplication by $\eta_i$ on $T$ becomes contraction by $\eta_i^\sharp$ on $P_W^{q+3}$. Their common kernel is

$$
J=
\bigoplus_{S\subseteq\{1,2,3\}}
\left(\bigotimes_{i\in S}U_i\right)
\otimes P_H^{q+3-|S|}.
\tag{4}
$$

A primitive degree above $\dim H/2$ is interpreted as zero. Indeed, simultaneous contraction-kernel elements have no $\eta_i$ factor: each $U_i$ contributes either degree zero or one. The remaining primitivity equation is exactly primitivity on $H$.

Consequently (2) is equivalent to injectivity of $\pi_T(\beta h)$ modulo $L^{s-2}J$.

## Source sector and projection convention

Fix the set $S$ of planes contributing one vector, and write $k=|S|$. Every source component has the form

$$
\left(\bigotimes_{i\in S}u_i\right)
\sum_{I\subseteq S^c}\eta_I h_I,
\qquad
h_I\in\Lambda^{2s-1-k-2|I|}H.
\tag{5}
$$

Negative exterior degrees mean zero. The coefficient

$$
\beta_{\mathrm{pair}}=x\gamma_0+\sum_i\eta_i\gamma_i
$$

preserves $S$. The degree-three part of (3) kills any source term containing a paired factor $\eta_i$, and otherwise sends $k$ single-vector planes to $3-k$ single-vector planes. The source and target therefore split into two invariant blocks:

$$
\{k=0,3\},\qquad \{k=1,2\}.
\tag{6}
$$

There is no quotient target with $k=3$: its entire primitive component belongs to $J$.

All projection coefficients below come from the following uniform model. Fix an $H$-primitive vector $z$ of degree $d$. Its $H$-Lefschetz string is

$$
\mathbb C[x]/(x^{a+1})\,z,
\qquad a=3s+1-d.
$$

Tensor it with the remaining paired planes, represented by commuting variables $\eta_i$ satisfying $\eta_i^2=0$. The relevant quotient is by multiplication by $(x+\sum\eta_i)^{s-1}$. Comparing its coefficients gives the displayed projection relations. Coefficients are taken in the unscaled bases $x^jz$, so multiplication by another $x$ preserves the primitive coefficient whenever the resulting string vector is nonzero.

## Auxiliary primitive row

The following small row maps are generically injective. Their coefficient slot is $P_H^{2s+1}$ in every row; products are projected onto the stated primitive summand.

| Row count | Source in each row | Target primitive degree | Product Lefschetz exponent | Range |
| --- | --- | --- | --- | --- |
| $2$ | $\Lambda^{2s-3}H$ | $2s+2$ | $s-2$ | $s\ge2$ |
| $3$ | $\Lambda^{2s-2}H$ | $2s+1$ | $s-1$ | $s\ge2$ |
| $1$ | $\Lambda^{2s-6}H/\mathbb Cx^{s-3}$ | $2s+3$ | $s-4$ | $s\ge4$ |
| $1$ | $\Lambda^{2s-3}H/x^{s-2}H$ | $2s+4$ | $s-3$ | $s\ge4$ |

Here a negative exponent is never used. These are applications of the same balanced row incidence argument as in the companion lemma note. A short verification is included to fix the actual tensors.

Write a source summand as $x^uP_H^d$, and let the target summand be $x^vP_H^c$. Put

$$
j=v-u=\frac{2s+1+d-c}{2}.
$$

Choose the highest-weight source $x^ue_1\cdots e_d$, a subset $J\subseteq\{1,\ldots,d\}$ of size $j$, and a disjoint isotropic set $Z$ of size $2s+1-j$. The coefficient $f_Je_Z$ is primitive. Its product with the source has the form

$$
\pm x^u\zeta\prod_{i\in J}(e_if_i),
\qquad \zeta\in P_H^c.
$$

Applying symplectic contraction $v$ times gives a nonzero multiple of $\zeta$. Hence the indicated primitive coupling is nonzero. In the two quotient-source rows, precisely the removed lowest primitive summand would require $j<0$; every retained summand has the required nonnegative $j$ and enough complementary indices.

For the dimension estimates put $R=\binom{6s+2}{2s+1}$ and $a=\dim P_H^{2s+1}$. Then $a/R>3/4$, and successive downward binomial ratios are at most $1/2$. The balanced incidence slopes for the first three rows are respectively less than $5/24$, $2/3$, and $7/384$. For the last row, its source dimension is less than $R/16$, while

$$
\frac{\dim P_H^{2s+4}}R
=\frac{6(4s+1)(2s+1)(s-2)}
{(2s+2)(2s+3)(2s+4)}>1
\qquad(s\ge4),
$$

so its slope is less than $7/48$. All slopes are strictly below one.

For several independent row coefficients, equivariance under $\operatorname{Sp}(H)$ and the unitary group mixing the rows makes the coefficient slot irreducible. Rescaling the pairwise inequivalent source primitive blocks balances the source Gram operator. The ordinary differentiated-rank-stratum argument therefore proves generic injection in each case. No matrix entry is varied independently of these actual exterior coefficients.

## The one-pair remainder

Consider $k=2$, so one paired plane remains. Write its form as $\eta$, and the source as $h_0+\eta h_1$. Only $x\gamma_0+\eta\gamma_1$ contributes. The non-$J$ target is $P_H^{2s+2}$. Its two coefficient positions are $x^{s-1}z$ and $\eta x^{s-2}z$, while the image of $(x+\eta)^{s-1}z$ has coefficient vector $(1,s-1)$.

Consequently the target map is, up to a nonzero scalar, the primitive projection of

$$
\gamma_0\bigl(xh_1-(s-1)h_0\bigr)+\gamma_1h_0
$$

onto $x^{s-2}P_H^{2s+2}$. The first auxiliary row theorem forces $h_0=0$ and $xh_1=0$. Ambient injectivity of $x$ in this degree gives $h_1=0$.

This proves injection of every $k=2$ source sector when the degree-three coefficient part is zero.

## The two-pair remainder

For $k=1$, let the two paired forms be $\eta_a,\eta_b$ and write the source as

$$
h_0+\eta_a h_a+\eta_b h_b+\eta_a\eta_b h_{ab}.
$$

The lower non-$J$ primitive target is $P_H^{2s+1}$. Its projection coefficients at paired degrees zero, one, and two are

$$
\ell_0=s(s-1),\qquad \ell_1=-(s-1),\qquad \ell_2=1.
\tag{7}
$$

These follow by requiring the functional to vanish on $(x+\eta_a+\eta_b)^{s-1}$ times each of $xz,\eta_az,\eta_bz$.

Put $A=s-1$. The resulting map is the three-row primitive projection of

$$
\gamma_0H_0+\gamma_aH_a+\gamma_bH_b,
$$

where

$$
\begin{aligned}
H_0&=sA h_0-Ax(h_a+h_b)+x^2h_{ab},\\
H_a&=-A h_0+xh_b,\\
H_b&=-A h_0+xh_a.
\end{aligned}
\tag{8}
$$

The second auxiliary row theorem forces all three expressions to vanish. If $s>2$, this gives

$$
h_0=x^2v,\qquad
h_a=h_b=A xv,\qquad
h_{ab}=A(A-1)v,
\qquad v\in\Lambda^{2s-6}H.
\tag{9}
$$

When this last exterior degree is zero, (9) is already the forced source $(x+\eta_a+\eta_b)^{s-1}$ times the fixed single vector. When $s=2$, the absent $h_{ab}$ term and (8) give that same forced source directly.

For the remaining range, take the target component antisymmetric under interchange of the two paired planes. It is represented by $(\eta_a-\eta_b)P_H^{2s+3}$. Because

$$
(\eta_a-\eta_b)(\eta_a+\eta_b)=0,
$$

the contribution of (9) to this component is a nonzero scalar times the primitive projection of

$$
(\gamma_a-\gamma_b)v
$$

onto $x^{s-4}P_H^{2s+3}$. The third auxiliary row theorem forces $v\in\mathbb Cx^{s-3}$. Thus the only kernel in a $k=1$ sector is the forced direction $L^{s-1}U_i$.

There are finitely many choices of the remaining planes. Each required row condition is the pullback of a nonempty coefficient open under a surjective linear map from $(\gamma_0,\ldots,\gamma_3)$. Their intersection is nonempty. Hence the entire $\{k=1,2\}$ block is injective modulo the forced source when all $\delta_\sigma$ vanish. Injection is an open condition on the full slice (3), so it persists on a nonempty open after the degree-three coefficients are allowed to vary.

## The zero-single and three-single block

Write the $k=0$ source as

$$
h=\sum_{I\subseteq\{1,2,3\}}\eta_Ih_I,
\qquad h_I\in\Lambda^{2s-1-2|I|}H,
$$

and put

$$
x_I=x^{|I|}h_I\in\Lambda^{2s-1}H,\qquad A=s-1.
\tag{10}
$$

Write the $k=3$ source coefficients as $g_\sigma\in\Lambda^{2s-4}H$. Fixed signs and the complementary pairing of the degree-three monomials can be absorbed into the labels of the independent $\delta_\sigma$. Their product contributes exactly

$$
\eta_1\eta_2\eta_3\sum_\sigma\delta_\sigma g_\sigma.
\tag{11}
$$

The paired coefficient acting on a $k=3$ source and the degree-three coefficient acting on a $k=0$ source both land in $J$. Thus (11) is the only cross contribution to the non-$J$ target of this block.

### The middle primitive channel

Use the $H$-primitive target $P_H^{2s+2}$. After identifying the relevant $H$ string vectors with that primitive space, the amplitudes from the paired coefficient are

$$
\begin{aligned}
A_i&=\gamma_0x_i+\gamma_ix_\varnothing,\\
A_{ij}&=\gamma_0x_{ij}+\gamma_ix_j+\gamma_jx_i,\\
A_{123}&=\gamma_0x_{123}+\gamma_1x_{23}+\gamma_2x_{13}+\gamma_3x_{12}.
\end{aligned}
\tag{12}
$$

Every product in (12) is projected to $x^{s-1}P_H^{2s+2}$. The contribution (11) is projected to the same primitive space from $x^{s-3}P_H^{2s+2}$; these are different actual product degrees with a common primitive identification.

For $s\ge3$, the quotient conditions on the amplitudes are

$$
\begin{aligned}
D_{12}&=D_{13}=D_{23},
&D_{ij}&=A_{ij}-A(A_i+A_j),\\
0&=A_{123}-A(A-1)(A_1+A_2+A_3)-2(A-1)D_{12},
\end{aligned}
\tag{13}
$$

with (11) added to the second line. To derive (13), expand $(x+\eta_1+\eta_2+\eta_3)^{s-1}$ times $xz_0+\sum_i\eta_iz_i$ and eliminate the four primitive coefficients $z_i$.

The two differences in the first line of (13) do not involve (11). The four-row theorem from the companion note applies to the actual four coefficients $\gamma_0,\ldots,\gamma_3$. Comparing their source coefficients gives

$$
x_i=A x_\varnothing\quad(i=1,2,3),
\qquad x_{12}=x_{13}=x_{23}=y.
\tag{14}
$$

Put $z=x_{123}$ and $\Gamma=\gamma_1+\gamma_2+\gamma_3$. The second line of (13), including (11), now becomes

$$
\gamma_0U+\Gamma V+\sum_\sigma\delta_\sigma g_\sigma=0
\quad\text{in }P_H^{2s+2},
\tag{15}
$$

where

$$
U=z-2(A-1)y+A^2(A-1)x_\varnothing,
\qquad
V=y-A(A-1)x_\varnothing.
\tag{16}
$$

Equation (15) is exactly the mixed-row tensor of the companion note: its two odd source slots are $\Lambda^{2s-1}H$, and its eight even source slots are

$$
\Lambda^{2s-4}H/\mathbb Cx^{s-2}.
$$

The scalar primitive is absent because multiplication of a primitive $\delta_\sigma\in P_H^{2s}$ by $x^{s-2}$ cannot contribute to the higher primitive target $P_H^{2s+2}$. The coefficient pair $(\gamma_0,\Gamma)$ and the eight $\delta_\sigma$ vary independently. The mixed-row theorem therefore gives

$$
U=V=0,\qquad
g_\sigma\in\mathbb Cx^{s-2}.
\tag{17}
$$

In particular,

$$
\boxed{\qquad
x_i=A x_\varnothing,\qquad
x_{ij}=A(A-1)x_\varnothing,\qquad
x_{123}=A(A-1)(A-2)x_\varnothing.
\qquad}
\tag{18}
$$

For $s=2$, the $U$-degree-three position in this primitive channel and the nonconstant even source of the mixed row are absent. The two difference equations still hold and give $x_i=x_\varnothing$; the paired-degree-two source positions are absent as well. Hence $x_\varnothing\in xH$, already the forced source. All $g_\sigma$ are scalar in this range, in agreement with (17).

### The upper primitive channel

If $A\le3$, the divisibility $x_I\in x^{|I|}\Lambda H$ and (18) already give $x_\varnothing\in x^AH$. Suppose therefore $A\ge4$. Then

$$
x_\varnothing=x^3v,\qquad v\in\Lambda^{2s-7}H.
$$

Use the $H$-primitive target $P_H^{2s+4}$. Its string has length parameter $s-3$, so only paired degrees two and three occur at the required total degree. If their amplitudes are denoted by $B_{ij},B_{123}$, vanishing of the quotient component is

$$
B_{123}=(s-3)B_{ij}\qquad(i<j).
\tag{19}
$$

This is the coefficient relation of $L^{s-1}$ on the corresponding primitive vector. The scalar remainders $g_\sigma$ from (17) contribute nothing to this higher primitive degree.

Put $w=x^{-1}x_\varnothing=x^2v$. Substituting (18) into (19) gives

$$
\Pi\!\left[
\bigl(\gamma_i+\gamma_j+(A-1)\gamma_k\bigr)w
\right]=0,
\qquad \{i,j,k\}=\{1,2,3\},
\tag{20}
$$

where $\Pi$ extracts the $x^{s-3}P_H^{2s+4}$ component. The coefficient matrix on $(\gamma_1,\gamma_2,\gamma_3)$ has eigenvalues $A+1=s$ and $A-2=s-3$, the latter twice. It is invertible in the range under consideration. Hence $\Pi(\gamma_kw)=0$ for every $k$.

The fourth auxiliary row theorem, applied to one generic $\gamma_k$, gives

$$
w\in x^{s-2}H,\qquad x_\varnothing\in x^{s-1}H.
\tag{21}
$$

No string is multiplied beyond its top here: the paired-degree-three amplitude has $H$ exponent $s-4$, and multiplying it once by $x$ identifies it with exponent $s-3$, exactly the top of $P_H^{2s+4}$.

Equations (18) and (21), together with ambient injectivity of the indicated low-degree powers of $x$, show that the entire $k=0$ source is $L^{s-1}v_0$ for some $v_0\in H$. It is therefore zero in $B$.

### The lowest primitive channel

Only the eight scalars $g_\sigma=t_\sigma' x^{s-2}$ remain. Their target in $P_H^{2s}$ is a nonzero scalar multiple of

$$
\sum_\sigma t_\sigma'\delta_\sigma.
\tag{22}
$$

For an explicit nonzero projection coefficient, the quotient functional on paired degrees $0,1,2,3$ in this channel can be normalized to

$$
\ell_3=1,\qquad
\ell_2=-(s-1),\qquad
\ell_1=s(s-1),\qquad
\ell_0=-s(s-1)(s+1).
\tag{23}
$$

It annihilates $L^{s-1}$ times all source positions of paired degree at most two. In particular its coefficient on $\eta_1\eta_2\eta_3x^{s-2}\delta_\sigma$ is nonzero.

Choose the eight actual $\delta_\sigma$ linearly independent, an open nonempty condition in $P_H^{2s}$. Equation (22) then forces every $t_\sigma'$ to vanish. This proves injection of the full $\{k=0,3\}$ block.

## One coefficient open and a generic quartet

The argument requires finitely many genuine coefficient rank conditions:

* the four-row primitive injection for $(\gamma_0,\ldots,\gamma_3)$;
* the mixed-row injection for $(\gamma_0,\Gamma,\delta_\sigma)$;
* the auxiliary row injections and the upper single-coefficient injections;
* independence of the eight $\delta_\sigma$;
* injection of the $\{k=1,2\}$ block, whose rank open contains a point with $\delta_\sigma=0$.

Every condition is a nonempty Zariski open in the same irreducible affine slice (3). For the mixed condition, the linear map

$$
(\gamma_0,\gamma_1,\gamma_2,\gamma_3,\delta_\sigma)
\longmapsto
(\gamma_0,\gamma_1+\gamma_2+\gamma_3,\delta_\sigma)
$$

is surjective. The other row conditions likewise pull back under surjective coordinate or difference maps. These opens therefore intersect. At a point of their intersection, (2) holds for the actual three pair quadrics $\eta_i$.

The entries of the stacked map in (2) are polynomial in $\beta,Q_2,Q_3,Q_4$ after the fixed symplectic projection is chosen. The witness gives a nonzero maximal minor. Hence its injection locus is a nonempty open in the full joint parameter space. It intersects the compatibility quartet open and the accepted coefficient opens. Equivalently, one can fix a generic quartet first and then take $\beta$ in a nonempty coefficient open.

Finally, an actual zero-compatibility class has canonical residual

$$
r=-M_\beta[h]\in T,
\qquad Q_i r=0\quad(i=2,3,4).
$$

By (2), $[h]=0$ in $B$, so $r=0$. The established almost-Lefschetz boundary alignment then makes the original column class a boundary. This proves the claimed elimination of zero compatibility.

## Scope

The coefficient slice, projection formulas, mixed row, and openness argument all retain the same actual exterior coefficients. The pair-monomial quadrics serve only as a uniform witness for a full parameter open. This proves a new zero-compatibility exclusion; it does not dispose of nonzero compatibility nets or establish RC.
