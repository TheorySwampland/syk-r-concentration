# Almost-mirror and stationary-coefficient continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective still includes every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch proves stronger general quotient injections, stationary-coefficient codimension bounds, actual endpoint exclusions, and a critical-block deformation estimate. It adds no complete RC range. The results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work stayed in this unit, used no finite exterior instance, enumeration, or numerical rank certificate, and kept independent review to the requested minimum. The preceding state is the [vertex continuation](continuation-20261027-vertex.md).

## One power before the mirror

The [almost Lefschetz theorem](secondary-almost-lefschetz-injection.md) holds for **every odd $q\ge5$**. Put $N=3q-3=2n$ and $E=\Lambda W$. On one nonempty open of full actual coefficients $\eta\in E^q$, simultaneously for **every symplectic form $L$** and every $q-1\le a\le n-2$,

$$
\boxed{
L^{n-1-a}:E^a/\eta E^{a-q}
\hookrightarrow
E^{N-2-a}/\eta E^{N-2-a-q}.
}
\tag{1}
$$

This is injection of the entire boundary quotient, without a cycle hypothesis. For each fixed $L$, the same injections hold on a nonempty open inside the primitive coefficient space $P_L^q$; that open can also satisfy the ordinary lower cohomology gap.

The proof treats the actual quotient tensor as a multiplicity-free source, an irreducible primitive coefficient space, and one irreducible target. Every highest source couples to the target. Invariant Hermitian balancing gives a rank-stratum slope below $1/8$, and explicit primitive coefficient slices give a Catalan rank floor. The resulting bad-coefficient codimension exceeds the dimension of all moving symplectic forms, which proves the simultaneous quantifier in (1). A separate primitive-coefficient tensor proves the compatible lower gap rather than assuming a full-space generic open meets that restricted family.

After imposing that gap, every homogeneous $L$-Jordan string $[u,v]$ in $H_\eta$ satisfies

$$
\boxed{N-2\le u+v\le N+2.}
\tag{2}
$$

Thus its center is among $n-1,n,n+1$. The lower inequality follows by applying (1) to its starting vector; top-wedge duality supplies the upper inequality.

In the secondary notation $q=2p+5$, $p\ge2$, $H=L^p$, equation (1) reaches

$$
L^{p-1}:E^{q+1}/\eta W
\hookrightarrow E^{2q-6}/\eta E^{q-6}.
$$

The kernel of the final power on cohomology therefore consists **exactly** of strings

$$
\boxed{[q+1,2q-6],\qquad
\text{with dual partners }[q+3,2q-4].}
\tag{3}
$$

Strings beginning at $q-1$ cannot contribute. The multiplicity of (3) remains unproved; the three possible centers in (2) do not imply that all strings have the middle center.

An independent [pre-middle proof](cohomology-pre-middle-lefschetz-injection.md) establishes all quotient injections $L^\ell$ with $a\ge q-1$ and $a+2\ell\le n$ for odd $q\ge9$, using only a uniform coefficient-slice rank bound. Its injection range is subsumed by (1). It also records the exact unresolved central crossing:

$$
\ker[L:H_\eta^{n-1}\to H_\eta^{n+1}]
\cong
\ker\left[
\eta L^{-1}\eta:E^{p+2}/LE^p\to E^{n+q-1}
\right].
\tag{4}
$$

Even central-crossing invertibility alone would not exclude all off-center pairs of strings. The secondary target is the specific multiplicity in (3).

## Stationary coefficient codimension

In balanced dimension $3q-2$, let $t=q-3$, let $J\subset E_t$ have codimension $r$, and fix a canonical primitive map $P:J\to E_{t+1}$ that is not multiplication by one vector. Its actual linear coefficient domain is

$$
D_P=\{\gamma\in E_q:\text{some }c\in E_{q+1}
\text{ satisfies }Fc=\gamma P(F)\text{ for all }F\in J\}.
$$

The [curvature theorem](20261027-stationary-coefficient-curvature-codimension.md) proves

$$
\boxed{
1\le s\le q-1,\quad r<\binom{q-3+s}{s}
\quad\Longrightarrow\quad
\operatorname{codim}D_P\ge\binom{2q-s-1}{q}.
}
\tag{5}
$$

