# The null annihilator and the first mixed repair boundary

Date: 2026-11-15. Status: the actual binary presentation, exact kernel with a null-annihilated repair, and shallow-repair exclusion below have complete derivations, pending independent review. They do not prove injection of the unrestricted mixed map.

The [entry](../ENTRY.md) was reread in full. The accepted complete body presentation, the binary Cartan construction and duality in [the binary reduction](body-binary-reduction.md), and the [actual mixed quotient](star-diagonal-primitive-factor.md) are used without a new review. No finite physical parameter enumeration or numerical rank is used.

## The actual null-annihilator module

Let $M=M_{s,2c}$ with $s\ge0$, $c\ge1$, and top degree $2s+2c$. Use the literal null coordinate $z$ and put

$$
T=\mathbb C[x,Y],\qquad Y=2y,
\qquad N=\operatorname{Ann}_M(z).
$$

The complete Cartan relation orbit is encoded by

$$
(x+2\tau y+\tau^2z)^{s+1}(u+\tau v)^{2c}.
$$

Reducing the actual presentation modulo $z$ therefore gives all relation coefficients of

$$
(x+\tau Y)^{s+1}(u+\tau v)^{2c}.
$$

This is exactly the defining binary Cartan presentation, without the parity separation needed for the nonnull middle coordinate. Consequently

$$
\boxed{M/zM\simeq\mathcal C_{s,2c}
\quad\text{as an actual graded }T\text{-module}.}
\tag{1}
$$

Frobenius duality identifies $N_d$ with $(M/zM)_{2s+2c-d}^*$. The accepted binary duality exchanges the two Cartan parameters and reflects degree about $s+2c$. Thus

$$
\boxed{N_{s+k}\simeq(\mathcal C_{2c,s})_k.}
\tag{2}
$$

The variables remain $x,Y=2y$; the usual contragredient signs are removed by the same degree rescaling as in the binary duality theorem. In particular, the complete generator space is $V_s=\operatorname{Sym}^s\mathbb C^2$ in actual degree $s$, and the first binary relation occurs in relative degree $2c+1$. Therefore

$$
\boxed{N_{s+k}=T_k\otimes V_s\quad(0\le k\le2c),}
\tag{3}
$$

with literal polynomial multiplication throughout this free range. For the critical degree $d=s+c-1$,

$$
N_d=T_{c-1}\otimes V_s,\qquad
N_{d+2}=T_{c+1}\otimes V_s,
$$

$$
\dim N_d=c(s+1),\qquad
\dim N_{d+2}=(c+2)(s+1).
\tag{4}
$$

Thus the $r=0$ terminal source has a complete free binary model at both ends of its quadratic multiplication. This is an identification of actual maps, not merely their dimensions.

## Exact kernel when the repair stays in the null annihilator

Take distinct nonzero nodes and nonzero star weights,

$$
f_i=x+t_i y=x+\frac{t_i}{2}Y,
\qquad a_i\ne0,
\qquad0\le i<h,
$$

and retain the actual chain $L u_i=f_i e_i+z e_{i+1}$ with root $r=e_h$ and top star $\Xi=a r^{\mathsf T}-r a^{\mathsf T}$.

Consider the whole $r=0$ terminal cross source

$$
e=r\wedge\sum_{j=0}^{h-1}u_j^{\rm aux}\,b_j,
\qquad b_j\in N_d.
\tag{5}
$$

Its cross output vanishes literally because $zb_j=0$. Its remaining output is $y\sum_j a\wedge f_j e_j b_j$, with zero root component. Suppose its unique $\Lambda^2Y$ repair $w$ also lies in $\Lambda^2Y\otimes N_d$. Since $zw=0$, the full repair equation reduces exactly to

$$
\boxed{
f_if_jw_{ij}=-y(a_if_jb_j-a_jf_ib_i)
\quad(0\le i<j<h).
}
\tag{6}
$$

