# Primitive correction to the secondary shadow

Date: 2026-10-27. Author: Lacia research team. Status: an exact coupled shadow sequence and a corrected radical bound, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The cubic cohomology theorem makes every nonzero actual radical vector generate its full exterior module through degree three. This gives a joint linear-shadow bound stronger than the usual rank-one Segre estimate. The first equation relates that shadow to the source shadow, but it does not identify the two: a uniquely represented middle-form-kernel cycle is the correction. This note retains that correction and records its module and product constraints. In particular, no unconditional one-third secondary-rank bound is inferred.

## Actual radical and lower gap

Let $q\ge29$ be odd, let $N=3q-3$, and put $E=\Lambda W$. Fix an actual even form $H\in E^{q-5}$ with middle isomorphism

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

Write

$$
K=\ker\bigl(\eta H^{-1}\eta:E^{q-4}\to E^{2q+1}\bigr),
\qquad
R=K/HW\cong\ker\overline H\subset\mathsf H_\eta^{q+1},
\tag{2}
$$

where $\overline H$ is actual multiplication on exterior cohomology. Set

$$
\kappa=\dim K,\qquad r=\dim R=\kappa-N.
$$

For a source $c\in K$, its output is $d=H^{-1}(\eta c)$, so the defining equations remain

$$
Hd=\eta c,\qquad \eta d=0.
\tag{3}
$$

