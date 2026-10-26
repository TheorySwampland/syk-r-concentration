# Coordinate rigidity of a stationary coefficient

Date: 2026-10-27. Author: Lacia research team. Status: a uniform obstruction to a specified construction mechanism, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [stationary-fiber reduction](stationary-fiber-source-pencil.md) would eliminate the primitive correction if one could find a suitable actual even coefficient in $T_R$. One possible construction is to combine a change of the exterior coordinates with the exact gauge $\eta\mapsto\eta+H\tau$, keeping $\eta$ fixed while moving $H$. This note rules out that construction generically: for one generic $\eta$, uniformly for every middle-isomorphism $H$, its only infinitesimal $H$ direction is scaling. This does not prove that the entire stationary space is $\mathbb CH$.

## Rank of an infinitesimal coordinate action

Let $W$ have dimension $N$, let $1\le k\le N-1$, and work over a field of characteristic zero. For $D\in\operatorname{End}(W)$, write

$$
\rho_k(D)(w_1\cdots w_k)
=\sum_{i=1}^k w_1\cdots D(w_i)\cdots w_k
\tag{1}
$$

for its derivation action on $\Lambda^kW$.

**Lemma.** Every nonzero $D$ satisfies

$$
\boxed{\operatorname{rank}\rho_k(D)
\ge\binom{N-2}{k-1}.}
\tag{2}
$$

If $D$ is a nonzero scalar, then $\rho_k(D)$ is invertible, so (2) holds. Otherwise choose $w\in W$ such that $Dw$ is not proportional to $w$, and choose $\alpha\in W^*$ with

$$
\alpha(w)=0,\qquad \alpha(Dw)\ne0.
$$

The rank-one operator $A=w\otimes\alpha$ obeys $A^2=0$ and

$$
ADA=\alpha(Dw)A.
$$

For $g_t=1+tA$ one has

$$
g_tDg_t^{-1}=D+t[A,D]-t^2ADA,
\tag{3}
$$

so $t^{-2}g_tDg_t^{-1}$ tends projectively to a nonzero multiple of $A$. Conjugation acts on (1) through $\Lambda^kg_t$, and rank cannot increase in this limit. It therefore suffices to compute the rank for $A$.

Choose a basis with $Ae_2=e_1$ and all other images zero. The induced operator replaces $e_2$ by $e_1$ precisely on the monomials containing $e_2$ and not $e_1$. Their number is $\binom{N-2}{k-1}$, and their images are distinct monomials. This proves (2).

This argument uses the actual exterior representation, including every nonscalar endomorphism, rather than only diagonal or nilpotent coordinate directions.

## Uniform avoidance of a product cone

Now let $q\ge29$ be odd, $N=3q-3$, and $E=\Lambda W$. Set

$$
U=\binom Nq,\qquad
P=\binom N{q-5},\qquad
F=\binom N5,\qquad
J=\binom{N-2}{q-1}.
\tag{4}
$$

Let $Y\subset E^q$ be the Zariski closure of the products

$$
\{\Phi\tau:\Phi\in E^{q-5},\ \tau\in E^5\}.
\tag{5}
$$

This is a closed cone and

$$
\dim Y\le P+F-1.
\tag{6}
$$

Indeed, a nonzero product has the one-dimensional scaling family $(\Phi,\tau)\mapsto(a\Phi,a^{-1}\tau)$ in its fiber. Taking the closure does not increase the dimension of the image.

**Theorem.** There is a nonempty Zariski open subset of $E^q$ such that every $\eta$ in it satisfies

$$
\boxed{\rho_q(D)\eta\notin Y
\quad\text{for every nonzero }D\in\operatorname{End}(W).}
\tag{7}
$$

The excluded coefficient locus has codimension at least

$$
\boxed{J-P-F-N^2+2>0.}
\tag{8}
$$

To prove this, form the incidence

$$
\mathcal I=
\{([D],\eta)\in\mathbb P\operatorname{End}(W)\times E^q:
\rho_q(D)\eta\in Y\}.
\tag{9}
$$

The cone condition makes this well defined in $[D]$. For each fixed $[D]$, the inverse image of $Y$ under the linear map $\rho_q(D)$ has dimension at most

$$
U-\operatorname{rank}\rho_q(D)+\dim Y
\le U-J+P+F-1.
$$

Adding the parameter dimension $N^2-1$ gives (8). The incidence is closed and its parameter factor is projective, so its projection is closed. A positive codimension therefore gives the stated nonempty open.

