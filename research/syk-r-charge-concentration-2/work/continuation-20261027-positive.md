# Positive-degree continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas proposition](../input/39-syk-r-charge-concentration.md) remains neither proved nor refuted. This batch continues the [constant-kernel theorem](continuation-20261027-diagonal.md) toward positive-degree sections, actual primitive alignment, and full secondary nondegeneracy. It proves new general exclusions and exact reductions, but adds no complete RC range. The new derivations await independent review.

The [entry](../ENTRY.md) was reread in full. No finite $(q,N)$ instance, enumeration, or numerical rank certificate was used. Independent review was kept to the requested minimum; the synthesis retains the actual coefficient, incoming boundary, and coefficient quotient in every route.

## Fixed-column coefficient

For $q=2s+3\ge5$, retain $W$ of dimension $3q-3$, $D=L^s$, and

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha),
\qquad M=(D\wedge-)^{-1}.
$$

The [paired mixed-separation theorem](20261027-paired-mixed-separation.md) strengthens the preceding constant proof: at every distinct nonzero power coefficient $\alpha=A^{s+1}$, the mixed coefficient blocks jointly detect the entire paired source $(T_{3s+3})_s/\mathbb CL^s$. The source need not first satisfy the infinity equation. The proof computes each deleted-pair inverse explicitly and uses the sharpened Boolean quotient injection

$$
L_\mu:(T_m/(L))_r\hookrightarrow(T_m/(L))_{r+1}
\qquad(m\ge3r+2).
$$

This full paired separation continues to a nonempty open of arbitrary diagonal $\alpha$.

The [paired stabilization theorem](20261027-diagonal-paired-stabilization.md) gives generic diagonal primitive multiplication injection with one additional pair, in every pair dimension $n\ge3s+4$. At the original dimension $n=3s+3$, it instead bounds the generic kernel by

$$
\boxed{
k_{\rm gen}\le
\min\left\{\binom n{s-1},\left\lfloor b-\frac{ac}{a+c}\right\rfloor\right\},
\quad
a=\binom n{s+1}-n,\quad b=\binom ns-1,\quad
c=\binom n{s+2}-\binom n{s+1}.
}
$$

The second bound is asymptotic to $\binom{3s+3}{s}/(2s)$ and strictly improves the power-family cap for every $s\ge2$. It follows by retaining both the ambient source dimension and the tensor rank-stratum bound in the kernel incidence. Intersecting with the singleton-injection open bounds the entire reduced primitive multiplication kernel. Critical injection itself remains open.

The [coefficient-codimension theorem](20261027-constant-kernel-coefficient-codimension.md) makes the completed constant result quantitative. For a suitable fixed real diagonal $\alpha$, the bad odd-coefficient locus has codimension at least

$$
\boxed{k_q=2^{q-2}-\frac{q-3}{2}.}
$$

The bound holds in the full $\beta$ space and in its actual quotient by $D\Lambda^3W+\alpha W$. A generic coefficient subspace of dimension at most $k_q$ has constant-kernel vanishing for every nonzero coefficient class. The proof uses full flattening of the independent singleton orientations, followed by a cone-section codimension inequality. It does not claim the same codimension in the full $(\alpha,\beta)$ space.

## Linear infinity section

For a linear source $u(\tau,v)=\tau u_0+u_1(v)$, the four coefficient equations must be retained together. In particular, the infinity equation does not put every coefficient of $u_1$ in the constant infinity radical.

The [actual linear infinity theorem](20261027-diagonal-linear-infinity-intersection.md) uses a generic real diagonal $\alpha$ and the group $\prod_i\operatorname{SL}_2$. Testing one pair at a time removes every $\operatorname{Sym}^2V_i$ factor. All surviving types are $V_J=\bigotimes_{i\in J}V_i$ with $|J|$ odd. For $|J|\ge3$, mixed cubic tests and the definite primitive metric force their inside primitive images to agree. The multiplicity therefore injects into an intersection of actual multiplication images:

$$
\mathcal I_{\alpha,J}\hookrightarrow\bigcap_{i\in J}S_i.
$$

After removing the forced vector-Koszul family, the same injection holds modulo its common image. Independent actual coefficient blocks make the highest odd type $|J|=2s+1$ vanish generically. Only the types $1,3,\ldots,2s-1$ remain. The type of size one is exceptional because its inside source is paired.

