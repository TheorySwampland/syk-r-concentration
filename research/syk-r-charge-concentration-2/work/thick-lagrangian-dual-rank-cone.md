# Thick Lagrangian dual-rank cone

Date: 2026-10-25. Author: Lacia research team. Status: an actual severe-rank family with intrinsic support and border-length bounds, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The [pure Lagrangian rank cone](lagrangian-dual-rank-cone.md) shows that severe actual dual rank is compatible with a large source family. The full Lagrangian filtration gives a substantially stronger support obstruction: severe rank remains possible when the smallest thickness over **all** Lagrangians approaches the middle degree. Generic sources in this family also avoid bounded Lefschetz height and every polynomial bound on the established border sum length.

## Statement

Let $q=2p+5$ with $p\ge18$, and let $U$ be symplectic of dimension

$$
2n=6p+10,
\qquad n=3p+5,
\qquad L\in\Lambda^2U.
\tag{1}
$$

Use the actual source quotient and dual Gram form

$$
\mathcal A=\Lambda^{2p}U/\mathbb CL^p,
\qquad
L^{p-1}T_a(\delta)=\Pi_{L^{p-1}P_U^{2p+6}}(a\delta),
\qquad
D_a=T_a^*QT_a,
\tag{2}
$$

where $\delta\in\Lambda^{2p+4}U$ and $Q(z,z')=\int_U L^{p-1}zz'$.

Choose one Lagrangian $V\subset U$. For $0\le r<p$, define the intrinsic filtration

$$
\mathscr F_r(V)=(V)^{2p-r}\cap\Lambda^{2p}U.
\tag{3}
$$

A complementary Lagrangian $Y$ identifies this space with

$$
\mathscr F_r(V)
=\bigoplus_{h=0}^r\Lambda^{2p-h}V\otimes\Lambda^hY.
\tag{4}
$$

Set

$$
d_p=\left\lceil3\sqrt{p+2}\right\rceil,
\qquad r_p=p-d_p,
\qquad
f_p=\dim\mathscr F_{r_p}(V),
\qquad
N_p=\binom{6p+10}{2p}.
\tag{5}
$$

Then $2\le r_p\le p-2$. The subspace in (3) injects into $\mathcal A$, since its positive Lagrangian weights exclude the weight-zero vector $L^p$.

**Theorem.** Every source in the full linear family $\mathscr F_{r_p}(V)$ satisfies

$$
\boxed{\operatorname{rank}D_a<\frac{\dim\mathcal A}{16}.}
\tag{6}
$$

There is a nonempty Zariski-open subset of this family whose sources have all the following properties:

* Their minimum Lagrangian thickness, taken over all Lagrangians, is exactly $r_p=p-O(\sqrt p)$.
* Every nonzero forced shift $a+\lambda L^p$ has minimum Lagrangian thickness exactly $p$. Thus passing to the source quotient cannot reduce the minimum $r_p$.
* The essential carrier of every representative $a+\lambda L^p$, including $\lambda=0$, is all of $U$.
* The source has maximal Lefschetz height $p$; in particular it is outside the bounded-height family with height at most $2p/5$.
* Its border sum length in the established Lefschetz-decomposable atom family is greater than

$$
K_p=\left\lfloor\frac{f_p-1}{8p^2+20p+1}\right\rfloor.
\tag{7}
$$

The quantity $K_p$ grows exponentially with $p$. These are properties of the actual exterior covariant (2), not of a model tensor.

## Coefficient support

Let the cocharacter scale $V$ by $t$ and $Y$ by $t^{-1}$. Decompose the full actual coefficient space as

$$
\mathcal C=\Lambda^{2p+4}U
=\bigoplus_i\mathcal C_i,
\qquad
\mathcal C_i=\Lambda^iV\otimes\Lambda^{2p+4-i}Y,
\qquad
c_i=\binom ni\binom n{2p+4-i}.
\tag{8}
$$

A source component of $Y$-degree $h$ has weight $2p-2h$. The coefficient block $\mathcal C_i$ has weight $2i-2p-4$. Its projected product therefore has weight $2i-4-2h$. Since $Q$ pairs opposite weights, the contribution from source layers $h,h'\le r$ can be nonzero only if

$$
i+i'=4+h+h'\le2r+4.
\tag{9}
$$

Thus the actual full matrix satisfies

$$
\boxed{D_a(\mathcal C_i,\mathcal C_{i'})=0
\quad\text{whenever }i+i'>2r+4,
\qquad a\in\mathscr F_r(V).}
\tag{10}
$$

Split the coefficient space into the blocks $i\le r+1$, $i=r+2$, and $i\ge r+3$. The last block pairs only with the first. Consequently

$$
\boxed{
\operatorname{rank}D_a
\le2\sum_{i=0}^{r+1}c_i+c_{r+2}
\le2\sum_{i=0}^{r+2}c_i.
}
\tag{11}
$$

For example, the first inequality follows by first allowing all columns in the first two blocks, and then observing that the remaining columns have image in the dual of the first block. No coefficient independence or generic-source assertion is used in (10)–(11).

## A uniform tail estimate

Let

$$
C_p=\binom{2n}{2p+4}.
$$

The ratios $c_i/C_p$ are the probabilities that a uniformly chosen $(2p+4)$-subset of two equal $n$-element sets has $i$ elements in the first set. If $X$ is this count, then

$$
\mathbb P(X\le r+2)
\le\exp\left(-\frac{(p-r)^2}{p+2}\right).
\tag{12}
$$

Here is a self-contained exponential-moment proof. For positive variables with a fixed sum, their elementary symmetric polynomial of a fixed degree is maximized when they are equal: replacing any two variables by their mean increases their product and leaves their sum fixed. Apply this to $n$ copies of $e^{t/2}$ and $n$ copies of $e^{-t/2}$. With $s=2p+4$, it gives

$$
\mathbb E\,e^{t(X-s/2)}
\le\cosh(t/2)^s
\le\exp(st^2/8).
\tag{13}
$$

The final inequality follows termwise from $(2j)!\ge2^j j!$. Apply (13) with $-t$ and optimize the bound $\exp(-t(p-r)+st^2/8)$ at $t=4(p-r)/s$. This proves (12).

Combining (11)–(12), every source in $\mathscr F_r(V)$ obeys the actual rank estimate

$$
\boxed{
\operatorname{rank}D_a
\le2C_p\exp\left(-\frac{(p-r)^2}{p+2}\right).
}
\tag{14}
$$

For the choice (5), the exponent is at least nine. Also

$$
\frac{C_p}{N_p}
=\prod_{j=1}^4\frac{4p+11-j}{2p+j}<81
\qquad(p\ge4).
\tag{15}
$$

Hence

$$
\operatorname{rank}D_a<162e^{-9}N_p<\frac{N_p}{20}
<\frac{N_p-1}{16}=\frac{\dim\mathcal A}{16}.
\tag{16}
$$

For the middle scalar comparison, $e>5/2$ gives

$$
162e^{-9}<\frac{82944}{1953125}<\frac1{20}.
$$

The final comparison in (16) only needs $N_p>5$. To check the filtration range in (5), the polynomial

$$
p^2-15p-9=(p-18)^2+21(p-18)+45>0
$$

implies $3\sqrt{p+2}<p-3$ for $p\ge18$, and therefore $r_p\ge2$. The upper bound $r_p\le p-2$ is immediate. This proves (6).

## Intrinsic thickness and forced shift

Let $\Lambda$ be contraction by the inverse symplectic form. Relative to **every** Lagrangian splitting, it removes one factor from each half. Thus

$$
a\in\mathscr F_s(V')
\quad\Longrightarrow\quad
\Lambda^{s+1}a=0
\tag{17}
$$

for any Lagrangian $V'$. This is an intrinsic lower bound on thickness, rather than a bound tied to the initially chosen $V$.

On $\mathscr F_r(V)$, $\Lambda^{r+1}$ vanishes identically, while $\Lambda^r$ does not. A witness is

$$
L^r e_1\cdots e_{2p-2r}\in\mathscr F_r(V),
\tag{18}
$$

whose $r$-fold contraction is a nonzero scalar multiple of $e_1\cdots e_{2p-2r}$ by the Lefschetz string formula. Therefore a generic source in this family satisfies $\Lambda^ra\ne0$. Equation (17), together with its known membership in $\mathscr F_r(V)$, proves

$$
\boxed{\min_{V'\text{ Lagrangian}}\operatorname{thickness}_{V'}(a)=r.}
\tag{19}
$$

For every $\lambda\ne0$, since $r<p$,

$$
\Lambda^p(a+\lambda L^p)
=\lambda\Lambda^pL^p\ne0.
\tag{20}
$$

Its thickness is at least $p$ for every Lagrangian by (17), and is at most $p$ relative to the original $V$. Hence it is exactly $p$. In particular, the minimum thickness among all representatives of the source class is exactly $r$, attained by the representative in the fixed filtration.

With $r=r_p$, the ratio $r_p/p$ tends to one. Thus severe actual dual rank does not force intrinsic thickness at most $cp$ for any fixed $c<1$.

## Full carrier

For an exterior form $a$, its essential carrier is all of $U$ exactly when

$$
U^*\longrightarrow\Lambda^{2p-1}U,
\qquad \xi\longmapsto\iota_\xi a
\tag{21}
$$

is injective. This is an open condition, and it is nonempty already in $\mathscr F_1(V)$.

Here is an explicit uniform witness. Use a basis $e_1,\ldots,e_n$ of $V$, indices taken cyclically, and put

$$
b_i=e_i e_{i+1}\cdots e_{i+2p-2},
\qquad
a_* =\sum_{i=1}^n f_i b_i.
\tag{22}
$$

The $b_i$ are distinct exterior monomials and are linearly independent. Their carriers jointly contain every basis vector of $V$. Contraction of (22) by a covector on $Y$ gives a linear combination of the $b_i$, so it vanishes only for the zero covector. Contraction by a covector on $V$ gives $-\sum_i f_i\iota_\xi b_i$; it vanishes only when the covector annihilates the carrier of every $b_i$, hence only when it is zero. The two contractions have different bidegrees and cannot cancel. Thus (21) is injective for $a_*$.

Since $\mathscr F_1(V)\subseteq\mathscr F_{r_p}(V)$, a generic source in the family has full carrier. In fact every nonzero forced shift of **any** source in $\mathscr F_r(V)$, $r<p$, has full carrier. In a hypothetical equation

$$
\iota_\xi(a+\lambda L^p)=0,\qquad\lambda\ne0,
$$

the component of $Y$-degree $p$ comes only from contraction of $\lambda L^p$ by the $V^*$ part of $\xi$. Lefschetz injectivity forces that part to vanish. The component of $Y$-degree $p-1$ then comes only from the remaining contraction of $\lambda L^p$ by the $Y^*$ part, since contraction of $a$ now has $Y$-degree at most $r-1$. The same injectivity forces that part to vanish as well.

Thus generic members of the family have full carrier in every forced representative, as asserted.

## Height and border sum length

The top primitive projection $\mathscr F_{r_p}(V)\to P_U^{2p}$ is nonzero, because it is the identity on $\Lambda^{2p}V$. Its nonvanishing is therefore a dense open condition. Such a source has Lefschetz height exactly $p$, unchanged by adding $L^p$. In particular it is outside the entire bounded-height source subspace treated in [the height exclusion](dual-gram-lefschetz-height-exclusion.md).

For border length, use precisely the atom family from [the bounded sum exclusion](source-factor-sum-exclusion.md):

$$
L^{p-t}u,
\qquad 1\le t\le p,
\qquad u\in\Lambda^{2t}U\text{ decomposable},
\tag{23}
$$

taken modulo $\mathbb CL^p$. Its affine parameter dimension is at most

$$
d_p^{\mathrm{sum}}=8p^2+20p+1.
\tag{24}
$$

The projective closure of sums of at most $K$ such atoms has dimension at most $Kd_p^{\mathrm{sum}}-1$. For $K=K_p$ from (7), that dimension is strictly less than $f_p-1$, the dimension of $\mathbb P(\mathscr F_{r_p}(V))$. It cannot contain the fixed filtration family. A generic member consequently has border length greater than $K_p$.

The lower bound is exponential. Indeed,

$$
f_p\ge\binom{3p+5}{2p}
\ge\binom{2p}{p}
\ge\frac{4^p}{2p+1}.
\tag{25}
$$

For the middle inequality, adjoin a fixed $p$-element set to each $p$-subset of a disjoint $2p$-element set. The last inequality follows because the central binomial coefficient is the largest of the $2p+1$ coefficients summing to $4^p$. Dividing (25) by the polynomial in (24) proves exponential growth of the threshold (7).

There is also a stronger size estimate: for $p\ge196$, the severe-rank linear family is within a polynomial factor of the entire source space,

$$
\boxed{f_p\ge\frac{e^{-42}}{2p+1}\,N_p.}
\tag{26}
$$

To prove it, put $S_h=\binom nh\binom n{2p-h}$. The central term is the largest, so $S_p\ge N_p/(2p+1)$. With $d=d_p$, one has

$$
\frac{S_{p-d}}{S_p}
=\prod_{j=1}^d
\frac{(p-j+1)(2p+6-j)}{(p+j)(2p+5+j)}.
\tag{27}
$$

For $p\ge196$, $d\le(7/2)\sqrt p\le p/4$ and $d+1\le4\sqrt p$. The two factors at index $j$ are at least $1-2j/p$ and $1-j/p$. Using $\log(1-x)\ge-2x$ for $0\le x\le1/2$ gives

$$
\log\frac{S_{p-d}}{S_p}
\ge-\frac6p\sum_{j=1}^d j
=-\frac{3d(d+1)}p\ge-42.
\tag{28}
$$

Since $f_p\ge S_{p-d}$, this proves (26). In particular, the source family and its generic border-length lower bound have the same exponential growth rate as the full source space. No comparison asserting that its dimension exceeds its actual dual rank is made.

All the generic conditions above are complements of proper closed subsets of the same irreducible linear family. Their intersection is therefore nonempty. This proves the simultaneous assertions in the theorem, including border limits rather than only literal sums.

## Scope

The construction supplies actual severe dual rank together with nearly middle intrinsic Lagrangian thickness, full carrier in every forced representative, maximal primitive height, and exponential border sum length. It rules out a source-only argument that would force severe dual rank into bounded thickness, thickness at most a fixed fraction less than $p$, bounded Lefschetz height, or polynomial border length in (23).

The sources still lie in a specified Lagrangian filtration of thickness $p-O(\sqrt p)$; no claim places them outside every support filtration. More importantly, no common actual coefficient is asserted to put this family into the even-Gram radical, satisfy the secondary cycle equation, or satisfy the second-variation repair identity. The construction is an obstruction to discarding those coefficient-dependent conditions, and is not a generic secondary-kernel counterexample or a counterexample to RC.
