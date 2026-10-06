# Nonic auxiliary fourteen criterion

Date: 2026-10-06. Contributor: Lacia. This note checks the fourteen-variable criterion and proves analytic nonemptiness of its actual coefficient conditions, assuming the separate cubic-septic product lemma. It contributes to the construction; it is not a final independent review of the assembled dimension-39 conclusion. No matrix or numerical probe is used.

## Model and degree range

Let $\dim X=14$, $\deg t=2$, and $R_r=\mathbb C[t]/(t^r)$. Put

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi,
\quad
\tau\in\Lambda^9X,\quad\sigma\in\Lambda^7X,
\quad\rho\in\Lambda^5X,\quad\Psi\in\Lambda^3X.
$$

These are actual exterior coefficient forms. Their odd degrees and the even degree of $t$ imply $\delta^2=0$.

Assume the same possible base strings

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

On shift $a$, relative degree $d$ has total degree $a+d$ and space $M_r^d=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X$. Through total degree fourteen, the full source list is:

| Shift $a$ | Length $r$ | Relative degree $d$ |
| --- | ---: | --- |
| 9 | 4 | $0,1,2,3,4,5$ |
| 10 | 4 | $0,1,2,3,4$ |
| 10 | 3 | $0,1,2,3,4$ |
| 11 | 3 | $0,1,2,3$ |
| 11 | 2 | $0,1,2,3$ |
| 12 | 2 | $0,1,2$ |
| 12 | 1 | $0,1,2$ |
| 13 | 1 | $0,1$ |

An incoming differential in this range would start in total degree at most five, below the smallest base degree nine. Thus only outgoing injectivity is required.

## Complete maximal map

All coefficient forms multiply on the left, and all summands in the following rows have plus signs. A convention ordering the base before the auxiliary factor introduces only the common scalar $(-1)^a$ on a string of shift $a$; it does not change relative row signs.

The maximal required maps are:

$$
\begin{aligned}
J_1:&\quad\Lambda^2X\longrightarrow\Lambda^{11}X,
&\alpha&\longmapsto\tau\wedge\alpha;\\
J_2:&\quad\Lambda^3X\oplus tX\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X,
&(\alpha,\beta)&\longmapsto(\tau\wedge\alpha,
\sigma\wedge\alpha+\tau\wedge\beta);\\
J_3:&\quad\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbb C
\longrightarrow\Lambda^{13}X\oplus t\Lambda^{11}X\oplus t^2\Lambda^9X,
&(\alpha,\beta,c)&\longmapsto(\tau\wedge\alpha,
\sigma\wedge\alpha+\tau\wedge\beta,
\rho\wedge\alpha+\sigma\wedge\beta+\tau c);\\
J_4:&\quad\Lambda^5X\oplus t\Lambda^3X\oplus t^2X
\longrightarrow\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X\oplus t^3\Lambda^8X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\wedge\alpha,
\sigma\wedge\alpha+\tau\wedge\beta,
\rho\wedge\alpha+\sigma\wedge\beta+\tau\wedge\gamma,
\Psi\wedge\alpha+\rho\wedge\beta+\sigma\wedge\gamma).
\end{aligned}
$$

Their respective source and target dimensions are

$$
91\to364,\qquad378\to1092,\qquad1093\to2380,\qquad2380\to4096.
$$

No leading row disappears by dimension in these four maximal maps. In particular, $J_4$ retains its $\Lambda^{14}X$ row, although the witness below proves injectivity without using it.

For each fixed $r$, injectivity at the maximal relative degree $D$ implies injectivity at every smaller listed degree. A hypothetical nonzero lower kernel element can be multiplied by a suitable exterior monomial to reach degree $D$ without vanishing: one nonzero coefficient has final exterior degree at most $D\le5<14$. Associativity preserves its being killed by $\delta$. This gives a contradiction. Consequently the full table is equivalent to simultaneous injectivity of $J_1,J_2,J_3,J_4$.

## Product premise

