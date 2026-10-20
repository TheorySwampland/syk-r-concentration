# Research result

Updated 2026-10-20. The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) is **neither proved nor refuted**. The universal quantifiers over odd $q\ge3$, all $N\ge q$, and the full complex coefficient spaces remain the objective.

This unit has read [ENTRY.md](../ENTRY.md) in full and integrated the specified prior research. The coefficient-action theorem reconstructs exterior corrections in every star parity and gives a sufficient raw wall-kernel target of $919$ for the first uncovered nonic case, $N=32$. Two proposed nonic symmetry constructions are now excluded: the continuous $T^9$ family forces at least $29208$ genuine classes, and even one independent full Fano sign factor forces at least $239782$. Exact finite-field calculations certify several large physical character blocks, but the other blocks expose a universal obstruction to that family. A separate ordered-color matching theorem gives actual exterior minors with shared coefficients; its present examples do not reach a new RC parameter. New five-cubic results also prove injection on a $6006350$-dimensional canonical subspace at the eleven-form wall. Complete proofs, exact calculations, and remaining gaps are linked below. These are exploratory results awaiting review; no review of the whole dependency chain is claimed.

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

## Unified coefficient-action rank

Let $r\ge2$, let $q$ be odd with $q\ge\max\{3r,2r+3\}$, and let $n\ge3q+2$. On a nonempty open in the full coefficient space $\Lambda^q\mathbb C^n$, chosen before $\alpha$, every $\alpha\in\Lambda^{q+1}\mathbb C^n\setminus\beta\mathbb C^n$ satisfies

\[
\operatorname{codim}\{\gamma\in\Lambda^{q-1}\mathbb C^n:
  \alpha\gamma\in\beta\Lambda^q\mathbb C^n\}
\ge\binom{n-2q+r}{r}.
\tag{1}
\]

There is no parity restriction on $r$, and $\alpha$ need not be a cycle. For $n\ge3q+1$ and $r\le\ell\le q-2$, the corresponding lower-coefficient bound is

\[
\operatorname{codim}\{\gamma\in\Lambda^\ell\mathbb C^n:
  \gamma\alpha\in\beta\Lambda^{\ell+1}\mathbb C^n\}
\ge\binom{n-q-\ell+r-1}{r}.
\tag{2}
\]

The [unified proof](../work/unified-star-route.md) uses the following [monomial reconstruction theorem](../work/monomial-star-reconstruction.md). For any $r,t\ge1$, $u\ge3r+t$, and $K\subset\Lambda^rU$ of codimension less than $\binom{u-2r-t}{r}$, every linear map $F:K\to\Lambda^{r+t}U$ satisfying

\[
\eta F(\theta)=(-1)^r\theta F(\eta)
\]

has the unique form $F(\eta)=\eta w$ for $w\in\Lambda^tU$. Monomial coefficient comparison and connectivity of disjoint supports prove the assertion at a coordinate degeneration; upper semicontinuity lifts the complete compatibility kernel to arbitrary $K$. This removes the auxiliary exact-coefficient and matching requirements of the earlier proofs. Physical division modulo incoming boundaries, coefficient injection, and global extension remain explicitly proved in the application.

At the two relevant walls, both (1) and (2) give $S_r(q)=\binom{q+r+2}{r}$.

| $q$ | Applicable $r$ | Primary and secondary bound $S_r(q)$ | Sufficient raw wall corank |
| ---: | ---: | ---: | ---: |
| 7 | 2 | 55 | 78 |
| 9 | 3 | 364 | 393 |
| 11 | 3 | 560 | 595 |
| 13 | 4 | 3876 | 3917 |
| 15 | 5 | 26334 | 26381 |
| 21 | 7 | 2035800 | 2035865 |
| 27 | 9 | 163011640 | 163011723 |

