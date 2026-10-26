# Secondary next-degree multiplier rank

Date: 2026-10-27. Author: Lacia.

Status: a uniform quadratic rank floor for every nonzero class in degree $q+2$, awaiting independent review. The argument extends geometric primitive normalization to a quotient two-form. It applies in particular to the nonzero primitive corrections in the actual secondary shadow, but does not bound the dimension of that correction space.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let $q\ge7$ be odd, $\dim W=N=3q-3$, $E=\Lambda W$, $t=q-5$, and $M=H_\eta$ for the actual odd coefficient $\eta\in E^q$.

**Theorem.** On a nonempty full coefficient open, simultaneously for every nonzero $c\in M^{q+2}$,

$$
\boxed{
\operatorname{rank}\left[E^{q-5}\xrightarrow{\ c\ }M^{2q-3}\right]
\ge q(q-5)+1.
}
\tag{1}
$$

This is the next-degree counterpart of the [degree-$(q+1)$ multiplier theorem](secondary-cohomological-multiplier-rank.md). Both coefficient opens can be intersected. The proof needs a stronger quotient-injectivity condition because the primitive correction is now a two-form rather than a vector.

## Quotient coefficient open

Impose the ordinary lower gap

$$
\eta:E^{q-2}\hookrightarrow E^{2q-2}.
\tag{2}
$$

