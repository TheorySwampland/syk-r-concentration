# Kernel geometry review

## Verdict

Accept the relative shadow theorem, its whole-annihilator version, the global codimension cutoff, and the combined conormal reduction in their stated scope. The result is a uniform necessary condition for a bad member of a generic endpoint kernel. It proves neither complete kernel regularity nor a new RC parameter.

Reviewed source: [kernel geometry progress](kernel-geometry-progress.md), SHA-256 `4af171de2d49057762cec41a2da8928fb816aa596f9673d75f2c8841b5e38fbd`. The reviewer did not participate in the derivation. One contextual scope correction was requested during the full-source review: the three-volume orbit-exclusion example must retain its source's $q\geq5$ hypothesis. The author inserted that qualification, and the complete revised source was reread. The theorem and its proof were unchanged. The earlier hash was `76bc2c94a6f964964a56a0627d31c0d6f75d23d89ab2fe10ad351908c2769c58`.

Typography update: the full mathematical review bound source hash `aad7b361df2abc0a317c3a4f188a3ac71cb3097cd72648fcb62c9fac4003ea9a`. Root subsequently removed the redundant trailing TeX control-space after `\ge` on line 19. Restoring that one line in the current bytes recovers the exact previously reviewed hash, confirming that this is the only source change. The verdict carries forward to the main binding above without repeating the mathematical audit.

The full [kernel incidence](kernel-incidence.md) and [lower-annihilator rank-drop](lower-annihilator-rank-drop.md) notes were read to check the supporting reductions. The accepted [uniform line-quotient filter](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-uniform-line-quotient-filter.md) and its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-uniform-line-quotient-filter-independent-review.md) were read in full for the unrestricted codimension input. Its acceptance is recorded in upstream RESULTS item 51. The earlier accepted relative-jump and small-product statements were inspected at their stated scope; no prior certificate or numerical calculation was replayed. This is not a new full-source acceptance of every supplementary assertion in the supporting notes.

## Exact scope

Fix odd $q\geq3$ and $\dim V=3q$. The first theorem only assumes that the actual kernel $K=\operatorname{Ann}^q(B)$ is square-zero and that $B$ is injective in the specified lower degree $t$, with $1\leq t<q$. It does not need global maximal rank as an additional hypothesis at that stage. Global maximal rank is later used to supply square-zero of $K$.

The specialization to a degree-$(q-1)$ annihilator retains the corresponding assumption that $B$ is injective in degree $q-1$. The absolute lower bound on $\dim\operatorname{Ann}^q(\alpha)$ needs only the nonzero annihilator of $\alpha$, not a reachable $B$.

For the generic consequence, $k$ denotes the constant kernel dimension on the maximal endpoint-rank open. There is one nonempty open for each fixed $q$, on which every lower-bad kernel member satisfies the stated bound. No simultaneous open across different coefficient spaces is asserted.

## Relative shadow

Let $L=\operatorname{Ann}^q(\alpha)$ and $U=\eta\Lambda^{q-t}V$. The equation $\alpha\eta=0$ gives $U\subseteq L$. Because $\alpha\in K$ and $K^2=0$, one also has $K\subseteq L$. These are literal exterior annihilator inclusions, with no cohomology quotient or boundary subtraction.

The restriction of multiplication by $B$ to $U$ has kernel $U\cap K$. Its image is exactly $(B\eta)\Lambda^{q-t}V$, by associativity. Hence

\[
\dim L-k\geq\dim(K+U)-k
=\dim U-\dim(U\cap K)
=\dim\bigl((B\eta)\Lambda^{q-t}V\bigr).
\]

Injectivity of $B$ on $\Lambda^tV$ ensures $B\eta\neq0$. No sign convention changes this rank identity.

