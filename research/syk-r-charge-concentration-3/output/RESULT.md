# Research result

Updated 2026-10-28. **The exact generic all-$q$, all-$N$ RC proposition is neither proved nor refuted.** No new complete RC parameter range is claimed. The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. New arguments have saved derivations and remain pending independent mathematical review.

The strongest current results are actual odd two-form matrix injection for every odd $q\ge7$, global-section vanishing for pencils with at most $2s+3$ linear generators in the response problem, and reduction of every possible first RC failure to an active quadratic obstruction in three adjacent generator degrees. Higher compounds, larger moving pencil kernels, and active quadratic vanishing remain open.

The [specified proposition](../input/39-syk-r-charge-concentration.md), [provenance](../input/README.md), and [entry](../ENTRY.md) retain their original scope. The synthesis at commit 604d4f3 is preserved verbatim in [RESULT-12.md](RESULT-12.md), with preceding snapshots in [RESULT-11.md](RESULT-11.md), [RESULT-10.md](RESULT-10.md), [RESULT-9.md](RESULT-9.md), [RESULT-8.md](RESULT-8.md), [RESULT-7.md](RESULT-7.md), [RESULT-6.md](RESULT-6.md), [RESULT-5.md](RESULT-5.md), [RESULT-4.md](RESULT-4.md), [RESULT-3.md](RESULT-3.md), and [RESULT-2.md](RESULT-2.md). Those records retain the earlier rank bounds, contraction results, and corrections. The present report emphasizes the strongest current results and the full remaining obligations.

## Actual central multiplication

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

The two results have separate proofs; the square is not inferred by iterating injection through degree $q$. Both extend to the actual universal polynomial maps, allowing arbitrary dependence on the odd-form and two-form coefficients. The [simultaneous incidence theorem](../work/pfaffian-independent-incidence.md) gives one generic $\eta$ open on which the respective statements hold for **every** maximal-rank $\beta$. The $q=5$ square remains unresolved.

The [spin matrix theorem](../work/pfaffian-spin-eta.md) and its [lower-range consequence](../work/pfaffian-matrix-lower-range.md) now prove injection of the entire odd matrix. If $\dim U=q$, $\dim W=2q+3$, and $\boldsymbol\beta=(\beta_{ij})$ is a skew matrix with independent generic two-form entries, then for every odd $q\ge7$ and full generic $\eta$,

$$
\boxed{
\boldsymbol\beta:U\otimes H_\eta^b(W)
\hookrightarrow U^*\otimes H_\eta^{b+2}(W)
\qquad(0\le b\le q).
}
$$

This also holds for the actual universal polynomial maps, with arbitrary dependence on every $\eta$ and matrix-entry coefficient. The proof constructs one three-direction spin witness, proves the all-channel body Tor gap and the exact boundary-preimage identity, and removes the remaining ambient Pfaffian kernel by generic $\eta$ multiplication. Rank openness and source torsionfreeness then give the independent-entry and polynomial statements. The lower-range extension uses the actual low socle theorem.

The first compound is therefore controlled, including its incoming boundaries. The $q=5$ matrix, higher compounds $\Lambda^k\boldsymbol\beta$ for $k\ge2$, the full corrected normal differential, and the endpoint $(q-1)$-form action in dimension $3q+2$ remain separate open targets. Iterating the displayed map leaves its controlled physical-degree range and does not prove those higher compounds injective.

The [all-dimension matrix bridge](../work/all-dimension-spin-bridge.md) retains the exact primitive obstruction sequence when the body dimension grows to $2p+1$. Its raw kernel depends on parity, later even dimensions have an additional mixed $\eta$-repair channel, and incoming primitive boundaries eventually make the old unquotiented strong condition false. The [module interface](../work/odd-matrix-module-interface.md) gives conditional coefficient-degree and prolongation constraints using RC in smaller dimensions. Neither result transfers the central matrix theorem to all first-failure dimensions.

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

The [all-dimension Cartan reduction](../work/all-dimension-cartan-obstruction.md) now proves that, for fixed odd $q$, any **first** RC failure must occur at even $N$, with bottom

$$
p=\frac{N-q-1}{2}\ge q+1,
$$

and generators only in $p,p+1,p+2$, with both outer generator degrees nonzero. The argument uses the actual flag multiplication and the Cartan–Betti bound under RC in every smaller dimension. It also bounds every exterior Betti row and quantitatively bounds the top generator by the preceding odd endpoint action. It does not exclude simultaneous outer generators.

The [complete critical Koszul lift](../work/third-generator-koszul.md), now [extended to every possible first failure](../work/all-dimension-active-quadratic.md), identifies the entire degree-$(p+q-1)$ socle with the explicit quotient

$$
\frac{\ker[\ell:S_2\otimes H_C^{p+1}\to S_3\otimes H_C^{p+2}]}
{\ell(S_1\otimes H_C^p)},
\qquad S=\mathbb C[t_1,\ldots,t_N],\quad\ell=\sum_i t_i e_i.
$$

