# Research result

Updated 2026-10-20. The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) is **neither proved nor refuted**. The universal quantifiers over odd $q\ge3$, all $N\ge q$, and the full complex coefficient spaces remain the objective.

This unit has read [ENTRY.md](../ENTRY.md) in full and integrated the specified prior research. Its main new result is a higher-degree coefficient-action bound, with a stronger range at the next concentration wall. Two exact character counts exclude or constrain possible graph witnesses. Complete derivations and executable records are linked below. The new results have been read for integration but have not received a separate independent mathematical review; they remain awaiting review.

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

holds under the weaker condition

\[
q\ge
\max\left\{3r+1,\left\lceil\frac{r^2+r-3}{2}\right\rceil\right\},
\qquad q,r\ \text{odd},\quad r\ge3.
\tag{4}
\]

The [range improvement](../work/averaged-matching-star-range.md) replaces greedy matching by an average over disjoint supports. An arbitrary codimension-$c$ subspace of $\Lambda^rU$ contains a degree-$(r+1)$-exact coefficient when $\dim U\ge r(r+2)$ and $(r+2)c<\binom{\dim U}{r}$. Explicit inequalities show that this applies to every $c<S_r(q)$ in (4), while preserving the quotient injection and extension requirements.

| $q$ | Applicable $r$ | New primary and secondary bound | Sufficient raw wall corank |
| ---: | ---: | ---: | ---: |
| 11 | 3 | 560 | 595 |
| 17 | 5 | 42,504 | 42,557 |
| 27 | 7 | 8,347,680 | 8,347,763 |

At $q=11$, the previous primary and secondary bound was $105$, and its raw corank target was $140$. The new bounds enlarge these targets to $560$ and $595$.

Specifically, one actual coefficient on $3q+2$ variables with degree-$(q+1)$ multiplication corank at most $(3q+2)+S_r(q)$ would imply generic vanishing at $3q+3$. Its rank open intersects the full coefficient open of the action theorem, where the incoming space has dimension exactly $3q+2$. Alternatively, an actual common primary kernel of dimension at most $S_r(q)$ on the even seed can be removed by a secondary coefficient.

Neither required witness has been constructed. A lower bound on the action of every individual class does not supply the missing upper bound on the number of classes.

## Graph obstruction

Two new exact character censuses concern critical eleven-forms on 33 variables. They count complete exterior character spaces, without constructing or sampling multiplication matrices.

| Full root-torus invariant coefficient family | Positive character deficit | Forced $d=\dim H_\beta^{11}$ | Forced raw corank of $\beta+xy\theta$ |
| --- | ---: | ---: | ---: |
| $K_2\mathbin{\mathrm{join}}C_5\cong K_7-C_5$ | 462 | $d\ge463$ | At least 928 |
| $K_6$ with one additional parallel edge | 86 | $d\ge87$ | At least 176 |

All positive deficits occur outside the trivial character, so the incoming line removes none of them. Alternating parity supplies the displayed odd lower bounds for $d$. The raw kernels contain $x\ker\beta\oplus y\ker\beta$ for every $\theta$, without a lower-exactness assumption.

The first family therefore cannot meet the new raw target 595. The second misses the older target 140 but remains compatible with 595. The enlarged residual double-star invariant family is distinct from the full root-torus family; only its inherited lower bound $d\ge71$ is used. No upper bound for either remaining candidate is established.

The [derivation and resource assessment](../work/graph-threshold-reassessment.md), [C++ source](../work/graph-root-character-census.cpp), [cycle-graph record](../work/graph-root-character-census.json), and [parallel-edge record](../work/graph-parallel-character-census.json) preserve the calculation. Both censuses recover the exact exterior dimensions $\binom{32}{11}=129024480$ and $\binom{32}{10}=64512240$. They require small character arrays, not a large physical rank computation.

On a critical injection locus, the relevant graph construction has wall cohomology $2d+e$, where $e$ is the corank of its actual endpoint pairing. The new sufficient condition is $2d+e\le560$. The enlarged double-star family's contact reduction still leaves a zero-character matrix of size 43,230; the parallel-edge family leaves size 95,142. No such matrix was allocated or rank-tested. A further analytic decomposition is needed before committing to a large computation.

## Other retained result

The [structural route](../work/structural-route.md) gives an exact two-variable cone criterion and proves that the restricted ansatz $C+xyB$ always fails at the cubic parameter $(N,q)=(8,3)$. It also gives a reproducible quintic mixed-product certificate: an $1820\times1820$ matrix has rank 1804 over $\mathbb F_{32003}$. This supplies an alternative construction for the already covered pair $(18,5)$. Its sufficient mixed-annihilator condition is dimensionally impossible for $q\ge7$, so that condition cannot prove uniform RC.

The [obstruction route](../work/obstruction-route.md) finds no generic counterexample. It shows why the immediate parity constraints agree with RC and constructs a relative-invariant polynomial whose nonvanishing is equivalent to the stronger odd-wall endpoint vanishing. The polynomial's degree is $\binom{3q+2}{q+1}-3(3q+2)$; its nonvanishing is unproved in general. Generic stabilizer information rules out a particular nonabelian symmetry mechanism but does not determine the cohomology.

## Continuation

The most direct missing input remains an upper bound or actual witness matching (3). The enlarged double-star family and the parallel-edge family are not excluded by the new action bound, but their endpoint pairing must be controlled along with critical cohomology. A useful next step is a structural reduction of those shared-coefficient pairings, with a total residual bound; dimension compatibility alone is insufficient.

The higher-star argument also suggests improving the existence theorem for an exact odd coefficient in an arbitrary large linear subspace. That could permit larger star degree at fixed $q$, but still needs a construction or upper-bound mechanism to turn action rank into concentration.

All source inputs and the older research unit were left unchanged. The full RC objective remains active and unresolved.
