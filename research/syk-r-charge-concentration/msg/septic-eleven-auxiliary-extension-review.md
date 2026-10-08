# Eleven-variable auxiliary septic extension review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`). Verdict: **PASS for the complete final source, its independent coefficient and matrix reconstruction, the uniform old-seed theorem, and GCW/RC at $(q,N)=(7,28),(7,30),(7,34)$**, bound to SHA-256 `d4849dec68eb0da259cf75e15890049b0af096d255dd03af46feb2ef4f9658ab`.

The same actual integer auxiliary triple makes all three matrices nonsingular. Independent reconstruction matches every coefficient, basis element, matrix entry, and recorded determinant. The exact one-operator model and the complete string classification then apply this triple to the separately accepted strong depth-two seeds in dimensions 17, 19, and 23. No correction to the final frozen source is required.

## Frozen source and independence

| Artifact | SHA-256 |
| --- | --- |
| [Complete final source](septic-eleven-auxiliary-extension.md) | `d4849dec68eb0da259cf75e15890049b0af096d255dd03af46feb2ef4f9658ab` |
| [Author generator](septic-eleven-auxiliary-extension.py) | `17c3513004d35d88b4a8fb45584249cd4361ef0381fb4d460b033d0ee542c210` |
| [Complete author certificate](septic-eleven-auxiliary-extension.json) | `db5e7438b53d51762a53aa7a5d7769b8eac2f5f44bf637b80bae735ce6169624` |
| [Independent verifier](septic-eleven-auxiliary-extension-independent.py) | `b10aee7c14b251c0c305a5bb652981a54228f01662c0aec386e1731aff8b1906` |
| [Complete independent output](septic-eleven-auxiliary-extension-independent.json) | `a73cfe20a00d9bb34ac3e5fc518a1b1970badd5e70ea2633046a9888327e6b27` |
| [Contributing pretrial component note](septic-eleven-component-check.md) | `390c613dbccc13307a7342a41241dc6671aa92d84f74bed6ffa74a409748a7f5` |

The reviewer had no discovery, coefficient-choice, original-computation, or proof-writing involvement in this construction or its broader applications. The initial frozen dimension-28 source supplied the declarative recipe. During arithmetic reconstruction the author notified the reviewer that the proof would be broadened to dimensions 30 and 34; the arithmetic artifacts remained frozen and unchanged. The entire revised source was then read after its new READY freeze. This report accepts that complete revised source, including the added uniform theorem, rather than extending an earlier narrower review by inference.

The independent matrices and determinant calculations were completed before the author's generator was read. The generator was subsequently read in full for a static audit and was never executed or imported. Reconstruction uses no author matrix routine, no recorded matrix as input, and no FLINT call. The saved independent output retains its own complete coefficient, ordered-basis, and matrix arrays. The pretrial contributor note was read but is not counted as a fresh review.

A separate uninvolved component checker, `/root/critical_pfaffian/q9_schur_criterion`, checked the final source hash, complete strings and multiplicities, paired-matrix signs, necessity and sufficiency, uniform old-seed theorem, and the exact scopes of the accepted depth premises. That analytic audit also passed. Its task imported the new arithmetic result and did not replay it. The present review independently covers all of those arguments and the arithmetic certificate.

Only the three new bounded matrices were replayed. No strong-seed certificate, depth matrix, earlier accepted computation, or physical large septic matrix was replayed or constructed. No original source, accepted aggregate, or commit was changed. All frozen hashes were rechecked unchanged at completion.

## Independent actual-coefficient reconstruction

For every degree-seven, degree-five, and degree-three support in the eleven-variable exterior algebra, the verifier independently applies the declared ASCII SHA-256 rule, first-eight-byte big-endian interpretation, reduction modulo 200, and signed nonzero mapping. It recovers exactly the same 957 integer coefficients, all in $\{-100,\ldots,-1,1,\ldots,100\}$. Each repeated occurrence of a coefficient is supplied by this one fixed triple.

For a string of length $r$, the independent basis is ordered first by the power $i$ of $t$ and then lexicographically by the exterior support of size $r+1-2i$. It independently recovers dimensions 55, 176, and 386.

The independent builder iterates coefficient supports instead of row/column pairs. For a coefficient $\eta_K$ of degree $7-2k$, it partitions the complement of $K$ into row and column supports of the required degrees and solves $i+j+k=r-1$. The literal inversion count of the eleven-label concatenation $(I,K,J)$ gives the integer entry. Every nonzero matrix position is assigned once, with an explicit check excluding duplicate assignments. The numbers of nonzero signed entries are 1980, 11880, and 28050 in the three matrices.

