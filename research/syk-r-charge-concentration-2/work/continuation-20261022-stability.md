# Stability and quotient continuation

Date: 2026-10-22. This is the sixth general-theory batch on this date, following [the exceptional-quotient record](continuation-20261022-exceptional.md) and commit 7f7dca1. The [entry](../ENTRY.md) was reread in full. The exact RC proposition remains neither proved nor refuted, and its full quantifiers remain the objective. No finite-parameter enumeration or numerical multiplication-rank computation was performed. The new results below are general mathematical deductions awaiting review; the RC coverage table is unchanged.

The subsequent [annihilator and quotient continuation](continuation-20261022-annihilator.md) closes the nonvanishing proportional quadratic branches for odd $q\ge7$, proves a common cubic-annihilator bound and a uniform quotient staircase, and sharpens the remaining carrier, secondary-map, and socle constraints.

## Exponential rank-stratum deficit

The new route uses quantitative stability of the actual exterior partition tensor. Put

$$
n=3q-1,\qquad A=\Lambda^{q-1}\mathbb C^n,\qquad
B=\Lambda^q\mathbb C^n,\qquad \dim B=2\dim A,
$$

for odd $q\ge5$. Let $\tau(a,b,c)=\operatorname{top}(abc)$, and let $K$ be the kernel of the alternating slice $\tau_\alpha$ for $0\ne\alpha\in A$. If its rank is $\rho$, every complex subspace $T\subset A$ with $\tau(T,K,K)=0$ satisfies

$$
\boxed{\rho-\dim T\ge c\binom{2q}{q}}
$$

for one absolute $c>0$. Taking $T$ to be a smooth constant-rank stratum's tangent space gives the same exponential deficit for its dimension. The two complete proofs are [the exterior-tensor spectrum](exterior-tensor-stability-gap.md) and [the Boolean stability deduction](exterior-rank-stratum-fkn-gap.md).

The spectral calculation decomposes the operator space on $\Lambda^k\mathbb C^n$ into the multiplicity-one highest-weight pieces indexed by $\ell$. Highest-weight replacement operators and direct partition counting compute every cross-slot Gram entry. The infinitesimal stabilizer consists exactly of the common one-body action and scalar balances. On tuples with equal operators in the last two slots, the smallest positive eigenvalue is

$$
\gamma_q=\frac{3q}{4q-2}>\frac34.
$$

Write $\delta=\rho-\dim T$. The normalized tensor projection inequality then approximates the tangent and kernel projections by affine functions of one common Hermitian one-body operator, with total unnormalized squared Hilbert–Schmidt error at most $8\delta/3$. Thus there is no lost exterior-dimension factor in the stability estimate.

