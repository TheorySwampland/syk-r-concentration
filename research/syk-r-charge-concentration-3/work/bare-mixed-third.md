# A bare third normal and its lower normal quotient

Date: 2026-10-28. Status: the pure-C third-normal cancellation is proved by explicit symbolic string identities, and the mixed target-fibre determinant is verified as an identity with q indeterminate; independent review pending. No additional rank gain is claimed.

In the actual reciprocal C-splitting family, the third normal of every bare highest source is an explicit linear combination of the middle and one-step highest second normals. A separate mixed calculation shows that four actual second-normal scalar columns span the complete target string fibre relevant to the boundary bare $C^2D$ coefficient for every $q\ge8$. Their field maps can absorb the projected bare value, but they also create lower-C-index target components. Canceling those collateral components remains the exact missing step in the full mixed quotient.

The full collision determinant and RC remain unresolved. No finite $(q,N)$ instance or numerical exterior-matrix rank is used.

## Actual family and source

Use the notation and actual coefficient normalization of [the collision calculation](collision-family.md) and [the mixed collision calculation](mixed-collision.md):

$$
|C|=q,\qquad |D|=2q,\qquad X=L_C,\quad Y=L_D,\quad L=X+Y,
$$

$$
G_0=\pi_q(X^q),\qquad
G=G_0,\qquad H(\epsilon)=G_0(L-\epsilon Z_v),
\qquad Z_v=\sum_{c\in C}v_cz_c,\quad\sum_cv_c=0.
\tag{1}
$$

Equation (1) is the actual reciprocal-coordinate C family after the proved common scalar normalization. It is linear in $\epsilon$. Let $f_v=\sum_{c\in C}v_cf_c$.

The augmented map is

$$
\mathfrak A_H(\phi,\beta)
=\left(H\phi,-\frac{Hf\phi+(fH)\phi}{2},
\frac{Hf^2\phi+(fH)f\phi+(f^2H)\phi}{4}-G\beta,H\beta\right).
\tag{2}
$$

Its source is $(P_{q+1}\oplus LP_q\oplus L^2P_{q-1})\oplus P_q$. Write $\mathfrak A_H=\mathfrak A_0+\epsilon\mathfrak A_1$ in this family.

Take a bare source

$$
u=\xi\eta,\qquad \xi\in P_i(T_C),\quad\eta\in P_j(T_D),
\qquad i+j=q+1.
$$

Put

$$
A=q-2i,\qquad B=2q-2j=q-2-A.
\tag{3}
$$

Only $i\ge3$ needs a three-C-lowering calculation; for $i<3$, $f_v^3\xi=0$. In the nontrivial case $A\ge0$ and $B\ge4$. All claims below concern the indicated maximal-lowering component. They do not discard the other third-order components of the full matrix.

For capacities $a,b$, define the normalized primitive binary lifts

$$
K_1(a,b)=Y-\frac baX,
$$

$$
K_2(a,b)=Y^2-\frac{2(b-1)}aXY+
\frac{b(b-1)}{a(a-1)}X^2.
\tag{4}
$$

The symbols multiplying these lifts are always separate C/D primitive vectors.

## Universal first and second lift

The actual coefficient identities in (1) are

$$
H_1=-Z_vG_0,
$$

$$
fH_1=-2(q+1)g_0Z_vL\widehat J,
\qquad
f^2H_1=-2(q+1)(q+2)g_0Z_v\widehat J,
$$

$$
\widehat J=\sum_r(-1)^r\binom{q+r+2}{r}X^rY^{q-2-r},
\qquad
g_0=\frac{(-1)^qq!}{(q+2)_q}.
\tag{5}
$$

As usual, the coefficient prefix is read in the Boolean algebra, where excess powers vanish. The lowest multiplication component is

$$
Z_v\zeta\equiv-\frac{X^2f_v\zeta}{(a+2)(a+1)}
\pmod{\text{higher C primitive index}}
\quad(\zeta\text{ of C capacity }a).
\tag{6}
$$

On the bare source, every first row except the bottom even row vanishes in the maximal-lowering channel. Comparing its top string coefficient with $G_0$ gives the universal first odd correction

