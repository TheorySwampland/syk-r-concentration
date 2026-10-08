# Two-variable mixed-incidence review

Date: 2026-10-06. Reviewer: Lacia, agent /root/generic_obstruction/linear_syzygy_audit. Verdict: **PASS for the complete frozen source, without correction.**

The source proves the exact bad-fiber codimension, its fixed-base and varying-base sufficient incidence tests, and the stated actual-cohomology tangent bound. It does not prove the resulting inequalities for general old tuples, the nonemptiness of the unrestricted induction open, a new concentration parameter, or universal RC.

## Complete source binding

The complete source was read and its supplied hash independently verified. The complete directly cited weighted criterion and its complete review were also read. All three named comparison sources were read in full for their stated scopes. Current hashes were checked; the source remained unchanged.

Paths are relative to the research unit.

| Source or review | SHA-256 |
| --- | --- |
| [Mixed incidence](two-variable-mixed-incidence.md) | c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780 |
| [Weighted two-variable criterion](two-variable-auxiliary-induction-criterion.md) | 325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb |
| [Complete criterion review](even-auxiliary-induction-review.md) | e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1 |
| [Archived fixed-endpoint criterion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata.md) | 582d8fbb2887349d76c3bbf5815a2ad2a889d189d96a1d0c34e0d96cd447741a |
| [Finite-projection comparison](constant-rank-quotient-test.md) | 6a317867d5e62e0f23d55002f0076cbc5594fc6714307eb54b13c457c632663f |
| [Relative-product scope comparison](relative-product-progress.md) | a1f39081dd5ae9f8f15151d91595065b27eb1a258c478846d90b424ced3339ad |

This reviewer did not derive, draft, or developmentally check the mixed-incidence source. The earlier linear-syzygy audit by this reviewer is unrelated to this development. The uninvolved child agent mixed_geometric_check independently read the complete new source and checked the constructibility, projective incidence, tangent bound, and varying-base geometry; it also found no issue. The present reviewer independently checked every section and the dependency scopes.

The Markdown style skill was applied. No matrix construction, rank trial, coefficient search, or certificate replay was performed. Only this review was written, and no commit, frozen-source edit, or aggregate edit was made.

## Actual product and secondary operation

The coefficient spaces are exactly the weighted spaces in the accepted criterion. Since \(j<r\le h+1\), an allowed monomial in \(P\) has exterior degree \(q-1-2j\ge2\), and one in \(Q\) has exterior degree \(q-2-2j\ge1\). No extra coefficient freedom is introduced.

The equality of the ranks in source (2) is valid at chain level. If \(b\) is a cycle, then

$$
(\delta c)b=\delta cb=\pm c\delta b=0.
$$

Thus multiplying two cycle classes gives a literal product independent of both representatives. Frobenius pairing identifies \(P^*\) with \(A^{2\ell}\) and \(Q^*\) with \(A^{2\ell+1}\). The transposes of \(f_a\) and \(g_a\) are consequently the actual product maps \(b\mapsto ab\) and \(c\mapsto ac\), up to harmless fixed pairing signs. Their targets are these chain spaces, not the cohomology in those degrees. This proves source (2) and the literal-product descriptions of \(F_a,J_a\).

For \(B,C\in P_a\), the chosen primitives satisfy \(db=Ba\), \(dc=Ca\). Since \(B,C\) are even, \(d(Bc-Cb)=BCa-CBa=0\). Changing the primitives adds products with old cycles of degree \(\ell-1\); old support makes these cycles boundaries, so the secondary class is unchanged. Replacing \(a\) by \(a+dz\) permits replacing the primitives by \(b+Bz,c+Cz\), and the two new terms cancel because \(BC=CB\).

A fixed homogeneous contraction makes these primitive choices linear, proving that \(\kappa_a\) is an alternating bilinear map. Its formula \(\pi(BHC-CHB)ia\) has the signs of the reviewed complete stack. On the simultaneous primary kernel, source (5) is therefore precisely the zero condition for that stack, with all actual incoming boundaries retained.

## Exact fiber and projective incidence

Write \(m=p-\rho(a)\). The secondary solvability locus \(Y_a\subset P_a^2\) is the zero locus of the projected alternating map to \(G/L_a\), and \(\eta(a)=2m-\dim Y_a\) is its actual codimension. It is not replaced by a linear rank, the dimension of \(G/L_a\), or a codimension from a separate secondary problem.

Choose a linear right inverse \(s:L_a\to Q\) of \(g_a\). The explicit isomorphism

$$
Y_a\times\ker g_a\longrightarrow I_a,\qquad
(B,C,z)\longmapsto(B,C,-s\kappa_a(B,C)+z)
$$

has polynomial inverse \((B,C,E)\mapsto(B,C,E+s\kappa_a(B,C))\). Hence, even if \(Y_a\) is reducible or singular,

$$
\dim I_a=\dim Y_a+e-\epsilon(a),
\qquad
\operatorname{codim}I_a=2\rho(a)+\epsilon(a)+\eta(a).
$$

This verifies source (6) exactly. The two primary codimensions are imposed first, the secondary solvability codimension is measured inside their actual common domain, and the remaining odd-coefficient fiber contributes \(e-\epsilon\).

