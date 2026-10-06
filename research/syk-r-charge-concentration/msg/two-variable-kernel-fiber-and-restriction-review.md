# Kernel-fiber and multivector-restriction review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for both complete final sources, after one field-scope correction to the companion.**

## Independence and method

This reviewer did not discover, derive, draft, or supply preliminary checks for either source. Prior review of the strong-eleven vector-action result concerns an unchanged dependency. Authors and developmental contributors are not counted as fresh reviewers. The separate component checks described below supplement the present reviewer's independent whole-source audit.

This reviewer performed no numerical rank trial, differential-matrix construction, coefficient search, certificate replay, source edit, input edit, aggregate edit, or commit. Only this review is written. The author made the field-scope clarification requested during review, described below. The Markdown style skill is applied.

## Kernel-fiber source binding

The complete `msg/two-variable-kernel-fiber-correction.md` was read at verified SHA-256 `a191a8144643894ed14ab5849348e2248b19dd203a2b2e5df2b57c0fa945d6db`. Its complete theorem, proof, actual-stack application, varying-base statement, cubic example, and scope pass without correction.

The existing uninvolved child `string_edge_audit` independently read and checked the entire first source at that hash. Its PASS agrees with the present reviewer's whole-source audit. The complete directly used mixed-incidence and criterion material had been read previously; their unchanged hashes were verified again for this audit.

## Incidence component and dense class stratum

Projection from $\mathbb P(U)\times T$ to $T$ is proper, so the closed kernel incidence has closed image equal to the bad locus. On a nonempty open of an irreducible bad-image component $Z$, remove its intersections with the other image components and the proper locus where nullity jumps above its generic value $h_Z$. The entire incidence over that open is the projectivization of a rank-$h_Z$ kernel bundle. It is irreducible and has dimension $\dim Z+h_Z-1$.

Its closure is an irreducible component of the full incidence. Indeed, any component containing that closure has image containing $Z$; maximality of $Z$ among irreducible image components forces that image to be $Z$. Over the chosen open it must coincide with the same whole projective bundle, so it cannot be larger. The same argument proves uniqueness of the component dominating $Z$. Thus the claimed equality

$$
\dim Z=\dim\Gamma_Z-h_Z+1
$$

is exact, including $h_Z=1$ and bad components supported on proper coefficient loci.

A finite locally closed class stratification partitions $\Gamma_Z$ into constructible pieces. Irreducibility implies that one piece is dense and has full component dimension. The full incidence over its class stratum $S$ has dimension $\dim S+D-c_S$, so

$$
\dim Z\le D+\dim S-c_S-h_Z+1.
$$

This proves the corrected sufficient inequality. To exclude bad image equal to irreducible $T$, it is enough to exclude a component dominating $T$. Requiring the displayed strict inequality for every bad-image component is stronger and also valid.

The order of operations matters. A restriction to an arbitrary class stratum can intersect a projective kernel in a smaller subset. Its fibers need not retain dimension $h_Z-1$. The source correctly bounds a dense piece of the full incidence component first and then subtracts the full generic fiber dimension using the exact equality. It does not perform an unjustified independent subtraction on every class stratum.

## Actual stack and moving base

A fixed contraction makes the complete bottom stack polynomial in $(B,C,E)$ and linear in $a$. The primary equations and the secondary value on their joint kernel are intrinsic, so the kernel and nullity are independent of that contraction. The accepted exact fiber calculation gives $c_S=2\rho+\epsilon+\eta$; inserting it in the component inequality gives source equation (4).

For a varying old tuple, the full parameter space has dimension $d+2p+e$, but the coefficient fiber over a class-and-old-tuple point has dimension $2p+e-c_\Sigma$. Hence the dense part has dimension at most $\dim\Sigma+2p+e-c_\Sigma$, and subtracting $h_Z-1$ gives exactly equation (5). Comparing with the total parameter dimension gives equation (6). Regular rank charts suffice; no global polynomial contraction is needed. Restricting to a coefficient open is allowed, provided its actual class-fiber dimensions replace the unpruned ones.

The previously reviewed line $(B,C,E)=(0,0,\lambda z)$ has bad incidence $\mathbb P^{242}$ over the single coefficient point $\lambda=0$. Its nullity is $243$, so the exact subtraction recovers image dimension zero. The source properly treats this as an earlier illustration, without claiming a new extension.

## Actual nullity-one component

For $\delta=\operatorname{vol}_A+\operatorname{vol}_B$ with $\dim A=\dim B=3$, the tensor product of the two volume complexes has support $[2,4]$ and bottom $U=A\otimes B$. Its degree-three group is the direct sum $(\Lambda^2A\otimes B)\oplus(A\otimes\Lambda^2B)$.

