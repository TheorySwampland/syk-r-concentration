# Research result

Updated 2026-11-01. The exact generic all-$q$, all-$N$ RC proposition remains unresolved. The strongest new result excludes every coefficient-rank-at-most-two raw second-compound source, for all odd $q\ge9$. Thus all three inherited rank-two interfaces are closed. Other results give a uniform obstruction to witnesses with a small linear cover, an exact quotient-pencil constraint at a first failure, and a polarized perturbation model. These derivations await independent review; no new complete RC parameter range is claimed.

The [entry](../ENTRY.md), [specified proposition](../input/39-syk-r-charge-concentration.md), and [input authority](../input/README.md) retain their original scope. The preceding unit and pinned cache result are used as starting points, without a new review campaign. The [continuation record](../work/continuation.md) tracks active directions and duplicate routes avoided.

## Complete rank-two exclusion

Put $q=2h+1$, $r=h+1$, $\dim U=q$, and $Z=E_{2r}\otimes H_2$. For an actual ternary alternating net $\Omega$, let

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z.
$$

Let $t(a)$ denote the rank of the coefficient flattening of a source tensor. The [complete positive-label theorem and its integration](../work/positive-label-rank-two.md) prove that, for every odd $q\ge9$, one nonempty actual-net open satisfies

$$
\boxed{0\ne a\in\ker K_\Omega\quad\Longrightarrow\quad t(a)\ge3.}
$$

This closes all inherited rank-two possibilities $(c(K),\sigma)=(6,6),(5,6),(5,7)$, including regular and singular pencils and the strict response-kernel inclusion in $(5,6)$. The proof always uses the compound of one actual net.

For every positive even body label, the same irreducible spin net excludes all tensors of coefficient rank at most two, without a shadow bound. A hypothetical closed projective kernel locus has a Borel-fixed tensor. Its coefficient plane is either two highest lines or a two-step raising chain. The first case is excluded by independent actual compound rows; the chain case retains both ordinary and exceptional body multiplication. In the exceptional case the decisive row is uniformly

$$
HH A+FH B=\frac{n(n+2)}2\,\tau\delta^k\ne0,
\qquad n=2h\ge8.
$$

Full source relations, all depths, and every symplectic multiplicity are retained. Projection to one body channel can lower coefficient rank; rank one is included in the exclusion. Proper projection gives the required actual-net open, which is intersected with the scalar open below.

### Scalar component

The [scalar projection theorem](../work/pencil-geometry.md) proves, on a nonempty actual-net open,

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

Together with the positive-label theorem, this exhausts the complete even body degree. The result concerns the raw compound: it does not commute projection through eta or remove incoming boundaries, spectator terms, or primitive corrections.

The [higher-label body theorem](../work/body-growth.md) and [label-two classification](../work/body-label-two.md) retain useful separate structure of the small-shadow planes and exceptional pencil. The [polar relation theorem](../work/response-six.md) identifies a Hankel kernel for an actual binary restriction and gives a conditional response bound of eight. That auxiliary condition is no longer required to close rank two.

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

## Linear-cover obstruction

For an $n$-dimensional subspace $L\subset V$, put $I_L=L\wedge\Lambda^{q-1}V$. The [linear-cover theorem](../work/linear-cover-obstruction.md) proves, for every coefficient $C\in I_L$ and $N\ge nq$,

$$
\boxed{h_C^{n+k}\ge\binom{N-n}{k}\quad(0\le k\le q-2),
\qquad
h_C^{n+q-1}\ge\binom{N-n}{q-1}-n.}
$$

If also $N>2n+q$, the entire family fails the displayed RC profile. The adjacent nonzero degree handles the possible odd-$N$ zero-index residue. These are structured-family obstructions, not generic counterexamples.

The proof constructs a disjoint-volume seed at which the common cycles $\operatorname{vol}(L)\wedge\Lambda^k(V/L)$ are independent in cohomology and the incoming cohomology vanishes. A Laurent-series primitive can then have its poles removed, proving persistence under every deformation within $I_L$. Upper semicontinuity supplies the dimension bound at every target coefficient. Individual named cycles may become boundaries at special targets; the all-coefficient assertion is about dimensions.

