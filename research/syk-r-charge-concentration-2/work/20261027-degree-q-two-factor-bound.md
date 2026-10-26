# Sharp two-factor bound in degree q

Date: 2026-10-27. Author: Lacia. Status: a uniform generic annihilator theorem and a sharpness construction, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

For a generic balanced coefficient and every odd $q\ge7$, a nonzero class in $H_\gamma^q$ has at most two cohomological linear annihilators. Two occur for every balanced coefficient. This gives a sharper fiber bound for the actual factor-quadratic family generating the full primitive curvature: the cohomological curvature image has dimension at least $3q+e-4$, where $e$ is the generic rank of the raw quadratic module.

## Scalar boundary alignment

Let $q\ge5$ be odd, $n=3q-2$, $E=\Lambda R$, and let $\gamma\in E_q$ be balanced. For $0\ne a\in H_\gamma^q$, put

$$
L_a=\{x\in R:xa=0\text{ in }H_\gamma^{q+1}\}.
$$

If $L_a\ne0$, there is a unique literal representative $a^\circ$ of the class $a$ annihilated by all of $L_a$. In particular,

$$
a^\circ=\operatorname{vol}_{L_a}\,v
\tag{1}
$$

for some form $v$ on $R/L_a$.

Choose a cycle representative $\widetilde a$. For $0\ne x\in L_a$, write

$$
x\widetilde a=\gamma v_x,\qquad v_x\in R.
$$

Multiplying by $x$ and using injectivity of $\gamma$ on $E_2$ gives $xv_x=0$, so $v_x$ is a scalar multiple of $x$. Thus $x(\widetilde a-\lambda_x\gamma)=0$ for one scalar $\lambda_x$.

For independent $x,y\in L_a$, the two equations imply

$$
(\lambda_x-\lambda_y)xy\gamma=0.
$$

Balanced injection on $E_2$ gives $\lambda_x=\lambda_y$. The scalar is therefore common to all nonzero vectors of $L_a$, including the one-dimensional case. Set $a^\circ=\widetilde a-\lambda\gamma$. Uniqueness follows from $x\gamma\ne0$ for a nonzero $x$. The simultaneous literal annihilation is equivalent to (1). The form in (1) is nonzero because the cohomology class is nonzero.

## Uniform three-plane quotient injection

For every odd $q\ge7$, there is a nonempty coefficient open on which

$$
\boxed{
(\gamma\bmod L):\Lambda^{q-3}(R/L)
\hookrightarrow\Lambda^{2q-3}(R/L)
\quad\text{for every }L\in\operatorname{Gr}(3,R).
}
\tag{2}
$$

Apply the established [rectangular quotient deficit](rectangular-quotient-staircase.md#rectangular-rank-deficit) with source degree $s=q-3$. The quotient has dimension

$$
3q-5=q+2s+1,\qquad 2\le s\le q-2.
$$

For each fixed quotient, the bad coefficient locus has codimension strictly greater than

$$
\frac14\binom{2q-2}{q}+1.
\tag{3}
$$

The parameter cost of the moving three-plane is $3(3q-5)$. Binomial unimodality gives, for $q\ge7$,

$$
\begin{aligned}
\frac14\binom{2q-2}{q}
&\ge\frac14\binom{2q-2}{4}\\
&=\frac{(2q-2)(2q-3)(2q-4)(2q-5)}{96}\\
&\ge\frac{16}{3}(2q-2)
>3(3q-5).
\end{aligned}
\tag{4}
$$

The penultimate inequality uses $2q-3,2q-4,2q-5\ge8$. Thus the relative bad incidence has dimension below the full coefficient space. Projection from the proper Grassmannian makes its image closed. Its complement is the required nonempty open, and may be intersected with the balanced open.

If $\dim L_a\ge3$, choose a three-plane $L\subset L_a$. Formula (1), or its restriction to $L$, gives a nonzero literal representative

$$
a^\circ=\operatorname{vol}_L v,
\qquad v\in\Lambda^{q-3}(R/L).
$$

The cycle equation is $(\gamma\bmod L)v=0$, contradicting (2). Therefore, simultaneously for all nonzero degree-$q$ classes on this open,

$$
\boxed{
\dim L_a\le2,
\qquad\dim(Ra)\ge3q-4.
}
\tag{5}
$$

This is the degree-$q$ counterpart of the [sharp four-factor theorem in degree $q+1$](actual-cycle-support-and-model-exclusion-20261027.md#five-plane-quotient-exclusion). It concerns actual cohomological annihilators, with the scalar incoming boundary retained by (1).

## Sharpness on every balanced coefficient

For every balanced coefficient with odd $q\ge5$, some nonzero class in $H_\gamma^q$ has at least two independent linear annihilators.

Let $\mathcal Q$ be the universal quotient of rank $m=3q-4$ on $\operatorname{Gr}(2,R)$. The fixed coefficient induces a square bundle map

$$
\Lambda^{q-2}\mathcal Q
\xrightarrow{\ \overline\gamma\ }
\Lambda^{2q-2}\mathcal Q.
\tag{6}
$$

Its determinant is a section of $(\det\mathcal Q)^D$, where

$$
D=\binom{3q-5}{q-2}-\binom{3q-5}{q-3}>0.
\tag{7}
$$

On a Schubert projective line, $\det\mathcal Q$ restricts to $\mathcal O(1)$. The determinant section either vanishes identically there or has a zero. Hence some two-plane $L$ has a nonzero

$$
v\in\Lambda^{q-2}(R/L),\qquad(\gamma\bmod L)v=0.
$$

The form $a_0=\operatorname{vol}_L v$ is a nonzero degree-$q$ cycle. It cannot be an incoming boundary: if $a_0=c\gamma$ for a scalar $c$, multiplication by a nonzero $x\in L$ and balanced injection on $E_1$ force $c=0$, contradicting $a_0\ne0$. Therefore $[a_0]\ne0$ and $L\subset L_{[a_0]}$.

Combining this construction with (5) proves that the generic maximum annihilator dimension in degree $q$ is exactly two.

## Curvature consequence and limit

For an actual nonzero column $b\in H_\gamma^{q+1}$, the [full-annihilator theorem](20261027-full-annihilator-and-raw-curvature.md) identifies the full degree-$q$ primitive curvature image with the literal coefficient space $V_b$ of the quadratic factor family $\kappa_x(E_t b)$. Let $e$ be its generic evaluation rank, equivalently the generic rank of the actual raw quadratic module.

The companion [factor-family dimension argument](20261027-curvature-span-from-factor-fiber.md) uses a bound $\dim L_a\le d$ to obtain

$$
\dim\bigl((V_b+\mathbb C\gamma)/\mathbb C\gamma\bigr)
\ge n+e-d.
$$

With (5), its actual generic consequence is

$$
\boxed{
\dim\bigl((V_b+\mathbb C\gamma)/\mathbb C\gamma\bigr)
\ge3q+e-4.
}
\tag{8}
$$

The companion note supplies the full rational-map fiber calculation. This improves the earlier assertion that some curvature is nonboundary. It does not show that a nonzero cohomological curvature survives the linear-generated quotient or the restriction to $\ker\nu_b$. Those remain separate compatibility questions, and no projected $9\rho$ estimate follows here.
