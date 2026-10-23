# Almost Lefschetz injection with corank two

Date: 2026-10-23. Author: Lacia research team. Status: a uniform theoretical deduction, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [corank-two row theorem](corank-two-row-injectivity.md) extends to every source degree in the [almost Lefschetz range](symplectic-almost-lefschetz.md). This supplies simultaneous injection by every nonzero member of a suitable four-dimensional quadratic space in more than one cohomological degree. It does not establish the required four-term row or column theorem.

## Statement

Let $q=2s+3\ge5$ be odd, $m=3q-1=6s+8$, $n=m/2$, and $\dim W=m$. Fix a two-form $\eta$ of rank $m-2$.

**Theorem.** For a generic full coefficient $\beta\in\Lambda^qW$, every $0\le t\le s-1$ satisfies

$$
\boxed{\quad
\eta^{s-t}a\in\beta\Lambda^{2s-t}W,
\quad a\in\Lambda^{q+t}W
\quad\Longrightarrow\quad
a\in\beta\Lambda^tW.
\quad}
\tag{1}
$$

For odd $q\ge7$, one nonempty coefficient open satisfies (1) simultaneously for every two-form of rank at least $m-2$. For odd $q\ge5$, the same assertion holds simultaneously over any fixed algebraic family of at most three parameters of such forms. The open can be intersected with the accepted lower-gap open.

In particular, throughout odd $q\ge7$ the same generic coefficient has

$$
\eta^{n-1-p}:H_\beta^p\hookrightarrow H_\beta^{m-2-p}
\qquad(q\le p\le n-2)
\tag{2}
$$

for every two-form of rank at least $m-2$. All smaller nonnegative powers are injective as well. The ambient implication (1) does not assume that $a$ is a cycle.

## Triangular quotient

Write $W=H\oplus\langle x,y\rangle$, where $\eta$ is symplectic on $H$, and put

$$
h=\dim H=6s+6,\qquad n_0=h/2=3s+3,
\qquad k=s-t,\quad p=q+t,\quad l=2s-t.
$$

Let $P_H^d$ be the primitive degree-$d$ representation on $H$, and put $\mathcal Q=\Lambda H/(\eta^k)$. The source quotient in the boundary equation has radical-degree pieces

$$
\begin{aligned}
\mathcal B_{a,t}
&=\Lambda^{l-a}H/\eta^k\Lambda^{t-a}H\\
&=\bigoplus_{j=1}^k\eta^{k-j}P_H^{t-a+2j},
\qquad a=0,1,2.
\end{aligned}
\tag{3}
$$

Exterior powers of negative degree are zero. The displayed primitive degrees are nonnegative even when $t=0$ and $a=2$.

The radical-degree-zero target quotient is zero, since $p+k=n_0$. The degree-one target is

$$
\mathcal T_{1,t}=\mathcal Q^{p+2k-1}
=\eta^{k-1}P_H^{p+1}.
\tag{4}
$$

The degree-two target contains

$$
\mathcal T_{2,t}=\eta^{k-1}P_H^p.
\tag{5}
$$

When $k\ge2$, its other summand is $\eta^{k-2}P_H^{p+2}$; that summand is unnecessary below.

Use the actual coefficient slice

$$
\beta=\beta_0+x\gamma,
\qquad \beta_0\in\mathcal A=P_H^q,
\qquad \gamma\in\mathcal G=P_H^{q-1}.
$$

For a source class $b=b_0+xb_x+yb_y+xyb_2$, the quotient equations $[\beta b]=0$ are

$$
[\gamma b_0-\beta_0b_x]=0,\qquad
[\beta_0b_y]=0,\qquad
[\beta_0b_2+\gamma b_y]=0.
$$

Thus it suffices that the following two maps be injective for the same actual coefficients:

$$
\begin{aligned}
\mathcal B_{0,t}\oplus\mathcal B_{1,t}&\longrightarrow\mathcal T_{1,t},
&(b_0,b_1)&\longmapsto[\gamma b_0-\beta_0b_1],\\
\mathcal B_{2,t}&\longrightarrow\mathcal T_{2,t},
&b_2&\longmapsto\operatorname{pr}_{\mathcal T_{2,t}}(\beta_0b_2).
\end{aligned}
\tag{6}
$$

