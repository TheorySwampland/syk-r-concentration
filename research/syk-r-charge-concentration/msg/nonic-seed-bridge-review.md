# Nonic seed bridge and one-operator formality review

Date: 2026-10-06. Reviewer: `/root/upstream_map/nonic_bridge_fresh_review`. Verdict: **PASS for the complete final source**, bound to SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`.

The accepted strong alphabet supplies maximal parity depth three at dimension 25 after importing the independently certified strong-21 premise. The uniform theorem for one commuting even operator is valid, including its physical grading, tensor signs, and finite auxiliary filtration. It gives the exact cohomology model needed for the complete seven-variable family with the linear term $L^4\tau$. Every member of that family has $h^{11}=h^{21}\ge1{,}529{,}361$, without requiring depth three. The associated cone map is consequently never injective in the explicitly stated depth-three subfamily.

The positive extension statements give GCW and fixed RC at dimensions 28, 29, and 31, which were already accepted. Their spectator consequence is a fixed low-degree tail. This review supplies no complete RC dimension beyond 31, no obstruction for arbitrary independent old coefficients, and no universal RC conclusion.

## Source binding

The complete reviewed source is [nonic-seed-bridge.md](nonic-seed-bridge.md). Its initially frozen version was read only after the author's READY message. One hypothesis clarification was requested during review: the six-variable cone support claim must explicitly use the previously constructed depth-three pair $(D,L)$, since the preceding obstruction proposition allows arbitrary $L$. The author inserted that qualifier. The final source has the hash above; no mathematical argument was otherwise changed for this review, and no correction remains outstanding.

Every main source and completed review in the following table was read in full and its current hash checked. Paths in the first ten rows are relative to `input/upstream/work/`.

| Source or completed review | SHA-256 |
| --- | --- |
| `inverse-fourform-seeds.md` | `e5c8a0e91369df2fa09fb3197da62e43ceb82895bd13e9ac62d2680b6700307d` |
| `inverse-fourform-independent-review.md` | `67f7f3d3543037fd9e3570dc0b60e5d7febbe90c939c878914c381ab7044292f` |
| `critical-even-source-refined-incidence-and-quartic-tail.md` | `1dec28f49dceb6c149521c36a38ba8f6a238143e7bb93329b896daf844a8dbdf` |
| `critical-even-source-refined-incidence-and-quartic-tail-fresh-review.md` | `e31a8a2244372cebe4dca77604accdf72106fd1f04f8be0d4a6b6f81a192f006` |
| `adjacent-laughlin-contravariant-ideal-descent.md` | `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce` |
| `adjacent-laughlin-uniform-algebraic-review.md` | `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128` |
| `all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| `all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| `all-odd-q-six-auxiliary-extension-and-septic25.md` | `1ab4a09385e715fc3583c668764d68d003e2d9ed339fe072fc3b2a50b7ea1171` |
| `all-odd-q-six-auxiliary-extension-and-septic25-scaling-fresh-review.md` | `af1b634983039b8bf0351f0dbff753c65366b354914d266a0841711f02bf05b9` |
| `msg/casimir-strong-nonic-seed.md` | `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba` |
| `msg/nonic-casimir-review.md` | `1b56dc19658ff36a7c4316994c6330d235caeb0bb01f839f2a799389d7563c50` |
| `msg/nonic-second-boundary.md` | `3e511bd835c0ff2f6b89f02737495eaec61aab50e5b86439d263274ecd41972f` |
| `msg/nonic-second-boundary-review.md` | `1863006e399418f87d18f6140db53be25d07863988fac09ae7b663d68cb3dbe7` |

The model definition, exact index lemma, closed GCW definition, and fixed-parameter GCW-to-RC proof were read in `input/conjectures.baseline.tex`, SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`. The indicated acceptance entries 8, 91, and 146 in the immutable upstream `output/RESULTS.md` were checked. In particular the adjacent premise was checked against the complete uniform algebraic review, in addition to reading its earlier descent and source-bound SL2 reviews.

The Casimir generator and certificate hashes were verified as `c10d38cd9dc3dda373b0c6c9ee0a8f16873f989a97a777bc3b07137166a6addf` and `6166dc959d5137c42c174a35ca0c77e62ae5f4d294972ec8f77e60c7b7f05482`. Their computations were not rerun. The complete independent Casimir review supplies the accepted determinant and characteristic-zero strongness result. This audit imports that result; it does not claim a new determinant certification. Transitive literature, rank lemmas, and historical certificates behind the other accepted sources are likewise imported through their complete reviews.

## Independence and method

The reviewer did not derive, draft, or participate in the development of the source's alphabet assembly, formality theorem, or obstruction. Dependency reading began while the author finalized the main source; the main source was first read after its explicit freeze. The hypothesis clarification above arose from the subsequent full-source audit.