Its nonempty open and the resulting injection in every smaller source degree are established in [the shadow correction note](secondary-shadow-primitive-correction.md#actual-radical-and-lower-gap); the lower-gap argument there applies throughout the present range.

We also impose, for every subspace $L\subset W$ of dimension at most $2t$, the injection

$$
\boxed{
\Lambda^2(W/L)\xrightarrow{\ \bar\eta\ }\Lambda^{q+2}(W/L).
}
\tag{3}
$$

Here $\bar\eta$ is the image of the same actual coefficient in the quotient. We prove that (3) holds on a nonempty coefficient open.

First fix $\dim L=2t$, so $m=\dim(W/L)=q+7$. For a fixed nonzero two-form $u$ on that quotient, the coefficient map

$$
\Lambda^q(W/L)\longrightarrow\Lambda^{q+2}(W/L),
\qquad\theta\longmapsto\theta u
$$

has rank at least $\binom{m-2}{q}=\binom{q+5}{5}$. To see this, choose a nonzero coordinate coefficient of $u$ on a two-set, restrict $\theta$ to its complementary coordinate space, and project the product to the component containing that two-set. The resulting map is a nonzero scalar multiple of an injection.

The parameters $(L,[u])$ form a projective bundle over a Grassmannian, of dimension

$$
2(q-5)(q+7)+\binom{q+7}{2}-1.
\tag{4}
$$

For $q\ge7$, unimodality gives $\binom{q+5}{5}\ge\binom{q+5}{3}$. Thus the coefficient codimension exceeds the parameter dimension by at least

$$
\begin{aligned}
\binom{q+5}{5}
-2(q-5)(q+7)-\binom{q+7}{2}+1
&\ge\frac{q^3-3q^2-16q+360}{6}>0.
\end{aligned}
\tag{5}
$$

The last numerator is positive because $q\ge7$ gives $q^2(q-3)-16q\ge4q(q-4)>0$. Projective incidence makes the bad image closed and proper in $E^q$.

This excludes every kernel on every quotient by a $2t$-plane. It also excludes a kernel on a quotient by a smaller plane $L$: any nonzero two-form on $W/L$ survives some further quotient of dimension $q+7$, and a multiplication relation survives that quotient. This proves (3) on one coefficient open. Intersect it with (2).

## Pair-compatible quotient two-form

Fix $0\ne c\in M^{q+2}$ and choose a cycle representative $\widetilde c$. Put

$$
J=\ker\left(E^t\xrightarrow{\ c\ }M^{2q-3}\right),
\qquad r=\operatorname{codim}J.
$$

The actual primitive is unique by (2):

$$
F\widetilde c=\eta P(F),
\qquad P:J\longrightarrow E^{q-3}=E^{t+2}.
\tag{6}
$$

If $F$ is decomposable with support $S$, then $\eta xP(F)=0$ for every $x\in S$. Since $xP(F)$ has degree $q-2$, (2) gives $xP(F)=0$. Consequently

$$
P(F)=Fu_S,\qquad u_S\in\Lambda^2(W/S).
\tag{7}
$$

The class $u_S$ is unique, and these classes give a regular section of $\Lambda^2\mathcal Q$ on the reduced linear section

$$
X=\bigl(\operatorname{Gr}(t,W)\cap\mathbb P(J)\bigr)_{\mathrm{red}}.
$$

For two closed supports $S,T\in X$, multiply their equations (6) to the same nonzero volume of $S+T$. The difference, followed by division by this volume, gives

$$
\bar\eta\,(\bar u_S-\bar u_T)=0
\quad\text{in }\Lambda(W/(S+T)).
$$

All multiplier volumes have the same degree $t$; choosing their complementary volumes with the same order makes the signs agree. Condition (3) yields the pair compatibility

$$
\boxed{
\bar u_S=\bar u_T\quad\text{in }\Lambda^2(W/(S+T)).
}
\tag{8}
$$

## Descent through codimension-two incidence

We spell out the two-form version of quotient-section descent. Suppose

$$
r\le t(N-2-t)=2qt.
\tag{9}
$$

For every codimension-two subspace $V\subset W$, its Grassmannian of $t$-planes has dimension $t(N-2-t)$. The projective dimension theorem implies that it meets $X$ under (9).

Let $B=\operatorname{Gr}(2,W^*)$, with tautological rank-two bundle $\mathcal A$, and consider the proper incidence

$$
Y=\{(S,A)\in X\times B:S\subset\operatorname{Ann}(A)\}.
\tag{10}
$$

It surjects onto $B$. Evaluation of $u_S$ on $A$ gives a regular section of the pullback of $\det\mathcal A^*=\mathcal O_B(1)$. By (8), all closed points in each incidence fiber give the same value: if $S,T\subset\operatorname{Ann}(A)$, evaluation factors through $W/(S+T)$.

Take the reduced image of this section in the total space of $\mathcal O_B(1)$. Its projection to $B$ is proper and has exactly one closed point in each fiber, so it is finite. Its unique dominating component is birational to $B$ in characteristic zero; no further reduced component can remain, since it would have to coincide pointwise with the dominating component over its image. Normality of the Grassmannian therefore makes this finite birational projection an isomorphism. We obtain a global section of $\mathcal O_B(1)$.

The Plücker identification

$$
H^0(B,\mathcal O_B(1))=\Lambda^2W
$$

supplies a unique $u\in\Lambda^2W$. For each fixed $S\in X$, its evaluation agrees with $u_S$ on every two-plane $A\subset S^\perp$. These two-planes detect all coefficients in $\Lambda^2(W/S)$, so $u_S$ is the image of $u$. Thus

$$
\boxed{
c^\circ=\widetilde c-\eta u
}
\tag{11}
$$

is a cycle representative that is annihilated literally by every decomposable member of $J$. It is nonzero because $c$ is a nonzero cohomology class. The boundary normalization has the displayed sign because $t$ is even.

The section argument works on the reduced linear section and proves exactly what is needed for the rank bound. It makes no assertion that the full scheme has zero vertex torsion.

## Complete Grassmannian exclusion

Suppose $r\le qt$. This implies (9), so choose (11). Select a nonzero coordinate coefficient of $c^\circ$ on a $(q+2)$-set and let $U$ be the complementary coordinate space. Then

$$
\dim U=2q-5,
\qquad
c^\circ:\Lambda^tU\hookrightarrow E^{2q-3}.
\tag{12}
$$

The injection follows by projecting to the component containing the chosen $(q+2)$-set. Therefore no decomposable $t$-form supported in $U$ belongs to $J$.

However,

$$
\dim\operatorname{Gr}(t,U)
=t(2q-5-t)=qt.
\tag{13}
$$

A complete projective variety of this dimension cannot avoid the $r\le qt$ hyperplanes defining $\mathbb P(J)$. This contradiction proves (1).

## Application to the actual correction

The [exact secondary shadow sequence](secondary-shadow-primitive-correction.md#exact-shadow-sequence) identifies its first correction $\mathcal D_1$ with a space of unique literal representatives in $M^{q+2}$. After intersecting coefficient opens, every nonzero $z\in\mathcal D_1$ therefore satisfies

$$
\boxed{
\dim E^{q-5}[z]\ge q(q-5)+1.
}
\tag{14}
$$

This bound holds for the same actual $\eta$ and for every middle form $H$ for which that correction is defined. It does not treat the correction as an independently chosen exterior vector.

In the generic full-$H$ family, the correction also annihilates the radical literally, as established in the shadow note. Thus a nonzero correction must simultaneously generate the cohomological image in (14), lie in the literal kernel of $H$, and satisfy those product constraints. We have not proved these requirements incompatible, nor converted them into an upper bound for $\dim\mathcal D_1$.

The normalization does not extend automatically to degree $q+3$: its first division step would require coefficient injection in degree $q-1$, beyond the lower gap used here. The next degree therefore needs another argument. Neither (1) nor (14) proves secondary minimality or RC.