In particular, $r\le q^2-9$ and odd $q\ge9$ give the exponential bound $\binom{2q-4}{q}$. The same choice $s=3$ covers the full previous alignment range $r\le2q(q-3)$ for odd $q\ge13$.

Small codimension makes the ideal $EJ$ fill a low degree. The Cartan resolution then bounds the degrees of its relation generators. If all corresponding primitive curvatures vanished, Frobenius injectivity would extend $P$ to multiplication by a vector. A nonzero low-degree curvature must therefore exist. Every coefficient in $D_P$ annihilates it, and the literal exterior multiplication minor proves (5). This strengthens the previous order-two stationary obstruction to exponentially many first-order coefficient constraints, with $(J,\zeta)$ fixed.

The independent [quadratic-output theorem](20261027-primitive-quadratic-output-rank.md) gives the sharp bound

$$
\dim\operatorname{span}\{\gamma T(\gamma):\gamma\in E_q\}
\ge R_q:=\binom{2q-3}{q}
\tag{6}
$$

for every nonboundary linear operator $T:E_q\to E_{q+1}$ and every odd $q\ge7$. Highest-weight degeneration in the multiplicity-free operator representation proves the bound, and an explicit highest operator attains it. It rules out an unrestricted linear coefficient domain when the actual output lies in $J^\perp$ of dimension $r<R_q$. Equation (5) quantifies the domain loss.

The [actual coefficient-kernel identification](actual-first-strand-and-principal-gamma-kernel-20261027.md) resolves the full top Betti kernel for $r<R_q$:

$$
\ker(\gamma\text{ on the full top Betti group})
\cong\operatorname{Hom}_S^0(\mathscr K_\gamma,M_J)
\cong\mathcal C_J,
$$

$$
\mathcal C_J=\{c\in(E/(\gamma))^{q+1}:Jc=0\bmod\gamma\},
\qquad
\boxed{\dim V_J\le\dim\mathcal C_J\le\dim V_J+r.}
\tag{7}
$$

The full quadratic source, including its extra scalar direction, is retained. The entire first linear strand is a literal exterior-colon space. Balanced coefficient action maps the relevant high Koszul boundary space isomorphically to the lower one, so a killed Betti class has one unique literally coefficient-closed representative. The same boundary isomorphism explains why the preceding exponential raw coefficient-action burden can disappear after passing to full-module Betti groups. Neither (5) nor (7) controls simultaneous movement of $J$ and its distinguished class; the projected $9\rho$ estimate remains open.

## Secondary correction and motion

The [stationary-shadow theorem](secondary-shadow-stationary-direction.md) uses generic full $H$ and the actual cohomological radical $R$. If $\mathcal D_1$ is the first primitive correction, $S_1$ is the first source shadow, and $g_R$ is the rank of the coefficient Gauss map of $R$, then

$$
\mathcal D_1\ne0
\quad\Longrightarrow\quad
\boxed{g_R+\dim S_1+\binom N2\ge\binom{2q-5}{q-5}.}
\tag{8}
$$

More precisely, directions that keep $R$ stationary send $\mathcal D_1$ into the actual space $\eta(WK+HE^2)$. Dualizing gives a literal product containment in $R\,Z_\eta^{q+1}$. Thus a nonzero correction requires substantial radical motion or source-shadow dimension. This supplies no upper bound on $\dim\mathcal D_1$.

The [source-relation description](primitive-correction-source-relation.md) identifies corrections arising from a carrier of dimension at most three with an actual symmetric matrix of exterior coefficients. Boundary repair uses the same equations $Hc_i'=0\bmod\eta$ and retains every repaired source in $K$. A rank-one-origin correction is equivalent to a nonforced source with a linear factor modulo $HW$. Cubic output injection does not establish avoidance of such source relations; the correction term in the previous radical inequality cannot be deleted.

A further [shifted multiplier theorem](secondary-shifted-cohomological-multiplier-rank.md) holds for every odd $d\ge7$, in dimension $3d-3$:

$$
0\ne z\in H_\beta^{d+5}
\quad\Longrightarrow\quad
\boxed{\operatorname{rank}(E^{d-7}z)\ge(d-7)(d+5)+1.}
\tag{9}
$$

