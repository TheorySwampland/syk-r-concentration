# Complete Grassmannian rank and the actual Wronskian band

Date: 2026-10-27. Author: Lacia research team.

Status: a quadratic generic actual multiplier-rank bound and an actual exclusion inside the Wronskian counterfamily, awaiting independent review. Hyperplane primitive alignment and a complete Grassmannian in the complement give

$$
\boxed{\rho(b)\ge q(q-3)+1\qquad(0\ne b\in H_\gamma^{q+1})}
$$

on one generic balanced coefficient open. The Wronskian reduced-span counterfamily is not automatically actual: its first interval forces at least five literal common factors and is excluded by the sharp generic linear-annihilator bound. Neither result bounds all surviving rank-stratum dimensions or proves the projected $9\rho$ inequality.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## A complete variety avoiding the annihilator

Let $V$ have dimension $n$, let $0\ne c\in\Lambda^pV$, and assume $1\le t\le n-p$. Choose a nonzero coordinate coefficient of $c$ on a $p$-dimensional coordinate subspace $T$ and let $V=T\oplus W$, where $\dim W=n-p$. Then

$$
c=c_T+\text{terms of $T$-degree less than $p$},
\qquad 0\ne c_T\in\Lambda^pT.
$$

For every nonzero $F\in\Lambda^tW$, the $T$-degree-$p$ component of $Fc$ is $Fc_T\ne0$. In particular the complete subvariety

$$
\operatorname{Gr}(t,W)\subset\operatorname{Gr}(t,V),
\qquad
\dim\operatorname{Gr}(t,W)=t(n-p-t),
\tag{1}
$$

is disjoint from the decomposable annihilator locus of $c$.

**Proposition.** If $J\subset\Lambda^tV$ has codimension $r$ and every decomposable member of $J$ annihilates $c$, then

$$
\boxed{r\ge t(n-p-t)+1.}
\tag{2}
$$

Indeed, the $r$ defining linear equations of $J$ have no common zero on (1). A complete projective variety of dimension $d$ cannot have empty intersection with $d$ or fewer hyperplanes. Apply this with $d=t(n-p-t)$.

This is also an arithmetic-rank obstruction. The complement of the annihilator locus contains the complete variety (1), so it cannot be covered by $r\le d$ affine opens of the form where one of the defining linear sections is nonzero. The direct hyperplane-intersection argument above proves the required bound without a reducedness or transversality assumption on the annihilator scheme.

## Quadratic actual multiplier bound

Let $q\ge5$ be odd, $n=3q-2$, $t=q-3$, and $H_\gamma=\operatorname{Ann}(\gamma)/(\gamma)$. Work on the nonempty generic balanced coefficient open used by [hyperplane-incidence primitive alignment](20261027-hyperplane-incidence-primitive-alignment.md). Fix $0\ne b\in H_\gamma^{q+1}$ and put

$$
J=\ker(\Lambda^tR\xrightarrow{b}H_\gamma^{2q-2}),
\qquad r=\rho(b).
$$

Suppose $r\le q(q-3)=qt$. In particular $r\le2qt$, so the alignment theorem supplies a nonzero actual cycle representative $b^\circ$ annihilated literally by every decomposable member of $J$. Apply (2) with $p=q+1$. Since

$$
n-p-t=(3q-2)-(q+1)-(q-3)=q,
$$

it gives $r\ge tq+1$, a contradiction. Hence

$$
\boxed{\rho(b)\ge q(q-3)+1.}
\tag{3}
$$

The coefficient open is independent of $b$, and (3) includes fixed-column classes and classes with linear annihilators. This is a generic-coefficient statement: the additional decomposable-cycle exclusion used in the primitive alignment is retained. It is not asserted for every balanced coefficient.

The proof does not require a polynomial bound for the reduced Plücker-span defect. In fact the companion [Wronskian family](20261027-wronskian-reduced-span-counterfamily.md) shows that such a bound is false for arbitrary linear sections, even with excess exactly one.

## Wronskian convention and literal support

Retain $t=q-3$, $n=3q-2$, and choose the ordered basis $e_0,\ldots,e_{n-1}$. For a $t$-subset $I$, use the normalized Plücker weight

$$
w(I)=\sum_{i\in I}i-\frac{t(t-1)}2.
\tag{4}
$$

