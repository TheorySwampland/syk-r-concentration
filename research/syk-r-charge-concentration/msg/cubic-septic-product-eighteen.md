# A cubic-septic product with exactly its incoming quartic kernel

Date: 2026-10-06. Status: exact integer witness from one bounded modular test, frozen for fresh independent replay and proof review. The parent proposed the rank target and the incoming-coordinate choice of principal minor. Lacia constructed the actual coefficient tuple and performed the single authorized test after the analytic assembly criterion passed a separate contributor audit. No full auxiliary or physical nonic matrix was constructed.

## Statement

There are actual integer forms $\Psi\in\Lambda^3X$ and $\sigma\in\Lambda^7X$ on an eighteen-dimensional space $X$ such that

$$
\boxed{\operatorname{rank}\bigl((\Psi\sigma)\wedge-:\Lambda^4X\to\Lambda^{14}X\bigr)=3042,}
\qquad
\boxed{\ker\bigl((\Psi\sigma)\wedge-\bigr)=\Psi X.}
$$

The source and target both have dimension $\binom{18}{4}=3060$, and the displayed kernel has dimension eighteen. These conditions hold on a nonempty open of the full irreducible pair space $\Lambda^3X\times\Lambda^7X$.

## Actual pairing and incoming kernel

Fix the volume $x_0x_1\cdots x_{17}$ and represent the map by

$$
B(a,b)=[\Psi\sigma ab]_{\mathrm{vol}},\qquad a,b\in\Lambda^4X.
$$

This pairing is symmetric, since both inputs have degree four. Every vector $\Psi x$ lies in its radical because $\Psi^2=0$. Whenever the incoming map

$$
K_\Psi:X\to\Lambda^4X,\qquad x\mapsto\Psi x
$$

has rank eighteen, therefore, $\operatorname{rank}B\le3060-18=3042$.

The incoming rank-eighteen locus is nonempty: for example, accepted cubic concentration in dimension eighteen gives injection in degree one. It is open and dense in cubic coefficient space. Thus the rank bound holds on a dense open of the full pair space, and closedness of a matrix rank upper bound extends it to every pair if desired. The particular witness below instead verifies its own incoming rank directly, so its rational upper bound does not need this generic argument.

## Integer coefficient rule

Represent an increasing exterior monomial by the integer mask of its support in $\{0,\ldots,17\}$. For each mask $M$ of size $d=3$ or $7$, put

$$
c_d(M)=\left(\operatorname{BE}_4\operatorname{SHA256}
\bigl(\texttt{cubic-septic-product-eighteen:1:}d\texttt{:}M\bigr)\bmod7\right)-3.
$$

The values $d,M$ use ordinary decimal strings, and $\operatorname{BE}_4$ reads the first four digest bytes as an unsigned big-endian integer. Define

$$
\Psi=\sum_{|M|=3}c_3(M)x_M,
\qquad
\sigma=\sum_{|M|=7}c_7(M)x_M.
$$

This specifies one actual tuple. The [certificate JSON](cubic-septic-product-eighteen.json) also contains its complete nonzero integer coefficient arrays. There are 699 nonzero cubic coefficients and 27215 nonzero septic coefficients. Their literal signed exterior product has 43368 nonzero integer coefficients.

The [verification script](cubic-septic-product-eighteen.py) computes that exterior product over the integers before reducing matrix entries. It does not use independent formal variables for the entries of $B$.

## Coordinate complement and determinant

Order quartic basis monomials lexicographically by increasing support. Over the prime $65521$, an invertible coordinate projection of the actual incoming map is given by the eighteen row indices

$$
I=\{0,1,\ldots,16,120\}.
$$

The corresponding incoming minor has

$$
\boxed{\det (K_\Psi)_I\equiv270\pmod{65521}\ne0.}
$$

Let $S$ be the coordinate span of the other 3042 quartics. The nonzero incoming minor means that $S$ is complementary to $\Psi X$: projecting onto the omitted coordinates is an isomorphism on the incoming image. This is why these particular coordinates are omitted; an arbitrary leading principal minor could be forced singular even at maximum rank.

For disjoint quartic supports $A,B$, let $J$ be their ten-element complement. The pairing entry is the actual coefficient of $x_J$ in $\Psi\sigma$, multiplied by the sign ordering $(J,A,B)$ into the full increasing support. Intersecting supports give zero. The bounded test constructs only $B|_S$ and obtains

$$
\boxed{\det(B|_S)\equiv13064\pmod{65521}\ne0.}
$$

All coefficients are integers, so both minor determinants remain nonzero over $\mathbb Q$. The first proves $\dim\Psi X=18$ and hence $\operatorname{rank}B\le3042$. The second proves $\operatorname{rank}B\ge3042$. Equality follows, and the already contained eighteen-dimensional subspace $\Psi X$ is its entire kernel.

Both nonvanishing conditions are polynomial conditions in the original cubic and septic coefficients. Their intersection is therefore a nonempty full pair-space open. It may be intersected with other independently established nonempty opens, such as cubic concentration and specified septic injections. The particular integer tuple is not asserted to satisfy those additional conditions without that open-intersection argument.

## Replay and scope

The complete bounded replay command is

```sh
uv run --with python-flint python research/syk-r-charge-concentration/msg/cubic-septic-product-eighteen.py
```

The author run constructed the actual principal minor in about six seconds and finished its determinant in about ten seconds overall. These timings are historical metadata, not mathematical premises. There was one tuple and one 3042-dimensional determinant, together with the small incoming minor. No $41226$-column auxiliary matrix or physical nonic matrix was evaluated.

| Artifact | SHA-256 |
| --- | --- |
| `cubic-septic-product-eighteen.py` | `a296c8beb8c649e8c5e9b7be6bbbe9bdc07d20b05bbd4bf6c18d8acf7755a841` |
| `cubic-septic-product-eighteen.json` | `de71de51d92dab2d0d6858c0b6b29d7e466ff5b403706722e8d61cb7ca8055d6` |

A new RC dimension additionally requires the complete string and coefficient-repair assembly. This product theorem alone makes no generic RC claim, no claim about a prescribed positive characteristic, and no claim about product ranks in other dimensions. Fresh independent reconstruction and whole-proof review are required before promotion.