The two good coefficient opens will be intersected, so the repeated occurrence of $\beta_0$ is preserved.

## Primitive rank

For a highest vector $\eta^{k-j}e_I$ of $\mathcal B_{a,t}$, take $|I|=t-a+2j$, choose $J\subset I$ of size $j-1$, and use coefficient vectors $f_J\alpha$ on the complementary symplectic space. For $a=0$, choose $\alpha$ of primitive degree $q-j$ in the $\mathcal G$ slot; for $a=1,2$, choose primitive degree $q-j+1$ in the $\mathcal A$ slot.

The projection in (6) is equivariant for that complementary symplectic group and nonzero. For $a=0,1$, a highest exterior monomial gives exactly a nonzero multiple of $\eta^{k-1}\gamma'$ with $\gamma'$ primitive of degree $p+1$. For $a=2$, it has nonzero inner product with $\eta^{k-1}\gamma'$ of primitive degree $p$: the paired factors indexed by $J$ occur in a nonempty subset of the terms of that Lefschetz power, all with the same exterior-order sign. Irreducibility makes each of these restricted maps injective.

Put $d=k-j$. The three complementary symplectic ranks and primitive degrees are, respectively,

$$
\begin{array}{c|c|c}
a&\text{symplectic rank}&\text{primitive degree}\\\hline
0&s+t+3+2d&s+t+3+d\\
1&s+t+4+2d&s+t+4+d\\
2&s+t+5+2d&s+t+4+d.
\end{array}
\tag{7}
$$

Embedding a middle primitive representation and wedging with $d$ isotropic vectors gives minimum slice ranks $\operatorname{Cat}_{s+t+4}$ in the first row and at least $\operatorname{Cat}_{s+t+5}$ in the other two. Here $\operatorname{Cat}_u=(u+1)^{-1}\binom{2u}{u}$. Highest-weight degeneration applies to every nonzero source vector in (6): its primitive summands are inequivalent, including the opposite parities of the two coupled slots. Consequently the coupled tensor has minimum slice rank

$$
R_t=\operatorname{Cat}_{s+t+4},
\tag{8}
$$

and the tail tensor has minimum slice rank at least $\operatorname{Cat}_{s+t+5}$.

## Uniform slope

Write

$$
\begin{aligned}
a&=\dim P_H^q,&g&=\dim P_H^{q-1},\\
b_{u,t}&=\binom h{l-u}-\binom h{t-u},
&c_{1,t}&=\dim P_H^{p+1},\qquad c_{2,t}=\dim P_H^p.
\end{aligned}
$$

Rescaling the invariant metric on each source primitive block gives the same Gram estimates as in the corank-two row theorem. The affine rank-$r$ stratum of the coupled tensor has dimension at most $\theta_t r$, and that of the tail tensor has dimension at most $\theta_{2,t}r$, where

$$
\theta_t=
\max\left\{\frac{b_{0,t}}g,\frac{b_{1,t}}a\right\}
+\frac{b_{0,t}+b_{1,t}}{c_{1,t}},
\qquad
\theta_{2,t}=b_{2,t}\left(\frac1a+\frac1{c_{2,t}}\right).
\tag{9}
$$

Uniformly in the entire range,

$$
\boxed{\qquad \theta_t<\frac{11}{24},\qquad
\theta_{2,t}<\frac1{10}.\qquad}
\tag{10}
$$

Here are the comparisons needed to extend the already proved $t=0$ bounds. The upper bounds $\binom h{l-u}$ for $b_{u,t}$ decrease with $t$. Moreover, for $0\le t\le s-2$,

$$
\frac{c_{1,t+1}/\binom h{2s-t-1}}
{c_{1,t}/\binom h{2s-t}}
=\frac{4s+4-t}{2s+5+t}
\frac{s-t-1}{s-t}
\frac{4s+7+t}{2s-t}>1.
\tag{11}
$$

