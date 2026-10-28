# The full interior mixed second symbol

Date: 2026-10-28. Status: proved by the actual coefficient construction and exact symbolic determinant identities below; independent review pending.

For every interior C/D target with capacities

$$
a+b=q+4,\qquad a,b\ge5,
\tag{1}
$$

the actual mixed second-normal scalar matrix has rank four. Its four C² and CD columns are always independent. The four CD and D² columns are generically independent over $\mathbb Q(q,a)$, and at most nine capacities a can fail that second certificate for each fixed admissible q.

These are scalar string statements for the original common H,G family after all first source corrections and the full old-image quotient. They do not replace the primitive contraction maps by arbitrary matrices. Applying either certificate to an actual field-valued source still requires the corresponding preimages and kernel conditions. The collision determinant and RC remain unresolved.

## Actual source and target

Use the coefficient normalization of [mixed collision](mixed-collision.md) and [the two-copy calculation](highest-mixed-second.md). The two Boolean blocks have sizes q and $2q$, with raising operators $X,Y$ and $L=X+Y$. At the common base point,

$$
G_0=\pi_q(X^q),\qquad H_0=LG_0,
$$

and the exact augmented map is

$$
\mathfrak A_H(\phi,\beta)=
\left(H\phi,-\frac{Hf\phi+(fH)\phi}{2},
\frac{Hf^2\phi+(fH)f\phi+(f^2H)\phi}{4}-G\beta,H\beta\right).
\tag{2}
$$

The target pair in (1) has total primitive index $q-2$. The six old-kernel sources that can reach it in two lowerings are:

| Coefficient | Initial C/D capacities | Source copy |
| --- | --- | --- |
| C² | $(a-4,b)$ | Middle, one-step highest |
| CD | $(a-2,b-2)$ | Middle, one-step highest |
| D² | $(a,b-4)$ | Middle, one-step highest |

All initial capacity sums are q. The two source copies have vectors $(L\zeta,q^2\zeta/4)$ and $(K_1\zeta,0)$ respectively, where $\zeta$ is a separate primitive product and

$$
K_t(u,v)=\sum_{r=0}^t(-1)^r\binom tr
\frac{(v-t+1)_r}{u^{\underline r}}X^rY^{t-r}.
\tag{3}
$$

Both copies exist under (1). The maximal contractions factored from the six scalar columns are respectively

$$
f_v^2\otimes1,\qquad f_v\otimes f_w,\qquad1\otimes f_w^2,
$$

for centered directions in C and D. The letters v,w here denote directions, independently of the temporary capacities in (3).

## A uniform old quotient

Set

$$
G_r=[X^rY^{q-r}]G_0
=g_0(-1)^r\binom{q+r}{r},\qquad
g_0=\frac{(-1)^qq!}{(q+2)_q},
\qquad \Delta_a=a(a-1)(a-2)(a-3).
$$

Divide every target coordinate by the same nonzero scalar $G_{a-4}$. Order the eight rows as

$$
a_0:[a],\qquad a_1:[a-1,a],\qquad
b:[a-2,a-1,a],\qquad a_-:[a-1,a],
\tag{4}
$$

where brackets list X exponents. The Y exponent is determined by the total degree of the row. Let $B_0$ be the old four-column matrix in the source basis

$$
K_3(a,b),\quad LK_2(a,b),\quad L^2K_1(a,b),\quad K_2(a,b),
\tag{5}
$$

with the last column odd.

Use zero-based pivot row indices $(2,4,5,7)$, leaving rows $(0,1,3,6)$. The exact pivot determinant is

$$
\boxed{
\det B_0[2,4,5,7]=
-\frac{2q^6(q+1)^5(q+2)(2q+1)^2(2q+3)
(q+a-3)^4(q+a-2)}{\Delta_a^4}.}
\tag{6}
$$

It is nonzero throughout (1). Let $Q_{q,a}$ be the four-coordinate quotient obtained by eliminating those pivot rows. Thus $Q_{q,a}B_0=0$ and $Q_{q,a}$ has rank four. The [exact record](interior-mixed-symbol.json) contains $B_0$ and $Q_{q,a}$ in full.

One way to verify (6) without an unstructured determinant expansion is to use the last odd row to eliminate the odd source, the last two bottom rows to eliminate the middle and lowest sources, and the last a1 row to eliminate the highest source. The coefficient identity

$$
[x^a](1+x)^{-q-1}K_t(a,b;x)
=(-1)^a\binom{q+a}{a}
\frac{(q+a+b-t+1)^{\underline t}}{(q+a)^{\underline t}}
$$

evaluates the needed top coefficients. The adjacent coefficient follows by the same finite convolution. Their products give (6), with $a+b=q+4$.

## Actual coefficient and first lift

