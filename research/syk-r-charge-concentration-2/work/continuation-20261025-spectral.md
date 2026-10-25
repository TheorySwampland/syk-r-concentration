# Spectral range and secondary closure

Date: 2026-10-25. Author: Lacia.

Status: new uniform analytical results, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch extends universal cycle division to a range asymptotic to six times the odd degree, closes the quadratic secondary obstruction under a small generator-defect hypothesis, and excludes whole Lagrangian source families using the common actual coefficient. It also gives a dual-rank gap, near-minimal seed-annihilator rigidity, and an exact mixed matching model. No complete RC range is added.

The [unit entry](../ENTRY.md) was reread in full. The preceding [jet continuation](continuation-20261025-jet.md), committed at `1ed7628`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used.

The subsequent [carrier and compatible-kernel continuation](continuation-20261025-carrier.md) extends ordinary support exclusion to proportional dimension, improves the sufficient endpoint nullity to two, and extends seed rigidity through excess $q-2$. It also replaces the proposed uniform mixed spectral gap with an exact Hilbert-growth target: actual quasimodes rule out that gap, while the Pfaffian degree difference is accounted for at infinity. The corresponding vanishing problems remain open.

## Universal spectral range

For odd $q\ge7$, set $N=3q-3$, $r=2q-4$, and let $\eta$ be the universal degree-$q$ form on $W$ of dimension $N$. The [actual Fischer-Laplacian estimate](critical-matching-spectral-bound.md) proves

$$
\boxed{
\mathcal H_{m,q+1}=0\quad(0\le m<D_q),
\qquad
D_q=6q-62+\frac{182(q-1)^2+18}{q^2(q-1)}.
}
$$

Here $\mathcal H_{m,q+1}$ is universal $\eta$-cycle cohomology at coefficient degree $m$ and exterior degree $q+1$. The proof retains the symmetric coefficient factor. On its determinant-dual complex, the normal-ordered Laplacian and a pair-Casimir inequality give

$$
\Delta\ge\left[\binom rq-a_q\bigl(qm+r(N-r)\bigr)\right]I,
\qquad
a_q=\frac{\binom{r-2}{q-2}}{(q-2)(r-1)}.
$$

The mixed Casimir has a uniform lower bound from exterior Pieri and the actual dimension restriction. The pair operators share their exterior factor; their commutativity is not assumed. This extends the earlier unit's auxiliary-Casimir method to the critical exterior remainder $r=2q-4$.

For every odd $q\ge9$, the explicit threshold satisfies $D_q>q+1$. Thus the formerly open coefficient degree $q-2$, and every degree through $q+1$, now vanish. The first possible nonzero coefficient degree is at least $\lceil D_q\rceil$. At $q=7$, the earlier bound $m\le q-3$ remains stronger; a height refinement excludes all matching widths below $17$ at $m=q-2$, leaving only widths $17$ and $18$.

The [Veronese generator-layer reduction](universal-cycle-generator-layer.md) expresses the former first-open group as a quotient of two explicit Koszul-generator layers. It remains useful at that remaining endpoint, but it does not exclude either surviving width.

## Secondary coefficient consequence

Write a universal secondary pair as

$$
\eta d=0,\qquad Hd=\eta c,
\qquad
\deg_{H,\eta}d=(a,b),\quad
\deg_{H,\eta}c=(a+1,b-1),
$$

and let $\mathcal Q$ be the quotient by the forced pairs $(c,d)=(Hv,\eta v)$. Put

$$
B_q=\max\{q-2,\lceil D_q\rceil\}.
$$

Combining the spectral range with the established [exclusion of $H$-linear prolongations](secondary-linear-prolongation-exclusion.md) gives

$$
\boxed{
\mathcal Q_{a,b}\ne0
\quad\Longrightarrow\quad
a\ge2,\qquad b\ge B_q,\qquad a+b\ge B_q+2.
}
$$

