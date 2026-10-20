# Research result

Updated 2026-10-20. The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) is **neither proved nor refuted**. The universal quantifiers over odd $q\ge3$, all $N\ge q$, and the full complex coefficient spaces remain the objective.

This unit has read [ENTRY.md](../ENTRY.md) in full and integrated the specified prior research. Its main new results are higher-degree coefficient-action bounds and partial upper bounds for an actual coupled-cubic wall construction. Odd star degree $r\le q/3$ is now available, including a degree-11 nonic action bound of $455$. Four disjoint cubic generators on $7+9+9+10$ variables give a candidate whose residual wall nullity must be at most $112$; actual coefficient incidence removes all extra cycles on its third ideal layer and on specified parts of its second layer. A separate explicit symmetry-breaking coefficient gives a nondegenerate $360$-dimensional endpoint pairing. None of these partial results supplies the full wall upper bound. Complete derivations and executable records are linked below. The new results have been read for integration but have not received a separate independent mathematical review; they remain awaiting review.

## Inherited boundary

The [pinned upstream synthesis](../work/upstream-synthesis.md) records the provenance and evidence status. Its result 74 establishes generic $H_C^j=0$ for $j\le q$ and $N>3q$, giving full RC through $N=3q+2$ for every odd $q$. The proof uses an actual balanced exterior tensor, its square-zero incidence, and an upper local-algebra projection. It received one focused independent check upstream, not an independent review of the whole dependency chain.

The stronger finite coverage from the older local unit is retained.

| Interaction order | Established full RC dimension | First uncovered dimension |
| --- | --- | --- |
| $q=3$ | Every $N\ge3$ | None |
| $q=5$ | $5\le N\le41$, and $43,45,47,49,51,53,55$ | $42$ |
| $q=7$ | $7\le N\le39$, and $41$ | $40$ |
| $q=9$ | $9\le N\le31$, and $33,35,37,39,41,43$ | $32$ |
| Odd $q\ge11$ | $q\le N\le3q+2$ | $3q+3$ |

The new work below does not change this table. The first uniform missing statement is generic $H_C^{q+1}=0$ at $N=3q+3$.

## Higher coefficient-action rank

Let $r\ge3$ be odd, $q\ge r(r+1)-1$ be odd, and $n\ge3q+2$. On a nonempty open in the full coefficient space $\Lambda^q\mathbb C^n$, chosen before $\alpha$, every $\alpha\in\Lambda^{q+1}\mathbb C^n\setminus\beta\mathbb C^n$ satisfies

\[
\operatorname{codim}\{\gamma\in\Lambda^{q-1}\mathbb C^n:
  \alpha\gamma\in\beta\Lambda^q\mathbb C^n\}
\ge\binom{n-2q+r}{r}.
\tag{1}
\]

In particular this bounds the coefficient-action rank of every nonzero class in $H_\beta^{q+1}$. The form $\alpha$ need not itself be a cycle for (1).

The [complete proof](../work/higher-star-route.md) retains actual division modulo the incoming line $\mathbb C\beta$. On an odd-degree coefficient star, the resulting compatibility is $\eta F(\theta)=-\theta F(\eta)$, including the diagonal equation $\eta F(\eta)=0$. A monomial degeneration and a matching argument supply one coefficient $\omega$ whose actual degree-$(r+1)$ cohomology vanishes. This controls $F(\omega)$ modulo the incoming space $\omega U$. A second multiplication incidence removes the remaining ambiguity. Divisorial extension then produces one global vector correction, contradicting the elementary rank of a nonzero quotient form.

The same proof gives, for $n\ge3q+1$ and $r\le\ell\le q-2$,

\[
\operatorname{codim}\{\gamma\in\Lambda^\ell\mathbb C^n:
  \gamma\alpha\in\beta\Lambda^{\ell+1}\mathbb C^n\}
\ge\binom{n-q-\ell+r-1}{r}.
\tag{2}
\]

The lower-coefficient argument uses actual injectivity below degree $q$, including every line quotient. It does not replace shared physical coefficients by arbitrary matrix entries.

## Improved wall range

