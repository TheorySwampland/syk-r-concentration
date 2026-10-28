# Research result

Updated 2026-10-28. **The exact generic all-$q$, all-$N$ RC proposition is neither proved nor refuted.** No new complete RC parameter range is claimed. The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. New arguments have saved derivations and remain pending independent mathematical review.

The [specified proposition](../input/39-syk-r-charge-concentration.md), [provenance](../input/README.md), and [entry](../ENTRY.md) retain their original scope. The synthesis at commit f420eb1 is preserved verbatim in [RESULT-3.md](RESULT-3.md); the earlier detailed proof-status map is in [RESULT-2.md](RESULT-2.md). Those records retain the earlier rank bounds, contraction results, and corrections. The present report emphasizes the strongest current results and the full remaining obligations.

## Actual even multiplication

The [central even-injection theorem](../work/central-even-injection.md) proves a single-multiplier statement on the central complex used in the normalized first-wall slice. For every odd $q\ge5$, $\dim W=2q+3$, and fixed maximal-rank two-form $\beta$, generic full $\eta\in\Lambda^qW$ satisfies

$$
\beta:H_\eta^b(W)\hookrightarrow H_\eta^{b+2}(W)
\qquad(0\le b\le q).
$$

Its primitive-quotient incidence proof establishes the stronger boundary-preimage identity

$$
\{a\in\Lambda^2W:\eta a\in\beta\Lambda^qW\}
=\mathbb C\beta.
$$

The [square theorem](../work/central-even-square.md) further proves, for every odd $q\ge7$,

$$
\beta^2:H_\eta^{q-1}(W)\hookrightarrow H_\eta^{q+3}(W).
$$

The two results have separate proofs; the square is not inferred by iterating injection through degree $q$. Both extend to the actual universal polynomial maps, allowing arbitrary dependence on the odd-form and two-form coefficients. The $q=5$ square remains an explicit rank-stratum gap.

These theorems control actual maps and their incoming boundaries. They do not prove injection of the remaining odd-dimensional matrix of normal coefficients, or of the endpoint $(q-1)$-form action in dimension $3q+2$.

## Generic generator and actual induction

Write $G=H_C/(V H_C)$ for the minimal-generator quotient. The [generic socle theorem](../work/generic-generator-socle.md) proves, for every odd $q\ge3$ and $N\ge3q+2$,

$$
\operatorname{Soc}(H_C)^r=0\quad(r\le2q-1),
\qquad
G^d=0\quad(d>N-2q).
$$

It uses the established lower gap through degree $q$, the actual hyperplane module, and polynomial Koszul division. Consequently, generic cohomology at $N=3q+2$ is generated in degrees $q+1,q+2$. At the first wall $N=3q+3$, all generators lie in $q+1,q+2,q+3$.

The [generation-width inequality](../work/generation-width-bound.md) gives the remaining structural target. If the generic bottom degree is $p$ and the last minimal-generator degree is $p+g$, then

$$
N-2p\le q-1+g.
$$

The [exact generator-gap law](../work/generic-generator-gap.md) supplies the complementary pointwise upper bound $g\le N-2p-q+2$. For generic coefficients, $g$ is one of the two nonnegative possible values $N-2p-q+1$ and $N-2p-q+2$; generic-vector injection on the bottom selects the first. Together with the neighboring even-dimensional window, this proves that **all-dimension RC is equivalent to all-dimension generation in the bottom two degrees**. It does not prove either property universally.

A first-wall defect in degree $q+1$ has generator gap exactly two and requires a generator in degree $q+3$. That last degree is also permitted when the actual bottom is $q+2$, so its mere occurrence is not a counterexample. The [resolution](../work/generic-generator-resolution.md) and [full-derived formulation](../work/generic-generator-bgg.md) retain the actual principal coefficient and the remaining product block.

The [common-variable extension](../work/mixed-induction.md)

$$
C^+=C+y(B+xD)
$$

