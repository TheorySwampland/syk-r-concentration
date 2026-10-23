# Common-line row reduction to the product radical

Date: 2026-10-23. Author: Lacia research team. Status: a uniform mixed-incidence reduction, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

For generic full coefficients and four generic unrestricted row multipliers, a common-line row obstruction can use only the product radical of the corresponding endpoint kernel. This conclusion has no upper-bound hypothesis on the dimension of that kernel. It strengthens the bounded-corank exclusion in [row action and a common line carrier](row-action-and-line-carrier.md), but does not prove that the product radical vanishes.

## Statement

Let $q\ge11$ be odd, let $\dim W=m=3q-1$, and write $n=m-1=3q-2$. There is a nonempty Zariski open of tuples

$$
(\beta,D_1,D_2,D_3,D_4)
\in\Lambda^qW\times(\Lambda^{q-3}W)^4
$$

with the following property. For every line $L=\mathbb Cx\subset W$, put $R=W/L$, $\gamma=\beta\bmod L$, and

$$
Z_L=\operatorname{Ann}(\gamma)^{q-1}\subset\Lambda^{q-1}R,
\qquad
P_L=Z_LZ_L\subset\Lambda^{2q-2}R.
\tag{1}
$$

Then $\dim P_L\le n$, and the actual restricted multiplication map

$$
\boxed{\quad
P_L^4\longrightarrow\Lambda^{3q-5}R,
\qquad
(t_i)\longmapsto\sum_{i=1}^4(D_i\bmod L)t_i
\quad\text{is injective}.
\quad}
\tag{2}
$$

The coefficient open can be intersected with the established lower-gap open. Suppose actual cycles $h_i=xz_i$, $z_i\in Z_L$, satisfy the four-term row boundary condition

$$
\sum_iD_i h_i\in\beta\Lambda^{q-3}W.
$$

Then every quotient component belongs to the product radical

$$
\boxed{\qquad
z_i\in\operatorname{Rad}(Z_L)
:=\{z\in Z_L:zZ_L=0\}
\qquad(1\le i\le4).
\qquad}
\tag{3}
$$

In particular all $z_i z_j$, including the squares, vanish literally in the exterior algebra. The stronger condition (3) involves the entire actual endpoint kernel, even when its dimension is large.

## Uniform product-space bound

Fix an $n$-dimensional space $R$. The balanced multiplication matrix

$$
B_\gamma:\Lambda^{q-1}R\longrightarrow\Lambda^{2q-1}R
$$

is symmetric under the top pairing, since $q-1$ is even and the source and target have equal dimension. Choose a finite smooth locally closed stratification of $\Lambda^qR$ on which its kernel is a vector bundle. If a stratum has codimension $c$, its tangent conormal contains

$$
Z_\gamma Z_\gamma,
\qquad Z_\gamma=\ker B_\gamma.
\tag{4}
$$

Indeed, for local kernel sections $z,w$, differentiation of $\gamma z=0$ in a tangent direction $\dot\gamma$ gives $\dot\gamma z+\gamma\dot z=0$. Pairing with $w$ yields $\operatorname{top}(\dot\gamma zw)=0$. The perfect pairing in degrees $q$ and $2q-2$ proves (4). Thus

$$
\dim(Z_\gamma Z_\gamma)\le c.
\tag{5}
$$

This argument uses the actual products; it does not assume that $\operatorname{Sym}^2Z_\gamma$ injects into the exterior algebra.

Restriction from $\Lambda^qW$ to the coefficient space on any fixed quotient line is surjective. For a coefficient stratum of codimension $c$, the incidence of pairs $(\beta,L)$ restricting into it has dimension $\dim\Lambda^qW+n-c$. For $c>n$ its coefficient image therefore has positive codimension. Remove the closures of these finitely many images. For $c\le n$, the generic-fiber dimension theorem also makes the carrier locus of that stratum at most $n-c$ dimensional for a generic $\beta$, after discarding any nondominant component. This is a dimension calculation for the actual coefficient stratum, not an assumption of transversality to an arbitrary symmetric-matrix rank locus.

Consequently one coefficient open works for every line, with coefficient-stratum codimension $c\le n$ and carrier dimension at most $n-c$. Equation (5) gives

