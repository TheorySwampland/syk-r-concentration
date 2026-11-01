# Research result

Updated 2026-11-01. The exact generic all-$q$, all-$N$ RC proposition remains unresolved. The first completed batch removes the entire scalar body projection of every rank-two raw second-compound source, for all odd $q\ge9$. A separate sharp theorem limits proofs based on acyclic matching of the original exterior-multiplication support. These derivations await independent review; no new complete RC parameter range is claimed.

The [entry](../ENTRY.md), [specified proposition](../input/39-syk-r-charge-concentration.md), and [input authority](../input/README.md) retain their original scope. The preceding unit and pinned cache result are used as starting points, without a new review campaign. The [continuation record](../work/continuation.md) tracks active directions and duplicate routes avoided.

## Scalar projection theorem

Put $q=2h+1$, $r=h+1$, $\dim U=q$, and $Z=E_{2r}\otimes H_2$. For an actual ternary alternating net $\Omega$, let

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z.
$$

Let $t(a)$ denote the rank of the coefficient flattening of a source tensor. The [scalar projection theorem](../work/pencil-geometry.md) proves that, for every odd $q\ge9$, one nonempty actual-net open satisfies

$$
\boxed{K_\Omega a=0,\quad t(a)=2
\quad\Longrightarrow\quad \operatorname{pr}_{b=0}a=0.}
$$

The assertion includes arbitrary scalar depths, symplectic multiplicities, and mixtures with nonscalar labels. Projection can lower coefficient rank; the proof retains those rank drops.

The accepted predecessor bounds the quadratic body shadow of a rank-two raw source by eight. In the scalar apolar module, the new fixed-plane classification through shadow eight leaves only

$$
\langle x^{s-1},x^{s-2}y\rangle,
\qquad
\langle x^{s-1},(xz-y^2)x^{s-3}\rangle.
$$

The first plane was already excluded. On the second, the actual reducible spin witness reduces the remaining equations to the nonzero factor

$$
2j\left(2(j-1)-\frac{s-2}{s+1}\right),
\qquad j\in\{2,3\},\quad s\ge3.
$$

Closed projective incidence then supplies the generic open. The small scalar depths use the accepted complete injections. All these opens lie in the same irreducible space of actual nets.

For odd $q\ge11$, the inherited rank-two possibilities $(c(K),\sigma)=(6,6),(5,6),(5,7)$ therefore have no scalar projection. Their $b=2$ and higher-even-label components remain. The theorem concerns the raw compound: it does not commute scalar projection through eta or remove incoming boundaries, spectator terms, or primitive corrections.

## Sharp original-support matching obstruction

The [matching theorem](../work/morse-route.md) applies for every odd $q\ge3$ and every $N\ge q$. In the usual subset basis, consider acyclic matchings using the original arrows $S\to T$ with $S\subset T$ and $|T\setminus S|=q$, before coefficient-dependent elimination. If $m_p$ counts matched pairs from degree $p$, and $c_p$ counts unmatched vertices, then

$$
m_p\le\binom{N-q}{p},
\qquad
c_p\ge\sum_{j=1}^{q-1}\binom qj\binom{N-q}{p-j}.
$$

One matching attains equality simultaneously in every degree. Thus the smallest total number of unmatched vertices is exactly $2^N-2^{N-q+1}$.

The key witness is a decomposable form whose every Plücker coordinate is positive, so its multiplication matrix has the full original support. Any acyclic matching available from that support is also available for this witness, whose cohomology is known exactly. In particular, at least $q$ degree-one vertices remain, outside the RC window when $N\ge q+3$.

This rules out a proof that leaves only central critical vertices using that original support. It leaves open a nonzero residual Morse differential, a sparse support without a decomposable realization, and coefficient valuations outside the decomposable valuation locus. Any larger nonzero minor must contain both positive and negative coefficients in the literal exterior bases; additive weights on the underlying vector basis cannot separate its determinant terms.

## Remaining objective

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. Even a complete second-compound theorem would leave the higher corrected differential and all-dimension propagation. Current branches pursue the nonscalar rank-two source, stronger full-body growth, a uniform polarized construction, and the geometry of the hyperplane family at a possible first failure. None is substituted for the original universal RC objective.

No finite $(q,N)$ enumeration or numerical rank certificate was used in this batch. The work remains active.