The defect detector is the image of the **active** socle $\Lambda^{q-1}V\,H_C^p$ in this quotient. Under the stated three-degree hypotheses, its vanishing is equivalent to $H_C^p=0$. At the first wall this recovers $p=q+1$ and socle degree $2q$; every later compatibility condition of that lift is already automatic. The entire socle need not vanish under RC. The [actual product limitation](../work/third-generator-product.md) shows why Jacobian annihilation, literal product factorization, and boundary status cannot replace the simultaneous $C$-cycle equations on both factors.

The [all-dimension product-support theorem](../work/all-dimension-product-support-gap.md) now excludes every unequal-degree complementary actual cycle product supported inside a subspace of dimension $N-q+1$, for odd $q\ge5$ and even $N\ge3q+3$. Consequently every nonzero active $(p,p+2)$ product at a possible first failure has joint support at least $N-q+2$. The proof uses both cycle equations and the actual transverse coefficient family. Larger joint supports remain open. The [secondary-image complement](../work/secondary-latehead-complement.md) retains the exact remaining span condition; the support theorem does not establish it.

The [all-tail trace formula](../work/product-support-excess-trace.md) and [excess-one calculation](../work/product-support-excess-one.md) retain the corrections from larger supports. A decomposable active product forces a fixed nonzero trace class from those tails; discarding them would erase the actual obstruction. The [secondary complement certificate](../work/secondary-jacobian-exactness.md) excludes coefficient-independent derivation representatives but retains a possible coefficient-dependent one. No full support-excess elimination or secondary-image span theorem follows.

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

The [full exterior-power repair theorem](../work/exterior-power-primitive-repair.md) treats an entire structured product family with one shared $D$. The [persistent-radical theorem](../work/persistent-radical-compression.md) replaces a moving common-annihilator radical by a fixed envelope and identifies the exact restricted-$D$ defect. [Primitive integrability](../work/primitive-integrability.md) and [proper-product shadows](../work/product-proper-shadow.md) retain the actual coefficient dependence. Neither the structured-family result nor the envelope theorem establishes the required unrestricted endpoint bound or column injection.

The [primitive-envelope extension](../work/persistent-primitive-kernel.md) retains a nonzero common radical and its exact colon-ideal defect. The [primitive linear-section identities](../work/primitive-linear-section.md) prescribe the mixed Jacobian values of the secondary response; these are generally nonzero and cannot be discarded by quotienting coefficient directions. Actual primitive injection remains open.

## Full normal family and representation range

The [normalized slice](../work/universal-normal-slice.md) cancels a decomposable volume pivot by an exact quadratic transfer. The remaining differential includes all source U degrees, all linear normal terms, and their quadratic return. Its pure-W central cohomology is nonzero; it cannot be discarded by a blanket exactness assumption.

The [odd-normal base](../work/odd-normal-base.md) gives the complete actual base residual and the target quotients for additional columns. It also proves a uniform restriction: if only normal degrees $2,\ldots,J$ are retained, then $q>2J+3$ forces nonzero first-wall cohomology. A successful all-$q$ witness must therefore reach growing normal degree. Completing every mixed term with the same vector factor still leaves a nonzero mapping-cone cokernel.

The [polynomial-kernel analysis](../work/normal-polynomial-kernel.md) preserves arbitrary dependence on the normal coefficients. It rules out proposed matrix amplifications using only vector-wedge entries under a fixed two-form, and also certain decomposable three-form entries. These are obstructions to restricted families, not generic counterexamples. The [Pfaffian family](../work/pfaffian-normal-family.md) retains all higher even normal degrees and has a scalar coefficient-ring homology theorem; specialization to actual exterior two-forms is nonflat and remains unresolved.

The actual [second](../work/pfaffian-second-transfer.md) and [third](../work/pfaffian-third-transfer.md) transfers now retain every primitive correction and incoming cokernel. The [Gaussian residual formula](../work/pfaffian-third-residual.md) gives a polynomially equivalent full differential with the actual compound matrices $\Lambda^k\Omega$ on its antidiagonal. At the first-wall degree, each antidiagonal kernel is precisely

$$
\operatorname{Tor}_1^R\!\left(\operatorname{coker}(\Lambda^k\Omega),H_\eta\right)_{q+1+k};
$$

the ordinary scalar Pfaffian kernel contributes nothing there. The new matrix theorem proves this Tor kernel vanishes for $k=1$ and odd $q\ge7$. Higher compounds and the remaining corrected differential are unresolved. The [Darboux-family obstruction](../work/pfaffian-boolean-obstruction.md) proves that simultaneous Darboux entries fail first-wall exactness for every odd $q\ge13$, even with all higher Pfaffians and arbitrary $\eta$. The [two-direction obstruction](../work/pfaffian-pencil-obstruction.md) independently excludes every matrix whose entries span at most two two-forms, for every odd $q\ge7$ and arbitrary $\eta$. The three-direction witness proves the first matrix theorem only; it has not been promoted to full first-wall exactness.

