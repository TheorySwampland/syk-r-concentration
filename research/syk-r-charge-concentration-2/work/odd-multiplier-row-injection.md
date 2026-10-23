# Odd-multiplier row injection

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theoretical deduction, awaiting independent review. For every odd $q\ge5$, six generic actual odd coefficients give an injective primary row map in the four-variable degree-two extension. The proof first constructs one line-factored odd multiplier which is injective on the bottom principal cohomology. It does not prove column injection or RC. In particular, the symmetric specialization used to witness row injection has a separate column obstruction.

The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank certificate was used.

## Statement

Let $q=2s+3\ge5$, let $\dim W=3q-1$, and let $\dim U=4$. For actual forms $\beta\in\Lambda^qW$ and $B_{ij}\in\Lambda^{q-2}W$, put

$$
\delta_2=\sum_{i<j}u_i u_jB_{ij}.
$$

**Theorem.** On a nonempty full joint parameter open, $\beta$ has the lower gap through degree $q-1$ and the actual multiplication map

$$
\Psi_B:U\otimes H_\beta^q\longrightarrow\Lambda^3U\otimes H_\beta^{2q-2},
\qquad h\longmapsto\delta_2h,
\tag{1}
$$

is injective. All six occurrences are actual exterior multiplication on the same principal cohomology module.

It suffices to find one odd form $B$ such that

$$
B:H_\beta^q\longrightarrow H_\beta^{2q-2}
\quad\text{is injective}.
\tag{2}
$$

Indeed, choose a symplectic two-form $\Omega$ on $U$ and set $\delta_2=\Omega B$. Then (1) is the tensor product of (2) with the isomorphism $\Omega:U\to\Lambda^3U$. A nonzero rank minor then gives the asserted open for six unrestricted coefficients. The lower-gap hypothesis makes the source and target cohomology spaces vector bundles of constant dimension, so this is ordinary openness of rank.

## Odd-dimensional boundary alignment

Take $R=H\oplus\mathbb Cz$ with

$$
\dim H=3q-3=6s+6,
\qquad \dim R=3q-2.
$$

Fix a symplectic form $\omega$ on $H$, write $L=\omega\wedge-$, and put $D=\omega^s$. Extend $D$ to $R$ with no $z$ component.

**Boundary-alignment lemma.** For $\gamma$ in a nonempty open of $\Lambda^qR$,

$$
Da=\gamma b,
\qquad a\in\Lambda^qR,
\quad b\in\Lambda^{q-3}R
\quad\Longrightarrow\quad
a\in\mathbb C\gamma.
\tag{3}
$$

No cycle hypothesis on $a$ is needed.

Ambient Hard Lefschetz makes $D:\Lambda^qR\to\Lambda^{2q-3}R$ injective. On the $H$ part it is a middle isomorphism; on the $z$ part it is one step below the middle. Define the actual source and target quotients

$$
\mathcal B=\Lambda^{q-3}R/(\mathbb CD)=\mathcal B_0\oplus z\mathcal B_1,
\qquad
\mathcal T=\Lambda^{2q-3}R/D\Lambda^qR.
$$

Primitive decomposition gives

$$
\begin{aligned}
\mathcal B_0
&=\Lambda^{2s}H/(\mathbb CL^s)
=\bigoplus_{j=1}^s L^{s-j}P_H^{2j},\\
\mathcal B_1
&=\Lambda^{2s-1}H
=\bigoplus_{j=1}^s L^{s-j}P_H^{2j-1},\\
\mathcal T&=zL^{s-1}P_H^{q+1}.
\end{aligned}
\tag{4}
$$

Restrict the coefficient to

$$
\gamma=\eta+z\theta,
\qquad
\eta\in\mathcal A_1:=P_H^q,
\quad\theta\in\mathcal A_0:=P_H^{q-1}.
$$

Multiplication followed by the quotient in (4) is precisely

$$
(\theta,\eta),(b_0,b_1)
\longmapsto z[\theta b_0-\eta b_1]
\in\mathcal T.
\tag{5}
$$

The $\eta b_0$ term is zero in the target quotient, since its entire $H$ component is in the image of $D$. Thus the two coefficient blocks retain their actual dependence on the two source blocks.

## Every primitive block couples

Write $\omega=\sum_{i=1}^{3s+3}e_if_i$. For $\varepsilon\in\{0,1\}$, a highest-weight vector of the source block with primitive degree $2j-\varepsilon$ is

$$
b_{j,\varepsilon}=L^{s-j}e_I,
\qquad |I|=2j-\varepsilon.
$$

Here $\varepsilon=0$ refers to $\mathcal B_0$ and $\varepsilon=1$ to $\mathcal B_1$. Choose $J\subset I$ of size $j-1$ and a disjoint set $T$ outside $I$ of size $q-j+\varepsilon$. There is room because $j\le s$. The coefficient

$$
f_Je_T\in P_H^{q-1+\varepsilon}
$$

is primitive. Its product with $b_{j,\varepsilon}$ is, up to a nonzero scalar and sign,

$$
L^{s-1}e_{I\setminus J}e_T,
\tag{6}
$$

whose primitive factor has degree $q+1$. Indeed, the $j-1$ completed symplectic pairs indexed by $J$ leave exactly $s-j$ unoccupied pairs in the symplectic complement of that primitive factor. Hence the remaining power of $L$ fills precisely those pairs. Equation (6) survives in $\mathcal T$.

