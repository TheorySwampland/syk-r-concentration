# Kernel geometry progress

Date: 2026-10-06. Scope: V has dimension 3q, q ≥ 3 is odd, and the endpoint multiplication is the alternating pencil \(B:\Lambda^qV\to\Lambda^{2q}V\). This note derives a uniform necessary rank-jump condition for a lower-singular point in a square-zero endpoint kernel. It does not prove generic complete kernel regularity or add an RC parameter.

The sources [Regular kernel cone](../work/regular-kernel-cone.md), [Semistable lower kernel](../work/semistable-lower-kernel.md), and [Kernel leaf regularity test](kernel-leaf-regularity-test.md) were read in full. The last source already gives an actual cubic counterexample to deriving complete leaf regularity from maximal endpoint rank and the lower gap alone, despite the square-zero kernel consequence. Thus an argument using only those pointwise hypotheses cannot prove the desired generic assertion without an additional genericity mechanism.

## Shadow jump theorem

Let \(K=\operatorname{Ann}^q(B)\), put \(k=\dim K\), and assume

\[
K\wedge K=0.
\]

Fix t with 1 ≤ t < q and assume multiplication by B is injective on \(\Lambda^tV\). If a nonzero \(\alpha\in K\) has a nonzero lower annihilator \(\eta\in\Lambda^tV\), so \(\alpha\eta=0\), then

\[
\boxed{\dim\operatorname{Ann}^q(\alpha)-k
\ \ge
\operatorname{rank}\bigl((B\eta)\wedge-:\Lambda^{q-t}V\to\Lambda^{2q}V\bigr)
\ \ge\ \binom{2q-t}{q-t}.}
\tag{1}
\]

There is also the independent absolute bound

\[
\boxed{\dim\operatorname{Ann}^q(\alpha)
\ge\binom{3q-t}{q-t}.}
\tag{2}
\]

In particular a failure of injectivity on \(\Lambda^{q-1}V\) forces

\[
\dim\operatorname{Ann}^q(\alpha)
\ge\max\{k+q+1,\,2q+1\}.
\tag{3}
\]

The endpoint matrix is alternating, so its kernel dimensions all have the parity of \(\binom{3q}{q}\). Thus the right side of (3), or the analogous general-t bound, may be rounded up to that parity. Formula (1) is stronger than simply observing that every lower-singular form has a large absolute endpoint kernel: it measures the jump relative to the actual leaf kernel containing B.

## Proof

Set

\[
U=\eta\wedge\Lambda^{q-t}V\subseteq\Lambda^qV.
\]

Since \(\alpha\eta=0\), we have \(U\subseteq\operatorname{Ann}^q(\alpha)\). The square-zero hypothesis gives \(K\subseteq\operatorname{Ann}^q(\alpha)\) as well. Restriction of multiplication by B to U has kernel exactly \(U\cap K\) and image

\[
B U=(B\eta)\wedge\Lambda^{q-t}V.
\]

Consequently

\[
\begin{aligned}
\dim\operatorname{Ann}^q(\alpha)
&\ge\dim(K+U)\\
&=k+\dim U-\dim(U\cap K)\\
&=k+\dim(BU).
\end{aligned}
\tag{4}
\]

Injectivity of B on degree t ensures \(B\eta\ne0\).

For completeness, every nonzero d-form \(\omega\) on an n-dimensional space satisfies the elementary exterior-shadow bound

\[
\operatorname{rank}(\omega\wedge-:\Lambda^r\to\Lambda^{d+r})
\ge\binom{n-d}{r}.
\tag{5}
\]

Choose a nonzero coefficient of \(\omega\) on a d-set S. For each r-set T disjoint from S, take the source e_T and the target row e_(S∪T). In the square submatrix indexed by these T, an entry in row S ∪ T and column T' can be nonzero only if T' ⊆ S ∪ T. Since T' is disjoint from S and has size r, this forces T'=T. The diagonal is the chosen coefficient, up to nonzero signs. Hence that submatrix is nonsingular. No monomial degeneration or genericity is needed.

Apply (5) to \(\omega=B\eta\), whose degree is q+t, to obtain the last inequality in (1) from (4). Apply (5) instead to \(\omega=\eta\) and use \(U\subseteq\operatorname{Ann}^q(\alpha)\) to obtain (2).

## Whole-annihilator version

The argument retains the entire lower annihilator rather than just one element. If

\[
A_t=\operatorname{Ann}^t(\alpha),
\]

then

\[
\dim\operatorname{Ann}^q(\alpha)-k
\ge\dim\bigl(B A_t\wedge\Lambda^{q-t}V\bigr).
\tag{6}
\]

Because multiplication by B is injective on \(A_t\), its image \(BA_t\) has dimension \(\dim A_t\). Any independently justified shadow estimate for that actual subspace improves (6). It is not legitimate to replace \(BA_t\) by a generic subspace of the same dimension.

## Incidence consequence and remaining gap