For nonzero $a\in A$, $b\in B$, wedge multiplication by $E=a+b$ has components given, up to a fixed sign, by wedge with $a$ on the first factor and wedge with $b$ on the second. Their kernels are respectively $\mathbb Ca\otimes B$ and $A\otimes\mathbb Cb$. Splitting off these one-dimensional factors, or using the tensor decomposition directly, gives intersection exactly $\mathbb C(a\otimes b)$. Since the primaries vanish, the secondary vanishes too, and this is the actual complete-stack kernel.

The resulting coefficient tuple lies in the full bad locus with nullity one. On any irreducible bad-image component through it, generic nullity cannot exceed one by upper semicontinuity, while badness forces it to be at least one. Such a component therefore has $h_Z=1$ and receives no dimension correction.

This example refutes only a blanket large-nullity claim on all actual bad components. It does not refute a claim with an additional dominance or coefficient-open hypothesis. The observation about cyclicity is also correct: multiplying a bottom class by a positive-degree exterior element raises degree and does not itself create further classes in the same bottom degree. No new concentration result follows from the correction alone.

## Companion binding and field correction

The complete final `msg/multi-vector-restriction-and-cubic-twelve-repair.md` was read at verified SHA-256 `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214`. This supersedes the initially reviewed hash `5eea1fe2731212e3042ea4d7b9fe2d3047f6093fe80d5dddf25a87e036a899ae`.

The initial wording allowed an arbitrary characteristic-zero field throughout. Its abstract affine-incidence dimension estimate requires the classwise rank hypothesis at geometric points, which is not automatic from a hypothesis only about rational classes over a nonclosed field. The author accepted the requested minimal correction: the affine repair section now explicitly assumes an algebraically closed characteristic-zero field, and the cubic application explicitly works over $\mathbb C$. The restriction and evaluation theorems retain their valid arbitrary-characteristic-zero-field scope. The entire corrected source was reread; no mathematical construction or numerical constant changed.

The existing uninvolved child `string_edge_audit` independently read the complete companion and its complete one-vector dependency pair, then reread the entire corrected companion at the final hash. It returned PASS for the restriction, evaluation bound, affine repair, actual cubic construction, and scope. The present reviewer independently checked all of those arguments and directly verified the external cubic-nine premise below; the component review agrees.

## Exact weighted restriction

For one nonzero vector, write $D=F+vB$ with even $B$ of degree $q-1$. The cone sequence has incoming map $B:V^{p-q}\to V^{p-1}$, followed by wedge inclusion into $H_D^p$, and outgoing map $B:V^p\to V^{p+q-1}$. These are the actual weighted cohomology groups, so the $t$ truncation and all incoming images remain present.

Old vanishing in degree $p<\ell$ makes $V^{p-1}$ the image from $V^{p-q}$. Since the degree drops by the positive number $q-1$, iteration reaches negative degrees and proves $V^{<\ell-1}=0$. If $j\le\ell+q-3$, both incoming groups $V^{j-q}$ and $V^{j+1-q}$ vanish. Therefore the wedge inclusions in degrees $j$ and $j+1$ are injective.

Multiplication by $v$ factors as projection to $V^j$ followed by its next-degree wedge inclusion. The latter injection gives equality of its kernel with the projection kernel. Exactness then identifies that kernel with the injected $V^{j-1}$, establishing the one-vector isomorphism.

For another independent vector $w$ in the complement, its multiplication on an included class is, up to sign, wedge inclusion of its multiplication on the quotient class. The next-degree injection makes vanishing of those two products equivalent. Thus simultaneous annihilation descends faithfully. After one quotient, both $j$ and the guaranteed lower-gap parameter decrease by one, leaving $j-\ell\le q-3$ unchanged. The same argument therefore iterates for every $k\le s$, without a condition $k<q$.

Composing the next-degree injections also proves the claimed injection from $H_{D_L}^{j+1-k}$. The lower-gap conclusion becomes $H_{D_L}^{<\ell-k}=0$. A change of lifts adds a term containing a vector of $L$, killed by its volume. Changing a basis of $L$ contributes its determinant, exactly accounted for by the determinant-line factor. These observations verify both canonicity and the displayed isomorphism, including negative-degree zero cases. Upper support and duality are unnecessary for this theorem.

## Actual evaluation rank

The vector annihilator of a class is a linear subspace. Applying the exact restriction theorem to that entire subspace shows that a nonzero degree-$j$ class cannot have annihilator dimension exceeding $j$: otherwise it would lie in an isomorphic negative-degree quotient group. Rank-nullity gives vector-evaluation rank at least $s-j$, with the trivial dimension cap on the annihilator included.

For a bottom class, suppose $e_0=s-\ell-q+3>0$. Every intermediate degree before $\ell+q-3$ is less than $s$. The vector bound therefore supplies another vector with nonzero product. After $q-3$ steps, the resulting nonzero class $b$ still lies in the proved restriction range, and its vector-evaluation image has dimension at least $e_0$.

