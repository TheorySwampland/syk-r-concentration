# Shifted odd row and secondary output factor exclusion

Date: 2026-10-25. Author: Lacia research team. Status: new uniform analytical deduction, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

This note proves a shifted odd-dimensional row statement, makes it uniform over every line quotient, and applies it to the [secondary map](secondary-kernel-incidence.md). The conclusion excludes every output with a linear factor from the extra secondary kernel for odd $q\ge15$. It does not prove that the extra kernel is zero.

## Statement

Let

$$
q=2s+3,\qquad \dim W=3q-3=6s+6,
$$

and fix a symplectic two-form $X\in\Lambda^2W$. Put $H=X^{s-1}\in\Lambda^{q-5}W$. Multiplication gives the middle isomorphism

$$
H:\Lambda^{q+1}W\xrightarrow{\sim}\Lambda^{2q-4}W.
\tag{1}
$$

**Theorem.** For odd $q\ge15$, there is a nonempty full coefficient open of $\eta\in\Lambda^qW$ such that, simultaneously for every nonzero $x\in W$ and every $c\in\Lambda^{q-4}W$,

$$
\boxed{
H^{-1}(\eta c)\in x\Lambda^qW
\quad\Longrightarrow\quad
c\in\mathbb C Hx.
}
\tag{2}
$$

The converse holds for all coefficients: $H^{-1}(\eta Hx)=\eta x$. Thus the preimage in (2) is exactly $\mathbb C Hx$. The same conclusion holds on a nonempty joint open of actual pairs

$$
(H,\eta)\in\Lambda^{q-5}W\times\Lambda^qW
\tag{3}
$$

with (1), after allowing $H$ to vary in its full exterior coefficient space.

In particular, for

$$
K_{\eta,H}=\eta H^{-1}\eta:
\Lambda^{q-4}W\longrightarrow\Lambda^{2q+1}W,
$$

every source $c\in\ker K_{\eta,H}\setminus HW$ has a nonzero output $d=H^{-1}(\eta c)$ with no linear factor. The proof of (2) does not require $K_{\eta,H}c=0$.

## Shifted odd quotient

First let $Q$ have dimension $3q-4=6s+5$, let $X\in\Lambda^2Q$ have maximal rank, and assume $q\ge7$, so $s\ge2$. Choose

$$
Q=S\oplus\mathbb Ce,\qquad
\dim S=M=3q-5=6s+4,\qquad m=M/2=3s+2,
$$

with $X$ symplectic on $S$. Write $P^k$ for its primitive degree-$k$ representation. The power $H=X^{s-1}$ gives an injection

$$
H:\Lambda^qQ\hookrightarrow\Lambda^{2q-5}Q.
\tag{4}
$$

On the summand without $e$, this is the Lefschetz isomorphism $\Lambda^qS\to\Lambda^{2q-5}S$. On the summand containing $e$, its cokernel is precisely

$$
\mathcal T=eX^{s-2}P^{q+1}.
\tag{5}
$$

Consequently (5) canonically models the quotient of the target in (4), using the Lefschetz decomposition.

For $\eta\in\Lambda^qQ$, the actual row map descends to

$$
\mathcal R_\eta:
\Lambda^{q-5}Q/\mathbb CH
\longrightarrow
\Lambda^{2q-5}Q/(H\Lambda^qQ),
\qquad [c]\longmapsto[\eta c].
\tag{6}
$$

We prove that (6) is injective for generic $\eta$. Retaining the actual coefficient subspace

$$
\eta=\eta_0+e\eta_1,\qquad
\eta_0\in P^q,\qquad \eta_1\in P^{q-1},
\tag{7}
$$

the source of (6) is the direct sum $\mathcal B_0\oplus e\mathcal B_1$, where

$$
\begin{aligned}
\mathcal B_0
&=\bigoplus_{j=1}^{s-1}X^{s-1-j}P^{2j},
\\
\mathcal B_1
&=\bigoplus_{j=1}^{s-1}X^{s-1-j}P^{2j-1}.
\end{aligned}
\tag{8}
$$

The omitted summand of $\Lambda^{q-5}S$ is exactly $\mathbb CH$. Projected to (5), multiplication is the tensor

