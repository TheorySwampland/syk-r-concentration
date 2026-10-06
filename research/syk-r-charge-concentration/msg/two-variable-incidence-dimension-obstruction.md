# Parameter-dimension obstruction to the unpruned incidence bound

Date: 2026-10-06. Author: Lacia, `/root/generic_obstruction`. Status: complete analytic source, awaiting fresh whole-source review. The parent requested a scope check after the positive secondary examples and emphasized that removal of proper coefficient loci may repair the incidence method. That distinction is retained below. No numerical rank trial, coefficient search, differential-matrix construction, or certificate replay was performed. The Markdown style skill is applied.

The unpruned sufficient inequality from `two-variable-mixed-incidence.md` cannot hold uniformly on good weighted blocks. In the ordinary cubic block with twelve old variables, it fails on a dense bottom-class stratum for every good old tuple, even allowing the full actual secondary operation and variation of the old tuple. This is an obstruction to that particular dimension test, not to actual two-variable induction or to a refined projection argument.

## Notation and the universal ceiling

Fix a good old block, and use the accepted notation

$$
U=H^\ell,\quad u=\dim U>0,\qquad
P=A^{q-1},\quad p=\dim P,\qquad
Q=A^{q-2},\quad e=\dim Q.
$$

For $[a]\in\mathbb P(U)$, let $\rho(a)$ and $\epsilon(a)$ be the primary and odd evaluation ranks. Put $P_a=\ker f_a$, $m(a)=\dim P_a=p-\rho(a)$, and let $Y_a\subset P_a^2$ be the zero locus of the actual secondary after quotienting by all direct odd actions. Its codimension is $\eta(a)$.

Since $(0,0)\in Y_a$, one always has

$$
0\le\eta(a)\le2m(a).
$$

Thus the exact bad-fiber codimension has the elementary parameter ceiling

$$
\boxed{\ 2\rho(a)+\epsilon(a)+\eta(a)\le2p+e.\ }
\tag{1}
$$

This already follows from the exact fiber interpretation: the bad coefficient fiber contains the zero triple and lies in an affine coefficient space of dimension $2p+e$.

The actual alternating secondary gives a stronger bound. Every linearly dependent pair $(B,C)$ in $P_a^2$ has $\kappa_a(B,C)=0$. If $m\ge1$, the dependent-pair locus has dimension $m+1$: it is the cone of $m\times2$ matrices of rank at most one. Therefore

$$
\boxed{\ \eta(a)\le m(a)-1\quad(m(a)\ge1),\ }
\tag{2}
$$

and $\eta(a)=0$ if $m(a)=0$. In the first case,

$$
2\rho+\epsilon+\eta\le p+\rho+\epsilon-1.
\tag{3}
$$

The estimate uses the actual zero locus, not the dimension of its target. It does not assert that the dependent-pair component is the only or largest component.

## Relative product on a dense stratum

For a fixed old tuple, $f_a$ and $g_a$ depend linearly on $a$. Their maximal-rank loci have a nonempty common open $\mathcal V\subset\mathbb P(U)$. At any point of that open, every tangent direction $v\in U$ satisfies the kernel-to-cokernel derivative conditions

$$
f_v(P_a)\subseteq\operatorname{im}f_a,
\qquad g_v(Q_a)\subseteq\operatorname{im}g_a.
$$

Pairing against the respective dual cokernels says that every $v\in U$ annihilates both summands of the accepted relative-product space $\mathcal C_a\subset U^*$. The cohomology pairing is perfect. Hence

$$
\boxed{\ \mathcal C_a=0\quad([a]\in\mathcal V).\ }
\tag{4}
$$

This is compatible with large relative-product spaces on lower evaluation-rank strata; it makes no assertion about those strata. Refine $\mathcal V$ by the constructible value of $\eta$ and take a dense locally closed piece $S$. Then

$$
\dim S=u-1.
$$

If $u>2p+e$, equations (1) and (4) show that the pointwise sufficient inequality

$$
2\rho+\epsilon+\eta+\dim\mathcal C_a\ge u
\tag{5}
$$

fails throughout this dense piece. Its class-stratum version also fails:

$$
\dim S=u-1\ge2p+e\ge2\rho+\epsilon+\eta.
\tag{6}
$$

No larger lower bound on the actual $\eta$ can repair (5) or (6) in this range, because (1) is an absolute ceiling for the unpruned fiber.

## Actual derivative improvement

The ceiling can be sharpened using a physical gauge subspace, although that sharpening is not needed for the cubic example. Let

$$
J_\delta=\{\iota_v\delta:v\in X^*\}\subset P,
\qquad j=\dim J_\delta.
$$

Contraction gives $d\iota_v+\iota_vd=\mu_{\iota_v\delta}$, so $J_\delta\subset P_a$ for every class. If $B=\iota_v\delta$ and $dc=Ca$, the same identity gives

$$
Bc-C\iota_va=d\iota_vc+(\iota_vC)a.
\tag{7}
$$

The first term is an incoming boundary, and $\iota_vC$ is a permitted odd coefficient of degree $q-2$. Thus the secondary modulo all odd actions descends to $(P_a/J_\delta)^2$. Put $n=m-j$. If $n\ge1$, the dependent-pair argument in this quotient gives

$$
\eta(a)\le n-1=m-j-1;
\tag{8}
$$

if $n=0$, the projected secondary is zero and $\eta(a)=0$.

The global primary-action kernel can be larger than $J_\delta$. A primary action vanishing on all cohomology does not by itself make its secondary leg an odd-action gauge. Formula (7) is the specific identity justifying this quotient by $J_\delta$; no analogous assertion for the whole global primary kernel is made.

## Cubic twelve-variable obstruction

