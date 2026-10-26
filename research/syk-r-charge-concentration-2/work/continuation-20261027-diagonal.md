# Diagonal continuation

Date: 2026-10-27. Author: Lacia research team.

The [unit entry](../ENTRY.md) was reread in full after resumption. The exact [RC proposition](../input/39-syk-r-charge-concentration.md) remains neither proved nor refuted. This batch uses general arguments and no further finite-instance enumeration or numerical rank certificates. The results below have complete written arguments but await independent review.

The preceding [primitive continuation](continuation-20261025-primitive.md) left generic constant-kernel vanishing, the full secondary Schur complement, and the projected fixed-column conormal bound unresolved. This batch proves the first of those statements for every odd $q\ge5$. Positive-degree compatible kernels remain, so the fixed-column generator defect and RC do not yet vanish.

## Constant kernel

Set $q=2s+3$, $\dim W=6s+6$, $D=L^s$ for a symplectic form $L$, and let

$$
M=(D:\Lambda^qW\longrightarrow\Lambda^{2q-3}W)^{-1}.
$$

For the same actual coefficients $\alpha\in\Lambda^{q-1}W$ and $\beta\in\Lambda^qW$, the homogeneous fixed-column matrix is

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha).
$$

The [diagonal mixed theorem](20261027-diagonal-mixed-constant-kernel.md) proves

$$
\boxed{
\bigcap_{\tau,v}\ker T_{\tau,v}=\mathbb CD
\quad\text{for generic full }(\alpha,\beta),\quad q\ge5\text{ odd}.
}
$$

The proof has three actual coefficient steps.

* The [diagonal singleton theorem](20261027-diagonal-singleton-primitive-injection.md) allows an arbitrary real diagonal coefficient $\alpha$ in the paired Boolean algebra. Its primitive multiplication map is generically injective on every nonzero singleton sector. The sector calculation has coefficient and target equal to one irreducible symmetric-group module; explicit harmonic products activate every source summand, and the invariant rank-stratum slope is at most one, including its equality case. Compact reality then forces every constant infinity-radical vector into the all-paired source.
* For paired sources, the mixed term in the single odd coefficient decomposes into actual blocks $\operatorname{id}_{V_S}\otimes\mathsf M_U(u)$, with $|S|=2s+1$, $|U|=s+2$, and $\dim V_S=2^{2s+1}$. One coefficient whose orientation vectors span each $s+2$ dimensional multiplicity space detects every matrix $\mathsf M_U(u)$ at once. The note constructs that coefficient explicitly, using only $s+2$ singleton orientations in each block.
* The prior positive-power radical and universal row theorem show that the infinity equations together with these mixed matrices inject on the fixed paired source at one power coefficient. That joint rank-open condition continues to arbitrary diagonal coefficients, even though their individual kernel dimensions can jump. It intersects the singleton-injection open in real points. The resulting witness uses the same $\beta$ in both mixed terms and already kills every reduced constant vector.

The witness requires no balancedness. Its stacked polynomial coefficient matrix has a nonzero maximal minor in the full $(\alpha,\beta)$ space, so the new open intersects the previously proved balanced and surjective-column opens there. No balanced witness inside the special power family is needed.

The [exact consequence](fixed-column-constant-kernel-consequence-20261027.md) removes the entire pure-$W$ forced socle subspace

$$
(\Lambda W/(D))^{q-3},\qquad
\dim=\binom{3q-3}{q-3}-1,
$$

from the kernel of the fixed-column socle obstruction. Conditional on the separate generic-corank-one hypothesis, the primitive reduced kernel degree is now at least one and

$$
\dim G_D\in\{0,1,3q-2\}.
$$

The corank-one hypothesis is not established here. Constant-section vanishing does not determine pointwise nullity or remove the remaining linear and quadratic compatible sections. The separate [one-singleton reduction](20261027-one-singleton-row-reduction.md) gives exact linked Boolean maps for the direct power-family row problem and rules out several sparse or pure-Lagrangian coefficient choices. It does not prove injectivity of that full power-family row map; the new constant-kernel theorem uses the broader diagonal coefficient family.

## Actual multiplier growth

Let $\gamma\in\Lambda^qR$ be balanced, $\dim R=3q-2$, and let $0\ne b\in H_\gamma^{q+1}$. Put $\rho(b)=\dim(\Lambda^{q-3}R\,b)$. The [low-degree primitive theorem](low-degree-primitive-rank-and-high-strand-20261027.md) proves

$$
\dim(\Lambda^aR\,b)\ge\binom{2q-3}{a}
\qquad\left(0\le a\le\frac{q-3}{2}\right).
$$

