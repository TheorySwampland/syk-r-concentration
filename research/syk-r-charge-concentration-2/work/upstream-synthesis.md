# Upstream synthesis

Date: 2026-10-20. Source: `chimingchang/syk-r-concentration`, commit `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`, unit `research/rc-universal-acacia-20261013`. This note records source results at their stated evidence status and identifies the present research target. It is not a new independent audit. The current unit entry and input authority note were read in full.

The source repository was accessed read-only through authenticated `gh api`. The complete [upstream result ledger](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/output/RESULT.md) was downloaded; its SHA-256 is `042474cf517579a139ac1176925a5df71ba73ed3e1df3dd0de6e3133baaa7635`. The ledger has 154 numbered results. Selected proof files were downloaded without changes into a temporary research cache, subsequently moved out of the unit after integration. The pinned links below are authoritative; duplicate upstream files are not part of the committed result. Relative links inside the temporary copies remain source-relative and require resolving in the pinned repository.

## Main result

The upstream ledger states that universal RC remains unproved and unrefuted. Its decisive progress beyond the old local unit is result 74:

> For every odd $q\geq3$ and every $N>3q$, generic $H_C^j$ vanishes for every $0\leq j\leq q$.

Combined with duality and spectators, this gives full generic closed-window concentration and the exact nonzero-index RC statement for every $q\leq N\leq3q+2$. The first new uniformly missing degree is $p=q+1$ at $N=3q+3$. Thus an investigation still aimed at the old first boundary $p=q,N=3q+1$ would pursue a solved upstream target.

| Odd interaction order | Full RC coverage accepted upstream | First uncovered dimension |
| --- | --- | --- |
| $q=3$ | Every $N\geq3$ | None |
| $q=5$ | $5\leq N\leq41$ and $N=43,45,47,49,51,53,55$ | $42$ |
| $q=7$ | $7\leq N\leq39$ and $N=41$ | $40$ |
| $q=9$ | $9\leq N\leq31$ and $N=33,35,37,39,41,43$ | $32$ |
| $q\geq11$ | Every $q\leq N\leq3q+2$ | $3q+3$ |

For example the first uniformly uncovered pair is $(q,N)=(11,36)$, whose missing low cohomology is $H_C^{12}$. The full universal objective requires substantially more than this first next-boundary case.

## Decisive mechanism

The complete [balanced-tensor proof](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/critical-balanced-tensor-excludes-square-zero-incidence.md) was read. Let $A=\Lambda^q\mathbb C^{3q}$ and $\tau(a,b,c)=\operatorname{top}(abc)$. Its Hermitian contraction Gram is exactly the positive scalar $\frac12\binom{2q}{q}$ times the identity. For a dominating incidence of nonzero square-zero actual critical operators, its full image tangent $T$ and multiplication kernel $L$ satisfy

$$
T\subset L,\qquad \tau(T,L,L)=0,\qquad \tau(T,T,A)=0.
$$

Assigning weights $-1,0,1$ on $T,L/T,A/L$ and using the scalar Gram gives $\dim T\leq\operatorname{codim}L=s$. Dominance and the positive-dimensional scaling fiber give $\dim T\geq s+d>s$. This excludes the entire generic critical square-zero cone, with no rank-stratum classification. The upper local-algebra socle projection supplies a nonzero such square-zero element if $H_C^q$ survives at $3q+1$, giving the contradiction. The [consequence note](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/degree-q-vanishing-full-rc-through-3q-plus-two.md) spells out propagation and the exact parameter table.

The source reports one focused independent check of the central argument and its generic quantifiers. It does not claim a whole-project audit. Later results retain exploratory proof status unless individually specified otherwise.

## Strongest next-boundary restriction

Result 153 and its [sharp primitive-rank strengthening](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-quadratic-star-sharp-primitive-rank.md) prove, for odd $q\geq7$ and $n\geq3q+2$, on one full coefficient open chosen before $\alpha$, that every $\alpha\in\Lambda^{q+1}W$ outside $\beta W$ has

$$
\operatorname{codim}\{\gamma\in\Lambda^{q-1}W:\alpha\gamma\in\beta\Lambda^qW\}
\geq\binom{n-2q+2}{2}.
$$

No cycle hypothesis on $\alpha$ is needed. At the odd wall $n=3q+2$, the lower bound is $R_q=\binom{q+4}{2}$. The resulting one-variable cone estimate is

$$
h_{q+1}(n+1)\leq\max\left(0,h_{q+1}(n)-\binom{n-2q+2}{2}\right).
$$

Consequently any single actual wall coefficient on $3q+2$ variables with raw degree-$(q+1)$ multiplication corank at most

$$
3q+2+R_q=\frac{q^2+13q+16}{2}
$$

would settle the next pair and its one-spectator neighbor. At $q=11$ this permits raw corank $140$, or wall cohomology dimension $105$. Earlier thresholds were only $60$ and $25$, respectively. Upstream constructs no witness meeting the new bound in the uncovered range.

Result 154 gives the matching secondary bound $R_q$ for coefficient degree $q-2$ on the even seed $3q+1$. Two actual primary pairings whose common kernel has dimension at most $R_q$ can be completed by the shared physical secondary coefficient. The numerical common-kernel allowances are $55,78,105$ at $q=7,9,11$. No such pair is supplied in the uncovered cases.

