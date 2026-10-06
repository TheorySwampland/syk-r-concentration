# Nonic auxiliary eighteen criterion

Date: 2026-10-06. Contributor: Lacia. This note independently checks all eighteen-variable auxiliary maps and proves their simultaneous analytic nonemptiness from one exact product-rank premise. It includes the uniform projective-incidence argument needed for the longest string. The product premise itself and the base/formality assembly require separate verification. No numerical probe is performed here.

## Model and source table

Let $\dim X=18$, $\deg t=2$, and $R_r=\mathbb C[t]/(t^r)$. Define

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi,
\qquad
\tau\in\Lambda^9X,\quad\sigma\in\Lambda^7X,
\quad\rho\in\Lambda^5X,\quad\Psi\in\Lambda^3X.
$$

These are genuine exterior coefficient forms. All have odd degree and $t$ is even, so $\delta^2=0$. Assume the possible base strings

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

On shift $a$, relative degree $d$ has total degree $a+d$ and source $M_r^d=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X$. Through total degree sixteen, the complete list is:

| Shift $a$ | Length $r$ | Relative degree $d$ |
| --- | ---: | --- |
| 9 | 4 | $0,1,2,3,4,5,6,7$ |
| 10 | 4 | $0,1,2,3,4,5,6$ |
| 10 | 3 | $0,1,2,3,4,5,6$ |
| 11 | 3 | $0,1,2,3,4,5$ |
| 11 | 2 | $0,1,2,3,4,5$ |
| 12 | 2 | $0,1,2,3,4$ |
| 12 | 1 | $0,1,2,3,4$ |
| 13 | 1 | $0,1,2,3$ |

Incoming differentials would begin in total degree at most seven, below the smallest base degree nine. Hence outgoing injectivity is the complete requirement in this range.

## Four maximal map

All coefficient forms act on the left. Every summand below has a plus sign. Ordering the base before the auxiliary factor changes only the common scalar $(-1)^a$ on a string of shift $a$.

The maximal relative degrees are $(r,d)=(1,4),(2,5),(3,6),(4,7)$, with maps

$$
\begin{aligned}
J_1:&\quad\Lambda^4X\longrightarrow\Lambda^{13}X,
&\alpha&\longmapsto\tau\alpha;\\
J_2:&\quad\Lambda^5X\oplus t\Lambda^3X\longrightarrow\Lambda^{14}X\oplus t\Lambda^{12}X,
&(\alpha,\beta)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta);\\
J_3:&\quad\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X
\longrightarrow\Lambda^{15}X\oplus t\Lambda^{13}X\oplus t^2\Lambda^{11}X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\alpha,
\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma);\\
J_4:&\quad\Lambda^7X\oplus t\Lambda^5X\oplus t^2\Lambda^3X\oplus t^3X
\longrightarrow\Lambda^{16}X\oplus t\Lambda^{14}X\oplus t^2\Lambda^{12}X\oplus t^3\Lambda^{10}X,
&(\alpha,\beta,\gamma,\zeta)&\longmapsto(\tau\alpha,
\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma,
\Psi\alpha+\rho\beta+\sigma\gamma+\tau\zeta).
\end{aligned}
$$

Juxtaposition denotes wedge multiplication. Their respective source and target dimensions are

$$
3060\to8568,\qquad9384\to21624,\qquad21777\to41208,\qquad41226\to65535.
$$

For each $r$, injectivity at the maximal degree implies all lower required injections. A nonzero lower kernel element can be multiplied by an exterior monomial reaching the maximal relative degree without vanishing; a selected coefficient has resulting degree at most seven, below eighteen. Associativity then contradicts the maximal injection. Thus the full table reduces exactly to these four maps.

## First and second map

Accepted GCW at $(N,q)=(18,9)$ supplies $\tau:\Lambda^4X\to\Lambda^{13}X$ injective, since $4<9/2$ and the incoming degree is negative. This proves nonemptiness for $J_1$.

For $J_2$, fix a nondegenerate symplectic bivector $\omega\in\Lambda^2X$. Ordinary Lefschetz gives an isomorphism

$$
L^2:\Lambda^7X\xrightarrow{\sim}\Lambda^{11}X,
\qquad L=\omega\wedge-.
$$

There is a nonempty open of eleven-forms $\xi$ for which $\xi:\Lambda^3X\to\Lambda^{14}X$ is injective. One direct proof uses incidence. For any nonzero $a\in\Lambda^3X$, choose a nonzero three-coordinate coefficient and restrict $\xi$ to the complementary fifteen-dimensional coordinate space. Projection onto the component containing all three chosen coordinates proves

$$
\operatorname{rank}(\xi\mapsto a\xi)\ge\binom{15}{11}=1365.
$$