The [matched-spin resonance theorem](../work/pfaffian-spin-resonance.md) now proves that the isotropic spin/body identification fails full first-wall exactness for **every** $\eta$ along an explicit infinite Pell sequence, beginning in the stated range $q\ge169$. The proof retains all Pfaffian normals and excludes every incoming boundary. It concerns this fixed identification, not generic coefficients or every three-direction family. The [anisotropic repair](../work/spin-compound-anisotropy.md) makes that entire resonant channel invertible for every $q\ge7$ on a generic axial parameter open. The [second-compound cokernel](../work/spin-compound-cokernel.md) and [higher-factor complex](../work/spin-compound-factor.md) retain the other channels; their complete repair is still open.

For odd $q\ge9$, the [second-compound primitive theorem](../work/pfaffian-second-primitive.md) proves, uniformly for matrices with entries in the fixed quaternionic body span, that

$$
(\Lambda^2\Omega)\alpha=\eta\gamma,
\qquad\gamma\in\Lambda^2U^*\otimes\Lambda^3W
\quad\Longrightarrow\quad\gamma=0
$$

for generic full $\eta$. Thus its remaining cohomological kernel is exactly the raw compound kernel intersected with the $\eta$ cycles. The [kernel-incidence theorem](../work/pfaffian-eta-kernel-incidence.md) would remove that raw kernel if its complete dimension were at most $\binom{q+4}{4}$. The [relative-module calculation](../work/spin-compound-relative-module.md) proves that noncanonical raw classes persist under every nonconformal relative identification; their existence alone does not imply surviving cohomology. The required complete upper bound remains unproved.

The [canonical-image theorem](../work/pfaffian-canonical-second-eta.md) now removes the entire next canonical Pfaffian image for every odd $q\ge9$, for generic relative identifications and generic independent entries. Its independent-entry form is universally injective with arbitrary polynomial coefficient dependence. Combined with the [exact product reduction](../work/spin-compound-product-kernel.md), the remaining second-compound obstruction is the actual first-image/antisymmetry intersection with the next **noncanonical** first-matrix Tor kernel. The canonical part no longer requires the former coarse dimension estimate. The [actual-net canonical-source theorem](../work/spin-net-canonical-source.md) further identifies the entire raw canonical-next source with $P\wedge U$, of dimension $q$, for generic ternary nets and odd $q\ge7$. Eta incidence removes its eta-closed vectors, and the retained $q=5$ source also satisfies the incidence threshold. This raw canonical-next exclusion therefore holds for every odd $q\ge5$ on the stated opens; arbitrary incoming eta-boundary primitives and the even noncanonical source remain separate.

The [all-factor inverse-system theorem](../work/spin-compound-factor-inverse.md) supplies an exact model for every scalar factor $M_i$: it is the image of the full cofactor-inverse matrix $\mathscr R_i$ acting on the ternary apolar algebra $A_h$. All primitive and trace components are retained. These images do not automatically commute with tensor or derived tensor; the [next-Tor comparison](../work/spin-compound-next-tor.md) retains the actual connecting maps and residual pairing. The identity alone gives no full body rank or second-compound injection. The [general-net theorem](../work/pfaffian-net-inverse-system.md) extends these identities to every ternary linear alternating net with height-three Pfaffian ideal; the [conormal bridge](../work/spin-image-conormal-bridge.md) retains the image cokernel and both derived corrections. The [complete spectator theorem](../work/spin-compound-spectator-trace.md) now removes both the pure-factor and inhomogeneous spectator contribution on a common generic relative open, for every $h\ge2$. The [truncation-conductor theorem](../work/conormal-truncation-conductor.md) proves injectivity of the actual scalar-matrix map and retains all connecting corrections. The even sector remains: eligible classes have a unique scalar remainder, and the [actual lift pairing](../work/spin-compound-lift-pairing.md) is exactly its pairing with the scalar source. Vanishing trace can still leave a nonzero nilpotent class.

For the broader ternary-net family, the [primitive-jet theorem](../work/spin-net-primitive-jet.md) removes the previously persistent primitive two-form first-Tor channel for $h\ge3$, using a uniform null-conic witness and intersecting the actual parameter opens. This gives no automatic higher-factor vanishing; their Pfaffian matrices and inverse forms remain correlated. The [odd-cycle inverse form](../work/spin-cycle-inverse.md) and [cycle-lift theorem](../work/spin-cycle-lift.md) supply a concrete actual net, its exact scalar pairing, and the full nonedge elimination. The remaining edge Schur map retains the body image and cokernel conditions, and its rank is still unproved.

The [even-conductor factorization](../work/even-conductor-jet-factorization.md) gives the complete zero-remainder normal form and incoming quotient. Although the [ideal-power theorem](../work/even-conductor-saturation.md) proves $\operatorname{Sym}^2 I\simeq I^2$ and $I^k=\mathfrak m^{kh}$ for $k\ge2$, the necessary higher body Tor correction remains nonzero. Ordinary saturation cannot remove that correction.

The [actual cohomological intersection](../work/pfaffian-cohomological-intersection.md) gives an exact-ended congruence complex and identifies the full second-compound kernel with the kernel of its ordinary row projection. This includes arbitrary polynomial coefficient dependence. The remaining row projection is not proved injective; its trace correction, dual lifting condition, and cubic eta repair cannot be removed by first-kernel generation or by differentiating the coefficient family.

