# Two-Lagrangian source exclusion

Date: 2026-10-25. Author: Lacia research team. Status: a common-coefficient theorem at a symplectic-power specialization, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [ordinary carrier theorem](ordinary-carrier-secondary-exclusion.md) excludes sources supported on moderately large subspaces. A sum of two Lagrangian-supported forms can have full ordinary support. This note excludes all such actual sums by a different degeneration: the sum of their source spaces degenerates to a subspace of the first Lagrangian thickening.

## Statement

Put

$$
q=2p+5,\qquad n=3p+6,\qquad \dim W=2n,
\qquad k=2p+1,
\qquad H_0=X^p
\tag{1}
$$

for a fixed symplectic form $X$. Write

$$
g=\frac{n(n+1)}2,
\qquad
F_{p,1}=\binom nk+n\binom n{k-1},
\tag{2}
$$

$$
B_{p,1}=\binom{n-1}{2p+5}=\binom{n-1}p,
\qquad
R_{p,1}=\binom{2p+6}{p-1}\binom{2p}{p-2}.
\tag{3}
$$

**Theorem.** For every $p\ge13$, or odd $q\ge31$, generic actual $\eta\in\Lambda^qW$ satisfies

$$
\boxed{
\mathcal K_{H_0,\eta}\cap
\bigl(\Lambda^kV_1+\Lambda^kV_2\bigr)=0
\quad\text{for every pair of $X$-Lagrangians }V_1,V_2.
}
\tag{4}
$$

A lower bound for the coefficient codimension of failure is

$$
\boxed{
\min\{B_{p,1}-n+1,\ R_{p,1}-F_{p,1}+1\}-2g.
}
\tag{5}
$$

The theorem concerns actual sums and the specialization $H_0$. This note does not assert exclusion of every border sum or promotion to generic full $H$.

## Source-space degeneration

Fix two Lagrangians with intersection dimension $n-a$. A symplectic change of basis puts them in the form

$$
V=\langle x_1,\ldots,x_n\rangle,
\qquad
V'=\langle y_1,\ldots,y_a,x_{a+1},\ldots,x_n\rangle.
\tag{6}
$$

For $t\ne0$, the symplectic transformation on each of the first $a$ coordinate pairs defined by

$$
x_i\longmapsto t^{-1}x_i,
\qquad
y_i\longmapsto x_i+t y_i
\tag{7}
$$

fixes $V$ and sends $V'$ to

$$
V_t=\langle x_1+t y_1,\ldots,x_a+t y_a,
x_{a+1},\ldots,x_n\rangle.
\tag{8}
$$

Let $D$ be the degree-zero derivation of $\Lambda W$ with $D(x_i)=y_i$ for $i\le a$ and zero on all other basis vectors. Then

$$
\Lambda^kV_t=\exp(tD)\Lambda^kV.
$$

Put $A=\Lambda^kV$. For every $u\in A$,

$$
\frac{\exp(tD)u-u}{t}\longrightarrow Du.
\tag{9}
$$

The kernel of $D:A\to\Lambda^{k-1}V\otimes\langle y_1,\ldots,y_a\rangle$ is exactly

$$
\ker D=\Lambda^k\langle x_{a+1},\ldots,x_n\rangle.
\tag{10}
$$

Indeed the coefficients of the distinct $y_i$ are the contractions of $u$ by $x_i^*$, and they all vanish precisely when $u$ uses none of $x_1,\ldots,x_a$.

The intersections $A\cap\Lambda^kV_t$ have this same dimension. Therefore

$$
\dim(A+\Lambda^kV_t)
=2\binom nk-\binom{n-a}k
=\dim(A+DA).
\tag{11}
$$

The limits in (9) and the dimension equality imply the exact Grassmannian limit

$$
\boxed{
\lim_{t\to0}(\Lambda^kV+\Lambda^kV_t)
=\Lambda^kV+D\Lambda^kV
\subset\mathscr F_1(V).
}
\tag{12}
$$

This is a constant-dimension limit of source subspaces. No source vector is discarded through cancellation of its two summands.

## Coefficient codimension transfer

For a fixed source subspace $S\subset\Lambda^kW$, let $\mathscr B_S$ be the projective coefficient locus admitting a nonzero $c\in S$ with

$$
\eta H_0^{-1}\eta c=0.
\tag{13}
$$

The relative bad locus over a Grassmannian of source subspaces is closed after projecting the projective source incidence. Its projection to that Grassmannian is proper because the coefficient space is also projective. Thus the bad coefficient fibre dimension is upper semicontinuous, by the proper degeneration principle proved in the ordinary carrier note.

For $t\ne0$, the source spaces in (12) are symplectic translates of the original source space $\Lambda^kV_1+\Lambda^kV_2$. Their bad coefficient fibres have equal dimensions. The limiting bad fibre can only be larger.

The limiting source space is contained in $\mathscr F_1(V)$. The fixed-carrier argument of the [filtration theorem](lagrangian-filtration-secondary-exclusion.md) gives

$$
\operatorname{codim}\mathscr B_{\mathscr F_1(V)}
\ge\min\{B_{p,1}-n+1,\ R_{p,1}-F_{p,1}+1\}.
\tag{14}
$$

Since shrinking the source space can only shrink its bad coefficient locus, (14) also bounds the bad coefficient codimension for every original Lagrangian pair.

The pair parameter space has dimension $2g$. Its finitely many intersection-dimension strata have source subspaces of constant dimension, so the preceding incidences form projective source bundles on each stratum. The union of their coefficient images has dimension at most the uniform fibre bound plus $2g$. Taking its closure does not increase dimension. This proves (5) and supplies a nonempty Zariski-open set of good coefficients whenever that bound is positive.

The closure here is the closure of the bad coefficient image. It is not a claim that the projective family of actual sum sources is closed.

## Uniform range

For $p\ge13$, the first term in (5) is positive. In fact $n\ge45$, and unimodality gives

$$
B_{p,1}\ge\binom{n-1}3>n-1+n(n+1),
\tag{15}
$$

because the difference in the second inequality is

$$
\frac{n(n^2-12n-1)}6>0.
$$

For the second term, the scalar binomial inequality in the filtration note gives

$$
R_{13,1}-(F_{13,1}+g-1)
=1\,633\,069\,426\,232\,526.
\tag{16}
$$

At that endpoint $g=1035$, so this also gives

$$
R_{13,1}>F_{13,1}+2g-1.
$$

The successive ratio of $R_{p,1}$ is greater than $49/4$. The two summands of $F_{p,1}$ have successive ratio less than $10$ for $p\ge5$, as proved in the filtration note, and the positive quadratic $2g-1$ also has successive ratio less than $10$. Hence

$$
\frac{F_{p+1,1}+2g_{p+1}-1}{F_{p,1}+2g_p-1}<10<\frac{49}4.
\tag{17}
$$

The strict inequality propagates to every $p\ge13$, proving (4). The endpoint concerns only a scalar binomial inequality, not an exterior instance or rank certificate.

## Scope

The theorem controls a genuinely different geometry from bounded ordinary support: the sum of two Lagrangian-supported forms may use all of $W$. The mechanism is still the actual common coefficient, through the first-thickening incidence bound; source-space degeneration transfers that bound to the pair family.

The projective closure of the actual-sum family may contain additional boundary sources. Those boundary sources are not analyzed here. Consequently the proper full-$H$ promotion used for the closed ordinary carrier families is not asserted for (4). No inference from small dual-Gram rank to two-Lagrangian decomposition is made, and the general secondary kernel remains open.
