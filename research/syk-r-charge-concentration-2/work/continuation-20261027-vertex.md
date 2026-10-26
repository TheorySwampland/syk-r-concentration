# Vertex and middle-pairing continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. All odd $q\ge3$, all $N\ge q$, and the full complex coefficient spaces remain the objective. This batch proves new general injection and rank statements, closes specified obstructed constructions, and makes the remaining actual correction spaces more explicit. It adds no complete RC range. The results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work stayed within this research unit, used no finite exterior instance, enumeration, or numerical rank certificate, and kept independent review to the requested minimum. The preceding state is the [span continuation](continuation-20261027-span.md).

## Injection to the middle

The strongest new secondary result holds for **every odd $q\ge9$**. Write

$$
q=2p+5,\qquad \dim W=6p+12=2n,\qquad
K=\lfloor p/2\rfloor,
$$

and fix a symplectic form $L$. The [middle injection theorem](cohomology-middle-injection.md) proves, on a nonempty full coefficient open,

$$
\boxed{
L^k:E^{q+1}/\eta W
\hookrightarrow E^{q+1+2k}/\eta E^{2k+1}
\quad(1\le k\le K).
}
\tag{1}
$$

This controls the entire boundary quotient, before imposing the cycle equation. In particular, it injects $H_\eta^{q+1}$ to middle cohomology for even $p$, and to one degree below the middle for odd $p$.

The proof retains all primitive source components in the actual row

$$
E^{2k+1}/L^kW\longrightarrow
E^{q+2k+1}/L^kE^{q+1},\qquad a\longmapsto\eta a.
$$

Every nonzero source has coefficient-slice rank at least the primitive middle dimension on $4p+10$ variables. Symplectic degeneration reduces the rank lower bound to highest sources. A uniform analytic binomial estimate makes that rank larger than the entire projective source cost for every $p\ge2$. The proof constructs a nonempty open even inside primitive coefficients, then promotes to the full space.

This separates an earlier obstruction from the remaining one. At $H=L^p$, extra secondary classes cannot die along the first $K$ powers. For even $p=2K$, their final pairing is the Poincaré pairing restricted to the image of (1). For odd $p=2K+1$, one additional $L$ occurs between the two images. Neither restricted pairing is proved nondegenerate.

The separate [global source-height theorem](global-source-height-cyclic-growth.md) excludes

$$
X^{p-T}E^{2T+1}/X^pW,\qquad T=\lfloor2p/5\rfloor,
\quad p\ge3,
$$

from the actual secondary source radical. Its coefficient rank exceeds $15\binom{N-2}{2T}$, while the full odd source dimension is less than fourteen times that binomial. Its cyclic-length consequence is subsumed by (1); its global source exclusion remains distinct because the converse source-to-output implication can have a primitive correction.

## Cohomological multiplier rank

Two new geometric rank floors hold on nonempty coefficient opens in dimension $N=3q-3$, for every odd $q\ge7$. With $M=H_\eta$ and $t=q-5$,

$$
\boxed{
\begin{aligned}
0\ne d\in M^{q+1}&\Longrightarrow
\operatorname{rank}(E^t\xrightarrow{d}M^{2q-4})
\ge(q-5)(q+1)+1,\\
0\ne c\in M^{q+2}&\Longrightarrow
\operatorname{rank}(E^t\xrightarrow{c}M^{2q-3})
\ge q(q-5)+1.
\end{aligned}
}
\tag{2}
$$

The [first theorem](secondary-cohomological-multiplier-rank.md) uses a quotient-vector primitive and hyperplane incidence. The [next-degree theorem](secondary-next-degree-multiplier-rank.md) uses a quotient two-form and incidence over the dual two-plane Grassmannian. An explicit coefficient-incidence estimate guarantees multiplication injection on every required quotient. Pair compatibility then descends each primitive to one global exterior form. A complete Grassmannian in the complement of a nonzero coefficient gives the contradiction below the rank floors.

For degree $q+1$, the intrinsic quadratic map $[d]\mapsto d^2$ is well defined in the literal exterior algebra. Its differential has exactly the first rank in (2), by cohomological Poincaré duality. Consequently a generic middle coefficient detects every fixed projective cohomology family of dimension less than that rank floor. The family may vary algebraically with $\eta$, but this incidence does not control an unrestricted family moving with $H$.

There is also a scheme-level refinement for degree $q+1$. If $r$ is that multiplier rank and $r\le(q-5)(q+6)$, the residual primitive requires

$$
\dim H^0_{\mathfrak m}\bigl(A_{\rm Pl}/(J^\perp)\bigr)_1
\ge\binom{2q-4}{q-5}-r.
\tag{3}
$$