Balanced injection makes the actual mixed primitive bracket literally zero in this range. Monomial reconstruction then supplies the lower bound, including principal boundaries. Every one of these cyclic pieces gives an injective family of linear-strand classes in the same saturated quadratic image. If that image has generic rank $h$ and $M_h=\binom{h+2}{2}$, the joint inequalities force

$$
M_h\ge\max\{q-1,2q-10\}.
$$

Define

$$
H_q=\left\lceil
\frac{\sqrt{8\max\{q-1,2q-10\}+1}-3}{2}
\right\rceil.
$$

The actual contraction shadow gives the uniform improvement

$$
\boxed{
\rho(b)\ge H_q(q-2)-\binom{H_q}{2}
=2q^{3/2}-O(q).
}
$$

The separate [generic low-strength theorem](generic-low-strength-primitive-rank-20261027.md) excludes every nonzero strength-two primitive bracket in a slightly larger degree. A coefficient-wide incidence estimate and the same strand comparison yield

$$
\boxed{
\rho(b)\ge\left(\sqrt{\frac{41}{10}}-o(1)\right)q^{3/2}
\quad\text{for generic coefficients and all their nonzero columns}.
}
$$

This asymptotic refinement uses an additional generic open and has no claimed explicit first $q$. The all-balanced bound above is independent of that refinement. Neither theorem estimates the dimension of the remaining multiplier-rank strata.

## Primitive tail

For this part use $q=2p+5$, $\dim W=6p+12$, $H=L^p$, and the source tail

$$
S_s=\bigoplus_{j=1}^sP_W^{2j+1},\qquad
\sigma_s=\binom{6p+12}{2s+1}-(6p+12).
$$

The [decomposable-pencil theorem](secondary-decomposable-pencil-rank.md) computes the exact minimum rank of the actual coefficient quadrics $\Phi(u,v)$ over $u,v\in S_s\setminus\{0\}$:

$$
\min\operatorname{rank}\Phi(u,v)
=\dim P_{\mathbb C^{6p+10-4s}}^{2p+4-2s}.
$$

A simultaneous highest-weight degeneration reduces the pair of sources to nested highest vectors. Their actual cross calculation retains a nondegenerate pairing on an entire primitive coefficient block. This avoids the earlier loss from estimating every quadric in the full invariant image.

When that minimum exceeds $2\sigma_s-2$, the complete-intersection argument applies to the full radical equations and proves generic nondegeneracy of the restriction. In particular,

$$
\boxed{p\ge3s-1\quad\Longrightarrow\quad b_\eta|_{S_s}\text{ is generically nondegenerate}.}
$$

The bottom block is therefore covered for every odd $q\ge9$. More generally, every asymptotic fraction $s/p<a_*$ is covered, where $a_*\approx0.432175942$ is the unique zero of

$$
(6-4a)\,\mathfrak h\!\left(\frac{2-2a}{6-4a}\right)
-6\mathfrak h(a/3),
\qquad
\mathfrak h(x)=-x\log x-(1-x)\log(1-x).
$$

This is nondegeneracy of the stated restriction. It does not exclude a radical involving higher blocks.

The [Schur filtration theorem](secondary-schur-filtration-obstruction.md) retains the correction exactly. The leading one-layer Schur form factors through the actual primitive multiplication map $F_\theta$ as

$$
G=-F_\theta^{\mathsf T}
\bigl(Q+J_\gamma^{\mathsf T}B^{-1}J_\gamma\bigr)F_\theta.
$$

Beyond the midpoint, the moving space $\pi_{\rm prim}(\theta E^{r-d})$ lies in its kernel for every coefficient. The full form on that space remains constant in the new parameter, while cross terms are linear. This forces a quantitative determinant-degree loss and makes the candidate highest determinant face vanish for every strictly increasing coefficient-layer weighting once $s\ge\lceil(p+3)/2\rceil$. Lower-order coupling remains available; this is an obstruction to that leading-term construction, not a proof that the full determinant vanishes.

## Shared-coefficient source exclusion

The [global dual-Gram theorem](global-source-dual-gram-exclusion.md) works on the entire odd source quotient, including sources with no linear factor. Every nonzero source class has coefficient dual-Gram rank at least $\binom{2p+10}{4}$, with equality on a highest decomposable source. On the maximal-rank coefficient open, the actual radical equation implies the full linear coefficient condition $\mathscr D_c\eta=0$. Thus every projective source family of dimension below that rank is generically excluded. It removes border sums of arbitrary odd Lefschetz-decomposable atoms up to length $p^2/12+O(p)$, or $p^2/9+O(p)$ for isotropic atoms, even with unrelated supports.

The [line-source theorem](line-source-family-free-coefficient-exclusion.md) uses a larger free coefficient block after removing the forced class. For odd $q\ge15$, every closed projective common-line family of dimension below $\binom{4p+4}{2p+4}$ is excluded, with an explicit independent estimate on the zero-output branch. This gives exponential border-length thresholds and, for odd $q\ge21$, excludes the entire all-height Lagrangian residual module around every line. Canonical representatives retain properness when promoting from $H=L^p$ to full actual pairs.

