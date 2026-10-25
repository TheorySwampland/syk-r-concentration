# Primitive denominator at the even seed

Date: 2026-10-25. Author: Lacia. Status: new analytical deduction, awaiting independent review. The unit entry was read in full. No finite parameter instance, enumeration, or numerical rank calculation is used. The Markdown style skill is applied.

This note studies the actual division equations in the zero-derivative branch of [the incidence theorem](seed-radical-incidence-tangent-20261025.md). A persistent nonzero raw radical forces a divisor of coefficients with extra degree-$q$ kernel inside its own fixed annihilator. The divisor has a quantitative degree bound, clears every primitive denominator, and produces literal exterior division chains at its poles. A separate finite-jet criterion makes the pencil recursion in [the saturation note](seed-radical-saturated-primitive-action-20261025.md) decidable after a bounded number of symbolic obstruction steps. Neither result eliminates the zero-derivative branch.

## Fixed annihilator

Let $q\ge3$ be odd, $N=3q+1$, and $E=\Lambda V$. At a general point $(\beta,a)$ of the raw-radical incidence, suppose

$$
a\ne0,\qquad \operatorname{rank}G_a=0.
\tag{1}
$$

The [incidence theorem](seed-radical-incidence-tangent-20261025.md#exact-differential-rank) implies that the coefficient fiber with $a$ fixed contains a nonempty open subset of

$$
K=\operatorname{Ann}(a)^q.
$$

Put

$$
k=\dim K,
\qquad J=aE_{q-1},\qquad r=\dim J,
\qquad W=\{P\in E_q:\beta P\in J\},
\qquad c=k-\dim W=k-r-1.
\tag{2}
$$

The established primitive theorem gives $W\subset K$ and $\dim W=r+1$, so $c\ge0$. For a general coefficient $\gamma\in K$ the following are actual exterior statements:

$$
\ker(\gamma:K\to E_{2q})=\mathbb C\gamma,
\qquad
J\subseteq\gamma K.
\tag{3}
$$

The first follows from the ambient degree-$q$ exactness on the original coefficient open. The second uses annihilator-valued primitives at $(\gamma,a)$, not an independently assigned image subspace.

Here $k\ge3$ and $r\ge2$. For example, degeneration to a nonzero initial monomial of $a\in E_{q+1}$ gives

$$
r\ge\binom{N-(q+1)}{q-1}=\binom{2q}{q-1},
\qquad k\ge r+1.
\tag{4}
$$

For the rank bound, order exterior monomials by a weight order whose initial monomial of $a$ has support $S$. The products of that monomial with the distinct $(q-1)$-subsets of $V\setminus S$ are independent initial terms. Equivalently, the associated one-parameter degeneration cannot increase multiplication rank. This proves (4) symbolically.

## Actual discriminant

Choose a basis $e_1,\ldots,e_k$ of $K$ and write $\gamma(z)=\sum_i z_i e_i$. Let

$$
M(z):K\longrightarrow E_{2q},\qquad Q\longmapsto\gamma(z)Q
\tag{5}
$$

be its literal multiplication matrix. Its entries are linear in $z$, its generic rank is $k-1$, and $M(z)z=0$ because $q$ is odd.

For each choice $I$ of $k-1$ target rows, take the signed maximal-minor vector of the corresponding $(k-1)\times k$ submatrix. There is a homogeneous polynomial $f_I$ of degree $k-2$, possibly zero, such that this vector equals

$$
f_I(z)\,(z_1,\ldots,z_k).
\tag{6}
$$

Indeed, over the coefficient fraction field a nonzero cofactor vector spans the kernel line $\mathbb Cz$. The proportionality factor is polynomial: a denominator would divide every coordinate $z_i$, whose common divisor is one. At least one $f_I$ is nonzero.

Let

$$
\Delta(z)=\gcd_I f_I(z),\qquad \delta=\deg\Delta,
\tag{7}
$$

defined up to a nonzero scalar. On $\mathbb P(K)$ the common zero locus of the $f_I$ is exactly the locus where (5) has kernel larger than $\mathbb C\gamma$. Thus $\Delta=0$ is its divisorial part, with the multiplicities supplied by the maximal minors.

**Theorem 1.** The zero-derivative branch satisfies

$$
\boxed{\qquad r-1\le\delta\le k-2.\qquad}
\tag{8}
$$

In particular $\Delta$ is nonconstant. Every point of its divisor has an actual degree-$q$ cycle in $K$ independent of the coefficient, so this is a divisor of failure of ambient degree-$q$ exactness as well.

The reduced Plücker coordinate forms

$$
g_I=f_I/\Delta
\tag{9}
$$

have no common divisorial factor and give the rational image map

$$
[\gamma]\longmapsto\gamma K
\in\operatorname{Gr}(k-1,E_{2q}).
\tag{10}
$$

Their common homogeneous degree $e$ obeys

$$
\boxed{\qquad e=k-2-\delta\le c=k-r-1.\qquad}
\tag{11}
$$

Thus the codimension of the primitive space inside $K$ bounds the polynomial degree of the actual coefficient-image map.

### Proof of the degree bound

Let $\mathcal Q$ be the tautological quotient bundle on $\mathbb P(K)$, with

$$
0\longrightarrow\mathcal O(-1)
\longrightarrow K\otimes\mathcal O
\longrightarrow\mathcal Q\longrightarrow0.
$$

Multiplication by the tautological coefficient descends to

$$
\varphi:\mathcal Q(-1)\longrightarrow E_{2q}\otimes\mathcal O.
\tag{12}
$$

It is injective as a sheaf, because it is generically injective and its source is locally free. A general projective line $\ell=\mathbb P(L)\subset\mathbb P(K)$ avoids the codimension-at-least-two common zero locus of the reduced forms $g_I$. Restricting (12) to this line and saturating its image in the trivial target gives an inclusion of vector bundles

$$
\mathcal Q(-1)|_\ell\longrightarrow\mathcal I_\ell
\subset E_{2q}\otimes\mathcal O_\ell.
\tag{13}
$$

Its quotient is torsion of length $\delta$. Locally this follows by diagonalizing a full-rank matrix over the discrete valuation ring of the line: the sum of its invariant-factor orders is the minimum order of its maximal minors. By (6)–(9), those orders along a general line sum to $\deg\Delta$.

Since $\dim L=2$, splitting $K=L\oplus K'$ gives the explicit bundle decomposition

$$
\mathcal Q(-1)|_\ell
\cong\mathcal O_\ell\oplus\mathcal O_\ell(-1)^{\oplus(k-2)}.
\tag{14}
$$

It has one global section. Every fixed $t\in J$ belongs to $\gamma K$ for general $\gamma$ by (3); hence its constant target section belongs to the saturated subbundle $\mathcal I_\ell$. Indeed, the quotient by a saturated subbundle is torsion-free, so a section vanishing generically in that quotient vanishes everywhere. Therefore

$$
r\le h^0(\mathcal I_\ell)
\le h^0(\mathcal Q(-1)|_\ell)+\delta
=1+\delta.
\tag{15}
$$

This is the lower bound in (8). The upper bound follows from the degree $k-2$ of every nonzero $f_I$. Equation (11) is its rearrangement. $\square$

One immediate criterion is worth isolating: if the actual restricted multiplication (5) has no divisorial rank-drop locus, then a general nonzero raw-radical pair cannot have $G_a=0$. More generally, a bound $\deg\Delta<r-1$ excludes that branch. These are conditions on actual exterior multiplication on the fixed annihilator.

## Clearing every primitive

The same discriminant controls all the fixed division equations simultaneously.

**Theorem 2.** For every $t\in J$ there is a homogeneous polynomial map

$$
P_t:K\longrightarrow K,
\qquad\deg P_t=\delta-1,
\tag{16}
$$

which may be chosen linearly in $t$, such that

$$
\boxed{\qquad
\gamma(z)P_t(z)=\Delta(z)t.
\qquad}
\tag{17}
$$

Thus $P_t/\Delta$, interpreted modulo the coefficient line, is the unique rational primitive of $t$. The denominator is the actual rank-drop divisor, not an unrelated determinant introduced by choosing a particular square submatrix.

**Proof.** On the locus of rank $k-1$, the unique primitive modulo $\gamma$ is a regular section $\sigma_t$ of $\mathcal Q(-1)$ satisfying $\varphi\sigma_t=t$. The inclusion $t\in\operatorname{im}M(z)$ holds on this entire rank locus: the augmented rank conditions expressing it are polynomial and hold generically by (3).

At an irreducible divisor, choose a nonvanishing radial coordinate and use a corresponding maximal minor to solve after fixing the coefficient-line ambiguity. Cramer's rule bounds the pole order by the order of that minor after removing the radial coordinate. Minimizing over the minors gives the order of $\Delta$. Hence $\Delta\sigma_t$ has no codimension-one pole. A section of a locally free sheaf on the smooth projective space that is regular in codimension one extends across the remaining codimension-two set. It is therefore a global section of $\mathcal Q(\delta-1)$.

Twisting the tautological sequence gives

$$
0\longrightarrow\mathcal O(\delta-2)
\longrightarrow K\otimes\mathcal O(\delta-1)
\longrightarrow\mathcal Q(\delta-1)
\longrightarrow0.
\tag{18}
$$

Since $k\ge3$, the projective space has dimension at least two, and $H^1(\mathcal O(\delta-2))=0$. Thus the section lifts to the polynomial map (16), proving (17). The relevant line-bundle cohomology is the standard calculation in [Stacks Project, Section 30.8](https://stacks.math.columbia.edu/tag/01XS); no eventual regularity or saturation assertion about universal principal cohomology is being used. Linear choices can be made on the finite-dimensional space $J$. $\square$

The extension across codimension two in this proof applies only to the explicitly locally free bundle $\mathcal Q(\delta-1)$. It does not identify a principal-cohomology module with its reflexive hull and does not remove the genuine divisor $\Delta$.

## Pole cycle

At a generic point of an irreducible divisor where a primitive $\sigma_t$ has a pole of order $m\ge1$, choose a transverse line

$$
\gamma(u)=\gamma_0+u\eta\in K.
$$

After choosing a local coefficient-line complement, write its Laurent expansion as

$$
Q(u)=u^{-m}(Q_0+uQ_1+u^2Q_2+\cdots),
\qquad Q_j\in K,
\quad Q_0\notin\mathbb C\gamma_0.
$$

The literal equation $\gamma(u)Q(u)=t$ gives

$$
\begin{aligned}
\gamma_0Q_0&=0,\\
\gamma_0Q_j&=-\eta Q_{j-1}\qquad(1\le j<m),\\
\gamma_0Q_m&=t-\eta Q_{m-1}.
\end{aligned}
\tag{19}
$$

In particular $Q_0$ is an actual nonboundary class in $H_{\gamma_0}^q$, and $aQ_j=0$ for every member of the chain. The pole order satisfies

$$
m\le\operatorname{ord}_{D}(\Delta)\le k-2.
\tag{20}
$$

Only divisors at which the chosen $t$ actually has a pole are asserted to produce its residue; a factor of $\Delta$ may cancel for some $t$. The singular coefficient $\gamma_0$ is outside the generic degree-$q$ exactness open. These pole classes are necessary exceptional structure of the zero-derivative branch and are not generic counterexamples to RC.

## Finite pencil criterion

The following statement uses the pointwise saturation theorem and does not assume the full zero-derivative branch. Fix a nonzero raw radical $a$ on its established open, put $K=\operatorname{Ann}(a)^q$, and choose an actual primitive $P=P_A\in W_a$ independent of $\beta$. Set

$$
F=K/\langle\beta,P\rangle,
\qquad d=\dim F=k-2,
\qquad
\chi_P([Q])=[PQ]\in H_\beta^{2q}.
$$

The [saturation theorem](seed-radical-saturated-primitive-action-20261025.md#actual-recursive-division) gives a canonical partial endomorphism

$$
\mathsf T_P:\ker\chi_P\longrightarrow F,
\qquad
\mathsf T_P[Q]=[U],\quad\beta U=-PQ.
\tag{21}
$$

Define a decreasing sequence by

$$
F_0=F,\qquad F_1=\ker\chi_P,
\qquad
F_{j+1}=\{v\in F_1:\mathsf T_Pv\in F_j\}\quad(j\ge1).
\tag{22}
$$

**Theorem 3.** The sequence stabilizes by $F_d$. For $Q_0\in K$, the following are equivalent:

* $[Q_0]\in F_d$.
* The first $d$ successive actual obstructions $\chi_P\mathsf T_P^j[Q_0]$, $0\le j<d$, vanish, with each partial iterate defined by the preceding vanishing.
* There is a formal series $Q(z)=\sum_{j\ge0}z^jQ_j$, all $Q_j\in K$, satisfying

    $$
    (\beta+zP)Q(z)=\beta Q_0.
    \tag{23}
    $$

* There is such a rational $K$-valued function, regular at $z=0$, with a denominator of degree at most $d$.

**Proof.** The spaces in (22) descend. Once two consecutive spaces agree, the common space is preserved by $\mathsf T_P$ and no later change occurs. A strictly decreasing chain can lose dimension at most $d$ times, so $F_d=F_{d+1}$. This proves the finite obstruction characterization and identifies $F_d$ as the largest $\mathsf T_P$-invariant subspace inside $\ker\chi_P$.

To obtain actual lifts, choose a complement to $\mathbb C\beta$ in $K$ containing $P$, and let $J_\beta:\beta K\to K$ be the inverse of multiplication by $\beta$ with image in that complement. On the domain where $PQ\in\beta K$, define

$$
L_PQ=-J_\beta(PQ).
$$

Then $\beta L_PQ=-PQ$, $L_P\beta=P$, and $L_PP=0$. The preimage $\widetilde F_d\subset K$ of $F_d$ is preserved by $L_P$. On this space the rational vector

$$
Q(z)=(I-zL_P)^{-1}Q_0
\tag{24}
$$

satisfies (23) by direct expansion. The restriction of $L_P$ to $\langle\beta,P\rangle$ is nilpotent, so

$$
\det(I-zL_P|_{\widetilde F_d})
=\det(I-z\mathsf T_P|_{F_d}).
$$

Its degree is at most $\dim F_d\le d$. Conversely, any formal solution of (23) has $\beta Q_{j+1}=-PQ_j$, hence all the stated obstructions vanish. This proves the equivalences. $\square$

Taking $Q_0=P_B$ for the actual primitives of every $B\in E_{q-1}$ gives a finite criterion for persistence of the same raw $a$ along the coefficient pencil. If the criterion holds for their span, (23) supplies every required rational primitive, while $(\beta+zP)a=0$ already holds. Thus $a$ is a raw radical for generic $z$. If persistence fails, some primitive direction has a nonzero obstruction among the first $k-2$ tests. No unbounded new jet conditions are needed on this fixed finite annihilator space.

Changing the chosen primitive direction to $P+\lambda\beta$ changes the partial operator on the same quotient by

$$
\mathsf T_{P+\lambda\beta}=\mathsf T_P-\lambda I.
\tag{25}
$$

Its domain is unchanged because $\beta Q$ is a boundary. Therefore nilpotency of one chosen operator is not an invariant conclusion about the projective coefficient pencil. Equation (25) prevents treating a choice-dependent nilpotent normal form as a proof that all pole obstructions disappear.

## Small primitive codimension

There is a further literal product consequence useful alongside (11). In the zero-derivative branch, the saturation note gives

$$
WK=\beta K.
$$

Therefore the quotient product map factors through

$$
\Lambda^2(K/W)\twoheadrightarrow K^2/(\beta K).
$$

Since $\dim\beta K=k-1$,

$$
\boxed{\qquad
\dim K^2\le k-1+\binom c2.
\qquad}
\tag{26}
$$

In particular $c\le1$ forces $K^2=\beta K$. For generic $\gamma\in K$, its image $\gamma K$ then equals the same $K^2$, so the map (10) is constant and $\delta=k-2$. This is stronger than the degree-at-most-one conclusion of (11) in the case $c=1$.

## Remaining issue

The zero-derivative branch now requires a substantial exceptional coefficient divisor inside each general fixed annihilator: its degree is at least $r_{q-1}(a)-1$, every primitive has controlled poles on it, and its residues produce actual degree-$q$ cohomology classes annihilated by $a$. A proof that this divisor is absent or has smaller degree would force positive derivative rank.

The argument does not force that divisor to be linear, does not produce an additional linear factor of $a$, and does not show that $a$ is a boundary. In the zero-derivative branch all pencil obstruction tests can consistently vanish on the generic coefficient open, with the required exceptional behavior concentrated at the divisor. Distinguishing the factorless case from the allowable boundary case still needs further exterior information.