Indeed, coefficientwise universal division in $\eta$ permits arbitrary polynomial dependence on $H$. If $d=\eta v$, the second equation gives $\eta(c-Hv)=0$, and generic lower-degree injection forces $c=Hv$. Thus pure cycle vanishing supplies a genuine vanishing strip of the coupled secondary module.

In particular, every extra class has total coefficient degree at least $q+4$ for odd $q\ge9$. For odd $q\ge183$, the fraction in $D_q$ is strictly between zero and $182/q<1$, so $B_q=6q-61$ and the total degree is at least $6q-59$. These are lower bounds on a possible generator, not constructions of one or proofs of all-degree vanishing.

## Small generator defect

Let $M=H_\eta$ for any actual $\eta$ on $W$ satisfying injection in degree $q-2$, and put

$$
F=M/(\Lambda W\,M^{q-1}),\qquad G=F^q.
$$

The earlier theorem makes $F$ generated in degree $q$. The [new primitive-alignment argument](secondary-small-defect-closure.md) proves

$$
\boxed{
\dim G\le q\quad\Longrightarrow\quad
F=G\text{ in degree }q,\qquad W F=0.
}
$$

The key actual shadow estimate is $\dim W[t]\ge N-d$ for every nonzero $[t]\in M^d$ with $d\le2q-4$. For vectors annihilating $[t]$, unique $\eta$-primitives satisfy the linear vector-Koszul relation, so a single boundary correction makes their full exterior product divide a representative. Duality then shows that $F^{q+1}\ne0$ requires at least $q+1$ generators. More generally,

$$
F^{q+s}\ne0\quad\Longrightarrow\quad\dim F^{q+s-1}\ge q+s
\qquad(s\ge1).
$$

For a quotient of a balanced coefficient, the exact jet description and common-radical identity remain

$$
F\cong H_\gamma/(xH_\gamma+E_VJ_x),
\qquad (R^{q+3})^*\cong F^{2q-6}.
$$

Consequently $\dim G\le q$ now removes this last common radical and, through its injective curvature map, the quadratic secondary prolongation. In particular, the previous endpoint hypothesis $d_x\le1$ gives $\dim G\le1$ and now suffices for that closure even when $G\ne0$. The endpoint-corank hypothesis itself remains unproved. No conclusion for all higher prolongations follows from this conditional quadratic closure.

## Common coefficient and Lagrangian support

Put $q=2p+5$ and fix a symplectic form $X$ on $W$, of dimension $6p+12$. At $H_0=X^p$, consider the actual secondary operator $\eta H_0^{-1}\eta$. The [common-coefficient theorem](lagrangian-common-coefficient-exclusion.md) proves, for every odd $q\ge15$, that generic actual $\eta$ satisfies

$$
\boxed{
\ker(\eta H_0^{-1}\eta)\cap\Lambda^{q-4}V=0
\quad\text{for every $X$-Lagrangian }V\subset W.
}
$$

There is no line-factor assumption on the source. For a pure source, the lowest coefficient block makes the lowest output nonzero. A higher coefficient block annihilates the entire source, so varying it leaves that output fixed and imposes an actual affine cycle equation of rank at least

$$
\binom{2p+5}{p-1}\binom{2p+1}{p-1}.
$$

This rank exceeds the full source and moving-Lagrangian parameter cost. Proper incidence promotes the result to a nonempty open of full pairs $(H,\eta)$, with $X$ fixed. The statement does not take a union over moving auxiliary forms $X$.

The same mechanism, with an actual Cartan-product nonvanishing argument for the primitive projection, excludes every pure Lagrangian even-Gram source simultaneously over all lines for odd $q\ge19$ in the power specialization. It supplies the common coefficient condition missing from the earlier large low-rank Lagrangian cone.

The [filtration extension](lagrangian-filtration-secondary-exclusion.md) also treats

$$
\mathscr F_r(V)=(V)^{q-4-r}\cap\Lambda^{q-4}W.
$$