Here positivity follows by elementary binomial estimates throughout the displayed range. The exact adjacent-binomial ratios give

$$
\frac JU
=\frac{q(2q-3)}{(3q-3)(3q-4)}>\frac29,
$$

$$
\frac PU
=\frac{(q-2)(q-3)(q-4)}{8(q+1)(4q^2-1)}<\frac1{32}.
\tag{10}
$$

Thus $J-P>55U/288>U/8$. Since $N\ge84$ and $7\le q\le N/2$,

$$
U\ge\binom N7
=\frac{(N-5)(N-6)}{42}\binom N5
\ge\frac{N^2}{168}F
\ge42F.
\tag{11}
$$

Also $F>N^2$ in this range; for example,

$$
F=\frac{N(N-1)(N-2)(N-3)(N-4)}{120}
\ge\frac{N^5}{1920}>N^2.
$$

Equations (10)--(11) imply $J-P>2F>F+N^2$, proving positivity in (8).

In particular, (7) excludes both a nonzero infinitesimal stabilizer of $\eta$ and a factorization of any nonzero coordinate tangent $\rho_q(D)\eta$ as $H\tau$. The same single open works simultaneously for all actual $H\in E^{q-5}$, and even excludes limits of those products.

## Actual weighted pair

Introduce one odd exterior generator $u$ of weight five, and give $W$ weight one. In the weighted exterior algebra

$$
\widetilde E=E\otimes\Lambda(u),
$$

the original coefficient pair becomes the single weight-$q$ odd form

$$
\mathcal F=\eta+uH.
\tag{12}
$$

For an actual source-output pair, the weight-$(q+1)$ form $d+uc$ satisfies

$$
\mathcal F(d+uc)=\eta d+u(Hd-\eta c).
\tag{13}
$$

Thus its cycle equation is exactly the two original equations. The forced pair is the boundary $\mathcal Fv=\eta v+uHv$. A repaired primitive correction with $\sum_i v_ic_i=Hb$ obeys

$$
\sum_i v_i(d_i+uc_i)+\mathcal Fb
=\sum_i v_id_i+\eta b,
\tag{14}
$$

so this packaging retains the actual source repair.

Every weight-preserving algebra automorphism of $\widetilde E$ has the form

$$
W\longmapsto gW,\qquad
u\longmapsto a u+\tau,
\qquad g\in\operatorname{GL}(W),\ a\ne0,\ \tau\in E^5.
\tag{15}
$$

There are no other terms of weight one, and the weight-five space available for the image of $u$ is $\mathbb Cu\oplus E^5$. These substitutions do define exterior-algebra automorphisms because $u$ and $\tau$ are odd.

Infinitesimally, (15) produces

$$
\dot\eta=\rho_q(D)\eta+H\tau,
\qquad
\dot H=\rho_{q-5}(D)H+aH.
\tag{16}
$$

The $\tau$ term is exactly the known gauge, whose action fixes the literal primitive correction after the source repair in (14).

## Consequence for a stationary construction

Choose $\eta$ on the open from (7), and let $H$ be any actual coefficient satisfying the middle-isomorphism condition. Suppose a motion of the form (16) keeps $\eta$ fixed. Then

$$
\rho_q(D)\eta=-H\tau\in Y.
$$

Equation (7) forces $D=0$. Low-degree injectivity of $H$ then gives $\tau=0$. Consequently

$$
\boxed{\dot\eta=0\text{ in (16)}
\quad\Longrightarrow\quad \dot H=aH.}
\tag{17}
$$

Low-degree injectivity follows from the middle isomorphism by wedging any hypothetical smaller-degree kernel to middle degree. It applies in particular to $\tau\in E^5$.

Scaling belongs to $T_R$ but cannot raise the rank of its correction pencil: $L_{aH}=aL_H$. Thus all weight-preserving coordinate motions, even when combined with the full exact gauge, fail to produce the extra stationary rank witness sought in the preceding note. This conclusion is uniform in $H$ for the same generic $\eta$.

The theorem does not classify non-coordinate directions in $T_R$. In particular it does not assert $T_R=\mathbb CH$, construct that extreme case, or bound $\delta_1$. The actual source conormal relation and the additional [literal source annihilation](secondary-source-annihilator-shadow-bound.md#literal-annihilation-of-the-source-kernel) $K_HD_1=0$ remain constraints on such directions. The latter gives a collective secondary rank bound, but extracting an extra stationary coefficient is still unresolved; the coordinate-and-gauge construction described here cannot supply it.