The separate [cubic-septic product lemma](cubic-septic-product-fourteen.md) supplies actual forms $\Psi,\sigma$ such that, with $T=\Psi\wedge\sigma$,

$$
T\wedge-:\Lambda^2X\xrightarrow{\sim}\Lambda^{12}X.
$$

The referenced source at the time of this contribution has SHA-256

```text
4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119
```

Its determinant is a polynomial in the coefficients of the actual pair $(\Psi,\sigma)$. The existence statement therefore gives a nonempty open in the full irreducible pair space $\Lambda^3X\times\Lambda^7X$. It may be intersected with independently established nonempty opens for the two factors. This criterion uses the lemma's statement; its fresh whole-proof review is a separate responsibility.

## Hardest map

Intersect the product open with cubic GCW at $(N,q)=(14,3)$ and septic GCW at $(14,7)$. These are within the accepted ranges in the [input guide](../input/README.md). They imply

$$
\ker(\Psi\wedge-:\Lambda^5X\to\Lambda^8X)=\Psi\wedge\Lambda^2X,
\qquad
\sigma\wedge-:\Lambda^3X\to\Lambda^{10}X\text{ injective}.
$$

The relevant degrees are strictly below the lower window endpoints $11/2$ and $7/2$, respectively. All three nonempty opens intersect in the same full pair space.

Injectivity of $T$ on $\Lambda^2X$ also implies injectivity on $X$. Otherwise, for $0\ne\gamma\in X$ with $T\wedge\gamma=0$, choosing $v$ with $\gamma\wedge v\ne0$ gives a nonzero degree-two kernel element.

Set $\rho=0$ and let $\tau$ be arbitrary. If $J_4(\alpha,\beta,\gamma)=0$, its last row is

$$
\Psi\wedge\alpha+\sigma\wedge\gamma=0.
$$

Wedging on the left by $\Psi$ gives $T\wedge\gamma=0$, since $\Psi^2=0$. Thus $\gamma=0$, and cubic exactness gives $\alpha=\Psi\wedge a$ with $a\in\Lambda^2X$. The third row now gives $\sigma\wedge\beta=0$, hence $\beta=0$. The second row becomes

$$
\sigma\wedge\Psi\wedge a=-T\wedge a=0,
$$

so $a=0$ by the product isomorphism. Therefore $\alpha=\beta=\gamma=0$ and $J_4$ is injective. The displayed minus sign arises only when reordering the two odd factors $\sigma,\Psi$; it does not alter the original all-plus row formula.

## Nine-form injection

There exists $\tau\in\Lambda^9X$ with $\tau\wedge-:\Lambda^2X\to\Lambda^{11}X$ injective. An elementary incidence argument avoids an additional concentration dependency. For any nonzero $a\in\Lambda^2X$, choose

$$
a=e_0\wedge e_1+a',\qquad a'\in\Lambda^2W,\quad\dim W=12.
$$

Restricting $\tau\mapsto a\wedge\tau$ to $\Lambda^9W$ and projecting to $e_0\wedge e_1\wedge\Lambda^9W$ proves rank at least $\binom{12}{9}=220$. The bad incidence has dimension at most

$$
\dim\mathbb P(\Lambda^2X)+\dim\Lambda^9X-220
=90+2002-220=1872<2002.
$$

Thus the injection holds on a nonempty open of nine-forms. It could alternatively be obtained from accepted GCW at $(14,9)$, whose lower endpoint is $5/2$.

This proves nonemptiness of the condition for $J_1$.

## Length-three map

Choose $\rho$ using accepted quintic GCW at $(14,5)$ so that

$$
\rho\wedge-:\Lambda^4X\to\Lambda^9X
$$

is injective. Degree four is strictly below the lower endpoint $9/2$ and has no incoming term. Its image has dimension $\binom{14}{4}=1001$, strictly smaller than $\dim\Lambda^9X=2002$.

For this fixed $\rho$, choose $\tau$ satisfying both degree-two injectivity and

$$
\tau\notin\rho\wedge\Lambda^4X.
$$

