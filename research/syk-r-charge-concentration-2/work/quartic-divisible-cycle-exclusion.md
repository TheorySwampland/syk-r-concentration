# Quartic divisible-cycle exclusion on the balanced odd base

Date: 2026-10-23. Author: Lacia research team. Status: a uniform theoretical deduction using the actual primitive multiplication tensor, awaiting independent review. The unit entry was reread in full, and the Markdown style skill was applied. No finite exterior instance, numerical rank, or parameter enumeration was used.

This note proves a quartic counterpart of the [quadratically divisible-cycle theorem](quadratic-divisible-cycle-exclusion.md), now on the odd base of the [five-variable extension](five-variable-cubic-extension.md). It excludes the polynomial Pfaffian-image cycle tuples on a nonempty joint coefficient open. It does not establish exactness of an exterior Pfaffian complex, cancel a common multiplier factor, or prove the five-column row assertion.

## Statement

Let $q=2s+3\ge5$ be odd, let $\dim R=3q-2$, and fix a two-form $L\in\Lambda^2R$ of maximal rank $3q-3$.

**Theorem.** There is a nonempty Zariski open of actual coefficients $\gamma\in\Lambda^qR$ on which

$$
\boxed{\qquad
\gamma L^2:\Lambda^{q-4}R\longrightarrow\Lambda^{2q}R
\quad\text{is injective}.
\qquad}
\tag{1}
$$

The open can be intersected with the established balanced open on which $\gamma$ is injective through degree $q-1$. Since $L^2$ itself is injective in degree $q-4$, equation (1) is equivalent to the literal cycle exclusion

$$
\boxed{\operatorname{Ann}(\gamma)^q\cap L^2\Lambda^{q-4}R=0.}
\tag{2}
$$

This excludes actual representatives, before quotienting by the scalar boundary line $\mathbb C\gamma$.

## Primitive tensor

Choose a splitting

$$
R=S\oplus\mathbb Ce,
\qquad
\dim S=m=3q-3=6s+6,
$$

with $L$ symplectic on $S$. Its symplectic rank is $3s+3$. Write $\mathcal P^d$ for the primitive degree-$d$ representation on $S$, so

$$
\dim\mathcal P^d=\binom md-\binom m{d-2}
\qquad(d\le3s+3).
$$

Use the actual coefficient subspace

$$
\gamma=L\eta+e\theta,
\qquad
\eta\in\mathcal P^{q-2},
\quad
\theta\in\mathcal P^{q-1}.
\tag{3}
$$

The source splits as

$$
\begin{aligned}
\mathcal B_0&=\Lambda^{q-4}S
=\bigoplus_{j=1}^{s}L^{s-j}\mathcal P^{2j-1},\\
\mathcal B_1&=\Lambda^{q-5}S
=\bigoplus_{j=1}^{s}L^{s-j}\mathcal P^{2j-2},\\
\Lambda^{q-4}R&=\mathcal B_0\oplus e\mathcal B_1.
\end{aligned}
\tag{4}
$$

Project the degree-$2q$ output onto the actual Lefschetz summand

$$
\mathcal T=eL^{s+2}\mathcal P^{q-2}
\subset\Lambda^{2q}R.
\tag{5}
$$

For $a\in\mathcal B_0$ and $b\in\mathcal B_1$, the projected multiplication tensor is

$$
(\theta,\eta),(a,b)
\longmapsto
\pi_{\mathcal T}\bigl(e(L^2\theta a-L^3\eta b)\bigr).
\tag{6}
$$

The component without $e$ has simply been discarded. Thus the coefficient block $\mathcal P^{q-1}$ couples only to $\mathcal B_0$, and the coefficient block $\mathcal P^{q-2}$ couples only to $\mathcal B_1$. If (6) is injective in its source slot for one coefficient, then the full actual map in (1) is injective for that coefficient.

## Every source block couples

Choose a Darboux basis with

$$
L=\sum_{i=1}^{3s+3}x_i y_i.
$$

Index the two source blocks by $\varepsilon\in\{0,1\}$. A highest-weight vector in their $j$th primitive summand is

$$
b_{j,\varepsilon}=L^{s-j}x_I,
\qquad |I|=2j-1-\varepsilon,
\qquad1\le j\le s.
$$

