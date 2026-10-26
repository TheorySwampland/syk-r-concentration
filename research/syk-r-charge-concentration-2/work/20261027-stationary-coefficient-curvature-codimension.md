# Stationary coefficient codimension from primitive curvature

Date: 2026-10-27. Author: Lacia. Status: a general exterior-algebra argument and its actual stationary-fiber consequence, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The coefficient space of a fixed actual primitive has exponentially large codimension in the small-multiplier-rank range. The missing ingredient in the earlier stationary argument is the low degree of the relations of a small-codimension exterior ideal. Every such relation produces a primitive curvature annihilated by all allowed coefficients. If every curvature vanished, the primitive would extend to multiplication by one vector and would represent a boundary.

## Statement

Let $q\ge5$ be odd, $n=3q-2$, $E=\Lambda R$, and $t=q-3$. Let $J\subset E_t$ have codimension $r$, and let

$$
P:J\longrightarrow E_{t+1}
$$

be linear. Define

$$
D_P=\{\eta\in E_q:\text{ there is }c\in E_{q+1}
\text{ with }Fc=\eta P(F)\text{ for every }F\in J\}.
\tag{1}
$$

Assume $P$ is not of the form $P(F)=Fa$ for one $a\in R$. For any integer $s$ with

$$
1\le s\le q-1,
\qquad r<\binom{t+s}{s},
\tag{2}
$$

one has

$$
\boxed{\operatorname{codim}_{E_q}D_P
\ge\binom{2q-s-1}{q}.}
\tag{3}
$$

The space in (1) is linear. No balance, genericity, cycle condition, or decomposition assumption is needed for this statement. The same bound applies to every linear coefficient space $D\subset D_P$ carrying a transport $T:D\to E_{q+1}$ with $FT(\eta)=\eta P(F)$.

In particular,

$$
r<\binom q3
\quad\Longrightarrow\quad
\operatorname{codim}D_P\ge\binom{2q-4}{q}.
\tag{4}
$$

This covers the scheme-alignment range $r\le q^2-9$ for odd $q\ge9$, and the whole canonical-alignment range $r\le2q(q-3)$ for odd $q\ge13$. These cutoffs follow directly from the polynomial inequalities in (2), without exterior instances.

## A coefficient minor

For any nonzero $u\in E_d$ and any $k\le n-d$,

$$
\operatorname{rank}(u\wedge:E_k\longrightarrow E_{d+k})
\ge\binom{n-d}{k}.
\tag{5}
$$

Choose a nonzero coefficient of $u$ on a coordinate $d$-set $A$. Restrict the source to coordinate $k$-sets $B$ disjoint from $A$, and project the target to coordinates $A\cup B$. The resulting square minor is diagonal with the chosen coefficient on its diagonal, up to signs. Indeed another such source set $B'$ can contribute to the coordinate $A\cup B$ only if $B'\subset B$, hence only if $B'=B$.

## The ideal fills in a low degree

Put $I=EJ$. Under (2),

$$
I_{t+s}=E_{t+s}.
\tag{6}
$$

Otherwise choose a nonzero element $u\in E_{n-t-s}$ annihilating $I_{t+s}$ under the top exterior pairing. Then

$$
E_su\subset J^\perp\subset E_{n-t}.
$$

By (5), the left side has dimension at least $\binom{t+s}{s}$, whereas $\dim J^\perp=r$. This contradicts (2). Since $E$ is generated in degree one, (6) also holds in every larger degree. Therefore

$$
\operatorname{topdeg}(E/I)\le t+s-1.
\tag{7}
$$

Let $K$ be the relation module in the homogeneous presentation

$$
0\longrightarrow K\longrightarrow E\otimes J
\longrightarrow I\longrightarrow0,
\tag{8}
$$

where each generator in $J$ is placed in degree $t$. Every minimal homogeneous generator of $K$ has degree at most $t+s+1$.

To see this, the Cartan resolution of the residue field over $E$ has its free generators in internal degree $i$ at homological degree $i$. Consequently the degree-$d$ term computing $\operatorname{Tor}^E_2(E/I,\mathbb C)$ uses $(E/I)_{d-2}$, which is zero for $d>t+s+1$ by (7). The exact sequence $0\to I\to E\to E/I\to0$ gives

$$
\operatorname{Tor}^E_1(I,\mathbb C)
\cong\operatorname{Tor}^E_2(E/I,\mathbb C).
$$

These are exactly the minimal relation generators in (8). There are no degree-$t$ relations because $J$ is a subspace of $E_t$. Thus these generators have degrees $t+j$ with

$$
1\le j\le s+1.
\tag{9}
$$

## Exact curvature description of the coefficient space

For a homogeneous relation

$$
\sigma=\sum_i a_i\otimes F_i\in K_{t+j},
\qquad a_i\in E_j,
\qquad\sum_i a_iF_i=0,
$$