One actual coefficient on $3q+2$ variables with degree-$(q+1)$ multiplication corank at most $(3q+2)+S_r(q)$ would imply generic vanishing at $3q+3$. Its rank open intersects the full coefficient open of the action theorem, where the incoming space has dimension $3q+2$. No such new witness has been constructed. The action bound for each individual class does not bound the number of classes.

The [earlier odd-star proof](../work/higher-star-route.md), [averaged matching improvement](../work/averaged-matching-star-range.md), [two-block construction](../work/star-construction-route.md), and [scaled propagation](../work/scaled-star-propagation.md) remain as complete intermediate arguments. The unified result strengthens the scaled estimate to the full binomial bound at every $n\ge3q+2$. The propagation note also records an inherited fact: generic $H_C^{q+1}=0$ already holds for every $N\ge4q+1$, by combining the degree-$q$ seed on $3q+1$ variables with a disjoint $q$-variable volume. This low-degree vanishing does not establish full RC in larger dimensions.

A [curvature variant](../work/unified-star-route.md) gives a separate conditional target at $q=11,r=4$. A degree-eleven coefficient on 29 variables with degree-nine kernel dimension at most $1232$ would give action rank $2380$ and raw threshold $2415$. The needed injection at that parameter is impossible by alternating parity, so the small-kernel premise cannot be omitted. No coefficient meeting the premise is known.

## Higher exterior correction

The [unified correction theorem](../work/unified-correction-route.md) applies the same reconstruction to $w\in\Lambda^tW$. Let $q$ be odd, $r\ge2$ have either parity, $t\ge1$, $p=q+t$, and

\[
q\ge3r,\qquad 2r+t\le q-1,\qquad n\ge2p+q.
\]

Assume that a generic $q$-form on $n-1$ variables has $H^j=0$ for all $j<p$. Then, on a full coefficient open chosen before $\alpha$, for every $r\le\ell\le q-1$ and $\alpha\notin\beta\Lambda^tW$,

\[
\operatorname{codim}\{\gamma\in\Lambda^\ell W:
  \alpha\gamma\in\beta\Lambda^{\ell+t}W\}
\ge\binom{n-q-t-\ell+r}{r}.
\tag{3}
\]

When $\ell+t<q$, the lower-gap premise is unnecessary. Otherwise the actual incoming quotient is retained in the division and extension argument. This replaces the matching conditions and auxiliary tuple restrictions of the [finite Koszul ladder](../work/higher-layer-route.md), without supplying the missing physical lower gap or wall witness.

For $q=9$, $p=11$, and $n=31$, the inherited RC theorem on 30 variables supplies the premise, so the action bound **455** is unconditional. The incoming space has dimension $\binom{31}{2}=465$ on its injection open. One actual coefficient with degree-11 raw kernel at most **920** would prove full RC at the first missing nonic dimension, $N=32$. Alternating parity sharpens the sufficient raw threshold to $919$ and the cohomology allowance to $454$. The construction below has not yet reached this full-wall bound.

## Nonic coupled construction

The [complete partition census](../work/nonic-coupled-census.md) examines all 391 partitions of 31 variables into cubic blocks of size at least three. Eight survive the common-kernel test, and each has zero common degree-eleven annihilator. Generic actual coefficients are injective on the third ideal layer in each architecture. The [singleton continuation](../work/nonic-singleton-incidence.md) also removes every one-active-cubic second-layer stratum; it uses two nonsimple factors to obtain an actual evaluation-rank bound $27248$ where the elementary bound $12376$ is insufficient.

The stronger [filtration construction](../work/nonic-coupled-filtration.md) uses four seven-dimensional cubic blocks and three spectator variables, with

\[
a_i=z_i(x_{i1}y_{i1}+x_{i2}y_{i2}+x_{i3}y_{i3})
+x_{i1}x_{i2}x_{i3}+y_{i1}y_{i2}y_{i3},
\qquad C=\sum_i a_i b_i,\quad \deg b_i=6.
\]