Choose $J\subset I$ with $|J|=j-\varepsilon$, and choose a disjoint set of pair indices $T$ outside $I$ with

$$
|T|=q-1-j=2s+2-j.
$$

These choices are possible throughout the indicated range. The coefficient

$$
y_Jx_T\in\mathcal P^{q-1-\varepsilon}
$$

is primitive: its $x$ and $y$ indices are disjoint. Its relevant product in (6) is

$$
(y_Jx_T)L^{2+\varepsilon}b_{j,\varepsilon}.
\tag{7}
$$

The remaining primitive factor is

$$
g=x_{I\setminus J}x_T\in\mathcal P^{q-2}.
$$

It has degree $(j-1)+(2s+2-j)=2s+1=q-2$. Its symplectic complement has exactly $s+2$ pair indices. The product (7) already contains the $j-\varepsilon$ completed pairs indexed by $J$, and its remaining power $L^{s-j+2+\varepsilon}$ fills precisely the other pairs. Consequently (7) is a nonzero scalar multiple of

$$
L^{s+2}g,
\tag{8}
$$

which survives in the target (5). This proves nonzero coupling for every primitive summand in both source blocks, including the scalar summand of $\mathcal B_1$.

The summands in (4), across both blocks, are pairwise inequivalent irreducible symplectic representations. Every nonzero source vector has a projective symplectic orbit degeneration to one of the displayed highest-weight lines: take its largest nonzero primitive degree, move that component to give a nonzero highest-weight coefficient, and use a strictly dominant one-parameter subgroup with positive weights on all $x_i$. That highest weight dominates every weight of the smaller primitive degrees. Rank cannot increase in the limit. Hence every nonzero source vector induces a positive-rank coefficient-to-target map in (6).

## Rank-stratum bound

Put

$$
\begin{aligned}
b_0&=\binom m{q-4},&
b_1&=\binom m{q-5},& b&=b_0+b_1,\\
a_0&=\binom m{q-1}-\binom m{q-3},&
a_1=c&=\binom m{q-2}-\binom m{q-4}.
\end{aligned}
\tag{9}
$$

Choose invariant Hermitian metrics for a compact symplectic subgroup. Because every source summand couples nontrivially, its metric can be rescaled so that the source Gram operator of (6) is the identity on all of $\mathcal B_0\oplus\mathcal B_1$. Schur's lemma then makes the coefficient Gram operators scalar on their two irreducible blocks. Their scalars are $b_0/a_0$ and $b_1/a_1$, because the coefficient blocks couple to the separate source blocks. The target Gram scalar is $b/c$. These values follow by taking traces; the squared tensor norm is $b$.

For a smooth affine rank-$r$ source stratum $Y$, differentiate a local right-kernel section of the coefficient-to-target map. The tensor then vanishes on the product of the tangent space to $Y$, the right kernel, and the left kernel. The three orthogonal slot projections commute, and their sum on this tensor has quadratic form at most twice its squared norm. The tangent-slot contribution is $\dim Y$. The coefficient-kernel contribution is at least

$$
b-r\max\{b_0/a_0,b_1/a_1\},
$$

and the target-kernel contribution is $b-rb/c$. Therefore

$$
\boxed{\qquad
\dim Y\le\vartheta r,
\qquad
\vartheta=\max\{b_0/a_0,b_1/a_1\}+b/c.
\qquad}
\tag{10}
$$

All ratios are controlled uniformly. Adjacent-binomial identities give

$$
\begin{aligned}
\frac{b_0}{a_0}
&=\frac{(q-1)(q-2)(q-3)}{(2q+1)(3q-2)(q+1)}
<\frac16,\\
\frac{b_1}{a_1}
&=\frac{(q-2)(q-3)(q-4)}{2(q+1)(3q-2)(q+3)}
<\frac16,\\
\frac bc
&=\frac{(q-2)(q-3)}{2(q+1)(q+3)}
<\frac12.
\end{aligned}
\tag{11}
$$

For example, the first strict bound follows by bounding the three factors $(q-1)/(q+1)$, $(q-2)/(3q-2)$, and $(q-3)/(2q+1)$ by $1$, $1/3$, and $1/2$. The other bounds follow in the same way from the displayed positive factors. In fact $b_0/a_0>b_1/a_1$, because their ratio is

