# Uniform determinant progress

Date: 2026-10-06. The unit entry and fixed conjecture were read, together with the reviewed [uniform graph theorem](symmetric-uniform-progress.md), [sector construction](symmetric-sector-structure.md), and [sign obstruction](symmetric-chain-sign.md). The Markdown style skill is applied. This investigation uses algebraic derivations and one delegated cubic calibration of a $135\times135$ first-order matrix; no accepted certificate was replayed and no larger search was launched.

## Result

The repeated-color problem remains unresolved uniformly. The following reductions and restrictions are now available.

* Every critical minor of the target size factors through a single polynomial $\Delta_q$ after dividing out the known incoming-boundary Plücker factors. This polynomial is defined without assuming the desired generic rank. Its nonvanishing is equivalent to the desired endpoint vanishing.
* The determinant remaining after three disjoint color exhaustions is an explicitly identified coefficient of $\Delta_q$. It is also exactly the first-order wedge map on the cohomology of a three-volume form.
* A strict color-weight and vertex-potential inequality is sufficient for a nonzero coefficient even when colors repeat. It is a genuine repeated-color criterion, not an unsigned matching assertion. A uniform feasible weighting has not been constructed.
* The cancellation obstruction persists after the third exhaustion, in arbitrarily larger odd crown blocks. A broad one-pairing Lefschetz family has a uniformly positive kernel, so that natural block construction cannot prove the target.

The polynomial factorization and coefficient identity passed an [independent algebraic audit](uniform-torsion-audit.md). The [block calculation](uniform-block-determinant.md) passed a [separate review](uniform-block-determinant-review.md), and the [color-weight analysis](uniform-color-weight.md) includes a separate analytical audit. These statements provide no new RC dimension or uniform nonvanishing theorem.

## Scalar

Fix odd $q\ge3$, and put

$$
N=3q+2,\qquad p=q+1,\qquad W=\Lambda^pV,\qquad M=\binom Np=2\binom Nq.
$$

Let $R=\mathbb C[c_S:|S|=q]$, with universal form $C=\sum_Sc_Se_S$. In fixed ordered bases define

$$
T_C:V\longrightarrow W,\quad v\longmapsto C\wedge v,
\qquad
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}.
$$

Thus $T_C$ is an $M\times N$ linear matrix, $A_C$ is symmetric, and $A_CT_C=0$.

Let $P(C)=\bigwedge^NT_C\in\Lambda^NW$, with coordinates $P_I(C)$ indexed by $N$-element subsets of the support-basis index set. Each coordinate has degree $N$. Let $J(A)$ be the signed complementary-minor matrix

$$
J(A)_{I,J}=\epsilon_I\epsilon_J\det A_{I^c,J^c},
$$

where $e_I\wedge e_{I^c}=\epsilon_I\,\mathrm{vol}_W$. In particular, $J(A)_{I,I}$ is the ordinary complementary principal minor.

**Proposition.** There is a unique polynomial $\Delta_q\in R$ such that

$$
J(A_C)=\Delta_q(C)\,P(C)P(C)^{\mathsf T}.
\tag{1}
$$

It is homogeneous of degree

$$
\deg\Delta_q=M-3N,
\tag{2}
$$

with the zero polynomial allowed. Moreover,

$$
\Delta_q\not\equiv0
\quad\Longleftrightarrow\quad
h_C^{q+1}=0\text{ generically on }\Lambda^qV.
\tag{3}
$$

**Proof.** The map $T_C$ has generic rank $N$: two disjoint $q$-volumes already give an injective map on $V$. Its rank drops precisely when some nonzero $v$ satisfies $C\wedge v=0$, equivalently $C=v\wedge D$. The incidence over $\mathbb P(V)$ has dimension at most

$$
N-1+\binom{N-1}{q-1}.
$$

Thus the rank-drop locus has codimension at least

$$
\binom{N-1}{q}-(N-1)>1.
\tag{4}
$$

The maximal minors $P_I$ consequently have no common irreducible factor.

Work over $K=\operatorname{Frac}(R)$. Since $A_CT_C=0$, the middle rank is at most $M-N$. If it is smaller, all entries of $J$ vanish and (1) holds with $\Delta_q=0$. If it is exactly $M-N$, its kernel is the image of $T_C$. The complementary-minor matrix then has rank one, with image equal to the line $\Lambda^N\ker A_C=K P(C)$. Symmetry gives $J=fPP^{\mathsf T}$ for a rational scalar $f$.