On constant-\(\rho,\epsilon\) loci, the relevant kernels and images are vector bundles. The contraction formula defines an algebraic family of the projected secondary equations; on projective class space it has the usual tautological-line twist, or can be written on ordinary projective charts. Fiber dimension is constructible for this finite-type family, so a finite locally closed stratification with constant \(\eta\) exists. No smoothness or equidimensionality of individual secondary fibers is assumed.

The full bad incidence is the zero locus of the complete stack in \(\mathbb P(U)\times(P^2\times Q)\). For a fixed old tuple and contraction, its equations are polynomial in the coefficients and homogeneous in the class representative. It is therefore closed. Projection to coefficient space is proper because the class factor is projective.

Over a nonempty stratum \(S\), the fiber dimension is the constant value from (6). The total incidence over it consequently has dimension

$$
\dim S+2p+e-2\rho-\epsilon-\eta.
$$

Thus source (7) makes the full incidence, and hence its closed image, strictly smaller than coefficient space. A coefficient triple outside the image has injective bottom stack. When \(U=0\), the projective incidence is empty and the criterion is vacuous, as stated.

The source correctly presents this dimension test only as sufficient. Its comparison with finite projection correctly identifies why a full-rank coefficient evaluation stratum can contribute no nonzero coefficient kernel, even when a coarse affine dimension test fails.

## Relative-product tangent bound

At a point with ranks \(\rho,\epsilon\), the tangent conditions for the simultaneous rank bounds are

$$
f_v(P_a)\subseteq\operatorname{im}f_a,
\qquad
g_v(Q_a)\subseteq\operatorname{im}g_a.
$$

Pairing the first condition against \(F_a=\ker f_a^*\), and the second against \(J_a=\ker g_a^*\), gives exactly the pairings with \([Bb]\) and \([Ec]\) used in source (8). The possible graded sign in the second pairing does not change its vanishing condition.

These products have degree \(\ell+q-1\), are cycles, and change only by boundaries when the representatives of \(b,c\) change. Accordingly, \(\mathcal C_a\) is a subspace of the actual group \(H^{\ell+q-1}=U^*\). The argument never substitutes ambient product dimension for the dimension after the actual boundary quotient.

The radial direction belongs to \(\mathcal C_a^\perp\): for example \(B\in P_a\) gives \([Ba]=0\), while \(E\in Q_a\) gives \([Ea]=0\). Pairing these boundaries against cycles vanishes. Thus the projective tangent containment is

$$
T_{[a]}S\subseteq\mathcal C_a^\perp/\mathbb Ca.
$$

The determinantal tangent condition bounds the tangent space of the reduced rank locus as well; reduction may only add equations. Local dimension is bounded by tangent dimension, so source (9) remains valid at singular points and on finer locally closed \(\eta\) strata. It follows that source (10) implies (7): at each point its right-hand side bounds local stratum dimension by \(2\rho+\epsilon+\eta-1\).

This confirms the tangent criterion without asserting its pointwise product inequality in general.

## Varying old tuple

The interval \([\ell,\ell+q-1]\) contains exactly one degree in every residue modulo \(q\). The fixed Euler characteristic of each finite residue complex therefore determines the cohomology dimension in that interval. On the assumed old support open \(\Omega\), all cohomology dimensions are constant. Recursion from the bottom of each residue complex then also determines every differential rank.

It follows that the cycle, boundary, and cohomology spaces form algebraic bundles locally on \(\Omega\). Choosing nonzero minors supplies local complements and a homogeneous contraction with rational entries, regular after those minors are inverted. All fixed-base constructions therefore form algebraic families on a finite cover by such charts.

On chart overlaps, the zero condition for the complete stack is unchanged: it is the intrinsic condition that a bottom class lies in both primary kernels and has zero secondary obstruction. Thus the locally closed incidence descriptions glue. Relative projective bundle projection remains proper over \(\Omega\times(P^2\times Q)\); no absolute properness of \(\Omega\), or global polynomial contraction, is required.

The exact fiber calculation over a stratum \(\Sigma\subset\mathbb P_\Omega(U)\) gives

$$
\dim\Sigma+2p+e-2\rho-\epsilon-\eta.
$$

Source (11) makes this strictly less than \(d+2p+e\). Hence the bad image is a proper subset of the irreducible total old-and-new coefficient parameter space. This supplies a successful old tuple and extension if the displayed inequalities hold; it need not supply success over every old tuple.

For different lengths \(r\), the accepted common-coefficient argument applies to the original polynomial complexes. Nonempty support opens in the full common coefficient space intersect. This use of the accepted criterion is valid, and does not treat separately chosen truncations as independent final coefficients.

## Scope and disposition

The archive already contains the single-coefficient evaluation-rank and relative-product tangent method. The new source explicitly acknowledges that provenance. Its new extension retains both primary coefficient choices and measures the actual secondary solvability locus after them; formula (6) identifies the resulting mixed fiber exactly.

The comparison sources supply scope guards, not missing existence premises. In particular, no nonsingularity assumption from finite projection is silently imported, no special nongeneric form is used to refute a generic assertion, and no weighted common-kernel statement is promoted to mixed-stack injectivity.

**PASS at the unchanged source hash above.** The remaining geometric target is a sufficient bound on the actual mixed strata, such as (7), (10), or (11), or another argument that proves the bad projection proper. This review establishes none of those missing general inequalities and accepts no new RC parameter.
