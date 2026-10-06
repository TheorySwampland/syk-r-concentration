# The eighteen-variable septic length-two block

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: complete analytic construction, frozen for fresh whole-source review, conditional only on acceptance of the separately frozen [strong-seventeen certificate](septic-strong17-torus.md). The parent proposed the strong-seventeen route after the initial analytic audit; the author proposed the torus decomposition and executed its one authorized candidate. The parent, author, and `novel_bridge` checked the depth and two-string specialization. These are contributor checks. The separate certificate requires independent reconstruction, and this entire assembly requires an uninvolved audit before promotion. No matrix from the eighteen-variable block was constructed or probed.

## Result and exact map

Let $X$ have dimension eighteen. There is a nonempty coefficient open of actual pairs

$$
(\sigma,\rho)\in\Lambda^7X\oplus\Lambda^5X
$$

on which the map

$$
\boxed{
T_2:\Lambda^6X\oplus\Lambda^4X\longrightarrow
\Lambda^{13}X\oplus\Lambda^{11}X,
\qquad
(\alpha,\beta)\longmapsto
(\sigma\alpha,\rho\alpha+\sigma\beta)
}
\tag{1}
$$

is injective. This is exactly multiplication by $\sigma+t\rho$ at degree six in $\mathbf C[t]/(t^2)\otimes\Lambda X$, with $|t|=2$. Its source dimension is $18564+3060=21624$ and target dimension is $8568+31824=40392$. The even variable introduces no additional wedge sign.

The proof uses an actual seventeen-variable strong septic with inherited quadratic depth. It does not replace a relative cohomology action by a generic matrix. The strong existence is the one new finite premise; the depth and the eighteen-variable injection then follow analytically.

## Cheapest sufficient strong premise

An actual septic $S$ on a seventeen-dimensional $U$ is strong precisely when

$$
S:\Lambda^5U\xrightarrow{\sim}\Lambda^{12}U,
\tag{2}
$$

because lower-degree kernels extend to degree five and exterior duality handles the upper degrees. This gives cohomology support $[6,11]$. The pairing representing (2) is alternating of even size $\binom{17}{5}=6188$, so elementary skew parity does not prohibit it.

The [torus certificate source](septic-strong17-torus.md) supplies one rational $S$ satisfying (2), subject to its independent replay and whole-source acceptance. Its complete critical pairing decomposes into thirty-one blocks, each at most $252$ dimensional; all recorded determinants are nonzero modulo $65521$. It specifies the same $734$ actual integer coefficients in every block. No assertion of $\mathfrak{sl}_2$ invariance or independent block entries is used.

Nonvanishing of the determinant in (2) is a nonempty open condition in the full seventeen-variable septic coefficient space. That full open is the premise needed for depth inheritance. The particular torus witness itself need not satisfy a prescribed quadratic-depth condition.

## Inherited depth requires no further determinant

The accepted critical septic theorem gives strong existence on dimension fifteen, and its section-8 inheritance chain

$$
7\longrightarrow11\longrightarrow15\longrightarrow19
$$

supplies a strong fifteen-variable septic of full depth two. Stop at dimension fifteen. Its old strong bottom is five. Apply the accepted depth inheritance theorem to an independently strong target in dimension seventeen, adding two variables, so

$$
q=7,\qquad h=2,\qquad d=1,\qquad d+2h=5\le6=q-1.
$$

The full strong open from (2) intersects the nonempty depth open from that theorem. Consequently, for a prescribed rank-sixteen quadratic $L\in\Lambda^2U$, there is an actual strong $S$ on $U$ such that the same $L$ satisfies

$$
\boxed{
L^2:H_S^6\hookrightarrow H_S^{10},
\qquad
L:H_S^7\hookrightarrow H_S^9.
}
\tag{3}
$$

This uses the exact cutoff and the full coefficient-space intersection in the accepted theorem. It does not assert strongness of a spectator extension or preservation of the displayed torus formula. Only the first map in (3) is needed for (1); the second is recorded because the same pair has full depth two. No additional cohomology matrix or depth determinant needs to be certified.

## Literal eighteen-variable witness

Write $X=U\oplus\mathbf Cy$ and choose

$$
\sigma=S,\qquad \rho=yL^2.
\tag{4}
$$

These are actual forms of degrees seven and five. Put the auxiliary $y$ on the left and write

$$
\alpha=\alpha_6+y\alpha_5,
\qquad
\beta=\beta_4+y\beta_3,
$$

where all displayed coefficient forms are old forms on $U$. The two rows of (1) become exactly

$$
S\alpha_6-yS\alpha_5,
\qquad
S\beta_4+y(L^2\alpha_6-S\beta_3).
\tag{5}
$$

The two minus signs arise from the odd septic crossing $y$; $L^2$ has even degree. If (5) vanishes, (2) gives $\alpha_5=0$. Lower-degree injectivity gives $\beta_4=0$. The remaining equations are

$$
S\alpha_6=0,\qquad L^2\alpha_6=S\beta_3.
$$

