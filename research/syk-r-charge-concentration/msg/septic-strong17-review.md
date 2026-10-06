# Strong septic seventeen and length-two extension review

Date: 2026-10-06. Reviewer: Lacia, `/root/pfaffian_review`. Verdict: **PASS for both complete frozen sources, including independent reconstruction of the new certificate. No correction is required.**

The declared integer septic has an invertible critical pairing on seventeen variables: all thirty-one independently reconstructed torus blocks have nonzero determinants modulo 65521. This proves a nonempty full strong coefficient open with support `[6,11]`. The accepted depth theorem then supplies the required quadratic action on a suitable strong coefficient, and the literal one-spectator construction proves the eighteen-variable length-two injection (Q).

The resulting length-two open and its length-one companion are established. This report does not certify the separate cubic-septic product premise or promote the complete dimension-41 assembly.

## Frozen source and computational binding

Both new main sources were read in full after freezing. All listed hashes were independently verified.

| New source or author artifact in `msg/` | SHA-256 |
| --- | --- |
| `septic-strong17-torus.md` | `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52` |
| `septic-eighteen-two-string-progress.md` | `16e86581f8f51be95c21f9a2b62b414ba88b1c5c2ec486435c4d947e211b7c86` |
| `septic-strong17-torus.py` | `2760b927ef783083214734e15676030442a6d3abe8a81ac2ade771ae9519f171` |
| `septic-strong17-torus.json` | `60536081129fb0da634d38a5e7fe9b191910c6e42de1e996e984e5cdd1ebedae` |

The independent reconstruction was written and executed before reading or executing the author's generator. The generator was subsequently read in full for a static audit and was never executed by this reviewer. The author's JSON was first inspected after the independent reconstruction and all thirty-one determinant calculations had completed. No author module, recorded matrix, or matrix-building code was imported into that reconstruction.

The retained independent artifacts are:

| Review artifact in `msg/` | SHA-256 |
| --- | --- |
| `septic-strong17-review.py` | `d82b36ebc925a57b736294c0e9d7e230592796f2c2bfc5740b4dfc4425f04fa4` |
| `septic-strong17-review.cpp` | `582abdbf2166d85eb8bc95ecd9485c4a9a2fc747749e7de5bd512a081945db21` |
| `septic-strong17-review.json` | `1c1c6fa4bf4cda0703c63b99bdd4cd7be3d464a9ab7937b539f7d9793da9d2f1` |
| `septic-strong17-array-comparison.py` | `c64f263249a385fe48c116d1f81001c9cd0a51550f8f840420b627e839f3af2e` |
| `septic-strong17-array-comparison.json` | `e3836d9be6eb11eddf9dd578d9c3aad7a5a7139cd565cc6941d5cf9b8a8aee87` |

The independent JSON retains every reconstructed integer coefficient, every ordered row and column basis, every modular matrix entry, each block hash, and every determinant. Its `generator_read_or_executed=false` field records the state at creation, before the later static generator inspection. The subsequent comparison artifact records exact agreement of all 734 coefficients, all 31 ordered block bases, all 591268 entries, all matrix hashes, and every determinant.

## Independence and accepted premise

The reviewer did not contribute to the new strong-seventeen idea, torus recipe, search, depth specialization, or length-two derivation. Previous involvement consists of independent reviews of accepted foundations, the earlier sixteen-variable auxiliary assembly, and the separate conditional dimension-41 criterion. Those reviews are not contributions to either new source.

The accepted depth source and complete review were checked again in their relevant generality. The strong-fifteen theorem's explicit intermediate inheritance passage and the corresponding completed review were read for the precise stopping point at dimension fifteen. Their transitive certificates were not replayed.