For the fully independent entry family, the [critical coefficient exclusion](../work/pfaffian-critical-coefficient-exclusion.md) separately rules out every universal second-compound kernel section of two-form coefficient degree $m\le(q-1)/2$, for odd $q\ge7$, with arbitrary $\eta$ coefficient dependence. It retains the actual multiplication and incoming primitives. The [full-label lowering theorem](../work/pfaffian-full-label-lowering.md) now excludes every auxiliary highest type with $\lambda_q=1$ in every coefficient degree for odd $q\ge11$. Thus, in that range, a remaining section must have $\lambda_q\ge2$ and coefficient degree $m\ge q-1$. No generation theorem reducing every section to the excluded types is asserted.

The [all-degree auxiliary-type bound](../work/pfaffian-all-coefficient-type.md) and [coefficient-graph theorem](../work/pfaffian-all-coefficient-graph.md) impose further necessary restrictions, including exclusion of sections using at most two label functionals. The [higher-star system](../work/pfaffian-higher-star-system.md) keeps all mixed carrier and label components; rank-one star substitutions miss genuine mixed components. The [ideal-prolongation theorem](../work/pfaffian-ideal-prolongation.md) identifies every genuine exterior-linear map from a truncation ideal with multiplication by one eta-cohomology class under its explicit degree hypotheses. In the relevant target degree $q+1$, its eta repairs stay in degrees two and three. The missing step is to obtain that exterior-linear map from the complete higher-star equations. Type, support, saturation, and pure-power tests alone do not supply it.

For the actual universal cohomology, the [highest-vector division theorem](../work/matching-ray-threshold.md) gives exact stabilization along matching row-insertion rays. The [deficit theorem](../work/universal-deficit-threshold.md) now proves the stronger simultaneous first-wall restrictions

$$
\ell(\lambda)\le m-q-1,
\qquad
\tau_q(\lambda)=\sum_i(\lambda_i-q)_+\ge7q+2
\quad(q\ge5).
$$

Here $m$ is coefficient degree and $\lambda$ is the actual matching partition. The row bound holds for all odd $q\ge3$. It combines the inherited buffer division theorem with the exact one-site mapping cone and excludes entire total isotypic components, including every coefficient channel.

The [matching isolation theorem](../work/matching-specht-isolation.md) adds the exact width requirement $\lambda_1=3q+3$ for a first-wall candidate. Standard [divisor-saturated monomial homology constructions](../work/matching-nonvanishing.md) force width at least $4q+1$ and therefore cannot provide such a counterexample. No surviving constituent has been constructed; the full superposed representation and differential problem remains open.

The [upper-support theorem](../work/matching-upper-nullcone.md) removes upper torsion eventually on each fixed determinant ray. The [determinant-hook theorem](../work/matching-superposed-isolation.md) then detects every hypothetical first-wall defect on the single explicit ray

$$
\lambda_k=(N^{ck},N-1),\qquad m_k=1+dk,
\qquad c=q/\gcd(N,q),\quad d=N/\gcd(N,q).
$$

Nonzero generic first-wall homology is equivalent to nonzero homology on some member of this ray, and to nonzero homology on every sufficiently large member. All four chain channels occur eventually, but their leading Euler coefficient is negative. Counting therefore does not decide the actual middle differential.

The [exact invariant-field descent](../work/matching-hook-descent.md) retains that differential over a division algebra of index $\gcd(3,q)$; in particular, $3\mid q$ forces the generic defect dimension to be divisible by three. The [discriminant endpoint splitting](../work/matching-hook-differential.md) and [full hook operator](../work/matching-hook-operator.md) preserve the unresolved middle map and its socle connecting condition. They do not construct a nonzero constituent or decide its rank.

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

The [exact separated-pair pencil](../work/collision-dunkl-pair.md) retains all four equations, including the $Gu$ term that is the local Dunkl defect. Its [leading-kernel reduction](../work/collision-pair-leading.md) leaves a specified primitive preimage and quotient condition. The [global current annihilator](../work/collision-current-annihilator.md) applies to the entire associated current module, and the [finite-memory recurrence](../work/collision-subprincipal-control.md) retains arbitrary old-kernel controls and downward feedback. These results do not eliminate the full controlled kernel.

The [one-site chain theorem](../work/gaudin-one-site-chain.md) supplies an exact all-degree closure criterion. The [Vandermonde gauge](../work/gaudin-vandermonde-gauge.md) transports the same defect; [changing its scalar Dunkl parameter](../work/gaudin-gauge-kernel.md) does not preserve the required lattice. The [pole calculation](../work/gaudin-schur-coefficient.md) proves that the first normal is necessarily singular, and the [three-site Schur formula](../work/gaudin-three-site-schur.md) retains the nonzero inverse variation and every mixed correction. No determinant recurrence or proof that $c_p\ne0$ follows yet.

