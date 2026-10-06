# Independent review of the sixteen-dimensional cubic-septic product

Date: 2026-10-06. Reviewer: `/root/critical_pfaffian`, uninvolved in the product construction and its original computation. Status: **PASS** for the complete product statement, its actual integer witness, its bounded certificate, and its characteristic-zero and coefficient-open consequences. No correction to the frozen source is required. The nonic physical assembly is a separate statement and receives a separate review.

## Frozen source

| Artifact | SHA-256 |
| --- | --- |
| [Complete product source](cubic-septic-product-sixteen.md) | `78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53` |
| [Author generator](cubic-septic-product-sixteen.py) | `9c4ccea6197e23850714083c388c57f59a6fef2ec4c1588119df931739d2161b` |
| [Author certificate](cubic-septic-product-sixteen.json) | `07d1b4d93a1ff9d0f6e0972d5ce86e4cfaa4fd3600941926aa08ee7223304bb3` |
| [Independent verifier](cubic-septic-product-sixteen-independent.py) | `cb026823d711a7928443bd5f6fa50c96f217a3bd9bcc865d751c6945af714939` |
| [Independent output](cubic-septic-product-sixteen-independent.json) | `a3843c1cafe3ab602a07f62791d27551c5889efd07c1cf820bb4c07bdf614e8a` |

The reviewer read the complete mathematical source and the explicit JSON data, then wrote and successfully executed the independent verifier while the author's generator was still unread. Only after that successful replay did the reviewer read the complete author generator for a separate source audit. The independent verifier neither imports nor executes that generator and uses no FLINT rank or determinant routine. The source and artifacts were unchanged at the final hash check.

## Reconstruction

The coefficient rule is unambiguous with supports represented by bit masks using $x_0,\ldots,x_{15}$: every size-$d$ mask receives the signed integer obtained from the first four big-endian SHA-256 bytes of the stated decimal string, modulo seven and minus three. Independent reconstruction agrees with every explicit nonzero JSON coefficient, including all omitted zero coefficients: 477 nonzero coefficients in degree three and 9830 in degree seven.

For every increasing ten-element support $K$, the independent verifier sums over its 120 three-element subsets $A$, taking the complementary seven-element subset $K\setminus A$ and the actual exterior sign of $(A,K\setminus A)$. This computes all 960960 signed summands without treating product coefficients as independent parameters. The resulting integer ten-form has 7927 nonzero coefficients. Its canonical nonzero coefficient list, serialized as increasing `mask:value` lines, has SHA-256

```text
a8e0a4c840a762ec86c41980518b116860df823f157565713b9a61774cca7eff
```

The cubic basis is the list of increasing triples in lexicographic order. The verifier reconstructs the complete $560\times560$ volume pairing over the integers. For each of the 80080 disjoint unordered pairs of cubic supports, the sign computed from the selected labels is independently checked against the inversion count of the literal concatenation $(K,A,B)$. Entries on intersecting supports are zero. The matrix is alternating, and direct integer multiplication by the actual cubic coefficient vector gives zero in all 560 coordinates. The row-by-row integer matrix serialization has SHA-256

```text
154c4d165ce8385c2feef7de03c25fc26bf2d464b63f060301656cf617dad74b
```

## Bounded certificate

Trial division independently verifies primality of 65521. The retained verifier extracts exactly the leading principal minor indexed by $0,\ldots,557$; the omitted supports are $(12,14,15)$ and $(13,14,15)$ as claimed.

The determinant is checked by an independent alternating block elimination. A pivot block $\left(\begin{smallmatrix}0&a\\-a&0\end{smallmatrix}\right)$ updates the remaining entries by

$$
A_{ij}\longmapsto A_{ij}+
\frac{A_{k+1,i}A_{k,j}-A_{k,i}A_{k+1,j}}{a}.
$$

Simultaneous row and column transpositions are recorded with their Pfaffian sign. The implementation checks the four-by-four identity $\operatorname{Pf}(A)=a_{12}a_{34}-a_{13}a_{24}+a_{14}a_{23}$ on cases that also exercise pivot swaps and singularity, and checks a six-dimensional block example. The actual minor produces 279 nonzero pivots and

$$
\operatorname{Pf}(B_{0:557})\equiv58540\pmod{65521},
\qquad
58540^2\equiv52258\pmod{65521}.
$$

This matches the claimed nonzero determinant. The bounded command completed in about four seconds:

```sh
uv run python research/syk-r-charge-concentration/msg/cubic-septic-product-sixteen-independent.py
```

No previously accepted certificate was replayed. No auxiliary matrix of size 9949, and no physical nonic multiplication matrix, was constructed.

## Mathematical consequence

The displayed pairing is exactly the exterior-dual representation of multiplication by the actual ten-form $\Psi\sigma$. Since its cubic inputs have odd degree, it is alternating. Its cubic coefficient vector is in the radical by $\Psi^2=0$. For nonzero $\Psi$, the even-dimensional alternating matrix has positive even corank, hence corank at least two; for $\Psi=0$, it is zero. This proves the universal upper bound 558 over characteristic zero and every field of odd characteristic without using the author's computed rank.

The certified minor is an integer polynomial in the actual cubic and septic coefficients. Its nonzero value modulo 65521 implies that the same integer minor is nonzero over $\mathbb Q$. Thus the displayed rational pair has rank exactly 558. The nonvanishing locus of this minor is a nonempty open in the full irreducible pair space $\Lambda^3X\times\Lambda^7X$, and all pairs there have rank exactly 558 by the universal bound. It can be intersected with independently proved nonempty opens in that same pair space.

The source correctly does not assert that its particular integer pair satisfies those additional conditions. It also does not infer a nonic GCW or RC theorem from the product rank alone. Those distinctions are necessary and are preserved.