For every irreducible polynomial $h$, choose a coordinate $P_I$ not divisible by $h$, possible by (4). The identity $f=J_{I,I}/P_I^2$ shows that $f$ is regular at the codimension-one prime $(h)$. Since $R$ is a polynomial ring, a rational function with no irreducible denominator factor is a polynomial. This proves (1); uniqueness follows from $P\ne0$ over the fraction field. Degrees give (2).

On the generic incoming-rank open, $h_C^p=M-N-\operatorname{rank}A_C$. Equation (1) says that rank $M-N$ occurs generically exactly when $\Delta_q$ is nonzero. This proves (3). $\square$

This is a factorization of the actual shared-coefficient minors. It neither replaces the exterior coefficients by independent edge variables nor assumes that the full residual determinant is nonzero. The known boundary relations have been removed exactly; the remaining scalar is the unresolved object.

## Character

For $g\in\operatorname{GL}(V)$, put $\delta=\det g$ and $R_g=\Lambda^pg$. The actual transformations are

$$
A_{gC}=\delta R_g^{-\mathsf T}A_CR_g^{-1},
\qquad
T_{gC}=R_gT_Cg^{-1},
\qquad
P(gC)=\delta^{-1}(\Lambda^NR_g)P(C).
$$

Complementary-minor covariance and (1) give

$$
\Delta_q(gC)
=\delta^{M-N+2-2pM/N}\Delta_q(C)
=\delta^{e_q}\Delta_q(C),
\tag{5}
$$

where

$$
e_q=\frac{qM}{N}-3q
=2\binom{N-1}{q-1}-3q.
\tag{6}
$$

The exponent $e_q$ is an odd integer, as is $M-3N$. Therefore a form fixed by an orientation-reversing involution has $\Delta_q=0$. This excludes a proposed witness with that symmetry; it does not exclude the full generic coefficient space.

For example, any symmetric block construction invariant under exchanging two ordered $q$-blocks has this problem: the exchange has determinant $(-1)^q=-1$. This is an actual relative-invariant obstruction, rather than a choice of basis signs for a determinant term.

## Three-color coefficient

Partition $V=A\oplus B\oplus D\oplus T$ with block dimensions $q,q,q,2$, and write $a,b,d$ for the coefficients of the three block volumes. Put

$$
L=\binom{2q+2}{q+1},\qquad r=L-4q-4.
$$

Choose the same $N$ omitted support vertices as in the two-color graph proof:

$$
\mathcal I={A\cup\{v\}:v\notin A\}
\sqcup\{B\cup\{u\}:u\in A\}.
$$

Let $F(C)=\det A_{\mathcal I^c,\mathcal I^c}$. By (1),

$$
F(C)=\Delta_q(C)P_{\mathcal I}(C)^2.
\tag{7}
$$

The selected incoming minor has highest $a$-coefficient $\pm a^{2q+2}b^q$: the $2q+2$ rows containing $A$ force the columns outside $A$, and the remaining rows force the $q$ columns inside $A$ using the coefficient $b$. It contains no variable $d$, since none of those support rows can contain all of $D$.

The three exhaustive color stages remove respectively

$$
L,\qquad L-2q-4,\qquad L-4q-4
$$

vertices. The determinant coefficient theorem consequently gives

$$
[a^L b^{L-2q-4}d^{L-4q-4}]F
=(-1)^{(3L-6q-8)/2}\det A_{H',H'},
\tag{8}
$$

where

$$
H'={I:|I|=q+1,\ 1\le|I\cap A|,|I\cap B|,|I\cap D|\le q-1\}.
$$

Dividing coefficients in (7) gives the exact identity

$$
\boxed{[a^rb^rd^r]\Delta_q
=(-1)^{(3L-6q-8)/2}\det A_{H',H'}.}
\tag{9}
$$

There is no hidden assumption that the displayed coefficient is a surviving leading term. The unconditional bound $\deg_aF\le L$, together with $\deg_aP_{\mathcal I}=2q+2$, gives $\deg_a\Delta_q\le r$. Thus

$$
[a^L]F=b^{2q}[a^r]\Delta_q.
$$

The second exhaustion bounds the degree in $b$ of this coefficient; the third then bounds its degree in $d$. These sequential bounds prove (9) even if its right side is identically zero. The triple $(r,r,r)$ is an actual leading triple precisely when that residual determinant is nonzero.

Equation (9) identifies a uniform sufficient coefficient problem in one canonical polynomial. It also shows why adding a third color can be too strong as a strategy: if this coefficient vanishes, $\Delta_q$ could still be nonzero through lower triples.

The residual cardinality is

$$
h=|H'|=M-3L+3q+6,
$$