define its primitive curvature by

$$
\Theta_P(\sigma)=\sum_i a_iP(F_i)\in E_{t+j+1}.
\tag{10}
$$

There is an exact description

$$
\boxed{D_P=\{\eta\in E_q:\eta\Theta_P(\sigma)=0
\text{ for every homogeneous relation }\sigma\in K\}.}
\tag{11}
$$

For necessity, take $c$ as in (1). Because $q$ is odd,

$$
0=\sum_i a_iF_ic
=\sum_i a_i\eta P(F_i)
=(-1)^j\eta\Theta_P(\sigma).
\tag{12}
$$

For sufficiency, suppose the right side of (11) holds. The left $E$-linear map on $E\otimes J$ given on generators by $F\mapsto\eta P(F)$ vanishes on $K$, by the same sign calculation. It therefore defines an $E$-linear map $I\to E$ of degree $q+1$. Every homogeneous $E$-linear map from an ideal of the exterior algebra to $E$ extends to an $E$-linear map $E\to E$, so it has the form $x\mapsto xc$ for some $c\in E_{q+1}$. Restricting to $J$ gives (1).

For completeness, this extension fact follows directly from the perfect top pairing. If $f:I\to E$ has degree $a$, extend the functional $x\mapsto\operatorname{top}(f(x))$ from $I_{n-a}$ to $E_{n-a}$, and represent the extension as $x\mapsto\operatorname{top}(xc)$ for a unique $c\in E_a$. For $x\in I_d$ and $y\in E_{n-a-d}$, $E$-linearity gives

$$
\operatorname{top}(yf(x))
=\operatorname{top}(f(yx))
=\operatorname{top}(yxc).
$$

The perfect pairing implies $f(x)=xc$. This proves the extension claim without a grading ambiguity.

It is enough in (11) to use a homogeneous generating set of $K$: curvature respects left multiplication, and moving an odd-degree coefficient past $\eta$ changes only a sign.

## A low-degree nonzero witness

If every relation curvature vanished, $P$ itself would descend to an $E$-linear map $I\to E$ of degree one. The same extension argument would give $P(F)=Fa$, contrary to the assumption. Hence at least one minimal relation generator has nonzero curvature $u$.

By (9), this witness has degree

$$
\deg u=t+j+1=q-2+j,
\qquad 1\le j\le s+1.
\tag{13}
$$

Equation (11) gives $D_P\subset\ker(u\wedge:E_q\to E_{q+\deg u})$. Therefore (5) yields

$$
\operatorname{codim}D_P
\ge\binom{n-\deg u}{q}
=\binom{2q-j}{q}
\ge\binom{2q-s-1}{q},
$$

which proves (3). The restriction $s\le q-1$ ensures that the last coefficient is nonzero.

## Actual stationary fiber

Use the notation and coefficient open of the [stationary-primitive note](20261027-stationary-primitive-coefficient-locus.md). Fix an actual multiplier kernel $J$, its distinguished class $\zeta$, and hence its canonical primitive $P$. Assume

$$
r<R_q:=\binom{2q-3}{q-3}.
\tag{14}
$$

This actual $P$ cannot be multiplication by a common vector. Indeed, if $P(F)=Fa$, the primitive equation gives

$$
F(b^\circ-\gamma a)=0\qquad(F\in J),
$$

since $t$ is even. A nonzero form of degree $q+1$ has degree-$t$ multiplication rank at least $R_q$ by (5), so (14) forces $b^\circ=\gamma a$, contradicting the nonzero cohomology class. Equivalently, canonical normalization and hyperplane coverage first force $a=0$, and then the same rank argument forces $b^\circ=0$.

Thus (3) applies to the actual coefficient space $D_P$. The fixed-$(J,\zeta)$ fiber is an open part of the quadratic locus

$$
\{\gamma\in D_P:\gamma T_P(\gamma)=0\},
$$

and its coefficient image has codimension at least the bound in (3). More strongly, at every point of this stationary fiber, the allowed first-order coefficient directions lie in the fixed linear space $D_P$. Their codimension is already at least that bound, irrespective of whether the remaining quadratic locus is singular.

The [full-domain output-rank argument](20261027-primitive-quadratic-output-rank.md) proves that a nonboundary transport on all of $E_q$ has a large quadratic output span. The present argument uses the fixed-$J$ primitive relation itself and quantifies how far its linear coefficient domain must be from all of $E_q$.

## Remaining scope

This controls a stationary actual pair $(J,\zeta)$, not the cost of moving $J$ or its distinguished class. It does not bound the degree-one vertex torsion of a general Grassmannian linear section, nor show that a coefficient-dominating family cannot compensate by such motion. In particular no projected $9\rho$ bound or full RC conclusion follows without controlling that motion. The new quantitative requirement is that any compensation must recover at least $\binom{2q-s-1}{q}$ independent coefficient directions in the range (2).
