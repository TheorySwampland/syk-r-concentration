# Relative product mechanism progress

Date: 2026-10-06. Scope: active work on the actual first-endpoint relative product bound at $p=q$, $N=3q$. No input was modified and no commit was made. The generic maximal-rank statement is still unproved.

## Prior reduction located

The exact tangent criterion proposed in the initial map was already in the upstream [fixed endpoint coefficient-rank note](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata.md), with its [source-bound review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata-generator-gap-review.md). The earlier map has been corrected to identify this provenance.

For a principal form $C$, put $U=H_C^q$, $h=\dim U$, and
\[
\mu_\alpha:E_{q-1}\to H_C^{2q-1},\qquad a\mapsto[a\alpha],\qquad \rho=\operatorname{rank}\mu_\alpha.
\]
With $D_\alpha=\ker\mu_\alpha$, $B_\alpha=\operatorname{Ann}^{q+1}(C)\cap\operatorname{Ann}^{q+1}(\alpha)$, the target remains
\[
\dim\frac{D_\alpha B_\alpha+CE_q}{CE_q}\ge h-\rho.
\]
Equivalently its left side is the dimension of the conormal product space $\mathcal Z_\alpha\subset U^*$. The archive already establishes the tangent implication, the failure of ordinary ambient-density subtraction, the trivial generic cubic calibration $h=3,\rho=27$, and a nongeneric three-volume quintic counterexample. These have not been presented as new results.

## New actual-principal limitation

The [monomial cubic diagnostic](monomial-cubic-conormal-diagnostic.md) gives an actual principal exterior example where one coefficient acts injectively but the relative product criterion fails.

Take $V=X_3\oplus Y_6$ and $C=\operatorname{vol}_X$. Then
\[
H_C^3=(X\otimes\Lambda^2Y)\oplus(\Lambda^2X\otimes Y),\qquad h=63.
\]
A symplectic quadratic $\eta\in\Lambda^2Y$ acts injectively from $H_C^3$ to $H_C^5$, by the ambient Lefschetz maps $\Lambda^2Y\to\Lambda^4Y$ and $Y\to\Lambda^3Y$. Yet every coefficient evaluation $\mu_\alpha$ has rank at most $33$, since $\Lambda^2X$ acts trivially. The dense projective rank stratum has dimension $62$, so the strict incidence dimension inequality fails.

More precisely, for $\alpha=x_1y_1y_2$ the analytic monomial count gives
\[
\rho=14,\qquad \dim\mathcal Z_\alpha=48<63-14=49.
\]
The note gives the complete basis calculation and a fifteen-dimensional tangent kernel. Its calculation was independently checked.

This strengthens the previously recorded abstract scalar-identity illustration: the sufficient criterion is not necessary even inside actual principal exterior cohomology. This $C$ fails both the earlier lower gap and the maximal-rank hypothesis, so it is not a counterexample to the generic bound or to RC.

## New positive model with a lower gap

The [three-volume cubic proof](three-volume-cubic-relative-product-proof.md) establishes the relative product inequality for **every nonzero endpoint class** of
\[
C=\operatorname{vol}_X+\operatorname{vol}_Y+\operatorname{vol}_W,\qquad
\dim X=\dim Y=\dim W=3.
\]
The actual cohomology module is
\[
H_C=(\Lambda^1X\oplus\Lambda^2X)\otimes
     (\Lambda^1Y\oplus\Lambda^2Y)\otimes
     (\Lambda^1W\oplus\Lambda^2W).
\]
Thus $H_C^{<3}=0$, $U=H_C^3=X\otimes Y\otimes W$, and $h=27$. The degree-two coefficient action splits into three pair blocks of dimensions $9\to27$. If their ranks are $r_{ij}$ and deficits $d_{ij}=9-r_{ij}$, the proved statement is
\[
\boxed{\dim\mathcal Z_\alpha\ge d_{XY}+d_{XW}+d_{YW}=27-\rho(\alpha)
\quad\text{for every }\alpha\ne0.}
\]
For a pure tensor $\alpha$, $\rho=12$ and $\dim\mathcal Z_\alpha=20$. This is a nontrivial product-growth case: the evaluation rank alone is smaller than $h$, unlike the generic cubic calibration.

The mechanism is elementary and keeps the actual principal module:

* A pair coefficient $a\in X\otimes Y$ of matrix rank $1,2,3$ has multiplication rank $4,6,9$ on $X\otimes Y$.
* For $a\in D_{XY}$, the relative conormal space contains the dual image of $v\mapsto av$ in $G_{XY}/\operatorname{im}M_{XY}$, hence
  \[
  \dim\mathcal Z_\alpha\ge3\operatorname{rank}L_a-r_{XY}.
  \]
* A matrix-rank-two coefficient already gives enough conormal dimension for every nonpure tensor. If no pair kernel contains one, rank-one matrix-space geometry either leaves total deficit at most three or forces $\alpha=x\otimes M$. The remaining rank-three matrix $M$ has deficit pattern $(3,3,0)$, where the displayed estimate is exact enough.
* Pure tensors have a directly computed seven-dimensional conormal annihilator, giving $\dim\mathcal Z_\alpha=20$.

An independent proof check confirmed the case division, principal module, matrix ranks, and pure-tensor calculation. The separate review is [here](three-volume-cubic-relative-product-review.md).

One injective action in this model is already explicit: a rank-three coefficient in $X\otimes Y$ maps $U$ isomorphically onto $G_{XY}$. The new content is the simultaneous conormal inequality over every endpoint class, not existence of that action.

This $C$ still is not globally maximal in degree three: two pure tensor cycles can have nonzero product, violating the necessary maximal-rank identity $(\operatorname{Ann}^3C)^2=0$. Consequently the result neither transfers automatically to generic higher-$q$ forms nor enlarges RC coverage.

## Remaining generic obstacle

The positive model supplies a usable pattern: retain separate target components when estimating a conormal image, rather than subtracting the entire principal boundary space. The useful estimate there subtracts one pair rank $r_{ij}$, not the total $\rho$ or the ambient boundary dimension.

For a generic maximal-rank $q$-form, no analogous compatible decomposition or relative product lower bound has been established in this task. Replacing $C$ by three disjoint $q$-volumes cannot supply it when $q\ge5$: that model has cohomology starting in degree three and already violates the criterion by the archived dimension argument. The actual generic/maximal-rank hypothesis must remain explicit, and special degeneration evidence supplies no conclusion about it.

The next meaningful test is to obtain a decomposition or filtration of the actual generic boundary quotient whose conormal estimates retain smaller individual image spaces, or to find a counterexample satisfying the full generic/maximal-rank hypotheses. Additional unconstrained tensor sampling would not resolve that gap.