Now take $q=3$, $r=1$, and old auxiliary dimension $s=12$. A good old cubic has cohomology supported in $[5,7]$. In the residue class of degree five, the chain degrees are $2,5,8,11$. Since all its cohomology is confined to degree five, its fixed Euler index gives

$$
u=h^5
=\binom{12}{5}-\binom{12}{2}-\binom{12}{8}+\binom{12}{11}
=792-66-495+12=243.
\tag{9}
$$

This retains the incoming maps; it is not a chain-level injectivity assumption. The actual coefficient spaces are

$$
P=\Lambda^2\mathbf C^{12},\quad p=66,
\qquad Q=\mathbf C^{12},\quad e=12,
$$

so

$$
2p+e=144<243=u.
\tag{10}
$$

Therefore the unpruned pointwise and dense-stratum sufficient inequalities fail for every good old cubic at $s=12$, whatever its actual secondary tensor is.

The old good locus is nonempty by an accepted explicit premise. The archived eleven-variable cubic $D$ in `strong11-torus-seed.md` has cohomology polynomial $243t^5(1+t)$, as independently accepted by its seed/port audit and complete review. Put the same cubic on $V_{11}\oplus\mathbf Cz$ with $z$ free. Tensoring its actual complex with $\Lambda(z)$ gives a good twelve-variable old tuple with polynomial

$$
243t^5(1+t)^2.
\tag{11}
$$

No certificate is rerun here. Only the already accepted strong-eleven conclusion is imported, not its tensor-compatibility statement.

Actual two-variable extension succeeds over this same base. Choose $B=C=0$ and $E=z$. Multiplication by $z$ maps the old bottom $H_D^5$ injectively to $zH_D^5$. The exact criterion therefore applies. Equivalently, the new actual cubic is

$$
D+xyz
$$

on fourteen variables. The three-variable volume complex has cohomology in degrees one and two, so tensoring directly gives support $[6,8]$, exactly the required next window. This successful extension and (10) coexist: failure of the unpruned sufficient inequality is not failure of induction.

## Varying the old tuple

Let $\Omega$ be any nonempty old-good open at fixed block parameters, with dimension $d$. Its bottom cohomology bundle has constant rank $u$. On rank charts, the projective bundle $\mathbb P_\Omega(U)$ has dimension $d+u-1$ and is irreducible. Choose a dense locally closed stratum where $\rho,\epsilon,\eta$ are constant. The varying-base sufficient condition from the accepted criterion asks

$$
\dim\Sigma-d<2\rho+\epsilon+\eta.
\tag{12}
$$

Its left side is $u-1$ on this dense stratum, whereas the right side is at most $2p+e$. Thus (12) fails whenever $u>2p+e$. In particular, varying the old cubic in its twelve-variable good open does not evade (9)--(10). This concerns the specified unpruned inequality; it is not a claim that the bad projection dominates the total coefficient space.

## Why projection geometry remains available

Large incidence dimension may be carried by large projective kernel fibers over a proper coefficient locus. The successful example above realizes this within actual principal complexes. Restrict the new coefficients to the line

$$
B=C=0,\qquad E=\lambda z.
$$

For $\lambda\ne0$, the bottom stack is injective. At $\lambda=0$, its kernel is all of $U$, of dimension $243$. The bad incidence on this line is exactly $\mathbb P(U)\times\{0\}$, of dimension $242$, while its bad coefficient image is a single proper point. Any argument retaining only class-side fiber codimensions loses this distinction.

Another legitimate refinement is to remove proper coefficient loci before bounding incidence. Let

$$
P_0=\ker\bigl(P\longrightarrow\operatorname{Hom}(U,U^*)\bigr)
=\bigcap_{[a]\in\mathbb P(U)}P_a.
$$

If $\dim(P/P_0)\ge2$, primary pairs independent modulo $P_0$ form a dense coefficient open. The incidence over a class is empty in this open whenever $\dim(P_a/P_0)<2$. In particular, a dense class stratum with $P_a=P_0$ is then irrelevant to generic independent primary pairs, despite obstructing the unpruned dimension test. This assertion does not assume $P_a=P_0$ for the twelve-variable cubic. Establishing that actual evaluation-rank statement remains a separate question.

Removing such loci can also discard the dependent-pair components used in (2) or (8). The original $\eta$ upper bounds need not apply to the secondary solvability locus restricted to the chosen coefficient open. Nor may one quotient its secondary by all of $P_0$ without a separate identity: only the derivative subspace was proved to be gauge in (7).

Thus the result rules out uniform reliance on (5), (6), or (12) with their original unpruned fibers. It leaves refined coefficient opens, subtraction of projective kernel-fiber dimensions, and direct constructions available. It supplies neither a counterexample to GCW/RC nor a general replacement existence theorem.

## Source binding

The complete mixed-incidence source and review were read at SHA-256 `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` and `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b`. The complete exact two-variable criterion and its complete review retain hashes `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` and `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`; their earlier full reads are reused.

The following complete archived files were newly read and hashed. Only the strong-eleven conclusion is used.

| Source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/strong11-torus-seed.md` | `e5ea47a912f3d84aa080617be49c21ed0066b8a77024f251aa3a063ef862d1e5` |
| `input/upstream/work/strong11-torus-port-audit.md` | `84e5a3e174af0309dde3e36c8bdeffeb2bca6f45585067506787f7dbbe103027` |
| `input/upstream/work/strong11-torus-self-independent-review.md` | `c3618e473f2a3673661b0f7a644c8a3a6dd4c49cc66e314ea0fc976e85e67e08` |

An uninvolved complete review is required before promotion. No existing frozen source, review, input, certificate, or aggregate was edited, and no commit was made.