The [covariant shift theorem](../work/gaudin-covariant-shift.md) gives a new full-space organization. At $N=3p-1$, the homogeneous covariant degrees of $P_p$ are exactly those of $(T_N)_{p-1}$ shifted by $p$. Explicit subset and Specht changes of basis turn the actual multiplier into an upper block triangular matrix with constant diagonal blocks. Thus $c_p\ne0$ is equivalent to invertibility of the specific coinvariant map

$$
[\beta]\longmapsto[\pi_p\star(h\beta)]
\quad\text{over }\mathbb C[a_1,\ldots,a_N]/(e_1,\ldots,e_N)
$$

in every shifted degree. The actual projection is retained; an explicitly singular unprojected comparison shows that matching graded dimensions does not prove these blocks invertible. Their geometric or algebraic nondegeneracy remains open.

The [Grassmannian operator](../work/gaudin-grassmannian-operator.md) realizes the exact map with its vertical Euler correction and both primitive projections, and proves its degree-zero and degree-one blocks invertible for every $p\ge2$. The [current operator](../work/gaudin-current-operator.md) gives a second exact realization on the local Weyl module, retaining the full primitive correction polynomial. The remaining intermediate blocks are unresolved. The [geometric sign obstruction](../work/gaudin-geometric-lefschetz.md) and [orientation calculation](../work/gaudin-weyl-bundle.md) explain why the proposed fixed positivity shortcuts do not establish them.

The [full current straightening](../work/gaudin-current-straightening.md) retains the finite relations and every primitive correction. Its top-block calculation recovers the inherited endpoint detection; it is not an additional rank sector. The [hook coefficient formula](../work/gaudin-hook-coefficient.md) organizes a parameter deformation, while the [hook boundary theorem](../work/gaudin-hook-boundary.md) proves its proposed complete-function seed at $\tau=1$ singular for every $p\ge2$. This excludes that seed without deciding the actual $\tau=p+1$ multiplier.

The [signed alternant pairing](../work/gaudin-alternant-pairing.md) now proves full constant-block isomorphisms

$$
K_{\,2p(p-1)-d}\text{ is invertible}
\qquad(0\le d\le p-1).
$$

This transfers the inherited rectangle detection to an entire growing band of blocks; overlapping source counts are not added. The [finite screening projection](../work/gaudin-screening-projection.md) and [corrected affine interface](../work/gaudin-affine-transversality.md) retain the remaining operator. The next block, $d=p$, still requires the explicit admissibility scalar $\gamma_{p-1}=(T_{p-1}^{-1}e_p)[1]$ to be nonzero. Beyond that boundary, the bounded rectangle no longer spans the full test space.

The [exact Jack cofactor](../work/gaudin-gamma-pairing.md), [functional identities](../work/gaudin-gamma-functional.md), and [boundary duality](../work/gaudin-boundary-duality.md) retain the actual endpoint scalar. It remains a signed sum or a Hermitian cross pairing, rather than a proved nonzero norm. The [full remainder recurrence](../work/gaudin-remainder-closure.md) keeps both unresolved finite closure terms. No nonvanishing conclusion is inferred from the individual positive weights or the operator's inertia. The [Markov normalization](../work/gaudin-gamma-markov.md) expresses the desired scalar through an amplitude at infinity, outside the positivity statement for absorption probabilities. The [Pieri elimination](../work/gaudin-pieri-path-comparison.md) retains mixed-channel cancellation, and the [remainder defect](../work/gaudin-remainder-defect.md) shows why ordinary multiplication closure is unavailable. The tested analytic inverse and screening identifications also leave the actual finite boundary scalar unevaluated. The [mixed-channel theorem](../work/gaudin-mixed-channel-elimination.md) proves accretivity for every fractional channel subset and positivity of the fully corrected first mixed source for $p\ge7$; the remaining inverse row observations are still uncontrolled. The [residual observation](../work/gaudin-residual-observation.md) gives an exact length-block recurrence with its terminal boundary correction. The [long-cycle identity](../work/gaudin-long-cycle-observation.md) preserves a signed harmonic vector, while the [complete remainder bound](../work/gaudin-channel-remainder-bound.md) shows that the tested norm majorant exceeds the nonzero baseline. These statements do not supply a sign or noncancellation result for the endpoint scalar.

## Actual rectangle and response intersection

The [bounded descent theorem](../work/descent-intersection.md) identifies full symmetric descent with one first collision jet in the actual box. The [complete remainder](../work/remainder-koszul.md) has an exact lower-parameter Wronskian form, with the extra generator and coefficient dependence retained. The [corrected row homotopy](../work/corrected-dunkl-homotopy.md), [paired normal operator](../work/paired-normal-operator.md), and [square-equation comparison](../work/square-equation-intersection.md) give full-source formulations, not an intersection-vanishing theorem.

The [binary-power interface](../work/binary-form-theorem-bridge.md) preserves the precise external maximal-rank theorem and its actual applicability boundary. The canonical lift leaves its injective width; [direct kernel identification](../work/rectangle-power-kernel-obstruction.md) fails uniformly. [Fixed-cluster tests](../work/rectangle-cluster-boundary.md) can miss sources with nonzero actual image.