After all independent reconstruction and determinant calculations, exact comparison with the author JSON verifies every coefficient, every ordered basis, every one of the 182997 matrix entries, and all three determinants. The row-major unsigned-16-bit little-endian matrix hashes independently reproduce

| Length | Dimension | Entry-array SHA-256 |
| ---: | ---: | --- |
| 1 | 55 | `79b6a13c709240b1ef685003ea0eadee0b484bd3f97b1c23ae4b3759815fbd80` |
| 2 | 176 | `fbd4cfba88573e7d10d72322865f78ea294b6c7a300c2f7cee6b6858073edc31` |
| 3 | 386 | `acb318de9091775f764e1370680e7cab2034ed6e0796be94f36167822bbda382` |

Symmetry of the first and third matrices and skew symmetry with zero diagonal of the second were checked over the integers before reduction. The central degree-two block of the third matrix was also checked equal to the entire first matrix over the integers, using the same quadratic basis. Thus the test concerns the shared actual exterior coefficients throughout, not independently varied block entries.

## Exact bounded arithmetic

Trial division verifies that 65521 is prime. The independent code evaluates the two symmetric determinants by modular Gaussian elimination with row pivoting. The alternating determinant is evaluated by a separate Pfaffian block elimination, including the signs of simultaneous row and column transpositions.

The arithmetic routines are checked on small explicit examples: six literal Leibniz determinant comparisons and five Pfaffian cases including the empty case, zero pivots requiring transpositions, and singularity. Python integers make all arithmetic exact, without floating-point calculations or overflow.

The actual results are

| Length | Independent calculation | Determinant modulo 65521 |
| ---: | --- | ---: |
| 1 | 55 nonzero Gaussian pivots, 11 row swaps | 51876 |
| 2 | Pfaffian 20936, 88 nonzero block pivots, 43 simultaneous transpositions | $20936^2\bmod65521=46127$ |
| 3 | 386 nonzero Gaussian pivots, 133 row swaps | 62038 |

All three determinants are nonzero for the same integer triple. The retained command performs this one independent reconstruction and replay in about 0.74 seconds:

```sh
uv run python research/syk-r-charge-concentration/msg/septic-eleven-auxiliary-extension-independent.py
```

Because every entry is an integer, each nonzero residue proves nonvanishing of its rational determinant. Their simultaneous nonvanishing is therefore established in characteristic zero. The author's pretrial source hash intentionally differs from the final broadened proof hash; the arithmetic generator, retained certificate, independent artifacts, and final mathematical source are separately bound above. No equality between those different source versions is assumed.

## Strong-seed and depth premise

The complete new strong-seventeen source, its analytic depth consequence, and their completed independent review were read in full:

| Accepted premise | SHA-256 |
| --- | --- |
| [Strong seventeen-variable septic](septic-strong17-torus.md) | `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52` |
| [Exact inherited-depth specialization](septic-eighteen-two-string-progress.md) | `16e86581f8f51be95c21f9a2b62b414ba88b1c5c2ec486435c4d947e211b7c86` |
| [Complete independent strong/depth review](septic-strong17-review.md) | `856b17d8a3c8a4bd831684a603ede0bea5a0a56501206621809abc938e11e33e` |

That review separately reconstructs the actual strong-seventeen determinant and proves the full coefficient open with support $[6,11]$. Its accepted depth argument starts at the independently established strong depth-two pair on dimension fifteen and adds two variables. The precise parameters are $q=7$, $h=2$, $d=1$, so $d+2h=5\le6=q-1$. The weighted-cone depth open intersects the independently nonempty full strong target open. Thus, for a prescribed rank-sixteen quadratic, one actual strong $D$ has both injections in (2). This does not impose those injections on the particular displayed torus witness.

For the two broader applications, the complete [eight-auxiliary source](odd-q-eight-auxiliary-extension.md), SHA-256 `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4`, and its [complete passing review](odd-q-eight-auxiliary-extension-review.md), SHA-256 `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79`, were also read in full. Their septic premise assembly supplies precisely:

* A strong pair on dimension nineteen, support $[7,12]$, with $L^2:H^7\hookrightarrow H^{11}$ and $L:H^8\hookrightarrow H^{10}$ for a prescribed rank-eighteen quadratic.
* A strong pair on dimension twenty-three, support $[9,14]$, with $L^2:H^9\hookrightarrow H^{13}$ and $L:H^{10}\hookrightarrow H^{12}$ for a prescribed rank-twenty-two quadratic.