After freezing, the fresh child `/root/upstream_map/nonic_bridge_fresh_review/one_operator_check` independently checked the general formality theorem and the module splitting for $E=D+zL^4$, against the final source hash. It returned PASS, including the grading, tensor signs, finite filtration argument, and cyclic relation. The present reviewer independently checked the entire source, including those arguments.

Verification used source readings, hash checks, and a short standard-library integer calculation of the displayed binomial dimensions. No exterior multiplication-rank experiment, historical certificate replay, external write, source edit, aggregate edit, or commit was performed by this reviewer. The Markdown style skill was used only when writing this new report.

## Strong alphabet

For $q=9$, a strong form on $n=2m+7$ variables has support $[m,m+7]$. The critical source degree is $m-1$. The five dimensions and critical source degrees are therefore

$$
(n,p,m)=(9,0,1),(13,2,3),(17,4,5),(21,6,7),(25,8,9).
$$

The volume form supplies the first case. The inverse-four-form theorem supplies the second for every odd interaction order. The complete quartic-tail theorem supplies the third on the full nonic coefficient space; its weaker general numerical criterion need not hold at this parameter. Its actual two-stratum argument gives

$$
A=\binom{17}{4}=2380,
\qquad r_0=2\binom{13}{4}-1-\binom94=1303,
\qquad 2r_0>A.
$$

The entire linear-factor locus has projective dimension at most $15+\binom{16}{3}=575$, below its coefficient rank bound $\binom{13}{4}=715$. Thus both parts of the possible stationary kernel are excluded. This is precisely the accepted unrestricted critical theorem; it is not an assertion about every fixed symplectic coefficient slice.

The separately accepted Casimir construction supplies the dimension-21 critical isomorphism and support $[7,14]$. Its invariant weight-zero determinant is $6611$ modulo $65521$ on dimension 1636. The full independent review establishes the rational lift and the representation-theoretic passage to the entire critical pairing. Only that accepted strongness consequence is used here.

The adjacent Laughlin theorem supplies the dimension-25 critical isomorphism in degree eight, hence support $[9,16]$. Its complete uniform algebraic review checks the Dunkl convention, ideal descent, inversion, determinant identity, and actual exterior assembly. This supplies strong existence, without asserting any special quadratic action on the displayed Laughlin coefficient.

## Depth inheritance

For an operator of degree two on a finite graded space supported at or above $m$, the accepted depth condition controls every homogeneous string center and is equivalent to the complete list of power injections. For $h=3$, these are

$$
L^3:H^m\longrightarrow H^{m+6},\qquad
L^2:H^{m+1}\longrightarrow H^{m+5},\qquad
L:H^{m+2}\longrightarrow H^{m+4}.
$$

The nine-variable volume base has string centers four and five, and hence depth three at bottom one. Every alphabet step adds four variables, so $d=2$ and $d+2h=8=q-1$. The weighted-cone argument applies at equality. More explicitly, at a step from old bottom $m$, its test in target degree $m+2+i$ has cokernel target degree

$$
m+2+6-9-i=m-1-i<m,
\qquad i=0,1,2.
$$

These are below the true old spectator bottom. Additivity of the quadratic string centers supplies each kernel vanishing. All three test opens use the same coefficient variables and the same quadratic and contain the same spectator point. Their nonempty intersection meets the independently nonempty strong target open inside the full irreducible coefficient space.

Thus the complete alphabet gives depth three successively at bottoms $1,3,5,7,9$. Appending the Darboux blocks preserves maximal quadratic rank, and coordinate transport gives a nonempty strong coefficient open for each prescribed maximal-rank quadratic. It does not give a single coefficient that works for every quadratic or a restriction-compatible chain of the old coefficient witnesses.

At dimension 25 the stated three injections have exactly targets 15, 14, and 13. Duality sends a string center $c$ to $25-c$. The depth bound on both centers forces $12\le c\le13$. Depth four would require $13\le c\le12$, impossible because the cohomology is nonzero. The phrase maximal parity depth three is therefore correct. Dimensions 13 and 17 need no new seed; the new accepted strong-21 premise completes the route through 21 to 25.

## Positive extension and scope

For $C_{28}=D+x_1x_2x_3L^3$, the transfer has only one perturbing insertion because any second insertion has auxiliary degree six on a three-dimensional space. The old support $[9,16]$ first gives transferred support $[9,19]$. The injection $L^3:H_D^9\to H_D^{15}$ removes degree nine, and actual exterior duality removes degree nineteen. The resulting support $[10,18]$ is the integer closed GCW window at dimension 28. One spectator gives $[10,19]$, the closed window at 29.

