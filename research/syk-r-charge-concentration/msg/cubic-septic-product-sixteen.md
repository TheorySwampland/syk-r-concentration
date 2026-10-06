# A cubic-septic product with minimal cubic corank

Date: 2026-10-06. Status: exact integer construction with one bounded modular certificate, frozen for fresh independent replay and proof review. Lacia formulated and computed the product witness after the parent authorized one test of the 560-dimensional pairing. No full auxiliary or physical nonic multiplication matrix was constructed, and no previously accepted certificate was replayed.

## Statement

Let $X$ have dimension sixteen. There exist actual integer exterior forms

$$
\Psi\in\Lambda^3X,\qquad\sigma\in\Lambda^7X
$$

for which

$$
\boxed{\operatorname{rank}\bigl((\Psi\sigma)\wedge-:\Lambda^3X\to\Lambda^{13}X\bigr)=558.}
$$

Both spaces have dimension $\binom{16}{3}=560$, so the corank is exactly two. This is the largest possible rank for such a product. The pairs attaining it form a nonempty open in the full irreducible coefficient space $\Lambda^3X\times\Lambda^7X$.

## Universal upper bound

Fix the volume $\mathrm{vol}=x_0x_1\cdots x_{15}$. Exterior duality represents the multiplication map by the alternating pairing

$$
B_{\Psi,\sigma}(a,b)=[\Psi\sigma ab]_{\mathrm{vol}},
\qquad a,b\in\Lambda^3X.
$$

It is alternating because interchanging the two cubic inputs contributes $(-1)^9=-1$. Moreover $\Psi$ is in its radical, since $\Psi^2=0$. If $\Psi\ne0$, the corank is positive and even, so it is at least two. If $\Psi=0$, the entire matrix is zero. Therefore the rank is at most 558 for every pair over characteristic zero and over every field of odd characteristic.

## Actual integer coefficient

Use increasing exterior monomials and represent a support by the integer mask of its sixteen set bits. For degrees $d=3,7$ and every size-$d$ mask $M$, define

$$
c_d(M)=\left(\operatorname{BE}_4\operatorname{SHA256}
\bigl(\texttt{cubic-septic-product-sixteen:1:}d\texttt{:}M\bigr)\bmod7\right)-3.
$$

Here $d$ and $M$ are their ordinary decimal strings, and $\operatorname{BE}_4$ interprets the first four digest bytes as an unsigned big-endian integer. Set

$$
\Psi=\sum_{|M|=3}c_3(M)x_M,
\qquad
\sigma=\sum_{|M|=7}c_7(M)x_M.
$$

This fixes a single coefficient tuple, rather than a search distribution. The [certificate JSON](cubic-septic-product-sixteen.json) also contains its full explicit nonzero integer arrays. There are 477 nonzero cubic coefficients and 9830 nonzero septic coefficients. Their literal exterior product has 7927 nonzero integer coefficients.

The [verification script](cubic-septic-product-sixteen.py) forms this actual product with exterior signs before reducing modulo a prime. It does not replace coefficients of the product or of the pairing by independent entries.

## Modular certificate and lift

Order the 560 cubic basis monomials lexicographically by their increasing triples. If supports $A,B$ intersect, the corresponding matrix entry is zero. Otherwise put $K=[16]\setminus(A\cup B)$. The entry is the actual coefficient of $x_K$ in $\Psi\sigma$, multiplied by the sign that orders the concatenation $(K,A,B)$ into $(0,\ldots,15)$. This is exactly the displayed volume pairing.

The frozen output over the prime $65521$ is

$$
\operatorname{rank}B=558,
\qquad
\boxed{\det B_{\{0,\ldots,557\},\{0,\ldots,557\}}\equiv52258\pmod{65521}\ne0.}
$$

Thus the certified minor is simply the leading principal minor of size 558; the omitted cubic supports are $(12,14,15)$ and $(13,14,15)$. The script additionally verifies directly that the actual cubic coefficient vector is in the kernel. The universal alternating argument supplies the upper bound independently of the computational rank routine.

All coefficients and matrix entries are integers. Therefore the nonzero modular minor proves that the same integer minor is nonzero over $\mathbb Q$, giving rank at least 558 there. The universal upper bound gives equality. Since this minor is a polynomial in the actual cubic and septic coefficients, its nonvanishing defines a nonempty full pair-space open. It may be intersected with other independently established nonempty coefficient opens; no claim is made that the particular displayed integer pair already satisfies every such additional condition.

The bounded replay command is

```sh
uv run --with python-flint python research/syk-r-charge-concentration/msg/cubic-septic-product-sixteen.py
```

This was one deterministic tuple and one matrix of size 560. The construction does not assert an analytic formula for the generic rank in other dimensions or for other source degrees.

## Frozen artifact

| Artifact | SHA-256 |
| --- | --- |
| `cubic-septic-product-sixteen.py` | `9c4ccea6197e23850714083c388c57f59a6fef2ec4c1588119df931739d2161b` |
| `cubic-septic-product-sixteen.json` | `07d1b4d93a1ff9d0f6e0972d5ce86e4cfaa4fd3600941926aa08ee7223304bb3` |

The new nonic dimension requires its separate string, coefficient-choice, and physical assembly argument. This product statement alone is not an RC theorem. A fresh uninvolved replay and whole-proof review are required before using this rank as an accepted premise.
