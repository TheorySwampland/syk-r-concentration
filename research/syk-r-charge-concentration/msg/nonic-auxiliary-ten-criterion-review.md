# Nonic auxiliary ten criterion

Date: 2026-10-06. Contributor: Lacia. This note independently derives the low-degree criterion for the proposed ten-variable extension, checks its signs, and proves that genuine auxiliary exterior forms satisfying the entire criterion exist. It contributes an analytic proof and is not the independent replay of the separate numerical tuple. The one-quadratic formality and the stated base-string decomposition are external assembly premises, not proved here.

## Model and scope

Let $X$ have dimension ten, let $t$ have degree two, and put $R_r=\mathbb C[t]/(t^r)$. Consider the actual exterior forms

$$
\tau\in\Lambda^9X,\qquad \sigma\in\Lambda^7X,
\qquad \rho\in\Lambda^5X,\qquad \Psi\in\Lambda^3X
$$

and the degree-nine differential

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi.
$$

All four exterior degrees are odd, and $t$ is even, so $\delta^2=0$. There is no condition requiring these coefficient forms to be independent matrix entries; every map below is genuine multiplication by these exterior forms.

The prescribed shifted strings are

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1),
$$

possibly with multiplicities. A source of total degree $p$ on the string with shift $a$ has relative degree $d=p-a$ and space

$$
M_r^d=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X.
$$

Every source string begins in degree at least nine. For total degree $p\le12$, an incoming differential would start in degree $p-9\le3$, so there is no incoming term. Vanishing of cohomology in this range is exactly injectivity of the outgoing maps.

## Sign and full requirement

Write $x=\sum_i t^ix_i$, and set $(\eta_0,\eta_1,\eta_2,\eta_3)=(\tau,\sigma,\rho,\Psi)$. With coefficient forms acting on the left,

$$
(\delta x)_k=\sum_{i+j=k}\eta_j\wedge x_i,
$$

discarding powers $t^k$ with $k\ge r$ and exterior degrees outside $0,\ldots,10$. All displayed summands have the same sign. If the tensor convention places the base-string generator before the auxiliary factor, moving an odd $\eta_j$ past a base vector of degree $a+2i$ contributes the common sign $(-1)^a$. It is independent of $i,j$, so it does not change injectivity or introduce alternating signs between rows.

The complete list of relative source degrees required below total degree thirteen is:

| Shift $a$ | Length $r$ | Relative degree $d$ to check |
| --- | ---: | --- |
| 9 | 4 | $0,1,2,3$ |
| 10 | 4 | $0,1,2$ |
| 10 | 3 | $0,1,2$ |
| 11 | 3 | $0,1$ |
| 11 | 2 | $0,1$ |
| 12 | 2 | $0$ |
| 12 | 1 | $0$ |
| 13 | 1 | None |

Repeated $(r,d)$ pairs represent the same auxiliary map. In particular, the length-one string beginning in degree twelve requires $\tau\ne0$, while the length-one string beginning in degree thirteen contributes no source in the range under consideration.

## Four sufficient and necessary maps

For each fixed $r$, injectivity in the largest required relative degree implies injectivity in all smaller nonnegative relative degrees. Indeed, if $0\ne x\in M_r^d$ is killed and $d<D\le3$, choose a nonzero coefficient $x_i$ and an exterior monomial $u$ of degree $D-d$ with $x_i\wedge u\ne0$. Such a monomial exists since its final exterior degree is $D-2i\le3<10$. Then $x\wedge u\ne0$ but $\delta(x\wedge u)=(\delta x)\wedge u=0$, contradicting injectivity in degree $D$.

Consequently the full list above is equivalent to the following four injections:

$$
\begin{aligned}
J_1:&\quad \mathbb C\longrightarrow\Lambda^9X,
&c&\longmapsto c\tau;\\
J_2:&\quad X\longrightarrow\Lambda^{10}X\oplus t\Lambda^8X,
&x&\longmapsto(\tau\wedge x,\sigma\wedge x);\\
J_3:&\quad\Lambda^2X\oplus t\mathbb C\longrightarrow t\Lambda^9X\oplus t^2\Lambda^7X,
&(x,y)&\longmapsto(\sigma\wedge x+\tau y,\rho\wedge x+\sigma y);\\
J_4:&\quad\Lambda^3X\oplus tX\longrightarrow t\Lambda^{10}X\oplus t^2\Lambda^8X\oplus t^3\Lambda^6X,
&(x,y)&\longmapsto(\sigma\wedge x+\tau\wedge y,
\rho\wedge x+\sigma\wedge y,
\Psi\wedge x+\rho\wedge y).
\end{aligned}
$$

Their source and target dimensions are respectively $(1,10)$, $(10,46)$, $(46,130)$, and $(130,256)$. The hardest displayed map is exactly the degree-twelve map on the $(a,r)=(9,4)$ string. Its putative $t^0\Lambda^{12}X$ row is zero by dimension; the three surviving rows have the plus signs shown above.

## Analytic nonemptiness

All four injectivity conditions are Zariski-open conditions on the same irreducible affine parameter space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

It therefore suffices to prove each condition nonempty separately. The witnesses used to establish nonemptiness need not be the same tuple: the intersection of finitely many nonempty open subsets of $\mathcal P$ is nonempty. This proves the existence of one common tuple of actual exterior forms satisfying all four conditions.