The [two-plane output theorem](two-plane-output-ideal-exclusion.md) proves, for every odd $q\ge17$, the simultaneous first-equation identity

$$
(H^{-1}\eta)^{-1}\bigl((F)^{2p+6}\bigr)=HF
\qquad\text{for every two-plane }F,
$$

on a nonempty full-pair open. No secondary cycle equation is needed for this identity. It controls the zero-output branch for a source in the ideal $(F)$; the remaining branch has an actual free coefficient rank at least $\binom{4p+4}{2p+3}$. For odd $q\ge21$, this excludes the full all-height module

$$
\bigoplus_{t=1}^pL^{p-t}
\bigl((F)\cap\Lambda^{2t+1}V\bigr)
$$

for every isotropic flag $F\subset V$, with $V$ Lagrangian, and exponentially many border sums of such modules sharing $F$. These spaces contain sources with no linear annihilator. Arbitrary sources need not lie in a two-plane ideal.

The [fixed-compression calculation](affine-tail-conormal-rank-profile.md) classifies the full secondary rank of each decomposable coefficient by the symplectic rank of its support, supplies exact unequal-flag ranks, and derives joint constraints for the two kernels of the fixed compression. The same covector kernel annihilates both the literal mixed source-output product and a quotient of the output-output product. The latter assertion is proved on an enlarged upper triangular middle-form family; it is not specialized back to $H=L^p$ without a further argument. No sufficient lower bound for the remaining collective map is proved.

## Principal support and primitive alignment

The [actual support theorem](actual-cycle-support-and-model-exclusion-20261027.md) identifies the contraction radical of $J_b^\perp$ with the cohomological linear annihilator of $b$. A uniform five-plane quotient injection and a four-plane determinant argument give the sharp generic statement

$$
\boxed{
\max_{b\ne0}\dim\operatorname{Ann}_R^1(b)=4,
\qquad
\min_{b\ne0}\dim\operatorname{Supp}(J_b^\perp)=3q-6
\quad(q\ge7\text{ odd}).
}
$$

The same note excludes the generic intermediate symplectic high-syzygy model from the actual cohomological quadratic presentation. Its full third contraction span would extend one high cycle to a degree-zero map from a second Koszul syzygy module. The actual lower cohomology gap forbids that map. An explicitly bounded exceptional parameter locus remains; no universal classification of actual high cycles follows.

The [coordinate primitive theorem](20261027-coordinate-primitive-and-schubert-union.md) aligns the actual primitive on any multiplier-kernel subspace spanned by monomials in one basis. In particular, a multiplier kernel that is monomial in some basis forces the exponential bound $\rho(b)\ge\binom{2q-3}{q-3}$ on the stated generic open. Two Schubert spans in one actual kernel satisfy

$$
\Lambda^{a_i}T_i\wedge\Lambda^{q-3-a_i}R\subset J_b\ (i=1,2)
\quad\Longrightarrow\quad
\dim(T_1+T_2)\le q+a_1+a_2-1.
$$

At equality, one boundary normalization makes $T_1\cap T_2$ a literal factor of the cycle representative. Combining this with the sharp linear-annihilator bound excludes that equality branch when the intersection has dimension at least five. An arbitrary degeneration of $J_b$ cannot be substituted into these results, because the coefficient may leave the required generic open.

## Higher-rank lifting obstruction

The [kernel-sheaf theorem](actual-kernel-sheaf-lifting-obstruction-20261027.md) constructs a canonical obstruction

$$
\delta_b\in H^1\!\left(\mathbb P(R),
\Lambda^{q-2}\mathcal Q\otimes\mathcal K\right),
$$

where $\mathcal K$ is the full saturated contraction-kernel sheaf. Its vanishing is equivalent to one common actual primitive vector. A line-bundle resolution of length at most $2q-3$ makes this group vanish in the required degree, regardless of the kernel rank or its rank-drop locus. Thus a class with $\rho(b)<\binom{2q-3}{q-3}$ requires polynomial projective dimension at least $2q-2$, or depth at most $q$, for both the full contraction kernel and the saturated image of the actual dual obstruction.

The [pointwise tensor identity](actual-obstruction-factor-rank-20261027.md) identifies the latter image with the saturated transpose of the actual quadratic factor family. Its obstruction rank equals the actual factor-evaluation rank at every vector. If that saturated image splits into line bundles, all active summands have degree one and its generic rank is at least $\binom{2q-3}{q-2}$. No short-resolution or splitting theorem for the remaining actual kernel is established.

