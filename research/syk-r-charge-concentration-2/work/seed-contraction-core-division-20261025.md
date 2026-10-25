# Division with a complete contraction core

Date: 2026-10-25. Author: Lacia research team. Status: analytical result, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

A complete degree-$\ell$ exterior space on $\ell+1$ covectors creates a one-dimensional obstruction to quotient surjectivity. That obstruction can be removed by a bundle extension argument. Fixed-vector division still holds after adding up to $\ell-2$ further constraints. This resolves a structured part of the diagonal sector left by the [full-curvature duality theorem](seed-full-curvature-duality-20261025.md).

All vector spaces are over $\mathbb C$. Products denote exterior products.

## Statement

Let $H$ have dimension $m$, let $2\le\ell\le m-3$, and let $A_0\subseteq\Lambda^\ell H$. Write

\[
B=A_0^\perp\subseteq\Lambda^\ell H^*.
\]

Assume there is an $(\ell+1)$-dimensional subspace $F\subset H^*$ such that

\[
B_0=\Lambda^\ell F\subseteq B,
\qquad
s=\dim(B/B_0)\le\ell-2.
\tag{1}
\]

Thus $\operatorname{codim}A_0=\ell+1+s\le2\ell-1$.

Suppose $f:A_0\to\Lambda^{\ell+1}H$ is linear and, for every $v$ in a nonempty Zariski open subset of $\mathbb P(H)$,

\[
A\in A_0,\quad vA=0
\quad\Longrightarrow\quad vf(A)=0.
\tag{2}
\]

**Theorem 1.** There is a fixed vector $w\in H$ such that

\[
\boxed{\qquad f(A)=A\wedge w\quad\text{for every }A\in A_0.\qquad}
\tag{3}
\]

The hypothesis (2) applies to all elements of the indicated kernel, including nondecomposable ones. No spanning assertion about decomposable elements or vector-factor intersections is required.

## Projected contraction

Consider the vector space

\[
T=\Lambda^{\ell-1}H^*/\Lambda^{\ell-1}F.
\]

Contraction defines an injective linear map

\[
B/B_0\longrightarrow\operatorname{Hom}(H,T),
\qquad
[\lambda]\longmapsto L_\lambda,
\qquad L_\lambda(v)=[\iota_v\lambda].
\tag{4}
\]

Every nonzero operator in (4) has rank at least $\ell-1$. To prove this, choose a basis of $H^*$ extending a basis of $F$. Since $\lambda\notin\Lambda^\ell F$, some nonzero coordinate coefficient $\lambda_I$ has an index outside $F$. Fix one such outside index $j\in I$. Contract with the $\ell-1$ basis vectors dual to the other indices $i\in I\setminus\{j\}$, and inspect the output coordinates $I\setminus\{i\}$. Each output still contains $j$ and therefore survives in $T$. The resulting square coefficient submatrix is diagonal, up to signs, with nonzero diagonal $\lambda_I$. Indeed, an off-diagonal contraction would have to repeat a retained index. This proves

\[
\operatorname{rank}L_\lambda\ge\ell-1.
\tag{5}
\]

Let $D\subseteq\mathbb P(H)$ be the locus where evaluation on $B/B_0$ is not injective. The incidence of $[\lambda]\in\mathbb P(B/B_0)$ and $[v]\in\mathbb P(\ker L_\lambda)$ gives

\[
\dim D\le(s-1)+(m-\ell),
\qquad
\operatorname{codim}D\ge\ell-s\ge2.
\tag{6}
\]

For $s=0$, take $D=\varnothing$. The set $D$ is closed because it is a projective incidence image.

Choose $0\ne\phi\in\Lambda^{\ell+1}F$, and put

\[
R=F^\perp\subset H,
\qquad Z=\mathbb P(R),
\qquad P^\circ=\mathbb P(H)\setminus Z.
\]

The codimension of $Z$ is $\ell+1\ge3$. For every $[v]\in P^\circ\setminus D$, equation (6) implies that an element of $B$ annihilated by contraction with $v$ must belong to $B_0$. On $B_0=\Lambda^\ell F$, that kernel is precisely one dimensional. Hence

\[
\boxed{\qquad
\ker(\iota_v:B\to\Lambda^{\ell-1}H^*)
=\mathbb C\,\iota_v\phi
\quad([v]\in P^\circ\setminus D).
\qquad}
\tag{7}
\]

## The image bundle

On $P=\mathbb P(H)$ let $\mathcal Q$ be the quotient of $H\otimes\mathcal O_P$ by $\mathcal O_P(-1)$, and set

\[
\mathcal E=\Lambda^\ell\mathcal Q,
\qquad
\mathcal T=\Lambda^{\ell+1}\mathcal Q.
\]

The contractions $\iota_v\phi$ define a bundle map

\[
\sigma_\phi:\mathcal E\longrightarrow\mathcal O_P(1).
\]

It vanishes exactly on $Z$. Thus, on $P^\circ$, there is an exact sequence of vector bundles

\[
0\longrightarrow\mathcal E_0
\longrightarrow\mathcal E
\xrightarrow{\ \sigma_\phi\ }\mathcal O_P(1)
\longrightarrow0.
\tag{8}
\]

Write $U=P^\circ\setminus D$. The annihilator of the image of

\[
A_0\longrightarrow\Lambda^\ell(H/\langle v\rangle)
\]

is $\ker(\iota_v|_B)$. Equation (7) therefore says that, over $U$, the image is exactly $\mathcal E_0$. Consequently

\[
A_0\otimes\mathcal O_U\longrightarrow\mathcal E_0|_U
\]