At the primary wall $n=3q+2$ and the secondary wall $(n,\ell)=(3q+1,q-2)$, the same bound

\[
S_r(q)=\binom{q+r+2}{r}
\tag{3}
\]

now holds under the weaker condition

\[
q\ge3r,
\qquad q,r\ \text{odd},\quad r\ge3.
\tag{4}
\]

The [two-block proof](../work/star-construction-route.md) improves on the earlier [averaged matching argument](../work/averaged-matching-star-range.md). Degenerate an arbitrary large coefficient subspace to a monomial space and randomly partition its variables into two equal blocks. An elementary multiplication incidence supplies coefficients injecting through degrees $(r-1)/2$ and $(r+1)/2$ in the two restricted spaces. Their sum has actual cohomology vanishing through degree $r+1$. A weighted expectation bound guarantees a suitable partition, and openness lifts the coefficient back to the original subspace. At the endpoint $q=3r$, the established full RC range supplies the needed fixed-quotient injection; the next missing wall is not assumed.

| $q$ | Applicable $r$ | New primary and secondary bound | Sufficient raw wall corank |
| ---: | ---: | ---: | ---: |
| 9 | 3 | 364 | 393 |
| 11 | 3 | 560 | 595 |
| 15 | 5 | 26,334 | 26,381 |
| 21 | 7 | 2,035,800 | 2,035,865 |
| 27 | 9 | 163,011,640 | 163,011,723 |
| 33 | 11 | 13,340,783,196 | 13,340,783,297 |

At $q=11$, the previous primary and secondary bound was $105$, and its raw corank target was $140$. The new bounds enlarge these targets to $560$ and $595$.

Specifically, one actual coefficient on $3q+2$ variables with degree-$(q+1)$ multiplication corank at most $(3q+2)+S_r(q)$ would imply generic vanishing at $3q+3$. Its rank open intersects the full coefficient open of the action theorem, where the incoming space has dimension exactly $3q+2$. Alternatively, an actual common primary kernel of dimension at most $S_r(q)$ on the even seed can be removed by a secondary coefficient.

Neither required witness has been constructed. The two-block coefficient is an auxiliary degree-$r$ reconstruction tool, not the degree-$q$ wall witness. A lower bound on the action of every individual class does not supply the missing upper bound on the number of classes.

The [scaled extension](../work/scaled-star-propagation.md) carries the same linear range $q\ge3r$ to every $n\ge3q+2$. With

\[
\delta=\frac{\binom{q+r+2}{r}}{\binom{2q+r+3}{r}},
\]

the primary action rank is at least $\left\lceil\delta\binom{n-q+1+r}{r}\right\rceil$, and the degree-$\ell$ counterpart is at least $\left\lceil\delta\binom{n-\ell+r}{r}\right\rceil$. A random coordinate restriction supplies the auxiliary coefficient with its full lower cohomology gap, so spectators preserve the needed exactness. The note gives an explicit cumulative binomial formula propagating any future wall upper bound to larger dimensions.

This propagation has not added a vanishing range. In fact the inherited degree-$q$ theorem already implies generic $H_C^{q+1}=0$ for every $N\ge4q+1$: combine its coefficient on $3q+1$ variables with a disjoint $q$-variable volume. The two complexes have bottom homology degrees at least $q+1$ and $1$, so their sum has bottom degree at least $q+2$. This low-degree statement does not establish full RC in larger dimensions.

## Higher exterior correction

The [finite Koszul ladder](../work/higher-layer-route.md) treats corrections in $\Lambda^tW$, including $t\ge r$, where an auxiliary odd coefficient has a nonzero incoming space. It constructs a tuple of actual odd forms in every sufficiently large coefficient subspace. Exactness of successive quotient complexes reconstructs the correction while retaining their full generated ideal; a final multiplication incidence removes the residual term.

One uniform consequence is the following conditional statement. Let $q\ge9$ be odd, $1\le t\le q-7$, $p=q+t$, and $n\ge2p+q$. **Assume** that a generic $q$-form on $n-1$ variables has $H^j=0$ for every $j<p$. Then, on a full coefficient open chosen before $\alpha$, every $\alpha\notin\beta\Lambda^tW$ satisfies