Thus $L^2[\alpha_6]=0$ in $H_S^{10}$. The first injection in (3) gives $[\alpha_6]=0$ in $H_S^6$. There is no incoming differential in degree six because $6<7$, so $\alpha_6=0$ as a form. Lower injectivity then gives $\beta_3=0$. All source components vanish, proving (1).

The same witness has $\sigma:\Lambda^5X\to\Lambda^{12}X$ injective: split a degree-five form into old degree five and $y$ times old degree four and use (2) and lower injectivity. Equivalently, adjoining the free spectator to $S$ gives $\operatorname{supp}H_\sigma\subseteq[6,12]$, the ordinary closed septic window on eighteen variables.

The entries of (1) are linear in the actual common coefficient pair. Its full-column-rank locus is open in the irreducible pair space. The witness (4) makes that locus nonempty. Thus it can be intersected with the other separately proved coefficient opens needed by an auxiliary assembly; the final tuple need not retain the special form (4).

Injectivity also holds in every smaller weighted degree in the length-two block. A nonzero kernel vector at degree $d<6$ could be right-wedged with a monomial of degree $6-d$ that is nonzero on one of its nonzero components. The resulting component has exterior degree at most six, below eighteen, so such a monomial exists. Distinct $t$ powers remain independent and multiplication by $\sigma+t\rho$ commutes with that right-wedging in the needed associative equation. This would contradict (1).

## Relative cohomology interpretation

For any $\sigma$ that is injective on $\Lambda^4X$, projection to $\alpha$ identifies the kernel in (1) with

$$
\ker\bigl(\rho:H_\sigma^6\longrightarrow H_\sigma^{11}\bigr).
\tag{6}
$$

There is no incoming septic boundary in degree six, so $H_\sigma^6=\ker(\sigma:\Lambda^6X\to\Lambda^{13}X)$. For a cycle $\alpha$, its product $\rho\alpha$ is a cycle because $\sigma\rho=-\rho\sigma$. The second row can be solved exactly when that class lies in the image-zero class of $H_\sigma^{11}$, and its $\beta$ is then unique by the degree-four injection. This retains the outgoing map $\sigma:\Lambda^{11}X\to\Lambda^{18}X$ in the definition of target cohomology.

When $\sigma$ has its generic closed window $[6,12]$, exactness below that window and duality give

$$
\dim H_\sigma^6=\binom{18}{6}-\binom{18}{5}=9996,
\qquad
\dim H_\sigma^{11}=\binom{18}{11}-\binom{18}{4}-1=28763.
$$

Equation (4) is an actual construction proving injection in (6). These dimensions are not being used to assume genericity of its entries.

## Prior boundary and application scope

The accepted [sixteen-variable assembly](septic-sixteen-auxiliary-extension.md) uses the analogous strong-fifteen plus one-spectator witness in one lower degree. The [block-closure source](one-quadratic-block-closure.md) records that construction uniformly. Moving directly from strong fifteen to three spectators with coefficients depending only on its one quadratic would encounter the already proved five-auxiliary parity obstruction after realizing $t$ by two physical variables. The present argument uses independently proved strong existence at seventeen and then one spectator; it does not assert that the obstructed five-variable family was repaired.

Likewise a smaller strong-thirteen determinant, by itself, would not supply strong seventeen: the inheritance theorem requires independently strong existence at the target and transfers depth only after that premise is available. The archive search found no accepted strong-seventeen septic certificate. The new determinant supplies precisely that missing sufficient premise, rather than a claim about every coefficient or an all-dimensional recursion.

For the dimension-$41$ septic construction, the separately frozen `septic-eighteen-auxiliary-criterion.md` requires this length-two injection, its length-one companion, and a separately certified cubic-septic product condition for the length-three block. This note proves the length-two premise and supplies a compatible nonempty length-one open. It does not recertify that product or by itself accept the complete dimension-$41$ assembly. All physical coefficients and incoming boundaries in that assembly remain governed by its own exact one-operator model and whole-source review.

## Frozen premise

| Source | SHA-256 | Role |
| --- | --- | --- |
| `msg/septic-strong17-torus.md` | `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52` | New actual strong premise; independently reconstructed review required |
| Its generator | `2760b927ef783083214734e15676030442a6d3abe8a81ac2ade771ae9519f171` | One authorized trial |
| Its retained full arrays | `60536081129fb0da634d38a5e7fe9b191910c6e42de1e996e984e5cdd1ebedae` | Thirty-one nonzero modular determinants |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` | Accepted strong fifteen and intermediate depth-two input |
| Its scaling fresh review | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` | Accepted premise review |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | Exact depth inheritance and full-space openness |
| Its fresh review | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` | Accepted theorem review |

The new strong source was proved and run in this task. The exact inherited-depth statement and relevant old seed passage were read; their accepted certificates were not replayed. The new whole-source reviewer must bind both the independent strong-seed reconstruction and this complete analytic consequence before promotion.