The first is a nonempty open by the preceding argument; the second is the complement of a proper linear subspace. They intersect in the irreducible space $\Lambda^9X$.

Set $\sigma=0$. The second row of $J_3$ gives $\tau\wedge\beta=0$, so $\beta=0$. The last row is $\rho\wedge\alpha+\tau c=0$. Exclusion from the image first forces $c=0$, and injectivity of $\rho$ then forces $\alpha=0$. The first row need not be used. Thus $J_3$ is injective, with $\Psi$ arbitrary for this witness.

## Length-two map and symplectic surjection

Fix a nondegenerate symplectic bivector $\omega\in\Lambda^2X$ and write $L=\omega\wedge-$. Ordinary symplectic Lefschetz gives

$$
L^4:\Lambda^3X\xrightarrow{\sim}\Lambda^{11}X.
$$

Factoring this map as $L^2\circ L^2$ proves the required surjectivity

$$
L^2:\Lambda^7X\twoheadrightarrow\Lambda^{11}X.
$$

The target contains eleven-forms $\xi$ for which $\xi\wedge-:X\to\Lambda^{12}X$ is injective. For an explicit example, choose the volume dual covariant three-form

$$
G=e^0\wedge e^1\wedge e^2
+e^3\wedge e^4\wedge e^5
+e^6\wedge e^7\wedge e^8
+e^9\wedge e^{10}\wedge e^{11}
+e^9\wedge e^{12}\wedge e^{13}.
$$

Its fourteen contraction images are independent. The first nine are distinguished by the coordinate pairs in their disjoint triples. Among the last five, the contraction by $e_9$ contains $e^{10}\wedge e^{11}$, while the other four have distinct pairs containing $e^9$. Thus $x\mapsto\iota_xG$ is injective, and volume duality proves the asserted injection for $\xi$.

It follows that the condition

$$
(\sigma\wedge\omega^2)\wedge-:X\to\Lambda^{12}X
\quad\text{injective}
$$

is a nonempty open on $\sigma\in\Lambda^7X$: it is the inverse image of the nonempty eleven-form injection open under the surjective linear map $L^2$. Intersect this open with the nonempty septic GCW open where $\sigma\wedge-:\Lambda^3X\to\Lambda^{10}X$ is injective. Fix a $\sigma$ in their intersection, and set

$$
\tau=\sigma\wedge\omega.
$$

If $J_2(\alpha,\beta)=0$, its second row is

$$
\sigma\wedge(\alpha+\omega\wedge\beta)=0.
$$

Degree-three injectivity gives $\alpha=-\omega\wedge\beta$. The first row becomes

$$
-\sigma\wedge\omega^2\wedge\beta=0,
$$

so the chosen eleven-form injection gives $\beta=0$, and then $\alpha=0$. Thus $J_2$ is injective. Both $\rho$ and $\Psi$ are arbitrary for this witness. No claim that a generic pair $(\tau,\sigma)$ satisfies $\tau=\sigma\omega$ is needed; this specialization proves nonemptiness of the full-space rank open.

## Common tuple and assembly

Every $J_r$-injectivity condition is a polynomial open condition in the same actual coefficient space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

Each has been proved nonempty, conditional on the separately stated product lemma and accepted concentration inputs. Irreducibility gives a common tuple satisfying all four and hence every lower injection in the complete table. The different specializations used for the individual witnesses do not impose incompatible equations on this final tuple.

If one-quadratic formality and the specified base-string decomposition identify this model with the actual corrected nonic differential on $25+14=39$ variables, cohomology vanishes through degree fourteen. Top-wedge duality then gives vanishing above degree twenty-four, exactly the closed window $[15,24]$ at $(N,q)=(39,9)$.

The product lemma, the accepted cubic/quintic/septic concentration inputs, the base strings, and the formality statement are the explicit external premises. The auxiliary criterion itself has been checked independently by a mathematical subreview, including a separate check of the symplectic surjection used in $J_2$. No numerical rank result is used, and no previous artifact, input, or frozen seed file was modified.
