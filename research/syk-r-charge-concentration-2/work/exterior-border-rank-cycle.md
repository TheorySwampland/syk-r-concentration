# Exterior border rank of a generic cycle

Date: 2026-10-23. Author: Lacia.

Status: a uniform incidence bound for actual degree-$q$ cycles, awaiting independent review. It excludes low exterior border rank, including families whose common linear factors disappear under linear combination. It does not control every principal chain or prove RC.

The [unit entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical multiplication-rank computation is used.

## Statement

Let $q\ge5$ be odd and let $\dim R=m=3q-2$. The exterior border rank of a nonzero $h\in\Lambda^qR$ is the least $k$ such that $[h]$ belongs to the $k$th projective secant variety of the Plücker Grassmannian $\operatorname{Gr}(q,R)$. Equivalently, $h$ is a limit, up to scalar, of sums of at most $k$ decomposable $q$-forms. This rank is different from the rank of a multiplication map.

Put

$$
d=q(m-q)=q(2q-2),\qquad
L_q=\binom{2q-2}{q},\qquad
K_q=\left\lfloor\frac{L_q}{d+1}\right\rfloor.
$$

**Theorem.** A nonempty Zariski-open subset of the full coefficient space $\Lambda^qR$ satisfies

$$
\boxed{
0\ne h\in\operatorname{Ann}(\gamma)^q
\quad\Longrightarrow\quad
\operatorname{brank}_\wedge(h)>K_q.
}
\tag{1}
$$

The open can be intersected with the accepted balanced open. For any integer $k$ with $k(d+1)\le L_q$, the bad coefficient locus admitting a nonzero cycle of exterior border rank at most $k$ has codimension at least

$$
\boxed{L_q-k(d+1)+1.}
\tag{2}
$$

The assertion is simultaneous over every decomposable summand, support, and change of basis.

## Multiplication slice

For every nonzero $h\in\Lambda^qR$, multiplication by $h$ on the coefficient slot has rank at least

$$
\operatorname{rank}\left[h:\Lambda^qR\to\Lambda^{2q}R\right]
\ge L_q.
\tag{3}
$$

To prove this, choose a coordinate $q$-subset $I$ with $h_I\ne0$. Restrict the source to the monomials indexed by $q$-subsets $J$ of $I^c$, and restrict output rows to $I\cup J$. In the column indexed by $J'$, an entry in row $I\cup J$ can be nonzero only if $J'\subset I\cup J$. Since $J'$ avoids $I$, this forces $J'=J$. The resulting square submatrix is diagonal, with nonzero entries $\pm h_I$. Its size is $\binom{m-q}{q}=L_q$.

Thus the actual condition $\gamma h=0$, for fixed nonzero $h$, imposes at least $L_q$ independent linear conditions on $\gamma$.

## Secant incidence

Let $Z_k$ be the $k$th secant variety of the Plücker Grassmannian in $\mathbb P(\Lambda^qR)$. Since the Grassmannian has dimension $d$, the usual parameterization by $k$ points and their scalar coefficients gives

$$
\dim Z_k\le k(d+1)-1.
\tag{4}
$$

This upper bound remains valid if the secant variety is defective or fills the ambient space.

Consider the closed incidence

$$
\mathcal I_k=
\{(\gamma,[h])\in\Lambda^qR\times Z_k:\gamma h=0\}.
$$

By (3), every fiber over $[h]$ has dimension at most $\binom mq-L_q$. Hence

$$
\dim\mathcal I_k
\le\binom mq-L_q+k(d+1)-1.
\tag{5}
$$

Projection to the coefficient space is proper because $Z_k$ is projective. Its image is therefore closed, and (5) proves the codimension bound (2). Taking $k=K_q$ proves (1).

No assertion that the cycle is independent of $\gamma$ is needed: the incidence parameterizes their joint dependence. In particular, the forced cycle $\gamma$ itself is compatible with the theorem; a generic coefficient also has the indicated exterior border-rank lower bound.

## Nontrivial range and principal representative

The bound is nontrivial for every stated $q$. Binomial unimodality gives

$$
L_q\ge\binom{2q-2}{3}>q(2q-2)=d.
$$

After cancelling the positive factor $2q-2$, the strict inequality reduces to $q^2-5q+3>0$, which holds for $q\ge5$. Since the quantities are integers, $L_q\ge d+1$ and $K_q\ge1$.

Stirling's formula gives the scale

$$
K_q\sim\frac{4^q}{8\sqrt{\pi}\,q^{5/2}}
\qquad(q\to\infty).
$$

For a nonzero class in $H_\gamma^q$, every representative is a nonzero actual cycle. Adding a scalar multiple of the boundary $\gamma$ therefore cannot produce a representative of exterior border rank at most $K_q$ on the open (1).

Consequently a nonzero principal chain must have every nonzero source entry beyond this border-rank threshold. A proposed chain family spanned, entrywise, by at most $K_q$ decomposable forms is excluded even when a linear combination loses the common factors of its original generators.

The bound does not show that the full ambient chain kernel has such a small decomposable spanning family. The [explicit high-bidegree spaces](high-bidegree-chain-obstruction.md) and the [moving quotient exclusion](exact-staircase-threshold.md) remain more specific structural results. Arbitrary high-complexity ambient kernels and the principal-cokernel connecting map remain open.