It uses uniform degree-five injection on the required quotients and descent over a dual five-plane Grassmannian. Consequently a generic variable middle coefficient $H'$ excludes any fixed projective cohomology family of dimension below (9). The pure-$\beta$ repair needs the specified power $H'=L^{p-2}$; generic-$H'$ incidence does not establish that specialization.

## Forced linear system

For $q=2s+3$, the [unrestricted resolvent](20261027-forced-linear-resolvent.md) rewrites the surviving linear forced equations without restricting the actual odd coefficient $\beta$. With

$$
a=\alpha u_0+\beta\xi=Dc+L^{s-1}p,
\qquad b=M(\beta u_0),\qquad d=\alpha b-\beta c,
$$

the exact system retains $\beta b=0$, the two infinitesimal symplectic orbit-annihilation equations for $\alpha$ and $\beta$, and

$$
d=\frac1s\mathcal E_s^{-1}((\Lambda\beta)p),
\qquad
\mathcal E_s=2(s+1)I-\frac{L\Lambda}{s+2}.
\tag{10}
$$

Its positive Lefschetz eigenvalues justify the inverse. Every Lefschetz summand of $\beta$ and the coefficient gauge are retained. For generic real diagonal $\alpha$, the nonpaired part of $u_0$ is uniquely determined by $\xi$; it need not be zero. Thus the remaining freedom has a precise coupled form rather than independent primitive entries.

At a positive-power even coefficient, the [singleton-cutoff theorem](20261027-singleton-cutoff-normal-incidence.md) constructs one actual generic $\beta$ detecting the whole source with at most $2A+1$ singleton pairs when its explicit sparse-incidence slope is at most one. This includes $A=0$ for $s\ge2$, $A=1$ for $s\ge14$, and

$$
\boxed{A=\lfloor s/16\rfloor\qquad(s\ge128).}
\tag{11}
$$

Cross-sector cancellation is included. For the full forced kernel the conclusion is an injection of the relevant quotient into the complementary source quotient; it does not say that low components of an arbitrary surviving vector vanish. No promotion across a jump of the even-coefficient rank is used.

## Exact normal target and zero-image row

The [residual closure theorem](20261027-normal-target-residual-closure.md) identifies the actual normal target exactly:

$$
\boxed{
\ker F=\operatorname{im}\widetilde R_s+DE^2,
\qquad
\mathcal E^*\cong(E/(A,A^{[2]},D))^{2s+2}.
}
\tag{12}
$$

The intersection $DE^2\cap\operatorname{im}\widetilde R_s$ has dimension two. A three-dimensional kernel of power multiplication and the corresponding extra normal-coefficient kernel are explicit. The transpose still contains the genuine primitive transfer before multiplication by $\beta$; replacing it by direct multiplication on (12) is not justified.

For the zero-primitive forced branch, put $\gamma=\beta+z\alpha$. The [row sequence](20261027-zero-primitive-forced-row-sequence.md) is

$$
\boxed{
0\to\operatorname{Ann}(\gamma)^{q-3}
\to K_0
\to\ker[D:H_\gamma^q\to H_\gamma^{2q-3}]
\to0.
}
\tag{13}
$$

Balancedness removes the left term, leaving the actual cohomological row defect. The established constant-kernel theorem only makes its projection injective. A [single-summand coefficient](single-summand-scalar-row-detector-20261027.md) realizes all paired scalar row tests simultaneously and is compatible with the compact orbit condition, but their injection remains unproved. A tempting final cancellation of $L$ lies outside the Lefschetz injection range.

The [binary-pencil obstruction](20261027-binary-lefschetz-pencil-kernel.md) proves that every coefficient $F(L,A)$, with $F$ binary homogeneous of degree $s+1$, has reduced paired and full exterior primitive kernel dimension at least $s$. This includes squarefree forms with arbitrarily many distinct factors. Truncated binary division transports explicit lowering relations, and a Vandermonde polarization argument retains their independence. A sum of two powers is therefore excluded whenever its two-form span contains $L$. The same note records the exact independent-two-power normal transpose with both annihilator conditions; its surjectivity is still open when $L,A,B$ are independent.

## Full endpoint radical