For an integer threshold $s$, let

$$
J_{\ge s}=\operatorname{span}\{e_I:|I|=t,\ w(I)\ge s\}.
\tag{5}
$$

The Wronskian section obtained by setting its coefficients of weights below $s$ to zero has reduced decomposable span (5). Adding any further linear equations which already vanish on that reduced section leaves (5) unchanged. These include the excess-one examples in the companion note.

Suppose an actual multiplier kernel contains (5). The [coordinate primitive alignment theorem](20261027-coordinate-primitive-and-schubert-union.md#arbitrary-coordinate-subspace) supplies one boundary normalization $b_0$ that is annihilated literally by (5). This statement requires no bound on the full multiplier rank. Each nonzero coordinate coefficient of $b_0$ is supported on a $(q+1)$-set $K$ satisfying

$$
\boxed{\max\{w(I):I\subseteq K^c,\ |I|=t\}<s.}
\tag{6}
$$

Conversely, any form supported on the sets in (6) is annihilated by (5). This follows because multiplication by a coordinate monomial kills precisely the monomials meeting its support, and the remaining output supports are distinct.

Put $m=|K^c|=2q-3$. Among all $m$-subsets $W$ of $\{0,\ldots,n-1\}$, the minimum of the largest normalized $t$-weight is

$$
\boxed{t(m-t)=qt.}
\tag{7}
$$

It is attained by $W_0=\{0,\ldots,m-1\}$. Its $t$ largest elements are $q,\ldots,2q-4$, whose sum minus $t(t-1)/2$ equals $qt$. Every other $m$-subset has coordinatewise larger ordered elements, so no smaller value is possible. In particular (6) has no solution if $s\le qt$.

## Exact forced factor

Write

$$
s=qt+d,\qquad 1\le d\le q+1.
$$

If an index $j\ge m$ belongs to $W=K^c$, the smallest possible largest $t$-weight is attained by $\{0,\ldots,m-2,j\}$ and equals

$$
qt+j-(m-1).
\tag{8}
$$

Consequently (6) forces every index

$$
j\ge m-1+d=2q-4+d
$$

to belong to $K$. These forced indices are exact: for $j<m$, $W_0$ is an allowed complement containing $j$; for $m\le j<m-1+d$, the complement in (8) is allowed and contains $j$.

Thus every representative normalized to annihilate (5) has the common factor

$$
\boxed{
\operatorname{vol}\langle e_{2q-4+d},\ldots,e_{3q-3}\rangle,
\qquad \dim\langle e_{2q-4+d},\ldots,e_{3q-3}\rangle=q+2-d.
}
\tag{9}
$$

At $d=1$, only the highest $(q+1)$-set is admissible, so $b_0$ is decomposable. The factor in (9) lies in the actual cohomological linear annihilator, independently of the boundary normalization.

On the further generic balanced open where every nonzero actual column has linear-annihilator dimension at most four, the following entire band is therefore excluded for odd $q\ge7$:

$$
\boxed{
J_{\ge s}\not\subseteq J_b
\qquad\text{for }s\le qt+q-3=(q+1)(q-3).
}
\tag{10}
$$

For $s\le qt$ this follows already from (6)--(7); for the remaining interval, (9) gives at least five common factors. The conclusion applies after any number of hidden linear equations have been added to the Wronskian construction, because its reduced span (5) remains contained in the resulting kernel candidate.

The first threshold not excluded by this factor argument is

$$
\boxed{s=(q+1)t+1,}
\tag{11}
$$

where (9) forces exactly four common factors on the ambient monomial cycle space. Adding one hidden equation gives the excess-one geometric family with total codimension $r=(q+1)t+2$ and exponentially large reduced-span defect. This lies within the canonical-alignment range $r\le2qt$ for odd $q\ge7$. It is compatible with the known span-defect requirement and the four-factor cap, but no actual coefficient or column realizing it is established.

The ordinary Wronskian section before hidden equations is proper and is separately excluded as an actual low-rank kernel by the existing scheme-theoretic proper-section primitive theorem. The augmented excess section is the relevant geometric counterfamily after that distinction. Its actual realization still has to satisfy the common coefficient, the full primitive map, and the projected conormal equations.