Every nonzero source vector has a projective symplectic orbit degeneration to one of these highest-weight lines: select its largest nonzero primitive degree, make that highest-weight coefficient nonzero, and use a strictly dominant one-parameter subgroup with positive weights on all $e_i$. The highest weight of that degree dominates the weights of all smaller degrees. Consequently every nonzero source slice of (5) has positive rank. The source irreducible summands in (4) are pairwise inequivalent, and each couples nontrivially.

## Two-block Gram estimate

Put $n=3q-3$ and define

$$
\begin{aligned}
b_0&=\binom n{q-3}-1,&
b_1&=\binom n{q-4},& b&=b_0+b_1,\\
a_0&=\binom n{q-1}-\binom n{q-3},&
a_1&=\binom nq-\binom n{q-2},&
c&=\binom n{q+1}-\binom n{q-1}.
\end{aligned}
\tag{7}
$$

Choose invariant Hermitian metrics for a compact symplectic subgroup. Rescale the metric on each source irreducible summand so that the source Gram operator of (5) is the identity. This is possible by the nonzero coupling above. Schur's lemma then makes the coefficient Gram operator scalar on each of $\mathcal A_0,\mathcal A_1$, with respective scalars $b_0/a_0,b_1/a_1$. The target Gram scalar is $b/c$. These values follow by taking traces separately on the two coefficient-source blocks of (5).

For a smooth affine rank-$r$ stratum $Y\subset\mathcal B$, differentiate a local right-kernel section. The tensor vanishes on the product of $T_bY$, the right kernel, and the left kernel. The three commuting slot projections consequently have sum at most $2I$ on the tensor. The source contribution is $\dim Y$. The coefficient-kernel contribution is at least

$$
b-r\max\{b_0/a_0,b_1/a_1\},
$$

and the target-kernel contribution is $b-rb/c$. Since the squared tensor norm is $b$, this gives

$$
\dim Y\le\vartheta r,
\qquad
\vartheta=\max\{b_0/a_0,b_1/a_1\}+b/c.
\tag{8}
$$

Direct adjacent-binomial ratios imply, uniformly for $q\ge5$,

$$
\begin{aligned}
\frac{b_0}{a_0}
&<\frac{(q-1)(q-2)}{(3q-2)(q+1)}<\frac13,\\
\frac{b_1}{a_1}
&=\frac{(q-2)(q-3)}{2(2q+1)(3q-2)}<\frac1{12},\\
\frac bc
&<\frac{(q-1)(q-2)(q+1)}{2(2q-1)(2q+1)(q-3)}<\frac14.
\end{aligned}
\tag{9}
$$

For the last inequality, the positive numerator after clearing denominators is $2q^2(q-4)+q-1$. In particular $\vartheta<7/12<1$.

A projective rank-$r$ source stratum therefore has dimension at most $\vartheta r-1$, while requiring its product with the coefficient to vanish imposes $r$ independent linear conditions. Since every nonzero source has positive rank, the incidence of such bad coefficient-source pairs has image of dimension strictly smaller than $a_0+a_1$. Projection over $\mathbb P(\mathcal B)$ is closed. Hence some coefficient in $\mathcal A_0\oplus\mathcal A_1$, and consequently a nonempty open of the full space $\Lambda^qR$, acts injectively from $\mathcal B$ to $\mathcal T$.

If $Da=\gamma b$, this injectivity forces $b=\lambda D$. Ambient injectivity of $D$ then gives $a=\lambda\gamma$. This proves (3).

## An actual odd multiplier

The nonempty coefficient open in (3) can be intersected with the adjacent degree-$(q-1)$ injection open on $R$. This second open is supplied by the $m=3$ case of the accepted [generalized Laughlin injection](../../syk-r-charge-concentration/output/RESULT.md#67-rational-pole-induction-and-generalized-laughlin-injection): the explicit coefficient with alternating polynomial $\Delta_q^3$ in dimension $3q-2$ is injective in degree $q-1$. This uses the stronger adjacent injection theorem, not merely closed-window RC at a zero-index endpoint.

Now set

$$
W=R\oplus\mathbb Cx,
\qquad
\beta=\gamma+x\alpha,
\quad \alpha\in\Lambda^{q-1}R,
\qquad B=xD.
\tag{10}
$$

The quotient injection of $\gamma$ implies the lower gap of $\beta$ through degree $q-1$. To prove (2), let $h=a+xh_1\in\operatorname{Ann}(\beta)^q$ and suppose $Bh=\beta k$, with $k=k_0+xk_1$ of degree $q-2$. Taking the component without $x$ gives $\gamma k_0=0$. The quotient gap makes $k_0=0$, so the $x$ component gives

$$
Da=-\gamma k_1.
$$

By (3), $a$ is a scalar multiple of $\gamma$. Subtract the corresponding multiple of the actual boundary $\beta$ from $h$. The remaining cycle is $xh'_1$, and its cycle equation is $\gamma h'_1=0$ in degree $q-1$. The quotient gap forces $h'_1=0$. Thus $h\in\mathbb C\beta$, proving (2).

This holds for every $\alpha$ once $\gamma$ belongs to the intersection of the two stated opens. It provides an actual lower-gap coefficient and odd-multiplier witness, proving the theorem by the symplectic specialization in the first section.

## Scope

The construction proves generic injectivity of the primary row map for the degree-two four-variable extension, while retaining all principal boundaries. A line-factored common $B$ is used only to establish that this row rank condition is nonempty. The common-$B$ specialization can have a surviving column kernel and cannot itself establish $H_C^{q+1}=0$.

For six unrestricted odd coefficients, the remaining task is the degree-zero column condition, including its actual second transferred operation into $\Lambda^4U\otimes H_\beta^{2q-3}$. No claim about that column condition is made here.