$$
(\eta_1,\eta_0),(a,b)
\longmapsto
\pi_{\mathcal T}\bigl(e(\eta_1a-\eta_0b)\bigr).
\tag{9}
$$

Thus the two coefficient blocks couple separately to the two source blocks.

## Nonzero primitive coupling and slice rank

Choose a Darboux basis

$$
X=\sum_{i=1}^{m}x_i y_i.
$$

For $\varepsilon\in\{0,1\}$ and $1\le j\le s-1$, a highest-weight source vector is

$$
b_{j,\varepsilon}=X^{s-1-j}x_I,
\qquad |I|=2j-\varepsilon.
$$

Choose $J\subset I$ with $|J|=j-1$, and choose $T$ outside $I$ with

$$
|T|=q-j+\varepsilon.
$$

These choices are possible because the number of unused pair indices is $m-|I|-|T|=s-j-1\ge0$. The corresponding coefficient

$$
y_Jx_T\in P^{q-1+\varepsilon}
$$

is primitive. Its product with $b_{j,\varepsilon}$ has remaining primitive factor

$$
g_{J,T}=x_{I\setminus J}x_T\in P^{q+1}.
$$

The complement of the support of $g_{J,T}$ consists of exactly $s-2$ pair indices. The product has already completed the $j-1$ pairs in $J$, and its power $X^{s-1-j}$ fills all remaining pairs. Therefore

$$
(y_Jx_T)b_{j,\varepsilon}
\quad\text{is a nonzero scalar multiple of}\quad
X^{s-2}g_{J,T}.
\tag{10}
$$

All these products survive in (5). Distinct choices of $(J,T)$ give distinct all-$x$ primitive monomials $g_{J,T}$ and hence linearly independent outputs. The coefficient-to-target slice at this source vector thus has rank at least

$$
R_{j,\varepsilon}
=\binom{2j-\varepsilon}{j-1}
\binom{3s+2-2j+\varepsilon}{s-j-1}.
\tag{11}
$$

In particular, every summand in (8) couples nontrivially.

The primitive summands in (8) are pairwise inequivalent. Every nonzero source vector has a projective symplectic orbit degeneration to a highest-weight line of one of them: take its largest nonzero primitive degree, first arrange a nonzero highest-weight coefficient, then use a strictly dominant one-parameter subgroup with positive weights on the $x_i$. Its highest weight exceeds the highest weights of all the smaller primitive degrees. Slice rank is invariant along the orbit and cannot increase in the limit. Thus every nonzero source slice has rank at least the minimum of (11).

For $s\ge4$, the sequences in (11) decrease as $j$ increases. Indeed, put

$$
a=3s+2-2j+\varepsilon,\qquad b=s-j-1.
$$

For $j\le s-2$, their successive ratio is

$$
\frac{R_{j+1,\varepsilon}}{R_{j,\varepsilon}}
=
\frac{(2j+2-\varepsilon)(2j+1-\varepsilon)}
{j(j+2-\varepsilon)}
\frac{b(a-b)}{a(a-1)}.
\tag{12}
$$

The first factor is at most $4$, while $b<a/3$ and $a\ge s+6\ge10$. Therefore the ratio is strictly less than

$$
\frac{8a}{9(a-1)}<1.
$$

At $j=s-1$, the second binomial factor in (11) is $1$, and the $\varepsilon=1$ value is the smaller. We have proved the uniform nonzero-slice estimate

$$
\boxed{
\operatorname{rank}T_c\ge
R_s:=\binom{2s-3}{s-2}
\qquad(c\ne0,\ s\ge4),
}
\tag{13}
$$

where $T_c$ is the coefficient-to-target slice of (9).

## Gram estimate

Set

$$
\begin{aligned}
b_0&=\binom M{q-5}-1,&
b_1&=\binom M{q-6},&
b&=b_0+b_1,
\\
a_0&=\dim P^{q-1},&
a_1&=\dim P^q,&
t&=\dim P^{q+1}.
\end{aligned}
\tag{14}
$$