This exceeds $\dim\mathbb P(\Lambda^3X)=815$, so the bad incidence projects to a proper subset of the eleven-form space. This also follows from accepted short-range GCW at $(18,11)$, but that dependency is unnecessary.

Pull this injection open back through $L^2$ and intersect it with the accepted septic GCW open where $\sigma:\Lambda^5X\to\Lambda^{12}X$ is injective. The latter degree lies strictly below $11/2$. Choose $\sigma$ in their intersection and put $\tau=\sigma\omega$.

If $J_2(\alpha,\beta)=0$, its second row gives $\sigma(\alpha+\omega\beta)=0$, so $\alpha=-\omega\beta$. The first row becomes $-\sigma\omega^2\beta=0$, and the chosen eleven-form injection forces $\beta=\alpha=0$. Thus $J_2$ has a nonempty injection open in the full actual coefficient space.

## Length-three product

Choose a quintic $\rho$ satisfying accepted GCW at $(18,5)$. In particular,

$$
\rho:\Lambda^4X\to\Lambda^9X\text{ is injective},
\qquad
\ker(\rho:\Lambda^6X\to\Lambda^{11}X)=\rho X.
$$

Both degrees lie strictly below the lower endpoint $13/2$. Duality of the first injection makes $\rho:\Lambda^9X\to\Lambda^{14}X$ surjective. Therefore one can solve

$$
\rho\tau=\omega^7
$$

for a nondegenerate symplectic $\omega$. Lefschetz makes $\omega^7:\Lambda^2X\to\Lambda^{16}X$ an isomorphism. This proves nonemptiness of the actual pair open where $P=\rho\tau$ acts isomorphically in degree two.

Intersect that open with quintic GCW and the nonempty open where $\tau$ is injective in degree four. The full pair space is irreducible, so these conditions hold simultaneously. An isomorphism for $P$ in degree two also implies injectivity in degree one: a nonzero linear kernel vector could be wedged with another vector to produce a nonzero quadratic kernel element.

Set $\sigma=0$. Wedging the last row of $J_3$ by $\rho$ gives $P\gamma=0$, hence $\gamma=0$. Quintic exactness then gives $\alpha=\rho a$ for some $a\in X$. The first row is $\tau\rho a=-Pa=0$, so $a=0$. The middle row forces $\beta=0$ by the chosen injection of $\tau$. Thus $J_3$ is injective.

## Product-rank premise

The remaining premise is existence of actual $\Psi\in\Lambda^3X$ and $\sigma\in\Lambda^7X$ for which

$$
T=\Psi\sigma,\qquad
\operatorname{rank}(T:\Lambda^4X\to\Lambda^{14}X)\ge3042.
$$

Both spaces have dimension $\binom{18}{4}=3060$. Top-wedge pairing makes this middle matrix symmetric, since its two input degrees are four. On the nonempty cubic GCW open, $\Psi:X\to\Lambda^4X$ is injective, and its eighteen-dimensional image is killed by $T$. Thus the rank is at most 3042 there. Polynomial vanishing extends this upper bound to all product pairs; equivalently, after the open intersections below, the stated lower bound is automatically equality.

The lower-bound condition is a polynomial open condition on the full pair space. This note assumes its nonemptiness and does not produce or replay a numerical witness. Intersect it with the accepted cubic GCW open at $(18,3)$ and the septic GCW open at $(18,7)$. Irreducibility allows all three conditions to hold on one actual pair. For that pair,

$$
\ker(T:\Lambda^4X\to\Lambda^{14}X)=\Psi X,
\qquad
\sigma:\Lambda^5X\to\Lambda^{12}X\text{ is injective}.
$$

The cubic lower window endpoint is $15/2$, so all cubic exactness and injection statements in degrees at most seven used below follow from the accepted cubic theorem.

## Lower-kernel reconstruction

The product assumption also forces

$$
\ker(T:\Lambda^3X\to\Lambda^{13}X)=\mathbb C\Psi.
$$

To prove this, let $T\gamma=0$ with $\gamma\in\Lambda^3X$. For every $v\in X$, one has $\gamma v\in\ker(T|_{\Lambda^4X})=\Psi X$. Since $\Psi:X\to\Lambda^4X$ is injective, there is a unique linear map $A:X\to X$ satisfying

$$
\gamma v=\Psi A(v)\qquad\text{for all }v\in X.
$$

Wedging with $v$ gives $\Psi(A(v)v)=0$. Cubic GCW makes $\Psi:\Lambda^2X\to\Lambda^5X$ injective, so $A(v)\wedge v=0$ for every $v$. Thus every vector is an eigenvector of $A$. Applying this to basis vectors and their pairwise sums shows $A=cI$ for one scalar $c$.

Hence $(\gamma-c\Psi)v=0$ for every $v$. A three-form in dimension eighteen whose product with every vector is zero must itself be zero, as follows by extending any nonzero coordinate coefficient. Therefore $\gamma=c\Psi$. It follows that