The elementary shadow bound is correct for every nonzero form, without choosing a generic coefficient or a leading monomial. Fix one nonzero coefficient $\omega_S$. Columns are the $r$-sets $T'\subseteq S^c$, and rows are $S\cup T$. A nonzero matrix entry requires $T'\subseteq S\cup T$; disjointness from $S$ and equal cardinality then force $T'=T$. The remaining coefficient is exactly $\omega_S$ up to a wedge sign. The selected square submatrix is therefore diagonal and nonsingular, proving the bound $\binom{n-d}{r}$. The degree choices in both applications lie within $0\leq r\leq n-d$.

Applying it to the nonzero degree-$(q+t)$ form $B\eta$ gives $\binom{2q-t}{q-t}$; applying it to the degree-$t$ form $\eta$ gives $\binom{3q-t}{q-t}$. At $t=q-1$ these become $q+1$ and $2q+1$, respectively. This proves equations (1)–(3), including all endpoints of the integer range for $t$.

The same argument with $U=A_t\Lambda^{q-t}V$, where $A_t=\operatorname{Ann}^t(\alpha)$, proves equation (6). The product denotes the span of all indicated products. Since multiplication by $B$ is injective on the whole degree-$t$ space, it is injective on $A_t$, giving $\dim BA_t=\dim A_t$. The source correctly makes no general-position assumption about this particular image subspace.

## Maximal rank and parity

The maximal-rank tangent implication has the required actual-coefficient scope. At a globally maximal point of the linear pencil, every first-order coefficient variation sends the kernel into the image. Under the perfect top pairing, the dual cokernel is the same kernel $K$, so every coefficient direction $\gamma$ obeys $[\gamma uv]_{\mathrm{top}}=0$ for $u,v\in K$. Perfect pairing between $\Lambda^qV$ and $\Lambda^{2q}V$ gives $uv=0$. Thus maximal endpoint rank supplies the exact square-zero premise used above; no smoothness of the entire rank scheme is assumed.

For a fixed odd $q$, the middle pairing $[x\alpha y]_{\mathrm{top}}$ changes sign when the degree-$q$ arguments $x,y$ are exchanged. Its rank is even. All middle nullities are therefore congruent to $M=\binom{3q}{q}$ modulo two, and their differences from $k$ are even. Rounding the stated nullity lower bounds upward to this parity is valid.

The source correctly distinguishes this necessary pointwise restriction from generic avoidance. Increasing a positive reachable jump $j$ does not change the difference between the accepted codimension bound $j+1$ and the sufficient bound $k+j$: the deficit remains $k-1$. The use of that reachable-jump statement here concerns positive jumps; equation (3) already forces $j\geq q+1$ for the relevant bad points.

## Imported global codimension

The imported calculation concerns the entire affine lower-noninjective locus at dimension $3q$, with no restriction to a preselected open or to reachable forms. For a nonzero degree-$(q-1)$ annihilator of multiplication rank $r$, the accepted density theorem bounds its projective rank stratum by $\lfloor\theta r\rfloor-1$, with

\[
\theta=\frac{3q+1}{4q+2},
\qquad r\geq R=\binom{2q+1}{q}.
\]

The affine space of annihilating degree-$q$ forms has dimension $M-r$. The resulting incidence codimension is at least

\[
r-\lfloor\theta r\rfloor+1
\geq\left\lceil(1-\theta)R\right\rceil+1
=\frac12\binom{2q}{q}+1=\delta_q.
\]

The exact identity uses $(1-\theta)R=\tfrac12\binom{2q}{q}$, and the central binomial coefficient is even. The final $+1$ comes from projectivizing the nonzero lower annihilator; it is not an additional unproved codimension gain. Projectivizing the nonzero part of the resulting affine cone preserves its codimension. Thus the main source's bound on $\Delta\subset\mathbb P(\Lambda^qV)$ uses the accepted estimate with the correct ambient dimension and without loss of a scalar dimension.

## Incidence cutoff

Stratify $\Delta$ by the actual middle nullity $s=\dim\operatorname{Ann}^q(\alpha)$. Each $\Delta_s$ is locally closed and satisfies $\dim\Delta_s\leq M-1-\delta_q$. Above a fixed projective point $[\alpha]$, the equation $B\alpha=0$ defines the whole affine vector space $\operatorname{Ann}^q(\alpha)$ of dimension exactly $s$. Its dimension is not the generic kernel dimension $k$.