### An injective seven-form in degree one

There exist $\sigma\in\Lambda^7X$ for which $\sigma\wedge-:X\to\Lambda^8X$ is injective. Here is an explicit dual construction without a generic-rank dependency. Choose a basis $e_0,\ldots,e_9$, its dual basis, and a volume covector. Let

$$
G=e^0\wedge e^1\wedge e^2
+e^3\wedge e^4\wedge e^5
+e^6\wedge e^7\wedge e^8
+e^0\wedge e^3\wedge e^9\in\Lambda^3X^*,
$$

and define $\sigma$ by $\iota_\sigma\mathrm{vol}=G$. The contraction map $v\mapsto\iota_vG$ is injective: the respective coordinate pairs

$$
12,02,01,45,35,34,78,68,67,03
$$

detect the ten coordinates of $v$ separately, each with a nonzero coefficient. Volume duality identifies this contraction with $v\mapsto\sigma\wedge v$, up to a fixed sign. Thus the latter map is injective. This property holds on a nonempty open subset of $\Lambda^7X$.

### Nonemptiness for the hardest map

Use the already accepted cubic GCW statement at $(N,q)=(10,3)$, whose scope is recorded in the [input guide](../input/README.md). It supplies a nonzero $\Psi\in\Lambda^3X$ satisfying

$$
\ker(\Psi\wedge-:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi.
$$

Indeed, degree three is outside the cubic closed window $[7/2,13/2]$, and its incoming image is exactly $\mathbb C\Psi$.

Set $\rho=0$. Choose $\sigma$ such that both

$$
\sigma\wedge-:X\to\Lambda^8X\text{ is injective},
\qquad \sigma\wedge\Psi\ne0
$$

hold. The first condition is the nonempty open just proved. The second is the complement of a proper hyperplane, because $\Lambda^7X\times\Lambda^3X\to\Lambda^{10}X$ is a perfect pairing and $\Psi\ne0$. These two opens intersect. The form $\tau$ is arbitrary for this witness.

If $J_4(x,y)=0$, its last row gives $x=c\Psi$. Its middle row gives $\sigma\wedge y=0$, hence $y=0$. Its first row then gives $c\sigma\wedge\Psi=0$, hence $c=0$. Thus $J_4$ is injective. This proves that its injectivity open is nonempty, even though this particular witness has $\rho=0$ and need not satisfy $J_3$.

### Nonemptiness for the length-three map

There exists a five-form $\rho$ such that

$$
\rho\wedge-:\Lambda^2X\to\Lambda^7X
$$

is injective. Besides following from accepted GCW at $(10,5)$, this fact has a short independent incidence proof. For any nonzero $a\in\Lambda^2X$, choose a basis putting it in the form

$$
a=e_0\wedge e_1+a',\qquad a'\in\Lambda^2W,\quad\dim W=8.
$$

The map $\rho\mapsto a\wedge\rho$ from $\Lambda^5X$ to $\Lambda^7X$ has rank at least $\binom85=56$: restrict to $\rho\in\Lambda^5W$ and project the image to $e_0\wedge e_1\wedge\Lambda^5W$. The resulting map is injective.

The incidence of pairs $([a],\rho)$ with $a\wedge\rho=0$ therefore has dimension at most

$$
\dim\mathbb P(\Lambda^2X)+\dim\Lambda^5X-56
=44+252-56=240<252.
$$

Its projection cannot fill $\Lambda^5X$. Thus some, and hence generically all, $\rho$ have no nonzero degree-two annihilator.

Fix such a $\rho$. Its image $\rho\wedge\Lambda^2X$ has dimension 45 inside the 120-dimensional $\Lambda^7X$, so choose $\sigma$ outside that image. Then the second row of $J_3$ alone is injective: $\rho\wedge x+\sigma y=0$ first forces $y=0$, and then forces $x=0$. The forms $\tau$ and $\Psi$ are arbitrary for this witness. Thus the injectivity open for $J_3$ is nonempty.

### Remaining map and intersection

The explicit seven-form above makes $J_2$ injective regardless of $\tau$. Any nonzero $\tau$ makes $J_1$ injective. Therefore all four injectivity opens in $\mathcal P$ are nonempty, and their common intersection is nonempty. Every tuple in that intersection satisfies every required injection in the full string table.

This analytic existence proof uses the accepted cubic result at $(10,3)$, elementary exterior duality, a small incidence estimate, and irreducibility of the actual coefficient space. It does not assume a numerical rank result or replace the exterior multiplication blocks by unrestricted matrices.

## Assembly boundary and review

Assuming the proposed one-quadratic formality identifies the corrected differential with this string model and the base cohomology has exactly the stated possible strings, the common tuple proves cohomological vanishing in every total degree at most twelve. For an actual nonic form in dimension $25+10=35$, top-wedge duality would then give vanishing above degree twenty-two as well, hence the closed-window conclusion at $(N,q)=(35,9)$. The validity of the formality and base-string premises remains a separate assembly check.

A separate mathematical subreview independently checked the reduction to four maps, the hardest-map witness with $\rho=0$, the seven-form injection, and the incidence proof for $\rho$. This note is a contribution to the analytic construction, so a further independent review of the assembled conclusion is appropriate. No earlier artifact or input was changed, and no numerical auxiliary replay was performed here.
