# Gauge saturation and primitive annihilation

Date: 2026-10-25. Author: Lacia.

Status: new uniform analytical results, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch excludes complete coefficient-shift families, identifies invariants of the actual lower-degree descent, and strengthens the primitive constraints on a common middle radical. It also proves that three proposed shortcuts cannot close the argument. No new complete RC range is claimed.

The subsequent [division continuation](continuation-20261025-division.md) proves universal cycle division in a growing coefficient-degree range, excludes whole fixed Lefschetz residual source families, and forces surviving line sources onto exponentially high-corank restricted blocks. It also improves actual principal multiplier ranks and strengthens primitive saturation at the even seed.

The [unit entry](../ENTRY.md) was reread in full. The preceding [secondary continuation](continuation-20261025-secondary.md), committed at `ff26f70`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used. Scalar binomial comparisons establish the uniform thresholds below.

## Entire coefficient shift

Let $q,r$ be odd, $3\le r\le q-2$, $N=2q+r+1$, and $g=q-r+1$. Write $E=\Lambda W$, where $\dim W=N$, and put

$$
M=\binom Nq,\qquad B=\binom Nr,\qquad A=\binom N{q+1},
\qquad R_q=\binom{2q+1}q,
\qquad \lambda=\frac BM+\frac BA<\frac12.
$$

The [coefficient-shift theorem](secondary-gauge-saturation-exclusion.md) proves

$$
\operatorname{codim}\{\zeta\in E^q:\ker(\zeta:E^r\to E^{q+r})\ne0\}
\ge\left\lceil(1-\lambda)R_q+1\right\rceil.
$$

If $(1-\lambda)R_q>\binom Ng$, then for every fixed $H\in E^{r-1}$ a nonempty full-coefficient open of $\eta$ satisfies

$$
\boxed{\qquad
\eta+H\xi:E^r\hookrightarrow E^{q+r}
\quad\text{for every }\xi\in E^g.
\qquad}
$$

The same conclusion holds on a joint open of actual $(H,\eta)$. The proof uses the full multiplication tensor, its invariant Gram slope, a uniform coefficient-slice minor, and the dimension of the entire shift incidence. It never assumes the moving source is generic.

Two explicit ranges are $r=q-4$, $N=3q-3$, $g=5$, every odd $q\ge9$; and $r=q-2$, $N=3q-1$, $g=3$, every odd $q\ge7$. In these ranges one coefficient open also works simultaneously for all symplectic powers $H=X^{(r-1)/2}$. Every fixed positive even gap $q-r$ works for sufficiently large $q$.

If $H:E^{q+1}\to E^{q+r}$ is an isomorphism, this excludes every nonzero actual pair

$$
Hd=\eta c,\qquad d=c\xi.
$$

It also excludes such a factorization after any secondary boundary change $(c,d)\mapsto(c+Hv,d+\eta v)$. No condition $\eta d=0$ is needed for this exclusion.

## Gauge-invariant descent

Specialize to $r=q-4$, $N=3q-3$. The [gauge-uniform carrier theorem](gauge-three-plane-secondary-exclusion.md) proves that for every odd $q\ge43$, one nonempty joint open of actual $(H,\eta)$ satisfies

$$
\boxed{\qquad
H^{-1}(\eta c)+\xi c\notin(S)^2
\quad\text{for all }c\ne0,\ \xi\in E^5,
\ S\in\operatorname{Gr}(3,W).
\qquad}
$$

The earlier three-plane theorem had a quantitative coefficient-codimension margin. For $q=2s+3$ this margin exceeds

$$
\frac{61}{96}\binom{2s-7}{s-5}-(18s+9)+1.
$$

For $s\ge20$ it absorbs the entire $\binom{6s+6}{5}$-dimensional shift space. Proper projective incidence and fiber-dimension semicontinuity promote the symplectic-power witness to the full actual $H$-family.

For $cd=0$, the coefficient slice

$$
\Sigma_{c,d}(\theta,\Phi)=(\theta d,\theta c-\Phi d)
$$

is conjugate by invertible triangular maps to $\Sigma_{c,d+\xi c}$. Its rank therefore depends only on $[d]\in H_c^{q+1}$. More strongly, the descent maps $J_d$ and $\mathcal S_d$, the ambiguity space $d\operatorname{Ann}(c)^q$, and the joint annihilator in degree $q$ are unchanged by this shift. Thus the whole exact descent from the preceding batch is intrinsic to the lower-degree cohomology class.

A surviving generic secondary class has no representative in any three-plane square ideal, even after the entire additional degree-five shift. This strengthens the earlier exclusion for the original output alone. It does not classify all possible surviving classes.

## Limitation of pointwise rank

The [actual low-rank construction](actual-low-jacobian-rank-obstruction.md) shows why the remaining coefficient projection is essential. For every odd $q\ge83$, with $q=2s+3$ and $N=3q-3$, take

$$
H=X^{s-1},\qquad c=aX^{s-2},\qquad \eta=-Xb,\qquad d=ab,
$$