which is odd. Exchanging two $q$-blocks preserves $H'$ and reverses the top orientation. Consequently the residual determinant is anti-invariant under this exchange. In particular, a fully block-symmetric perturbation cannot make it invertible. The same observation applies to a perturbation fixed by swapping the two auxiliary coordinates.

## First-order interpretation

Let $C_0=\operatorname{vol}_A+\operatorname{vol}_B+\operatorname{vol}_D$, with the two auxiliary coordinates unused. Splitting the elementary acyclic pair $1\mapsto\operatorname{vol}$ in each block gives the actual exterior-module model

$$
H(C_0)=R_A\otimes R_B\otimes R_D\otimes\Lambda T,
\qquad
R_X=\bigoplus_{i=1}^{q-1}\Lambda^iX.
$$

Its degree-$p$ support basis is precisely $H'$. Under the top pairing, the residual matrix in (9) is the first-order multiplication map induced by a general perturbation $F\in\Lambda^qV$ on this cohomology module. It respects the actual exterior signs and shared coefficients. The [block derivation](uniform-block-determinant.md) includes the resulting leading determinant expansion for $C_0+tF$.

This interpretation permits actual tensor algebra in place of unsigned Boolean matching. It also reveals a concrete failure of a natural attempt. If $\omega_{AB}$ is a nondegenerate cross pairing and

$$
F=\sum_{i=0}^{(q-1)/2}\omega_{AB}^{i}G_{q-2i},
\qquad G_j\in\Lambda^j(D\oplus T),
$$

then the residual map has nullity at least

$$
\delta_q=\binom{2q}{q}-\binom{2q}{q-2}+q(q-1)-2>0.
\tag{10}
$$

Indeed, the actual truncated Lefschetz kernel in degree $q$ of $R_A\otimes R_B$ has dimension $\delta_q$. On its tensor product with $D$, all positive powers of $\omega_{AB}$ vanish. The only surviving component of $G_q$ is the auxiliary two-volume times a $(q-2)$-form on $D$. Its induced map on $D$ is an alternating matrix of odd size $q$, hence singular. This gives (10) with a literal cohomology kernel.

The obstruction concerns this entire coefficient family, not arbitrary perturbations. In fact the single authorized cubic calibration found full residual rank $135$ modulo $1009$ for an unrestricted shared-coefficient cubic perturbation. Thus the third-color determinant can be nonzero, and no universal vanishing obstruction follows from the block decomposition itself. This small calibration is not a uniform construction or a replacement for the algebraic obstruction proof.

## Repeated-color criterion

Let $G$ be the actual residual support graph on a chosen principal support, with signed entries $\sigma_e c_{s(e)}$. Suppose a spanning doubled-edge/odd-cycle cover $Q$ admits real vertex potentials $y_v$ and one real weight $w_s$ for each **shared color**, satisfying

$$
w_{s(uv)}\ge y_u+y_v
$$

on every edge, with equality exactly on the undirected edges of $Q$. Every determinant term then has color weight at least $2\sum_vy_v$. Equality forces its whole support into $Q$, where the only permutations are the forced transpositions and the two orientations of each odd cycle. Their coefficient is $\pm2^c$ for $c$ odd cycles. Any other term has strictly larger weight and cannot contribute to that color monomial.

This proves noncancellation even if several edges of $Q$ share a color. The [complete weight analysis](uniform-color-weight.md) gives the proof, exact coordinate-weight degeneracy, pair-interaction formulas, and the fixed-support kernel of the weight map. The unresolved constructive problem is to find such a cover and potentials uniformly on the two- or three-color remainder.

The same note enlarges the local six-cycle obstruction: odd crown blocks with $2r$ vertices, for odd $3\le r\le q+2$, occur even after three disjoint color exhaustions. Their cross blocks are odd skew matrices, so their principal rank is at most $2r-2$, with equality generically in their edge coefficients. Arbitrary color weights cannot distinguish their cancelling internal covers. A global determinant expansion must therefore use boundary-crossing arcs on both sides of each crown rather than certify those blocks internally. This is a constraint on an actual coefficient proof, not an obstruction to uncolored perfect $2$-matching.

## Remaining problem

No uniform nonzero coefficient of $\Delta_q$ has been produced. The exact new target can be pursued in two forms:

* Construct a perturbation of the three-volume module making the first-order map invertible, while escaping the linear-factor and single-pairing obstructions.
* Construct a spanning cover with strict shared-color weight inequalities, controlling the crown trades rather than only uncolored Hall coverage.

A failure of either selected ansatz would not imply $\Delta_q\equiv0$, because other coefficients of the full critical determinant remain available. Even proving $\Delta_q\not\equiv0$ for every odd $q$ would settle this strong critical endpoint family, not the entire all-dimensional RC conjecture by itself.
