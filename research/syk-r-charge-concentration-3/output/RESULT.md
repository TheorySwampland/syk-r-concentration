# Research result

Updated 2026-10-28. **The exact all-$q$, all-$N$ RC proposition is neither proved nor refuted.** No new complete RC parameter range is claimed. The new general arguments below await independent review. The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$.

The authoritative [proposition](../input/39-syk-r-charge-concentration.md), [input provenance](../input/README.md), and [entry](../ENTRY.md) retain their original scope. The complete report at commit `ef11b79` is preserved in [RESULT-2.md](RESULT-2.md); it contains the prior proof-status map, including the correction to the ordinary transverse-normal claim.

## Actual collision rank

Let $r$ be the auxiliary collision parameter, $p=r+1$ the projected-power degree, and $\mu_m(j)=\binom mj-\binom m{j-1}$. This $r$ is distinct from the odd interaction order of RC. Let $B_r$ denote the explicit second-normal lower bound in [mixed-collision.md, equation (6)](../work/mixed-collision.md), including its two-copy middle/highest gain.

Further actual gains are now proved:

$$
\operatorname{rank}_{\mathrm{gen}}M\ge B_r+
\begin{cases}
\mu_{4s}(s-1)-\mu_{4s}(s-2),&r=2s\ge4,\\
(2^s-1)\mu_{4s+2}(s),&r=2s+1\ge5
\end{cases}
+2\mathbf1_{\{3\mid r,\ r\ge9\}}.
$$

The [even third normal](../work/mixed-third-residual.md) retains the leading bare source, the order-D middle repair, the old lowest source, and both complete lower second-normal image lines. Its final scalar has a positive polynomial certificate for every $r\ge4$. The [odd mixed second normal](../work/odd-mixed-second.md) retains both first lifts and the complete D² quotient; its block-triangular argument proves additivity with the preceding C² minor. Neither gain comes from an uncorrected symbol.

The [interior symbol theorem](../work/interior-mixed-symbol.md) determines the four-dimensional string image uniformly and the [interior residual analysis](../work/interior-mixed-residual.md) identifies which actual field lifts are required. The [quadratic kernel module](../work/quadratic-collision-kernel.md) retains the joint C², CD, D² kernel and its moment actions. A common-chain lifting ansatz is excluded uniformly in the [coupled-lift calculation](../work/collision-coupled-lift.md), without excluding arbitrary compatible preimages.

For the interior family $r=3i$, $i\ge3$, the [resonant third-normal theorem](../work/resonant-third-normal.md) proves the additional rank two in the formula above. Its [genuine square-image quotient](../work/resonant-collision-quotient.md), [explicit sources](../work/resonant-collision-source.md), corrected two-by-two matrix, and shifted-positive determinant certificate are retained. Primitive-index support proves additivity with the parity gains on the same actual family. Full collision invertibility remains open.

The [complete second-normal reduction](../work/collision-kernel-closure.md) retains the middle, highest, and bare sources and reduces the remaining problem to an explicit band operator on pairs of graded moment strings. Its [coupled kernel theorem](../work/second-normal-kernel.md) proves that the previously known jointly killed tensor module is strictly smaller than the actual kernel: for every $r\ge5$, at least $2^{r-1}-1$ additional independent classes survive, with a further disjoint exponential family for $r\ge7$. Explicit source graphs retain their same-parameter cancellations. Propagation only on the old tensor module cannot close the determinant.

The [termination analysis](../work/normal-recursion-termination.md) derives the exact determinant valuation at the current augmented base. It proves that the complete corrected recursion cannot eliminate every source through order $r$ for $r\ge11$; any successful detection depth is asymptotically at least $5r/4$. A finite actual state-space criterion retains all corrections, but its stable subspace remains unclassified. This rules out a low-order termination argument while preserving the completed rank gains.

## Shared moment hierarchy

Put $F_a(w)=\sum_iw_i^a f_i$ on the Boolean algebra, and let $K_j^{(r)}(w)$ be the degree-$j$ common kernel of $F_0,\ldots,F_{r-1}$. The [higher-moment theorem](../work/higher-moment-direction.md) proves