For $C_{31}=D+L^3\Psi+L^2\rho$, the two-volume cubic has injective multiplication $X\to\Lambda^4X$: the two three-dimensional summands have injective images in distinct exterior bidegrees. Its square is zero because it is odd, while every other pairwise auxiliary product has degree at least eight on the six-dimensional space. This is chain-level cancellation and gives exact first-order transfer without commuting a contraction past $L$.

The first two depth injections remove degrees nine and ten. The old support with six auxiliary variables is $[9,22]$; duality removes degrees twenty-two and twenty-one. Thus $[11,20]$ is the precise remaining closed GCW window at dimension 31. The earlier six-variable theorem requires only those two injections, so its hypotheses are fully supplied.

In each case the actual witness makes all finitely many forbidden-degree vanishing opens nonempty in the full coefficient space. The frozen baseline's Euler-index argument then gives fixed RC, with its stated treatment of the odd-dimensional zero-index residue. The accepted nonic second-boundary source and complete review already establish every dimension through 31, so these new constructions do not enlarge that covered set.

Further spectators on $C_{31}$ preserve vanishing in all degrees at most ten. At dimension 32 they only guarantee support $[11,21]$, whereas the GCW integer window is $[12,20]$. The tail therefore does not prove complete GCW or RC beyond 31. No strong output, iterative strong construction, deletion theorem, or compatibility closure is established by these extensions.

## One-operator formality

The general theorem holds with precisely its stated hypotheses: a finite-dimensional graded vector space, an odd positive differential degree $q$, and one commuting operator of positive even degree $2e$. The operator is nilpotent, as is its induced action on cohomology. Homogeneous Jordan decomposition gives

$$
H(M,d)=\bigoplus_x\mathbb C[t]/(t^{r_x})x,
\qquad |t|=2e.
$$

For a homogeneous cycle representative $a_x$, the relation $t^{r_x}x=0$ means exactly that a homogeneous $c_x$ exists with $dc_x=t^{r_x}a_x$. Its degree is $|x|+2er_x-q$. The two-generator free module has that same degree for $v_x$, so $dv_x=t^{r_x}u_x$ has physical degree $q$ and odd parity. Since multiplication by $t^{r_x}$ is injective on a free polynomial summand, the $v_x$ summand contributes no cycles and its image imposes exactly the relation $t^{r_x}u_x=0$. Hence its cohomology is the claimed cyclic summand, with no additional class.

The maps $P\to M$ and $P\to H(M,d)$ preserve physical degree, commute with $t$, and induce the chosen cohomology decomposition. They are therefore genuine graded $R$-linear quasi-isomorphisms. This explicit construction handles the physical differential degree directly; it requires no identification with an ordinary degree-one or periodic derived category. It also covers an acyclic $M$, when the direct sum $P$ is zero.

Every permitted auxiliary degree $q-2ek$ is positive and odd. Thus

$$
\theta=\sum_k t^k\eta_k
$$

has total degree $q$ and odd parity, and $\theta^2=0$. The tensor sign $(-1)^{|m|}$ makes the old and auxiliary odd differentials anticommute. The comparison maps have degree zero and are $R$-linear, so they remain chain maps after tensoring with the same $K=R\otimes\Lambda X$.

The filtration by auxiliary degree has only $\dim X+1$ nonzero stages. Every new differential term strictly raises that degree, leaving only the old differential on each associated graded piece. The associated graded maps are finite direct sums of shifted original quasi-isomorphisms. Beginning at the zero top filtration term, the long exact cohomology sequence for each filtration short exact sequence proves the comparison is a quasi-isomorphism at the next stage. This finite induction proves the result for the entire tensor complexes. The infinite vector-space dimension of the free module $P$ causes no convergence problem.

Both maps commute with $t$, so the final cohomology isomorphism preserves the graded $R$-module structure, although it depends on the chosen representatives and decomposition. The theorem consequently applies to every actual family $D+\sum B^k\eta_k$ with one fixed even coefficient $B$. It does not require an $R$-linear contraction or assert that an arbitrary contraction displays no higher terms. It gives a quasi-isomorphic primary model, which is the statement needed. The proof supplies no corresponding theorem for several independent even operators.

## Complete seven-variable obstruction

For any strong nonic $D$ on dimension 25 and any quadratic $L$, the old support is $[9,16]$. Its width forces $L^4=0$ on cohomology. The formality theorem therefore removes the effect of $L^4\tau$ simultaneously with all the other common-quadratic terms. This step is valid even though an arbitrary contraction might display mixed terms involving the linear auxiliary coefficient.

Under top pairing, multiplication by any $\rho\in\Lambda^5X$ from $X$ to $\Lambda^6X$ is represented by

$$
(x,y)\longmapsto\operatorname{vol}_X(\rho\wedge x\wedge y).
$$