The second theorem applies to every nonzero first primitive correction in the secondary shadow. It does not bound how many such corrections can occur.

## Actual shadow correction

For the actual equations $Hd=\eta c$, $\eta d=0$, let $R$ be the extra output radical and $K$ its source radical, so $\dim K=N+\dim R$. The [shadow correction theorem](secondary-shadow-primitive-correction.md) gives exact sequences for $j=1,2$,

$$
0\longrightarrow\mathcal D_j
\longrightarrow E^jR
\longrightarrow
(E^jK+HE^{j+1})/HE^{j+1}
\longrightarrow0.
\tag{4}
$$

The correction $\mathcal D_j$ consists of unique literal cycles killed by $H$. It has no boundary ambiguity. Moreover,

$$
W\mathcal D_1\subseteq\mathcal D_2.
$$

On the generic full-$H$ open, these corrections annihilate the radical and one another literally. The ambient primitive cycle space is large, so only this special actual intersection can plausibly be removed.

For odd $q\ge29$, the preceding cubic output injection makes the kernel of $W\otimes R\to E^1R$ avoid every nonzero tensor of matrix rank at most three. If $r=\dim R\ge3$, this gives $\dim E^1R\ge3(N+r-3)$. Writing $\kappa=\dim K$ and $\delta_1=\dim\mathcal D_1$, the correct resulting inequality is

$$
\boxed{
\kappa\le
\frac{\binom N{q-3}-\binom N2+\delta_1}{3}+3.
}
\tag{5}
$$

The term $\delta_1$ cannot be dropped. No unconditional one-third rank bound is asserted. Equation (2) supplies a new necessary growth condition on each nonzero correction but does not yet remove this term.

The [carrier-row barrier](carrier-row-dimension-barrier.md) also identifies a limit of sequential higher-degree elimination. At an isotropic five-plane, the first row has a nonforced kernel of dimension greater than $\tfrac12\binom{6p+2}{2p}-1$ for every coefficient. For fixed carrier dimension $r$, its source/target ratio tends to $3^r/96$. Four planes remain dimensionally possible, but the previous Gram slope tends to $145/96>1$. Further annihilator-degree growth therefore needs coupled equations or a different estimate.

## Vertex defect

In the balanced dimension $3q-2$, the preceding batch placed the remaining low-rank primitive in degree-one vertex torsion of a Grassmannian linear section. The [specified Wronskian augmentation](20261027-wronskian-augmentation-vertex-vanishing.md) now has **zero vertex torsion in every degree**.

Its defining quotient is

$$
A/(\ell_0,\ldots,\ell_{s-1},h),
$$

where $h$ is either weight-two coordinate. For $3\le s\le\dim\operatorname{Gr}(t,n)$ it is Cohen–Macaulay of positive dimension. The proof identifies the first coordinate quotient exactly with a union of two or three Schubert varieties, glues it by the depth lemma, and makes the remaining Wronskian tail a regular sequence. Thus both specified excess-one examples with exponential reduced-span defect cannot carry the actual primitive.

For arbitrary linear sections, the [Koszul criterion](20261027-vertex-defect-koszul-cohomology.md) gives

$$
\dim T_1\le
\sum_{j=1}^{r-g}\dim H^{j+1}_{\mathfrak m}(H_j)_1,
\tag{6}
$$

where $H_j$ is Koszul homology on the $r$ defining linear forms and $g$ is their ideal height. For excess one, it sharpens to

$$
T_1\cong H^2_{\mathfrak m}(\omega_B)_{n-r+1}.
\tag{7}
$$

An actual survivor in the scheme-alignment range consequently requires exponentially large deficiency in these specific graded groups. No upper bound or vanishing is proved for the general actual section.

A separate [smooth-section construction](20261027-smooth-section-with-vertex-torsion.md) has homogeneous ring $\mathbb C[x_1,\ldots,x_m,z]/(z^2,zx_1,\ldots,zx_m)$. Its projective scheme is smooth projective space but $T_1=\mathbb Cz$. Its codimension is exponential in the research parameters, outside the actual quadratic range. It shows why smooth projective geometry alone cannot replace control of the unsaturated quotient.

## Principal coefficient transport

The [raw syzygy theorem](actual-projection-coefficient-syzygy-burden-20261027.md) adds a quantitative actual restriction. Let $P_b=b\mathscr K_\gamma$, $r=\rho(b)$, $k=\dim(P_b)_2$, $N_2=r\binom{3q-1}{2}$, and $g=k(N_2-k)$. Then on one generic balanced coefficient open,