All terms in (6) lie in the free range (3). For $i\ne j$, reduction modulo $f_i$ and coprimality of $f_i,f_j,y$ imply $f_i\mid b_j$. Thus, putting $F=\prod_i f_i$, every solution has

$$
\boxed{b_j=\frac{F}{f_j}R_j,\qquad
R_j\in T_{c-h}\otimes V_s.}
\tag{7}
$$

Conversely (7) gives the actual repair

$$
\boxed{w_{ij}=-y\frac{F}{f_if_j}(a_iR_j-a_jR_i),}
\tag{8}
$$

which lies in $N_d$ and solves every output equation, including the root row. For $h=1$, there is no exterior-square repair and (7) simply says that $b_0$ is arbitrary. The inverse in the accepted Schur chart agrees with (8) by uniqueness of its invertible $\Lambda^2D$ block.

Hence this is the exact kernel of the complete compound restricted to the source (5) and a null-annihilated repair:

$$
\boxed{
\dim\{(e,w):\text{(5)--(6) hold},\ zw=0\}
=h(s+1)\max(c-h+1,0).
}
\tag{9}
$$

In particular it is zero for $h>c$, including the physical range $h\ge s+2c-1$ except the smallest boundary $s=0,c=1,h=1$. A nonzero kernel of the unrestricted mixed map in that range must use a repair outside $N_d$.

## A nonzero unrestricted repair must cross the first binary relation

There is a stronger exact constraint on that repair. Continue to assume $h>c$, and let $w\in\Lambda^2Y\otimes M_d$ be the full repair associated to a source (5) whose actual mixed quotient vanishes. Thus

$$
\Lambda^2L\,w=-H(e),\qquad zH(e)=0.
\tag{10}
$$

If $z^cw=0$, then in fact $w$ is null-annihilated. For $c\ge2$, start with $v=z^{c-1}w$. It is killed by $z$, and (10) gives $\Lambda^2L\,v=0$. In the null annihilator its source binary degree is $2c-2$ and its target degree is $2c$, both in the free range (3). All subdiagonal $z$ terms vanish, so the equation is simply $f_if_jv_{ij}=0$ in a free polynomial module. Hence $v=0$.

Repeat with $z^{c-2}w,\ldots,zw$. At each step the next power has already vanished, so the vector is null-annihilated, and its target remains in the same free range. Therefore $zw=0$. When $c=1$ this follows directly from the starting assumption. Equations (7)--(9) then force $e=w=0$.

Consequently the actual kernel of the unrestricted mixed map on (5) embeds by its unique repair into a specified higher-degree kernel:

$$
\boxed{
\ker(\mathcal M_a|_{Y\otimes N_d})
\hookrightarrow
\ker\!\left(\Lambda^2L:\Lambda^2Y\otimes M_{d+c}
\to\Lambda^2X\otimes M_{d+c+2}\right),
\qquad e\longmapsto z^cw.
}
\tag{11}
$$

The map is injective by the preceding argument, and its target membership follows from $z^cH(e)=0$. The image also lies in $z^c(\Lambda^2Y\otimes M_d)$. Neither this intersection nor the image of the specified mixed response is discarded.

The free binary argument stops at exactly this order: the next quadratic target has binary degree $2c+1$, where the actual Cartan relation enters. Thus (11) is a precise requirement on a possible surviving source, not an assertion that the higher-degree kernel is zero.

## Remaining actual rank question

The null-annihilated repair problem is now completely solved, including its boundary kernel. For the physical range $h>c$, every nonzero $r=0$ source surviving the full mixed map must have the nonzero repaired response (11). The actual quadratic inverse can create such a response; it must not be replaced by division in the free binary module.

The complete terminal family also contains higher lengths and mixed sources. A uniform theorem still has to control the specific image in (11), the higher terminal layers, and every other diagonal Gram radical before concluding full star injection or an RC result.