The second follows by the accepted depth theorem from nineteen to independently strong twenty-three, with $d=2$, $h=2$, and exact cutoff $d+2h=6=q-1$. Its two weighted-cone cokernel targets lie in degrees six and five, below the actual old bottom seven. The common depth open therefore intersects the separate full strong target open. No compatibility between the two seed formulas, and no depth assertion for their sparse determinant witnesses, is required.

The unchanged direct premise bindings were checked as follows:

| Source or review | SHA-256 |
| --- | --- |
| [Accepted seven-quotient theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure.md) | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| [Its completed scaling review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure-scaling-fresh-review.md) | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| [Strong twenty-three-variable source](septic-strong23-concentration.md) | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| [Its complete acceptance review](septic-symmetric-review.md) | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` |
| [General depth theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| [Its complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md) | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |

Their transitive rank certificates are imported through the complete accepted reviews, without a new replay claim. The general depth theorem and its complete review were already read in full during the preceding audits and are reused at their unchanged hashes.

## Complete old string and multiplicity

For the seventeen-variable pair, depth two puts every degree-two Jordan-string center at least eight. Exterior duality pairs center $c$ with $17-c$, so centers are exactly among eight and nine. Combining that restriction with support $[6,11]$ gives precisely

$$
(6,3),(7,3),(7,2),(8,2),(8,1),(9,1).
$$

Strongness and the ordinary exterior dimensions give

$$
h^6=\binom{17}{6}-\binom{17}{4}=9996,
$$

$$
h^7=\binom{17}{7}-\binom{17}{3}-1=18767,
\qquad
h^8=\binom{17}{8}-\binom{17}{2}-17=24157.
$$

Duality gives the reversed three dimensions in degrees nine through eleven. Consequently the two length-three types each have multiplicity 9996, the two length-two types each have multiplicity $18767-9996=8771$, and the two singleton types each have multiplicity $24157-9996-8771=5390$. All are positive, as needed for the necessity assertion at dimension 28.

The complete low-degree offset table is

| Bottom | Length | Required offsets at physical degree at most ten |
| ---: | ---: | --- |
| 6 | 3 | $0,1,2,3,4$ |
| 7 | 3 | $0,1,2,3$ |
| 7 | 2 | $0,1,2,3$ |
| 8 | 2 | $0,1,2$ |
| 8 | 1 | $0,1,2$ |
| 9 | 1 | $0,1$ |

Thus the maximal offsets for lengths one, two, three are $2,3,4$. All components in the displayed maps (6) occur, including the scalar $t^2\Lambda^0X$ source in length three. Incoming physical degrees are at most three, below the model bottom six, so no incoming boundary is omitted.

## Exact common-operator model

The [one-even-operator theorem](nonic-seed-bridge.md), unchanged SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`, and its [complete review](nonic-seed-bridge-review.md), SHA-256 `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800`, are genuinely uniform in the positive odd differential degree. Their use here at $q=7$ is valid despite the source's nonic title.

Every perturbing coefficient in $F=D+\sigma+L\rho+L^2\Psi$ has positive odd auxiliary degree. The same physical $L$ supplies every even old coefficient. The graded $\mathbb C[t]$-linear free-resolution zigzag and finite auxiliary-degree filtration therefore give the complete model $\sigma+t\rho+t^2\Psi$, not just a page or an unproved truncation of homological transfer. An arbitrary contraction need not commute with $L$ for this theorem to apply.

On an old string beginning at $a$, every old degree has parity $a$. The tensor sign is therefore the single scalar $(-1)^a$ on the entire new differential. It does not alter kernel questions or introduce relative signs between the rows. No factorial normalization is needed: a homogeneous string has basis $u,Lu,\ldots,L^{r-1}u$, identified directly with $1,t,\ldots,t^{r-1}$.

## Perfect pairing and exact matrix

The graded algebra $R_r\otimes\Lambda X$ has a perfect top pairing extracted by the coefficient of $t^{r-1}\operatorname{vol}_X$. Its top degree is

$$
11+2(r-1)=2(r+1)+7.
$$

Thus at $d=r+1$, the target of the degree-seven differential pairs perfectly with the degree-$d$ source. The matrix $B_r(u,v)=\lambda_r(u\delta v)$ is therefore nonsingular exactly when the square map $T_r$ is an isomorphism; it is not merely a restriction of a larger untested pairing.

