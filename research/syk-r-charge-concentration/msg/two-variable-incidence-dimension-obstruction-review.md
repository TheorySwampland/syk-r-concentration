# Incidence dimension-obstruction review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for the complete final source, without correction.**

Reviewed source: `msg/two-variable-incidence-dimension-obstruction.md`, relative to the research unit. Its verified SHA-256 is `5403817a3088f47fa58e5adb58718961500573bb349092dc370e2522824687e4`.

## Independence and method

This reviewer did not discover, derive, draft, or provide preliminary checks for this source. The complete final source was read, including its universal bound, dense tangent argument, weighted derivative quotient, cubic example, varying-base statement, conditional refinement, and dependency scope. The author is not counted as a fresh reviewer.

The existing uninvolved child `string_edge_audit` independently checked the complete analytic argument at the same hash and returned PASS. The present reviewer separately checked every argument as part of this whole-source review. Earlier complete reads of unchanged criterion material are reused and disclosed below. The previous G2 audit supplies context only; none of its special secondary calculations is a premise here.

No numerical rank trial, differential-matrix construction, coefficient search, certificate replay, source edit, input edit, aggregate edit, or commit was made. Only this review is written. The Markdown style skill is applied.

## Universal parameter bound

The accepted exact bad-fiber formula is $2\rho+\epsilon+\eta$, with $m=p-\rho$, $\epsilon\le e$, and $\eta$ the codimension of the actual solvability locus $Y_a\subset P_a^2$. The zero pair belongs to that locus. Thus $\eta\le2m$, giving the ceiling $2p+e$ without any assumption on independence of secondary coefficients. Equivalently, the full bad coefficient fiber contains the zero triple inside the actual affine coefficient space of that dimension.

Alternation makes the projected secondary vanish on every dependent pair. For $m\ge1$, those pairs form the rank-at-most-one locus in an $m\times2$ matrix space, of dimension $m+1$. Hence $\eta\le m-1$. This includes $m=1$, where the whole pair space is dependent and $\eta=0$. When $m=0$, the pair space is a point and again $\eta=0$. The source correctly separates this case rather than using a negative bound. Substitution gives its strengthened equation (3). No assertion about the other components of the zero locus is needed.

## Dense tangent statement

The maps $f_a$ and $g_a$ vary linearly with a representative $a\in U$. Their respective maximal-rank loci have a common nonempty open in the irreducible projective class space. If the maximal rank of one family is $r$, all its $(r+1)$-minors vanish identically on $U$. Differentiating at a rank-$r$ point therefore gives the kernel-to-image condition for every affine direction $v\in U$, including the radial direction. This is stronger than merely choosing representatives for projective tangent directions and removes any possible missing direction in the annihilator argument.

Pairing these two kernel-to-image inclusions against the respective cokernels gives precisely the two summands of the accepted relative-product space. Every direction in $U$ annihilates them. The perfect cohomology pairing consequently forces $\mathcal C_a=0$ on the common maximal-rank open. This does not assert vanishing on lower-rank strata.

The actual secondary zero-locus dimension is constructible after restricting to rank charts. A finite refinement has a dense locally closed piece of dimension $u-1$. Since $u>2p+e$ is an integer inequality, $u-1\ge2p+e$. Thus both the pointwise condition, whose right-hand requirement is $u$, and the strict class-stratum condition fail on that piece. The source makes no unsupported claim at the boundary $u=2p+e$.

## Weighted derivative quotient

Exterior contraction kills the even variable $t$ and preserves the truncation ideal $(t^r)$. It therefore acts on the actual weighted algebra. Since $\delta$ has odd degree, its graded Leibniz identity gives

$$
d\iota_v+\iota_vd=\mu_{\iota_v\delta}.
$$

In particular, each derivative coefficient acts trivially on cohomology, so $J_\delta\subset P_a$. If $B=\iota_v\delta$, the bottom cycle $a$ has primitive $b=\iota_va$ for $Ba$. Contracting $dc=Ca$, with even $C$, gives exactly

$$
Bc-C\iota_va=d\iota_vc+(\iota_vC)a.
$$

The first term remains an actual incoming boundary. The second is an allowed direct odd action: contraction lowers the weighted degree from $q-1$ to $q-2$, and the truncation of $P$ leaves its even coefficient terms with positive exterior degree. Terms killed by contraction cause no problem. Thus the projected secondary descends in each argument to $P_a/J_\delta$.

Writing $n=m-j$, the preimage of the dependent-pair locus for $n\ge1$ has dimension $2j+n+1$ in the original $2m$-dimensional pair space. Its codimension is $n-1$, proving equation (8). For $n=0$, the projected operation is identically zero. This quotient is justified by the displayed identity, not by primary vanishing alone. The source correctly declines to identify the whole global primary-action kernel with a secondary gauge subspace.