The factors are greater than one, at least one half, and greater than two. Also $\binom h{l-1}/\binom h l=l/(h-l+1)$ decreases with $t$. Therefore the last summand of $\theta_t$ is bounded by the same $t=0$ binomial upper bound. The first two terms have that property directly. The resulting bound, already simplified in the corank-two row theorem, is

$$
\theta_t\le
\frac{(q-2)(q-1)}{(3q-2)(q+1)}
+\frac{(q-2)(q^2-1)}{2(4q^2-1)(q-3)}
<\frac{11}{24}.
$$

For the tail, the corresponding ratio is

$$
\frac{c_{2,t+1}/\binom h{2s-t-3}}
{c_{2,t}/\binom h{2s-t-2}}
=\frac{4s+5-t}{2s+4+t}
\frac{s-t}{s-t+1}
\frac{4s+9+t}{2s-t-2}>1.
\tag{12}
$$

In this range the factors are greater than one, at least two thirds, and greater than two. Hence

$$
\theta_{2,t}\le\frac{2\binom h{q-5}}a
<\frac9{104}<\frac1{10},
$$

using the same exact dimension bounds as at $t=0$. There is no ratio to check when $s=1$.

## Coefficient incidence and moving form

Projectivizing each nonzero source stratum in (6), equations (8)–(10) give bad coefficient codimension greater than

$$
\frac{13}{24}\operatorname{Cat}_{s+t+4}+1.
\tag{13}
$$

The tail has the stronger bound $(9/10)\operatorname{Cat}_{s+t+5}+1$. These bounds first hold in the actual slice $\mathcal A\oplus x\mathcal G$. The full bad locus is a closed cone of coefficient matrices failing quotient injectivity. The dimension theorem for a cone and a linear subspace through the origin transfers the same lower codimension to the full coefficient space.

Thus $\beta b\in\eta^k\Lambda^pW$ forces $b\in\eta^k\Lambda^tW$. Multiplication by $\eta^k$ is injective on $\Lambda^pW$: on each radical-degree-$a$ piece, $p-a+k=n_0-a\le n_0$. Cancelling this actual injective map proves (1).

For simultaneous moving forms, $t=0$ is the corank-two row theorem, whose refined primitive-block estimate gives bad codimension greater than $(13/6)\operatorname{Cat}_{s+4}+1$ for $s\ge2$, exceeding $\binom m2-1$. For $t\ge1$, (13) itself suffices. The ratio $\operatorname{Cat}_{s+5}/\binom{6s+8}{2}$ increases with $s$, since its Catalan growth factor is greater than three and its binomial growth factor is less than three. Throughout $s\ge2$,

$$
\frac{13}{24}
\frac{\operatorname{Cat}_{s+t+4}}{\binom{6s+8}{2}}
\ge\frac{13}{24}\frac{429}{190}
=\frac{1859}{1520}>1.
\tag{14}
$$

This is a uniform inequality for the symbolic dimension formulas. It absorbs the entire projective two-form parameter space. The full-rank orbit is covered by the symplectic almost Lefschetz theorem. Intersecting the finitely many degree opens proves the assertion for every form of rank at least $m-2$ when $q\ge7$. For $q\ge5$, (13) already exceeds three, proving the fixed-family assertion.

Finally, if a smaller power maps a class to a boundary, multiply by the remaining power and apply (2). This gives all intermediate injections on the same coefficient open.

## Four-dimensional quadratic space

Let $L\subset\Lambda^2W$ be a fixed four-dimensional space in which every nonzero form has rank at least $m-2$. Such spaces exist: on a fixed splitting into two $n$-planes, cross quadrics correspond to $n\times n$ matrices, and the corank-at-least-two matrix locus has codimension four. A general projective three-space avoids that locus.

For odd $q\ge9$, the theorem implies simultaneously

$$
Q:H_\beta^q\hookrightarrow H_\beta^{q+2},
\qquad
Q:H_\beta^{q+2}\hookrightarrow H_\beta^{q+4}
\qquad(0\ne Q\in L).
\tag{15}
$$

More generally every degree in (2) has its stated intermediate injection for every member of $L$. This controls individual actual multipliers across degrees. It does not exclude relations among different members of $L$, their quadratic polynomial combinations, or the remaining common-column kernel.
