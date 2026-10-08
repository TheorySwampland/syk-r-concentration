# Nonic sixteen-variable extension review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`). Verdict: **PASS for the complete analytic assembly and the fixed GCW/RC conclusion at $(q,N)=(9,41)$**, bound to source SHA-256 `eb84d30838df1223a8ec1e510d28169315fc2e2f6fc697309c3f49a7ef5cd12e`.

The actual cubic-septic product has the claimed exact rank 558, with an independent bounded reconstruction and replay retained separately. All four auxiliary injectivity conditions have nonempty opens in the same full coefficient space. Their intersection, the accepted nonic seed, and the exact model for one common quadratic produce an actual nonic form on dimension 41 with cohomology supported in $[16,25]$. This proves generic GCW and fixed RC there. No correction to the frozen assembly source is required.

## Source and independence

| Artifact | SHA-256 |
| --- | --- |
| [Complete assembly](nonic-auxiliary-sixteen-progress.md) | `eb84d30838df1223a8ec1e510d28169315fc2e2f6fc697309c3f49a7ef5cd12e` |
| [Contributing criterion](nonic-auxiliary-sixteen-criterion-progress.md) | `e4343d146e5c622b00ef90317844c48d09e4d26e5492d5441b602aa3023e6290` |
| [Contributing length-three check](nonic-auxiliary-sixteen-length-three-review.md) | `fe05a308b53a4f41c98848054c1cdd027612fd940fe2a1ea4f34706f3bf5338f` |
| [Product source](cubic-septic-product-sixteen.md) | `78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53` |
| [Complete independent product review](cubic-septic-product-sixteen-review.md) | `c66ffb056aa6726639bcaf6f6dd2145990981952516d1365e17a164ac0b6177b` |
| [Nonic seed and one-operator foundation](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| [Complete foundation review](nonic-seed-bridge-review.md) | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |

The reviewer did not participate in the new product construction or the dimension-41 derivation. The complete assembly was first read after the author's READY message and hash freeze. Both contributing notes were read in full but are not counted as fresh whole-source reviews. A separate uninvolved component checker, `/root/critical_pfaffian/q9_schur_criterion`, checked the new strings, maps, signs, support estimate, coefficient choices, and kernel eliminations at the same frozen hash; the present review independently covers the entire proof and its dependencies.

The new product certificate was reconstructed from its actual integer coefficient rule before the author's generator was read. The retained independent verifier forms the signed product coefficient by coefficient and computes the principal minor by Pfaffian elimination, without importing or executing the author's generator. Its complete review binds the generator, JSON, independent code, and independent output. The decisive values are

$$
\operatorname{Pf}(B_{0:557})\equiv58540,
\qquad
\det(B_{0:557})\equiv52258\ne0\pmod{65521}.
$$

The universal alternating radical argument gives rank at most 558, and the nonzero integer minor gives rank at least 558 over $\mathbb Q$. Thus the product premise is exact, and its nonempty open is in the full cubic-septic pair space. The specific integer witness is not required to satisfy the additional generic coefficient conditions.

Only that new bounded product certificate was replayed. No historical certificate, no 9949-dimensional auxiliary matrix, and no physical nonic matrix was constructed or replayed. Other verification consisted of complete source readings, current hash checks, and small integer checks of binomial dimensions and string types. No accepted source, aggregate record, or commit was changed.

## Accepted premise

The unchanged foundation and its full acceptance review supply one actual strong nonic $D$ on a 25-dimensional space $V$ and one actual rank-24 quadratic $L$ satisfying

$$
\operatorname{supp}H_D\subseteq[9,16],\qquad
L^3:H_D^9\hookrightarrow H_D^{15},\quad
L^2:H_D^{10}\hookrightarrow H_D^{14},\quad
L:H_D^{11}\hookrightarrow H_D^{13}.
$$

The complete nonic strong alphabet is at dimensions $9,13,17,21,25$; the independently certified strong-21 result supplies its formerly missing member. Every four-variable step obeys the accepted depth cutoff $2+2\cdot3=8=q-1$. The foundation's full review already checks that alphabet, all seed dependencies, and the weighted-cone argument. Those accepted certificates are imported without replay.

Depth three puts every homogeneous $L$-string center at least twelve. Exterior duality takes center $c$ to $25-c$, so every center is twelve or thirteen. Together with support $[9,16]$, this gives exactly the following possible strings and the complete range needed at dimension 41:

| Bottom $a$ | Length $r$ | Required offsets $d=p-a$ for $p\le15$ |
| ---: | ---: | --- |
| 9 | 4 | $0,1,2,3,4,5,6$ |
| 10 | 4 | $0,1,2,3,4,5$ |
| 10 | 3 | $0,1,2,3,4,5$ |
| 11 | 3 | $0,1,2,3,4$ |
| 11 | 2 | $0,1,2,3,4$ |
| 12 | 2 | $0,1,2,3$ |
| 12 | 1 | $0,1,2,3$ |
| 13 | 1 | $0,1,2$ |

Thus the maximal offsets for lengths one through four are $3,4,5,6$. Every relevant incoming source has physical degree at most $15-9=6$, below the model's smallest old bottom nine.

The exact one-operator theorem applies to

$$
C=D+\tau+L\sigma+L^2\rho+L^3\Psi
$$

because each auxiliary coefficient has positive odd degree and every old coefficient is a power of the same even operator. Its graded $\mathbb C[t]$-linear free-resolution zigzag, followed by the finite auxiliary-degree filtration, gives the exact cohomology model, not just a first page. On a string $\mathbb C[t]/(t^r)$ shifted by $a$, the new differential is multiplication by

$$
\tau+t\sigma+t^2\rho+t^3\Psi
$$

times the common sign $(-1)^a$. Since all old degrees on that string have the same parity, no relative row sign is lost. No assumption about an $L$-linear contraction or vanishing of uncomputed higher terms is needed.

## Complete map and shadow

In relative degree $d$, the source is $\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X$. Expanding the displayed differential with coefficients on the left gives every row in the source's four maps. In particular, the length-four source includes its scalar $t^3\mathbb C$ term, and the last row includes $\tau\zeta$. The leading rows of the length-three and length-four maps also remain present.

The dimensions independently recompute to

| Length | Source dimension | Target dimension |
| ---: | ---: | ---: |
| 1 | 560 | 1820 |
| 2 | 1940 | 4928 |
| 3 | 4944 | 9948 |
| 4 | 9949 | 16384 |

The shadow argument is valid for these truncated polynomial modules. Given a nonzero homogeneous lower-offset kernel element, select a nonzero coefficient in one $t$ power and right-wedge by an auxiliary monomial of the degree difference to the maximal offset. A suitable choice preserves that coefficient: its final exterior degree is at most six, strictly less than sixteen. Associativity preserves the kernel equation. Components in different $t$ powers cannot cancel. Thus maximal-offset injection kills all lower offsets in the table.

## Auxiliary input and its scope

The [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-generator-gap-review.md), SHA-256 `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be`, were read in full. All three uses have $p<q$ and satisfy the theorem exactly at $16=q+2p+1$:

$$
(q,p)=(9,3),\quad(7,4),\quad(11,2).
$$

They supply the required nonempty full coefficient opens for $\tau$, $\sigma$, and the auxiliary eleven-form $\xi$.

The accepted [cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), unchanged SHA-256 `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c`, has support $[7,9]$ at dimension sixteen. Exactness below seven gives

$$
\ker\mu_\Psi|_{\Lambda^3}=\mathbb C\Psi,
\qquad
\ker\mu_\Psi|_{\Lambda^6}=\Psi\Lambda^3X,
\qquad
\ker\mu_\Psi|_{\Lambda^4}=\Psi X.
$$

Degree-one injection makes $\dim\Psi X=16$, so the degree-four rank is $\binom{16}{4}-16=1804$. Top duality identifies that rank with the degree-nine rank. These are boundary-space identities in degrees three, four, and six; no false injection assertion in those degrees is made.

The quintic use is independently covered by accepted GCW at $(q,N)=(5,16)$, with support $[6,10]$. It can also be deduced without any new finite premise from the accepted [alphabet and first-gap theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md), SHA-256 `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8`, and its [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md), SHA-256 `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4`. Both were read completely. At $q=5$ its required strong alphabet is exactly dimensions nine and thirteen, supplied by the accepted inverse-four-form and adjacent endpoints; there is no missing interior member. The first-gap theorem therefore gives dimension sixteen unconditionally in this specialization.

Consequently a good quintic has $\ker\mu_\rho|_{\Lambda^5}=\mathbb C\rho$, has injective multiplication on $\Lambda^2X$, and by duality has surjective multiplication $\Lambda^9X\to\Lambda^{14}X$. No nonic conclusion under review is used to justify this quintic input.

## Length one and length two

For length one, the accepted degree-three injection for a nine-form directly supplies the required map.

For length two, fix a symplectic quadratic $\omega$ and set $\tau=\sigma\omega$. Lefschetz gives $\omega^3:\Lambda^5X\to\Lambda^{11}X$ as an isomorphism. Factoring through $\Lambda^7X$ proves that $\omega^2:\Lambda^7X\to\Lambda^{11}X$ is onto. Pulling back the nonempty eleven-form injection open along this surjective linear map gives a nonempty open of septics satisfying injection of $\sigma\omega^2$ on $\Lambda^2X$. It intersects the independent open where $\sigma$ injects on $\Lambda^4X$.

For a pair in that intersection, the second kernel row gives $\alpha=-\omega\beta$. The first becomes $-\sigma\omega^2\beta=0$, hence $\beta=\alpha=0$. This proves nonemptiness of the full length-two rank open. The special relation between $\tau$ and $\sigma$ is used only for this one witness.

## Length three

Fix a good quintic $\rho$. Its degree-nine multiplication surjects onto $\Lambda^{14}X$, so an actual nine-form $\tau$ can be chosen with $\rho\tau=\omega^7$ for a symplectic $\omega$. Lefschetz makes $\omega^7:X\to\Lambda^{15}X$ an isomorphism. Thus the polynomial product determinant is nonzero somewhere in the full $(\rho,\tau)$ space.

This product open, the good-quintic open, and the degree-three-injective nine-form open are nonempty opens in the same irreducible pair space. Their intersection supplies one actual pair. It is not necessary, and is not asserted, that a particular lift in the original equation already satisfies nine-form injection.

Set $\sigma=0$. In a length-three kernel vector, left multiplication of the last row $\rho\alpha+\tau\gamma=0$ by $\rho$ gives $(\rho\tau)\gamma=0$, so $\gamma=0$. Quintic exactness gives $\alpha=c\rho$. The first row becomes $c\tau\rho=-c\rho\tau=0$, so $c=0$ because the product form is nonzero. The middle row is $\tau\beta=0$, which kills $\beta$. This checks all three rows and the sign of interchanging the two odd coefficients.

## Support estimate and length four

Choose a cubic-septic pair in the intersection of the full maximum-product-rank open, the accepted cubic-GCW open, and the septic degree-four injection open. These independent opens are all nonempty in the same irreducible pair space.

Write $T=\Psi\sigma$. Its cubic kernel has dimension two and contains $\Psi$. Multiplication by $T$ on $\Lambda^2X$ must be injective: if a nonzero bivector $b$ were killed, all of $bX$ would lie in that two-dimensional kernel. In a Darboux basis $b=x_0x_1+b'$ with $b'\in\Lambda^2W$, $\dim W=14$, restriction to $W$ and projection to $x_0x_1W$ prove $\dim bX\ge14$. This contradiction applies to every nonzero bivector, including those of higher rank. Hence $\dim T\Lambda^2X=120$.

Take $a$ independent of $\Psi$ with $\ker T|_{\Lambda^3}=\langle\Psi,a\rangle$. The cubic kernel identity gives $A=\Psi a\ne0$. The image of $\tau\mapsto\Psi\tau$ has dimension 1804 and contains the 120-dimensional subspace $T\Lambda^2X$. Thus

$$
\Psi\tau\notin T\Lambda^2X
$$

excludes a proper linear subspace of the nine-form space. Independently, $\tau A\ne0$ is a nonempty open: a nonzero coordinate coefficient of $A$ can be multiplied by a disjoint nine-element coordinate volume, with a nonzero resulting fifteen-coordinate coefficient. These two opens intersect for the already fixed pair $(\Psi,\sigma)$.

Set $\rho=0$ and take such a $\tau$. For a length-four kernel vector, wedging its last row by $\Psi$ gives

$$
T\gamma+(\Psi\tau)\zeta=0.
$$

The first choice of $\tau$ forces $\zeta=0$, and quadratic-source injection of $T$ forces $\gamma=0$. Cubic exactness in degree six then gives $\alpha=\Psi b$. The third row gives $\sigma\beta=0$, hence $\beta=0$ by septic injection. The second row is $\sigma\Psi b=-Tb=0$, hence $b=u\Psi+va$ and $\alpha=vA$. The first row $v\tau A=0$ forces $v=0$ by the second choice of $\tau$. Every source component vanishes.

The two distinct nine-form conditions are both necessary to this argument: one removes the new scalar source, and the other repairs the remaining product-kernel direction. The proof correctly uses corank two rather than assuming an invertible alternating cubic product map.

## Common tuple and physical conclusion

Every maximal-map injection condition is the nonvanishing of some maximal minor in the same affine parameter space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

The four arguments prove these opens separately nonempty. Irreducibility gives a simultaneous tuple. Special choices such as $\sigma=0$ and $\rho=0$, used in different nonemptiness witnesses, are not imposed simultaneously on that tuple.

For the actual $C=D+\tau+L\sigma+L^2\rho+L^3\Psi$, the exact model, complete string table, shadow argument, and absence of incoming terms give $H_C^p=0$ for all $p\le15$. Actual exterior duality in dimension 41 gives vanishing for all $p\ge26$. The resulting support is contained in $[16,25]$, exactly the integer closed window $|2p-41|\le9$.

For each forbidden degree, vanishing is open in the full nonic coefficient space because $h_C^p=\binom{41}{p}-r_{p-9}(C)-r_p(C)$ is upper semicontinuous. The actual witness lies in the intersection of all those finitely many opens. Thus the construction proves generic GCW in the full coefficient space, not merely a statement inside the structured family.

The unchanged [baseline](../input/conjectures.baseline.tex), SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`, supplies the exact duality and fixed GCW-to-RC implication. Here the zero-index residue is seven, with permitted endpoints sixteen and twenty-five. Every nonzero-index residue has its unique center in degrees seventeen through twenty-four; Euler--Poincare gives the required multiplicity $|\chi_a(41,9)|$. Endpoint multiplicities in the omitted residue are not determined.

## Symmetry and final scope

For a six-dimensional symplectic space $W$, the primitive degrees $j=0,1,2,3$ have dimensions $1,6,14,14$ and quadratic string lengths $4-j$. At degree six of $\Lambda(W\oplus X)$, the actual invariant form $\tau+\omega\sigma+\omega^2\rho+\omega^3\Psi$ gives exactly the four maps already checked. Their weighted dimensions are

$$
9949+6(4944)+14(1940)+14(560)=74613=\binom{22}{6},
$$

$$
16384+6(9948)+14(4928)+14(1820)=170544=\binom{22}{15}.
$$

Thus no representation component is omitted. Exterior duality identifies the target with degree seven, not with the degree-six source. The rectangular multiplicity maps have no square alternating-block parity condition. This symmetry observation is correctly used only to exclude that proposed obstruction; the actual coefficient arguments establish injectivity.

The review accepts exactly the new fixed-parameter conclusions GCW and RC at $(9,41)$, together with the separately reviewed product rank. It supplies neither dimension 40 nor strongness of the output, and it does not settle universal RC. All original source and certificate hashes remain unchanged.
