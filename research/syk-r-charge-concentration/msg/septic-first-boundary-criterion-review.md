# Review of the septic first-boundary criterion

Date: 2026-10-06. Reviewer: `/root/upstream_map/septic_criterion_review`.

**Verdict: PASS as a sufficient conditional criterion.** A genuine nonzero minor with at most 30 omitted vertices in the actual dimension-23 septic middle matrix would prove GCW, hence RC, in dimension 24. The reviewed note supplies no such minor or endpoint bound, so it does not enlarge the accepted concentration range.

Reviewed source: [septic-first-boundary-criterion.md](septic-first-boundary-criterion.md), SHA-256 `551ef34cc08513323ed27973d4d4aa399fc10b3b10093708bf70bd24691444e8`. Lacia read the complete source and the complete [upstream top-domain theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md), whose SHA-256 is `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5`, together with its [source-bound review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md). This review checks the specialization and certificate implication; it uses the accepted theorem and accepted GCW22/23 inputs without rerunning their proofs or any old numerical certificate.

## Hypothesis check

With $q=7$, $p=8$, and $N=23$, the upstream variables are $t=6$, $r=7$, and $m=1$. The numerical conditions are $23\ge16$ and $7\ge4$, both satisfied.

The accepted GCW23 statement in [RESULTS item 147](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) has allowed support $[8,15]$, hence gives $H_B^7=0$ on a nonempty full coefficient open. This is the global hypothesis needed for uniqueness of the partial map. The same item proves GCW22, whose allowed integer support is $[8,14]$.

Fix one quotient line $v_0$. The restriction $\Lambda^7\mathbb C^{23}\to\Lambda^7(\mathbb C^{23}/\mathbb Cv_0)$ is surjective, so the inverse image of the GCW22 open is nonempty and open. For each $B$ there, cohomology vanishing is open in the line parameter, so
\[
W_B=\{[v]:H_{B\bmod v}^7=0\}
\]
contains $[v_0]$ and is a nonempty, hence dense, open subset of $\mathbb P^{22}$. No codimension bound on its complement is required. This verifies the generic-quotient hypothesis without asserting exactness on every line.

The boundary-resolution hypothesis involves $r-aq$ only for $a=1$, hence only degree zero. It is precisely $H_{B\bmod v}^0=0$, equivalent to $B\bmod v\ne0$. For a fixed line, the bad coefficient subspace has dimension $\binom{22}{6}=74613$ and codimension $\binom{22}{7}=170544$ inside the $245157$-dimensional coefficient space. The projective line incidence has dimension at most $74613+22$, so its closed coefficient image has codimension at least $170522>0$. Consequently a nonempty full coefficient open avoids every factor line. On that open, the boundary-resolution set can be all of $\mathbb P^{22}$, satisfying the required codimension cutoff $m+3=4$.

The independent historical-interface arithmetic is also correct: $a=0$, $d_0=8$, $\delta_0=\binom87=8$, and the fourteen-step shadow value is $\binom{22}{7}=170544$. The direct line-incidence argument already proves the needed condition and does not depend on this propagation.

These opens, the GCW23 open, and the open of minimal $h_8(23)$ intersect because the full affine coefficient space is irreducible. Thus every hypothesis applies to the same generic $B$.

## Cone consequence

The accepted theorem gives coefficient-action rank at least seven for every nonzero class of $H_B^8$, with actual target $H_B^{14}$. If $h=\dim H_B^8$, the incidence of a nonzero projective class killed by a six-form has dimension at most $\dim\Lambda^6V+h-1-7$. Generic fiber dimension therefore gives a kernel of dimension at most $\max(0,h-7)$. With $H_B^7=0$, the literal cone sequence for $F=B+za_6$ identifies this kernel with $H_F^8$, proving
\[
h_8(24)\le\max(0,h_8(23)-7).
\]

All lower groups through degree seven remain zero by the same cone sequence. If $h_8(23)\le7$, degree eight also vanishes, and duality removes degrees sixteen through twenty-four. Hence the support is contained in $[9,15]$, exactly the required integer GCW24 window. Here “within the required window” means containment; the criterion makes no additional assertion of nonvanishing in every interior degree.

## Certificate translation

The actual middle map is $B:\Lambda^8V\to\Lambda^{15}V$, a square map of dimension $\binom{23}{8}=490314$. A nonzero minor of size $490314-s$ at one legal coefficient proves a nonempty full coefficient open with middle rank at least $490314-s$.

On a separate nonempty full coefficient open, $H_B^1=0$ and the incoming map $B:\Lambda^1V\to\Lambda^8V$ has rank 23. The two opens intersect; no incoming-rank condition is needed at the coefficient used to certify the minor. On their intersection, square-zero multiplication ensures that the incoming image is inside the outgoing kernel, and
\[
h_8(23)=490314-r_8-r_1\le s-23.
\]

Thus $s\le30$ gives $h_8(23)\le7$ and GCW24. In particular, the borderline target is a nonzero minor of size $490284$. The principal-minor formulation is sufficient; any genuine minor of this size would give the same rank implication. A structural matching alone or a deficient modular rank does not prove the required nonvanishing for the shared exterior coefficients.

No correction to the reviewed numerical criterion is required. The separate first-boundary rank-$q+1$ theorem cannot be substituted here because this application has $p=q+1$, not $p=q$.

No input file was edited, no old certificate was rerun, and no commit was made.