$$
\boxed{x_1=(0,\tfrac12 f_v\xi\,\eta).}
\tag{7}
$$

Indeed the C-degree-A coefficient of $\widehat J$ divided by that of $G_0/g_0$ is $(q+A+1)(q+A+2)/[(q+1)(q+2)]$. Equations (5)–(6) therefore make $\mathfrak A_1(u,0)$ exactly $G_0(f_v\xi\eta)/2$ in its nonzero bottom row. The correction in (7) cancels it because the odd source enters that row as $-G_0\beta$. Also $H_0(f_v\xi\eta)=0$ by capacity.

At order two, $\mathfrak A_1x_1$ has only an odd target row. Its two-C-lowering pair has capacities

$$
a=A+4,\qquad b=B,\qquad a+b=q+2.
\tag{8}
$$

The complete old block on this pair is square and invertible. In its source basis

$$
\bigl(K_2(a,b),\ LK_1(a,b),\ L^2;\ K_1(a,b)\bigr),
$$

the unique second lift satisfying $\mathfrak A_0x_2=-\mathfrak A_1x_1$ has coefficients

$$
\boxed{
U_b=\frac{2}{q^3(2q+1)},\quad
V_b=-\frac{2}{q^3(2q+1)},\quad
T_b=0,\quad
B_b=-\frac{1}{2q(2q+1)}.}
\tag{9}
$$

The common primitive factor is $f_v^2\xi\,\eta$. To verify (9), the odd equation fixes $B_b$; the two bottom coordinates give $T_b=0$ and $q^2V_b/4=B_b$; the remaining even coordinate gives $U_b+V_b=0$. No new rank hypothesis is introduced.

Because (1) is linear, the maximal three-C-lowering third coefficient is exactly

$$
\operatorname{pr}_{C,-3}(\mathfrak A_1x_2).
\tag{10}
$$

Other second-order lift types cannot enter this projection, since one C variation changes the primitive index by at most one.

## A transfer kernel

On a separate primitive type of capacities $a,b$ satisfying $a+b=q+2$, consider the even relative-degree-two polynomial

$$
F_{a,q}=XY+\frac{a+3q}{a-1}X^2.
\tag{11}
$$

Its one-C-lowering image under $\mathfrak A_1$ is an old image. More explicitly, put $d_a=(a+1)(a+2)$ and

$$
\Psi_{a,b}=X^2Y-\frac baX^3.
$$

On the lowered type, whose capacities are $a+2,b$,

$$
\boxed{
\operatorname{pr}_{C,-1}\mathfrak A_1(F_{a,q}\zeta,0)
=\mathfrak A_0\left(\frac{a}{qd_a}\Psi_{a,b}f_v\zeta,0\right).}
\tag{12}
$$

The correcting source is admissible: $f^3\Psi_{a,b}=0$ on capacities $a+2,b$.

Here is a direct coefficient proof of (12). On the original capacities $a,b$,

$$
fF_{a,q}=aY+(a+7q+2)X,\qquad
f^2F_{a,q}=4a(2q+1).
$$

On the lowered capacities $a+2,b$,

$$
f\Psi_{a,b}=2(a+1)XY-2bX^2,
$$

$$
f^2\Psi_{a,b}=2(a+1)((a+2)Y-bX),\qquad f^3\Psi_{a,b}=0.
\tag{13}
$$

Insert (13) and (5) into (2), and use (6). The surviving even target rows have C exponents

$$
\{a+2\},\qquad \{a+1,a+2\},\qquad \{a,a+1,a+2\}.
$$

All six equalities in (12) reduce to

$$
g_{r+1}=-\frac{q+r+1}{r+1}g_r,
\qquad g_r=(-1)^r\binom{q+r}{r},
$$

and $a+b=q+2$. The odd row is zero on both sides. Thus (12) is an actual transfer identity, not an assertion that a nonzero determinant happened to vanish. The six rational coefficient equalities were also checked symbolically with $q,a$ indeterminate.

## Exact removal by the two second normals

The [middle calculation](mixed-collision.md) and [one-step highest calculation](highest-mixed-second.md) give the following first C source lifts on the same intermediate pair (8):

