# Cubic-septic product review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in the construction. **Pass** for the complete [product source](cubic-septic-product-fourteen.md), including its uniform source-degree-one and source-degree-two extension. This review binds SHA-256 `4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119`. No source correction is required. The proof gives actual product existence and a nonempty determinant open, without a matrix-rank computation or a computed coefficient certificate. It does not establish a new nonic RC range.

The source was read in full. The precise accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) was checked for the stated dimensions, degrees, and full coefficient-space quantifier. Its finite certificates were not replayed. The nearby upstream product records named in the source were also read and compared with the claimed result.

## Contraction duality and the explicit cubic

For $\pi=\alpha\wedge\beta$ and $\ell\in X^*$,
\[
\ell(\iota_\pi\Psi)=\iota_\ell\iota_\beta\iota_\alpha\Psi
=\iota_\beta\iota_\alpha\iota_\ell\Psi
=\pi(\iota_\ell\Psi).
\]
Moving the single contraction past the other two gives positive sign. Thus the dual of $c_\Psi:\Lambda^2X^*\to X$ is exactly $\ell\mapsto\iota_\ell\Psi$, with the stated source and target degrees. Surjectivity of the former is equivalent to injectivity of the latter.

For the fourteen-variable witness, contraction of $e_{123}+e_{345}+e_{567}$ by $e_1^*,\ldots,e_7^*$ gives the seven two-vectors printed in the source. Each has a coordinate coefficient not appearing in any of the other six. They are therefore independent. The analogous contractions of the $F$-part lie in the disjoint space $\Lambda^2F$, so all fourteen contractions are independent. The displayed $\Psi_0$ is consequently concise.

The covariant form $\pi_0=\sum_i e_i^*f_i^*$ is nondegenerate. Each of its contraction terms requires one $E$ and one $F$ input, so it kills every pure-$E$ and pure-$F$ monomial in $\Psi_0$. This verifies the required pair $c_{\Psi_0}(\pi_0)=0$ with both conciseness and nondegeneracy, without requiring $\Psi_0$ itself to satisfy generic cubic concentration.

## Rational section and dominance

Choose a coordinate subspace $A\subset\Lambda^2X^*$ on which $c_{\Psi_0}$ is an isomorphism onto $X$, and a coordinate complement $B$. Such a choice follows from the established surjectivity; its defining minor has nonzero value at $\Psi_0$. Writing $\pi_0=a_0+b_0$, the formula
\[
\pi(\Psi)=b_0-(c_\Psi|_A)^{-1}c_\Psi(b_0)
\]
is a regular rational expression on the open where this minor is nonzero. Its contraction is zero identically. At $\Psi_0$, the relation $c_{\Psi_0}(a_0+b_0)=0$ makes the second term equal to $a_0$, so the section returns $\pi_0$.

The Pfaffian of this section is a rational function with nonzero value at $\Psi_0$. Requiring its numerator and the chosen minor to be nonzero therefore defines a nonempty Zariski-open subset of the full cubic coefficient space. Every cubic there has the desired nondegenerate annihilating two-form. No assumption about a fixed primitive subspace meeting a generic cubic open is needed.

The incidence explanation agrees with this explicit section. Its defining map has derivative
\[
(\delta\Psi,\delta\pi)\longmapsto
\iota_{\pi_0}\delta\Psi+\iota_{\delta\pi}\Psi_0.
\]
The second term is surjective, making the incidence smooth of the expected codimension at the displayed pair. It also allows every $\delta\Psi$ to be lifted to a tangent vector of the incidence by choosing $\delta\pi$. Hence the projection is dominant. Formula (5) in the source proves the stronger local-section statement directly and avoids any ambiguity about projection images or genericity.

## Exactness and the two Lefschetz uses

The accepted cubic theorem supplies a nonempty open in the full affine space $\Lambda^3X$ on which $H_\Psi^d=0$ whenever $|2d-N|>3$. At $N=14,d=10$, this is $6>3$. Since the primitive-admitting locus just constructed is another nonempty open in that same irreducible affine space, their intersection is nonempty.

For a pair $(\Psi,\pi)$ from this intersection, take the symplectically paired bivector $\omega$ with $L=\omega\wedge-$ and $\Lambda=\iota_\pi$. The equation $\Lambda\Psi=0$ is precisely primitivity of the cubic. Its primitive Lefschetz string in symplectic half-dimension seven ends before exponent five:
\[
L^{7-3+1}\Psi=L^5\Psi=0.
\]
Because $\deg\omega^5=10$ is even, this is the cycle equation $\Psi\omega^5=0$. Vanishing of $H_\Psi^{10}$ then says exactly that this element is in the image of
\[
d_\Psi:\Lambda^7X\longrightarrow\Lambda^{10}X.
\]
Thus there is an actual seven-form $\sigma$ with $\Psi\sigma=\omega^5$. No quotient identity or scalar pairing is substituted for this literal exterior equality.

The distinct Lefschetz statement in source degree two is
\[
L^{7-2}=L^5:\Lambda^2X\xrightarrow{\sim}\Lambda^{12}X.
\]
It is the ordinary complementary-degree isomorphism, and both spaces have dimension $91$. The same power consequently annihilates the primitive cubic while giving the claimed invertible quadratic-source product map. These two roles are compatible and use different primitive degrees.

A simultaneous linear change of variables transports the resulting nondegenerate $\omega$ to any prescribed standard symplectic bivector. This preserves the product identity and the isomorphism. It does not supply an explicit coefficient list for $\sigma$, and the source makes no such claim.

## Boundary-map identification

The exact boundary used to produce the factorization is $d_\Psi:\Lambda^7X\to\Lambda^{10}X$, not the final $91$-dimensional map. The latter is multiplication by the even ten-form $\Psi\sigma$ on $\Lambda^2X$.

