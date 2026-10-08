# Nonic eighteen-variable extension review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`). Verdict: **PASS for the complete analytic assembly and the fixed GCW/RC conclusion at $(q,N)=(9,43)$**, bound to source SHA-256 `16792d6644cf48667887849ee57f9dc68ee4d04ca39659a40df6a1af1a996598`.

The separate independent product reconstruction proves the exact quartic kernel $\ker(\Psi\sigma)=\Psi X$, of dimension eighteen. The new assembly correctly reconstructs the lower product kernel, chooses one nine-form uniformly over all residual linear directions, proves all four auxiliary injection opens nonempty, and transfers their common tuple to an actual nonic form on dimension 43 with support $[17,26]$. This proves generic GCW and fixed RC there. No correction to the frozen source is required.

## Source and review boundary

| Artifact | SHA-256 |
| --- | --- |
| [Complete assembly](nonic-auxiliary-eighteen-progress.md) | `16792d6644cf48667887849ee57f9dc68ee4d04ca39659a40df6a1af1a996598` |
| [Contributing criterion](nonic-auxiliary-eighteen-criterion-progress.md) | `7b854a7921fb3438344861265a751ae946878ff456efa053e8a5b3234537903d` |
| [Product theorem](cubic-septic-product-eighteen.md) | `767760e88a0684fbe704f2f253df7eae798d23e2dc71a7b70f750ee02cd88785` |
| [Complete independent product review](cubic-septic-product-eighteen-review.md) | `c759879db5bda7b2452ea4bd13e1a381a042917ba973c24863577ef0e1ce63cf` |
| [Nonic seed and one-operator foundation](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| [Complete foundation review](nonic-seed-bridge-review.md) | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |

The reviewer did not contribute to the new product coefficient, original computation, auxiliary criterion, or dimension-43 derivation. The complete main source was first read after its READY freeze. The contributing criterion was read in full and is not counted as an uninvolved whole-source review. A separate uninvolved component checker, `/root/critical_pfaffian/q9_schur_criterion`, independently checked all new strings, maps, shorter witnesses, lower-kernel reconstruction, projective incidence, and kernel signs at the bound hash. Its analytic audit also passed. The present review independently covers the entire assembly, including the finite premise, accepted dependencies, and actual full-space conclusion.

The product was independently reconstructed and replayed before the author's generator was read. The retained review binds the independent Python reconstruction, native integer verifier, and saved output. The specified incoming minor is $270\pmod{65521}$, the principal 3042-minor is $13064\pmod{65521}$, and the complete incoming-kernel identity holds over the integers in all 55080 coordinates. These facts prove the exact rational rank and kernel and their nonempty open in full pair space. No property of the displayed integer pair beyond the certified product statement is assumed in the assembly.

Only that new necessary bounded product replay was performed. No accepted historical certificate was replayed. No auxiliary matrix with 41226 columns and no physical nonic matrix was formed. Other checks were source readings, current hashes, and small integer evaluations of binomial dimensions. No original source, accepted aggregate, or commit was changed.

## Foundation and exact model

The unchanged accepted foundation supplies an actual strong nonic $D$ on $V^{25}$ and one actual rank-24 quadratic $L$ with support $[9,16]$ and depth-three injections

$$
L^3:H_D^9\hookrightarrow H_D^{15},\qquad
L^2:H_D^{10}\hookrightarrow H_D^{14},\qquad
L:H_D^{11}\hookrightarrow H_D^{13}.
$$

Its complete reviewed proof imports the strong alphabet at dimensions $9,13,17,21,25$, including the independently accepted strong-21 seed. Every four-variable inheritance step satisfies the exact cutoff $2+2\cdot3=8=q-1$. Those seed certificates remain imported accepted premises; none is replayed.

Depth and duality force every homogeneous $L$-string center to be twelve or thirteen. Support in $[9,16]$ then gives exactly the source's eight possible string types. For the excluded physical range $p\le16$, the full offset table is

| Bottom $a$ | Length $r$ | Required offsets $d=p-a$ |
| ---: | ---: | --- |
| 9 | 4 | $0,1,2,3,4,5,6,7$ |
| 10 | 4 | $0,1,2,3,4,5,6$ |
| 10 | 3 | $0,1,2,3,4,5,6$ |
| 11 | 3 | $0,1,2,3,4,5$ |
| 11 | 2 | $0,1,2,3,4,5$ |
| 12 | 2 | $0,1,2,3,4$ |
| 12 | 1 | $0,1,2,3,4$ |
| 13 | 1 | $0,1,2,3$ |

An incoming source in this range would have physical degree $p-9\le7$, below the smallest old bottom nine. Thus the exact model has no incoming map in any degree being killed.

The foundation's one-operator theorem applies to the actual coefficient

$$
C=D+\tau+L\sigma+L^2\rho+L^3\Psi.
$$

All auxiliary coefficients have positive odd degree, and all old coefficients are powers of the same even operator. The graded free-resolution zigzag and finite auxiliary filtration therefore give the exact cohomology model with multiplier $\delta=\tau+t\sigma+t^2\rho+t^3\Psi$ on each shifted $\mathbb C[t]/(t^r)\otimes\Lambda X$. This is a complete quasi-isomorphic model, not an unverified first-order transfer. On a shift $a$, the only common tensor sign is $(-1)^a$; it has no effect on kernels or relative row signs.

## Complete maximal map

Expanding $\delta$ in the source spaces $\bigoplus_{i=0}^{r-1}t^i\Lambda^{d-2i}X$ gives all terms in the four displayed maps. Their maximal offsets are $4,5,6,7$ for lengths one through four. The complete independently checked dimensions are

| Length | Source dimension | Target dimension |
| ---: | ---: | ---: |
| 1 | 3060 | 8568 |
| 2 | 9384 | 21624 |
| 3 | 21777 | 41208 |
| 4 | 41226 | 65535 |

In particular, the length-four source includes $t^3X$, and its last row contains $\tau\zeta$. The first row in every map remains part of the full operator, even when a particular witness does not need it for its kernel argument.

The right-wedge propagation is valid. Given a nonzero lower-offset kernel vector, select a nonzero coordinate coefficient in one $t$ component and multiply on the right by a suitable disjoint monomial to reach the maximal offset. The chosen resulting coordinate coefficient is nonzero, and its final exterior degree is at most seven, less than eighteen. Distinct $t$ powers stay separate. Associativity preserves the kernel equation, contradicting maximal-offset injection. This covers every offset in the table without relying on string multiplicities.

## Accepted coefficient premise

The unchanged [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-generator-gap-review.md), SHA-256 `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be`, were read in full in the preceding audit and are reused at their checked hashes. The present applications are exactly

$$
(q,p)=(9,4),\quad(7,5),\quad(11,3),
\qquad 18=q+2p+1,
$$

all with $p<q$. Thus they supply nonempty full coefficient opens for the degree-four nine-form, degree-five septic, and degree-three eleven-form injections.

The accepted [cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), unchanged SHA-256 `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c`, has support $[8,10]$ in dimension eighteen. It gives injection in degrees one and two and precisely the source's kernel identities in degrees three, four, six, and seven. In particular, the incoming rank in degree six is $\binom{18}{3}-1=815$, so

$$
\operatorname{rank}\mu_\Psi|_{\Lambda^9}
=\operatorname{rank}\mu_\Psi|_{\Lambda^6}
=\binom{18}{6}-815=17749.
$$

The first equality is exterior duality; the second uses the actual incoming image. The review does not replace these exactness identities by false injection assertions.

The quintic premise at dimension eighteen can be bound to a specific already accepted theorem. The following complete files were read, including the acceptance addendum and historical-hash explanation:

| Quintic premise | Current SHA-256 |
| --- | --- |
| [Strong seventeen-variable existence](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-restricted-C13-C17-existence.md) | `6473f7495ae9d9b681eb4bc723cb6cc75ae568eab284ed0a58e06f36edacfa4f` |
| [Complete composition and final acceptance review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-restricted-C13-C17-independent-review.md) | `f711cd40d4e5806ce0c8f7813268edf510733948de431ab5be04c275158306b4` |
| [Root checkpoint binding the accepted theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-C17-root-checkpoint-review.md) | `21e43a33f96e0527445c54b4e74e4762017e25b610171418376b8c8c909a27e0` |

The accepted strong form has support $[7,10]$. Adding one free spectator gives support $[7,11]$ on dimension eighteen, precisely its closed quintic window. Rank openness gives the full generic coefficient open. This directly supplies the needed quintic GCW specialization without a new quintic rank calculation. Its degree-four injection, degree-six kernel $\rho X$, and dual surjection $\rho:\Lambda^9X\twoheadrightarrow\Lambda^{14}X$ follow exactly as stated. The historical certificate hashes are not silently replaced by the current status-edited source hash; the complete review and checkpoint explicitly explain that distinction.

## Shorter-string witness

Length one follows directly from nine-form injection in degree four.

For length two, fix a symplectic quadratic $\omega$ on $X^{18}$. Lefschetz gives $\omega^2:\Lambda^7X\to\Lambda^{11}X$ as an isomorphism, since the symplectic half-dimension is nine. Pulling back the eleven-form injection open through this isomorphism gives a nonempty septic open, which intersects the independent septic degree-five injection open. With $\tau=\sigma\omega$, the second kernel row gives $\alpha=-\omega\beta$, and the first becomes $-\sigma\omega^2\beta=0$. Thus both inputs vanish. This special relation is only a nonemptiness witness.

For length three, the quintic surjection lets one solve $\rho\tau=\omega^7$. Lefschetz makes this product an isomorphism $\Lambda^2X\to\Lambda^{16}X$. Its determinant is therefore a nonzero polynomial in the full quintic-nine-form pair space. That product open intersects the independent good-quintic and degree-four-injective nine-form opens. There is no unsupported assertion of genericity inside a particular chosen solution fiber.

An isomorphism for $P=\rho\tau$ on $\Lambda^2X$ implies its injection on $X$: a nonzero linear kernel vector could be wedged with an independent vector to give a nonzero quadratic kernel element. Set $\sigma=0$. Left multiplication of the last kernel row by $\rho$ gives $P\gamma=0$, so $\gamma=0$. Quintic exactness gives $\alpha=\rho a$ for $a\in X$. The first row is $\tau\rho a=-Pa=0$, so $a=0$. The middle row is then $\tau\beta=0$, giving $\beta=0$. This proves the third full rank open nonempty, with all signs and source degrees checked.

## Lower product kernel

Intersect the verified product open with the accepted cubic-GCW and septic degree-five injection opens in the full pair space. Fix one pair there and write $T=\Psi\sigma$. Its quartic kernel is exactly $\Psi X$, and the cubic map on $X$ is injective.

For $T\gamma=0$ in cubic source degree, each $\gamma v$ lies in $\Psi X$. The inverse of the injective linear map $X\to\Psi X$ therefore defines one linear map $A:X\to X$ with $\gamma v=\Psi A(v)$ for every $v$. Right-wedging by $v$ gives $\Psi(A(v)v)=0$. The independent cubic degree-two injection forces $A(v)\wedge v=0$ for every $v$.

This implies $A=cI$: each basis vector has its own eigenvalue, and applying the condition to the sum of any two basis vectors equates those eigenvalues. Hence $(\gamma-c\Psi)v=0$ for all $v$. A nonzero cubic has a nonzero coordinate coefficient that can be extended by an outside coordinate, so it cannot be annihilated by every vector. Therefore

$$
\ker T|_{\Lambda^3X}=\mathbb C\Psi,
\qquad
\dim U=815,
\quad U:=T\Lambda^3X\subset\Lambda^{13}X.
$$

This reconstruction uses both the actual quartic product kernel and cubic degree-two injection; it is not inferred from dimension counting alone.

## Uniform nine-form choice

The first required condition is injection of

$$
X\longrightarrow\Lambda^{13}X/U,
\qquad\zeta\longmapsto[\Psi\tau\zeta].
$$

It must hold for all nonzero $\zeta$ with one common $\tau$. The source's projective-incidence proof establishes that stronger quantifier correctly.

For fixed nonzero $\zeta$, cubic degree-one injection gives the nonzero four-form $a=\Psi\zeta$. Restricting nine-forms to the fourteen-dimensional coordinate complement of a nonzero four-coordinate coefficient of $a$, and projecting onto the component containing those four coordinates, gives rank at least $\binom{14}{9}=2002$. The projection is a nonzero scalar times the natural injection on that complement. It remains valid when $a$ is not decomposable. Moving $\zeta$ past the odd nine-form only changes an overall sign.

Quotienting by $U$ loses at most 815 rank, so the fixed-$\zeta$ bad linear fiber has codimension at least 1187 in $\Lambda^9X$. The closed incidence in $\mathbb P(X)\times\Lambda^9X$ consequently has dimension at most

$$
17+48620-1187=47450<48620.
$$

Projection to the nine-form space is closed because its other factor is projective. Its image is therefore a proper closed subset. The complement is the required nonempty open for simultaneous injection on all of $X$; no intersection of infinitely many unrelated opens is being used.

The second condition is $\Psi\tau\notin\sigma\Lambda^5X$. Cubic exactness and duality give image dimension 17749 for $\tau\mapsto\Psi\tau$, whereas septic injection makes $\dim\sigma\Lambda^5X=8568$. The image cannot be contained in that subspace, so its inverse image is a proper linear subspace. Its complement is another nonempty open of the same nine-form space. The two opens intersect for the already fixed pair $(\Psi,\sigma)$, giving one actual $\tau$ satisfying both requirements.

## Longest-string elimination

Set $\rho=0$. Left multiplication of the last row by $\Psi$ gives

$$
T\gamma+\Psi\tau\zeta=0.
$$

The uniform quotient injection forces $\zeta=0$. The lower product kernel then gives $\gamma=c\Psi$. The third row becomes

$$
\sigma\beta+c\tau\Psi=\sigma\beta-c\Psi\tau=0.
$$

The second nine-form condition forces $c=0$, and septic degree-five injection then kills $\beta$. The original last row is now $\Psi\alpha=0$. Cubic exactness in degree seven gives $\alpha=\Psi a$ with $a\in\Lambda^4X$. The second row is $\sigma\Psi a=-Ta=0$, so $a\in\Psi X$ by the certified product kernel. Thus $\alpha=0$ by $\Psi^2=0$.

All four source components vanish. The first row is correctly retained in the operator although it is not needed for this witness. The proof uses the eighteen actual incoming product directions exactly; it does not require an impossible invertible full quartic product map.

## Simultaneous actual coefficient and conclusion

The four injectivity conditions are nonempty polynomial rank opens in the same irreducible affine space $\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X$. Their finite intersection gives one actual tuple. The different specializations used to prove nonemptiness, including $\sigma=0$ and $\rho=0$, are not imposed simultaneously on that tuple.

The exact common-operator model, complete offset table, right-wedge propagation, and absence of incoming terms then give $H_C^p=0$ for every $p\le16$. Actual exterior duality in dimension 43 gives $H_C^p=0$ for every $p\ge27$. The remaining support is contained in

$$
[17,26]=\{p\in\mathbb Z:|2p-43|\le9\}.
$$

Each forbidden-degree vanishing is open in the full nonic coefficient space by upper semicontinuity of $h_C^p=\binom{43}{p}-r_{p-9}(C)-r_p(C)$. The constructed actual coefficient lies in the intersection of all those finitely many opens, proving a nonempty full generic GCW locus.

The unchanged [baseline](../input/conjectures.baseline.tex), SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`, supplies the exact duality and fixed GCW-to-RC implication. At $(9,43)$ the zero-index residue is eight, with allowed endpoints seventeen and twenty-six. Each nonzero-index residue has its unique center in degrees eighteen through twenty-five, and Euler--Poincare gives the prescribed multiplicity. The endpoint multiplicities in the omitted residue remain undetermined.

The accepted conclusion is precisely GCW and RC at $(q,N)=(9,43)$, together with the separately reviewed product theorem. This proof does not supply dimension 42, a strong output, or universal RC. All frozen source and certificate hashes remain unchanged.