has an exact first transfer and propagates an even-dimensional RC seed precisely when one actual mixed column $(\bar B,\bar D):A\to A^*\oplus J^*$ injects the bottom cohomology. The [stable seed law](../work/cohomological-column.md) preserves two-degree generation through every successful step. A uniform theorem for the actual column is still missing.

The [lowest-degree factor theorem](../work/radical-action-stratum.md) identifies the annihilator of a linear subspace $L$ with

$$
\operatorname{Ann}_{H_C^p}(L)
\cong\det L\otimes H_{C\bmod L}^{p-\dim L},
$$

assuming only the lower gap. It strengthens actual action-rank and support bounds. The [quotient-incidence analysis](../work/radical-annihilator-incidence.md) and [general residual-codimension theorem](../work/radical-residual-codimension.md) now control higher residual degrees as well. In the full coefficient space,

$$
\operatorname{codim}\{F:H_F^r\ne0\}
\ge
\max_{K>r}(K-r)\binom{\lfloor m/K\rfloor}{q},
\qquad F\in\Lambda^q\mathbb C^m.
$$

This yields a growing generic linear-action floor. It does not control every moving residual stratum or prove single-$D$ repair.

The [Frobenius radical](../work/frobenius-radical.md) equals an allowed odd endpoint generically. A blanket corank-one bound would be a stronger, already false endpoint-selector assertion. [Product-shadow](../work/radical-shadow-stratum.md) and [compression](../work/radical-compression-refinement.md) constraints retain the whole actual residual. Their fixed-product and fixed-functional cases have different conclusions. Adding many repair variables with [one common factor](../work/common-variable-width-limit.md) creates a forced low-degree class and cannot replace single-map injection.

## Full normal family and representation range

The [normalized slice](../work/universal-normal-slice.md) cancels a decomposable volume pivot by an exact quadratic transfer. The remaining differential includes all source U degrees, all linear normal terms, and their quadratic return. Its pure-W central cohomology is nonzero; it cannot be discarded by a blanket exactness assumption.

The [odd-normal base](../work/odd-normal-base.md) gives the complete actual base residual and the target quotients for additional columns. It also proves a uniform restriction: if only normal degrees $2,\ldots,J$ are retained, then $q>2J+3$ forces nonzero first-wall cohomology. A successful all-$q$ witness must therefore reach growing normal degree. Completing every mixed term with the same vector factor still leaves a nonzero mapping-cone cokernel.

The [polynomial-kernel analysis](../work/normal-polynomial-kernel.md) preserves arbitrary dependence on the normal coefficients. It rules out proposed matrix amplifications using only vector-wedge entries under a fixed two-form, and also certain decomposable three-form entries. These are obstructions to restricted families, not generic counterexamples. The [Pfaffian family](../work/pfaffian-normal-family.md) retains all higher even normal degrees and has a scalar coefficient-ring homology theorem; specialization to actual exterior two-forms is nonflat and remains unresolved.

For the actual universal cohomology, the [highest-vector division theorem](../work/matching-ray-threshold.md) gives exact stabilization along matching row-insertion rays. The [deficit theorem](../work/universal-deficit-threshold.md) now proves the stronger simultaneous first-wall restrictions

$$
\ell(\lambda)\le m-q-1,
\qquad
\tau_q(\lambda)=\sum_i(\lambda_i-q)_+\ge7q+2
\quad(q\ge5).
$$

Here $m$ is coefficient degree and $\lambda$ is the actual matching partition. The row bound holds for all odd $q\ge3$. It combines the inherited buffer division theorem with the exact one-site mapping cone and excludes entire total isotypic components, including every coefficient channel.

The [matching isolation theorem](../work/matching-specht-isolation.md) adds the exact width requirement $\lambda_1=3q+3$ for a first-wall candidate. Standard [divisor-saturated monomial homology constructions](../work/matching-nonvanishing.md) force width at least $4q+1$ and therefore cannot provide such a counterexample. No surviving constituent has been constructed; the full superposed representation and differential problem remains open.

The remaining endpoint condition is still the universal even-action injection