The [Cauchy complete-intersection theorem](../work/rectangle-koszul-descent.md) proves an actual squarefree pairing and critical-degree vanishing. The [comparison calculation](../work/rectangle-ci-comparison.md) shows that its direct quotient kills the entire critical source. For $n\ge6$, ordinary cone exactness under every degree-$n$ multiplier is automatic for every cycle. Recovery therefore still requires off-cone corrections and placement of their primitive coefficients in the actual restricted square-power image; ordinary exactness supplies neither.

The [derived conductor map](../work/rectangle-derived-conductor.md) now retains those restrictions through the actual normalization-defect Tor sequence, including every primitive ambiguity. The [normalization image theorem](../work/rectangle-image-conductor.md) identifies its top defect by an exact first-jet condition, and the [complete jet complex](../work/normalization-jet-complex.md) realizes every relevant defect degree and its actual multiplication. Faithfulness on the full descended all-multiplier source remains unproved.

The [special-source interface](../work/descended-conductor-faithfulness.md) places the actual descended source in the quadratic symmetric-algebra saturation problem while retaining one correlated primitive for all multipliers. The [residue pairing](../work/descended-residue-pairing.md) excludes coherent resultants from its common radical, but not every source. The [full ordinary current presentation](../work/koszul-current-presentation.md) and earlier complete-intersection comparisons retain all relations; their stronger model-faithfulness questions are not needed for the following new vanishing theorem.

The [Bessel termination theorem](../work/koszul-bessel-termination.md) now proves the required ordinary critical-torsion statement. For the ordinary Koszul complex $K_n$ on $b_r=\sum_{i+j=r}a_i a_j$, $0\le r\le n$, with $n\ge2$,

$$
\boxed{
(0:_{H_1(K_n)}a_n^\infty)_D=0
\quad(D\ge n-2),
\qquad
H^0_{(a_0,\ldots,a_n)}(H_1(K_n))_{n+2}=0.
}
$$

The proof constructs an actual degree-minus-one chain operator, computes its Euler-homotopy commutator, and gives a finite correction for every possible torsion numerator. It does not assume any unresolved current-model identification. An all-multiplier candidate is therefore an ordinary boundary with one fixed primitive. The remaining task is to place its correlated multiplier primitives in the actual normalization image, retaining the higher Koszul and Tor corrections. Full restricted-conductor faithfulness and the link back to the full row problem remain open. The [square-image calculation](../work/koszul-bessel-square-image.md) proves that the corrected chain operator lands in the odd coefficient module $R_1A_{j-1}$; the tested fixed compensations do not preserve the required even primitive space. The older proposed current-model identification is [false](../work/koszul-conormal-current.md), and is not used in the torsion proof.

The [source-square detector](../work/source-square-incidence-defect.md) is faithful on the entire original source: if $E_{QH}=0$ for every same-degree multiplier $H$, then $Q=0$. What remains is to derive these source-defect equations from the all-multiplier $\Theta$ condition. The [fixed-primitive residue](../work/descended-transgression-residue.md) retains every shifted-row and product-rule term and proves one Borel stability, but not full $\mathrm{SL}_2$ stability. This all-multiplier implication and the separate full-row-to-all-normal implication remain distinct. The [highest-source pairing](../work/highest-vector-pairing.md) gives the exact source constraints, injective collision-boundary restriction, and reduction of the multiplier family to opposite-weight vectors. The [origin-defect theorem](../work/source-origin-defect.md) reduces the faithful detector to the origin for those sources, while preserving its two tail coordinates. The [adjacent restriction theorem](../work/adjacent-square-restriction.md) sharpens source detection to one fixed tail multiplier $H_*=g_{n+1}g_0^{n-1}$ for every nonzero genuine highest source. The [normalization diagram](../work/adjacent-normalization-defect.md) realizes its defect through actual multiplication by $g_0^2$. A permitted lower primitive tail is still not identified with the source-product tail, so the adjacent square-map comparison remains unproved.

The [first-weight square-image theorem](../work/square-image-first-weight.md) gives an explicit inverse through weight $n-1$ and a one-dimensional defect at weight $n$. For the normalized first Gaudin candidate, [the placement calculation](../work/gamma-first-placement.md) proves that assuming $\gamma_n=0$, $n\ge4$, forces a nonzero actual normal lift already at multiplier $a_0^n$. Every ordinary second-cycle correction leaves its scalar unchanged. Thus this hypothetical row candidate fails all-multiplier vanishing; the missing row-to-normal implication cannot be replaced by ordinary boundary existence.

The [full-kernel descent](../work/full-kernel-rectangle-descent.md) gives exact interpolation-width tests and a converse polynomial lift of every rectangle kernel. The [width response](../work/full-kernel-width-response.md) expresses full-row-to-width as specified actual image equations; those preimages remain unconstructed. The [normal-jet comparison](../work/full-kernel-normal-jet.md) retains the moving-source and gauge corrections. Originating from a polynomial full kernel therefore adds no automatic all-normal condition after rectangle descent. The [pole-source theorem](../work/full-kernel-pole-source.md) identifies all width tests with the single rational-current condition $(\sum_i f_i/(t-a_i))^2k=0$. The [actual commutator](../work/full-kernel-pole-commutator.md) is polynomial, whereas the required source rows have genuine poles. Their meromorphic preimages must satisfy the retained collision residue equations; no such general construction is proved.