$$
\boxed{\qquad \dim P_L\le n\quad\text{for every }L.\qquad}
\tag{6}
$$

The stratification argument is invariant under changes of quotient coordinates. One may either use an invariant finite refinement, or cover the line Grassmannian by finitely many standard trivializations and apply the same incidence count in each chart.

## Product-tuple incidence

For every nonzero $t\in\Lambda^{2q-2}R$, multiplication on coefficient degree $q-3$ has rank at least

$$
\boxed{\qquad
\operatorname{rank}\left[
\Lambda^{q-3}R\xrightarrow{\ t\ }\Lambda^{3q-5}R
\right]\ge\binom q3.
\qquad}
\tag{7}
$$

Choose a nonzero coefficient of $t$ on a $(2q-2)$-subset. The coordinate complement has dimension $n-(2q-2)=q$. Restrict the input to its degree-$(q-3)$ exterior power and project the output onto monomials containing the chosen support. The resulting map is a nonzero scalar inclusion on $\binom q{q-3}=\binom q3$ basis vectors.

Refine the coefficient stratification so that $P_L$ also has constant dimension $p\le c$ on each stratum. Fix $\beta$ on the generic-fiber open just obtained. The carrier dimension of a codimension-$c$ stratum is at most $n-c$, and the projective space of nonzero tuples in $P_L^4$ has dimension $4p-1$. For any fixed nonzero tuple, varying a multiplier corresponding to a nonzero component gives rank at least $\binom q3$ by (7). Restriction of the multiplier from $W$ to $R$ is surjective. Thus the multiplier incidence admitting such a zero tuple has codimension at least

$$
\binom q3-(n-c)-4p+1
\ge\binom q3-n-3c+1
\ge\binom q3-4n+1.
\tag{8}
$$

This is positive for every $q\ge11$. Explicitly,

$$
6\left(\binom q3-4(3q-2)+1\right)
=q^3-3q^2-70q+54,
$$

and, with $u=q-11\ge0$, the right side is

$$
u^3+30u^2+227u+252>0.
$$

This is a uniform polynomial comparison, not a finite exterior-instance calculation. Removing the closures of the finitely many bad incidences proves (2) on a nonempty multiplier open for each eligible $\beta$. Performing the same count over the full coefficient open proves the stated nonempty joint open.

## Actual row implication

The lower gap makes the row boundary condition equivalent to

$$
\sum_i(D_i\bmod L)z_i=\gamma a,
\qquad a\in\Lambda^{q-4}R,
\tag{9}
$$

