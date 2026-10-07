# Primary deformation and endpoint review

Date: 2026-10-07. Reviewer: Lacia, `/root/primary_deformation_review`. Verdict: **PASS for the complete frozen source, without correction.**

The [complete source](two-primary-deformation-and-weighted-endpoint.md) was read and independently checked at SHA-256 `cac228b2151a7917e09b006db9994439e4e374c75fdb1a02676c1cfacaeed406`. It proves existence, and a nonempty full coefficient open, of good cubic twelve-variable tuples with two actual jointly injective quadratic primaries. One primary in the displayed construction has corank exactly one. The general weighted theorem remains conditional on strong odd restriction and small one-extension endpoint premises. The parity obstruction and restricted-pencil identity are correct at their stated scopes.

This reviewer had no role in deriving, drafting, or developmentally checking the source. The author's contributors are not counted as independent reviewers. The separate stronger weighted note is reviewed separately and is not a premise of this verdict. No numerical rank trial, coefficient search, matrix construction, certificate replay, frozen source edit, aggregate edit, or commit was performed. The Markdown style skill is applied to this report.

## Primary endpoint

The complete statements and proofs of Corollary 3.2 and Proposition 4.5 in [Lundqvist–Nicklasson, arXiv:1803.03563v1](https://arxiv.org/html/1803.03563v1#S4) were read directly, together with the preceding duality statement. The paper works over the full complex coefficient space. Proposition 4.5 supplies equality with the corrected bound for cubic thirteen; its proof imports Macaulay2 calculations. This published finite premise is accepted here without replay.

At $(n,d)=(13,3)$, the uncorrected quotient coefficients are $b_5=1209$ and $b_8=78$. The correction is one at degree eight because both $5$ and $1209$ are odd. Hence the quotient dimensions are $1209,79$, giving actual multiplication ranks $78,1208$. Subtracting both from $\binom{13}{5}=1287$ gives $h_F^5=1$. This checks the actual incoming subtraction and the nonempty generic-open premise, rather than inferring an endpoint from RC.

## Strong restriction and cone

Write $z$ on the left. Direct multiplication gives

$$
(D+zA)(a+zb)=Da+z(Aa-Db).
$$

Thus the cone has incoming map $A:H_D^{p-q}\to H_D^{p-1}$ and outgoing map $A:H_D^p\to H_D^{p+q-1}$, precisely as in source (8). Every induced $A$ map vanishes under support $[\ell,\ell+q-2]$: the coefficient degree $q-1$ exceeds its width. There are therefore short exact sequences with subspace $zH_D^{p-1}$ and quotient $H_D^p$. At the two endpoints the unwanted term vanishes, giving the asserted canonical projection and injection. The conclusion is valid for every actual $A$; it asserts no canonical splitting in the middle degrees.

For a cycle $a$ in the bottom, $Aa$ is a $D$-boundary because its cohomological degree is above the strong band. Choose $Db=Aa$. The lift $a+zb$ is closed, and multiplication by $zE$ is literally $zEa$. The top injection has no incoming quotient left, so its cohomology class is exactly the claimed endpoint action. This checks independence of the primitive and of the deformation $A$.

For the next cone $\Gamma=\delta+xB$, the full degree-$\ell$ cokernel term uses $H_\delta^{\ell-q}$ and $H_\delta^{\ell-1}$. Both vanish. Hence projection identifies $H_\Gamma^\ell$ with the actual kernel of $B:H_\delta^\ell\to H_\delta^{\ell+q-1}$. This argument does not discard chain-level incoming boundaries when $\ell\ge q$.

## Cubic pair and parameter space

The strong-eleven premise is an accepted finite existence result. Its archived constructive source and complete independent G2 port review were read; their role here is only the nonempty support locus $[5,6]$ with dimensions $243,243$. No unrelated port obstruction or propagation claim is imported. Support is an open condition for the original polynomial complex.

Restriction of a cubic on $V\oplus\langle z,x\rangle$ to $V$ is a surjective linear map. Thus the pullback of the strong-eleven open and the cubic-thirteen endpoint-one open are nonempty opens in the same irreducible affine space. Their intersection is nonempty. The decomposition $\Gamma=D+zA+xB$ uses unrestricted actual coefficients, including the possible $xzV$ component of $xB$.

For such a point, the preceding cones give a good twelve-variable $\delta$ and a primary kernel line $K_B$. The multivector theorem applies to $D$ in degree five, since $5\le5+3-3$. Taking the entire eleven-space as vector subspace identifies the common vector kernel with a quotient group in degree $5-11<0$, hence zero. Equivalently, its classwise vector-evaluation bound is $11-5=6$. Therefore some actual vector $v$ moves the nonzero class of $K_B$, and the endpoint action of $C=zv$ moves it as well. The common primary kernel is zero.

Both actions are nonzero. If their images in the actual primary-action quotient were dependent, $C$ would be a scalar multiple of $B$ as a map, and would vanish on $K_B$. This contradicts its construction. Thus their independence modulo the global primary-action kernel is also proved.

The perfect twelve-variable cohomology pairing identifies a quadratic primary with the form $([a],[b])\mapsto\operatorname{top}(aBb)$ on degree five. Interchanging $a,b$ has sign $(-1)^{25}=-1$. The bottom dimension is $243$, so every individual primary is singular, while the displayed $B$ attains the minimum possible corank one.

On the good twelve-variable open, the three cohomology dimensions are fixed by residue indices, and the differential ranks are consequently constant. The cohomology spaces and primary maps are algebraic bundles on ordinary rank charts. Joint injectivity is therefore open on the full good-old locus times the full pair coefficient space. The witness makes that open nonempty, hence dense. This does not assert success for every good old tuple or restrict genericity to a spectator subfamily.

For the complete two-variable extension, the accepted exact criterion identifies its degree-five cohomology with the kernel of the actual secondary-plus-odd map on the joint primary kernel. That domain is already zero here. Therefore every actual $E$, including zero, gives support $[6,8]$ in fourteen variables. Neither the actual secondary expression nor a nonzero primary kernel was silently removed.

## Weighted criterion and parity

Apply the restriction evaluation bound on the odd base with $N=s-1$ exterior variables. For every nonzero bottom class its actual degree-$(q-2)$ coefficient evaluation has rank at least

$$
N-\ell-q+3=s-\ell-q+2=\ell-2r+3=e.
$$

The last equality follows from the stated Frobenius top. The restriction theorem itself works for the actual truncated algebra and needs only the lower gap. It assumes no injectivity of $t$. Pure exterior coefficients already supply the lower bound, so the full weighted family does as well.

After intersecting the two assumed nonempty opens, the cone gives $\dim K\le e$. Over $\mathbb C$, the incidence of $([a],E)$ with $a\in K\setminus0$ and $Ea=0$ has fibers of codimension at least $e$. Its dimension is at most $\dim K-1+\dim\mathcal B^{q-2}-e$, strictly below the coefficient dimension. Projectivity of $\mathbb P(K)$ makes its image closed. Its complement is thus a nonempty open of actual coefficients injective on $K$. The case $K=0$ is immediate. This checks the geometric field quantifier, proper projection, and fixed-kernel scope.

For $q=2h+3$, $s=2k$, substitution yields $e=k-h-r+1$. Each finite truncation is the surjective image of the common full coefficient tuple, and each new support condition is open for the original complex. Separate nonempty block opens therefore intersect. Independent coefficients for different truncations are not assumed.

For the parity gate, exactness below $\ell$ recursively gives $R_a=c_a-c_{a-q}+c_{a-2q}-\cdots$ at $a=\ell-1$. The Frobenius relation makes source and target complementary, with form symmetry $(-1)^a$. An odd $a$ forces even rank. For the cubic-nine example $a=3$ and $R_a=84-1=83$, so its strong support premise is impossible. This obstruction concerns strongness; it does not contradict the closed window or RC. Passing parity does not prove strongness.

## Restricted pencil

For a strong $D=F+vQ$ on eleven variables, the incoming-aware cone implies $H_F^{<4}=0$; ten-dimensional duality confines $H_F$ to $[4,6]$. The cone at degrees four and seven makes $Q:H_F^4\to H_F^6$ injective and surjective. The degree-six wedge injection from $vH_F^5$ has incoming source $H_F^3=0$. These are precisely the identities required in source (26).

The bottom kernel of $B=zv$ is $vH_F^4$ under the canonical projection. For a closed $\alpha$, choose a closed $\gamma$ with $Q[\gamma]=A[\alpha]$, then choose $\eta$ satisfying $A\alpha-Q\gamma=F\eta$. Directly,

$$
D(\gamma-v\eta)=v(Q\gamma+F\eta)=vA\alpha,
$$

so $a=v\alpha+z(\gamma-v\eta)$ is an actual $\delta$-cycle. The exterior signs give

$$
(zv)a=0,\qquad (zw+vu)a=zv(u\gamma-w\alpha).
$$

Since both the $vH_F^5$ injection and the final $z$ endpoint injection are faithful, the latter class vanishes exactly when $[u\gamma-w\alpha]=0$ in $H_F^5$. This proves source (29), including its sign and incoming-boundary interpretation. The quotient indices give domain dimension $81$ and target dimension $162$.

The finite endpoint argument does not show injectivity in this restricted pencil. Its unrestricted other quadratic can have a component in $\Lambda^2W$. Nor does $zv$ have the right coefficient degree for $q>3$. Both limitations are explicitly retained.

## Dependency binding

The unit entry, input guide, frozen baseline, pause checkpoint, and deferred handoff were read completely. The following complete direct sources, complete accepted reviews, and finite-premise provenance were read and their current hashes checked. The direct cone, restriction, incidence, and pencil arguments were independently checked as above; archived numerical certificates were not replayed.

| Source or review | SHA-256 | Imported scope |
| --- | --- | --- |
| `msg/multi-vector-restriction-and-cubic-twelve-repair.md` | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Exact restriction and coefficient evaluation |
| `msg/two-variable-kernel-fiber-and-restriction-review.md` | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` | Accepted scope of that complete source |
| `msg/two-variable-common-kernel-progress.md` | `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345` | Prior cone and actual chain-product convention |
| `msg/two-variable-common-kernel-review.md` | `c3eeafdb1626448de317be8154212f6686248413894dd105072b4395ea2c574e` | Accepted one-vector foundation |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Complete bottom obstruction and common coefficient open |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` | Accepted weighted criterion |
| `input/upstream/work/strong-hyperplane-jordan-audit.md` | `ce559bbf8071972b54e7c737c8dbae1c192ec6d36e3c7e0a132fc01f3c8b7f73` | Strong hyperplane support and endpoint isomorphism |
| `input/upstream/work/constructive.md` | `fe0ebd7ab364def274abfa43652fb4bc3e2a0e1325f3156ec33c22758a8524a5` | Finite strong-eleven existence only |
| `input/upstream/work/g2-port-independent-review.md` | `332110e0d0d61d6f19405e79e99edde80b6c0f6f77b624437e0dca4d0161ea01` | Independent acceptance of that finite premise |
| `msg/two-primary-resumption-handoff.md` | `cf1d927e7d15d13704f9097799e2224b5d8ee10c61c92f7ff9a8cd713aede694` | Question and provenance only |

The main theorem neither imports the new stronger weighted-socle proposal nor derives a zero-index endpoint from all-dimensional cubic RC. The endpoint input at thirteen and the actual two-primary construction are finite results. The weighted sufficient mechanism supplies no missing uniform endpoint witness, no automatic strong odd base, no additional RC range, and no resolution of the universal objective.