For generic coefficients in its specified $T^9$-invariant multiplier family, actual multiplication by $C$ is injective on **all of $(J^2)^{11}$, of dimension $912966$**, where $J=(a_1,a_2,a_3,a_4)$. The proof uses the exact ideal filtration and a further filtration by local homology factors. The diagonal maps are induced by the actual shared multipliers; no independent matrix entries replace them.

The [weight certificate](../work/nonic-torus-weight-probe.json) covers 100 canonical cases: 30 four-active second-layer cases, 40 three-active cases, and 30 third-layer cases. All 35 cases with nonzero source have full column rank over $\mathbb F_{32003}$; the largest has 2094 columns. Every representative uses the same stored multiplier tuple. Symmetry transports nonempty rank opens within the same irreducible invariant parameter space, and their finite intersection proves generic injection in all weights. This does not assert that the one stored tuple attains all transported ranks simultaneously. The [constructor](../work/nonic-torus-quotient-constructor.py), [homology module](../work/nonic-torus-homology-module.py), and [probe program](../work/nonic-torus-weight-probe.py) retain physical exterior signs, quotient products, maximal minors, and digests.

A separate [even-multiplication certificate](../work/even-multiplication-route.md) proves generic injection $(\Lambda^5W)^4\to\Lambda^{11}W$ for four actual six-forms on 31 variables. It clarifies the formal Koszul comparison, but alone would not prove the physical quotient statement above.

The same injection open forces the actual incoming map $C:E^2\to E^{11}$ to be injective, of rank $465$: a hypothetical incoming-kernel vector can be multiplied by two cubic generators and a suitable three-form to produce a nonzero second-layer kernel vector. Thus this conclusion uses no separate genericity assumption.

The complete wall source has dimension $84672315$. The [full character census](../work/nonic-wall-character-census.md) has 70 canonical types, of which 67 are nonempty, and a largest block of dimension $31623$. Passing the second-layer test does not control the other source layers. In fact, the [cyclic Frobenius obstruction](../work/nonic-wall-character-obstruction.md) proves

\[
\dim H_C^{11}\ge29208
\]

for every $T^9$-invariant nine-form, including forms outside the coupled ideal. Combining the nonempty incoming-injection open with semicontinuity gives a universal raw kernel lower bound $29673$, far above $919$. Thus this entire invariant family is excluded as a full-wall witness. The earlier second-layer injection remains valid.

The obstruction retains the actual local invariant multiplication. Selected exact weight modules are shifted cyclic Frobenius algebras; their reduced middle pairing is alternating of odd dimension. Their weights have no incoming degree-two component. The [small physical probe](../work/nonic-wall-base-probe.md) ranks 29 canonical blocks of one actual coupled form, all of size at most $127$, and attains the forced bound on each tested block. Their transported generic contribution is exactly $28944$; the structural lower bound supplies another $264$ from larger untested blocks. No full $T^9$ wall block was ranked.

The [product-torus reduction](../work/nonic-wall-reduction.md) also excludes every architecture of rank at least six in the stated menu of full local tori, long-root circles, short-root circles, and free blocks, with unrestricted spectators. If their counts are $p,l,s$, the genuine-cohomology lower bound is

\[
\bigl([x^4]+[x^8]+[x^{10}]\bigr)
(1+6x^2+6x^3)^p(1+2x^3)^l(1+2x^2)^s.
\]

The closest rank-six case, two full tori and two long-root circles, forces $516$ classes and raw kernel at least $981$. This is an exclusion of the specified product menu, not all possible subtori. The [codimension-one argument](../work/nonic-corank-one-route.md) separately excludes every connected codimension-one subtorus of the original $T^9$ for the coupled family, forcing at least $648$ genuine classes. Other [symmetry-breaking counts](../work/nonic-torus-symmetry-break.md) document compatible but much larger unresolved blocks.

## Finite-character nonic obstruction