The proof reconstructs actual division primitives on quadratic stars, using degree-five injection on a general quotient. Its central elementary lemma is sharp: for a two-form $\omega$ of rank at least ten and a nonzero cubic class modulo $\omega W$, the induced multiplication rank is at least $\binom{\dim W-3}{2}-1$. Reconstruction extends across divisors because a pole would force an overly large bivector space to share a vector annihilator. This mechanism uses full actual primitives, not freely assigned local sections.

## Concrete construction gap

There are two sizable finite construction projects, neither of which improves the accepted parameter table:

* The old quintic six-variable recurrence has a physical remainder of dimension at most $46,795$; its needed final corank is $17$. A shared-quintic chain map has source dimension at most $7,450$ and target dimension $7,644$, but injection is unproved. The two remaining slots give an explicit map of dimensions $11,319\to12,838$ involving two actual quadratic coefficients on a quotient. A smaller chain dimension than target is only a capacity check.
* The nonic common-pair construction has one compatible physical nondegenerate restriction of dimension $9,641,614$. Many unselected high, middle, and low directions remain. A separately proved $4,536$-column scalar witness has not been placed on its special shared-coefficient slice, and its rank cannot be added without proving compatibility.

The complete septic positive-$U$ family attains raw corank $39$ on $23$ variables; an additional physical Schur repair supplies the strong corank-$23$ witness. Strong septic $23$ was already inherited, so these are new constructions of an existing result. Strong septic $27$ remains open.

## Failed route with continuing relevance

* A direct transport of the successful balanced-three-tensor argument fails at higher physical degree. The [unequal-slot calculation](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/higher-degree-balanced-incidence-slope-barrier.md) has two distinct balance constants and only gives $t\leq3s$ at $p=q+1$. Incoming boundaries themselves produce dominating literal square-zero incidence. Since $p$ is even, differentiating $a\,da=0$ does not force tangent products to vanish. A proof must remove incoming boundaries and control the remaining curvature or obtain genuinely new support identities.
* The [intrinsic mixed-cycle tensor](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-intrinsic-mixed-cycle-tensor.md) descends to an alternating map on $\Lambda^2H$, but its exact representative-lifting criterion has a smaller denominator depending on the representative. Its strongest current Gram inequality retains an uncontrolled mixed-obstruction rank. It does not provide a canonical flat connection or a contradiction for one-dimensional cohomology.
* Independent higher-$q$ block sums necessarily violate fixed RC; direct Künneth blocks are useful only for lower-degree gap seeds. Higher matrix traces, symplectic padding, full auxiliary symplectic invariance, sparse contact lifts, and several Pfaffian/Clifford coefficient families have exact permanent classes in the ranges stated by their notes.
* Full noncommutative rank and subspace expansion do not imply scalar injectivity. The actual repeated scalar coefficient structure is essential.
* The full double-star invariant graph family has an exponential critical cohomology obstruction, at least $71$ for $q=11$. The former target $d=q$ is impossible in that family. Merely improving ranks relative to a bad member does not supply the absolute small-corank witness.

## Candidate advance

The most direct theoretical next step is to improve the quadratic-star mechanism to higher coefficient stars or to exploit the nonzero corrected form's extra cycle structure in the final multiplication lower bound. Higher-star compatibility has parity and incoming-boundary issues; it cannot be obtained by replacing the symplectic two-form with an odd form and assuming literal injectivity.

The relaxed action bound changes the exact contact target. For a critical coefficient on $3q$ variables with $d=h_\beta^q$, the contact extension has wall cohomology $2d+\operatorname{corank}N_\theta$ under the reduction's stated lower-degree hypotheses. At $q=11$ the upstream requirement is therefore $2d+\operatorname{corank}N_\theta\leq105$, rather than the previous allowance $25$. The exact reduction is [upstream result 95](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/output/RESULT.md#95-the-critical-next-degree-pencil-has-an-exact-smaller-target-and-a-primitive-constraint).

The old $K_7$-minus-five-cycle lower bound $d\geq43$ must not be mistaken for an admissible range $43\leq d\leq51$. This graph is isomorphic to $K_2$ joined to $C_5$, and its invariant coefficient family is contained in the full double-star family. The newer $d\geq71$ obstruction therefore applies to it as well, forcing at least $142$ wall classes, above the upstream allowance $105$. This eliminates that apparent opportunity under the pinned upstream bound without a new rank computation. The accompanying [graph reassessment](graph-threshold-reassessment.md) records the exact containment and threshold calculation.

The current unit is developing a stronger higher-star reconstruction that could raise the allowance and change this comparison. That new derivation is outside the pinned upstream evidence summarized here; graph exclusions depending on $105$ must be reconsidered if the stronger bound is proved.

A subsequent exact current-unit character count strengthens both original graph obstructions without computing a multiplication rank. The full root-torus $K_2\mathbin{\mathrm{join}}C_5$ family has $462$ positive source deficits, forcing $d\geq463$; the $K_6$-plus-parallel-edge family has $86$, forcing $d\geq87$. Thus neither meets the upstream threshold. The former is also excluded under the prospective cubic-star wall allowance $560$. The enlarged double-star family is a different, larger coefficient space, so its weaker known bound $d\geq71$ remains compatible with that prospective allowance. The [graph reassessment](graph-threshold-reassessment.md) gives the reproducible integer census, parity and incoming correction, and the remaining resource obstacle.

The other focused possibility is a quotient-balanced identity using the intrinsic mixed tensor and exact incoming correction, because the original scalar-Gram proof is already sufficient once the missing tangent vanishing can be replaced. The explicit slope and curvature obstructions above should be retained as constraints, not repeated as unqualified proposed proofs.