$$
B:P_s\otimes\mathcal H_Y^{k,q+1}
\longrightarrow
P_{s+1}\otimes\mathcal H_Y^{k,2q},
\qquad
\dim W=3q+2.
$$

The [all-deficit reduction](../work/universal-capelli-threshold.md) retains every $s,k$ and the actual shared coefficients. Buffer division removes $k\le q+1$; larger deficits remain. First-wall torsionfreeness makes a genuine surviving universal class a generic RC defect.

[Multiple-pivot compatibility](../work/universal-multi-pivot.md), reflexivity, and fixed representation cutoffs do not alone force vanishing: explicit positive-rank module models satisfy them. The actual differential and saturation by every polynomial remain essential. The [discriminant-gradient calculation](../work/universal-discriminant-homotopy.md) supplies a canonical incoming splitting and all higher contractions, but its scalar and trace do not establish invertibility.

## Auxiliary projected-power determinant

This auxiliary degree $p$ is distinct from the physical odd interaction order $q$. For $N=3p-1$, let $T_N$ be the Boolean algebra, $P_p=\ker f$ its primitive degree-$p$ space, and $h(a)=\pi_p((\sum a_i z_i)^p)$. The full square multiplier

$$
M_h:P_p\longrightarrow(T_N)_{2p}
$$

has determinant $c_p\Delta(a)^\kappa$. The constant $c_p$ remains unproved nonzero.

| Completed result | Exact remaining scope |
| --- | --- |
| [Bethe row formula](../work/bethe-row-symbol.md) and [moment filtration](../work/bethe-moment-filtration.md) give actual corrected row symbols and injection on $L^{p-3}(T_N)_2$ for $p\ge6$. | Algebra generation and detected row layers do not prove the full linear span. |
| [High-moment classification](../work/high-moment-rectangle.md) identifies every $K_p^{(r)}$, $\lceil p/2\rceil+1\le r\le p$, with the full rational-Vandermonde rectangle of width $p-r$. | Lower moment layers are not identified by that normal-jet argument. |
| [Width-three injection](../work/rectangle-cubic-injection.md) injects the complete width-three source for $p\ge7$, hence all $K_p^{(p-3)}$ for $p\ge8$, of dimension $\binom{p+3}{3}$. | These source spaces are nested; their dimensions are not added. Wider source injection remains open. |
| [Coefficient descent](../work/rectangle-coefficient-descent.md) gives general-width ideal/divisibility constraints, complete highest-space ranges, and every successive coefficient-layer equation. | Its ranges do not cover the full rectangle. |
| [Exact collision reduction](../work/collision-kernel-closure.md) and [coupled kernel](../work/second-normal-kernel.md) retain exponentially many sources omitted by the earlier tensor module. | The full coupled kernel is not eliminated. |
| [Möbius resolvent](../work/mobius-collision-resolvent.md), [source gauge](../work/collision-source-gauge.md), and [state filtration](../work/collision-state-support.md) control the actual all-order images and old inverses. | Closure of all subsequent source lifts, with arbitrary old-kernel controls, remains open. |

The completed collision rank gains remain in [RESULT-3.md](RESULT-3.md), with their actual corrections and additivity hypotheses. The [depth theorem](../work/normal-recursion-termination.md) rules out elimination through order equal to the auxiliary collision parameter once that parameter is at least eleven, and gives an asymptotic necessary depth of at least five quarters of it. The [full new graph family](../work/coupled-moment-third-repair.md) survives the third normal. Its intrinsic moment ranks are not actual normal-rank gains.

The [mixed-pole theorem](../work/collision-resolvent-pole-obstruction.md) shows that repeated single-pole nilpotence does not bound arbitrary mixed-pole words. [Gaudin invariance](../work/actual-kernel-gaudin-closure.md) and the [contravariant bridge](../work/collision-contravariant-bridge.md) retain explicit unproved full-map conditions. Invertible Bethe or Hessian bases do not establish the multiplier determinant.