$$
\frac{2(q-1)(q+3)}{(2q+1)(q-4)}>1,
$$

whose numerator exceeds its denominator by $11q-2$. Thus

$$
\vartheta
=\frac{(q-1)(q-2)(q-3)}{(2q+1)(3q-2)(q+1)}
+\frac{(q-2)(q-3)}{2(q+1)(q+3)}
<\frac23<1.
\tag{12}
$$

Every nonzero source slice has rank $r\ge1$ by the preceding section. Its projective rank stratum has dimension at most $\vartheta r-1$, whereas its vanishing imposes $r$ independent linear conditions on the coefficient space in (3). The bad-pair incidence therefore has dimension strictly smaller than that coefficient space. Projection over the projective source is closed. A coefficient in (3) with injective projected map (6) consequently exists.

This gives a nonzero rank minor for the full actual map (1). Its nonvanishing defines a nonempty open in the full coefficient space $\Lambda^qR$, not merely in the special subspace (3). Intersecting it with the established balanced open remains nonempty, because that full coefficient space is irreducible.

Finally, exterior Lefschetz makes $L^2:\Lambda^{q-4}R\to\Lambda^qR$ injective: both the summand on $S$ and the summand containing $e$ are strictly below their middle Lefschetz positions. This proves the equivalence with (2).

## Pfaffian-image consequence

Let $Q=(Q_{ij})$ be an actual alternating $5\times5$ matrix of two-forms on $R$. Write $p_i(Q)\in\Lambda^4R$ for its signed submaximal Pfaffians, so that

$$
Q\,p(Q)=0
\tag{13}
$$

holds in the exterior algebra: its even-degree subalgebra is commutative, so the usual Pfaffian identity applies literally.

There is a nonempty joint open of balanced $\gamma$ and actual $Q$ on which

$$
\boxed{\qquad
\gamma p_i(Q)u=0\quad(1\le i\le5),
\qquad u\in\Lambda^{q-4}R
\quad\Longrightarrow\quad u=0.
\qquad}
\tag{14}
$$

To witness this open, choose the four-by-four block on indices $1,2,3,4$ with $Q_{12}=Q_{34}=L$ and its other entries zero. Then $p_5(Q)=L^2$, up to the fixed sign. Choose $\gamma$ in the balanced intersection of (1). The single equation $\gamma p_5(Q)u=0$ forces $u=0$. The corresponding rank minor is a polynomial in the actual coefficients of $\gamma$ and $Q$, giving the claimed nonempty joint open.

The tuple $h_i=p_i(Q)u$ is always a literal $Q$-kernel tuple by (13). It is also pairwise zero-product, because $u$ has the odd degree $q-4$ and hence $u^2=0$. Equation (14) proves that none of these nonzero tuples can consist of actual $\gamma$-cycles on the indicated open.

This is only an exclusion of the Pfaffian image. It does not say that every exterior $Q$-kernel tuple belongs to that image. For a specialization $F_{ij}=H Q_{ij}$, it also does not cancel the common even factor $H$ from a row equation modulo $\gamma$. Relations arising from the annihilator of $H$ and the actual principal boundary remain separate.

## Linear-factor obstruction

There is a simple restriction on that common factor. If $H$ has any nonzero linear factor $x$, then $F_{ij}=H Q_{ij}$ cannot give even the weaker no-product-row witness on a balanced coefficient.

Indeed, on $R/x$ of dimension $3q-3$, multiplication by $\gamma\bmod x$ from degree $q-1$ to degree $2q-1$ has source dimension

$$
\binom{3q-3}{q-1}
>
\binom{3q-3}{q-2}
=\binom{3q-3}{2q-1}.
$$

Its kernel therefore supplies a nonzero literal degree-$q$ cycle $h=xv$ for $\gamma$. This cycle is nonboundary: if $h$ were a nonzero scalar multiple of $\gamma$, then $\gamma$ would have the factor $x$, contrary to its degree-one injection. Every $F_{ij}$ kills $h$ literally because $H$ and $h$ both contain $x$. Placing $[h]$ in a single component gives a nonzero row-kernel tuple whose pairwise products all vanish.

Thus a decomposable positive-degree common factor is excluded. A symplectic power avoids this particular obstruction, but its cancellation and the remaining exterior row problem are not proved here.