\[
\operatorname{codim}\{\gamma\in\Lambda^{q-1}W:
   \alpha\gamma\in\beta\Lambda^{p-1}W\}
\ge\binom{n-2q-t+4}{3}.
\tag{5}
\]

For $q=11$ and $p=13,14,15$, its respective wall bounds are $680,816,969$. The lower-gap premise is not established at all these parameters, and (5) supplies neither that premise nor a physical wall witness. The auxiliary ladder handles arbitrarily many of its own incoming layers; the stated physical application remains below the second incoming layer of $\beta$.

For $q=9$, $p=11$, and $n=31$, the inherited RC theorem on 30 variables supplies the premise. Thus the action bound **455** is unconditional. The actual incoming space $\beta\Lambda^2W$ has dimension $\binom{31}{2}=465$. Any one actual nonic coefficient on 31 variables with degree-11 raw kernel dimension at most **920** would therefore prove full RC at the first missing nonic dimension, $N=32$, by the one-variable cone and coefficient incidence. No such witness is supplied.

## Coupled-cubic candidate

The [coupled-cubic construction](../work/coupled-cubic-ideal-route.md) addresses an actual upper-bound problem at $(q,n)=(11,35)$. Split the variable space into blocks of dimensions $7,9,9,10$, fix cubic forms $a_i$ with the certified local ranks, and set

\[
E=\Lambda V,\qquad J=(a_1,a_2,a_3,a_4),\qquad
C=\sum_{i=1}^4a_i b_i,\quad b_i\in E^8.
\]

The common annihilator $R=\operatorname{Ann}(J)^{12}$ has dimension **448**. An exact partition census shows that this is the unique compatible partition among four disjoint cubic generators: every other partition forces at least $784$ common kernel vectors. On a nonempty coefficient open, the incoming space $CV$ has dimension $35$ and intersects $R$ trivially. Hence the fixed radical $R+CV$ has dimension $483$, leaving a sufficient residual nullity target of **112** under the raw target $595$.

There are now two positive partial upper bounds for this family.

* The third ideal layer $T=(J^3)^{12}$ has dimension $26,066$, with $\dim(T\cap R)=34$. For every class outside $R$, some nonzero fifteen-form $a_i\alpha$ gives actual multiplier rank at least $\binom{20}{8}=125,970$. Incidence over the $26,032$-dimensional quotient proves $\ker(C|_T)=T\cap R$ for generic actual $C\in J^{11}$.
* The [second-layer continuation](../work/coupled-cubic-singleton-stratum.md) treats $L_i=(J^2)^{12}\cap\bigcap_{j\ne i}\ker a_j$. On a further nonempty local cubic open, every nonzero $a_i\alpha$ arising here is nondecomposable, improving its multiplier-rank bound to $189,618$. Since $\dim(L_i/(R\cap L_i))\le177,193$, the same incidence proves $\ker(C|_{L_i})=R\cap(J^2)^{12}$, of dimension **205**, simultaneously for all four $i$.

These coefficient opens intersect each other and the incoming-separation open. The stored rational local cubic sample certifies the ranks used in the third-layer result. The additional geometric open for the second-layer statement is proved nonempty analytically; that specific sample has not been checked against it.

The full second layer has dimension $9,010,001$, while $E^{12}$ has dimension $834,451,800$. The four $L_i$ do not exhaust the second layer, and injection on each does not establish injection on their sum. Cycles with several nonzero cubic actions, the remaining source layers, and the residual nullity-$112$ target remain unresolved. The [local rational certificate](../work/coupled-cubic-local-certificate.json), [partition and third-layer census](../work/coupled-cubic-ideal-census.json), and [second-layer census](../work/coupled-cubic-singleton-census.json) preserve the exact small computations; no full wall matrix was allocated.

## Graph obstruction

The graph calculations concern critical eleven-forms on 33 variables and their wall extensions $B=\beta+xy\theta$ on 35 variables. Complete character counts give the following initial restrictions, without constructing or sampling multiplication matrices.