is a surjective bundle map and has a vector-bundle kernel. Hypothesis (2) makes the map induced by $f$ into $\mathcal T|_U$ vanish on this kernel on a dense open subset. It therefore vanishes on the kernel everywhere on $U$. We obtain

\[
\theta_U:\mathcal E_0|_U\longrightarrow\mathcal T|_U.
\tag{9}
\]

Since $D\cap P^\circ$ has codimension at least two and $\mathcal Hom(\mathcal E_0,\mathcal T)$ is locally free on the smooth variety $P^\circ$, Hartogs extension continues (9) uniquely to

\[
\theta^\circ:\mathcal E_0\longrightarrow\mathcal T
\quad\text{on }P^\circ.
\tag{10}
\]

The precise reflexive-sheaf extension statement used here is [Stacks Project, Tag 0EBJ](https://stacks.math.columbia.edu/tag/0EBJ).

## Extension across the quotient line

Applying $\mathcal Hom(-,\mathcal T)$ to (8) gives an exact sequence on $P^\circ$:

\[
0\longrightarrow\mathcal T(-1)
\longrightarrow\mathcal Hom(\mathcal E,\mathcal T)
\longrightarrow\mathcal Hom(\mathcal E_0,\mathcal T)
\longrightarrow0.
\tag{11}
\]

We claim

\[
H^1(P^\circ,\mathcal T(-1))=0.
\tag{12}
\]

First, the exterior quotient resolution for $\mathcal T(-1)=\Lambda^{\ell+1}\mathcal Q(-1)$ has terms

\[
\mathcal O_P(-\ell-2),\quad
H\otimes\mathcal O_P(-\ell-1),\quad\ldots,\quad
\Lambda^{\ell+1}H\otimes\mathcal O_P(-1).
\]

All of them are acyclic because $\ell+2\le m-1$. The relevant line-bundle cohomology is [Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS). Thus

\[
H^i(P,\mathcal T(-1))=0\quad\text{for every }i.
\tag{13}
\]

Second, $Z$ is a linear subspace of codimension $\ell+1\ge3$, and $\mathcal T(-1)$ is locally free on $P$. Its local cohomology with support on $Z$ vanishes in degrees below $\ell+1$. This follows from the regular sequence defining $Z$ and the depth–local-cohomology relation in [Stacks Project, Lemma 47.11.1](https://stacks.math.columbia.edu/tag/0AVY). The long exact sequence for cohomology with supports therefore gives

\[
H^1(P,\mathcal T(-1))
\xrightarrow{\ \sim\ }
H^1(P^\circ,\mathcal T(-1)).
\tag{14}
\]

Equations (13) and (14) prove (12). Taking global sections in (11), the map (10) consequently lifts to a bundle map

\[
\Theta^\circ:\mathcal E\longrightarrow\mathcal T
\quad\text{on }P^\circ.
\]

The sheaf $\mathcal Hom(\mathcal E,\mathcal T)$ is locally free on all of $P$, and $P\setminus P^\circ$ has codimension at least three. A second Hartogs extension gives a global map $\Theta:\mathcal E\to\mathcal T$.

The [projective quotient-bundle calculation](seed-small-codimension-division-20261025.md) gives

\[
H^0(P,\mathcal Hom(\Lambda^\ell\mathcal Q,
\Lambda^{\ell+1}\mathcal Q))=H.
\]

Hence $\Theta$ is multiplication by a fixed $w\in H$. For every $A\in A_0$ and every $[v]\in U$, the projections of $f(A)$ and $A\wedge w$ modulo $v$ agree. Their difference is divisible by every general vector $v$, and its degree is $\ell+1<m$. It must vanish. This proves Theorem 1. $\square$

## Curvature supplies the hypothesis

For a graph

\[
\mathcal U=\{xA+f(A):A\in A_0\},
\qquad
\Xi=V\mathcal U\cap\Lambda^{\ell+2}H,
\qquad e=\dim\Xi,
\]

condition (2) follows whenever

\[
e\le m-\ell-2.
\tag{15}
\]

Indeed, the vector annihilator of a nonzero degree-$(\ell+2)$ form has dimension at most $\ell+2$. The directions $[v]$ for which $\Xi\cap v\Lambda^{\ell+1}H\ne0$ therefore have dimension at most $e+\ell<m-1$. For every other $v$, the stutter product associated with $vA=0$ satisfies

\[
vf(A)\in\Xi\cap v\Lambda^{\ell+1}H=0.
\]

Under (1), $HA_0$ has codimension exactly one in $\Lambda^{\ell+1}H$. Its annihilator contains $\phi$. If it contained two independent forms, their combined first-contraction space would have dimension at least $2\ell+1$: after an exterior monomial degeneration, two distinct $(\ell+1)$-sets have lower shadows of size $\ell+1$ each with intersection at most one. But all these contractions would lie in $B$, whose dimension is at most $2\ell-1$. This is impossible.

Consequently, if $\dim(V\mathcal U)\le\binom m{\ell+1}+b$, then

\[
e\le b+1.
\tag{16}
\]

For $m=3q$ and $\ell=q-2$, the combination of (15) and (16) applies throughout $b\le2q-1$. In particular it applies on the available extended shadow-chart range $b\le2q-2$. The structural domain requirement becomes

\[
\Lambda^{q-2}F\subseteq A_0^\perp,
\qquad\dim F=q-1,
\qquad
\dim(A_0^\perp/\Lambda^{q-2}F)\le q-4.
\tag{17}
\]

The theorem proves division in this entire branch. It does not assert that every locally dependent contraction space in the remaining diagonal sector contains such a complete core. That classification remains a separate requirement.