$$
\begin{array}{c|cccc}
&U&V&T&B\\ \hline
m&\dfrac{11q^2+14q+4}{q^2(q+1)(2q+1)}
&-\dfrac{17q^2+26q+8}{q^2(q+2)(2q+1)}
&\dfrac{3q+2}{q(q+1)(q+2)}
&-\dfrac{q}{4(2q+1)}\\[7pt]
h&\dfrac{2(3q+2)}{q^2(q+1)}
&-\dfrac{2(5q+4)}{q^2(q+2)}
&\dfrac{2(2q+1)}{q(q+1)(q+2)}&0.
\end{array}
\tag{14}
$$

The initial middle and highest vectors for this comparison have the common primitive factor $f_v\xi\eta$, of total index q. Their first lifts therefore have the common primitive factor $f_v^2\xi\eta$, exactly as in (9).

Let $x_m,x_h$ denote the coefficient vectors (14) in the basis used in (9). A direct identity in that source space is

$$
\boxed{
x_2-\frac{2}{q^2}x_m
+\frac{11q+6}{3q^2(2q+1)}x_h
=\frac{2}{3q^2(2q+1)a}(F_{a,q},0).}
\tag{15}
$$

For a short verification, every even polynomial on the left has zero $Y^2$ coefficient because $U+V+T=0$. If $\phi=UK_2+VLK_1+TL^2$ has this property, its coefficients satisfy

$$
[XY]\phi=-\frac{2(q+1)U+(q+2)V}{a},
$$

$$
[X^2]\phi-\frac{a+3q}{a-1}[XY]\phi
=\frac{(q+1)(7q+2)U+(q+2)(3q+1)V}{a(a-1)}.
\tag{16}
$$

For $(x_m,x_h,x_2)$, the last expression is respectively

$$
\frac{13q+6}{qa(a-1)},\qquad
\frac{6(2q+1)}{qa(a-1)},\qquad
\frac{4}{q^2a(a-1)}.
$$

The odd coefficients cancel in (15). Equations (16) then give (15) directly.

Apply $\mathfrak A_1$, project to three C lowerings, and pass to the old cokernel. The right side disappears by (12). Thus the corrected maximal third class is

$$
\boxed{
N^{(3),\max}_{C}(\xi\eta)
=\frac{2}{q^2}N^{(2)}_{C,m}(f_v\xi\,\eta)
-\frac{11q+6}{3q^2(2q+1)}N^{(2)}_{C,h}(f_v\xi\,\eta).}
\tag{17}
$$

In particular (17) is zero in the quotient by the actual two second-normal images. This conclusion is stronger than checking only the odd quotient coordinate: identity (12) removes the full old-image ambiguity, and (15) controls all target rows simultaneously.

This also settles the entire pure-C third class. The bare first lift (7) is purely odd and has total pair index q. Its second residual is again purely odd, so only a further C lowering can reach its target; consequently its correcting source has pair index $q-1$. One further C variation can produce only pair indices $q,q-1,q-2$. The index-q target consists of the bottom row and is filled by the old $G_0P_q$ image. At index $q-1$ the C index is $i-2\le\lfloor q/2\rfloor-2$, so the full nonboundary old block is invertible. Thus only the index-$q-2$ component survives the old quotient, and that is exactly (17). For $i<3$ its factor $f_v^3\xi$ is zero. The middle and highest second normals in (17) have no other surviving pure-C target type for the same support reason.

## Mixed coefficient restriction

The cancellation in (17) leaves genuinely mixed $C^2D$ and $CD^2$ coefficients and higher orders unresolved. They require their own actual first and second source lifts and the full lower-normal quotient.

For a mixed calculation, the highest C/D primitive symbol of $\pi_k(W^k)$ with c C directions and d D directions can only occur when

$$
k+c-d\le q.
\tag{18}
$$

Indeed, after removing the primitive factors of degrees c,d, the initial C power has degree $k-c-d$ but C capacity $q-2c$. Equation (18) is its necessary capacity condition. Hence the maximal $C^2D$ coefficient has no contribution from $G=\pi_q(W^q)$ or $U_+=\pi_{q+1}(W^{q+1})$; it comes from the lower projected power $J=\pi_{q-1}(W^{q-1})$ and the actual source corrections.