$$
F_r(w)^k:K_j^{(r)}(w)\twoheadrightarrow K_{j-k}^{(r)}(w)
\quad\text{when }N\ge(r+2)j-k,
$$

for $r\ge1$, $j\ge2$, $1\le k\le j$, with exact rank

$$
[z^{j-k}](1-z)^r(1+z)^N.
$$

A direct multi-block proof establishes the generic statement while retaining all shared weights and primary ranks. A verified rational-normal-curve power-ideal identification extends it to every distinct configuration and gives cokernel one immediately below the threshold. The source theorem and its exact applicability are cited in the proof.

The same identification proves the primitive repair criterion

$$
f_{w^2}\eta\in f_w^2P_{j+1}
\quad\Longleftrightarrow\quad
f_{w^2}^{\,N-2j}\eta=0,
$$

for $N-2j\ge2$ and $\eta\in\ker(f,f_w)$ in degree $j$. It isolates the actual resonance obstruction; a moment rank alone is used in a collision argument only after its corrected quotient coefficient is shown nonzero.

## First-wall cycle constraint

The [higher-contraction theorem](../work/jacobian-compatibility.md) strengthens the earlier Jacobian result. For odd $q\ge13$ and $N\ge3q+3$, every degree-$(q+1)$ cycle in the Hessian ideal generated by $\iota_i\iota_jC$ is a boundary. At $N=3q+3$ and odd $q\ge51$, this holds for all $r$-fold contractions with $r=\lfloor q/10\rfloor$.

Every upper class consequently has a representative annihilating that contraction ideal, and

$$
H_C^{q+1}\hookrightarrow(\Lambda^rV)^*\otimes H_C^{q+r+1}.
$$

The proof supplies a highest-weight incidence criterion with all operator constituents retained. It does not reach $r=q$ and does not force the first-wall group to vanish.

The [high-support incidence theorem](../work/high-support-incidence.md) proves a separate uniform exclusion after arbitrary Jacobian correction. At the first wall, for every odd $q\ge7$,

$$
\operatorname{Ann}(C)_{q+1}\cap(J_C+X_2)=CV,
$$

where $X_2$ is the union of second osculating cones of the Grassmannian. These cones include factorless, full-support square-zero forms. Arbitrary defect classes are not proved to enter them.

The [derivative-origin compatibility theorem](../work/derivative-origin-compatibility.md) also gives a precise limitation: polynomial Jacobian-annihilator sections of degree $N\binom N2$ interpolate every generic upper value. Shared coefficient jets, Euler identities, and polynomial termination therefore supply no further zeroth-order exclusion by themselves. The exact principal-boundary jet formula is retained.

## Global section and pencil

The earlier corrected two-jet theorem remains the exact global criterion: $H^0(\mathcal K(1))$ is the kernel of an explicit second obstruction on the first-compatible line kernel. Its unconstrained predecessor vanishes generically by constant rank; that claim has not been reinstated.

The [pencil-generator theorem](../work/pencil-generator-constraint.md) constructs commuting coefficient operators on every minimal-generator space $Q_j=K_j/(xK_{j-1}+yK_{j-1})$. When $\dim K_1=1$, zero first-free response is equivalent to a coefficient-linear universal syzygy. Its quadratic contribution to the second obstruction is an explicit vector-Cartan cycle. Excluding that actual syzygy remains open.

The [zero-free-rank theorem](../work/zero-free-rank.md) supplies an exponential evaluation-rank floor after the same actual base quotient, excluding transfers of rank at most three throughout the range. The [quadratic transport calculation](../work/quadratic-jet-separation.md) identifies a derivation kernel in blanket quadratic faithfulness and excludes its scalar actual branch.

The [full universal-syzygy theorem](../work/global-obstruction-closure.md) now proves injectivity of the entire coefficient-linear quadratic-response map before actual base division, for every $s\ge2$. It permits arbitrary non-equivariant maps and all coefficient-slot mixing. Simultaneous descent through isotropic quotients removes every negative-degree block; irreducibility of the projected Grassmannian removes the critical diagonal.