The [finite-character construction](../work/nonic-finite-character-census.md) replaces continuous symmetry by $G=(\mathbb Z/2)^{11}$ and uses the **full** invariant nine-form space. Two seven-dimensional coordinate blocks carry the seven nonzero charges of $\mathbb F_2^3$, two carry their projection to $\mathbb F_2^2$, and the three spectator charges are $(1,1,0)$ in one further factor. These are complex sign representations; the coefficient field has characteristic different from two. This family is now excluded.

The coefficient space has dimension $11485$. Its 2048 wall characters fall into eighteen normalizer orbits, with block sizes $34720$–$44564$. An [explicit product of three Fano cubics](../work/nonic-finite-character-incoming.md) proves incoming rank $465$. The elementary character quotient parity forces only fourteen genuine classes, hence raw kernel at least $479$. There is also no common degree-eleven annihilator: every twenty-coordinate subset contains a charge-zero nine-subset, as shown by an exact local-profile calculation covering all $84672315$ source monomials. These necessary conditions fail to detect a large coefficient-dependent kernel.

The [universal degree cut](../work/nonic-finite-wall-obstruction.md) explains the failed calculation. The zero-character algebra of a full Fano block has Hilbert polynomial $1+7t^3+7t^4+t^7$. Its local-degree-three and local-degree-seven source components can pair only with the degree-zero and degree-four components. In two spectator-nonzero character types, this forces cross-block nullities $156$ and $564$, exactly attained by the stored coefficient. Their orbit-weighted contribution already gives $h_C^{11}\ge168336$.

Removing spectator symmetry does not repair the construction. The same degree cut in that larger coefficient space proves, for every coefficient,

\[
h_C^{11}\ge515256,\qquad
\dim\ker C_{11}\ge515721.
\]

More broadly, [one full Fano sign factor alone](../work/nonic-single-fano-obstruction.md), acting on seven coordinates and trivially on the other twenty-four, forces

\[
h_C^{11}\ge239782,\qquad
\dim\ker C_{11}\ge240247.
\]

Here the zero-character isotropic source has dimension $5158923$, while its possible pairing partners have dimension $4918872$. Subtracting at most $276$ incoming dimensions gives $239775$ genuine classes; seven nonzero-character parity defects add seven more. The proof allows arbitrary coefficients on the other twenty-four coordinates. Thus any continuation using finite gradings must remove every independent full Fano factor. The earlier [1199 one-row refinements](../work/nonic-finite-cross-refinement-route.md) are all excluded as subfamilies, including the 475 cases left unresolved by the preliminary screen.

The stopped [physical rank ledger](../work/nonic-finite-wall-certificate.md) retains twelve complete canonical wall certificates and one additional cross-block certificate, all from the same stored coefficient over $\mathbb F_{251}$. In particular, the largest block has full rank $44564$: a $15808\times28756$ coordinate-star cross block has rank $15808$ and pivot determinant $202$, and its $12948$-dimensional Schur residual has determinant $75$, giving wall determinant $108$. A second block has full rank $40384$. The exact [rank backend](../work/nonic-wall-rank-engine.py) and [Schur backend](../work/nonic-wall-schur-engine.py) preserve physical exterior signs and reuse saved factors; the largest recorded process peak was $2.724$ GiB.

Normalizer transport and intersection of nonempty rank opens give a raw-kernel upper bound $181084$ on the twelve completed type orbits, covering 1472 characters. This is only a partial bound, and it does not assert that the stored tuple attains every transported rank. The universal obstruction made further block calculations unnecessary; no full-wall upper bound or new RC coverage is claimed.

## Ordered coefficient matching

The [ordered matching theorem](../work/colored-matching-route.md) gives a separate upper-bound mechanism. For a sum of symmetric or alternating matrices whose individual coefficient supports are matchings, process whole colors in an arbitrary order, removing every currently available pair. The principal minor on all removed vertices is a nonzero polynomial in the actual shared coefficients.