$$
\boxed{
\operatorname{rank}\left[
\gamma:\operatorname{Tor}_{2q-2,2q}(P_b)
\longrightarrow\operatorname{Tor}_{q-2,q}(P_b)
\right]
\ge\max\left\{0,\binom{2q-2}{q}-g\right\}.
}
\tag{8}
$$

The distinguished class is nonzero and killed by $\gamma$. Thus the top strand has at least one more dimension than the right side of (8). For $r\le q^2-9$, $g\le81q^8/16$; the lower bound is positive for every odd $q\ge65$ and grows exponentially. Low-rank actual images therefore require many additional syzygies on which the coefficient acts nontrivially. Their existence is not ruled out.

The [stationary primitive theorem](20261027-stationary-primitive-coefficient-locus.md) gives a complementary restriction. Fixing the small kernel $J$ and its distinguished class $\zeta$ fixes the canonical primitive even across different balanced coefficients. The normalized cycle is then a unique linear function $T_P(\gamma)$ on a linear coefficient domain, subject to the quadratic equation $\gamma T_P(\gamma)=0$. Such a nonzero-class stationary fiber cannot dominate the coefficient space: a universal linear solution is necessarily $T_P(\gamma)=\gamma u$, hence a boundary. At every actual stationary pair, some coefficient direction obstructs this stationarity at first or second order. This excludes unrestricted all-order stationary transport, but only guarantees at least one coefficient equation.

The [secondary bridge](actual-principal-transport-and-secondary-bridge-20261027.md) is literal. For any two-form $\omega$, the actual pair $Hd=\eta c$, $\eta d=0$ gives

$$
\gamma=\eta+x\omega^2H,\qquad
D=\omega H,\qquad
B=d+x\omega^2c,
$$

with $\gamma B=0$ and $DB=\gamma(\omega c)$. Boundaries transport exactly, and cubic cohomological injection passes to the extended class. However, this restricted coefficient is balanced only if the additional map $\eta(\omega^2H)^{-1}\eta$ in source degree $q-2$ is invertible. That assertion remains unproved.

## Fixed-column infinity and normal map

The [three-image theorem](20261027-three-image-linear-infinity-intersection.md) proves that, for generic diagonal $\alpha$, every actual linear infinity type with at least five singleton pairs is exactly the forced vector-Koszul family. It keeps three images of restrictions of one coefficient and both primitive target levels. A common Gram balancing has incidence slope $(5b/2+k)/(c_1+c_2)<1$ throughout this range.

The separate [two-image theorem](20261027-two-level-linear-intersection.md) proves the stronger pairwise actual-image intersection statement for types with at least seven singleton pairs. Infinity types of sizes one and three can still have excess solutions before imposing the mixed equations.

The new [deleted-pair mixed theorem](20261027-deleted-pair-mixed-pencil.md) controls those remaining types together. For every odd $q\ge19$, generic diagonal $\alpha$ and full actual $\beta$ force the leading part of every full degree-one kernel to be

$$
u(\tau,v)=\tau u_0+v\xi.
$$

Deletion embeds the infinity quotient into paired and two-singleton sources. Two coefficient sectors provide a universal injective detector; their sparse evaluation matrix has rank-stratum slope at most $(s+1)(s+2)(2s+1)(2s+3)/4^s<1$ for $s\ge8$. This proves injection of the actual two-member local skew pencil on that source. Surjectivity of each restriction and finite intersection of coefficient opens retain one global $\beta$ for all deleted pairs. No cancellation between infinity types is discarded.

The remaining equations are exact. With $a=\alpha u_0+\beta\xi$ and $b=M(\beta u_0)$, they are $\beta b=0$, $\beta M(va)+(v\alpha)b=0$, and $(v\alpha)M(va)=0$ for every $v$. The established constant-kernel open makes the lift $u_0$ unique at fixed $\xi$. It does not force this surviving space to vanish. The reduction is proved on the diagonal-even coefficient family; no full-even-family promotion is asserted.

The [compact positivity theorem](compact-orbit-forced-image-positivity-20261027.md) eliminates every nonzero actual forced primitive image when the odd coefficient lies in one symplectic irreducible summand and its compact conjugate is in its infinitesimal orbit span. This includes real primitive one-singleton coefficients with both orientations and a larger rotation-weight family. It also admits a real even coefficient in a single lower-Casimir summand. The conclusion leaves the same-coefficient zero-primitive multiplication kernel, and an unrestricted constant witness need not survive the restricted primitive family.