After the actual base division, the remaining problem is the exact intersection

$$
\operatorname{im}\Psi\cap
\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,C_\gamma Z)=0.
$$

The same note proves that a generic actual base removes every decomposable primitive dual test used in the preceding argument, so the theorem does not automatically pass to this intersection. The [derivation exclusion](../work/derivation-transport-exclusion.md), [universal coefficient analysis](../work/universal-coefficient-syzygy.md), and [constant-contraction exclusion](../work/contraction-syzygy-exclusion.md) nevertheless exclude specified operator families through the actual quotient; the last covers all constant-contraction coefficients for $s\ge6$. Arbitrary base-dependent maps and the full second obstruction remain open.

## Gaudin algebra and full-width source

The [Gaudin row theorem](../work/gaudin-row-closure.md) presents the entire reduced generic Bethe coordinate algebra by explicit relations and identifies its associated graded with

$$
T_N/(L,W,T_{\ge p+1}),\qquad N=3p-1.
$$

The actual first rows generate that algebra, and the adjoint multiplier injects the entire $N$-dimensional source $L^{p-2}(T_N)_1$ for $p\ge3$. The [new row-symbol theorem](../work/bethe-row-symbol.md) extends this to the $\binom N2$-dimensional source $L^{p-3}(T_N)_2$ for $p\ge6$, resolving its overlapping leading symbols. These source dimensions are not added because the spaces overlap. The proof gives a normal-order formula for every row and separates $T_1^2$, $T_2$, and the cubic site moment inside the actual linear span. Full linear row-span closure remains unproved.

The [terminal moment theorem](../work/terminal-moment-line.md) proves, for every distinct configuration of $N=3p-1$ sites, that $K_p^{(p)}=\mathbb C R_p$, $F_pR_p=R_{p-1}\ne0$, and $K_p^{(p+1)}=0$. Its proof uses the stated rational-normal-curve normal bundle and an explicit Hankel secant equation. The actual multiplier detects this entire terminal line. Injection on the intermediate flag quotients still requires their corrected target maps.

The [full-width Cartan continuation](../work/rectangle-descent.md) injects matching-power and centered-power factors multiplied by lower-width invariant spaces, with exact multiplicities and conservative overlap accounting. These are actual full-width source families. A global double-point-jet syzygy presentation and exact residue equation retain the entire remaining source.

The [descent theorem](../work/descent-intersection.md) now proves that the single first collision-jet condition $F(x)\mid\mathscr VP$ forces full symmetric descent inside the actual bounded parabolic source. Its proof identifies the differential with the dual Wronskian Koszul differential and applies the cited zero-resonance vanishing theorem. Thus arbitrary rectangle injectivity is exactly injectivity of $P\mapsto\operatorname{rem}_{F(x)}\mathscr VP$ on the complete bounded row-syzygy module. The [Cartan formulation](../work/cartan-intersection.md) gives equivalent deletion and Rodrigues-adjoint systems and excludes a common positive Hermitian metric for the deletion projections. The unrestricted remainder-map kernel remains open.

## Uniform propagation and universal complex

The [common-variable extension](../work/mixed-induction.md)

$$
C^+=C+y(B+xD)
$$

has an exact first cohomology transfer: every higher perturbation term repeats $y$ and vanishes. From an even-dimensional RC witness, it propagates RC by two dimensions exactly when the actual mixed-degree column $(\bar B,\bar D):A\to A^*\oplus J^*$ is injective on bottom cohomology.

The [stable seed theorem](../work/cohomological-column.md) proves that every successful extension preserves generation in the bottom two degrees, including the singular $B$ branch. The volume-form seed has this property. This removes the separate generation obligation from the induction. The same proof gives actual coefficient-action rank bounds and a sufficient stratified incidence criterion for one $D$ to inject the entire radical $R_B$.