| Full root-torus invariant coefficient family | Positive character deficit | Forced $d=\dim H_\beta^{11}$ | Forced raw corank of $\beta+xy\theta$ |
| --- | ---: | ---: | ---: |
| $K_2\mathbin{\mathrm{join}}C_5\cong K_7-C_5$ | 462 | $d\ge463$ | At least 928 |
| $K_6$ with one additional parallel edge | 86 | $d\ge87$ | At least 176 |

All positive deficits occur outside the trivial character, so the incoming line removes none of them. Alternating parity supplies the displayed odd lower bounds for $d$. The raw kernels contain $x\ker\beta\oplus y\ker\beta$ for every $\theta$, without a lower-exactness assumption.

The first family therefore cannot meet the new raw target 595. The second misses the older target 140 but remains compatible with 595. No upper bound for the parallel-edge candidate is established.

The [derivation and resource assessment](../work/graph-threshold-reassessment.md), [C++ source](../work/graph-root-character-census.cpp), [cycle-graph record](../work/graph-root-character-census.json), and [parallel-edge record](../work/graph-parallel-character-census.json) preserve the calculation. Both censuses recover the exact exterior dimensions $\binom{32}{11}=129024480$ and $\binom{32}{10}=64512240$. They require small character arrays, not a large physical rank computation.

The [complete seven-vertex census](../work/seven-vertex-graph-obstruction.md) goes further. For **every** simple graph with seven vertices and sixteen edges, if both $\beta$ and $\theta$ are invariant under its full root torus, then the raw wall corank is at least **884**. All 21 isomorphism classes are covered. The proof combines the vertical critical kernel with an isotropic central block. It imposes no lower-degree exactness assumption and excludes the entire stated graph class at target 595.

The [literal support obstruction](../work/graph-pairing-route.md) also excludes the larger residual double-star family when **both** coefficients preserve its residual group $H$, including the finite component. Eleven monomial orbits give 180 nontrivial-character critical kernel vectors, forcing $d\ge181$. Six further orbits combine with the complete central character deficit to force central raw kernel dimension at least 370. Thus the raw wall corank is at least **734**, again above 595 without a lower-exactness assumption. Compact certificates check that no allowed coefficient monomial has disjoint support from the exhibited annihilators. This conclusion does not exclude invariant $\beta$ with an unrestricted symmetry-breaking $\theta$.

On a critical injection locus, the contact construction has wall cohomology $2d+e$, where $e$ is the corank of its actual endpoint pairing. The sufficient condition is $2d+e\le560$. The parallel-edge family's contact reduction still leaves a zero-character matrix of size 95,142, requiring more than the available memory for a dense matrix. No such matrix was allocated or rank-tested. A further analytic decomposition or a different construction is needed.

The subsequent [symmetry-breaking construction](../work/symmetry-breaking-route.md) acts on the actual cohomology quotient. With $\omega$ the edge-pair symplectic form and an explicitly specified twelve-coordinate vector $v$, the degree-nine form $\delta=\omega^4v/24$ pairs all 180 known endpoint isolates with 180 universal $\beta$-cycle partners. An integral diagonal minor gives a **360-dimensional nondegenerate restriction**, for every full-$H$-invariant $\beta$, also after adding any invariant degree-nine coefficient. A different coefficient preserving the connected subgroup $H^0$ gives a 160-dimensional nondegenerate restriction; its isolate-to-universal-partner rank $80$ is optimal within that mechanism.

These are partial quotient ranks. A relative gain of $360$ for the whole endpoint map is proved only when the starting invariant coefficient has no $z$ term. That starting family has endpoint corank at least $980$ and raw wall corank at least $1344$, so the guaranteed gain alone is insufficient. Pure $\delta$ also has 180 independent kernel classes of its own. No absolute upper bound on the remaining endpoint kernel or the critical cohomology has been obtained.

## Other retained result