The [fixed-image fiber calculation](20261027-fixed-image-cycle-fiber.md) recovers the entire literal annihilator module from the coefficient-preserving linear strand. It bounds the fiber dimension by

$$
\dim F_W\le
\binom{\binom{h+2}{2}}{q-1}-\binom{h+1}{q-1}.
$$

Its two smallest possible strand branches have fibers of dimension one or at most $q$, but the new all-balanced bound excludes those branches for every odd $q\ge11$. The general fiber formula remains valid. The [direct-sum construction](20261027-factor-cycle-tangent-amplification-obstruction.md) shows why even optimal fixed-image control and the existing factor-cycle package cannot bound image motion by themselves: the exact projected conormal grows under module amplification while the chosen multiplier rank and fixed-image fiber remain unchanged. That construction is not the module of a single principal coefficient and is not an RC counterexample.

## Endpoint algebra

For the endpoint construction $\eta=\omega\psi$, put $p=q-2$ in this paragraph. The [symplectic presentation theorem](alternating-endpoint-symplectic-quadratic-presentation.md) proves that the actual Veronese PD3 algebra is quadratically presented by its actual exterior-product relation module. It is the graded trivial extension of a quadratic short algebra with Hilbert vector $(1,b,c)$ and $c/b=p/(2p+2)<1/2$.

The same note proves that a generic actual $\beta\in\Lambda^pH$, $\dim H=3p+1$, makes

$$
\omega\beta:\Lambda^{p-1}H\hookrightarrow\Lambda^{2p+1}H
$$

injective, for every fixed symplectic $\omega$ and odd $p\ge3$. Simultaneous balancing of all primitive tensor blocks gives bad-locus codimension at least $\operatorname{Cat}_p+1$. For odd $p\ge7$, that margin makes one generic $\beta$ work for every symplectic $\omega$. This settles the rectangular block. The actual principal-ideal middle Lefschetz defect, equivalently the residual alternating Schur radical, remains uncontrolled.

The [Hodge-band obstruction](alternating-endpoint-hodge-band-obstruction.md) treats a different actual family, $\eta=z\omega^{(q-1)/2}+\beta$ on the endpoint space. If all bidegrees of $\beta$ lie on one side of the middle weight for a Lagrangian splitting, its full endpoint nullity is at least

$$
\binom{(3q-5)/2}{(q-3)/2}^{\!2}.
$$

Thus no single bidegree or one-sided half-band yields the desired small nullity. The first unexcluded central band contains both adjacent middle bidegrees. This is a pointwise kernel statement; its vectors may vary with the coefficient.

The [ordered matrix-product construction](ordered-matrix-product-trace-noncollapse-20261027.md) shows that a general ordered $2\times2$ matrix coefficient cannot be confined to the exterior ideal generated by the four linear entries of its first matrix coefficient. An explicit commutator word proves this for every odd $q\ge9$, with independent exterior variables before the indicated quotient. This prevents extending the earlier fixed-Clifford obstruction by that ideal-membership argument. It supplies no endpoint rank witness.

## Critical construction

The [greedy-color theorem](20261027-greedy-color-pfaffian-noncancellation.md) gives a noncancelling actual Pfaffian coefficient for every matching formed by processing a coefficient color and taking all its currently available edges. Its color counts force that matching uniquely, so the coefficient is $\pm1$. The corresponding rooted forest is also unique in its exponent fiber. An order leaving at most $q+\lfloor\sqrt{q-4}\rfloor$ roots would meet the current critical quotient allowance; no such order is constructed.

The [critical Wick calculation](20261027-critical-wick-parity-target.md) revisits the Pfaffian replacement family at the direct critical dimension $3q$. Its exact block decomposition forces corank at least

$$
q+1-2^{c(q)},
$$

where $c(q)$ counts adjacent pairs of ones in the binary expansion of $q$. This lower floor is at most $q$, so the family is not excluded by that floor. Attaining it, or controlling the total excess by the stated square-root allowance, remains an actual block-rank problem with shared two-form coefficients.

The [paired-body theorem](20261027-critical-paired-body-parity.md) excludes all diagonal-body realizations with sufficiently many independent physical pairs. In particular, every critical Wick realization whose two-form entries lie in one arbitrary two-form pencil has corank at least $q2^{q-1}$. Simultaneous diagonalization on a dense open and polynomial continuation include singular pencils. Three independent body forms are not covered by this argument.

## Remaining target

The constant-kernel branch is now closed generically. The exact fixed-column problem still requires control of compatible polynomial kernels of degrees one and two, or the projected $9\rho$ conormal estimate. The secondary route still requires the full coupled Schur complement beyond the proved primitive tail. The critical route still requires an actual quotient of sufficiently small corank. These are the remaining routes toward the unchanged all-odd-$q$, all-$N$ RC proposition; the new results add no complete RC range.