Two exact normal-map descriptions may help with that remaining kernel. The [one-singleton reduction](20261027-one-singleton-normal-reduction.md) reduces injection to linked Boolean maps after a unipotent invariant-source argument; it retains all adjacent source sums and shared global coefficient restrictions. The [equal-power target operator](20261027-normal-target-equal-power-operator.md) gives an explicit injective relation space with only $\binom{\dim W}{2}-2$ residual dimensions. It presents the dual target as a quotient of the degree-$(2s+2)$ part of $E/(A,A^{[2]})$, while retaining the actual primitive transfer before multiplication by $\beta$. Neither description proves one-coefficient normal injection.

The [repeated-factor theorem](20261027-diagonal-repeated-factor-kernel.md) excludes a large construction family. For $\alpha=\prod_iF_i^{a_i}$, $\deg F_i=2e_i$, $\sum_i a_ie_i=s+1$, and $R=\sum_i e_i\le(s+1)/2$, its full reduced primitive kernel has dimension at least

$$
\binom{6s+6}{2s+2-4R}.
\tag{9}
$$

A second-order contraction operator constructs the kernel at a coalesced tuple, and polynomial rank continuation proves the bound for every tuple. It excludes every proper-power coefficient and sufficiently small perturbations retaining a large power factor. Generic squarefree binary sums remain outside this obstruction.

## Endpoint quadratic sector

For the odd endpoint parameter $p=2m+1$, the [quadratic-symbol theorem](symplectic-quadratic-sector-minimal-corank.md) proves generic restricted corank one when $p\equiv3\pmod4$ and two when $p\equiv1\pmod4$, for every odd $p\ge7$.

The commutator map on $\Lambda^2P_H^2$ is injective. Its two symplectic irreducible summands have explicit highest-weight operator images, giving the uniform rank lower bound

$$
\binom{3p-5}{p-2}-\binom{3p-5}{p-4}
$$

for every nonzero quadratic commutator. Pair incidence excludes two independent primitive quadratic symbols in the moving restricted radical. This proves the parity-minimal result on $\omega^{m-1}\Lambda^2H$, and bounds the intersection of the full radical with that sector by two.

The [pure Lagrangian construction](symplectic-pure-lagrangian-commutator.md) also gives actual nonzero full-symbol commutators with rank between $8$ and $6p+2$ for every odd $p\ge5$. Hence the exponential rank bound cannot extend uniformly to all noncommuting full symbols. The full moving radical must be controlled with its symbol strata and shared coefficient; the restricted theorem does not bound it.

## Critical Pfaffian block

The [maximal-Pfaffian Jacobian theorem](20261027-critical-pfaffian-jacobian-injection.md) proves generic differential injection for every odd $q\ge5$ in the full two-form matrix parameter space. The actual witness is $\beta_{ij}=x_iy_j-x_jy_i$. A complete source decomposition under diagonal $\operatorname{GL}_q$, body scaling, and reflection reduces injection to explicit nonzero derivatives on all constituents.

This open intersects the established nonsingular highest-even-block open. In the high odd block identity, the separate Jacobian-kernel contribution therefore disappears: the remaining radical is exactly the radical of the first-block pairing restricted to the Jacobian image. That restricted radical remains uncontrolled.

Two new uniform obstructions restrict attempts to build the remaining blocks. The [Howe-net theorem](20261027-critical-wick-howe-net-obstruction.md) gives first-block corank at least $2^{m-15}$ for the specified invariant three-form body family, even after arbitrary coupling to the two added body variables. Its actual Tor is correspondingly at least $2^{m-15}-1$, and this exceeds the critical allowance for odd $q\ge45$.

The [carrier-row theorem](20261027-critical-second-wick-row-factor-obstruction.md) says that any nonzero carrier row contained in a body ideal generated by $d\le q-2$ vectors forces a full second-block kernel of dimension

$$
(q-1)\binom{2q-d}{q-2-d}.
\tag{10}
$$

It excludes scalar-skew-form constructions augmented by at most $q-2$ linear frame contributions, even with genuinely nonpaired entries. An unrestricted second-block witness must escape this row-ideal obstruction.

## Remaining target

The batch narrows several actual problems without replacing the universal RC objective. The most direct next targets are the middle pairing after (1), the special primitive correction in (4), and the full moving endpoint radical beyond its quadratic sector. For the balanced multiplier route, the actual degree-one vertex deficiency and the projected $9\rho$ estimate remain open. The fixed-column normal map still needs one same-family coefficient witness, while the critical construction needs a small restricted Jacobian radical and a second block outside the proved obstruction families.

The new positive statements and construction obstructions are recorded with their full coefficient families and thresholds. No generic-open statement has been transferred to a constrained specialization without a witness, and no restricted pairing or projected image has been identified with a larger one merely by dimension.
