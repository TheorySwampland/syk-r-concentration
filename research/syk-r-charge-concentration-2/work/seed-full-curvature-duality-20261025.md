# Full-curvature duality for an exterior graph

Date: 2026-10-25. Author: Lacia. Status: analytical result, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The full shadow of a graph converts its curvature dimension into the domain codimension of a dual graph. This yields fixed-vector division under a single surjective quotient projection, with no bound on the original domain codimension. In particular, the numerical region becomes $t\le\ell$ and $e\le m-\ell-3$. For the seed, these bounds are $t\le q-2$ and $e\le2q-1$, extending the permitted shadow excess by an interval whose length grows with $q$.

All vector spaces are over $\mathbb C$. Products denote exterior products.

## Statement

Let $H$ have dimension $m$, let $1\le\ell\le m-3$, and put

\[
V=\mathbb Cx\oplus H.
\]

Let $A_0\subseteq\Lambda^\ell H$ be a subspace and let $f:A_0\to\Lambda^{\ell+1}H$ be linear. Set

\[
\mathcal U=\{xA+f(A):A\in A_0\},
\qquad W=V\mathcal U,
\qquad
\Xi=W\cap\Lambda^{\ell+2}H,
\qquad e=\dim\Xi.
\tag{1}
\]

Here $\Xi$ is the full pure part of the shadow $V\mathcal U$, not only the span of individual stutter products.

**Theorem 1.** Assume

\[
e\le m-\ell-3
\tag{2}
\]

and that for some $0\ne v\in H$ the quotient map

\[
\rho_v:A_0\longrightarrow\Lambda^\ell(H/\langle v\rangle)
\tag{3}
\]

is surjective. Then there is $w\in H$ such that

\[
\boxed{\qquad\mathcal U=(x+w)A_0.\qquad}
\tag{4}
\]

Equivalently, after fixing exterior signs, $f(A)=wA$ for every $A\in A_0$.

No numerical bound on $t=\operatorname{codim}_{\Lambda^\ell H}A_0$ is assumed in this theorem.

**Corollary 2.** The conclusion holds whenever

\[
\boxed{\qquad t\le\ell,\qquad e\le m-\ell-3.\qquad}
\tag{5}
\]

The corollary extends the endpoint $t=\ell$ excluded by the isolated generic-vector division theorem. More significantly, it permits curvature up to $m-\ell-3$ independently of $t$.

## A surjective projection forces a full first shadow

Fix a volume form on $H$, so that exterior complementary degrees pair perfectly. Define

\[
B^\sharp=\{D\in\Lambda^{m-\ell}H:DA=0\text{ for every }A\in A_0\}.
\tag{6}
\]

Then $\dim B^\sharp=t$. The dual criterion for (3) is

\[
\rho_v\text{ surjective}
\quad\Longleftrightarrow\quad
B^\sharp\cap v\Lambda^{m-\ell-1}H=0.
\tag{7}
\]

Indeed, the annihilator of $A_0$ inside $\Lambda^\ell H^*$ consists of $\ell$-forms whose contraction by $v$ is zero precisely when the corresponding complementary form in (6) is divisible by $v$.

Surjectivity holds on a nonempty open subset of $\mathbb P(H)$. It also implies

\[
HA_0=\Lambda^{\ell+1}H.
\tag{8}
\]

To prove (8), suppose a dual form $\phi\in\Lambda^{\ell+1}H^*$ annihilates $HA_0$. Every first contraction $\iota_u\phi$ then belongs to $A_0^\perp\subset\Lambda^\ell H^*$. For every $v$ in the surjectivity open, the further identity $\iota_v\iota_v\phi=0$ and (7) imply $\iota_v\phi=0$. Since this holds on a dense open set, all contractions of $\phi$ vanish, so $\phi=0$.

Projection of $W$ onto $x\Lambda^{\ell+1}H$ is therefore surjective: the products $h(xA+f(A))$ already project onto this full space. Consequently,

