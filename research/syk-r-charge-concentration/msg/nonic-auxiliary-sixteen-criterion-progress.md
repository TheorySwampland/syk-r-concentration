# Nonic auxiliary sixteen criterion

Date: 2026-10-06. Contributor: Lacia. This note derives the full sixteen-variable criterion, proves nonemptiness of the first three rank conditions, and proves the hardest condition from one precisely stated product-rank premise. It also checks the proposed symplectic representation model for a parity obstruction. The finite product witness and the final base/formality assembly are separate review responsibilities. No numerical rank probe is performed here.

## Model and complete source

Let $\dim X=16$, $\deg t=2$, and $R_r=\mathbb C[t]/(t^r)$. The auxiliary differential is multiplication by

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi,
\qquad
\tau\in\Lambda^9X,\quad\sigma\in\Lambda^7X,
\quad\rho\in\Lambda^5X,\quad\Psi\in\Lambda^3X.
$$

All coefficients have odd exterior degree and $t$ is even, so $\delta^2=0$. The possible base strings are

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

A relative degree $d$ on the string of shift $a$ has total degree $a+d$ and source $M_r^d=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X$. Through total degree fifteen, the full list is:

| Shift $a$ | Length $r$ | Relative degree $d$ |
| --- | ---: | --- |
| 9 | 4 | $0,1,2,3,4,5,6$ |
| 10 | 4 | $0,1,2,3,4,5$ |
| 10 | 3 | $0,1,2,3,4,5$ |
| 11 | 3 | $0,1,2,3,4$ |
| 11 | 2 | $0,1,2,3,4$ |
| 12 | 2 | $0,1,2,3$ |
| 12 | 1 | $0,1,2,3$ |
| 13 | 1 | $0,1,2$ |

There are no incoming terms: an incoming degree-nine differential would begin in total degree at most six, below the smallest base degree nine.

## Four maximal map

All coefficient forms act on the left. Since $t$ is even, every displayed summand has a plus sign. A convention placing the base before the auxiliary exterior factor changes the entire map on shift $a$ by the common scalar $(-1)^a$, with no relative sign change.

The four maximal maps are

$$
\begin{aligned}
J_1:&\quad\Lambda^3X\longrightarrow\Lambda^{12}X,
&\alpha&\longmapsto\tau\alpha;\\
J_2:&\quad\Lambda^4X\oplus t\Lambda^2X\longrightarrow\Lambda^{13}X\oplus t\Lambda^{11}X,
&(\alpha,\beta)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta);\\
J_3:&\quad\Lambda^5X\oplus t\Lambda^3X\oplus t^2X
\longrightarrow\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\alpha,
\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma);\\
J_4:&\quad\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X\oplus t^3\mathbb C
\longrightarrow\Lambda^{15}X\oplus t\Lambda^{13}X\oplus t^2\Lambda^{11}X\oplus t^3\Lambda^9X,
&(\alpha,\beta,\gamma,c)&\longmapsto(\tau\alpha,
\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma,
\Psi\alpha+\rho\beta+\sigma\gamma+\tau c).
\end{aligned}
$$

Juxtaposition denotes wedge multiplication. Their source and target dimensions are

$$
560\to1820,\qquad1940\to4928,\qquad4944\to9948,\qquad9949\to16384.
$$

The scalar $t^3\mathbb C$ source in $J_4$, and its $\tau c$ contribution to the final row, are essential new terms at this auxiliary dimension.

For each $r$, injectivity at the maximal relative degree implies injectivity in every smaller listed degree. A nonzero lower kernel element can be multiplied by a suitable auxiliary exterior monomial to reach the maximal degree without vanishing; its selected coefficient then has degree at most six, strictly below sixteen. Associativity preserves its being killed. Thus all entries of the source table are equivalent to the four displayed injections.

## Elementary incidence bound