The [orientation obstruction](20261027-linear-kernel-orientation-obstruction.md) shows why the old explicit witness cannot finish this step. For every coefficient, there is an injection

$$
\operatorname{Ann}(\beta)^{q-4}\hookrightarrow\ker(T\text{ in polynomial degree }1),
\qquad \xi\longmapsto v\xi.
$$

For odd $q\ge11$, the explicit constant witness has a large annihilator of this degree, hence many actual reduced linear kernels for every $\alpha$. These kernels persist throughout its coefficient class modulo $D\Lambda^3W+\alpha W$. A new coefficient class, rather than a change of representative, is necessary for a linear-kernel witness.

The [two-power socle theorem](two-power-odd-socle-20261027.md) identifies a separate specialization obstruction. For distinct nonzero weights,

$$
\dim\operatorname{Soc}\bigl(\Lambda W/(L^s,A^{s+1})\bigr)^{4s+1}
\ge2^{2s-1}\binom{3s+3}{2s-1}.
$$

Explicit classes are $[\sigma_S B(t)^{s+1}]$ with $|S|=2s-1$ and $B(t)=\sum_i z_i/(t-\lambda_i^{-1})$. Rational-normal-curve restriction kills every actual deletion and insertion image in the dual. Thus the power family cannot witness vanishing of the odd socle. These classes are not asserted to lift through the full odd-coefficient equations.

The [full power-radical theorem](20261027-full-power-primitive-radical.md) also classifies every singleton sector of the primitive common radical:

$$
\{p\in P_L^{2s+4}:A^{s+1}\rho(\mathfrak{sp}(W))p=0\}
=P_L^{2s+4}\cap\ker A^s.
$$

It reduces the first forced normal equation to the actual map $Q_\beta=A^s\Pi C_\beta$ on $\Lambda^{q-4}W$. The family has $\bigcap_\beta\ker Q_\beta=0$, with the actual coefficient quotient retained. Injection for one coefficient does not follow, and the remaining mixed and quadratic equations are still imposed.

The [penultimate symbol theorem](symplectic-penultimate-symbol-rank-20261027.md) proves the sharp bound $\operatorname{rank}(v\mapsto vp)\ge q+2$ for every nonzero $p\in(\Lambda W/(D))^{2q-5}$. Together with the exact pure-$z$ compatibility equations, it eliminates every nonzero compatible socle class having a pure-$z$ representative if $\dim\ker(\beta M\beta)\le q$. That core-corank bound is unproved; a general class can also have cancellation between its pure-$z$ and forced pure-$W$ obstructions, so the proposition does not remove the full prolongation quotient.

## Actual primitive alignment

Let $R$ have dimension $3q-2$, let $\gamma$ be generic balanced, and let $b\ne0$ be a class in $H_\gamma^{q+1}$. Write

$$
J_b=\ker(\Lambda^{q-3}R\xrightarrow{b}H_\gamma^{2q-2}),
\qquad r=\rho(b).
$$

The [hyperplane-incidence theorem](20261027-hyperplane-incidence-primitive-alignment.md) proves a noncoordinate alignment result throughout

$$
\boxed{r\le2q(q-3).}
$$

Every hyperplane then contains a decomposable support from the reduced Grassmannian section. Pair-compatible primitive values descend along this proper incidence to one global vector. Consequently there is one canonical cycle representative $b^\circ$ killed literally by every decomposable element of $J_b$, and it realizes every lower-degree decomposable cohomological annihilator literally as well. The normalization is regular on smooth rank families and linear on a fixed-kernel fiber.

Let $J_{\mathrm{dec}}$ be the span of those decomposable multipliers. The same result gives

$$
\boxed{
\dim(J_b/J_{\mathrm{dec}})
\ge\binom{2q-3}{q-3}-r.
}
$$

Thus an actual survivor of small rank requires an exponentially large gap between its reduced decomposable span and its full multiplier kernel. If the decomposable span equals the kernel, the binomial rank bound follows immediately.