For the separate first-wall response problem, the previously open actual-base intersection is now proved to vanish:

$$
\operatorname{im}\Psi\cap
\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,C_\gamma Z)=0.
$$

This is the full coefficient-linear universal-response statement, with arbitrary non-equivariant maps, slot mixing, operator order, and dependence on the actual base. It strengthens the earlier [pre-division theorem](../work/global-obstruction-closure.md).

Two complete derivations are saved. The [Grassmannian normal-gap proof](../work/grassmannian-normal-gap.md) proves the full projected rank gap for every nondecomposable remaining source, including the smallest allowed even degree, and closes actual two-carrier injection. It uses constant projected rank on the full decomposable Grassmannian and retains every normal class and actual quotient. The [principal-order proof](../work/principal-order-descent.md) instead removes every remaining operator order, two orders at a time, through small response carriers and an exact Lefschetz exclusion. These are separate derivations, not an independent review.

The [third-threshold theorem](../work/global-section-third-threshold.md) now gives the following uniform bound. With response degree $p=2s\ge4$ and $h=\dim K_1$, generic actual coefficients satisfy

$$
\boxed{
\dim H^0(\mathbb P(U),\mathcal K(1))
\le\max\{0,h-2s-3\}.
}
$$

Thus global sections vanish whenever $h\le2s+3$, and the first remaining size is $h=2s+4$. This does not supply an upper bound on the actual number of generators $h$.

The proof retains distinct arguments for the full source and its fixed subspaces. The [rank-one connection theorem](../work/global-section-rank-one-connection-closure.md), using the [codimension-one annihilator reduction](../work/global-section-codimension-one-annihilator.md), strengthens first rank $R=1$ on the full $K_1$. The [fixed-space Cartan theorem](../work/cartan-fixed-subspace-incidence.md) handles $2\le R<p$, while the coefficient-plane theorem excludes $R=0$ on the full source. First compatibility handles $R\ge p+3$.

Saturation of the previous bound can therefore leave only $R=p,p+1,p+2$. A fixed $(p+3)$-dimensional source slice has the same first rank and one-dimensional global intersection. The [three-kernel theorem](../work/global-section-rank-p-three-kernel.md), [two-kernel volume theorem](../work/global-section-two-kernel-volume.md), and [third-shadow Cartan theorem](../work/global-section-third-shadow-cartan.md) respectively exclude those three cases. They retain first versus global fibers, every affine constant, and all invisible-source cancellations. No derivative closure or binary-basis covariance of the chosen slice is assumed.

The geometric inputs include [joint-support closure](../work/global-section-joint-support-closure.md), the [small-codimension output lemma](../work/global-section-small-codimension-output.md), and the [uniform contraction theorem](../work/joint-contraction-conciseness.md). Generic double contraction has only its expected line whenever joint support is below $2p$, without requiring decomposability. The separate [dense first-line theorem](../work/global-section-dense-rank-one-interval.md) excludes the whole stated interval through source size $2p-1$, and its explicitly rank-one endpoint, under its density hypothesis. That additional hypothesis is not inserted into the displayed unrestricted bound.

The [principal-cycle bridge](../work/global-product-principal-lift-bridge.md) separately identifies the missing source cycle equation that prevents a direct application of the product-support theorem. The boundary exclusion above uses the actual carrier and derivation argument instead. The [two-level closure](../work/global-section-two-level-closure.md) retains a possible geometric description of the same boundary, but an Euler-bundle classification is not required for its exclusion.

The [coefficient-plane theorem](../work/global-section-pencil-bundle.md) supplies a further arbitrary-rank exclusion. The actual bad-pair codimension estimate permits a plane on which every line has injective common-column map. Endpoint descent then proves

$$
K_1\ne0\ \Longrightarrow\ \text{some }D_\theta:Q_1\to Q_2\text{ is nonzero},
\qquad \dim K_2\ge2\dim K_1+1.
$$

This excludes entirely zero coefficient action. The [connection criterion](../work/global-section-connection-criterion.md) now closes the codimension-one situation through the rank-one theorem above; arbitrary higher-codimension mixed preservation remains unproved. Separately, the [complete polynomial reconstruction](../work/global-section-second-obstruction.md) shows that generic survival requires one common polynomial line value of degree at most $2(\dim K_1-1)$, satisfying both the first symbol and the second Cartan boundary. Its moving dependence cannot be replaced by a fixed source vector. The new central matrix theorem acts on a different actual cohomology module and has not been identified with this remaining pencil map.