For later use, if $0\ne a\in\Lambda^sX$, choose an $s$-element coordinate support $S$ with a nonzero coefficient and let $W$ be its complementary coordinate space. Restrict $b\mapsto a\wedge b$ to $b\in\Lambda^qW$ and project onto the component containing all of $S$. The resulting map is a nonzero scalar multiple of the natural injection, so

$$
\operatorname{rank}(a\wedge-:\Lambda^qX\to\Lambda^{q+s}X)
\ge\binom{16-s}{q}.
$$

Consequently, if $\binom{16-s}{q}>\binom{16}{s}-1$, the bad incidence over $\mathbb P(\Lambda^sX)$ has dimension smaller than $\dim\Lambda^qX$. A generic $q$-form then has no nonzero degree-$s$ annihilator.

For $(q,s)=(9,3)$, the bound is $\binom{13}{9}=715>559$. This proves nonemptiness of the $J_1$ injection open directly. For $(q,s)=(11,2)$, it is $\binom{14}{11}=364>119$, proving that generic eleven-forms multiply $\Lambda^2X$ injectively. These two assertions could also be obtained from the accepted short concentration ranges, but no such dependency is needed.

## Length-two map

Fix a nondegenerate symplectic bivector $\omega\in\Lambda^2X$, and let $L=\omega\wedge-$. Ordinary Lefschetz gives

$$
L^3:\Lambda^5X\xrightarrow{\sim}\Lambda^{11}X.
$$

Factoring it through $\Lambda^7X$ proves that $L^2:\Lambda^7X\to\Lambda^{11}X$ is surjective. Therefore the condition

$$
(\sigma\omega^2)\wedge-:\Lambda^2X\to\Lambda^{13}X
\quad\text{injective}
$$

is a nonempty open on $\sigma$, by the preceding eleven-form incidence bound. Intersect it with accepted septic GCW at $(N,q)=(16,7)$, which supplies injectivity of $\sigma:\Lambda^4X\to\Lambda^{11}X$ because $4<9/2$ and there is no incoming term.

Set $\tau=\sigma\omega$. For a kernel pair of $J_2$, its second row gives $\sigma(\alpha+\omega\beta)=0$, hence $\alpha=-\omega\beta$. The first row becomes $-\sigma\omega^2\beta=0$, hence $\beta=\alpha=0$. Thus $J_2$ has a nonempty injection open in the full actual coefficient space.

## Length-three product and repair

There is a nonempty open of actual pairs $(\rho,\tau)$ for which

$$
P=\rho\tau\in\Lambda^{14}X,
\qquad P\wedge-:X\xrightarrow{\sim}\Lambda^{15}X.
$$

To prove nonemptiness, choose $\rho$ with $\rho:\Lambda^2X\to\Lambda^7X$ injective, for example using accepted quintic GCW at $(16,5)$. Top-wedge duality makes $\rho:\Lambda^9X\to\Lambda^{14}X$ surjective. Hence one can solve

$$
\rho\tau=\omega^7
$$

for a fixed nondegenerate symplectic bivector $\omega$. Lefschetz makes $\omega^7:X\to\Lambda^{15}X$ an isomorphism. Its existence proves that the product determinant is nonzero on the full pair space, not merely on a prescribed solution fiber.

Intersect this product open with the accepted quintic GCW open and the nonempty open where $\tau:\Lambda^3X\to\Lambda^{12}X$ is injective. Irreducibility of $\Lambda^5X\times\Lambda^9X$ makes the intersection nonempty. Quintic GCW supplies

$$
\ker(\rho:\Lambda^5X\to\Lambda^{10}X)=\mathbb C\rho,
$$

because degree five lies strictly below its lower window endpoint $11/2$, and its incoming image is the line generated by the nonzero $\rho$.

Set $\sigma=0$. The last row of $J_3$ is $\rho\alpha+\tau\gamma=0$. Wedging by $\rho$ gives $P\gamma=0$, so $\gamma=0$. Therefore $\alpha=c\rho$. The first row is then $c\tau\rho=-cP=0$, forcing $c=0$. The middle row forces $\beta=0$ by the chosen injection of $\tau$. Thus $J_3$ is injective.