The [Frobenius-radical theorem](../work/frobenius-radical.md) identifies the generic $B$ radical with the next odd-dimensional endpoint cohomology. Thus universal corank one would be a stronger endpoint-selector assertion; the published cubic endpoint exception already rules it out. At maximal actual $B$ rank, $R_BR_B=0$ literally, and symplectic-power $B$ reduces its radical to the actual quadratic form $CB^{-1}C$ on $E/(C,B)$. None yet proves the required single-$D$ repair, which is now the remaining induction obligation.

The [broader mixed transfer](../work/dual-koszul-transfer.md) has actual arbitrarily long correction chains. The [Veronese anchor transfer](../work/veronese-anchor-transfer.md) likewise has generically nonnilpotent perturbation transport. Fixed-order truncation is therefore invalid for those broader families; the special common-variable argument has its own exact reason to terminate.

The [universal-complex theorem](../work/universal-complex.md) proves the exact Fischer/Toeplitz identity

$$
\Delta_{m,p}=(m+M)T_m(H_C)-\binom pq I,
\qquad M=\dim\Lambda^qV,
$$

and identifies generic cohomology rank with normalized asymptotic threshold multiplicity. Its explicit torsion growth example, incoming degeneracy strata, and dual-depth calculation prevent confusing universal harmonic classes with generic classes. At the first wall, torsionfreeness makes any universal threshold class a generic defect, but the required all-degree threshold exclusion is not proved.

The [highest-vector division theorem](../work/matching-ray-threshold.md) converts the inherited coefficient-degree cutoff into an all-degree representation restriction. For odd $q\ge5$, $p\ge q$, $N\ge2p+q+1$, every surviving matching partition satisfies

$$
\tau_q(\lambda)=\sum_i(\lambda_i-q)_+\ge6p+(N-p)-q-6.
$$

At the first wall this is $\tau_q(\lambda)\ge7q+2$. The complete total Cartan family is excluded in every coefficient degree, including its alternate coefficient channels. An exact shear chart supplies highest-vector division and boundary descent, proving stabilization on each length-$q$ row-insertion ray without a torsionfreeness assumption. Larger-tail ancestors remain possible.

The [Capelli theorem](../work/universal-capelli-threshold.md) supplies a complementary positive spectral gap on full total isotypic components with $\nu_1=m+1$ in coefficient degree $m$; at the first wall the gap is at least $\binom{2q+1}{q}$. An exact two-component mapping cone also excludes the entire $\nu_1=m$ sector. Thus every first-wall surviving matching partition has at most $m-1$ rows, in addition to the tail restriction above.

The same mapping cone reduces every remaining deficit exactly to injectivity of the universal even $(q-1)$-form on the lower-dimensional endpoint universal module, retaining polynomial dependence on the even coefficients. Collective faithfulness and ambient symplectic injection do not supply this induced injection. The [universal continuation](../work/universal-threshold.md) states this full remaining obligation; no representation channel is discarded by the reduction.

## Obstruction boundary

The [generic obstruction analysis](../work/generic-obstruction.md) and [duality construction](../work/generic-parity-obstruction.md) prove that grading, square-zero, top-wedge duality, and their induced parity constraints jointly admit an abstract RC complex for every admissible $(N,q)$. Scalar stabilizers add no obstruction, and a nonzero-index determinant belongs to a cohomology determinant line unless an additional trivialization is supplied. Any disproof must use further structure of the common exterior multiplier; no such generic counterexample has been obtained.

## Continuation boundary

The next decisive obligations are full coupled collision-kernel elimination, actual injectivity of the global second obstruction, finite-degree Gaudin row closure, unrestricted Cartan descent, and the common-variable propagation column. The higher-moment and contraction theorems constrain those problems but do not replace them.

The root entry was reread in full during this continuation. The team retained Owner's three-level hierarchy and 32-concurrent-agent limit. Completed proof texts were preserved through model-capacity interruptions; no unsaved claim is used as a theorem. The [current continuation record](../work/continuation-4.md) records organization and live work. No finite $(q,N)$ enumeration or numerical exterior rank certificate was used. The universal RC goal remains active.