At a globally maximal-rank B, the accepted tangent identity supplies \(K^2=0\). Intersecting with the known degree-(q−1) injection open therefore makes (3) a necessary condition for every bad point on its kernel leaf. Such a point cannot lie on a rank-jump stratum of jump less than q+1.

This does not finish the proper-incidence argument in the regular-kernel source. If the generic endpoint kernel dimension is k and a reachable stratum has jump j, its kernel dimension is s=k+j. The previously accepted lower bound on its codimension, j+1, is still k−1 below the sufficient bound s. Raising the minimum possible j leaves that deficit unchanged. A new estimate must exploit the structured subspace \(BA_t\Lambda^{q-t}\), an extra conormal direction, or a stronger dimension bound on the reachable lower-singular locus. None has been established here.

Pairwise wedge-zero classification alone is particularly weak if k=2: every plane \(\langle B,\alpha\rangle\) with Bα=0 already squares to zero, because odd forms square to zero. For larger k the condition is stronger, but the actual cubic counterexample cited above shows that it still does not by itself exclude lower-singular members. Conversely, for q ≥ 5, the nondegenerate three-volume family from the semistable source has many bad annihilators but is already excluded from a generic kernel by its orbit-incidence count; it supplies no generic obstruction.

The relative shadow proof was independently recovered by a delegated incidence investigation. An uninvolved review of this written note has not yet been requested, and no claim of literature novelty is made. A targeted upstream search found many lower-kernel shadow bounds and reachable-jump statements but no exact match to (1); this is a bounded overlap check, not an exhaustive search.

## Global codimension cutoff

The root suggested combining (1) with the accepted exterior-product-density estimate for the full lower-noninjective locus

\[
\Delta=\{[\alpha]\in\mathbb P(\Lambda^qV):\operatorname{Ann}^{q-1}(\alpha)\ne0\}.
\]

The fixed-quotient calculation in the upstream [uniform line-quotient filter](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-uniform-line-quotient-filter.md), Section 1, gives at dimension 3q

\[
\operatorname{codim}\Delta\ge
\delta_q:=\frac12\binom{2q}{q}+1.
\tag{7}
\]

For each endpoint kernel dimension s, its lower-bad stratum \(\Delta_s\) inherits the same upper dimension bound \(\dim\Delta_s\le M-1-\delta_q\), where \(M=\binom{3q}{q}\). The incidence of pairs \((B,[\alpha])\) with \([\alpha]\in\Delta_s\) and Bα=0 has affine B-fibers of dimension exactly s. Hence its total dimension is at most

\[
M-1-\delta_q+s.
\]

It follows that a generic B has no lower-bad kernel member with

\[
\boxed{s\le\delta_q.}
\tag{8}
\]

There are finitely many possible s, so this excludes all these strata on one common nonempty open set. For a generic B also satisfying maximal endpoint rank and the lower gap, any remaining bad leaf member must therefore satisfy

\[
s\ge\max\{\delta_q+1,\ k+q+1,\ 2q+1\},
\tag{9}
\]

again with the parity restriction. The new numerical contribution is the global codimension cutoff; the relative shadow condition restricts the geometry even when its numerical bound is weaker.

Condition \(k<\delta_q\) alone does not prove complete regularity. The fiber over a bad \(\alpha\) has dimension s = \(\dim\operatorname{Ann}^q(\alpha)\), not the generic dimension k. Large-jump strata can consequently evade (8). Combining (7) with the accepted reachable-jump bound gives only

\[
\operatorname{codim}\Delta_s^{\mathrm{reach}}
\ge\max\{\delta_q,\ s-k+1\}.
\]

Once s exceeds \(\delta_q\), the second term can still be k−1 below the required s. Adding these two codimension estimates is unjustified: they are not estimates on transverse conditions. Thus the global codimension does provide a genuine uniform exclusion of all moderately sized endpoint kernels, but leaves the large-jump reachable locus as a precise remaining obstruction.

## Combined conormal target

The delegated incidence route retained a more exact formulation in [Kernel incidence](kernel-incidence.md). For a lower-bad point \(\alpha\), put

\[
L=\operatorname{Ann}^q(\alpha),\quad
R=\operatorname{Ann}^{q-1}(\alpha),\quad
T=\operatorname{Ann}^{q+1}(\alpha).
\]

The middle-rank and lower-rank tangent equations together give conormal directions in

\[
L^2+RT\subseteq\Lambda^{2q}V.
\]

Showing \(\dim(L^2+RT)\ge\dim L\) on every relevant generic reachable lower-bad stratum would supply the missing incidence exclusion. When B is a maximal-rank lower-regular point in L, the known subspace BL has dimension \(\dim L-k\), so the remaining requirement is

\[
\dim\bigl((L^2+RT)/BL\bigr)\ge k.
\]

This retains the lower-rank equations instead of attempting to add unrelated codimension estimates. The delegated review checked the reduction; no uniform lower bound for the last quotient has been proved. The [separate shadow note](lower-annihilator-rank-drop.md) also records the independently recovered relative-jump argument and its exact scope.