This repair uses the leading $\tau\alpha$ row to remove the forced quintic kernel line. It does not assume that the quotient condition on $\tau$ is automatically satisfied within a fixed product fiber; all simultaneous choices were justified in the full pair space. The [separate length-three review](nonic-auxiliary-sixteen-length-three-review.md) independently checks this argument.

## Exact product-rank premise for the hardest map

The remaining premise is the existence of actual $\Psi\in\Lambda^3X$ and $\sigma\in\Lambda^7X$ such that

$$
T=\Psi\sigma,\qquad
\operatorname{rank}(T\wedge-:\Lambda^3X\to\Lambda^{13}X)=558.
$$

Both spaces have dimension $\binom{16}{3}=560$. Under top-wedge pairing, this is a skew-symmetric matrix because its two source arguments have odd degree three. It always has $\Psi$ in its kernel when $\Psi\ne0$. Its rank is even, so its rank is at most 558 for every product pair; the zero-factor cases also satisfy that bound. Hence rank 558 is the maximal possible rank and is an open condition on the full actual pair space. A separately verified nonzero minor or Pfaffian can establish its nonemptiness. This note does not replay or accept a particular finite witness.

Assume that nonemptiness premise and intersect the product open with cubic GCW at $(16,3)$ and septic GCW at $(16,7)$. These accepted opens give

$$
\begin{gathered}
\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi,
\qquad
\ker(\Psi:\Lambda^6X\to\Lambda^9X)=\Psi\Lambda^3X,\\
\ker(\Psi:\Lambda^4X\to\Lambda^7X)=\Psi X,
\qquad \dim(\Psi X)=16,\\
\sigma:\Lambda^4X\to\Lambda^{11}X\text{ injective}.
\end{gathered}
$$

All cubic degrees involved lie below the lower endpoint $13/2$; the degree-four septic condition lies below $9/2$. Because these are opens in the same irreducible pair space, the separately supplied rank witness need not itself be checked to satisfy every additional generic condition.

## Support lemma and nine-form choice

Rank 558 for $T$ forces $T:\Lambda^2X\to\Lambda^{12}X$ injective. Indeed, if $0\ne b\in\Lambda^2X$ were killed, then $b\wedge X\subset\ker(T:\Lambda^3X\to\Lambda^{13}X)$. The support argument above gives $\dim(b\wedge X)\ge14$, contradicting the two-dimensional kernel.

Write

$$
\ker(T:\Lambda^3X\to\Lambda^{13}X)=\langle\Psi,a\rangle,
\qquad A=\Psi a.
$$

Here $a$ is independent of $\Psi$, and $A\ne0$ because $\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi$.

Cubic exactness gives $\operatorname{rank}(\Psi:\Lambda^4X\to\Lambda^7X)=1820-16=1804$. By duality,

$$
\operatorname{rank}(\Psi:\Lambda^9X\to\Lambda^{12}X)=1804.
$$

The subspace $T\Lambda^2X$ has dimension 120 and lies in this image. Thus the condition

$$
Q=\Psi\tau\notin T\Lambda^2X
$$

is a nonempty linear-open condition on $\tau\in\Lambda^9X$. The condition $\tau A\ne0$ is another nonempty linear-open condition: any nonzero six-form has a nonzero product with some nine-form in dimension sixteen, as seen by extending a nonzero coordinate coefficient with nine complementary basis vectors. Equivalently, the same support estimate gives rank at least $\binom{10}{9}=10$ for $\tau\mapsto\tau A$. These two opens intersect, so choose one $\tau$ satisfying both.

## Hardest-map elimination

Set $\rho=0$. Suppose $J_4(\alpha,\beta,\gamma,c)=0$. The last row reads

$$
\Psi\alpha+\sigma\gamma+\tau c=0.
$$

Wedging by $\Psi$ gives $T\gamma+Qc=0$. Since $Q$ lies outside $T\Lambda^2X$, first $c=0$, and then injectivity of $T$ on $\Lambda^2X$ gives $\gamma=0$. Cubic exactness now gives $\alpha=\Psi b$ for some $b\in\Lambda^3X$.