The rank is constant on each such stratum, so this incidence is a kernel bundle locally and has dimension at most $M-1-\delta_q+s$. For every $s\leq\delta_q$, this is at most $M-1$, strictly below the dimension of the affine $B$-space.

The exact-nullity stratum need not itself be proper. This causes no gap: its incidence image is constructible, and its Zariski closure has dimension no larger than the incidence. Removing the closures for the finitely many $s\leq\delta_q$ gives one nonempty open set on which none of these bad points occurs. No claim that the individual rank-stratum projection is closed is required. No independent random-position assumption on the kernel leaf is used.

Intersect this open with the maximal endpoint-rank and lower-injection opens. They are nonempty opens in the same irreducible affine coefficient space. Combining the cutoff with the relative and absolute shadow bounds gives, for every remaining bad member,

\[
s\geq\max\left\{\delta_q+1,\ k+q+1,\ 2q+1\right\},
\qquad s\equiv M\pmod2.
\]

The boundary $s=\delta_q$ is excluded because its incidence still has dimension at most $M-1$. At $s=\delta_q+1$, the estimate can reach $M$ and no exclusion follows. This verifies the strict cutoff and its exact limit.

Combining the global and reachable-jump codimension bounds by taking their maximum is justified; adding them would require an extra transversality statement that is absent. The warning that $k<\delta_q$ alone does not imply regularity is therefore essential and correct.

## Combined conormal reduction

The source's final sufficient criterion also checks out. On a smooth locally closed stratum with constant middle and lower ranks, the middle kernel-to-cokernel tangent block yields the products $L^2$. For the map $\Lambda^{q-1}V\to\Lambda^{2q-1}V$, the kernel is $R$, and its dual cokernel under top pairing is $T=\operatorname{Ann}^{q+1}(\alpha)$. Its tangent block therefore yields $RT$. Thus

\[
T_\alpha S\subseteq(L^2+RT)^\perp.
\]

This gives a subspace of conormal directions; it need not equal the full conormal space. Smoothness is needed only for the chosen stratum, not for an ambient determinantal scheme.

If $\dim(L^2+RT)\geq s$ holds at general points of every relevant smooth stratum, the nonzero affine cone over each projective stratum has dimension at most $M-s$. The projective parameter has one less dimension, and its reachable $B$-fibers are nonempty open subsets of the $s$-dimensional space $L$. The incidence dimension is consequently at most $M-1$. Finite smooth stratification gives the stated sufficient generic-avoidance criterion.

For a reachable maximal-rank lower-regular $B\in L$, square-zero of its kernel gives $K\subseteq L$. The kernel of $B:L\to\Lambda^{2q}V$ is exactly $K$, so $\dim BL=s-k$. Also $B\in L$ ensures $BL\subseteq L^2$. Therefore

\[
\dim(L^2+RT)\geq s
\quad\Longleftrightarrow\quad
\dim\bigl((L^2+RT)/BL\bigr)\geq k.
\]

This is a correct reduction, not a proved lower bound on that quotient. The review does not import the general-point small-product estimate onto a smaller lower-bad locus without justification.

## Acceptance boundary

The accepted contribution is the relative jump obstruction together with the uniform exclusion, for generic $B$, of all lower-bad kernel members whose own endpoint nullity is at most $\delta_q$. The remaining possible members lie on deeper reachable strata. Their exclusion, the augmented conormal inequality, generic complete kernel regularity, and RC are all still unproved by this source.

The three-volume comparison now explicitly retains $q\geq5$; its imported orbit exclusion cannot be used at $q=3$. The cubic counterexample and quintic regular-kernel facts keep the scopes recorded in their existing reviews. The source's sentence saying an uninvolved review had not yet been requested is a historical status statement superseded by this report.

No new numerical calculation or prior certificate replay was needed. The reviewer edited only this report; the contextual source correction was made by its author.