The proof substitutes $c_i=t^{1-2^{-i}}$. Original coefficient valuations remain below one, whereas every Schur return has valuation at least one. Thus the selected signed two-by-two pivots remain nonsingular. A rectangular version applies when each coefficient matrix is a partial signed permutation. No independent-entry replacement is used.

For exterior multiplication on $n=2p+q$ variables, one $q$-subset color pairs each $p$-subset of its complement with the complementary $p$-subset. A remainder of $u$ vertices therefore proves an actual generic raw kernel bound $u$. Exact certificates give $u=12$ at $(q,p,n)=(3,4,11)$ and $u=24$ at $(5,6,17)$. A completed bounded septic order gives $u=9378$ at $(7,8,23)$, far above the sufficient target $78$. A large remainder only limits that order; it is not a lower bound for the physical kernel.

At the genuine nonic target $(9,11,31)$, processing three disjoint colors leaves exactly $465$ permanently isolated vertices, indexed by the incoming degree-two monomials. Every remaining core vertex has a disjoint core partner. A continuation leaving at most $454$ additional vertices would meet the raw target $919$. No such continuation is known. General random-edge matching results do not justify the needed random-color estimate; the [probability assessment](../work/color-order-probability.md) records the dependency obstruction.

The [second-order extension](../work/second-order-colored-matching.md) retains the exact quadratic Schur term $c_Jc_K/c_I$ after the first color. It proves two explicit three-color patterns with additional isolated matchings, including pairs of intersecting source subsets. Exterior signs determine whether coincident paths cancel or reinforce. Scales $1,s,s^2$, followed by new colors at exponents $4-2^{-i}$, permit ordinary matching to continue after this extra step. A cubic example improves the specified order's rank from $142$ to $154$; another ordinary order already attains $154$, so no improvement over the best ordinary order is established.

The same note calculates all quadratic collisions for a family replacing one coordinate of a fixed $q$-volume. If the replacement vectors span $r>0$ dimensions in a $2p$-dimensional complementary space, its exact rank is $2\binom{2p}{p}-2\binom{2p-r}{p}$. This supplies an explicit secondary-rank mechanism, but the family is too restricted for the present wall targets. Iterating interacting secondary matchings remains unproved.

## Coupled-cubic candidate

The [coupled-cubic construction](../work/coupled-cubic-ideal-route.md) addresses an actual upper-bound problem at $(q,n)=(11,35)$. Split the variable space into blocks of dimensions $7,9,9,10$, fix cubic forms $a_i$ with the certified local ranks, and set

\[
E=\Lambda V,\qquad J=(a_1,a_2,a_3,a_4),\qquad
C=\sum_{i=1}^4a_i b_i,\quad b_i\in E^8.
\]

The common annihilator $R=\operatorname{Ann}(J)^{12}$ has dimension **448**. An exact partition census shows that this is the unique compatible partition among four disjoint cubic generators: every other partition forces at least $784$ common kernel vectors. On a nonempty coefficient open, the incoming space $CV$ has dimension $35$ and intersects $R$ trivially. Hence the fixed radical $R+CV$ has dimension $483$, leaving a sufficient residual nullity target of **112** under the raw target $595$.

The strongest current partial bound is

\[
\dim\ker\bigl(C:(J^2)^{12}\to E^{23}\bigr)\le576389,
\qquad \operatorname{rank}\ge8433612.
\tag{4}
\]

The full second layer has dimension $9010001$. The [graded torsion decomposition](../work/coupled-cubic-graded-torsion.md) and [multi-active proof](../work/coupled-cubic-multiactive.md) remove all $597348$ one-local-homology directions by actual coefficient incidence. They retain the fixed $171$-dimensional two-local-homology part and the $34$-dimensional kernel on the third ideal layer. The remaining free diagonal map is the actual induced Koszul operator

\[
\Lambda^2\mathbb C^4\otimes D^6
\longrightarrow\Lambda^3\mathbb C^4\otimes D^{14}.
\]