Use the generic open supplied by [cubic-cohomology-output-injection.md](cubic-cohomology-output-injection.md#consequence-for-actual-cycle-classes). On it, for every nonzero $\rho\in R$,

$$
E^j\longrightarrow\mathsf H_\eta^{q+1+j},
\qquad a\longmapsto a\rho
\quad\text{is injective for }j=1,2,3.
\tag{4}
$$

That open exists for the fixed power $H=X^{(q-5)/2}$ and for generic full pairs $(H,\eta)$.

We also need the ordinary lower gap through degree $q-2$. Here is its direct source-rank-stratum proof. For the exterior tensor
$E^q\otimes E^{q-2}\to E^{2q-2}$, let the source, coefficient, and target dimensions be $S,C,T$. The normalized three-slot estimate used in the [output-incidence theorem](unrestricted-source-output-incidence.md#absorbing-the-source-parameter) has slope

$$
\frac SC+\frac ST
=\frac{q}{2(2q-1)}+\frac{q-1}{2q-1}
=\frac{3q-2}{4q-2}<\frac34.
\tag{5}
$$

Every nonzero source slice has coefficient rank at least $\binom{2q-1}{q}$. Its affine rank-$a$ stratum has dimension at most the slope in (5) times $a$. Projectivizing the source and imposing $\eta c=0$ therefore gives bad coefficient codimension greater than

$$
\frac14\binom{2q-1}{q}+1.
$$

Consequently, on a nonempty coefficient open,

$$
\boxed{\eta:E^t\longrightarrow E^{q+t}\text{ is injective for every }t\le q-2.}
\tag{6}
$$

Injection in smaller degrees follows by wedging a hypothetical kernel vector to degree $q-2$. Intersect this open with (4). Multiplication by $H$ is likewise injective in every degree at most $q+1$: wedge any hypothetical lower-degree kernel to the middle degree and apply (1).

## Exact shadow sequence

For $j=1,2$, define the actual cohomology and source shadows

$$
\mathcal M_j=E^jR\subset\mathsf H_\eta^{q+1+j},
\qquad
\mathcal S_j=
\frac{E^jK+HE^{j+1}}{HE^{j+1}}
\subset\frac{E^{q-4+j}}{HE^{j+1}}.
\tag{7}
$$

There is a canonical surjection

$$
\alpha_j:\mathcal M_j\twoheadrightarrow\mathcal S_j,
\qquad
\sum_i a_i[d_i]\longmapsto
\left[\sum_i a_ic_i\right],
\tag{8}
$$

where $a_i\in E^j$ and $Hd_i=\eta c_i$ as in (3).

To check this, put $z=\sum_i a_id_i$ and $u=\sum_i a_ic_i$. Then

$$
Hz=(-1)^j\eta u.
\tag{9}
$$

If $z=\eta b$ is a boundary, (9) and (6) imply

$$
u=(-1)^jHb,
\tag{10}
$$

because $u$ has degree $q-4+j\le q-2$. Thus a relation in the output shadow gives a relation in the source shadow. Changing $c_i,d_i$ by a forced pair $Hv_i,\eta v_i$ also leaves (8) unchanged. Surjectivity follows from the definition of $\mathcal S_j$.

The converse to (10) has a correction. If $u=Hb$, the element

$$
z^\sharp=z-(-1)^j\eta b
\tag{11}
$$

is a literal cycle satisfying $Hz^\sharp=0$. The relevant space is

$$
\mathcal P_{H,\eta}^{(j)}
=\ker\bigl(H:E^{q+1+j}\to E^{2q-4+j}\bigr)
\cap\operatorname{Ann}(\eta)^{q+1+j}.
\tag{12}
$$

It has zero intersection with the boundary space $\eta E^{j+1}$. Indeed, $H\eta b=0$ implies $\eta Hb=0$; (6) gives $Hb=0$, and low-degree injection for $H$ gives $b=0$. Thus (12) embeds in cohomology, and the representative (11) is unique and independent of every choice.

Let $\mathcal D_j\subset\mathcal P_{H,\eta}^{(j)}$ be the unique representatives of $\ker\alpha_j$. We have proved the exact sequence

$$
\boxed{
0\longrightarrow\mathcal D_j
\longrightarrow\mathcal M_j
\xrightarrow{\alpha_j}\mathcal S_j
\longrightarrow0,
\qquad j=1,2.
}
\tag{13}
$$

In particular the inequality supplied by the first equation is
$\dim\mathcal M_j\ge\dim\mathcal S_j$, not the reverse inequality. Setting the two dimensions equal requires proving $\mathcal D_j=0$.

The correction spaces also obey an actual prolongation relation:

$$
\boxed{W\mathcal D_1\subseteq\mathcal D_2.}
\tag{14}
$$

If $z\in\mathcal D_1$, then $vz$ is a cycle, is killed by $H$, and its cohomology class belongs to $\mathcal M_2$. The uniqueness in (12)--(13) identifies it with the corresponding second correction. No additional boundary is discarded.

## Joint linear growth

Consider the actual multiplication map

$$
\mu_1:W\otimes R\longrightarrow\mathcal M_1.
\tag{15}
$$

**Proposition.** Its kernel contains no nonzero tensor of matrix rank at most three. Consequently,

$$
\boxed{
\dim\mathcal M_1=Nr\quad(0\le r\le3),
\qquad
\dim\mathcal M_1\ge3(N+r-3)\quad(r\ge3).
}
\tag{16}
$$

Suppose a nonzero kernel tensor has rank $t\le3$. Write it minimally as
$\sum_{i=1}^t v_i\otimes\rho_i$, with both sets linearly independent. Wedging the cohomology relation by all $v_j$ except $v_i$ gives

$$
(v_1\cdots v_t)\rho_i=0.
$$

The multiplier is a nonzero form of degree at most three, contradicting (4). This proves the kernel assertion and the first part of (16).

For $r\ge3$, the projective variety of matrices of rank at most three in $\mathbb P(W\otimes R)$ has dimension
$3(N+r-3)-1$. It is disjoint from the projective linear kernel of (15). The projective dimension theorem therefore forces the image dimension to be at least $3(N+r-3)$, proving the second part of (16). This uses all rank-three tensors, rather than only decomposable tensors.

## Corrected radical bound

Put

$$
B_1=\binom N{q-3},\qquad
\delta_1=\dim\mathcal D_1.
$$

Since $H:E^2\to E^{q-3}$ is injective,

$$
\dim\mathcal S_1\le B_1-\binom N2.
\tag{17}
$$

Combining (13), (16), and (17), for $r\ge3$ one obtains

$$
\boxed{
\delta_1\ge3\kappa-9-B_1+\binom N2,
\qquad
\kappa\le\frac{B_1-\binom N2+\delta_1}{3}+3.
}
\tag{18}
$$

This is a coupled alternative: a large actual secondary radical forces a large space of unique literal primitive corrections generated by its own linear shadow.

If $\delta_1=0$ were established, (18) would give

$$
\operatorname{rank}(\eta H^{-1}\eta)
\ge\binom N{q-4}-\frac13\binom N{q-3}
+\frac13\binom N2-3
\tag{19}
$$

in the range $r\ge3$. The first two terms are asymptotic to one third of the source dimension. Equation (19) is only conditional: no vanishing or adequate upper bound for $\delta_1$ is proved here.

## Literal product constraint

For generic full pairs $(H,\eta)$, differentiation in all actual $H$ directions gives literal pairwise zero products of representatives of $R$, as in [secondary-kernel-incidence.md](secondary-kernel-incidence.md#generic-radical-product-identity). Boundaries annihilate every cycle, so this condition is independent of the representatives.

On that open, the uniquely represented correction spaces satisfy

$$
\boxed{
\mathcal D_j\,\widetilde R=0\quad(j=1,2),
\qquad
\mathcal D_i\mathcal D_j=0\quad(i,j\in\{1,2\}),
}
\tag{20}
$$

where $\widetilde R$ is any cycle representative space of $R$. Each corrected vector has the form $\sum a_id_i+\eta b$ by (11). Multiplying by another such vector, or by a representative $d\in\widetilde R$, gives zero termwise from $d_id=0$ and the fact that $\eta$ annihilates every cycle. Thus (14) and (20) concern the actual coupled corrections, not arbitrary square-zero cycles chosen independently of the first equation.

The exact sequence and growth bound also apply at the fixed power on the cubic-row open. Literal products (20) are asserted here on the full-$H$ generic open; they are not inferred at a special power from a larger-family maximal-rank argument.

## Size and location of the missing correction

At $H=X^p$, $q=2p+5$, Lefschetz decomposition identifies the two ambient middle-form kernels explicitly:

$$
\ker(H:E^{q+2}\to E^{2q-3})=P_X^{q+2},
$$

$$
\ker(H:E^{q+3}\to E^{2q-2})
=P_X^{q+3}\oplus XP_X^{q+1}.
\tag{21}
$$

Only the primitive heights zero, respectively zero and one, are killed by the indicated power. Thus the term “primitive correction” has a literal Lefschetz interpretation at the fixed power.

For a general middle-isomorphism $H$, exterior duality and low-degree injection make
$H:E^{q+2}\to E^{2q-3}$ surjective. Consequently its cycle kernel has the lower bound

$$
\boxed{
\dim\mathcal P_{H,\eta}^{(1)}
\ge\binom N{q+2}-\binom Nq-\binom N{q-5}.
}
\tag{22}
$$

The last subtraction bounds the rank of multiplication by $\eta$ on that middle-form kernel. This lower bound is already positive in the present range: the ratio $\binom N{q+2}/\binom Nq$ exceeds two, while $\binom N{q-5}<\binom Nq$.

Thus the ambient primitive cycle space is large; its vanishing cannot justify removing $\delta_1$. The companion [next-degree multiplier theorem](secondary-next-degree-multiplier-rank.md) does give every nonzero class represented by $\mathcal D_1$ multiplication rank at least $q(q-5)+1$ from $E^{q-5}$ to $\mathsf H_\eta^{2q-3}$, on its generic coefficient open. This is a constraint on each correction direction, not an upper bound on their moving collective dimension.

What remains to control is the special intersection selected by the actual shadow in (13), together with its prolongation and literal annihilation constraints (14), (20). The corrected bound (18) does not settle that intersection or secondary minimality.
