# Pure two-form stratum review

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_stratum_review`, uninvolved in this new derivation. Verdict: **PASS for the complete frozen source, without correction.** The pure residual-degree-two stratum is generically removable for every permitted higher-odd weighted block, assuming its nonempty old-good open. For $\delta\ge5$, the odd-coefficient conclusion holds over every fixed good old tuple and every fixed actual primary pair. For $\delta=3$, the proof uses variation of the old tuple. It proves no unrestricted mixed-action induction or new RC parameter.

## Source binding and independence

The complete new source was read at the current hash below. The unit entry and input guide, and all six complete mathematical dependencies and reviews listed below, were read during the immediately preceding whole-source audit. Those complete reads are reused; every current hash was checked unchanged. The new source supplies its rank and combinatorial proofs directly and assumes no conclusion of the former low-rank handoff or nearby table.

| Source or review, relative to `msg/` | SHA-256 |
| --- | --- |
| [Pure two-form source](pure-two-form-stratum-repair.md) | `ac5c4b56ee08217dd4efc90bde7efa410d1883c0f57308f31a993b3493c78efe` |
| [Restriction source](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` |
| [Complete restriction review](two-variable-kernel-fiber-and-restriction-review.md) | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` |
| [Mixed-incidence source](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| [Mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| [Exact weighted criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Complete criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

This reviewer did not discover, derive, draft, or developmentally check the new source. The author's named contributors are not counted as fresh reviewers. Uninvolved child `/root/mixed_stratum_review/pure_two_form_bound_check` read the entire new source and independently checked every parameter identity, raw-rank formula, symbolic inequality, endpoint, and the cancellation of the two one-dimensional corrections. It returned PASS at the same frozen hash. The present reviewer independently checked the whole source, including the coefficient-cycle geometry, cohomology quotient, both incidence arguments, and their exact quantifiers.

All verification was analytic. No numerical rank trial, matrix construction, coefficient search, finite parameter enumeration, certificate replay, source edit, input edit, aggregate edit, or commit was performed. Only this report was written for this review. The Markdown style skill was applied.

## Parameter and actual restriction

For the stated $q=2h+3\ge5$, $1\le r\le h+1$, and $s=2K$, a class in the proposed branch requires $\ell\ge2$. Otherwise $\dim L_a=\ell-2$ is impossible and the branch is empty. When $\ell\ge2$, set $k=\ell-2$ and $n=s-k$. Substitution gives exactly

$$
n=k+\delta+3,
\qquad\delta=q-2r+2=2(h-r+2)+1\ge3.
$$

Thus $\delta\ge5$ is equivalent to $r\le h$, while $\delta=3$ is equivalent to $r=h+1$. In the latter case $q=2r+1\ge5$ forces $r\ge2$. These endpoint restrictions are essential to the later retained summands and are stated correctly.

The accepted restriction theorem uses the full vector annihilator $L=L_a$ and identifies the original class with $\operatorname{vol}(L)b$, with its determinant-line factor. It also gives $H_F^{<2}=0$ for $F=D\bmod L$. In particular $F\ne0$, since otherwise the scalar class would survive in degree zero. Degrees two and three have no incoming boundary because $q\ge5$.

Consequently a pure reduced class is an actual nonzero two-form $\omega$ with the literal cycle equation $F\omega=0$. This representation and the condition of having zero scalar $t$ part are intrinsic in $A_Y=R_r\otimes\Lambda(X/L)$. Choice of lifts and volume normalization changes only the accounted-for determinant factor and projective scalar.

An additional quotient vector annihilator would lift through the accepted next-degree injection and enlarge $L_a$. Hence $\omega$ has zero vector annihilator. A rank-two form is decomposable and is killed by its two factors, so the rank is at least four. Conversely, wedge multiplication by a rank-at-least-four form is injective on vectors: the rank-four formula gives rank $n$ in degree one, and higher ranks have at least that raw rank by degeneration. There is no boundary in degree three which could alter this vector calculation.

## Odd image and exact incoming loss

The reduced odd coefficient target has total degree $q$. Every element of $\omega A_Y^{q-2}$ is an $F$-cycle because $F\omega=0$. The only incoming source is $A_Y^0=\mathbb C$, whose image is the nonzero line $\mathbb CF$. Thus the exact image dimension is

$$
R_\omega(q-2)-\dim\bigl(\omega A_Y^{q-2}\cap\mathbb CF\bigr)
\ge R_\omega(q-2)-1.
$$

No assertion that the intersection always has dimension one is needed. The loss can be zero.

For the original target, use the restriction theorem's next-degree injection with $j=\ell+q-3$. Since $k=\ell-2$, its reduced degree is $j+1-k=q$, giving precisely

$$
\det L\otimes H_F^q\hookrightarrow H_D^{\ell+q-2}.
$$

Actual coefficient restriction $A^{q-2}\to A_Y^{q-2}$ is surjective, and any coefficient term containing a vector of $L$ kills its volume. This proves equality of the reduced and original odd evaluation ranks, up to irrelevant common multiplication signs. In particular, no additional incoming image in the original high-degree group can lower the count. This checks source (3)--(4) as actual cohomology statements.

## Rank-four formula and symbolic bound

On a four-dimensional symplectic support, multiplication by $\omega_4$ has ranks $1,4,1$ from exterior degrees $0,1,2$ and rank zero from higher degrees. Tensoring with the exterior algebra on the complement gives

$$
r_4(p)=\binom{n-4}{p}+4\binom{n-4}{p-1}+\binom{n-4}{p-2},
$$

with zero for out-of-range binomial coefficients. Its generating polynomial is $(1+z)^{n-4}(1+4z+z^2)$. Expanding the first and third coefficients gives

$$
r_4(1)=n,\qquad r_4(3)=\binom n3-5n+16.
$$

Multiplication by a pure two-form preserves each $t$-power summand. Therefore the weighted raw rank is the sum of the ordinary ranks at exterior degrees $p-2j$. A rank-at-least-four form has a one-parameter degeneration retaining two symplectic pairs and sending every other pair to zero. At every nonzero parameter it is in the original rank orbit, and specialization can only lower rank. Applying this to all the finitely many ordinary degree maps proves

$$
R_\omega(p)\ge\sum_{j=0}^{r-1}r_4(p-2j).
$$

This proof concerns the raw multiplication maps. It neither changes the fixed old differential in the assertion nor presumes that its cycle condition is preserved by the degeneration.

Both factors of the generating polynomial have nonnegative symmetric unimodal coefficients. Each can be written as a nonnegative linear combination of interval indicators centered at its middle degree. Convolving two interval indicators gives a centered symmetric unimodal sequence; all resulting centers agree. Their weighted sum therefore has the same property. The total degree is $n-2$, so positions $3$ and $n-5$ are reflected partners and

$$
r_4(p)\ge r_4(3)\quad(3\le p\le n-5).
$$

The interval includes its endpoints and is the singleton $p=3$ when $n=8$. The longest-length argument does not use this interval when $n=6$ or $7$; it instead retains explicit degree-one and degree-three terms, so there is no small-$n$ extrapolation.

## Fixed old tuple for $\delta\ge5$

Now $n\ge8$ and $k\le n-8$. The last summand of the weighted odd-rank sum has exterior degree

$$
q-2-2(r-1)=\delta-2=n-k-5.
$$

It lies between $3$ and $n-5$. The symbolic lower bound is consequently $R_\omega(q-2)\ge r_4(3)$. The difference needed for incidence is

$$
\begin{aligned}
r_4(3)-kn-\binom n2
&\ge \frac{n^3-12n^2+23n+96}{6}\\
&=\frac{x^3+12x^2+23x+24}{6}\ge4,
\qquad x=n-8\ge0.
\end{aligned}
$$

Both polynomial expansions and the endpoint value four are correct. No finite parameter check is used.

For a fixed good $D$, choose the $k$-plane $L$ and a projective two-form on its $n$-dimensional quotient. Their full parameter dimension is $kn+\binom n2-1$. The cycle and exact-annihilator conditions restrict this parameter space and cannot increase dimension. The induced map to projective bottom cohomology likewise cannot increase dimension, so the source's bound for $S_D$ is valid.

The actual odd rank is at least $r_4(3)-1$, which is strictly larger than $kn+\binom n2-1$. The incoming loss of at most one does not spoil the inequality because the projective class dimension also subtracts one.

Fix any actual $B,C$. On their common primary kernel, the accepted complete-stack theorem supplies an actual linear secondary map $\kappa$. For each projective class in the considered branch, the equation $Ea=-\kappa(a)$ has either no solution or an affine solution space of codimension $\epsilon_D(a)$. The secondary is retained as a fixed translation; it is not an independent matrix parameter and need not vanish.

Finite constant-rank charts give algebraic families of these equations. The uniform strict rank-versus-class-dimension inequality bounds their total bad incidence below $\dim Q$. Projection may fail to be proper because the branch is locally closed, but its constructible image has closure of the same smaller dimension. Its complement is therefore a nonempty open of actual $E$. This proves the claimed assertion for every fixed good old tuple and every fixed actual primary pair.

The same charts permit $D,B,C$ to vary. Their dimensions add to the uniform bound, so the full bad incidence still has dimension strictly below that of $\Omega\times P^2\times Q$. Equivalently, this proves the first statement in this parameter range. The conclusion is not inferred from a nonalgebraic collection of unrelated fiber choices.

## Moving-old cycle condition for $\delta=3$

Here $n=k+6\ge6$ and $q=2r+1$ with $r\ge2$. In the odd coefficient source, the exterior-degree list is $2r-1,2r-3,\ldots,1$, and therefore contains both $1$ and $3$. In the cycle-coefficient source it is $2r+1,2r-1,\ldots,3$, and therefore contains $3$. This remains true at the smallest value $r=2$. Hence

$$
R_\omega(q-2)\ge n+r_4(3),\qquad
R_\omega(q)\ge r_4(3).
$$

Since $k=n-6$, the sum exceeds the full unprojectivized form-and-plane parameter bound by

$$
\begin{aligned}
R_\omega(q)+R_\omega(q-2)-kn-\binom n2
&\ge\frac{2n^3-15n^2-11n+192}{6}\\
&=\frac{2x^3+21x^2+25x+18}{6}\ge3,
\qquad x=n-6\ge0.
\end{aligned}
$$

Both expansions and the endpoint value three are correct. In particular the $n=6$, $r=2$ endpoint has a strict margin; no equality case is left by this bound.

Fix a two-form rank and work over the corresponding projective form stratum on the quotient bundle over $\mathrm{Gr}(k,X)$. Multiplication by $\omega$ on $A_Y^q$ has constant raw rank $R_\omega(q)$, since the ordinary two-form rank determines its general linear orbit and therefore every graded rank. The restriction map from the full old space $A^q$ to $A_Y^q$ is surjective. The equation $F\omega=0$ thus has exactly $R_\omega(q)$ independent linear conditions on the moving $D$ coefficient, not merely at most that many.

The corresponding kernel bundle has fiber dimension $M-R_\omega(q)$, where $M=\dim A^q$. Bounding the projective form-rank stratum by the whole projective two-form space gives total incidence dimension at most

$$
M+kn+\binom n2-1-R_\omega(q).
$$

Intersection with the old-good open may be empty; otherwise it and the exact-annihilator condition can only lower this upper bound. On that open, the cohomology dimensions are fixed by the residue indices and the support window, and hence the old differential ranks are constant. Local cohomology charts and contractions are algebraic after inverting suitable minors. Passing from the displayed parameters to a projective cohomology class is therefore legitimate and does not increase dimension. No globally polynomial contraction is required.

At each such class parameter, imposing the two primary equations leaves dimension at most $2p$ for the actual pair, with $p=\dim P$. Over every permitted primary pair the affine odd fiber has dimension at most $e-R_\omega(q-2)+1$, with $e=\dim Q$, by the incoming-aware odd-rank bound. These are successive fiber bounds over the actual cycle incidence. They do not assume that unrelated conditions are independent. Summing them gives

$$
M+2p+e+kn+\binom n2-R_\omega(q)-R_\omega(q-2).
$$

The projective $-1$ from the class parameters and the possible $+1$ in the odd fiber cancel exactly. The preceding strict symbolic inequality makes this less than $M+2p+e$. There are only finitely many two-form ranks, so the finite union of their projected constructible images has proper closure. This proves the generic total-parameter assertion at the longest length.

The cycle codimension was subtracted from the moving old coefficient space. It has not been subtracted from the dimension of the class stratum over a fixed exceptional $D$. Projection of the resulting nonempty total open to $\Omega$ supplies a nonempty old open with nonempty open coefficient fibers; it does not justify every-special-old or every-fixed-primary conclusions for $\delta=3$. The source states exactly this limitation.

## Disposition and boundary

**PASS at source SHA-256 `ac5c4b56ee08217dd4efc90bde7efa410d1883c0f57308f31a993b3493c78efe`.** The actual cycle codimension, full incoming quotient, raw-rank degeneration, unimodality, all symbolic bounds and endpoints, projective dimension correction, fixed-secondary affine incidence, and moving-versus-fixed-base quantifiers are correct.

The nonempty old-good locus is a hypothesis. This source does not construct that locus at unproved parameters, close all residual degrees, handle the cubic $r=1$ endpoint by the unavailable two-term argument, or prove that the complete bottom stack is injective on every bottom class. The accepted conclusion is removal of the entire pure residual-degree-two stratum with the stated fixed-old refinement for $r\le h$.