The construction below specifies all six columns over $\mathbb Q(q,a)$ and preserves the shared coefficient dependence. For $F_{q+t}=\pi_{q+t}(W^{q+t})$, $t=-1,0,1$, let $p_{t,\ell,r}$ be the coefficient of $Z_w^\ell X^rY^{q+t-\ell-r}$ in the maximal D-lowering component of order $\ell$, divided by $g_0$. Then

$$
p_{t,\ell,r}=c_{t,\ell}(-1)^r
\frac{(q+t-\ell)^{\underline r}(q-t-\ell+1)_r}
{r!q^{\underline r}},
$$

$$
c_{t,\ell}=(-1)^{t-\ell}
\frac{(q+t)^{\underline\ell}}{\ell!(\ell-t)!}
(2q-t-\ell+2)_{t+\ell}(q+2)_{-2t}.
\tag{7}
$$

The coefficient is zero for $\ell<t$ or negative r. Negative rising lengths mean reciprocal finite products. Only $\ell=1,2$ is needed here.

Put

$$
k_\ell=1-\frac{\ell(q+2)}{2q},\qquad
\kappa_\ell=-\frac{q}{4(q+1)(q+3)}
\left((\ell-1)^2-
\frac{(\ell+1)q^2+4(q+1-\ell)}{(q+2)^2}\right),
\qquad \sigma_q=-\frac{4(q+1)}{(q+2)^2}.
$$

The actual sequences are

$$
G_{D^\ell,r}=p_{0,\ell,r},
$$

$$
H_{D^\ell,r}=\sigma_q^{-1}p_{1,\ell,r}
+k_\ell(p_{0,\ell,r}+p_{0,\ell,r-1})
+\kappa_\ell(p_{-1,\ell,r}+2p_{-1,\ell,r-1}+p_{-1,\ell,r-2}),
$$

$$
(fH)_{D^\ell,r}=qk_\ell p_{0,\ell,r}
+2(q+1)\kappa_\ell(p_{-1,\ell,r}+p_{-1,\ell,r-1}),
$$

$$
(f^2H)_{D^\ell,r}=2(q+1)(q+2)\kappa_\ell p_{-1,\ell,r}.
\tag{8}
$$

The reciprocal C-linear family gives

$$
G_C=0,\qquad H_C=-Z_vG_0,
$$

$$
fH_C=-2(q+1)g_0Z_vL\widehat J,\qquad
f^2H_C=-2(q+1)(q+2)g_0Z_v\widehat J,
\qquad
\widehat J=\sum_r(-1)^r\binom{q+r+2}{r}X^rY^{q-2-r}.
\tag{9}
$$

Its direct maximal C² coefficient is zero. In the maximal mixed channel,

$$
G_{CD}=2q(2q+1)g_0Z_vZ_w
\sum_r(-1)^r\binom{q+r}{r}X^rY^{q-2-r},
$$

$$
H_{CD}=LG_{CD},\qquad fH_{CD}=qG_{CD},\qquad f^2H_{CD}=0.
\tag{10}
$$

Equations (7)–(10) follow from the actual primitive projector and the common weight operator in the earlier collision notes. In particular H and G are never varied independently.

For a first D variation on source capacities $u,v$ with $u+v=q$, its lowered old block has capacities $u,v+2$. Write the raw first vector in rows $(a_1,b_{u-1},b_u,a_-)$ as $(r_a,r_l,r_h,r_o)$ after division by $G_{u-2}/((u-1)u)$. Its unique source correction, in basis $(K_2,LK_1,L^2;K_1)$, is explicitly

$$
B=-\frac{r_o}{q(2q+1)},\qquad
\rho=\frac{-r_l-u r_h/(q+u-1)}{q+2},
$$

$$
T=\frac{-r_h/(q+u-1)-2(q+1)\rho}{q(q+1)^2},\qquad
V=\frac{4(\rho+B)}{q^2},
$$

$$
U=\frac{r_a-(3q+2)q(q-1)T/2}{q^2(2q+1)}-V.
\tag{11}
$$

Thus (11) solves the full first-lift equation, including its odd row. The two first C lifts are the capacity-independent coefficient vectors in [the two-copy calculation](highest-mixed-second.md).

Finally, if $x_C,x_D$ solve $\mathfrak A_0x_C=-\mathfrak A_Cx$ and $\mathfrak A_0x_D=-\mathfrak A_Dx$, the six raw columns are

$$
Q_{CC}(x)=\mathfrak A_Cx_C,
$$

$$
Q_{CD}(x)=\mathfrak A_{CD}x+\mathfrak A_Cx_D+\mathfrak A_Dx_C,
$$

$$
Q_{DD}(x)=\mathfrak A_{DD}x+\mathfrak A_Dx_D.
\tag{12}
$$

The lowest multiplication factors are $-X^2/[a(a-1)]$ for the last C lowering, $-Y^2/[b(b-1)]$ for the last D lowering, and the corresponding products for direct double lowerings. These factors are included before applying $Q_{q,a}$.