where $a$ is a sum of two disjoint cubic volume forms and $b$ is a generic degree-$(q-2)$ form. This actual family satisfies the lower injection gap, $Hd=\eta c$, $\eta d=cd=d^2=0$, and $c\notin HW$, while

$$
\operatorname{rank}\Sigma_{c,d}<\frac12\binom N{q+1}.
$$

Consequently it meets the necessary second-variation rank threshold for every allowed radical dimension. Every secondary boundary representative avoids linear factors, three-plane square ideals, and its corresponding source-product space. This prevents a pointwise Jacobian lower bound based only on those conditions.

The construction lies in a proper exceptional coefficient locus, of codimension at least

$$
\binom Nq-\binom N{q-2}-\binom N2
\sim\frac34\binom Nq,
$$

even after varying $X$. It neither satisfies the full all-order radical Schur identities by construction nor establishes avoidance after arbitrary degree-five gauge additions. It is not a generic secondary counterexample and does not refute RC.

## Limitation of lower-degree geometry

Let $\mathcal B=\{f\in E^{q-4}:H_f^q\ne0\}$. The [Fano obstruction](lower-degree-fano-obstruction.md) proves, for every admissible $H$,

$$
HW+(A)^{q-4}\subseteq\mathcal B
\qquad(\dim A\le q-6).
$$

For odd $q\ge9$, an extension $HW+\mathbb Cc\subseteq\mathcal B$ can have every nonboundary representative free of linear factors. Moreover

$$
I(\mathcal B)\subseteq I(HW)^{q-5},
$$

so all transverse derivatives of order below $q-5$ vanish along $HW$. There are no nonzero homogeneous equations of $\mathcal B$ of degree at most $q-5$. Thus unrestricted maximality of $HW$ inside $\mathcal B$, or a low-order tangent test there, cannot prove secondary minimality. The note retains an exact mapping-cone criterion for the entire coset, with both possible cohomological defects. These linear spaces do not come with a matching actual $\eta,d$.

The [source-factor Gram calculation](source-factor-secondary-gram.md) gives another precise obstruction. Restricting the actual secondary form to sources divisible by a moving line yields a primitive Gram form. Its determinant has positive degree

$$
2\left[\binom{N-2}{q-5}-1\right]
$$

on the line parameter space, so it necessarily degenerates somewhere for every actual coefficient. For odd $q\ge15$, the existing row injection makes the extra restricted radical produce a nonzero primitive output satisfying the two retained coefficient equations. The other two equations, involving the free coefficient blocks $\alpha,\varepsilon$, remain necessary. A restricted radical is not an extra radical of the full secondary form.

## Primitive curvature and middle radical

The [primitive duality calculation](20261025-primitive-curvature-duality.md) gives exact transpose formulas for primitive multiplication on the balanced odd base and a normalized dual criterion for excluding a scalar first curvature. A nonzero scalar first curvature forces a further relation in degree at least $2q-1$ carrying a nonzero raw annihilator value. It also forces a nonlinear relation space of dimension at least $\binom{3q-2}{q-1}$ in degree $2q-2$. No upper bound in terms of the actual multiplier rank is yet available.

The [linear-annihilator descent](20261025-primitive-curvature-factor-descent.md) proves that, if $L\subseteq\operatorname{Ann}(b)^1$, every primitive and obstruction carries $\operatorname{vol}_L$ and descends exactly to the quotient by $L$. Any nonzero $L$ rules out scalar first curvature. Boundary-valued obstruction values vanish literally in degrees $q\le p<q+\dim L$ within the established range $p\le2q-2$. On the generic three-factor-exclusion open, the first obstruction vanishes when $\dim L\ge3$. Higher obstructions and the zero-linear-annihilator case remain open.

Finally, on the accepted even seed $N=3q+1$, the [primitive-annihilation theorem](seed-radical-primitive-annihilation-20261025.md) constrains the raw common radical of all middle multipliers. For every representative $a$ in that radical and every $A\in E^{q-1}$, a primitive

$$
\beta P_a(A)=aA
$$

satisfies the literal additional identity

$$
\boxed{\qquad aP_a(A)=0.\qquad}
$$

The proof differentiates both the actual primitive equation and the radical square-zero relation in the full coefficient space. It retains the incoming line $\mathbb C\beta$, proves mixed polarization, and is invariant under $a\mapsto a+\beta v$. In particular,

$$
r_{q-1}(a)+r_q(a)\le\binom Nq-1,
\qquad
\beta^{-1}(aE^{q-1})\subseteq\operatorname{Ann}(a)^q.
$$

The common radical is not yet proved to vanish, so neither a joint middle injection nor unconditional propagation follows.

## Next target

The remaining secondary problem is the projection to full actual coefficients of low-Jacobian-rank lower-degree cohomology classes that avoid the entire gauge carrier cone. The exceptional construction shows that pointwise rank bounds alone are insufficient. The source-factor branch must retain the free $\alpha,\varepsilon$ equations; lower-degree bad-space geometry alone cannot replace them. On the principal-column and propagation sides, nonlinear primitive relations and the new annihilator-valued division identity provide additional actual constraints, but neither yet supplies the required multiplier-rank theorem. These are still parts of the full all-$q$, all-$N$ RC objective.