## Cubic example and successful extension

For $q=3,r=1,s=12$, the good support is $[5,7]$. The degree-five residue chain has degrees $2,5,8,11$, so its sole possible cohomology lies in degree five. Its Euler index is

$$
\binom{12}{5}-\binom{12}{2}-\binom{12}{8}+\binom{12}{11}
=792-66-495+12=243.
$$

The negative degree-two contribution explicitly retains the incoming differential. This argument applies to every good tuple in this block and requires no chain-level injectivity assumption. The actual coefficient dimensions are $p=\binom{12}{2}=66$ and $e=12$, so $2p+e=144<243$. The universal ceiling therefore suffices to prove the stated failure, regardless of the actual secondary operation.

The imported strong-eleven statement is exactly the cohomology polynomial $243t^5(1+t)$ for its specified actual cubic $D$. Tensoring that complex with the exterior algebra on the free spectator $z$ gives $243t^5(1+t)^2$, which has precisely the required old support. Neither a new certificate nor the archived tensor-compatibility claim is used.

For $B=C=0$ and $E=z$, the old bottom is $H_D^5$, and multiplication by $z$ identifies it with the spectator summand $zH_D^5$ in the next degree. Thus the exact two-variable criterion applies. The direct tensor argument independently confirms this: the three-variable volume differential has cohomology polynomial $3t(1+t)$, and the disjoint sum $D+xyz$ consequently has polynomial

$$
729t^6(1+t)^2.
$$

Its support is $[6,8]$, the required fourteen-variable window. This actual successful extension is fully consistent with failure of the unpruned sufficient dimension bound.

## Varying base and conditional refinement

At fixed block parameters, the actual old coefficient space is affine and irreducible. A nonempty old-good open is therefore irreducible. Its fixed support and Euler indices give a bottom cohomology bundle of constant rank $u$. Its projectivization has dimension $d+u-1$. A dense constant-$\rho,\epsilon,\eta$ stratum therefore has $\dim\Sigma-d=u-1$, while the unpruned right side remains at most $2p+e$. Varying the old tuple cannot repair that specified strict inequality when $u>2p+e$. This is not a conclusion about dominance of the bad projection.

The restricted line $(B,C,E)=(0,0,\lambda z)$ verifies the distinction explicitly. Its nonzero points have injective bottom stack, while its zero point has kernel $U$. The incidence is exactly $\mathbb P(U)\times\{0\}$, of dimension $242$, and its coefficient image is only the origin. Large incidence dimension can therefore come entirely from a large projective fiber over a proper coefficient locus.

The proposed removal of dependent primary pairs is also correctly conditional. The global primary kernel $P_0$ is the intersection of all $P_a$, and $\dim(P/P_0)\ge2$ makes independent pairs in that quotient a dense coefficient open. If $\dim(P_a/P_0)<2$, no pair in this coefficient open can satisfy both primary equations at that class. The case $P_a=P_0$ is an immediate special case. The source does not assert that this evaluation-rank condition holds for the actual twelve-variable cubic.

Removing a proper coefficient locus can remove the dependent-pair components that supplied the earlier upper bounds on $\eta$, or even remove the entire class fiber. The original unpruned codimension bounds need not hold for this restricted solvability locus. This geometric removal also supplies no identity allowing the secondary to descend through all of $P_0$; the separate derivative caveat remains necessary and is retained.

## Complete dependency and scope

The complete mixed-incidence source and its complete review were read earlier in this review session. The complete exact weighted criterion and its complete review were read in the preceding audit chain; their unchanged hashes and present application were checked. The three complete strong-eleven files below were newly read for this audit. Only their accepted strong-eleven cohomology conclusion is imported.

| Source or review, relative to the research unit | SHA-256 |
| --- | --- |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `input/upstream/work/strong11-torus-seed.md` | `e5ea47a912f3d84aa080617be49c21ed0066b8a77024f251aa3a063ef862d1e5` |
| `input/upstream/work/strong11-torus-port-audit.md` | `84e5a3e174af0309dde3e36c8bdeffeb2bca6f45585067506787f7dbbe103027` |
| `input/upstream/work/strong11-torus-self-independent-review.md` | `c3618e473f2a3673661b0f7a644c8a3a6dd4c49cc66e314ea0fc976e85e67e08` |

The result excludes uniform reliance on the stated unpruned sufficient inequalities. It proves neither failure of actual induction nor a counterexample to GCW/RC. Refined coefficient opens, explicit accounting for projective kernel fibers, and direct constructions remain available. No general replacement existence theorem is asserted.

The complete final source passes without correction, and the independent component audit agrees.