The [nilpotent Plücker construction](20261027-nilpotent-plucker-span-direction.md) prevents silently identifying these spaces. A uniform codimension-three section has reduced-span defect exactly one, carried by a nonzero square-zero linear section. Its defect stays one as the ambient parameter grows, so it does not supply the much larger defect needed by an actual low-rank survivor.

## Principal syzygy and image motion

The [distinguished Betti theorem](actual-distinguished-betti-obstruction-20261027.md) identifies the precise actual obstruction to full primitive alignment. For the polynomial contraction kernel $M$ of the literal multiplier image, it is

$$
\zeta_b\in\operatorname{Tor}^{S}_{2q-2}(M,\mathbb C)_{2q},
\qquad
\zeta_b=0\Longleftrightarrow\text{all actual primitives align}.
$$

The class is the image of the unique last syzygy of the balanced principal kernel. It survives in the raw projected quadratic module. Passing to saturation or to $M$ can kill it only through a degree-one Koszul boundary, explicitly

$$
\widetilde b\,v\Gamma^{-1}(vu)=v\mathsf L(vu).
$$

The values of $\mathsf L$ must belong to the first exterior colon of the actual literal image. Arbitrary quadratic or higher-degree generators cannot provide this cancellation. The actual colon module is identified as $E/((\gamma):\widetilde b)$, with dual ideal $\widetilde b\operatorname{Ann}(\gamma)$; it is not replaced by an arbitrary module with the same numerical invariants.

The [principal rigidity theorem](20261027-principal-module-rigidity-and-cyclic-extension.md) separately proves

$$
\operatorname{End}_E^0(H_\gamma)=\mathbb C,
\qquad
\operatorname{Hom}_E^0(H_\gamma,H_\eta)=0
\quad(\mathbb C\gamma\ne\mathbb C\eta).
$$

The cyclic pure resolution forces these identities. For the actual constant-kernel fiber $V_J$, its nontrivial projective directions are exactly a kernel of an Ext map:

$$
V_J/\mathbb Cb
\cong\ker\bigl[
\operatorname{Ext}^1_E(H/Eb,H)_0
\longrightarrow\operatorname{Ext}^1_E(H,H)_0
\bigr].
$$

Global endomorphism amplification is therefore absent for one principal coefficient. The remaining extension space and projected conormal are not bounded here.

## Unrestricted source and output complexity

The [output-incidence theorem](unrestricted-source-output-incidence.md) absorbs the entire source space in the first secondary equation. Fix any middle-isomorphism form $H$ on $W$ of dimension $3q-3$. If $Z\subset\mathbb P(\Lambda^{q+1}W)$ has dimension $D$, then the actual coefficient locus with a nonzero output in $Z$ has codimension at least

$$
\boxed{
(1-\lambda_q)\binom{2q+1}{q}-D
>\frac78\binom{2q+1}{q}-D,
\qquad \lambda_q<\frac18.
}
$$

The ordinary exterior tensor rank strata charge every source, including the zero-output branch. Hence every nonzero first output has exterior border length greater than a cutoff of order $4^q/q^{5/2}$. For $q=2p+5\ge5$, no output belongs to any moving module

$$
\sum_{j=0}^{p+3}X^{p+3-j}\Lambda^{2j}V,
$$

where $X$ is any two-form and $V$ any ordinary half-dimensional plane. Border sums of order $2^p/\sqrt p$ are also excluded. There is no source factor or ideal restriction in these statements; the remaining restriction is on output complexity.

The [three-plane theorem](three-plane-output-ideal-exclusion.md) gives another all-source first-equation result. For odd $q\ge21$, generic full pairs satisfy, simultaneously for every three-plane $F$,

$$
\boxed{(H^{-1}\eta)^{-1}((F))=HF.}
$$

At the power witness, a six-dimensional Lefschetz map kills the additional intermediate output component, and the lower primitive rows account for the invisible source modules. The proof bounds the entire fixed-plane bad family before allowing the plane to move. The retained free coefficient then excludes relative projective source families in $(F)/HF$ of total dimension less than $\binom{4p+3}{2p+2}$.

The [fixed-power compression theorem](fixed-power-compression-normal.md) repairs the specialization issue in the conormal route. At fixed $H=X^p$, a parabolic orbit gives the actual bivector constraint

$$
(X^{n-2})^{-1}\bigl(X^{p-1}d(a)d(c)\bigr)\in\Lambda^2V
$$