Interchanging $x$ and $y$ changes the sign. It is consequently an alternating matrix of odd size seven and has a nonzero kernel vector $x$. This conclusion includes $\rho=0$.

Strongness fixes the necessary old dimensions. The maps from degrees nine and ten are surjective onto degrees eighteen and nineteen, because those target cohomology groups vanish and have no outgoing differential. The incoming maps from degrees zero and one are injective. Hence

$$
h_D^9=\binom{25}{9}-\binom{25}{18}-1=1{,}562{,}274,
\qquad
h_D^{10}=\binom{25}{10}-\binom{25}{19}-25=3{,}091{,}635.
$$

Actual exterior duality gives $h_D^{16}=h_D^9$. The independently recomputed integer values therefore imply

$$
\dim\ker(L^3:H_D^{10}\to H_D^{16})
\ge3{,}091{,}635-1{,}562{,}274
=1{,}529{,}361.
$$

For any $\alpha$ in this kernel, the model vector $\alpha\otimes x$ of total degree eleven is killed by every term: the cubic term has $L^3\alpha=0$, the quintic term has $\rho x=0$, and the septic term has auxiliary degree eight. The linear term is already zero in the exact model. There is no incoming source in total degree $11-9=2$, because the model begins in degree nine. Thus the entire space $K\otimes\mathbb Cx$ injects into cohomology, rather than merely producing a possibly killed page of a spectral sequence.

The graded quasi-isomorphism transfers this bound to the actual exterior complex. Duality in dimension 32 gives the equal degree-21 dimension. Both degrees lie outside $[12,20]$, proving the full proposition for arbitrary $L$, including zero. Neither the new strong-21 seed nor depth three is used in this obstruction.

For the specific depth-three pair, the dual of $L^3:H_D^9\to H_D^{15}$ is $L^3:H_D^{10}\to H_D^{16}$. Its injectivity therefore makes the latter surjective, so the old kernel has exactly the stated dimension. This does not determine the full new degree-eleven cohomology dimension, and the source correctly retains only a lower bound for that group.

## Cone interpretation

With $z=\tau\ne0$ and $X=\mathbb Cz\oplus Y$, the displayed decompositions yield exactly $F=C+zQ$, with $C$ of degree nine and $Q$ of degree eight. Ordering $z$ on the left gives

$$
F(a+zb)=Ca+z(Qa-Cb).
$$

The resulting cone sequence therefore has the stated shifts:

$$
0\longrightarrow\operatorname{coker}(Q:H_C^{p-9}\to H_C^{p-1})
\longrightarrow H_F^p
\longrightarrow\ker(Q:H_C^p\to H_C^{p+8})\longrightarrow0.
$$

The final source now explicitly chooses the depth-three pair before invoking the two-volume six-variable construction. For that pair and $r_5\ne0$, the old cone coefficient $C$ has support $[11,20]$. The one-variable cone can only have support $[11,21]$. In degree eleven its cokernel term is zero, giving

$$
H_F^{11}\cong\ker(Q:H_C^{11}\to H_C^{19}).
$$

GCW32 is consequently equivalent to injectivity of this map: only degree eleven and its dual twenty-one remain outside the required window. The unconditional seven-variable proposition forces the displayed kernel to have dimension at least $1{,}529{,}361$, proving noninjectivity throughout this actual common-quadratic subfamily. The explicit depth qualification is necessary for the support reduction, though it is unnecessary for the obstruction itself.

## Module splitting after the linear term

For $E=D+zL^4$, the action of $L^4$ on $H_D$ is zero, so the cone sequences reduce to the stated graded extensions of $H_D^k$ by $zH_D^{k-1}$. Every homogeneous quadratic string has length $r\le4$, since its degrees lie in $[9,16]$.

Choose $Da=0$ representing its generator and $Dc=L^ra$. The correction $zL^{4-r}c$ has degree

$$
1+2(4-r)+|a|+2r-9=|a|.
$$

Since $D$ is odd and $z$ is written on the left,

$$
E(a+zL^{4-r}c)=zL^4a-zL^{4-r}Dc=0,
\qquad
L^r(a+zL^{4-r}c)=Dc+zL^4c=Ec.
$$

Thus the proposed lift is a cycle satisfying the exact cyclic relation in cohomology. Extending on the cyclic summands defines a graded $\mathbb C[L]$-linear section. Its $z$-multiple is $[za]$, as stated. The general formality theorem then supplies the stronger simultaneous conclusion when all remaining common-power auxiliary terms are included.

## Final disposition

**PASS for the complete source at SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`.** The direct premise assembly, full depth-three consequence, positive extension scope, general one-even-operator theorem, strengthened seven-variable obstruction including $L^4\tau$, cone noninjectivity, and explicit module splitting are justified. The only requested scope clarification has been incorporated. No source correction or additional numerical replay is required for this verdict.