All those images are products of the original class with pure exterior coefficients of degree $q-2$. Such coefficients belong to the actual weighted coefficient space. Hence the full odd evaluation has rank at least $e_0$. If $e_0\le0$, the asserted bound is simply nonnegativity; for $q=3$, the initial chain of choices is empty. Substituting $s=2k$, $q=2h+3$, and $\ell=k-h+r-2$ gives exactly $k-h-r+2$. No injectivity of multiplication by $t$ is assumed. The argument and the lower cohomology gap commute with field extension.

## Fixed-secondary affine repair

Over the corrected algebraically closed base, every geometric projective class in $K$ has an odd-evaluation map of rank at least $e_0$. Solving $Ea=-\kappa(a)$ therefore gives either no coefficient or an affine translate of its kernel, of codimension at least $e_0$. The total incidence has dimension at most

$$
\dim K-1+\dim Q-e_0<\dim Q.
$$

The equations remain homogeneous in the class representative because $\kappa$ is linear. Projective projection makes their coefficient image closed, so its complement is a nonempty open. The case $K=0$ is immediate. This proves the affine statement for the actual fixed secondary map, including when it is nonzero; it is never replaced by an independent coefficient.

For the complete two-variable stack, take its intrinsic joint primary kernel as $K$. The accepted bottom criterion identifies the remaining obstruction with precisely $Ea+\kappa(a)$. Thus $\dim K\le s-\ell-q+3>0$ is sufficient in the stated geometric setting. This incidence is over $\mathbb P(K)$ after fixing both primaries, so it avoids the earlier unpruned whole-bottom dimension obstruction without contradicting it.

## Cubic-nine premise and full primary-pair open