## Complete mixed target fibre

Now let $q=2s\ge4$ and take the bare boundary source

$$
\xi\in P_s(T_C),\qquad \eta\in P_{s+1}(T_D).
$$

Use centered C and D directions v,w, and impose the known surviving-source condition

$$
f_w^2\eta=0.
\tag{19}
$$

The bare first normal is zero. Its C² and CD second outputs are old images, while its D² second output is the independently proved second boundary line. Thus (19) is the required second-normal condition on this bare subspace.

The maximal $C^2D$ field is

$$
\zeta=f_v^2\xi\otimes f_w\eta
\in P_{s-2}(T_C)\otimes P_s(T_D).
\tag{20}
$$

Its target string capacities are 4 and q. Order the eight actual target coordinates by

$$
a_0:[4],\qquad a_1:[3,4],\qquad b:[2,3,4],\qquad a_-:[3,4],
\tag{21}
$$

where each bracket lists the X exponent; the Y exponent is fixed by the row's total degree. Divide every row by the common nonzero coefficient $g_0$. Let $B_0$ be the four-column old matrix, in source basis

$$
\bigl(K_3(4,q),\ LK_2(4,q),\ L^2K_1(4,q);\ K_2(4,q)\bigr).
$$

For a source vector x, its first directional lift is always chosen by $\mathfrak A_0x_C=-\mathfrak A_Cx$ or $\mathfrak A_0x_D=-\mathfrak A_Dx$ on the full square index-$(q-1)$ old block. Define the corrected second coefficients by

$$
Q_{CC}(x)=\mathfrak A_{CC}x+\mathfrak A_Cx_C,
$$

$$
Q_{CD}(x)=\mathfrak A_{CD}x+\mathfrak A_Cx_D+\mathfrak A_Dx_C,
$$

$$
Q_{DD}(x)=\mathfrak A_{DD}x+\mathfrak A_Dx_D.
\tag{22}
$$

The subscripts denote power-series coefficients, so no extra factorial is inserted. The scalar fibre columns below have their explicit primitive contractions factored out:

| Column | Initial pair | Source copy | Factored contraction |
| --- | --- | --- | --- |
| $Q_{CC,m}$ | $(s,s)$ | Middle | $f_v^2\otimes1$ |
| $Q_{CD,m}$ | $(s-1,s+1)$ | Middle | $f_v\otimes f_w$ |
| $Q_{CD,h}$ | $(s-1,s+1)$ | One-step highest | $f_v\otimes f_w$ |
| $Q_{DD,h}$ | $(s-2,s+2)$ | One-step highest | $1\otimes f_w^2$ |

Every column uses the original common coefficients and the complete lift in (22). In particular the bottom row includes the derivative of $-G\beta$.

**Scalar fibre theorem.** For every $q\ge8$, the actual eight-column matrix

$$
\mathcal F_q=
\bigl[B_0\mid Q_{CC,m}\mid Q_{CD,m}\mid Q_{CD,h}\mid Q_{DD,h}\bigr]
\tag{23}
$$

is invertible. Its exact determinant in the normalization (21) is

$$
\boxed{
\det\mathcal F_q=
\frac{q^8(q-4)(q+1)^5(q+2)^3(2q+1)^3P(q)}
{56358560858112(q-3)(q-2)(q-1)^2},}
\tag{24}
$$

where

$$
\begin{aligned}
P(q)={}&36128q^{13}-67036q^{12}-1108990q^{11}-2259799q^{10}
-595869q^9+1429343q^8\\
&-556105q^7-1873156q^6+740384q^5+2197412q^4
+977128q^3+4976q^2-73248q-10368.
\end{aligned}
$$

Every coefficient of $P(8+h)$ is positive. In descending order they are

$$
\begin{gathered}
36128,\ 3690276,\ 172806530,\ 4907284313,\ 94169946291,\
1287451044983,\ 12872928102007,\ 95021083454468,\
515504599338016,\ 2016380196964260,\ 5465876223090024,\
9528044788227888,\ 9166175089845984,\ 3244687639433856.
\end{gathered}
\tag{25}
$$