The [quadratic Jordan construction](../work/coupled-quadratic-jordan.md) gives this free map rank at least $7810232$ and kernel at most $576184$. It uses fixed quartic polynomials in one local quadratic per block. Exact local Jordan strings reduce the calculation to 217 small truncated-polynomial blocks, the largest with 112 rows and 114 columns. The [program](../work/coupled-quadratic-jordan.py) and [certificate](../work/coupled-quadratic-jordan.json) preserve the shared coefficients and exact modular minors. The filtration then gives $576184+171+34=576389$.

The combined bound holds on a nonempty **joint local-cubic and multiplier open**. The stored rational cubic tuple certifies the free-map rank, but has not been checked for the additional geometric open used in the one-homology incidence. These opens intersect in the joint irreducible parameter space; the combined bound is not asserted for that one stored tuple.

Several complementary arguments remain useful. The [action-stratum theorem](../work/coupled-cubic-action-stratum.md) eliminates every rank-one cubic-action cycle, including noncoordinate proportional actions. Its exact projective dimension is $177192$, while the rank-two and rank-three strata have dimensions $1744417$ and $4709378$. The [geometric shadow argument](../work/coupled-shadow-route.md) proves the relevant third-ideal images contain no decomposable form. Its [subspace continuation](../work/coupled-shadow-subspace-note.md) gives stronger low-dimensional shadow bounds but also exhibits why those bounds alone cannot close the million-dimensional incidence gap. A [local quadratic obstruction](../work/coupled-cubic-local-quadratic-obstruction.md) forces at least 444 free-quotient cycles for any construction using only one quadratic per block; those quotient cycles need not lift to actual wall cycles.

The complete source $E^{12}$ has dimension $834451800$. The remaining source layers and the full residual nullity target $112$ are unresolved. No full wall matrix was allocated.

## Five-cubic alternative

The [five-cubic architecture](../work/five-cubic-wall-route.md) instead splits the 35 variables into five seven-dimensional stable-cubic blocks and takes $C=\sum_{i=1}^5a_ib_i$, with unrestricted $b_i\in E^8$. The common annihilator starts in degree fifteen, so it gives no degree-twelve kernel. The full product $T^{10}$-invariant specialization is nevertheless excluded: [explicit cyclic sectors](../work/five-cubic-torus-obstruction.md) force at least $64800$ actual wall classes, above the raw target $595$.

For unrestricted multipliers, the [ideal-layer proof](../work/five-cubic-layer-reduction.md) establishes generic injection on

\[
T=(J^3)^{12}+(J^2\cap\operatorname{Ann}(J^2))^{12},
\qquad \dim T=86465.
\]

It also eliminates the one-local-cohomology part of the second layer, so the actual kernel on $(J^2)^{12}$ injects into the shared-coefficient Koszul kernel

\[
\Lambda^2\mathbb C^5\otimes D^6
\ \xrightarrow{\ \sum_i e_i\wedge(\beta_i\cdot)\ }\
\Lambda^3\mathbb C^5\otimes D^{14},
\qquad \dim=11051250.
\]

Here $D$ is the tensor product of the five local cubic quotients and $\beta_i$ is the class of the same physical multiplier $b_i$.

The separate [annihilator theorem](../work/five-cubic-layer-annihilator-proof.md) proves generic actual injection on

\[
S=\operatorname{Ann}(J^2)^{12},\qquad \dim S=3073280.
\]

An explicit quotient pairing uses a $729\times729$ integer tensor matrix with determinant $12$ modulo $101$. Its radical inside $S$ is the fixed subspace $R=S\cap J$, of dimension $416075$. A $G_2^5$ highest-weight degeneration gives every nonzero vector of $R$ actual multiplier-action rank at least $681333>\dim\mathbb P(R)$, so incidence clears the radical. The proof treats arbitrary tensors and separates their irreducible summands before degenerating. Injection on $S$ and on $T$ holds on intersecting coefficient opens, but is not added to claim injection on $S+T$.

