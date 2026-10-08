# A fourteen-variable auxiliary extension for the nonic window

Date: 2026-10-06. Status: complete analytic assembly submitted for a fresh independent review, with the separately reviewed product theorem as an explicit dependency. The parent supplied the block constructions. Lacia checked their full physical maps and signs, and `/root/higher_critical_probe/replay` performed a contributor-level criterion audit. The cubic-septic product theorem is the separate work of `/root/generic_obstruction`. These contributors are not uninvolved reviewers of this assembly. No numerical rank computation or old certificate replay is used.

## Statement and dependency

Import two separately source-bound statements:

* The [nonic seed and one-operator foundation](nonic-seed-bridge.md), SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`, supplies a strong nonic $D$ on dimension 25, an actual quadratic $L$ of depth three, and the exact cohomology model for coefficients polynomial in $L$.
* The [cubic-septic product theorem](cubic-septic-product-fourteen.md), SHA-256 `4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119`, supplies a nonempty open of actual pairs $(\Psi,\sigma)\in\Lambda^3X\times\Lambda^7X$ on dimension fourteen such that $(\Psi\sigma):\Lambda^2X\to\Lambda^{12}X$ is an isomorphism. Its proof and fresh review remain separate from this assembly.

There exist actual forms $\tau\in\Lambda^9X$, $\sigma\in\Lambda^7X$, $\rho\in\Lambda^5X$, and $\Psi\in\Lambda^3X$ on a fourteen-dimensional auxiliary space $X$ for which the actual nonic form

$$
\boxed{C=D+\tau+L\sigma+L^2\rho+L^3\Psi}
$$

has

$$
\boxed{\operatorname{supp}H_C\subseteq[15,24].}
$$

Consequently GCW, and hence the accepted RC statement, holds at $(q,N)=(9,39)$ on a nonempty full coefficient open. No conclusion at dimension 38, no strongness of this output, and no all-dimensional theorem is asserted. Promotion requires both the separate product theorem and this complete assembly to pass fresh review.

## Exact model and maximal map

The foundation gives the eight possible old string types

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

On a string $R_r\otimes\Lambda X$, where $R_r=\mathbb C[t]/(t^r)$, $|t|=2$, and the bottom is shifted by $a$, the exact differential is multiplication by

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi
$$

up to the common nonzero sign $(-1)^a$. The sign is common because every old degree in the string has parity $a$. All auxiliary coefficients below are placed on the left of their inputs, so no unrecorded permutation of odd forms occurs.

For physical degree $p\le14$, the incoming source degree $p-9\le5$ is below every old bottom. Thus low-degree vanishing is equivalent to injectivity in the exact model. The largest offsets $d=p-a$ that need checking are $2,3,4,5$ for lengths $1,2,3,4$, respectively. Injectivity at each of these maximal offsets implies it at every lower nonnegative offset: right-wedge a nonzero component of a hypothetical kernel vector with a suitable auxiliary monomial to reach the maximal offset. The resulting exterior degree is at most five, less than fourteen, and different $t$ components cannot cancel.

The complete maximal maps are

$$
\begin{aligned}
T_1:\Lambda^2X&\longrightarrow\Lambda^{11}X,
&\alpha&\longmapsto\tau\alpha,\\
T_2:\Lambda^3X\oplus tX
&\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X,
&(\alpha,\beta)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta),\\
T_3:\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbb C
&\longrightarrow\Lambda^{13}X\oplus t\Lambda^{11}X\oplus t^2\Lambda^9X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta+\tau\gamma),\\
T_4:\Lambda^5X\oplus t\Lambda^3X\oplus t^2X
&\longrightarrow\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X\oplus t^3\Lambda^8X,
&(\alpha,\beta,\gamma)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta+\tau\gamma,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
$$

The respective domain and target dimensions are $91\to364$, $378\to1092$, $1093\to2380$, and $2380\to4096$. These are dimension counts, not computed matrix ranks. In particular, the first exterior row of each of $T_3$ and $T_4$ is retained even though the injectivity proofs below use their remaining rows.

Each injectivity condition is an open subset of the same irreducible affine coefficient space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

Separate witnesses proving these opens nonempty suffice for a simultaneous tuple by finite open intersection.

## Generic map and product condition

The accepted [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) applies at equality $N=q+2p+1$ to the following four pairs on dimension fourteen:

$$
\begin{array}{c|c|c}
q&p&\text{generic injective map}\\\hline
9&2&\tau:\Lambda^2X\to\Lambda^{11}X\\
7&3&\sigma:\Lambda^3X\to\Lambda^{10}X\\
5&4&\rho:\Lambda^4X\to\Lambda^9X\\
11&1&\xi:X\to\Lambda^{12}X.
\end{array}
$$

Every source degree is less than its coefficient degree, as required by that theorem.

The accepted [cubic concentration theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) at dimension fourteen gives

$$
\ker(\Psi:\Lambda^5X\to\Lambda^8X)=\Psi\Lambda^2X.
$$

Indeed the closed cubic window is $[6,8]$, so degree five has no cohomology, while its actual incoming source has degree two. The incoming image is explicitly retained.

Intersect the cubic open and the independent septic injection open with the product-isomorphism open from the separate theorem in the full irreducible pair space. This supplies one actual pair $(\Psi,\sigma)$ satisfying all three conditions. In addition, product injection on $\Lambda^2X$ implies injection on $X$: if $(\Psi\sigma)x=0$ for some nonzero $x$, wedge $x$ with a linearly independent vector to obtain a nonzero quadratic in its kernel, a contradiction.

## Nonemptiness for lengths one and two

For $T_1$, use a nine-form $\tau$ whose degree-two map is injective.

For $T_2$, fix a symplectic quadratic $\omega\in\Lambda^2X$ and set

$$
\tau=\sigma\omega.
$$

Choose $\sigma$ simultaneously satisfying

$$
\sigma:\Lambda^3X\hookrightarrow\Lambda^{10}X,
\qquad
\sigma\omega^2:X\hookrightarrow\Lambda^{12}X.
$$

These are two nonempty opens in $\Lambda^7X$. The first follows from the generic injection theorem. For the second, ordinary symplectic Lefschetz theory makes

$$
\omega^2:\Lambda^7X\twoheadrightarrow\Lambda^{11}X
$$

surjective. Its dual is the injective Lefschetz map $\omega^2:\Lambda^3X\to\Lambda^7X$. The nonempty open of eleven-forms $\xi$ with $\xi:X\to\Lambda^{12}X$ injective therefore has a nonempty inverse image in the seven-form space. Intersecting gives the required $\sigma$.

If $T_2(\alpha,\beta)=0$, its second equation is $\sigma(\alpha+\omega\beta)=0$, so $\alpha=-\omega\beta$. Its first equation becomes

$$
\tau\alpha=-\sigma\omega^2\beta=0.
$$

The product injection forces $\beta=0$, hence $\alpha=0$. This establishes a genuine witness inside the unrestricted coefficient space; the relation $\tau=\sigma\omega$ is used only to prove this particular open is nonempty.

## Nonemptiness for length three

Set $\sigma=0$ and choose $\rho:\Lambda^4X\to\Lambda^9X$ injective. Its image has dimension $\binom{14}{4}=1001$, strictly smaller than $\dim\Lambda^9X=2002$. Thus nine-forms outside $\rho\Lambda^4X$ form a nonempty open. Intersect this open with the independent nonempty open of $\tau$ for which $\tau:\Lambda^2X\to\Lambda^{11}X$ is injective.

For this choice, the last equation of $T_3=0$ is

$$
\rho\alpha+\tau\gamma=0.
$$

The exclusion $\tau\notin\rho\Lambda^4X$ forces $\gamma=0$, then $\alpha=0$. The middle equation $\tau\beta=0$ forces $\beta=0$. The first row is present but not needed. This proves the length-three open is nonempty.

## Nonemptiness for length four

Set $\rho=0$ and use a pair $(\Psi,\sigma)$ satisfying the product, cubic-kernel, and septic-injection conditions above. The coefficient $\tau$ is arbitrary.

Suppose $T_4(\alpha,\beta,\gamma)=0$. Its last equation is

$$
\Psi\alpha+\sigma\gamma=0.
$$

Left multiplication by $\Psi$ gives $(\Psi\sigma)\gamma=0$, because $\Psi^2=0$. Product injection on $X$ implies $\gamma=0$. The cubic kernel identity then gives $\alpha=\Psi a$ for some $a\in\Lambda^2X$.

The third equation now reads $\sigma\beta=0$, so septic injectivity forces $\beta=0$. The second reads $\sigma\Psi a=0$. Since $\sigma\Psi=-\Psi\sigma$, product injection on $\Lambda^2X$ gives $a=0$, and therefore $\alpha=0$. Thus this maximal map is injective. Its first row $\tau\alpha$ is again retained but is unnecessary for the argument.

## Simultaneous tuple and physical conclusion

The four maximal-map injectivity opens are nonempty subsets of $\mathcal P$. Their intersection is nonempty by irreducibility. In particular, the unrelated choices $\rho=0$, $\sigma=0$, or $\tau=\sigma\omega$ used to establish separate nonemptiness statements are not imposed simultaneously.

For any tuple in the intersection, every old string has injective differential in all physical degrees $p\le14$. There are no incoming maps in that range. The exact one-operator model therefore gives $H_C^p=0$ there. Perfect exterior duality for the actual nonic differential on dimension 39 gives the complementary vanishing in every degree $p\ge25$. The remaining support is exactly contained in the claimed closed window $[15,24]$.

These finitely many cohomology vanishings are open in the full actual nonic coefficient space, so existence in the displayed family supplies a nonempty full generic open. The accepted GCW-to-RC implication then proves RC at this fixed parameter pair. Neither the separate product theorem nor the four block calculations alone would suffice without the old-string and exact-model premises, which remain explicitly imported and source-bound.