Choose compact-symplectic invariant Hermitian metrics. By the nonzero coupling above, rescale each irreducible source summand so that the source Gram operator of (9) is the identity. Schur's lemma and traces then give coefficient Gram scalars $b_0/a_0$, $b_1/a_1$, and target Gram scalar $b/t$.

The [rank-stratum tensor argument](quartic-divisible-cycle-exclusion.md#rank-stratum-bound) consequently gives

$$
\dim Z_r\le\lambda r,\qquad
\lambda=\max\{b_0/a_0,b_1/a_1\}+b/t
\tag{15}
$$

for every smooth affine source stratum $Z_r$ on which the slices of (9) have rank $r$. Concretely, differentiate local coefficient-kernel sections along the source stratum and project the tensor to the tangent, coefficient-kernel, and target-cokernel slots. Their product vanishes; the three commuting projection estimates give

$$
\dim Z_r+(b-\mu r)+(b-\nu r)\le2b,
\qquad
\mu=\max\{b_0/a_0,b_1/a_1\},\quad \nu=b/t.
$$

No unrestricted matrix model is used in this estimate.

The necessary ratios have elementary uniform bounds:

$$
\begin{aligned}
\frac{b_0}{a_0}
&<
\frac{(q-2)(q-3)(q-4)}
{2q(2q-1)(3q-4)}
<\frac1{12},
\\
\frac{b_1}{a_1}
&=
\frac{(q-2)(q-4)(q-5)}
{4(2q-1)(2q+1)(3q-4)}
<\frac1{48},
\\
\frac bt
&<
\frac{(q+1)(q-2)(q-3)(q-4)}
{4(2q-3)(2q-1)(2q+1)(q-5)}
<\frac18.
\end{aligned}
\tag{16}
$$

For the last bound, $(q+1)/(q-5)\le4$ for $q\ge7$, and each of the other three numerator-to-denominator factors is less than $1/2$. The first two follow by the same factorwise bounds. Therefore

$$
\boxed{\lambda<\frac5{24}.}
\tag{17}
$$

For every $q\ge7$, nonzero slices have positive rank. A projective rank-$r$ source stratum has dimension at most $\lambda r-1$, whereas its vanishing imposes at least $r$ independent conditions on the full coefficient space $\Lambda^qQ$. The latter assertion remains true although (9) used only (7): extending the coefficient slot cannot decrease slice rank. Hence the bad coefficient locus is proper, proving generic injection of (6).

More quantitatively, for $s\ge4$ its codimension is strictly greater than

$$
\frac{19}{24}R_s+1.
\tag{18}
$$

Indeed, stratify sources using the rank of the restricted tensor (9); (15) bounds their dimensions, while the full actual row imposes at least the same number of coefficient conditions.

## Uniformity over every line

Return to $W$ of dimension $6s+6$ with fixed symplectic $X$. For every line $L=\mathbb Cx$, the image $\bar X$ on $Q=W/L$ has maximal rank and satisfies the preceding argument. Restriction $\Lambda^qW\to\Lambda^qQ$ is surjective. The parameter space of lines has dimension $6s+5$, so (18) excludes every bad line simultaneously once

$$
\frac{19}{24}R_s>6s+5.
\tag{19}
$$

For $s\ge6$, binomial unimodality gives

$$
R_s=\binom{2s-3}{s-2}\ge\binom{2s-3}{3}.
$$

With $u=s-6\ge0$, the numerator of the sufficient polynomial inequality is

$$
\begin{aligned}
&19(2s-3)(2s-4)(2s-5)-144(6s+5)
\\
&\qquad=152u^3+1824u^2+6394u+3672>0.
\end{aligned}
\tag{20}
$$

Thus (19) holds for every $q=2s+3\ge15$.

For completeness, the linewise row maps form maps of vector bundles on $\mathbb P(W)$: the source is $\Lambda^{q-5}Q/\mathbb C\bar H$, and the target is the cokernel of the everywhere-injective map (4). Their projective kernel incidence is proper over the coefficient space. Hence the locus with at least one bad line is closed. The dimension estimate above proves that its complement is a nonempty Zariski open. On this open,

$$
\boxed{
\bar\eta c'\in\bar H\Lambda^q(W/L),\quad
c'\in\Lambda^{q-5}(W/L)
\quad\Longrightarrow\quad
c'\in\mathbb C\bar H
\quad\text{for every }L.
}
\tag{21}
$$

## Lower gap and the factor conclusion

We also need the accepted simultaneous lower gap

$$
\bar\eta:\Lambda^{q-4}(W/L)\hookrightarrow
\Lambda^{2q-4}(W/L)
\qquad\text{for every line }L.
\tag{22}
$$

This follows directly from the [odd-base quotient staircase](exact-staircase-threshold.md#odd-base-threshold), without another rank estimate. Take an auxiliary space $R^+$ of dimension $3q-2$ and apply its theorem with source degree $q-4$. For $q\ge9$, a nonempty coefficient open is injective in that degree on every quotient by a five-plane, hence on every quotient retaining more dimensions by the note's larger-quotient argument. Fix a line $T\subset R^+$ and identify $W=R^+/T$. Every line quotient of $W$ is a two-plane quotient of $R^+$ and therefore has the required injection. Projection to $\Lambda^qW$ is surjective; equivalently, the proper bad-line incidence on $W$ has a coefficient outside its image. Thus (22) holds on a nonempty open. Intersect it with (21).

Suppose now that

$$
\eta c=Hd,\qquad
c\in\Lambda^{q-4}W,\qquad
d\in x\Lambda^qW.
\tag{23}
$$

Reduction modulo $x$ and (22) force $\bar c=0$. Write $c=xc'$ and $d=xd'$, with $c',d'$ regarded as forms on $Q=W/\mathbb Cx$. Since $q$ is odd and $\deg H$ is even, cancelling the displayed factor $x$ gives

$$
-\bar\eta c'=\bar H d'.
\tag{24}
$$

By (21), $c'=\alpha\bar H$ for a scalar $\alpha$. Thus

$$
c=\alpha Hx,\qquad d=\alpha\eta x.
\tag{25}
$$

The second equality uses the actual middle inverse (1); it does not cancel an arbitrary exterior factor. Equivalently $d'=-\alpha\bar\eta$, consistently with (24). This proves (2).

## Full variation of the even form

The power construction also supplies a witness for a nonempty open in the full space of $H$'s. Let $\mathscr U$ consist of those $H\in\Lambda^{q-5}W$ for which (1) holds and, for every line $L$,

$$
\bar H:\Lambda^q(W/L)\hookrightarrow
\Lambda^{2q-5}(W/L)
\tag{26}
$$

is injective. This is an open condition: the first part is a determinant, and the second is the complement of a projective rank incidence over $\mathbb P(W)$. It is nonempty because $H=X^{s-1}$ satisfies both parts.

Over $\mathscr U\times\mathbb P(W)$, the line $\mathbb C\bar H$ is nowhere zero, and the sources and targets in (6) form vector bundles. Failure of (6) for some line is the image of its projective source-kernel incidence. This image is closed relative to $\mathscr U\times\Lambda^qW$. Its complement is nonempty by the power witness (21). Intersecting with (22) gives the claimed nonempty joint open (3), and the proof of (25) applies unchanged there.

This promotion uses only openness and the established witness; it does not assert the primitive Gram estimate for a general $H$.

## Secondary consequence

On the joint open above, every nonzero class in

$$
\ker K_{\eta,H}/HW
$$

has an output representative $d=H^{-1}\eta c$ with no linear factor. In fact, every representative of this class has that property: changing $c$ by $Hv$ changes $d$ by $\eta v$, and a representative with a line factor would force the changed source into $HW$ by (2).

Intersect further with the generic constant-rank open for the full actual $(H,\eta)$ family. The differentiated identities in [the secondary-kernel note](secondary-kernel-incidence.md#generic-radical-product-identity) then say that every surviving extra source-output pair satisfies

$$
Hd=\eta c,\qquad
\eta d=0,\qquad
cd=0,\qquad
d^2=0,
$$

and now $d$ has no linear factor even after adding any boundary $\eta v$. These conditions still allow an unresolved factorless locus; square-zero does not itself imply a linear factor. No generic minimal-secondary-kernel statement or RC vanishing is claimed.