There is also an associated boundary-space isomorphism, which can be checked directly from the proved identity. Put $B_\Psi^r=\Psi\Lambda^{r-3}X$. Then multiplication by $\sigma$ gives
\[
\sigma:B_\Psi^5\xrightarrow{\sim}B_\Psi^{12}=\Lambda^{12}X.
\]
Indeed, for $u\in\Lambda^2X$,
\[
\sigma(\Psi u)=-\Psi\sigma u=-\omega^5u.
\]
The last map is an isomorphism. It also proves that $u\mapsto\Psi u$ is injective, so $\dim B_\Psi^5=91$, and that the target boundary space is all of $\Lambda^{12}X$. This verifies the degree and sign of the actual boundary consequence without importing an additional rank calculation.

## Full-space open and field scope

The product-map entries are bilinear exterior polynomials in $\Psi$ and $\sigma$, with integer coefficients in fixed exterior bases. The existence proof therefore makes its determinant a nonzero polynomial on the full affine pair space. Its nonvanishing locus is a nonempty open. Intersecting it with any product $U_3\times U_7$ of independently established nonempty coefficient opens is valid by irreducibility.

For the particular concentration example, the accepted cubic theorem supplies $U_3$. The accepted [range through $3q$](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-concentration-through-3q.tex), at $q=7,N=14$, supplies a septic concentration open. This second theorem is not needed to produce the factorization; it is used only to impose the additional septic condition on a pair in the full determinant open. The source correctly does not claim that an arbitrary boundary solution $\sigma$ was already generic, or that the later open intersection stays inside the fixed-$\omega^5$ factorization locus.

A nonzero polynomial over $\mathbb Q$ cannot vanish on all rational tuples, so rational pairs with the determinant property exist. Clearing denominators in the two factors scales this determinant by a nonzero scalar and gives integer pairs. These are existence statements for the nonvanishing property. They are not an explicit integer certificate or a claim that denominator clearing preserves a chosen normalized equality to a fixed $\omega^5$. No prescribed positive-characteristic conclusion is obtained from the characteristic-zero proof.

## Uniform primitive witness

The additional blocks in the uniform argument were checked individually. For half-dimension three, the two disjoint volume forms have independent contractions. For half-dimension five, the $E$-part $e_1(e_{23}+e_{45})$ has independent contractions, and so does the separate $F$-part.

For half-dimension four, the eight contractions of
\[
e_{123}+f_{123}+e_1e_4f_2+f_1f_4e_2
\]
in the source's order are
\[
e_{23}+e_4f_2,\quad -e_{13}+f_1f_4,\quad
f_{23}+f_4e_2,\quad -f_{13}+e_1e_4,\quad
e_{12},\quad f_{12},\quad -e_1f_2,\quad -f_1e_2.
\]
Each has the unique coordinate coefficient identified in the source, so they are independent. Every monomial in each of the three blocks avoids simultaneous $e_i,f_i$ factors, proving primitivity for the standard symplectic contraction.

Orthogonal symplectic sums preserve primitivity. They preserve conciseness because contractions from different blocks lie in distinct summands of the exterior square, so their images cannot cancel. Every integer $m\ge3$ is a sum of $3,4,5$, yielding the claimed concise primitive witnesses in every half-dimension in that range. The same rational-section construction therefore gives a nonempty full-space primitive-admitting cubic open in all those dimensions.

## Uniform product range

Let $N=2m$ and $p\in\{1,2\}$, with $N>4p+3$. The intended product has degree $d=N-2p$, and the other factor has degree $d-3=N-2p-3$, as stated.

For $p=2$, choose a cubic in the intersection of the primitive-admitting open and the accepted concentration open. Primitivity gives $L^{m-2}\Psi=0$. The condition $N>11$ gives
\[
2(N-4)-N=N-8>3,
\]
so $H_\Psi^{N-4}=0$. Hence $\omega^{m-2}$ is a boundary $\Psi\sigma_{N-7}$, and $L^{m-2}:\Lambda^2X\to\Lambda^{N-2}X$ is an isomorphism. This proves the stated assertion for every even $N\ge12$.

For $p=1$, no primitive condition is needed: $\Psi\omega^{m-1}$ has degree $N+1$ and is automatically zero. When $N>7$, concentration gives $H_\Psi^{N-2}=0$ because $N-4>3$. Thus $\omega^{m-1}=\Psi\sigma_{N-5}$, and $L^{m-1}:\Lambda^1X\to\Lambda^{N-1}X$ is an isomorphism. This proves the stated assertion for every even $N\ge8$. The determinant-open conclusion follows in both cases from the actual product existence. No failure claim is inferred outside these sufficient ranges.

A nonzero product with an odd cubic factor always annihilates that cubic. A nonzero cubic can be multiplied to a nonzero form in any source degree from three through $N$, by completing one nonzero coordinate monomial. Thus the proposed mechanism cannot give injectivity in source degree at least three. The source retains this restriction.

## Provenance and acceptance boundary

The nearby [sextic witness](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/even-sextic-fourth-injectivity-fourteen-witness.md) proves a different degree-four isomorphism for an even sextic. The [complementary-kernel product identity](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/uniform-quadratic-complement-kernel-product.md) concerns common linear annihilators, and the [split-product source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-ample-products.md) concerns a commutative squarefree quotient. Reading those complete records confirms the distinctions asserted here. The bounded search disclosure is not a literature-novelty theorem and is not needed for the proof.

The accepted new conclusion is the actual cubic-septic product on fourteen variables, the nonempty full pair determinant open, and its two stated uniform source-degree extensions. The product theorem alone supplies neither the remaining auxiliary maps nor their required same-coefficient assembly for a nonic construction. The frozen source passes at exactly that scope.