An [exact small-block specialization](../work/five-cubic-quadratic-koszul.md) gives the free Koszul map rank $1247946$, leaving kernel $9803304$. Combined with the layer injection, it gives the same upper bound on the actual second-layer kernel. All 210 distinct matrices have size at most ten. Conversely, quartic coefficients in only one fixed quadratic per local block force a free-map kernel of at least $5575590$. Those leading cycles need not lift to physical wall cycles. The unrestricted five-cubic family remains possible, but neither the free map nor the lower ideal layers have a bound approaching the full target $595$.

The [third-annihilator continuation](../work/five-cubic-third-annihilator-reduction.md) now proves injection on the larger canonical subspace

\[
U=\operatorname{Ann}(J^2)^{12}
+(J^2\cap\operatorname{Ann}(J^3))^{12},
\qquad \dim U=6006350.
\]

On $W=\operatorname{Ann}(J^2)^{12}+(J^2)^{12}$, of dimension $17057600$, the actual kernel equals the kernel on $(J^2)^{12}$. This follows from a new leading-layer injection and the already constructed pairing; it does not add separate source ranks. Thus the same free-map kernel bound $9803304$ controls all of $W$. Incoming boundaries are generically disjoint even from $\operatorname{Ann}(J^4)^{12}$, whereas $\operatorname{Ann}(J^5)^{12}$ universally contains them. The [full third-annihilator pairing](../work/five-cubic-third-annihilator-pairing.md) has precisely the stated common radical, but its remaining $159322950$-dimensional Schur pairing is unresolved. No new multiplication rank computation was needed for this continuation.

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

These are partial quotient ranks. A relative gain of $360$ for the whole endpoint map is proved only for a no-$z$ starting coefficient, whose endpoint corank is already at least $980$. The later [endpoint reduction](../work/symmetry-breaking-endpoint-reduction.md) excludes pure $\delta$ much more strongly: **every linear-factor coefficient $\theta=vD$** has endpoint corank at least $64512239$ and raw wall corank at least $64512240$, for every critical $\beta$, without a lower-exactness assumption.

For a mixed coefficient $\theta=\eta+vD$, the same note retains the actual cone quotient and gives $e=k+\operatorname{corank}G_\theta$. For a pencil $G_0+tB_\delta$, put $Z=\operatorname{rad}B_\delta$. A sufficient absolute criterion is

\[
2d+k+\operatorname{corank}(G_0|_Z)\le560.
\]

All primitive lifting conditions and incoming boundaries are explicit. No bound meeting this criterion has been established; the remaining primitive space is still large.

## Additional construction obstruction

The [contact Schur calculation](../work/contact-schur-route.md) writes the wall kernel of $C=zL^k+\phi$ as the kernel of an exact Schur complement and gives a finite contraction formula for $(L^k)^{-1}$. If the tail $\phi$ is divisible by the fixed symplectic form $L$, a permanent kernel remains. At $q=11$ its dimension is at least **5984**, excluding every such tail at raw target $595$. Successive primitive corrections have a nonzero Schur coupling term, so their separate ranks cannot simply be added.

The [five-block invariant calculation](../work/sl3-block-witness.md), with its [exact local algebra](../work/sl3-local-algebra.md), excludes the complete $SL_3^5$-invariant eleven-form family on $5(1+3+3^*)$ variables. Odd-dimensional alternating multiplicity blocks force at least **522240 genuine degree-12 classes**. Breaking one whole factor still leaves $SL_3^4$ and forces at least **55296** classes. These are representation-theoretic obstructions to the stated families, not generic counterexamples.

## Other retained result

The [structural route](../work/structural-route.md) gives an exact two-variable cone criterion and proves that the restricted ansatz $C+xyB$ always fails at the cubic parameter $(N,q)=(8,3)$. It also gives a reproducible quintic mixed-product certificate: an $1820\times1820$ matrix has rank 1804 over $\mathbb F_{32003}$. This supplies an alternative construction for the already covered pair $(18,5)$. Its sufficient mixed-annihilator condition is dimensionally impossible for $q\ge7$, so that condition cannot prove uniform RC.