| Accepted source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure-scaling-fresh-review.md` | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |

The contextual comparison with the prior construction was also checked. The block-closure source was read, its completed review checked at the strong-seed cone statement, and the accepted five-auxiliary obstruction and its completed review checked at their exact restricted scope:

| Context source or review | SHA-256 |
| --- | --- |
| `msg/one-quadratic-block-closure.md` | `94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec` |
| `msg/one-quadratic-block-closure-review.md` | `be0025cdaff172aa3a694dc7b31692e963efbd355646c079a127960c0426e730` |
| `input/upstream/work/all-odd-q-six-auxiliary-extension-and-septic25.md` | `1ab4a09385e715fc3583c668764d68d003e2d9ed339fe072fc3b2a50b7ea1171` |
| `input/upstream/work/all-odd-q-six-auxiliary-extension-and-septic25-scaling-fresh-review.md` | `af1b634983039b8bf0351f0dbff753c65366b354914d266a0841711f02bf05b9` |

The independently reviewed conditional assembly remains separately bound to `septic-eighteen-auxiliary-criterion.md`, SHA-256 `a524099ccca39b6655d0287886514fbb237ee1d4993785cbda48adfb787bcad6`, and `septic-eighteen-auxiliary-criterion-review.md`, SHA-256 `3bb93369bc34de7fb234131f37cab3c56ed444a9820c6c848c9f33b1402b09ec`. The present result discharges its length-two existence condition; its product premise is outside this report.

Only the newly authorized strong-seventeen candidate was replayed, once by the independent method below. No earlier certificate, eighteen-variable block, depth matrix, or complete physical extension matrix was computed. No dense 6188-dimensional matrix was constructed. Frozen sources and aggregates were not edited, and no commit was made. The Markdown style skill was used for this new report.

## Critical pairing and complete torus decomposition

The actual pairing `B_S(alpha,beta)=top(S alpha beta)` on degree-five forms is alternating because exchanging its two odd arguments introduces a minus sign. Perfect top pairing identifies its radical with the kernel of multiplication by `S` from degree five to degree twelve. Both exterior spaces have dimension 6188, so nondegeneracy is equivalent to the asserted isomorphism.

For the torus weights `i-8`, the top volume has weight zero. Every selected septic support has index sum 56 and hence weight zero. Therefore the pairing of two degree-five monomials can be nonzero only when their weights sum to zero. The weights range from -30 to 30; coordinate reversal gives equal dimensions at opposite weights.

The weight-zero block and all thirty positive-to-negative blocks consequently exhaust the pairing. Each positive weight contributes the alternating summand with off-diagonal blocks `B_w` and `-B_w^T`; it is nondegenerate exactly when `B_w` is invertible. The positive blocks themselves need not be alternating. No rank is inferred from the zero-weight restriction alone, and no representation-theoretic invariance beyond this literal torus support condition is needed.

Independent subset enumeration recovered exactly the source's dimension list:

    252,249,247,240,233,222,212,197,184,168,154,137,123,107,94,
    80,68,56,47,37,30,23,18,13,10,7,5,3,2,1,1.

The zero dimension plus twice the sum of the positive dimensions is 6188. The sum of the squares of these thirty-one sizes is 591268. The largest block is 252. These checks establish completeness and the stated resource reduction without constructing a full pairing.

## Independent coefficient and entry reconstruction

The reviewer enumerated all increasing seven-tuples with index sum 56 and independently obtained 734 supports. For each support, the exact declared ASCII string, first-eight-byte big-endian SHA-256 rule, residue modulo 200, and signed nonzero integer mapping were applied. Thus all blocks use the same actual integer form, with coefficients in `-100,...,-1,1,...,100`.

The author's later-inspected implementation iterates row and column masks and obtains an entry from their complement. The independent implementation instead iterates the septic coefficients. For each coefficient it forms the complementary ten-set, partitions that set into an ordered pair of five-sets, and enters the coefficient in the appropriate opposite-weight block. Negative row weights are omitted because their transposed partners are already represented. Each entry has a unique complementary septic support, and the reconstruction asserts that no nonzero position is assigned twice.

The sign is computed independently by counting all inversions in the literal concatenated seventeen-tuple `(K,I,J)`. This is exactly the sign of `top(e_K e_I e_J)`. It agrees with the source's two-shuffle formula because moving the degree-seven coefficient across both degree-five factors has sign `(-1)^70=1`. The independent method does not use the author's mask-parity routine or factorized sign expression.

All matrices were allocated separately at their stated sizes. The reconstructed arrays contain 96830 nonzero entries. The zero block was directly checked to have zero diagonal and to be alternating at every pair of positions. Every matrix was then hashed as unsigned 16-bit entries in row-major little-endian order, independently of the author's packing code.

After reconstruction and elimination were complete, exact array comparison verified every retained coefficient, tuple-derived basis mask, matrix entry, packing hash, and determinant against the frozen author JSON. Agreement is entry-by-entry, not only agreement of reported ranks or final hashes.

## Independent modular elimination and rational conclusion

Trial division through the integer square root verifies that 65521 is prime. The independent C++ checker performs ordinary Gaussian elimination with row swaps, multiplicative pivot accumulation, and modular inverses by exponentiation. Arithmetic products and subtraction use signed 64-bit integers; the largest relevant product is bounded by the square of 65520, so this is safely within range. Every block had a nonzero pivot in every column after allowed row swaps.

The exact determinants at weights zero through thirty were independently recovered as

    6285,13769,32276,4467,3067,6068,53808,17827,32851,33442,
    30549,42003,25686,1492,16652,59372,17774,26217,32179,117,
    50018,61086,61030,43701,8177,38783,48806,39490,2394,3,47.

Each is nonzero and matches the frozen certificate. The independent retained run reports approximately 0.585 seconds for reconstruction and 2.456 seconds through compilation and elimination. These are measured values for this run. Its output JSON is 1564832 bytes. No performance bound is inferred from them.

All coefficients are integers, so a nonzero modular determinant proves the corresponding integer determinant nonzero. The complete opposite-weight decomposition therefore proves the entire critical pairing invertible over the rationals and over the complex numbers. This deduction requires every block, all of which were reconstructed and checked; it does not depend on trusting FLINT's result or executing the author's generator.

The generator's recorded source hash matches its frozen bytes. The JSON additionally stores a distinct pretrial reduction hash, while the final source includes the result table. The final source hash, generator hash, and full retained-output hash are separately bound above; no equality between the pretrial and final source hashes is presumed.

## Strongness and full coefficient openness

If a nonzero form in degree at most five were killed by `S`, it could be multiplied by a suitable exterior monomial to give a nonzero degree-five kernel. Preservation of a chosen nonzero coefficient under a disjoint multiplier proves the needed nonvanishing. This contradicts the critical isomorphism. Thus all multiplication maps through degree five are injective. These degrees have no incoming septic differential.

Exterior cohomology duality on seventeen variables then removes every degree from twelve upward. The support is contained in `[6,11]`, exactly the stated strong condition. Conversely, this strong support forces vanishing in degree five, which has no incoming boundary, and hence the critical isomorphism. The claimed criterion is therefore an equivalence.

The determinant of the actual critical pairing is polynomial in the full septic coefficient space. The certified integer point makes that polynomial nonzero, so its nonvanishing defines a nonempty full coefficient open. The conclusion is not restricted to the torus family. It proves strong existence and its generic open, without imposing a quadratic action on the particular certified point.

## Exact depth inheritance to seventeen

The accepted critical-fifteen source explicitly performs the sequence `7->11->15->19`, with strong target existence at each step. Stopping at fifteen supplies a strong pair with bottom five and full depth two for a maximal-rank quadratic. This uses the intermediate theorem itself, not restriction from the terminal nineteen-dimensional result.

The new step to dimension seventeen adds two variables. Its parameters are `q=7`, `h=2`, and `d=1`, so `d+2h=5<=6=q-1`. The accepted theorem applies in this range to any independently strong target; it is not restricted to four-variable jumps or to the even-source alphabet used in one of its later applications.

For clarity, the two weighted cone tests at the spectator point have target test degrees six and seven, powers two and one, and cokernel target degrees three and two. Both cokernel targets lie below the old bottom five. The tensor-center argument therefore gives the same common spectator point in both vanishing opens. Their intersection is nonempty in the full target coefficient space.

The newly certified strong-seventeen open is independently nonempty in that same irreducible space, so it intersects those depth opens. On this intersection the strong bottom becomes six and the same quadratic has

    L^2:H_S^6 -> H_S^10 injective,
    L:H_S^7 -> H_S^9 injective.

Adjoining the Darboux pair preserves maximal rank, now sixteen. Coordinate transport gives this conclusion for every prescribed rank-sixteen quadratic, with its own nonempty strong coefficient open. It does not claim that the displayed torus witness already has that depth, or that one coefficient works for all quadratics. No further determinant premise is needed.

## Actual length-two witness

For `X=U plus Cy`, use `sigma=S` and `rho=y L^2`. Both have the required actual exterior degrees. With `y` on the left, write `alpha=alpha6+y alpha5` and `beta=beta4+y beta3`. Direct expansion gives the two rows

    S alpha6-y S alpha5,
    S beta4+y(L^2 alpha6-S beta3).

The septic crosses `y` with a minus sign; the quartic `L^2` is even and introduces no extra sign. The term containing `y` twice is zero. Thus the displayed equations include every component of the actual map.

If both rows vanish, critical injectivity gives `alpha5=0`, and lower injectivity gives `beta4=0`. The remaining equations make `alpha6` a cycle whose `L^2` image is the boundary `S beta3`. The inherited action on `H_S^6` is injective, so `[alpha6]=0`. Degree six has no incoming septic map, hence `alpha6=0` as a form. Lower injectivity then gives `beta3=0`. This proves full-column rank of the stated 21624-to-40392 map without computing it.

The same witness makes `sigma` injective on `Lambda^5 X`, by separating old degree five and `y` times old degree four. Its free-spectator cohomology has support `[6,12]`. Thus the length-one companion is also available.

All entries of the length-two map are polynomial, in fact linear, in the shared pair `(sigma,rho)`. Its full-column-rank locus is a nonempty open in the full irreducible pair space. It can therefore be intersected with additional coefficient opens in the complete auxiliary construction. The final tuple need not preserve the special spectator factorization.

A lower weighted-degree kernel could be multiplied by a suitable auxiliary monomial to a nonzero kernel at degree six. One chosen nonzero component can be preserved because its resulting exterior degree is at most six, below eighteen; different powers of `t` remain separate. Associativity preserves the kernel equation. The degree-six injection therefore gives every lower injection claimed in the source.

## Actual relative cohomology and scope

On the degree-four injection open, projection to `alpha` identifies the length-two kernel with the kernel of multiplication by `rho` from `H_sigma^6` to `H_sigma^11`. There is no incoming boundary in degree six. Anticommutation makes `rho alpha` a cycle whenever `alpha` is a cycle. Its degree-eleven class is zero precisely when `rho alpha` lies in `sigma Lambda^4 X`; then the second row determines the unique `beta`, with the required negative sign.

The target is the actual quotient

    ker(sigma:Lambda^11 X -> Lambda^18 X) / sigma Lambda^4 X.

The outgoing top map is retained. On the generic closed-window open, its rank is one, while lower injectivity and duality give the dimensions 9996 and 28763 stated in the source. Those dimensions are compatible with the constructed injection and are not used as a generic-matrix assumption.

The comparison with the older strong-fifteen construction has the correct scope. Its direct five-auxiliary common-quadratic family has a surviving bottom-times-vector class because the auxiliary cubic gives an odd-dimensional alternating linear pairing. The possible higher old power is zero on the strong old support and is harmless by the exact one-operator model. This restriction does not obstruct the newly supplied independent strong-seventeen coefficient followed by one spectator. Depth inheritance itself cannot supply an unproved strong target, so the new determinant is a substantive premise rather than a redundant spectator argument.

**Final disposition: PASS for the complete strong-seventeen source and the complete eighteen-variable length-two assembly.** The independent certificate establishes the strong target required by the analytic depth argument, which in turn proves condition (Q) and its length-one companion. Acceptance of the separate product premise and a final source-bound assembly remain necessary before claiming the full dimension-41 conclusion. No additional seed, rank probe, or certificate replay is required for these two sources.