The [multirow response theorem](../work/global-section-response-dimension.md) gives a further uniform mechanism: for $r\le2p$, an actual conformal symplectic derivation family whose paired response factors through $r$ linear coefficient rows has dimension at most $r$. The [shadow bound](../work/global-section-response-shadow-gap.md) gives $\operatorname{rank}E_k\ge tp-\binom t2$ for each $1\le t\le\min\{\operatorname{rank}\Gamma_k,p+1\}$. Under the stated coupled-Grassmann-block hypothesis, the [higher-response application](../work/global-section-higher-response-application.md) derives the needed multirow Cartan factorization and excludes the whole actual stratum. General higher-response families have not been classified, so these results do not raise the unrestricted global threshold by themselves. The [shadow equality theorem](../work/shadow-space-equality.md) classifies the minimal shadow exactly as beta type, and the [pencil classification](../work/shadow-pencil-equality.md) gives the next secant or tangent case. Under dense first compatibility, the [rank-two response theorem](../work/global-section-rank-two-space.md) forces a common two-dimensional output. The saved [Cartan exclusion](../work/global-section-rank-two-cartan.md) and [full-row beta exclusion](../work/global-section-rank-two-beta.md) close their stated first-corank-one strata; the [bilinear carrier classification](../work/bilinear-grassmann-line-model.md) now supplies four complete geometric models. For its moving-beta model, [actual first compatibility](../work/global-section-moving-beta-compatibility.md) excludes the higher-rank shared map, and the [Cartan fiber argument](../work/global-section-moving-beta-cartan.md) excludes the remaining four-parameter core when the first kernel is a line. Higher first corank retains a fixed invisible correction. These stratum results do not change the unrestricted bound above.

## Obstruction and continuation

The [generic parity analysis](../work/generic-obstruction.md) shows that grading, nilpotence, duality, and scalar stabilizers permit an abstract RC complex for every admissible pair. The [actual hyperplane theorem](../work/exterior-bgg-support.md) gives exact exterior-module and support identities. The [endpoint BGG theorem](../work/exterior-bgg-endpoint.md) shows that the full stable morphism faithfully retains the action while every twisted physical pushforward erases positive even multiplication. Such tables cannot prove the required injection.

The [coefficient BGG interface](../work/coefficient-bgg-veronese-interface.md) isolates another exact first-wall target. For odd $q\ge5$ and $N=3q+3$, vanishing of the remaining group is equivalent to $\operatorname{reg}_R M_2=1$, while the current general bound allows two. Here $R=\Lambda(\Lambda^qV)$ is the presentation algebra. The verified [Veronese linear resolutions](../work/coefficient-veronese-literature.md) concern $F=\bigoplus_j\Lambda^{jq}V$ and do not determine the required change-of-rings cancellation over $R$. The [actual differential calculation](../work/coefficient-change-of-rings-differential.md) gives $d_2$ and the genuine $d_3$, including its necessary primitive correction. Every fixed page retains positive assembled rank, which does not imply survival in the degreewise limit. The [quadratic-dual interface](../work/coefficient-quadratic-dual-cancellation.md) identifies the target as a specific projective-dimension drop; its commutator Lie algebra has new generators in every internal degree, so a quadratic or free-commutator replacement is unavailable.

The [physical edge theorem](../work/coefficient-physical-edge-map.md) identifies the all-order intersection $G_\infty$ exactly with the universal group $\mathscr H^{q+1}$ through actual two-form multiplication. The [lift filtration](../work/coefficient-intersection-lift-filtration.md) proves $\operatorname{indeg}(G_r/G_\infty)\ge r-1$, while the [nonstabilization theorem](../work/coefficient-filtration-nonstabilization.md) proves that no finite assembled page equals the limit, whether RC holds or fails. Genuine bottom cycles have zero higher lift corrections. The [Lie-filtration calculation](../work/coefficient-intersection-lie-filtration.md) excludes converting high internal commutator degree into increasing augmentation-ideal powers; the required absolute separation remains open.

The [primary-literature comparison](../work/odd-principal-literature.md) gives the exact dictionary between RC and the generic odd-principal-ideal Hilbert series. Published lexicographic lower bounds and fixed-degree asymptotics do not establish the required moving degree cutoff. The commonly stated exact Hilbert-series question also fixes an odd-dimensional endpoint multiplicity that RC leaves free, so it is a stronger assertion.

The decisive obligations remain the larger compatible pencil kernel, actual endpoint or higher-compound injection, full auxiliary determinant/rectangle closure, active quadratic Koszul vanishing, or a genuine generic cohomology counterexample. The universal coefficient-linear response obstruction, the fixed invisible Cartan branch, and the first-compound matrix for odd $q\ge7$ have been closed in their stated settings. No claim from a special coefficient family, moving-kernel truncation, common-kernel test, or unsaved observation is promoted to RC.

The [current continuation record](../work/continuation-15.md) records the organization and full remaining targets; the preceding [bounded snapshot](../work/continuation-14.md) was synchronized in 604d4f3. Owner resumed the goal after the completed [quota handoff](../work/quota-handoff.md). Lacia reread the entry in full and checked the current worktree and authoritative agent status before new delegation. The 32-concurrent-agent limit and three-level hierarchy remain in force. No finite $(q,N)$ enumeration or numerical exterior rank certificate is used; unchanged completed checks are not rerun. The goal is active and remains to decide the exact universal RC proposition.