Exchanging $u$ and $v$ changes the sign by $(-1)^{d^2+14d}=(-1)^d$. This gives symmetric, alternating, symmetric for $r=1,2,3$. The lower-left block of $M_2$ is the negative transpose of its upper-right block. All corresponding transposes in $M_3$ have positive sign. Its central $55$ block is exactly $M_1$. These signs and repeated coefficients agree with the independent integer reconstruction.

For row $(i,I)$ and column $(j,J)$, extraction of the top $t$ power forces $k=r-1-i-j$. An intersecting support or a negative $k$ gives zero. Otherwise the unique coefficient support is the complement $K$ of $I\cup J$, of degree $7-2k$. The entry is exactly the sign of $(I,K,J)$ times its shared exterior coefficient. This checks the entire implementation rule and every displayed block in (8) and (9).

## Vanishing, necessity, and full coefficient openness

The three verified nonsingular matrices give all maximal-offset injections. A nonzero lower-offset kernel vector can be right-wedged by a suitable auxiliary monomial to remain nonzero at the maximal offset: one chosen nonzero coordinate coefficient can be preserved, and its final exterior degree is at most four, below eleven. Distinct $t$ powers remain independent. Associativity preserves the kernel equation and contradicts maximal injection.

The exact model therefore has zero cohomology through physical degree ten. Exterior duality on dimension twenty-eight removes every degree from eighteen upward, leaving precisely the bound $[11,17]$. Conversely, each lower-bottom string type of length one, two, and three has positive multiplicity and reaches its maximal offset at physical degree ten. A singular matrix gives a nonzero kernel in that degree, with no incoming boundary. This proves the claimed equivalence within the fixed strong-depth-two seventeen-variable family.

The three determinants are polynomials in one actual triple. Their common integer witness proves simultaneous nonvanishing in characteristic zero and a nonempty open of the full triple space. Combining that one triple with any old strong-depth-two pair gives an actual septic witness. For each forbidden physical degree, cohomology vanishing is open in the full septic coefficient space because its dimension is a fixed exterior dimension minus the two adjacent polynomial ranks. Finitely many such opens contain the witness. The resulting generic conclusion is in the full coefficient space, not only in the structured family.

## Uniform old-seed theorem

Let an actual strong depth-two septic pair be given on $n=2m+5$ variables, with support $[m,m+5]$. Depth and duality put its string centers among $m+2,m+3$. Its complete allowed list is therefore

$$
(m,3),(m+1,3),(m+1,2),(m+2,2),(m+2,1),(m+3,1).
$$

Some multiplicities may be zero; this affects neither the sufficient injection argument nor the bound. The smallest allowed bottom of a length-$r$ string is $m+3-r$. Through physical degree $m+4$, its maximal possible offset is consequently $r+1$, exactly the same offset certified by $M_r$. Higher-bottom strings require only lower offsets already handled by right-wedging.

Every incoming source has degree at most $m+4-7=m-3<m$. The identical auxiliary triple and exact common-operator model thus kill all degrees through $m+4$ for every such old pair. On the new physical dimension $N=2m+16$, duality kills every degree from $m+12$ upward. Hence

$$
\operatorname{supp}H_{D+\sigma+L\rho+L^2\Psi}\subseteq[m+5,m+11].
$$

These are exactly the integer endpoints $\lceil(N-7)/2\rceil$ and $\lfloor(N+7)/2\rfloor$. The proof does not require new coefficients, a new determinant, compatible seed formulas, or positive multiplicity of every allowed string. It is a conditional theorem for any supplied strong-depth-two old pair; it does not supply such pairs in all odd dimensions.

The separately accepted old premises give the three unconditional applications:

| Old dimension | Bottom $m$ | New dimension | Closed support |
| ---: | ---: | ---: | --- |
| 17 | 6 | 28 | $[11,17]$ |
| 19 | 7 | 30 | $[12,18]$ |
| 23 | 9 | 34 | $[14,20]$ |

Only the first depends on the newly accepted strong-seventeen certificate. The latter two use their previously accepted strong-depth premises and this same new auxiliary triple.

## RC conclusion and scope

The unchanged [baseline](../input/conjectures.baseline.tex), SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`, supplies exterior duality and the fixed GCW-to-RC implication. Each new physical dimension is even, so all seven residue indices are nonzero and each seven-degree integer window contains exactly one center for every residue. Euler--Poincare gives the required multiplicity at that center. Thus the three GCW conclusions imply the fixed RC statements at $(7,28),(7,30),(7,34)$.

The complete final source, including the broadened applications, passes. No additional arithmetic or premise remains for these three dimensions. This is not a recursion producing new strong odd-dimensional seeds and does not settle universal RC. All earlier sources and certificates remain unchanged.