The [obstruction route](../work/obstruction-route.md) finds no generic counterexample. It shows why the immediate parity constraints agree with RC and constructs a relative-invariant polynomial whose nonvanishing is equivalent to the stronger odd-wall endpoint vanishing. The polynomial's degree is $\binom{3q+2}{q+1}-3(3q+2)$; its nonvanishing is unproved in general. Generic stabilizer information rules out a particular nonabelian symmetry mechanism but does not determine the cohomology.

The [critical-kernel route](../work/critical-kernel-route.md) derives an exact moving-kernel resolvent identity. Its cubic term restricts the tensor support to affinely collinear joint characters when the physical pencil is diagonalizable. It also proves a limitation: abstract tensor balance and even a closed semisimple pencil permit the sharp bound $\dim K=\dim A/3$, exponential at the exterior ambient dimension. Balanced irreducible Cartan examples provide another family with large regular kernels. Thus a sufficiently small upper bound must use additional exterior-algebra structure; semisimplicity alone would not finish the wall construction.

The [two-variable induction](../work/induction-route.md) retains the exact secondary correction for $C+xA+yB+xyD$, including its duality sign and the resulting full cohomology polynomial. A small actual cubic example removes three classes entirely through this secondary term. Contraction coefficients are identified as shear directions and cannot be counted as independent primary actions. A complete character census excludes every single-bidegree tensor family at the current nonic and eleven-form odd-wall targets, forcing raw coranks at least $1,621,263$ and $9,398,688$, respectively.

The [geometric route](../work/geometric-route.md) constructs full-support, factorless, semistable square-zero forms in every even degree $p\ge6$. They occur as actual nonboundary off-window cycles for special coefficients, disproving a proposed blanket instability mechanism. An incidence bound excludes each fixed such orbit from generic coefficients, so this is not a generic RC counterexample. The [sheaf comparison](../work/geometric-sheaf-note.md) identifies the outgoing maximal minor as the missing acyclicity input; incoming codimension alone does not supply it.

The [quintic recurrence assessment](../work/quintic-recurrence-route.md) separates two different targets. The saved $46,795$-dimensional remainder has quintic input but septic output on 23 variables, already covered; it cannot establish quintic $N=42$. A genuine sufficient route to quintic $42$ is a strong quintic on 27 variables followed by the accepted fifteen-variable transfer. The simplest invariant seed on $\operatorname{Sym}^{26}\mathbb C^2$ fails: its degree-11 alternating pairing forces at least 177 genuine classes, or 2,942 under lower exactness. The unrestricted strong-27 seed remains open, and no large matrix calculation was launched.

## Continuation

The nonic target remains an actual raw wall kernel at most $919$, sufficient for $N=32$. Both the continuous $T^9$ construction and the finite sign-group construction are excluded. A replacement grading must avoid every independent full Fano factor and must pass local isotropic-dimension cuts as well as incoming, parity, and common-support tests before a new rank batch. No replacement family has yet supplied the missing upper bound. The saved physical rank and Schur machinery is reusable.

The ordered-color theorem supplies a different route to actual upper bounds, with an explicit combinatorial target and no matrix allocation. Current orders are insufficient; controlling the residual core or its higher Schur terms remains open. At eleven-form order, both four- and five-cubic families have positive ideal-layer results, but their full wall target remains $595$. A mixed graph endpoint also remains possible only with an absolute bound on both its reduced endpoint and critical kernels.

The auxiliary correction reconstruction is now uniform in star parity and correction degree. Further enlargement of individual coefficient-action ranks alone will not provide the missing physical upper bound. The universal finite-$N$ RC objective remains active and unresolved. Source inputs and the older research unit were left unchanged.