as established in [the exact line restriction](row-action-and-line-carrier.md#exact-line-restriction). In particular, the original boundary is retained.

For arbitrary $w\in Z_L$, multiply (9) by $w$. Since $\gamma w=0$ and $w$ has even degree,

$$
\sum_i(D_i\bmod L)(z_iw)=0.
$$

The tuple $(z_iw)_i$ lies in $P_L^4$. Injectivity (2) gives $z_iw=0$ for every $i$. Since $w$ was arbitrary, this is precisely (3). No bound on $\dim Z_L$ is used.

## Socle interpretation of the radical

The product radical has an equivalent principal-quotient description. For a fixed $\gamma$, the perfect top pairing and symmetry of $B_\gamma$ identify the orthogonal complement of $Z=\ker B_\gamma$ with $\gamma\Lambda^{q-1}R$. Hence for $z\in Z$,

$$
\boxed{\quad
zZ=0
\quad\Longleftrightarrow\quad
\eta z\in\gamma\Lambda^{q-1}R
\quad\text{for every }\eta\in\Lambda^qR.
\quad}
\tag{10}
$$

The forward implication pairs $\eta z$ with every element of $Z$. Conversely, if every such product is a boundary, then $\operatorname{top}(\eta zw)=0$ for every $q$-form $\eta$ and $w\in Z$, so the perfect complementary-degree pairing gives $zw=0$ literally.

In particular, for every $c\in\Lambda^{q-1}R$ and $z\in\operatorname{Rad}(Z)$, the class of $cz$ lies in

$$
\operatorname{soc}\bigl(\Lambda R/(\gamma)\bigr)_{2q-2}.
\tag{11}
$$

Indeed, multiplication by a vector $v$ gives $(vc)z$, which is a boundary by (10). If $\beta=\gamma+xc$ has the lower gap through degree $q-1$, multiplication by this actual $c$ is injective on $Z$ modulo $\gamma\Lambda^{q-2}R$: a boundary $cz=\gamma a$ would make $z+xa$ an actual degree-$(q-1)$ annihilator of $\beta$, up to the fixed expansion sign. Consequently the same map embeds $\operatorname{Rad}(Z)$ into the socle in (11).

The current primitive socle gap does not remove degree $2q-2$. Thus this reformulation does not establish radical vanishing. It isolates a smaller object than the full endpoint kernel and retains the actual transverse coefficient needed by the original lower gap.

## Essential support restriction

There is a further coefficient open, independent of the row multipliers, on which

$$
\boxed{\qquad
0\ne z\in Z_L\quad\Longrightarrow\quad
\dim\operatorname{supp}(z)\ge2q
\quad\text{for every }L,
\qquad q\ge7.
\qquad}
\tag{12}
$$

Here the essential support is the smallest vector subspace whose exterior algebra contains the form. This restriction applies to the full endpoint kernel and hence also to its product radical. It does not assert the absence of a linear factor in a form of large support.

We use the initial-ideal rank argument from the [zero-product support note](zero-product-support-exclusion.md#rank-gain), with its two degrees kept separate. For every nondecomposable $a$-form $z$ on an $n$-space and every multiplier degree $b$, that argument gives

$$
\operatorname{rank}(z:\Lambda^b\longrightarrow\Lambda^{a+b})
\ge\binom{n-a}{b}+\binom{n-a-2}{b-1}.
\tag{13}
$$

Indeed, absence of decomposability makes $\dim(zR)\ge n-a+1$. If $I$ is the leading $a$-element support, the initial principal ideal therefore has an $(a+1)$-element support $J$ not containing $I$. Its degree-$(a+b)$ monomials include all multiples of $I$ and all multiples of $J$ avoiding a fixed element of $I\setminus J$. These disjoint collections have the two sizes in (13).

Set

$$
a=q-1,\qquad b=q,\qquad n=3q-2,
\qquad R_q=\binom{2q-1}{q},\qquad
S_q=\binom{2q-3}{q-1}.
$$

A nondecomposable $z$ imposes at least $R_q+S_q$ independent linear conditions on $\gamma$. Every $z$ supported on at most $d=2q-1$ variables belongs to $\Lambda^{q-1}U$ for some $d$-plane $U\subset W/L$. The line, supporting subspace, and projective form parameters have total dimension at most

$$
n+d(n-d)+\binom d{q-1}-1
=R_q+2q^2-2.
\tag{14}
$$

Coefficient restriction is surjective for each fixed line, so the corresponding incidence image has codimension at least $S_q-2q^2+2$. For $q\ge7$, binomial symmetry and monotonicity give

$$
S_q\ge\binom{2q-3}{4}
\ge\frac{10}{3}(q+4)(q+2)>2q^2-2.
\tag{15}
$$

The second inequality uses $2q-3\ge q+4$, $2q-5\ge q+2$, and $(2q-4)(2q-6)\ge80$. Thus these nondecomposable forms are avoided on one nonempty coefficient open, uniformly over all moving flags.

For decomposable $z$, its projective parameter space for a fixed line is $\operatorname{Gr}(q-1,R)$. The total moving parameter dimension is

$$
n+(q-1)(2q-1)=2q^2-1.
$$

Such a form imposes exactly $R_q$ coefficient conditions. Since $R_q>S_q>2q^2-2$ and both are integers, this incidence also has positive codimension. Removing the closures of the two bad images proves (12). The argument concerns incidence dimensions across the whole interaction range and performs no finite exterior-instance calculation.

## Scope

The theorem excludes every common-line row tuple having a component outside the product radical, uniformly over all moving lines and all quotient coranks. Every nonzero component of an actual residual radical also has essential support at least $2q$. The argument does not assert that the product pairing on $Z_L$ is nondegenerate. Such nondegeneracy is not a consequence of symmetric-matrix structure alone. A separate exterior argument is still needed to eliminate or control the actual radicals, as well as row tuples without a common line carrier.

The four multipliers are unrestricted even forms of degree $q-3$. The proof does not show that a prescribed four-tuple of symplectic powers meets the good multiplier open, and it does not prove the full RC proposition.