The third row reduces to $\sigma\beta=0$, so $\beta=0$. The second row becomes $\sigma\Psi b=-Tb=0$, so $b\in\langle\Psi,a\rangle$. Therefore $\alpha$ is a scalar multiple of $A=\Psi a$. The first row, together with $\tau A\ne0$, kills that scalar. Hence all four components vanish, and $J_4$ is injective.

This proves the nonempty hardest-map open from exactly the stated rank-558 product premise. The leading row and the scalar term in the last row both matter: the first removes the residual product-kernel line, while the choice of $Q$ controls the additional scalar source.

## Symplectic representation check

For the proposed representation model, let $W$ be symplectic of dimension six, let $\omega_W\in\Lambda^2W$, and set

$$
C'=\tau+\omega_W\sigma+\omega_W^2\rho+\omega_W^3\Psi
\in\Lambda^9(W\oplus X).
$$

This is the full $\mathrm{Sp}(W)$-invariant coefficient family of this degree, since the invariant exterior powers of $W$ are generated by $\omega_W$. The primitive irreducibles $P^j$, $0\le j\le3$, have dimensions $1,6,14,14$ and Lefschetz string length $4-j$ beginning in degree $j$.

At core degree six, the map $C':\Lambda^6(W\oplus X)\to\Lambda^{15}(W\oplus X)$ has multiplicity maps exactly $J_4,J_3,J_2,J_1$:

| Primitive degree $j$ | Dimension of $P^j$ | Source multiplicity | Target multiplicity |
| --- | ---: | ---: | ---: |
| 0 | 1 | 9,949 | 16,384 |
| 1 | 6 | 4,944 | 9,948 |
| 2 | 14 | 1,940 | 4,928 |
| 3 | 14 | 560 | 1,820 |

Every target multiplicity exceeds the source multiplicity. Thus irreducible multiplicities impose no obstruction to an injective equivariant map. The weighted dimensions are $74,613=\binom{22}{6}$ and $170,544=\binom{22}{15}$, respectively, so all source and target components are accounted for.

The invariant pairing on $P^j$ has symmetry sign $(-1)^j$, inherited from the determinant pairing of the symplectic form. This does not force even rank for the displayed multiplicity maps. Top-wedge duality pairs core degree six with degree seven across the nonic multiplication, rather than producing an endomorphism of one central source space: the core dimension is 22 and $(22-9)/2=13/2$ is not an integer. The multiplicity matrices are rectangular between distinct spaces; adjointness determines the opposite-degree map but imposes no symmetric or alternating condition on a square matrix here.

This excludes a dimension or invariant-pairing parity obstruction from the symplectic representation alone. It does not identify the actual wedge-multiplication family with all equivariant matrices. Its remaining algebraic restriction is addressed above by the explicit coefficient conditions and the separate product-rank premise.

## Common coefficient and assembly boundary

Each $J_r$-injectivity condition is an open condition on the same actual affine coefficient space $\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X$. The first three are proved nonempty unconditionally relative to the accepted quintic and septic inputs. The fourth is proved nonempty from the rank-558 product premise and accepted cubic and septic inputs. Once that exact product premise is verified, their intersection is nonempty by irreducibility.

With the stated base strings and valid one-quadratic formality, this gives vanishing through total degree fifteen. For an actual nonic form on $25+16=41$ variables, duality gives vanishing above degree twenty-five, the closed window $[16,25]$. The representation model equivalently has a six-dimensional symplectic core factor, a free spectator, and shift nine; its validity as an assembly model remains an external premise.

A mathematical subreview independently checked the length-three product repair and the full rank-558-to-$J_4$ implication, including the support estimate, the rank 1,804 calculation, the two open conditions on $\tau$, and every row sign. The finite product witness and final assembly must receive their separate checks. All previously frozen dimension-35, dimension-37, and dimension-39 artifacts remain unchanged; no numerical probe or commit was performed here.