An optimized seed proves $h_C^n\ge1$ under the weaker sufficient condition $N\ge q(n-q+1)$ when $n\ge q+1$, with the smaller $n$ treated separately. In particular,

$$
\boxed{N=3q+3,\quad \dim L\le q+1,\quad C\in I_L
\quad\Longrightarrow\quad C\text{ fails RC}.}
$$

Thus a first-wall witness must leave every such small linear-cover ideal. The [equal-half bidegree theorem](../work/cartan-form.md) gives another uniform obstruction, including Cartan cubics of all cotangent Lie algebras in its stated range.

## Actual quotient pencil at a first failure

The [quotient-divisor theorem](../work/global-obstruction.md) first applies to every coefficient in every even dimension: its tied-residue quotient complex on $\mathbb P(V)$ has rank-zero virtual class but nonzero first Chern class $-D_{N,q}H$. Its bad-quotient locus meets every projective line; a proper such locus has a divisor. This is compatible with RC's free odd-dimensional tied residue.

At a possible first failure $N=2p+q+1$, restricting the quotient family to a general projective line gives the actual even-action pencil

$$
M(s,t):H_{C_0}^p\otimes\mathcal O
\longrightarrow(H_{C_0}^p)^*\otimes\mathcal O(1),
\qquad M(s,t)=s\overline B_0+t\overline B_1,
$$

where $C_0$ is the concentrated coefficient in dimension $N-2$ and both multipliers act on its actual cohomology. Write $D=\dim H_{C_0}^p$, let $r$ be the generic kernel dimension, and split the kernel bundle as $\bigoplus_{i=1}^r\mathcal O(-a_i)$, $a_i\ge0$. The endpoint torsion divisor has degree

$$
\boxed{\delta=D-r-2\sum_i a_i\ge0,
\qquad \dim H_C^p\le\#\{i:a_i=0\}.}
$$

The zero indices are exactly constant common-kernel vectors of the two actual multipliers. Saturation $\dim H_C^p=r$ forces all indices to vanish, $\delta=D-r$, and a trivial global reflexive endpoint sheaf. The inherited common-variable repair already rules out $r\le1$ at a genuine first failure. Larger constant kernels remain open, and the two-variable coefficient term, which disappears in line quotients, can still affect ambient cohomology.

## Polarized perturbation model

The [paired-volume theorem](../work/block-transfer.md) constructs an actual even strong Lefschetz two-form on the full cohomology of disjoint paired $q$-volume blocks. Adding an even spectator space gives the [uniform model](../work/uniform-construction.md) in every even dimension. Its first odd perturbation is a fully specified exterior action on the tensor product of the actual truncated block modules. Concentration of that first transferred complex would suffice for full generic RC; its required rank is unproved.

The simplest completion by one extra generator times a Lefschetz power has an exact cone profile and fails RC in the stated growing range. There is also no homogeneous contraction commuting with the even Lefschetz operator: the seed is primitive, while a contraction must send it to $1$. Hence higher transfer terms and corrections to the transported even action cannot be omitted. The linear-cover theorem above excludes a further broad class of cubic simplifications, including all their higher transfers.

## Remaining objective

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. The next raw-source problem is coefficient rank at least three and the actual coefficient-span-image dimension required by eta incidence. The quadratic body shadow does not replace the third-plus-fourth exterior evaluation rank. Even a complete second-compound theorem would leave the higher corrected differential and all-dimension propagation. The new rank bound and the independent construction and quotient results do not replace those obligations.

The [rank-space obstruction](../work/eta-rank-space.md) proves that minimum coefficient rank alone cannot supply the missing incidence bound: its sharp fiber estimate gives a lower, rather than upper, bound on the span-image dimension. An explicit abstract subspace in the same exterior ambient space has constant rank three and survives every eta. It is not asserted to arise from an actual net; the actual compound equations must provide the additional constraint.

No finite $(q,N)$ enumeration or numerical rank certificate was used in this batch. The work remains active.
