# Gauge-uniform three-plane secondary exclusion

Date: 2026-10-25. Author: Lacia research team. Status: new quantitative incidence deduction, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used. The endpoint arithmetic below concerns a uniform scalar binomial inequality, not an exterior multiplication instance.

This note strengthens the [three-plane output exclusion](three-plane-secondary-output-exclusion.md) to every degree-five coefficient gauge shift. It applies directly to the [actual Jacobian rank locus](secondary-kernel-second-variation.md), because its rank is unchanged by these shifts.

## Statement

Let $q=2s+3\ge43$ be odd, let $\dim W=N=3q-3=6s+6$, and write $E=\Lambda W$. On a nonempty joint open of actual pairs $(H,\eta)\in E^{q-5}\times E^q$, multiplication by $H$ is an isomorphism $E^{q+1}\to E^{2q-4}$, and

$$
\boxed{
H^{-1}(\eta c)+\xi c\in(S)^2,\qquad
0\ne c\in E^{q-4},\quad \xi\in E^5,\quad
S\in\operatorname{Gr}(3,W)
\quad\text{is impossible}.
}
\tag{1}
$$

The assertion is simultaneous over $c,\xi,S$. It also holds for a fixed symplectic $X$ and $H=X^{s-1}$ on a nonempty full coefficient open in $\eta$.

Thus, for a secondary source-output pair with $cd=0$, the nonzero class $[d]\in H_c^{q+1}$ has no representative in the square of any three-dimensional linear ideal. This includes every change $d\mapsto d+c\xi$ and is stronger than excluding a carrier for only the original output. Generic minimality of the secondary kernel remains open.

## Coefficient gauge and Jacobian rank

For fixed $H$ and $\xi\in E^5$, set

$$
\eta'=\eta+H\xi,\qquad d'=d+\xi c.
\tag{2}
$$

The actual equations $Hd=\eta c$, $\eta d=0$, and $cd=d^2=0$ are preserved by (2). For example,

$$
\eta'd'=\eta d+\eta\xi c+H\xi d+H\xi^2c=0,
$$

