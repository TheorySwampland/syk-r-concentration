# Small-corank primary strategy handoff

Date: 2026-10-07. Author: Lacia, `/root/generic_obstruction`. Status: a bounded exploratory assessment, not a new accepted theorem. This records why the pass stopped. It makes no endpoint, induction, or RC claim. No numerical rank trial, coefficient search, finite enumeration, certificate replay, nested contribution, source modification, aggregate edit, or commit was performed. The Markdown style skill is applied.

## Target and contribution

Use the accepted weighted convention

$$
q=2h+3,\qquad 1\le r\le h+1,\qquad s=2k,\qquad
\ell=k-h+r-2,\qquad
A=\mathbb C[t]/(t^r)\otimes\Lambda X.
$$

Assume an actual old tuple $D\in A^q$ has cohomology supported in $[\ell,\ell+q-1]$. The accepted multivector restriction theorem gives the following evaluation bound for every nonzero bottom class $a$:

$$
\operatorname{rank}\bigl(A^{q-2}\longrightarrow H_D^{\ell+q-2},
\ E\longmapsto Ea\bigr)
\ge b:=s-\ell-q+3=\ell-2r+4=k-h-r+2.
$$

Consequently the worthwhile sufficient target is an actual primary $B\in A^{q-1}$ with

$$
\dim\ker\bigl(B:H_D^\ell\longrightarrow H_D^{\ell+q-1}\bigr)\le b,
\qquad b>0.
$$

Projective incidence then chooses one actual odd coefficient $E$ injective on this kernel. Taking the other primary $C=0$ makes the secondary term zero, so the accepted complete bottom criterion closes the two-variable extension. This is an application of existing theorems, not a new result of this pass.

The incoming-aware one-variable cone identifies that kernel with $H_{D+xB}^\ell$. Thus the missing assertion is a small tied-endpoint bound for an actual principal odd complex on $s+1$ exterior variables. The pair $(D,B)$ ranges over the full coefficient space on those variables. A suitable nonempty endpoint open would intersect the pullback of any nonempty old-good open. RC alone does not control this tied endpoint.

Positivity starts at $s\ge2(h+r-1)$. For all required truncations together, $s\ge4h=2q-6$ suffices. Even a theorem establishing the target throughout this range would still need a nonempty common old-good starting open for each odd $q$, or another mechanism covering the initial range. Boundedly many auxiliary dimensions for each $q$ remain an infinite family as $q$ varies. No such all-$q$ initial family is assumed here.

## Fixed-base obstruction

The accepted cubic example is already decisive against deducing the target from good support at each fixed tuple. Let $D$ be strong on eleven variables $V$, with $\dim H_D^5=\dim H_D^6=243$, and adjoin a free spectator $z$. On the resulting good twelve-variable base, every quadratic primary splits as

$$
B=B_0+zv,\qquad B_0\in\Lambda^2V,\quad v\in V.
$$

The $B_0$ action is zero on the bottom because the strong old band has width one. The accepted all-hyperplane calculation gives rank $162$ for every nonzero vector action $v:H_D^5\to H_D^6$. Therefore every nonzero effective primary has corank $81$, while the even-base evaluation threshold above is $b=7$. The zero effective primary has corank $243$.

The separate new cubic-thirteen endpoint theorem does give a corank-one primary after deforming the actual old tuple. Thus the spectator example does not refute the moving-old target. It shows precisely why support, principal origin, vector separation, and a good fixed base are insufficient inputs for the desired estimate.

## Chain compression checked

The natural attempt to use ambient Lefschetz invertibility also leaves an unresolved rank problem. Choose a symplectic quadratic $\omega$ on $X$ and put $L=t+\omega$. The tensor-product $\mathfrak{sl}_2$ decomposition of $\mathbb C[t]/(t^r)$ and $\Lambda X$ makes

$$
B=L^{(q-1)/2}:A^\ell\xrightarrow{\sim}A^{\ell+q-1}
$$

an actual chain-space isomorphism. This is a special permitted primary family. Its chain invertibility does not establish its cohomological invertibility.

For this attempt, retain the actual quadratic sandwich

$$
T=D B^{-1}D:A^{\ell-1}\longrightarrow A^{\ell+q}.
$$

A class in the primary kernel has a representative $a$ with $Ba=D\beta$, so $a=B^{-1}D\beta$ and its cycle equation is $T\beta=0$. It is a boundary exactly when $\beta$ lies in $B A^{\ell-q}+\ker(D|_{A^{\ell-1}})$. Goodness identifies that last kernel with $D A^{\ell-q-1}$. Thus the calculation leaves the quotient

$$
\ker T\big/\bigl(B A^{\ell-q}+D A^{\ell-q-1}\bigr).
$$

This is the same actual-coefficient compression mechanism as the archived critical-primary reduction, now with the incoming spaces explicitly retained. It is an exploratory identity, not a separately reviewed addition to the accepted ledger. The evident composition-rank inequality only recovers the trivial upper bound by $\dim H_D^\ell$. It gives no bound of order $b$. Symmetry controls parity, while ordinary Lefschetz theory controls the ambient $B$; neither controls the restriction represented by $T$.

## Disposition

No nontrivial moving-old endpoint upper bound emerged. The cone gives an exact formulation and the chain compression gives a concrete operator, but neither supplies the missing generic rank estimate. This pass is stopped rather than extended into residual-degree classification or an abstract matrix-space argument. The low residual-stratum results remain valid independent partial exclusions; they do not control the dense high-residual class locus.

The next reason to reopen this route would be an independently motivated estimate for the actual tied endpoint, or a deformation identity that bounds the radical of the actual compressed operator. Merely rephrasing either rank target would not advance universal RC.

## Read source

The following complete sources were read for this pass, alongside the previously read accepted restriction and exact-criterion reviews:

* [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md), including its evaluation bound.
* [Primary-open incidence](two-variable-primary-open-incidence.md) and its complete review, including the strong-cubic all-vector rank and spectator calculation.
* [Primary deformation and weighted endpoint](two-primary-deformation-and-weighted-endpoint.md).
* [Weighted small-corank contribution](weighted-small-corank-primary-contributor.md) and its [complete review](weighted-small-corank-primary-whole-source-review.md).
* [Critical primary Lefschetz compression](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-primary-lefschetz-compression.md).
* [Quadratic-depth obstruction](two-variable-quadratic-depth-obstruction.md).
* [Finite quintic endpoint bound](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic26-six-dimensional-endpoint-bound.md), read only to compare its finite actual-perturbation mechanism, not imported as a uniform premise.
