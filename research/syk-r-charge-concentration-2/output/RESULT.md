# Research result

Updated 2026-10-20. The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) is **neither proved nor refuted**. The universal quantifiers over odd $q\ge3$, all $N\ge q$, and the full complex coefficient spaces remain the objective.

This unit has read [ENTRY.md](../ENTRY.md) in full and integrated the specified prior research. Its main new result is a higher-degree coefficient-action bound, now permitting odd star degree $r\le q/3$ at the next concentration wall. A finite incoming Koszul ladder extends the reconstruction conditionally to higher exterior degrees. Exact character and support obstructions exclude several proposed graph witness families. Complete derivations and executable records are linked below. The new results have been read for integration but have not received a separate independent mathematical review; they remain awaiting review.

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

## Higher exterior correction

The [finite Koszul ladder](../work/higher-layer-route.md) treats corrections in $\Lambda^tW$, including $t\ge r$, where an auxiliary odd coefficient has a nonzero incoming space. It constructs a tuple of actual odd forms in every sufficiently large coefficient subspace. Exactness of successive quotient complexes reconstructs the correction while retaining their full generated ideal; a final multiplication incidence removes the residual term.

One uniform consequence is the following conditional statement. Let $q\ge11$ be odd, $1\le t\le q-7$, $p=q+t$, and $n\ge2p+q$. **Assume** that a generic $q$-form on $n-1$ variables has $H^j=0$ for every $j<p$. Then, on a full coefficient open chosen before $\alpha$, every $\alpha\notin\beta\Lambda^tW$ satisfies

\[
\operatorname{codim}\{\gamma\in\Lambda^{q-1}W:
   \alpha\gamma\in\beta\Lambda^{p-1}W\}
\ge\binom{n-2q-t+4}{3}.
\tag{5}
\]

For $q=11$ and $p=13,14,15$, its respective wall bounds are $680,816,969$. The lower-gap premise is not established at all these parameters, and (5) supplies neither that premise nor a physical wall witness. The auxiliary ladder handles arbitrarily many of its own incoming layers; the stated physical application remains below the second incoming layer of $\beta$.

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

## Other retained result

The [structural route](../work/structural-route.md) gives an exact two-variable cone criterion and proves that the restricted ansatz $C+xyB$ always fails at the cubic parameter $(N,q)=(8,3)$. It also gives a reproducible quintic mixed-product certificate: an $1820\times1820$ matrix has rank 1804 over $\mathbb F_{32003}$. This supplies an alternative construction for the already covered pair $(18,5)$. Its sufficient mixed-annihilator condition is dimensionally impossible for $q\ge7$, so that condition cannot prove uniform RC.

The [obstruction route](../work/obstruction-route.md) finds no generic counterexample. It shows why the immediate parity constraints agree with RC and constructs a relative-invariant polynomial whose nonvanishing is equivalent to the stronger odd-wall endpoint vanishing. The polynomial's degree is $\binom{3q+2}{q+1}-3(3q+2)$; its nonvanishing is unproved in general. Generic stabilizer information rules out a particular nonabelian symmetry mechanism but does not determine the cohomology.

The [critical-kernel route](../work/critical-kernel-route.md) derives an exact moving-kernel resolvent identity. Its cubic term restricts the tensor support to affinely collinear joint characters when the physical pencil is diagonalizable. It also proves a limitation: abstract tensor balance and even a closed semisimple pencil permit the sharp bound $\dim K=\dim A/3$, exponential at the exterior ambient dimension. Balanced irreducible Cartan examples provide another family with large regular kernels. Thus a sufficiently small upper bound must use additional exterior-algebra structure; semisimplicity alone would not finish the wall construction.

## Continuation

The most direct missing input remains an upper bound or actual witness matching (3). The full-root seven-vertex graph class and the jointly residual-invariant double-star construction are now excluded. The parallel-edge family remains dimensionally compatible, but both its critical cohomology and endpoint pairing need actual upper bounds. A useful next step is an analytic reduction of its shared-coefficient pairing, or a construction that breaks the obstructing symmetries without losing control of the incoming space.

The auxiliary exact-coefficient problem now permits star degree proportional to $q$. Further numerical enlargement of that bound alone will not close the gap. The higher-layer ladder supplies a route to later action bounds once the lower gap is known, while retaining a separate unresolved requirement for relative tuple exactness through higher physical incoming layers.

All source inputs and the older research unit were left unchanged. The full RC objective remains active and unresolved.