Writing $n=3p+6$, $g=n(n+1)/2$, its exact sufficient criteria are

$$
\binom{n-r}{p+1-r}>\binom nr-1+g,
$$

$$
\binom{2p+5+r}{p-1}\binom{2p+1-r}{p-1-r}
>\sum_{h=0}^r\binom n{2p+1-h}\binom nh-1+g.
$$

They hold for every fixed $r$ and all sufficiently large $p$. For $r=1$, they hold uniformly for odd $q\ge31$. The same full-pair promotion applies with the auxiliary $X$ fixed. Arbitrary source support, or thickness growing without the displayed inequalities, remains outside this theorem.

## Dual-rank gap

For the actual even-source dual Gram form, the [normal-rank theorem](dual-gram-normal-rank-gap.md) proves, for odd $q\ge31$,

$$
\boxed{
\operatorname{rank}D_a=\binom{q+5}{4}
\quad\text{or}\quad
\operatorname{rank}D_a\ge\binom{q+5}{4}+4\binom{q+3}{3}.
}
$$

The first alternative occurs exactly on the previously classified isotropic Grassmannian. Every nonzero normal direction there has first-variation rank at least $4\binom{q+3}{3}$; formal straightening of arbitrary higher contact and a Schur complement turn that normal estimate into a global gap. The intervening underlying rank loci equal the minimum orbit. For higher rank cutoffs their minor schemes can retain a nonreduced thickening; the earlier reduced-scheme theorem concerns only the minimum cutoff.

The [Lefschetz-decomposable calculation](lefschetz-decomposable-dual-rank.md) separately gives exact ranks on every family $a=L^{p-t}\operatorname{vol}(S)$, where $\dim S=2t$ and its symplectic rank is $2r$:

$$
\operatorname{rank}D_a
=\binom{6p-4t+2r+10}{2p-2t+2r+4}
-\binom{6p-4t+2r+10}{2p-4t+2r+4}.
$$

The corresponding orbit has dimension $2t(6p+10-2t)-(2t-2r)(2t-2r-1)/2$, and the ranks strictly increase with $r$ at fixed $t$. Already a decomposable support with one symplectic pair has rank below the next highest-weight source. Highest-weight eligibility by itself therefore cannot classify intermediate rank strata. The exponentially larger ranks needed by the full source-factor problem remain uncontrolled.

## Seed annihilator rigidity

At the even seed $N=3q+1$, put $S=\binom{3q}{q-1}$. Under the explicit eventual threshold

$$
2q+4\le\frac{10^{-9}}{192q}S,
$$

the [near-minimal rigidity theorem](seed-nearminimal-annihilator-rigidity-20261025.md) proves that every nonzero raw-radical vector with $\dim\operatorname{Ann}(a)^q\le S+2$ has an actual vector factor. At dimension $S+1$ it is an incoming boundary. This does not require the full primitive derivative to vanish.

The proof combines [shadow stability](seed-nearminimal-shadow-stability-20261025.md), which gives an actual graph over a full factor space or an arbitrary hyperplane in it, with [hyperplane division rigidity](seed-hyperplane-division-rigidity-20261025.md). Small shadow excess makes the graph respect decomposable division; the tautological quotient bundle then supplies one common factor. The factor is proved for the actual subspace, rather than assumed to survive monomial degeneration. The separate [Gotzmann criterion](seed-radical-gotzmann-factor-20261025.md) handles exact minimal shadow growth in all its stated degrees.

Combining this factor theorem with the earlier affine factor locus gives

$$
\boxed{
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+3
\quad\text{for every }0\ne a\in\mathcal R_\beta.
}
$$

In particular, on the same coefficient open and under the threshold, the existence of even one line quotient with $\dim H_{\beta\bmod z}^q\le1$ forces the common radical to vanish. The existence of such a quotient is not proved. Larger annihilators and joint injectivity of two actual multipliers remain open.

## Fixed-column obstruction

