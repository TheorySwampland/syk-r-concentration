# Low odd-action rank handoff

Date: 2026-10-06. Status: **unreviewed contributor derivation, saved only for the requested pause; not an accepted result.** Author: Lacia, `/root/generic_obstruction`. Contributors: `primary_pair_analytic` and `reduced_annihilator_growth`. Owner requested stopping before a full source or fresh review cycle. All descendants have stopped. No numerical rank trial, matrix construction, certificate replay, or author commit occurred. The Markdown style skill is applied.

This records deductions reached before the stop instruction. They require a later complete source and fresh review before promotion. The complete draft `multi-vector-restriction-and-cubic-twelve-repair.md` was read during the investigation; its restriction theorem was still undergoing a separate review. Its current observed hash is `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214`. This handoff neither reviews that source nor imports an eventual review verdict.

## Setup

Use the actual weighted principal algebra $A=\mathbf C[t]/(t^r)\otimes\Lambda X$, $|t|=2$, $\dim X=s$, with $D\in A^q$, $q\ge3$ odd, and lower cohomology gap $H_D^{<\ell}=0$. For a nonzero bottom class $a$, let $L=\operatorname{Ann}_X(a)$, $k=\dim L$, and $m=\ell-k$. The proposed restriction theorem identifies $a=\operatorname{vol}(L)b$ with $b\in H_{D_L}^m$ and gives injection of this quotient cohomology through the odd-action target degree. Thus the rank of the full allowed odd coefficient action on $a$ equals the rank of $A_L^{q-2}b$ in the actual quotient cohomology. The reduced class $b$ has zero vector annihilator.

## Maximal annihilator

The contributor derivation for $k=\ell$ is complete at sketch level. Put $d=s-\ell$ and

$$
e(d)=\sum_{j=0}^{r-1}\binom d{q-2-2j},\qquad
f(d)=\sum_{j=0}^{r-1}\binom d{q-2j},
$$

with out-of-range binomial coefficients zero. The reduced degree-zero class forces $D_L=0$ and is a nonzero scalar. Hence $[a]=[\operatorname{vol}L]$ and its actual odd evaluation rank is exactly $e(d)$. The target injection retains all incoming boundaries.

The parameter incidence $\{(D,L):D_L=0\}$ is a vector bundle over $\mathrm{Gr}(\ell,s)$, of dimension

$$
\dim A^q+\ell d-f(d).
$$

Its intersection with the good-old open is either empty or retains this dimension. The corresponding cohomology-class incidence has the same dimension because its inverse recovers $L$ as the vector annihilator. Thus the moving-old relative class dimension is $\ell d-f(d)$. A generic fixed-old fiber has dimension at most this number, or is empty if it is negative; this subtraction is not valid uniformly for every special fixed old tuple.

The proposed actual odd-coefficient incidence eliminates this stratum whenever

$$
e(d)+f(d)>\ell d.
\tag{1}
$$

The same classwise affine-fiber bound allows a fixed actual secondary term on any primary kernel: each odd-coefficient fiber is empty or has codimension $e(d)$. It does not settle other class strata.

For standard parameters $q=2h+3$, $r\le h+1$, $s=2K$, $\ell=K-h+r-2$, set $c=h-r+2\ge1$. Then $d=\ell+2c$ and

$$
e(d)\ge\binom d{\ell+1},\qquad
f(d)\ge\binom d{\ell-1}.
$$

For $c\ge2$, already $e(d)>\ell d$: when $\ell\ge2$, use $\binom d{\ell+1}\ge\binom d3>d(d-4)\ge\ell d$; the cases $\ell=0,1$ are direct. For $c=1$,

$$
e(d)+f(d)-\ell d\ge\frac{d(d-4)(d-5)}6.
$$

This is positive for integer $d\ge2$ except $d=4,5$. If $r\ge2$, an additional $\binom d3$ term in $e(d)$ makes those two cases strict as well. Thus (1) was derived for every standard $q\ge5$ block, and for cubic blocks except $s=6,8$, where this estimate is equality. Cubic twelve has relative class dimension $5\cdot7-\binom73=0$ and odd rank $7$.

## Residual degree one and two

The branch $m=1$ is impossible: its nonzero reduced class is represented by a linear vector, which annihilates itself. There is no incoming boundary in degree one, and the restriction injection transports this annihilator back, contradicting the definition of the maximal $L$.

For $m=2$, write $b=\omega+ct$, with $\omega\in\Lambda^2(X/L)$. Put $n=s-k$. Incoming boundaries at the odd-action target come from $A_L^0$, so the elementary actual bound is

$$
\epsilon(a)\ge\operatorname{rank}(\mu_b:A_L^{q-2}\to A_L^q)-1.
\tag{2}
$$

For $c\ne0$ and $r\ge2$, normalize $c=1$. Scaling exterior variables degenerates $b$ to $t$, and rank cannot increase at the limit. Therefore

$$
\epsilon(a)\ge\sum_{j=0}^{r-2}\binom n{q-2-2j}-1.
\tag{3}
$$

Under the standard parameters, let $\delta=q-2r+2\ge3$. Since $k=\ell-2$, one has $n=\delta+k+3\ge k+6$. Formula (3) implies $\epsilon\ge\binom n\delta-1\ge\binom n3-1$. For any fixed old tuple, all such classes are parametrized by $L\in\mathrm{Gr}(k,s)$ and the normalized quadratic $\omega$, so their projective class-stratum dimension is at most $kn+\binom n2$. The contributor obtained

$$
\binom n3-1-\left(kn+\binom n2\right)
\ge\frac{n((n-6)^2+5)}6-1>0.
$$

Thus a proposed generic odd-coefficient repair covers this entire $ct\ne0$ residual-degree-two branch, even for a fixed old tuple and a fixed actual secondary map on the primary kernel. This branch was not freshly reviewed.

For $c=0$, zero vector annihilator requires the two-form $\omega$ to have rank at least four. A preliminary lower bound in (2), using degeneration to a rank-four two-form, is

$$
\epsilon(a)\ge
\sum_{j=0}^{r-1}\left[
\binom{n-4}{q-2-2j}
+4\binom{n-4}{q-3-2j}
+\binom{n-4}{q-4-2j}
\right]-1.
$$

The cycle equation $D_L\omega=0$ additionally imposes a coefficient codimension equal to the actual raw rank of multiplication by $\omega$ on $A_L^q$. Combining that condition with the rank-stratified two-form parameter space was not completed. The pure-$\omega$ branch and all larger residual degrees remain open here.

## Resume boundary

Do not cite this handoff as an accepted theorem. First confirm the final restriction source and its review, then audit the incidence parametrizations, the affine secondary repair on locally closed strata, and the raw multiplication bounds. No all-stratum repair, universal induction, or new concentration dimension was established. No further investigation or review is running in this agent subtree.
