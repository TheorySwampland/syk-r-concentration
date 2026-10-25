# Product-carrier exclusion in the zero-derivative branch

Date: 2026-10-25. Author: Lacia. Status: direct incidence deduction from the accepted generic seed estimates, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note excludes specified nonlinear-factor constructions on the generic zero-derivative locus. It does not classify the remaining forms or their cohomology classes.

## Carrier family

Let $q\ge3$ be odd, $N=3q+1$, $p=q+1$, and $M=\binom Nq$. Fix integers $d\ge2$ and $m\ge1$, and assume $p\ge2d$. Let $Y_{m,d}\subseteq E_p$ be the closed cone of forms of border product strength at most $m$ using only factors of degree at least $d$:

\[
Y_{m,d}
=\overline{\left\{
\sum_{i=1}^{m}u_iv_i:
u_i\in E_{b_i},\quad v_i\in E_{p-b_i},
\quad d\le b_i\le p-d
\right\}}.
\tag{1}
\]

The union in (1) is over every allowed degree split, and the closure includes limiting forms. No individual factor, support, or coordinate basis is fixed. Restricting the union to odd degrees gives a subfamily, so the conclusions also apply to odd-product constructions.

Put

\[
D_{q,d}=\binom N{p/2}+\binom N{p-d}-1.
\]

Then

\[
\dim Y_{m,d}\le mD_{q,d},
\qquad
\dim\mathbb P(Y_{m,d})\le mD_{q,d}-1.
\tag{2}
\]

For one fixed split, reciprocal nonzero rescaling of the two factors preserves their product, so its cone has dimension at most $\binom N{b_i}+\binom N{p-b_i}-1$. One degree is at most $p/2$, and the other at most $p-d<N/2$. Binomial monotonicity bounds this by $D_{q,d}$. The finite union of splits and then the sum of $m$ factors give (2), also after closure.

## Rank-conditioned exclusion

For any real threshold $T>0$, consider the projective incidence

\[
\mathcal J_T
=\{(\beta,[a]):[a]\in\mathbb P(Y_{m,d}),\quad
\beta a=0,\ r_q(a)\ge T\}.
\tag{3}
\]

For a fixed $[a]$, its coefficient fiber has dimension $M-r_q(a)$. Hence

\[
\dim\mathcal J_T
\le M+mD_{q,d}-1-T.
\tag{4}
\]

In particular,

\[
\boxed{\qquad
mD_{q,d}\le T
\quad\Longrightarrow\quad
\text{a full coefficient open contains no nonzero }a\in Y_{m,d}
\text{ with }\beta a=0\text{ and }r_q(a)\ge T.
\qquad}
\tag{5}
\]

The rank-restricted incidence is constructible; its image has proper closure by (4). Thus (5) is an exclusion on an actual nonempty Zariski open, not merely a count for one chosen coefficient.

## Zero-derivative consequence

The [cross-annihilation and shadow bound](seed-radical-cross-annihilation-bound-20261025.md) and [generic incidence theorem](seed-radical-incidence-tangent-20261025.md) give

\[
r_q(a)+\operatorname{rank}G_a\ge T_q,
\qquad
T_q=\frac{(2q+1)M-(q+1)B_q}{3q+2},
\tag{6}
\]

where $B_q=\binom{x_q}{2q}$ and $\binom{x_q}{q+1}=M-1$. Consequently, on the generic zero-derivative locus, $r_q(a)\ge T_q$. Equations (5)–(6) imply

\[
\boxed{\qquad
mD_{q,d}\le T_q
\quad\Longrightarrow\quad
\text{the generic zero-derivative locus cannot be carried by }Y_{m,d}.
\qquad}
\tag{7}
\]

The precise statement is the rank-conditioned exclusion (5). Equation (7) applies where the generic incidence rank estimate is valid; it is not asserted for every exceptional raw representative.

For fixed $m,d$, the criterion is uniform for all sufficiently large odd $q$ whenever

\[
\boxed{\qquad
\frac{m}{2^{d-1}}<\frac{2-\tau}{3},
\qquad
\tau=2^{-\log2/\log(3/2)}.
\qquad}
\tag{8}
\]

Indeed,

\[
\frac{\binom N{p-d}}M
=\prod_{j=0}^{d-2}\frac{q-j}{2q+2+j}
\longrightarrow2^{-(d-1)},
\]

while

\[
\frac{\binom N{p/2}}M
\le2^{-(q-1)/2}\longrightarrow0.
\]

The second estimate follows by multiplying the successive ratios $\binom Nj/\binom N{j+1}=(j+1)/(N-j)<1/2$ from $j=p/2$ to $q-1$. Therefore $D_{q,d}/M\to2^{-(d-1)}$. The cited shadow theorem gives $T_q/M\to(2-\tau)/3$, proving (8).

Since $\log2/\log(3/2)>1$, one has $\tau<1/2$ and hence $(2-\tau)/3>1/2$. Two consequences follow for all sufficiently large odd $q$:

* A generic zero-derivative raw radical cannot be a single exterior product whose two factor degrees are both at least two, including limits of such products.
* It cannot be a border sum of two products whose factor degrees are all at least three. This includes the full union of two odd-product constructions with degrees at least three, including the unbalanced split $3+(q-2)$ and all its limiting degenerations.

The exact finite-$q$ criterion remains (7); no individual parameter values are evaluated here. These conclusions use a rank threshold exceeding $M/2$. The earlier [balanced-product exclusion](generic-cycle-rigidity.md) used a universal slice lower bound and did not eliminate these unbalanced nonlinear-factor families.

## Scope

The definition of $Y_{m,d}$ excludes linear factors. It does not assume that a remaining radical has such a factor, and no theorem converting $K_a^3=0$ into bounded product strength is available here.

Product strength and the rank $r_q(a)$ concern an actual representative. Replacing $a$ by $a+\beta v$ can change both. Thus the note does not exclude a cohomology class merely because it has one exceptional low-rank product representative. Nor does it infer common-radical vanishing from exclusion of a small family of generic raw vectors. The remaining task is to constrain the actual cube-zero annihilator geometry strongly enough to force a structural form, rather than to postulate a low-strength classification.