The [structural route](../work/structural-route.md) gives an exact two-variable cone criterion and proves that the restricted ansatz $C+xyB$ always fails at the cubic parameter $(N,q)=(8,3)$. It also gives a reproducible quintic mixed-product certificate: an $1820\times1820$ matrix has rank 1804 over $\mathbb F_{32003}$. This supplies an alternative construction for the already covered pair $(18,5)$. Its sufficient mixed-annihilator condition is dimensionally impossible for $q\ge7$, so that condition cannot prove uniform RC.

The [obstruction route](../work/obstruction-route.md) finds no generic counterexample. It shows why the immediate parity constraints agree with RC and constructs a relative-invariant polynomial whose nonvanishing is equivalent to the stronger odd-wall endpoint vanishing. The polynomial's degree is $\binom{3q+2}{q+1}-3(3q+2)$; its nonvanishing is unproved in general. Generic stabilizer information rules out a particular nonabelian symmetry mechanism but does not determine the cohomology.

The [critical-kernel route](../work/critical-kernel-route.md) derives an exact moving-kernel resolvent identity. Its cubic term restricts the tensor support to affinely collinear joint characters when the physical pencil is diagonalizable. It also proves a limitation: abstract tensor balance and even a closed semisimple pencil permit the sharp bound $\dim K=\dim A/3$, exponential at the exterior ambient dimension. Balanced irreducible Cartan examples provide another family with large regular kernels. Thus a sufficiently small upper bound must use additional exterior-algebra structure; semisimplicity alone would not finish the wall construction.

The [two-variable induction](../work/induction-route.md) retains the exact secondary correction for $C+xA+yB+xyD$, including its duality sign and the resulting full cohomology polynomial. A small actual cubic example removes three classes entirely through this secondary term. Contraction coefficients are identified as shear directions and cannot be counted as independent primary actions. A complete character census excludes every single-bidegree tensor family at the current nonic and eleven-form odd-wall targets, forcing raw coranks at least $1,621,263$ and $9,398,688$, respectively.

The [geometric route](../work/geometric-route.md) constructs full-support, factorless, semistable square-zero forms in every even degree $p\ge6$. They occur as actual nonboundary off-window cycles for special coefficients, disproving a proposed blanket instability mechanism. An incidence bound excludes each fixed such orbit from generic coefficients, so this is not a generic RC counterexample. The [sheaf comparison](../work/geometric-sheaf-note.md) identifies the outgoing maximal minor as the missing acyclicity input; incoming codimension alone does not supply it.

The [quintic recurrence assessment](../work/quintic-recurrence-route.md) separates two different targets. The saved $46,795$-dimensional remainder has quintic input but septic output on 23 variables, already covered; it cannot establish quintic $N=42$. A genuine sufficient route to quintic $42$ is a strong quintic on 27 variables followed by the accepted fifteen-variable transfer. The simplest invariant seed on $\operatorname{Sym}^{26}\mathbb C^2$ fails: its degree-11 alternating pairing forces at least 177 genuine classes, or 2,942 under lower exactness. The unrestricted strong-27 seed remains open, and no large matrix calculation was launched.

## Continuation

The most direct missing input remains an upper bound or actual witness matching (3), or the nonic raw target $920$. The coupled-cubic family now supplies partial upper bounds on fixed source subspaces; its next obstacle is the part of the second layer where several cubic actions are nonzero, followed by control of the full residual quotient. Stratifying these actual actions may permit stronger incidence estimates, but the shared multiplier coefficients and the incoming quotient must be retained.

The symmetry-breaking graph coefficient provides another concrete direction, with an exact quotient pairing already established. Its remaining endpoint and critical kernels require absolute upper bounds. The parallel-edge family is also dimensionally compatible, but its large zero-character block still needs an analytic reduction. Jointly invariant double-star coefficients and full-root simple seven-vertex graph coefficients are excluded at the eleven-form target.

The auxiliary exact-coefficient problem now permits star degree proportional to $q$ in all larger ambient dimensions. Further numerical enlargement of that bound alone will not close the gap. The higher-layer ladder supplies later action bounds once the lower gap is known, while retaining a separate unresolved requirement for relative tuple exactness through higher physical incoming layers.

All source inputs and the older research unit were left unchanged. The full RC objective remains active and unresolved.