\[
\dim W=\binom m{\ell+1}+e.
\tag{9}
\]

## The dual graph

Put

\[
\ell'=m-\ell-2\ge1,
\qquad
\mathcal D=W^\perp
\subseteq\Lambda^{\ell'+1}V,
\tag{10}
\]

where orthogonality uses the top-degree pairing on $V$. Because $W$ projects onto all of $x\Lambda^{\ell+1}H$,

\[
\mathcal D\cap\Lambda^{\ell'+1}H=0.
\tag{11}
\]

Thus contraction along the $x$-coordinate identifies $\mathcal D$ with a graph

\[
\mathcal D=\{xC+g(C):C\in C_0\},
\qquad
g:C_0\longrightarrow\Lambda^{\ell'+1}H.
\tag{12}
\]

Orthogonality to $\Xi$ gives

\[
C_0\subseteq\Xi^\perp\subseteq\Lambda^{\ell'}H.
\]

By (9),

\[
\dim\mathcal D
=\binom m{\ell'+1}+\binom m{\ell'}
-\binom m{\ell+1}-e
=\binom m{\ell'}-e.
\]

Hence equality holds:

\[
\boxed{\qquad C_0=\Xi^\perp,\qquad\operatorname{codim}C_0=e.\qquad}
\tag{13}
\]

The full-shadow relation supplies the second crucial inclusion:

\[
V\mathcal D\subseteq\mathcal U^\perp.
\tag{14}
\]

Indeed, for $d\in W^\perp$, $u\in\mathcal U$, and $v\in V$, the product $(vd)u$ is, up to sign, $d(vu)=0$ because $vu\in W$. On the pure $H$ part, (14) reads

\[
(V\mathcal D)\cap\Lambda^{\ell'+2}H
\subseteq\mathcal U^\perp\cap\Lambda^{\ell'+2}H
=B^\sharp.
\tag{15}
\]

Here $\ell'+2=m-\ell$, matching (6).

## Division of the dual graph

Take a general vector $v$ in the surjectivity open of (3). If $C\in C_0$ and $vC=0$, then (12), (14), and (15) give

\[
vg(C)\in B^\sharp\cap v\Lambda^{\ell'+1}H=0
\tag{16}
\]

by (7). This holds for every such $C$, including nondecomposable elements.

The [small-codimension division theorem](seed-small-codimension-division-20261025.md) now applies to $g$: its domain codimension is $e$, and

\[
e\le m-\ell-3=\ell'-1.
\]

There is therefore a vector $w\in H$ such that, with $z=x+w$,

\[
\boxed{\qquad\mathcal D=zC_0.\qquad}
\tag{17}
\]

This argument uses the full curvature only through the actual annihilator graph $W^\perp$ and inclusion (14). It makes no assumption about a Grassmannian linear section.

## Return to the original graph

Since $W=\mathcal D^\perp$, equation (17) implies

\[
z\Lambda^{\ell+1}H\subseteq W.
\tag{18}
\]

For any $u\in\mathcal U$, decompose it relative to $V=\mathbb Cz\oplus H$ as

\[
u=zA+c,\qquad c\in\Lambda^{\ell+1}H.
\]

For every $h\in H$, the product $hu$ lies in $W$. Subtracting its $z$-part, which belongs to $W$ by (18), gives

\[
hc\in W\cap\Lambda^{\ell+2}H=\Xi.
\tag{19}
\]

If $c\ne0$, then its vector annihilator has dimension at most $\ell+1$. Equivalently,

\[
\dim Hc\ge m-\ell-1.
\tag{20}
\]

This also follows from a leading monomial of $c$ and all complementary basis vectors. Equations (19), (20), and (2) contradict one another. Hence $c=0$ for every $u\in\mathcal U$. Since $z=x+w$ has $x$-coordinate one, its graph domain is still exactly $A_0$. This proves Theorem 1.

To prove Corollary 2, let $B=A_0^\perp\subset\Lambda^\ell H^*$. Its dimension is $t$. A nonzero degree-$\ell$ form has radical dimension at most $m-\ell$. The incidence

\[
\{([v],[\lambda])\in\mathbb P(H)\times\mathbb P(B):\iota_v\lambda=0\}
\]

therefore has dimension at most $m-\ell+t-2$. If $t\le\ell$, its image in $\mathbb P(H)$ is proper, so a vector satisfying (3) exists. For $t=0$ the conclusion is immediate. $\square$

## Seed consequence

In the seed notation, let $m=3q$, $\ell=q-2$, and suppose an actual graph chart has been obtained for

\[
\mathcal U=\operatorname{Ann}(a)^{q-1},
\qquad
\dim\operatorname{Ann}(a)^q=S+b,
\qquad
r_{q-1}(a)=S+t,
\qquad S=\binom{3q}{q-1}.
\]

Whenever $t\le q-2$, equation (8) holds, and the pure curvature satisfies $e\le b$. Theorem 1 therefore gives an actual factor of $\mathcal U$ throughout the two-parameter region

\[
\boxed{\qquad t\le q-2,\qquad b\le2q-1,\qquad}
\tag{21}
\]

provided the graph chart is available. As in the [growing-annihilator theorem](seed-growing-annihilator-rigidity-20261025.md), $a\mathcal U=0$ then forces the same vector to divide $a$, because the complementary multiplication rank of a nonzero residual degree-$(q+1)$ form exceeds these linear values of $t$.

The [extended shadow-range theorem](seed-dual-shadow-range-20261025.md) supplies its own explicit large-$q$ hypotheses for the actual chart and combines them with this result. In particular, its uniform chart range $b\le2q-2$ lies inside (21).

Theorem 1 gives an additional structural obstruction without assuming $t\le q-2$. If a graph in the stated curvature range has no vector factor, then

\[
\boxed{\qquad
A_0\longrightarrow\Lambda^\ell(H/\langle v\rangle)
\text{ is nonsurjective for every }0\ne v\in H.
\qquad}
\tag{22}
\]

Thus the remaining diagonal sector requires a locally dependent contraction space $B=A_0^\perp$. This conclusion does not classify that space or exclude the sector.

## Limit of a local spanning argument

A proposed way to handle the remaining sector was to assume that intersections with vector-factor spaces span a small-codimension subspace of an exterior ideal. That assertion is false already with two extra linear constraints.

Let $H=F\oplus Z$, choose independent $z_1^*,z_2^*\in Z^*$ and independent forms $\phi_1,\phi_2\in\Lambda^{\ell-1}F^*$, and put $I=Z\Lambda^{\ell-1}H$. On $I$, consider

\[
\lambda_1=z_1^*\wedge\phi_1+z_2^*\wedge\phi_2,
\qquad
\lambda_2=z_2^*\wedge\phi_1,
\qquad
\mu=z_1^*\wedge\phi_1.
\]

Let $A_0=\ker\lambda_1\cap\ker\lambda_2\subset I$. The functional $\mu$ is nonzero on $A_0$, since these three functionals are independent on $I$. Nevertheless, for every $z\in Z$,

\[
\iota_z\mu\in\operatorname{span}\{\iota_z\lambda_1,\iota_z\lambda_2\}.
\]

If $z_2^*(z)\ne0$, the latter two contractions span $\phi_1,\phi_2$; if $z_2^*(z)=0$, the first contraction agrees with $\iota_z\mu$. Consequently $\mu$ vanishes on every $A_0\cap z\Lambda^{\ell-1}H$. These intersections do not span $A_0$.

This symbolic obstruction rules out the local spanning shortcut. It does not contradict Theorem 1 and does not establish a counterexample to factorization under the seed's full-curvature hypotheses.