For the endpoint parameter $p=2m+1$, let $Y=\Lambda^{2m}H$ and $Y_1=\omega^{m-1}\Lambda^2H$. The [mixed commutator theorem](symplectic-mixed-commutator-rank-and-low-strength-exclusion.md) proves, for every $a\notin Y_1$ and every nonzero primitive quadratic test $\theta$,

$$
\operatorname{rank}[J_a,\mathcal J_\theta]\ge2\mathcal R_m,
\qquad
\mathcal R_m=\binom{2m-2}{m}
\left[\binom{2m+4}{m-1}-\binom{2m+4}{m-3}\right].
\tag{14}
$$

These are commutators of the actual operators. For fixed $a$, their scalar quadratic equations on the same $\beta$ have codimension at least $\min(\dim P_H^2,\mathcal R_m)$. For odd $p\ge9$, they form a complete intersection of codimension $\dim P_H^2$. The proof degenerates a pair of symbols to simultaneous highest weights and retains independent operator blocks and their adjoints.

It follows that, for generic actual $\beta$, the **full** radical meets $Y_1$ exactly in $\mathbb C\omega^m$ and contains no nonzero decomposable symbol for every odd $p\ge7$. For odd $p\ge9$, it contains no nonzero symbol of exterior border rank at most two. A support lemma separates this secant family from $Y_1$, allowing the mixed-equation codimension to exceed its full parameter cost.

The [primitive-block identity](symplectic-mixed-block-codimension.md) gives an independent fixed-symbol codimension bound $\binom{p+2}{2}$ and shows that quadratic operators alone generate $\operatorname{End}(\Lambda^pH)$. The [full-radical incidence criterion](symplectic-full-radical-quadric-incidence.md) retains all scalar radical equations and specifies the rank-stratum estimate needed for bounded total nullity. Higher-symbol strata still have much larger dimension than the available quadratic-test sector; the full radical may avoid every family excluded above. Its dimension is not bounded here.

## Critical block and column obstruction

For every odd $q\ge5$, the [high odd block deformation](20261027-critical-high-odd-first-deformation.md) proves the actual generic bound

$$
\boxed{\operatorname{corank}M_{q-2}\le13\binom q3-2q+2.}
\tag{15}
$$

At the previous Jacobian-injection point $\beta^0_{ij}=x_i y_j-x_j y_i$, the entire radical is the canonical line plus two specified weight-zero irreducible summands. The four allowed complementary pairings are explicitly nonzero. One actual circulation direction lifts all four-distinct weight lines in both radical summands, contributing $12\binom q4$ to the first-variation rank. A second actual direction gives independent alternating blocks indexed by triples and contributes another $2\binom q3$.

The moving-Jacobian terms are retained on the summand where they do not vanish. First, a Schur argument combines the two derivative directions; then a second Schur argument promotes that derivative rank to the whole polynomial block. This gives (15) on a nonempty open of the unrestricted actual family, compatible with the Jacobian-injection and highest-even-block opens. The cubic corank bound remains above the required linear total allowance, and does not estimate the other blocks.

For a skew matrix of actual body two-forms, a nonzero column syzygy of body degree $d$ propagates to every Wick block. The [propagation theorem](20261027-critical-wick-column-syzygy-propagation.md) proves

$$
\operatorname{corank}M_s\ge
\binom{q-1}{s-1}\binom{2q-d}{q-s-d},
\qquad
\boxed{\operatorname{corank}C\ge\binom{3q-d-1}{q-d-1}.}
\tag{16}
$$

In particular, meeting the critical allowance requires column multiplication injection in every body degree $d\le q-2$. A scalar symplectic carrier core with an arbitrary last row always has an explicit degree-two column syzygy, so it fails even when a large restriction of its second block is nonsingular. The unrestricted two-form matrix remains outside that obstruction.

## Remaining target

The sharpest new secondary reduction is the precise off-center string multiplicity in (3). Its elimination needs the cycle equation or a nondegeneracy argument for the final same-coefficient pairing. The stationary route now has exponential coefficient codimension at fixed invariants; its next task is to control the cost of their actual movement. The forced row in (13), the independent-power normal map, the high-symbol part of the full endpoint radical, and the critical remaining blocks retain concrete same-family rank problems.

None of these targets can be replaced by an unrestricted matrix rank, a generic coefficient outside the specified family, or a quotient that discards the primitive correction. The new results isolate those remaining objects and preserve the full RC objective.
