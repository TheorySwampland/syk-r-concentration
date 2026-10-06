# Independent review of the eighteen-dimensional cubic-septic product

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian`), uninvolved in the product construction, coefficient choice, and original computation. Verdict: **PASS for the complete product statement, actual integer witness, bounded certificate, rational lift, and nonempty full coefficient open**. No correction to the frozen source is required. The nonic dimension-43 assembly is reviewed separately.

## Frozen artifact

| Artifact | SHA-256 |
| --- | --- |
| [Complete product source](cubic-septic-product-eighteen.md) | `767760e88a0684fbe704f2f253df7eae798d23e2dc71a7b70f750ee02cd88785` |
| [Author generator](cubic-septic-product-eighteen.py) | `a296c8beb8c649e8c5e9b7be6bbbe9bdc07d20b05bbd4bf6c18d8acf7755a841` |
| [Author certificate](cubic-septic-product-eighteen.json) | `de71de51d92dab2d0d6858c0b6b29d7e466ff5b403706722e8d61cb7ca8055d6` |
| [Independent reconstruction](cubic-septic-product-eighteen-independent.py) | `2b0c68f7ede2cd127e776e3dd9c014e7e7943331b61c0a4e25646ff0e92f24c1` |
| [Independent native verifier](cubic-septic-product-eighteen-independent.cpp) | `433bb30db2cc6f8fd138cd6665ebc71ff6c6df0f219a26df8aa94b4e728fd3be` |
| [Independent output](cubic-septic-product-eighteen-independent.json) | `0259ee827830f1ae7a1a7441b0b8c55a7e265a78aaf61e67d38ece78d7d59cc1` |

The complete product source and JSON data were read after their READY freeze. The independent reconstruction and successful replay were completed before the author's generator was read. That generator was then read in full for a separate source audit. It was never imported, executed, or used to supply reconstruction routines. The independent computation uses standard-library Python and a new exact native modular elimination routine, without FLINT or floating-point arithmetic. All frozen hashes were checked unchanged after review.

## Literal coefficient and pairing reconstruction

The independent reconstruction starts from the stated SHA-256 coefficient rule, with increasing exterior monomials on $x_0,\ldots,x_{17}$. It checks every zero and nonzero coefficient against the explicit certificate arrays: 699 nonzero cubic coefficients and 27215 nonzero septic coefficients.

For each ten-element support, it sums over the 120 ways to choose its cubic sub-support. The complementary seven-set supplies the septic coefficient. The sign is independently computed from the positions of the selected three labels within the sorted ten-set and checked against its literal permutation. This reconstructs all 5250960 integer summands and gives precisely 43368 nonzero coefficients of $T=\Psi\sigma$. The increasing `mask:value` serialization of those coefficients has SHA-256

```text
48f7931f9d103b0a8a681b05acc46972233b187276673901339d981d6342e924
```

The pairing is reconstructed independently by eight-element supports. For each of the 43758 such supports, its ten-element complement supplies a product coefficient. The sign of moving that complement before the eight selected labels is checked against a literal eighteen-label permutation. The 35 unordered partitions of the eight labels into two quartics then give the pairing entries, with their local signs checked separately. This accounts for all 1517880 nonzero unordered entries. Overlapping quartic supports have zero entry; all remaining entries have the actual volume sign of $(J,A,B)$. The construction is symmetric because interchanging two quartic inputs has sign $(-1)^{16}=1$.

The incoming map is independently built as $K(v)=\Psi v$, with every one of its 12240 possible signed coordinate contributions checked from the literal cubic-plus-vector order. This reproduces the omitted lexicographic row indices

$$
I=\{0,1,\ldots,16,120\}
$$

and their stated masks. Direct small Python elimination gives

$$
\det K_I\equiv270\pmod{65521}.
$$

The large retained block is exactly the principal minor on the other 3042 quartics. Its signed little-endian 32-bit integer serialization has SHA-256

```text
190767f7516c404e32c1439458649b6f9622e784d241b250e4072786b65f9bc5
```

The two small omitted-coordinate border blocks are also reconstructed. Using these blocks and the incoming map, the native verifier checks every component of the full identity $BK=0$ over the integers: all $3060\cdot18=55080$ scalar equations vanish. This is stronger than a modular-only radical check and uses the same actual coefficients as the determinant.

## Exact determinant replay

Trial division verifies that 65521 is prime. The independent native routine performs ordinary modular Gaussian elimination with row pivoting on the specified 3042-dimensional principal minor. It records each row-swap sign and multiplies all nonzero pivots. The arithmetic is integer and exact: every residue is less than 65521, and the product bound $(65521-1)^2<2^{32}$ justifies the unsigned 32-bit products used before reduction. Incoming-kernel dot products use signed 64-bit integers, well above the elementary bound from 120 product summands of coefficient magnitude at most nine.

Before the actual replay, the native determinant routine is checked against literal Leibniz determinants on six small symmetric examples, including the empty determinant, singularity, zero diagonal pivots requiring swaps, and a six-dimensional example. These checks do not use the author routine.

The one actual replay returns

$$
\boxed{\det(B|_S)\equiv13064\pmod{65521}},
$$

with 3042 nonzero pivots and 664 row swaps. This agrees with the frozen certificate. The retained command completes the coefficient reconstruction, all sign checks, all incoming-kernel equations, and the determinant in about six seconds:

```sh
uv run python research/syk-r-charge-concentration/msg/cubic-septic-product-eighteen-independent.py
```

No historical certificate was replayed. No auxiliary matrix with 41226 columns and no physical nonic multiplication matrix was formed.

## Proof consequence and scope

The nonzero incoming minor proves $\dim\Psi X=18$ over $\mathbb Q$. The identity $\Psi^2=0$ puts that subspace in the radical of the actual symmetric pairing, giving rank at most $3060-18=3042$. The nonzero principal minor proves rank at least 3042. Both determinants are integers, so their nonzero residues certify their rational nonvanishing. Hence the actual rational product has rank exactly 3042 and its entire quartic kernel is exactly $\Psi X$.

The coordinate-complement explanation is also correct: projection onto $I$ is an isomorphism on $\Psi X$, so the span of the remaining coordinate quartics is complementary to that incoming image. Both certified minors are polynomials in the original cubic and septic coefficients. Their common nonvanishing defines a nonempty open in the full irreducible pair space; on it the same exact rank and kernel description hold.

The optional universal rank upper bound in the source is valid. Cubic degree-one injection holds on a nonempty dense open, giving the upper bound on a dense open of pair space. Vanishing of every larger minor then extends that rank bound to every pair. The particular certified pair does not require this density argument, because its own incoming injection was directly checked.

The source correctly separates this product theorem from any nonic GCW conclusion and does not require the displayed integer pair itself to satisfy every later cubic or septic generic condition. Those additional opens can instead be intersected with the now verified full pair-space open. No rank theorem in other dimensions, and no universal RC assertion, follows from this review.