The complete [Proposition 4.4 and its proof in Lundqvist–Nicklasson, arXiv:1803.03563v1, 9 March 2018](https://arxiv.org/html/1803.03563v1#S4) were checked directly. They identify the minimal cubic-nine quotient series with degree-six coefficient four. The proof supplies the generic lower bound and a finite calculation attaining it; that published calculation is imported, not replayed. Since source and target dimensions are both $84$, the outgoing kernel has dimension four. Subtracting the actual nonzero incoming line from degree zero gives $h_F^3=3$.

Fix independent $v,w$ in the eleven-space. The cubic restriction map to their nine-dimensional quotient is surjective, so the inverse image of the endpoint-three open is a nonempty open in the full cubic-eleven coefficient space. The accepted strong-eleven locus is another nonempty open there. Irreducibility makes their intersection nonempty; no particular preselected strong seed is assumed to have the required quotient.

Adding the free spectator gives a good twelve-variable old tuple with bottom $H_D^5$. The coefficients $B=zv$ and $C=zw$ act through the injective spectator factor on the two vector actions. The exact restriction theorem with $j=5,k=2,q=3$ therefore identifies their joint kernel with the cubic-nine degree-three quotient cohomology, so its dimension is exactly three.

The good-old support fixes every old cohomology dimension and differential rank. Hence its cohomology spaces and primary maps form algebraic bundles on rank charts. The joint-kernel condition $\dim K\le3$ is open in the full product of that good-old locus with $P^2$. The displayed witness makes it nonempty, and irreducibility makes it dense. This openness is in the full old-and-primary parameter space, not just the spectator family.

The cubic-twelve indices are $(243,486,243)$ in degrees $(5,6,7)$; the coefficient dimensions are $66$ and $12$. The new bound gives $\epsilon(a)\ge12-5-3+3=7$ for every nonzero bottom class. Thus every pair in the preceding open, whose kernel dimension is at most three, satisfies the affine repair criterion. It admits a nonempty open of actual odd coefficients making the complete stack injective, with its existing secondary term. The accepted criterion gives support $[6,8]$ in fourteen variables. Openness of the original polynomial complex promotes this to generic mixed repair in the full coefficient family.

## Faithful primary action and the triple quotient

For every nonzero vector in a strong eleven-space, the one-vector lower-gap conclusion gives quotient vanishing below degree four. Duality on its ten-dimensional quotient gives support $[4,6]$. The fixed residue indices there are $(81,162,81)$. The exact one-vector kernel formula therefore gives nullity $81$ and rank $243-81=162$ for every nonzero vector action. This verifies faithfulness without a matrix computation.

In the spectator old tuple, $\Lambda^2V$ acts trivially on the bottom because the old group $H_D^7$ vanishes. The complementary $zV$ acts faithfully through $z\mu_v$. Consequently $P_0=\Lambda^2V$, and the chosen primaries are independent modulo this global kernel. This is an actual calculation and does not quotient the general secondary operation by $P_0$.

Now fix $u$ independent of $v,w$. The additional quotient to eight variables is surjective. A strong seven-form with one free spectator has no degree-two cohomology, so the vanishing condition in that quotient is another nonempty open. Its pullback intersects the previous two opens in the same irreducible full eleven-variable parameter space. Surjectivity of the two quotient maps individually suffices for this finite-open argument; simultaneous surjectivity onto a product is not required.

For a class in $K$, choose $Db_0=va$ and $Dc_0=wa$. With $z$ on the left, $D(-zb_0)=zDb_0=zva$, and similarly for the other primitive. Both products $B(-zc_0)$ and $C(-zb_0)$ vanish literally by $z^2=0$. The actual secondary on $K$ is therefore zero.

Taking $E=u$ makes the full kernel the common kernel of the three vector actions. The restriction theorem with $k=3$ identifies it with the degree-two cohomology of the eight-variable quotient, which is zero. Thus the displayed cubic $D+xzv+yzw+xyu$ is an actual successful extension with independent primary images and with $E$ in the old eleven-space. The degree-two shape of its primaries is correctly restricted to the cubic application.

## Small bad fiber and remaining scope

At the same tuple and primaries, taking $E=0$ leaves the full kernel equal to the three-dimensional $K$, because its secondary is zero. Its projective incidence fiber is exactly $\mathbb P^2$. Upper semicontinuity gives generic nullity at most three on every bad-image component through this tuple; it does not identify one as dominant. The successful repair already makes the full bad image proper.

The weaker version without the imported cubic-nine endpoint is also correct. Three disjoint volume cubics have degree-three cohomology dimension $27$, giving a nonempty upper-bound open. For any nonzero cubic in nine variables, the self-dual degree-three map is alternating on an even-dimensional space and contains the cubic itself in its kernel. Its nullity is therefore even and at least two; subtracting the incoming line leaves positive degree-three cohomology. The same open-intersection construction yields $1\le\dim K\le27$ at $E=0$, and the triple-quotient condition still proves that $E=u$ succeeds. Only the sharper three-dimensional statement and its uniform affine-repair application use Proposition 4.4.

Projection to the old complex is an exterior-module map, but multiplication by a positive-degree element raises cohomological degree. Its image being a submodule therefore supplies no additional bottom-degree classes. Likewise alternating individual primary pairings do not impose the claimed large common kernel after imposing the other maps. Both sources correctly separate these limitations from a dominance-specific statement.

The complete all-cubic manuscript and both associated review records explicitly leave the zero-index endpoint multiplicity in dimensions congruent to one modulo four undetermined. They do not supply the needed cubic-nine value; the companion's distinct published premise is correctly identified. The present application recovers the already accepted fourteen-variable concentration window. Neither source proves a new RC dimension, uniformly small primary kernels, or unrestricted induction for every odd order.

## Complete dependency binding

The new one-vector pair, archived literature review, constructive source, G2 port review, and all-cubic manuscript with its two review records were read completely for this audit. The complete mixed-incidence pair, exact criterion pair, and parameter-dimension source had been read in the preceding review chain; their unchanged hashes and present uses were checked. The finite seven- and eleven-dimensional conclusions are imported at their accepted scope. No unrelated port obstruction, compatibility certificate, all-dimensional endpoint assertion, or historical status claim is an additional proof premise.

All paths below are relative to the research unit.

| Source or review | SHA-256 |
| --- | --- |
| `msg/two-variable-common-kernel-progress.md` | `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345` |
| `msg/two-variable-common-kernel-review.md` | `c3eeafdb1626448de317be8154212f6686248413894dd105072b4395ea2c574e` |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `msg/two-variable-incidence-dimension-obstruction.md` | `5403817a3088f47fa58e5adb58718961500573bb349092dc370e2522824687e4` |
| `input/upstream/work/literature.md` | `54c4124de322cb949889a0cd5bf095cf8b2a60520a507cda005a41457595ce6d` |
| `input/upstream/work/constructive.md` | `fe0ebd7ab364def274abfa43652fb4bc3e2a0e1325f3156ec33c22758a8524a5` |
| `input/upstream/work/g2-port-independent-review.md` | `332110e0d0d61d6f19405e79e99edde80b6c0f6f77b624437e0dca4d0161ea01` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `input/upstream/work/cubic-all-dimensions-tex-transcription-independent-review.md` | `d80117458f63f70e24f296e7d6946b0131d3e3859ee779cbde4ec61292f6bc54` |
| `input/upstream/work/cubic-all-dimensions-tex-final-status-addendum.md` | `6f8468f03d689fd0703fda0752041e17a86449256ba2ea7b79346d765136b5a4` |

Both complete final sources pass at the hashes bound above. The field clarification resolves the only correction requested in this audit.