For a balanced coefficient $\gamma$ on $R$ of dimension $3q-2$ and an aligned actual multiplier $D$, the [socle-curvature sequence](20261025-fixed-column-socle-curvature.md) identifies the last generator layer exactly:

$$
0\longrightarrow G_D^*
\longrightarrow\operatorname{Soc}(E/(D,\gamma))^{2q-4}
\xrightarrow{\ \sigma\ }
\operatorname{Sym}^2R^*\otimes\operatorname{Ann}_E(D)^{2q+1}.
$$

If $xw=Da_w+\gamma p_w$, then $\sigma([w])=x\gamma a_w$. The choice independence and the converse cycle correction use actual boundary alignment and the balanced inverse. For a maximal symplectic power $D$, the [quotient socle](20261025-symplectic-quotient-socle.md) contains a forced subspace of dimension $\binom{3q-2}{q-3}-1$, together with an explicit prolongation quotient. Vanishing of the entire quotient socle is therefore impossible; its curvature kernel is the relevant target.

The [Pfaffian reduction](20261025-fixed-column-pfaffian-divisor.md) gives a different conditional constraint. If the induced actual alternating bundle form has generic corank one, a nonzero $G_D$ forces a common maximal-Pfaffian divisor of degree at least $\binom{3q-3}{q}/9-2$. Neither the minimal-corank hypothesis nor absence of that divisor is established.

The [exterior presentation](20261025-linear-exterior-presentation-conormal.md) shows that $H_\gamma$ has only linear first relations. Its exterior Tor lies on two strands, and the nonlinear strand starts at homological degree two and internal degree $2q$. Consequently the restricted conormal target for the nine remaining columns is an explicit projection of those actual linear relations. The sufficient projected-rank inequality remains unproved; none of the new generator descriptions replaces that product-spanning requirement.

## Mixed matching target

The [weighted matching model](secondary-weighted-matching-complex.md) packages both actual equations into one differential. Add an odd generator $e$ of weight five and put

$$
C=\eta+eH,\qquad
C(d+ec)=\eta d+e(Hd-\eta c).
$$

Then $\mathcal Q=H_C^{q+1}$, with exactly the original forced incoming image. The determinant-dual clone construction identifies $\mathcal Q_{a,b}$ with the distinguished-sign component of a mixed matching homology on $qb+(q-5)a+2q-4$ ordinary clones and $a+1$ distinguished clones. Allowed edges contain either $q$ ordinary clones, or one distinguished clone and $q-5$ ordinary clones. Ordinary Specht width must be at most $3q-3$.

This keeps repeated coefficient edges, both coefficient families, and their differential signs. The four-term complex has zero Euler characteristic and tied middle degrees; the weighted reinterpretation alone supplies no vanishing. Saturation gives an additional strong constraint:

$$
\mathcal Q_{a,b}\ne0\quad\Longrightarrow\quad
\mathcal Q_{a+r,b+s}\ne0\qquad(r,s\ge0).
$$

Therefore a mixed spectral estimate giving vanishing at arbitrarily large $H$-degree for every fixed $\eta$-degree would imply full secondary closure. A sufficient form would be vanishing whenever $b-c_q a<D_q$ with $c_q>0$. No such estimate is presently proved. It must retain the coupled cross terms; the pure-$\eta$ bound alone does not grow in the needed direction.

## Remaining direction

The universal route now asks for a mixed estimate that exploits coefficient persistence, beyond the larger pure-cycle vanishing strip. The jet route needs an actual bound on the generator defect or endpoint nullity; the higher secondary prolongations remain separate. The source route needs support outside the excluded Lagrangian filtration, together with common-coefficient control of higher Gram strata. The seed route needs a small quotient witness or control of larger annihilators. The fixed-column route needs the actual projected relation rank inside one surjective-column kernel.

These are remaining proof obligations for the original all-$q$, all-$N$ proposition. No special coefficient family with excess cohomology has been promoted to a generic counterexample, and no complete concentration theorem is claimed.