using oddness of $\eta,\xi,c$, evenness of $H,d$, and $Hd=\eta c$. The secondary operator itself is invariant under $\eta\mapsto\eta+H\xi$, as established in [the secondary-kernel note](secondary-kernel-incidence.md#coefficient-invariance).

The actual coefficient slice is

$$
\Sigma_{c,d}(\theta,\Phi)
=(\theta d,\theta c-\Phi d),
\qquad
(\theta,\Phi)\in E^q\oplus E^{q-5}.
\tag{3}
$$

Define invertible triangular maps

$$
A_\xi(\theta,\Phi)=(\theta-\Phi\xi,\Phi),
\qquad
B_\xi(u,v)=(u-v\xi,v).
$$

A direct exterior-product calculation gives

$$
\boxed{
\Sigma_{c,d+\xi c}
=B_\xi\Sigma_{c,d}A_\xi.
}
\tag{4}
$$

Its rank and nullity consequently depend only on the output class modulo $cE^5$ for fixed $c$. The second-variation rank condition descends along exactly the gauge directions excluded by (1). The theorem removes the full gauge saturation of the carrier locus inside that rank problem.

The [exact source-cohomology descent](secondary-degree-descent.md#exact-descent-through-the-source-form) is invariant as well, not merely its dimension. Assume $cd=0$, and retain its maps

$$
J_d:E^{q-5}\to H_c^{2q-4},\qquad
\Phi\mapsto[\Phi d],
$$

$$
\mathcal S_d:\ker J_d\to
E^{2q+1}/\bigl(d\operatorname{Ann}(c)^q\bigr),
\qquad \Phi\mapsto[d\theta],
\quad \theta c=\Phi d.
$$

For $d'=d+\xi c$, one has

$$
d'\operatorname{Ann}(c)^q=d\operatorname{Ann}(c)^q,
\qquad J_{d'}=J_d.
$$

For a primitive $\theta$, choose $\theta'=\theta+\Phi\xi$. Then

$$
\theta'c=\Phi d',\qquad
d'\theta'=d\theta,
$$

because the two mixed terms cancel and $\xi^2=0$. Hence $\mathcal S_{d'}=\mathcal S_d$ under the displayed identical source and target spaces. The joint annihilator $\operatorname{Ann}(c)^q\cap\operatorname{Ann}(d)^q$ is unchanged too. Thus the entire exact descent sequence, its two obstruction maps, and the Jacobian rank are intrinsic to $[d]\in H_c^{q+1}$.

## Quantitative bad-coefficient locus

Fix symplectic $X$ and $H=X^{s-1}$. Let $\mathcal Z_X\subset E^q$ be the coefficient locus for which there exist $c\ne0$ and a three-plane $S$ with

$$
H^{-1}(\eta c)\in(S)^2.
\tag{5}
$$

This is a closed cone. Over $\operatorname{Gr}(3,W)$ the spaces $(S)^2\cap E^{q+1}$ form a vector subbundle, and (5) is the projection of a closed incidence over the Grassmannian and $\mathbb P(E^{q-4})$, both proper.

Put

$$
R_s=\binom{2s-7}{s-5},\qquad
D_s=18s+9=\dim\operatorname{Gr}(3,W).
$$

Keeping every coefficient condition used by the preceding three-plane proof gives

$$
\boxed{
\operatorname{codim}\mathcal Z_X
>
\kappa_s:=
\frac{61}{96}R_s-D_s+1
\qquad(s\ge9).
}
\tag{6}
$$

The following argument includes the auxiliary lower gap and line row, so neither is omitted from the estimate.

## Uniform quotient lower gap

On a fixed three-plane quotient $Q$ of dimension $n=3q-6$, use the full wedge tensor

$$
\Lambda^qQ\otimes\Lambda^{q-4}Q
\longrightarrow\Lambda^{2q-4}Q.
$$

Its slots are irreducible general-linear representations. Set

$$
M_Q=\binom nq,\qquad
B_Q=\binom n{q-4},\qquad
A_Q=\binom n{q-2}=\binom n{2q-4}.
$$

After source normalization, the coefficient and target Gram scalars are $B_Q/M_Q$ and $B_Q/A_Q$. For $q\ge7$,

$$
\frac{B_Q}{A_Q}
=\frac{(q-2)(q-3)}{(2q-3)(2q-2)}<\frac14,
\qquad
\frac{A_Q}{M_Q}
=\frac{q(q-1)}{(2q-5)(2q-4)}<\frac12.
$$

Thus the rank-stratum coefficient is less than $3/8$. Every nonzero source has slice rank at least

$$
R_{\mathrm{gap}}=\binom{2q-2}{q}
$$

by the leading-monomial multiplication bound. The fixed-quotient bad coefficient locus has codimension greater than $5R_{\mathrm{gap}}/8+1$. Moving the three-plane costs $D_s$, giving

$$
\operatorname{codim}(\text{failure of some quotient lower gap})
>
\frac58R_{\mathrm{gap}}-D_s+1.
\tag{7}
$$

This is the gap through degree $q-4$. It also supplies the required gap on every line quotient: choose a containing three-plane, then apply the larger-quotient leading-degree argument.

## Remaining row margin

The previous proofs give the following fixed-carrier bounds:

$$
\begin{array}{c|c|c|c}
\text{row}&\text{slice-rank lower bound}&1-\lambda&
\text{carrier dimension}\\
\hline
\text{line row}
&R_{\mathrm l}=\binom{2s-3}{s-2}
&>19/24&6s+5\\
\text{nonisotropic three-plane row}
&R_{\mathrm n}=\binom{2s-4}{s-2}
&>89/96&D_s\\
\text{first isotropic row}
&R_{\mathrm i,2}=(s+6)\binom{2s-6}{s-2}
&>53/96&D_s-3\\
\text{top isotropic row}
&R_s
&>61/96&D_s-3.
\end{array}
\tag{8}
$$

The line row is from [the shifted odd-row proof](shifted-odd-row-factor-exclusion.md); the others are from [the three-plane proof](three-plane-secondary-output-exclusion.md). In each case codimension after the carrier moves is greater than the product of its two middle entries minus its final entry, plus one.

The elementary comparisons

$$
R_{\mathrm{gap}}\ge2R_s,\qquad
R_{\mathrm l}\ge4R_s,\qquad
R_{\mathrm n}\ge R_s,\qquad
R_{\mathrm i,2}\ge2R_s
\tag{9}
$$

show that all bounds in (7)--(8) exceed the right side of (6). For the first comparison, the Vandermonde term with split dimensions $(2s-7)+(2s+11)$ and split degrees $(s-5)+(s+8)$ gives $R_{\mathrm{gap}}\ge R_s\binom{2s+11}{s+8}\ge2R_s$. For the second, adjoining four indices and choosing three gives the factor $\binom43=4$. The third uses $R_s=\binom{2s-7}{s-2}$ and monotonicity in the upper index. For the last,

$$
\frac{\binom{2s-6}{s-2}}{\binom{2s-7}{s-2}}
=\frac{2s-6}{s-4}>2.
$$

Outside the union of these bad loci, the full carrier proof gives (5) no solution. A finite union has its largest component dimension; taking closures of the nonisotropic constructible images preserves dimension. This proves (6).

## Paying for every degree-five shift

Let $F_5=\dim E^5=\binom{6s+6}{5}$. For every $s\ge20$,

$$
\kappa_s>F_5.
\tag{10}
$$

At $s=20$, the required scalar inequality is

$$
61\binom{33}{15}
>
96\left(\binom{126}{5}+368\right),
$$

whose difference is $39\,821\,247\,792>0$. This is only the endpoint of a uniform binomial inequality. Its propagation follows from

$$
\frac{R_{s+1}}{R_s}
=\frac{(2s-5)(2s-6)}{(s-4)(s-1)}
>3,
\tag{11}
$$

since $s^2-7s+18>0$, whereas

$$
\frac{\binom{6s+12}{5}}{\binom{6s+6}{5}}
<
\left(1+\frac1s\right)^5
\le\left(\frac{21}{20}\right)^5<3.
$$

The successive ratio of $D_s-1=18s+8$ is also less than three. The same is therefore true of $F_5+D_s-1$, proving (10).

The gauge subspace $HE^5$ has dimension at most $F_5$. Therefore

$$
\dim(\mathcal Z_X+HE^5)
\le\dim\mathcal Z_X+F_5<\dim E^q.
\tag{12}
$$

The closure of this sum is proper. Its complement is a nonempty coefficient open avoiding every translate $\eta+H\xi$ of the bad locus. Since

$$
H^{-1}((\eta+H\xi)c)=H^{-1}(\eta c)+\xi c,
$$

this proves (1) for fixed $H=X^{s-1}$.

## Full even-form variation

Let $\mathscr H$ denote the nonempty open of actual $H$ satisfying the middle isomorphism, and let $\mathcal Z_H$ be the cone defined by (5).

The projectivizations $\mathbb P(\mathcal Z_H)$ form a closed subset of $\mathscr H\times\mathbb P(E^q)$: use the same proper Grassmannian and projective-source incidence, with $H^{-1}$ regular on $\mathscr H$. Projection of this projective coefficient family to $\mathscr H$ is proper. Upper semicontinuity of fiber dimension gives a nonempty open $\mathscr H'\subset\mathscr H$, containing the power witness after shrinking, on which

$$
\operatorname{codim}\mathcal Z_H>F_5.
\tag{13}
$$

The relative gauge incidence

$$
\{(H,\eta,\xi):H\in\mathscr H',\
\eta+H\xi\in\mathcal Z_H\}
$$

then has image dimension strictly smaller than $\dim\mathscr H'+\dim E^q$ after projection to $(H,\eta)$, by (13) and the $F_5$-dimensional shift parameter. The closure of that image is proper. Its complement proves the nonempty joint-open assertion.

Upper semicontinuity was used only for the proper projectivized coefficient family. No closedness of an arbitrary affine gauge saturation was presumed.

## Low-Jacobian-rank consequence

For a generic secondary pair, $cd=0$ makes $d$ a class of $H_c^{q+1}$. Its degree-five representative changes are $d+cE^5$. Equation (4) shows that every representative has the same coefficient-Jacobian rank.

The theorem excludes every such class admitting a representative in any $(S)^2$, even if the original output has no small carrier. A remaining low-Jacobian-rank pair must retain the actual equations $Hd=\eta c$, $\eta d=0$, $cd=d^2=0$, the large coefficient-syzygy requirement, and avoidance of every three-plane square ideal by its entire $c$-cohomology representative family. The remaining low-rank incidence is not classified.