Define the actual scalar symbol in the fixed column order

$$
\mathcal N_{q,a}=Q_{q,a}
\bigl(Q_{CC,m},Q_{CC,h},Q_{CD,m},Q_{CD,h},Q_{DD,m},Q_{DD,h}\bigr).
\tag{13}
$$

Equations (2)–(12) determine every entry. The [symbolic calculation](interior-mixed-symbol.py) and its [record](interior-mixed-symbol.json) preserve the full four-by-six matrix, all raw columns, and both first D source lifts for each relevant source pair. The coefficient ratios are evaluated near $r=a$ using falling factorials, so both q and a remain indeterminate.

## Uniform four-column certificate

Let

$$
L_1=4aq+a+8q^2+q-4,
$$

$$
L_2=36q^3+76q^2+32q-6-a(10q^2+5q-3).
$$

The first four columns of (13) have the exact determinant

$$
\boxed{
\det\mathcal N_{q,a}[CC_m,CC_h,CD_m,CD_h]
=-\frac{3q^5(q-1)(2q+1)L_1L_2}
{64\Delta_a^4(q+1)^2(2q+3)(b-1)^2b^2}.}
\tag{14}
$$

Every denominator is nonzero in (1). Also $q\ge6$ and $a\le q-1$. The first bracket is positive, and

$$
L_2\ge26q^3+81q^2+40q-9>0.
\tag{15}
$$

Equation (15) follows by substituting the upper bound $a\le q-1$ into the negative a term; its coefficient $10q^2+5q-3$ is positive. Consequently (14) never vanishes throughout the entire interior domain.

This proves the rank-four assertion for the full actual symbol. It also gives a uniform scalar certificate whenever the application can lift through the C² and CD field maps. No condition on the D² field map is needed for this certificate.

### Asymmetric four-column extension

The four-column certificate in (14) also applies to every actual admissible target satisfying

$$
\boxed{a\ge5,\qquad b\ge3,\qquad a+b=q+4.}
\tag{15a}
$$

An actual D capacity is even, so the new physical boundary in (15a) is $b=4$. The old highest source needs only $b\ge3$, the CD highest source needs $b-2\ge1$, and the C² highest source needs $a-4\ge1$. On actual targets in (15a), all first-lift primitive strings used by these four columns remain present. The D² highest source is not needed and may be absent at $b=4$.

The rational determinant formula itself is nonzero throughout the real region in (15a): now $a\le q+1$, and

$$
L_2\ge26q^3+61q^2+30q-3>0.
\tag{15b}
$$

All other factors in (14) and the old pivot (6) remain nonzero. This establishes the extension without taking an unavailable D² source column across the boundary. The six-column statement and the D-side exception statement below retain their original assumption $a,b\ge5$.

## A separate D-side certificate

For the last four columns of (13), the exact determinant is

$$
\boxed{
\det\mathcal N_{q,a}[CD_m,CD_h,DD_m,DD_h]
=-\frac{q^8(q-a)(q-1)(q+2)(2q+1)P(q,a)}
{147456\Delta_a^4(q+1)^5(2q+3)(b-3)^2(b-2)^2(b-1)^4b^4}.}
\tag{16}
$$

The exact polynomial P is supplied in the record; it has total degree 19 and degree nine in a. Its leading a coefficient factors as

$$
\boxed{
[a^9]P(q,a)=
3(q+1)^3(q+2)^3(4q+1)(8q^3+98q^2+151q+88)>0
\quad(q>0).}
\tag{17}
$$

All prefactors in (16) are nonzero under (1), since $q-a=b-4\ge1$. Thus the D-side certificate fails precisely at the roots of $P(q,a)$ in the capacity range. Equation (17) shows that for no admissible fixed q is this polynomial identically zero in a. Therefore:

$$
\boxed{\text{For each fixed q, at most nine capacities a can fail the CD+D² certificate.}}
\tag{18}
$$

The actual parity and integer restrictions on capacities only reduce this possible exceptional set. No assertion is made that it is empty. This exception statement concerns the D-side four-column choice; the full six-column symbol has no interior exception by (14).

## Verification and scope

The symbolic script verifies (6), the exact source-corrected construction (13), both determinant formulas (14),(16), and the leading coefficient (17) over $\mathbb Q(q,a)$. Its quotient check proves $Q_{q,a}B_0=0$ and verifies that the recorded raw columns map to the recorded symbol. Positivity and the bounded-exception conclusion are the general inequalities (15),(17), rather than numerical sampling.

The scalar fibre theorem does not by itself absorb a full field-valued residual. For that, a source chosen for one target must satisfy its previous normal-kernel conditions and must not leave uncanceled components in other target pairs. The complementary C²+CD and CD+D² certificates make those two field-lifting routes precise, while (18) isolates the remaining scalar qualification on the latter route. This note does not import generic-matrix ranks into the actual common-coefficient problem.