$$
\dim(T\Lambda^3X)=\binom{18}{3}-1=815.
$$

## A uniform condition on the nine-form

Fix the preceding pair $(\Psi,\sigma)$ and let $U=T\Lambda^3X\subset\Lambda^{13}X$, of dimension 815. There is a nonempty open of nine-forms $\tau$ satisfying

$$
\Psi\tau\zeta\notin U\qquad\text{for every nonzero }\zeta\in X.
$$

Here the choice must work for all $\zeta$ simultaneously; separate nonempty conditions for each vector would not suffice. The following projective-incidence argument supplies the required uniformity.

For a fixed nonzero $\zeta$, the four-form $\Psi\zeta$ is nonzero by cubic degree-one injectivity. For any nonzero four-form $a$, restriction to the complement of a nonzero coordinate coefficient, followed by projection onto that coefficient, gives

$$
\operatorname{rank}(\tau\mapsto a\tau)\ge\binom{14}{9}=2002.
$$

Therefore the map

$$
\Lambda^9X\longrightarrow\Lambda^{13}X/U,
\qquad\tau\longmapsto[\Psi\tau\zeta]
$$

has rank at least $2002-815=1187$. Reordering $\tau$ and $\zeta$ changes only a sign and does not affect this estimate.

The bad incidence in $\mathbb P(X)\times\Lambda^9X$ consequently has dimension at most

$$
17+\binom{18}{9}-1187
=17+48620-1187=47450<48620.
$$

Its projection to the nine-form space is closed because $\mathbb P(X)$ is projective, and its dimension is smaller than the full nine-form space. Its complement is the required nonempty open. Equivalently, on this open the map $\zeta\mapsto[\Psi\tau\zeta]$ into the quotient is injective.

A second required condition is

$$
\Psi\tau\notin\sigma\Lambda^5X\subset\Lambda^{12}X.
$$

It is a nonempty open as well. Cubic exactness gives $\operatorname{rank}(\Psi:\Lambda^3X\to\Lambda^6X)=816-1=815$ and hence

$$
\operatorname{rank}(\Psi:\Lambda^6X\to\Lambda^9X)
=\binom{18}{6}-815=18564-815=17749.
$$

Duality gives the same rank for $\Psi:\Lambda^9X\to\Lambda^{12}X$. Its image dimension 17,749 exceeds $\dim(\sigma\Lambda^5X)=8568$. Thus its image is not contained in that subspace, proving the nonempty exclusion open. Intersect it with the preceding uniform open to choose one $\tau$ satisfying both requirements.

## Hardest-map elimination

Set $\rho=0$ and suppose $J_4(\alpha,\beta,\gamma,\zeta)=0$. Its last row is

$$
\Psi\alpha+\sigma\gamma+\tau\zeta=0.
$$

Wedging by $\Psi$ gives $T\gamma+\Psi\tau\zeta=0$. The uniform condition on $\tau$ forces $\zeta=0$, and then the lower-kernel reconstruction gives $\gamma=c\Psi$.

The third row becomes

$$
\sigma\beta+c\tau\Psi=\sigma\beta-c\Psi\tau=0.
$$

The second condition on $\tau$ forces $c=0$. Degree-five injectivity of $\sigma$ then gives $\beta=0$.

The last row now says $\Psi\alpha=0$. Cubic exactness in degree seven gives $\alpha=\Psi a$ for some $a\in\Lambda^4X$. The second row becomes $\sigma\Psi a=-Ta=0$, so $a\in\ker T=\Psi X$. It follows that $\alpha=0$ because $\Psi^2=0$. All source components therefore vanish. The first row $\tau\alpha$ is not needed for this witness, but is retained in the full map.

This proves nonemptiness of the $J_4$ injection open from the exact product-rank premise. The argument uses the physical wedge-multiplication blocks throughout.

## Common tuple and assembly boundary

All four rank conditions are open conditions on the same irreducible actual coefficient space

$$
\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

The first three opens are nonempty using accepted concentration ranges and the elementary arguments above. The fourth is nonempty once the stated rank-3042 product premise is established. Their common intersection then supplies one tuple satisfying every required source injection.

Assuming the one-quadratic formality and the specified base-string decomposition, this proves vanishing through total degree sixteen. For an actual nonic form on $25+18=43$ variables, duality gives vanishing above degree twenty-six, exactly the closed window $[17,26]$ at $(N,q)=(43,9)$.

Two separate mathematical subreviews checked the argument: one audited the lower-kernel reconstruction, uniform projective incidence, rank 17,749 computation, and hardest-map elimination; the other audited all first-three-map dependencies, the symplectic isomorphism, product lifting, dimensions, and signs. Both passed. The finite product premise and final assembly remain separate verification tasks. No earlier artifact, input, or frozen certificate was modified, and no numerical probe or commit was performed here.