Thus (24) is nonzero throughout the stated range. The [symbolic derivation](bare-mixed-third-symbol.py) constructs the eight rows from (2), the actual primitive coefficients, and the full first source lifts. It verifies (24) with q indeterminate and checks (25). This is one general scalar-string calculation, not an enumeration of physical exterior-algebra instances.

The same calculation retains the actual bare third coefficient

$$
T_{CCD}=\mathfrak A_{CCD}u+\mathfrak A_{CD}x_C
+\mathfrak A_Cx_{CD}+\mathfrak A_Dx_{CC},
\tag{26}
$$

where $x_C,x_{CC}$ are (7),(9), $x_D=(0,-q(q+2)f_wu/8)$, and $x_{CD}$ solves

$$
\mathfrak A_0x_{CD}
=-\bigl(\mathfrak A_{CD}u+\mathfrak A_Cx_D+\mathfrak A_Dx_C\bigr).
$$

Before retaining $Q_{DD,h}$, the seven columns $(B_0,Q_{CC,m},Q_{CD,m},Q_{CD,h})$ have rank seven over $\mathbb Q(q)$, and adjoining (26) gives rank eight. Thus the D² lower image is substantive: omitting it would leave an apparently new third direction. Equation (24) shows that direction is already present in the full projected lower-normal fibre.

## Actual field and remaining coupled lift

The scalar determinant alone does not imply that arbitrary field-valued targets lift. For the bare field (20), the needed preimages are nevertheless explicit except for one surjective lowering map:

* The C² middle column uses $\xi\otimes f_w\eta$. It satisfies the first-normal kernel condition because of (19).
* Either CD column uses $f_v\xi\otimes\eta$. This is a nonboundary old kernel type.
* The D² highest column uses $f_v^2\xi\otimes\theta$, with $f_w^2\theta=f_w\eta$.

For $s\ge4$, the last equation is solvable for generic w by the inherited same-parameter theorem

$$
f_w^2:P_{s+2}(T_{4s})\twoheadrightarrow P_s(T_{4s}),
\qquad 4s\ge3(s+2)-2.
\tag{27}
$$

All required lowering ranks hold on one common open. Also $f_w:P_{s+1}\to P_s$ is onto for $s\ge2$, so

$$
f_w(\ker(f_w^2|_{P_{s+1}}))=\ker(f_w|_{P_s}).
$$

Therefore the projection of the actual second-normal image onto the target (21) contains all four quotient string coordinates on

$$
\operatorname{im}(f_v^2|_{P_s(T_C)})
\otimes\ker(f_w|_{P_s(T_D)}).
\tag{28}
$$

This contains every projected bare field satisfying (19). It is a statement about the projection, not an isolated direct summand of the full second-normal image.

The lower sources used above also have other outputs. The CD source can create a C² output of type $(s-3,s+1)$. The D² source can create a CD output of that same type and a C² output of type $(s-4,s+2)$. Their field factors are respectively

$$
f_v^3\xi\otimes\eta,\qquad
f_v^3\xi\otimes f_w\theta,\qquad
f_v^4\xi\otimes\theta.
\tag{29}
$$

These collateral rows must be canceled simultaneously to turn the projected absorption into a full second-normal preimage. Neither (24) nor (27) supplies that coupled lift. Thus no vanishing of the complete mixed third class and no new rank gain is asserted here.

Outside the surjectivity range (27), the exact D-field obstruction is bounded by

$$
\frac{\ker(f_w:P_s\to P_{s-1})}
{\ker f_w\cap\operatorname{im}(f_w^2:P_{s+2}\to P_s)}.
$$

Its dimension for one common generic w is

$$
\dim\ker(f_w|_{P_s})
-\operatorname{rank}(f_w^2|_{P_{s+2}})
+\operatorname{rank}(f_w^3|_{P_{s+2}}).
\tag{30}
$$

This follows by restricting $f_w$ to the image of $f_w^2$. The inherited walk formula determines each term, without changing the direction between powers. Equation (30) vanishes when (27) holds, while the coupled target-row issue (29) remains.