The [full hierarchy calculation](../work/gaudin-hierarchy-determinant.md) retains the transverse corrections missing from the bare Bethe-path limit. The [Specht formulation](../work/gaudin-specht-resolution.md) identifies the actual full polynomial kernel as a simultaneous syzygy intersection. The [Dunkl calculation](../work/gaudin-dunkl-intersection.md) gives its exact polynomial defect: proving actual stability would eliminate the kernel in every degree, but ideal stability alone leaves a nonzero cross term. The [web-entry formula](../work/positive-web-determinant.md) and [sign theorem](../work/web-sign-structure.md) exclude diagonal gauges to a nonnegative literal web matrix on certain ordered-site regions; non-diagonal organization remains possible.

## Actual rectangle and response intersection

The [bounded descent theorem](../work/descent-intersection.md) identifies full symmetric descent with one first collision jet in the actual box. The [complete remainder](../work/remainder-koszul.md) has an exact lower-parameter Wronskian form, with the extra generator and coefficient dependence retained. The [corrected row homotopy](../work/corrected-dunkl-homotopy.md), [paired normal operator](../work/paired-normal-operator.md), and [square-equation comparison](../work/square-equation-intersection.md) give full-source formulations, not an intersection-vanishing theorem.

The [binary-power interface](../work/binary-form-theorem-bridge.md) preserves the precise external maximal-rank theorem and its actual applicability boundary. The canonical lift leaves its injective width; [direct kernel identification](../work/rectangle-power-kernel-obstruction.md) fails uniformly. [Fixed-cluster tests](../work/rectangle-cluster-boundary.md) can miss sources with nonzero actual image.

For the separate first-wall response problem, [every coefficient-linear universal syzygy before actual base division vanishes](../work/global-obstruction-closure.md), with arbitrary non-equivariant maps and slot mixing. After division, the exact unproved condition is

$$
\operatorname{im}\Psi\cap
\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,C_\gamma Z)=0.
$$

The actual generic base removes every decomposable dual test used in the pre-division proof. [Coupled compression](../work/response-compression.md), [base-lift constraints](../work/base-response-lift.md), and the [two-carrier criterion](../work/coupled-carrier-response.md) preserve the remaining large-rank, all-degree problem. The [primitive projection spectra](../work/primitive-star-compression.md) distinguish containing and avoiding stars; the former estimate cannot be used for the actual latter orientation.

The [exact base-extraction theorem](../work/base-extraction-rank.md) now determines the whole-source minimum coefficient-evaluation rank, including every Lefschetz level. Combined with [ordered source incidence](../work/carrier-source-incidence.md), it proves actual base injection after quotienting by **every one decomposable carrier simultaneously on one generic base open**. The [two-carrier analysis](../work/two-carrier-base.md) leaves a precise near-contained source stratum. Vanishing on decomposable diagonals and Grassmannian lines does not yet eliminate the full mixed response.

## Obstruction and continuation

The [generic parity analysis](../work/generic-obstruction.md) shows that grading, nilpotence, duality, and scalar stabilizers permit an abstract RC complex for every admissible pair. The [actual hyperplane theorem](../work/exterior-bgg-support.md) gives exact exterior-module and support identities. The [endpoint BGG theorem](../work/exterior-bgg-endpoint.md) shows that the full stable morphism faithfully retains the action while every twisted physical pushforward erases positive even multiplication. Such tables cannot prove the required injection.

The decisive obligations remain actual endpoint or normal-matrix injection, full auxiliary determinant/rectangle closure, generic control of the extra generator, or a genuine generic cohomology counterexample. Whole-space web and matching-homology searches now complement the continuing algebraic branches. No claim from a special coefficient family, moving-kernel truncation, common-kernel test, or unsaved observation is promoted to RC.

The [current continuation record](../work/continuation-6.md) records proof readiness and organization. Owner's 32-concurrent-agent limit and three-level hierarchy were retained. The entry was reread in full. No finite $(q,N)$ enumeration or numerical exterior rank certificate was used; unchanged completed checks were not rerun. Research stopped under Owner's instruction when the weekly meter reached 1% remaining; the [quota handoff](../work/quota-handoff.md) preserves the unresolved objective and resumption boundary.