After diagonalizing that common operator, [Filmus's balanced-slice FKN theorem](https://arxiv.org/html/1410.7834v3#S3) rounds the two functions to constants, coordinate stars, or coordinate complements. Coupling the rounded projections through the same exterior tensor leaves only $(0,I)$ or matching coordinate complements when the residual is small. The first possibility costs at least the minimal slice rank $\binom{2q}{q}$. For the second, every line star $S$ is isotropic for the actual alternating form, and

$$
\|P_K-P_{S^\perp}\|_{\mathrm{HS}}^2\ge\dim S
=\binom{3q-2}{q-1}\ge\binom{2q}{q}.
$$

This exact isotropic-kernel distance supplies the necessary separation without estimating the slice's condition number. The attempted fermionic reduced-density bound was abandoned: the available degree-dependent constants did not justify the required scale and are not used.

The constant $c$ is expressed in terms of absolute constants in the stated primary FKN theorem. It is positive and uniform in $q$, but its numerical value has not been extracted. Consequently the result beats any prescribed polynomial in $q$ for all sufficiently large odd $q$, with no explicit first order claimed here.

## Moving four-plane consequence

Let $\mathcal B\subset\Lambda^q\mathbb C^{3q-1}$ be failure of degree-$(q-1)$ injection. Over a projectivized nonzero $\alpha$-stratum of rank $\rho$ and affine dimension $t$, the coefficient equation $\alpha C=0$ has fiber codimension $\rho$. Its projective parameter dimension is $t-1$. Hence

$$
\operatorname{codim}\mathcal B\ge c\binom{2q}{q}+1.
$$

For full coefficients on $V=\mathbb C^{3q+3}$, moving a four-plane costs $4(3q-1)=12q-4$. Once the displayed bound exceeds this cost, a single nonempty full coefficient open has injection through degree $q-1$ on every four-plane quotient. The incidence is projective in both the quotient plane and the nonzero annihilator, so the resulting exclusion is open and simultaneous.

This gives two direct restrictions on actual cycles. If $S\subset V$ is a four-plane, then

$$
\operatorname{Ann}(C)^{q+1}\cap(S)^2=0.
$$

Indeed, choose a complement to $S$ and take the least nonzero $S$-degree $j\ge2$ of such a cycle. Its coefficient has degree $q+1-j\le q-1$ on $V/S$ and is killed by $C\bmod S$, contradicting the quotient injection. This excludes the actual realization of the residual cubic coefficient space $\Lambda^3S$: its common annihilator is $(S)^2$. It does not bound that entire square-zero component independently of the physical cycle equation.

Also, for every two-plane $U\subset V$, put $\beta=C\bmod U$. Its degree-$q$ annihilator has zero intersection with the ideal of every two-plane $L\subset V/U$:

$$
\operatorname{Ann}(\beta)^q\cap(L)=0.
$$

The preimage of $L$ is a four-plane in $V$, and the same least-degree argument uses coefficient degrees at most $q-1$. This strengthens the preceding line-factor exclusion. Neither restriction yet excludes all degree-$(q+1)$ classes or proves RC at $N=3q+3$.

## Complete independent quadratic-pencil bound

The other main advance is independent of the implicit FKN constant. For odd $q\ge5$, set $n=3q+1$, $M=\binom nq$. The [independent quadratic-pencil theorem](zero-product-quadratic-pencil.md) proves, for every independent pair $B,C\in\Lambda^2\mathbb C^n$,

$$
\boxed{\dim\{(h,d)\in(\Lambda^q\mathbb C^n)^2:Bd=Ch,\ hd=0\}<M-n^2.}
$$

Including all $2\binom n2$ coefficient parameters still leaves dimension strictly below $M-n$. The equations are intrinsic on the tautological pencil bundle. Proper projective fiber semicontinuity and a Borel-fixed limit reduce every pencil to $\langle xy,xz\rangle$. Expanding both outputs in the three carrier variables retains the full residual equations and all spectator coefficients.

The five leading even forms satisfy three quadratic equations. A rescaling gives their polarization tensor scalar input Grams and a bounded output Gram. The tangent–kernel projection inequality bounds the leading zero locus. A second, collective horizontal wedge-rank estimate controls its rank strata. The next carrier-degree equations impose the required linear constraints on the six higher coefficients. Optimizing the two bounds leaves an explicit gap greater than $n^2$, uniformly for every even $p=q-1\ge4$. No generic-pencil assumption or independent replacement of shared coefficients occurs.

The [earlier quadratic note](zero-product-regular-quadratic-coefficient.md#rank-six-threshold) separately improves the bound for the linear relation space alone: a member of rank at least six suffices. A stabilizer degeneration reduces to a six-dimensional support with ideal Hilbert polynomial $2t^2+10t^3+15t^4+6t^5+t^6$, and the exact spectator coefficient gap exceeds $n^2$ uniformly. The new zero-product theorem covers all independent pencils, including those left by this linear estimate.

Proportional coefficient columns remain. After an output basis change, a single such column can impose only $Bd=0$; its complete fiber includes the large $d=0$ locus, so an unrestricted fiber bound below $M-n$ would be false. The relevant independent, factor-restricted output incidence must still be retained. Lower-input presentations also remain; an arbitrary coefficient base with only degree-one inputs can encode any fixed finite-dimensional zero-product family. The new theorem does not assume that a degree hierarchy removes those base parameters.

## Uniform exceptional-quotient cap

The [restriction-core theorem](restriction-core-quotient-cap.md) is a general conormal statement. Let $Z\subsetneq\Lambda^q\mathbb C^m$ be proper, closed, and invariant. In dimension $m+t$, the locus whose every $m$-dimensional quotient belongs to $Z$ has codimension at least

$$
\binom{q+t}{q}.
$$

The proof pulls back conormals of the actual restriction images. A generic-initial-space hyperplane lemma, with the Kruskal–Katona shadow inequality in the required direction, raises the codimension bound at each step. Using actual image varieties avoids an unsupported smoothness assumption on a larger rank-drop locus.

Apply this to failure of the accepted degree-$(q-1)$ injection seed in dimension $3q-2$. For every moving two-plane quotient of generic full $C$ on $3q+3$ variables, some further three-plane quotient has that seed. Three actual cone injections and exterior duality then give, uniformly for odd $q\ge5$,

$$
d:=\dim H_{C\bmod U}^q\le K_q-1,
\qquad K_q=\frac13\binom{3q}{q}.
$$

This cap is much larger than the existing scalar-action exclusion threshold, but it suffices for a different collective incidence. For a pairwise zero-product three-space $W=\langle\beta,h,u\rangle$, write

$$
S_W=\ker\bigl(W\otimes\Lambda^{q-1}(V/U)\to\Lambda^{2q-1}(V/U)\bigr),
$$

and let $D_W$ be the span of the Cartan contraction relations. Modulo the coefficient directions that annihilate all cohomology, the contraction-generated relation family over each cohomology two-plane has dimension at most $3q+1$. The [collective relation count](exceptional-quotient-collective-relation.md) excludes this whole branch whenever

$$
d\le\binom{3q+1}{q-1}-\frac{5(3q+1)}2.
$$

The new cap always lies below this threshold. Thus every contraction-generated independent-pair obstruction is excluded uniformly. Any remaining independent obstruction must instead have

$$
\dim(S_W/D_W)\ge
2\binom{3q+1}{q-1}-2K_q-5(3q+1)+4.
$$

This is a necessary lower bound on the residual syzygy defect, not a proof that the defect is small. Abstract Hall expansion does not supply the missing result: the note gives explicit matrix-space examples with strict expansion and a moving generic kernel.

The separate [linear triple theorem](zero-product-triple-linear-bound.md) proves that every vector subspace of the pairwise zero-product triple variety on $n\ge3q$ variables has dimension at most $\binom nq$. Slot degeneration, simultaneous physical monomial degeneration, and an expectation over three disjoint subsets prove this sharply. A nonlinear component's tangent space need not lie in that quadratic variety, so the linear bound does not control its dimension or its moduli.

## Normal action and the last socle layer

The [all-line socle theorem](all-line-socle-gap.md) proves that the principal quotient's socle vanishes through degree $2q-2$ under the established all-line lower gap. Unique low-degree primitives and the linear Cartan identity force each purported socle representative to be a boundary. Duality then confines minimal generators of the annihilator to degrees $q,q+1,q+2$.

The missing space $G_\beta=\operatorname{Ann}(\beta)^{q+2}/V\operatorname{Ann}(\beta)^{q+1}$ is exactly the last possible generator layer. At its dual degree $2q-1$, the primitive has degree $q$ and is no longer unique modulo the degree-$q$ annihilator.

The stronger all-two-plane hypothesis now gives a quantitative comparison. For $\beta$ on $n=3q+1$ variables and every line $x$, write $\gamma=\beta\bmod x$. The same socle argument in dimension $3q$ shows that $\operatorname{Ann}(\gamma)$ is generated in degrees $q,q+1$. In the actual cone $\beta=\gamma+xA$, however, only the kernel of multiplication by $A$ on $H_\gamma^{q+1}$ lifts to $H_\beta^{q+1}$. Its omitted dimension is

$$
\rho=h_\gamma^q-h_\beta^q,
$$

by top-wedge transpose duality. The quotient contribution to $G_\beta$ costs at most $(n-1)\rho$, and the residual $x$-part costs at most $\rho$. Thus the appended proof gives

$$
\boxed{\dim G_\beta\le n(h_{\beta\bmod x}^q-h_\beta^q).}
$$

In particular equality of the two cohomology dimensions for one line forces $G_\beta=0$. The sufficient conormal inequality becomes $R>n(2n+\rho)$. No uniform upper bound on $\rho$ has been obtained.

The independent [line-quotient normal-rank identity](line-quotient-normal-rank.md) keeps that primitive ambiguity explicit. For a cycle $a$, a good line $x$, actual normal rank $r_a$, quotient lower action rank $\rho_x(a)$, and raw kernel dimensions $k,k_x$ before and after restriction,

$$
r_a\ge\rho_x(a)-(k_x-k).
$$

The actual cone map has image dimension exactly $k_x-k=\rho$. Thus small normal rank forces sufficient kernel growth on each applicable line quotient. Under the stronger two-plane hypothesis the last generator layer is bounded by that same growth. There is no uniform bound on the growth here, so these are conditional improvements of the incidence inequality rather than a large-kernel closure.

## Remaining direction

The first uniform missing group is still $H_C^{q+1}$ at $N=3q+3$, followed by all-dimensional propagation. The new stability method provides a useful quantitative theorem at the preceding injection boundary, and its physical four-plane consequences should be carried into the remaining cycle geometry. Other direct targets are the non-contraction part of the collective syzygies, the last annihilator-generator multiplicity, and the proportional-column output incidence. None can be replaced by a generic matrix model or a dimension bound for one translated family.

The batch follows the entry's exploration priority. All delegated work reached a terminal state. No independent audit of the complete inherited chain was commissioned, unchanged certificates were not replayed, and no source input or repository instruction was modified. Detailed proofs and their limitations are linked above.