for every compression kernel/covector-kernel pair. Interior source pairs make it zero. Stronger upper-middle product constraints specialize on kernel subspaces with an explicit codimension loss $\Delta$, the possible increase in compression rank. The actual normal matrices have rank at most $\Delta$. No equality $\Delta=0$ is assumed.

## Lower Schur form

The [record-weight theorem](secondary-record-weight-obstruction.md) treats arbitrary coefficient weights, including ties. If the first index attaining the largest weight is at least two, the candidate extremal determinant face has an actual moving radical. Only two leading patterns remain: the full primitive-coefficient form, or a bottom block controlled by coefficient index zero with all higher blocks controlled by coefficient index one. This rules out changing the ordering alone as a general repair.

The [Lefschetz descent theorem](secondary-lefschetz-schur-descent.md) identifies the remaining lower form using the literal central inverse $L^{p-2}$. Its exact completed square is

$$
\mathcal B(t)=C-(A+tF)^{\mathsf T}Q(A+tF).
$$

Writing $R=\ker F$ and $E=\operatorname{im}F$, a symmetric linearization proves that the coefficient in degree $2\operatorname{rank}F$ is nonzero exactly when the constant form on $R\oplus\operatorname{Ann}(E)$ is nondegenerate:

$$
\mathcal T((x,\lambda),(y,\mu))
=C(x,y)+\lambda(Ay)+\mu(Ax)+Q^{-1}(\lambda,\mu).
$$

No intermediate pairing is assumed invertible. If the restricted $Q^{-1}$ has a radical, its actual linear coupling must be surjective, followed by nondegeneracy of the corrected form on that coupling kernel. The all-source two-group face has a second exact formula covering the highest primitive source block. These give concrete residual targets, whose required nondegeneracy remains unproved.

## Endpoint and critical coefficient

The [two-step symplectic injection](symplectic-two-step-primitive-kernel-exclusion.md) proves

$$
\omega^2\beta:\Lambda^{p-2}H\hookrightarrow\Lambda^{2p+2}H
\qquad(\dim H=3p+1,\ p\ge3\text{ odd}).
$$

For odd $p\ge7$, one generic $\beta$ works for every symplectic $\omega$. The endpoint source kernel consequently avoids $\omega\Lambda^{p-2}H$ and embeds in $P_H^p$.

Its actual remaining form has the [commutator expression](symplectic-residual-commutator-boundary.md)

$$
S_\beta(a,b)=\tfrac12\Omega(\beta,[J_a,J_b]\beta).
$$

An abstract commuting family shows why rectangular injection alone cannot bound its nullity. The [mixed Hodge calculation](alternating-endpoint-mixed-hodge-schur-sign.md) likewise retains three adjacent pairing bands and shows that the central pairing is an imaginary Hermitian pairing. Positivity does not establish its nondegeneracy.

The [critical Wick construction](20261027-critical-wick-top-even-block.md) is positive: for every odd $q\ge5$, an explicit cycle of replacement two-forms makes the entire block $M_{q-1}$ nonsingular. A Boolean primitive quadratic component supplies its nonzero Schur complement. The specialization still has large kernels in other blocks, so it is not yet a small-corank critical coefficient.

The [six-cycle exchange theorem](20261027-critical-greedy-order-exchange.md) gives a second noncancellation mechanism. Every color-preserving six-cycle exchange has sign ratio $(-1)^u$, where $u$ is its physical block size. Even $u$ produces an actual shared-coefficient Pfaffian term of magnitude two. Such a nonsingular protected block can be missed by every greedy order. Global even-switch connectivity, or a covering by these blocks, remains unconstructed.

## Remaining target

The most direct next tasks are the lower odd singleton intersections together with the full mixed coefficient equations; a bound on the large decomposable-span defect or the distinguished actual Betti class; and nondegeneracy of the exact linearized Schur residual. The unrestricted-source output theorem also leaves a concrete question: whether the second cycle equation forces an output into one of the excluded complexity families.

At the critical seed, the top even Wick block now has a uniform witness, while the other even and odd blocks still need compatible rank witnesses. None of the recorded specialization obstructions is a counterexample to RC. The full quantifiers over odd $q$, all $N$, and full complex coefficients remain the objective.
