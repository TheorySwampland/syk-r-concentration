# A sixteen-variable auxiliary extension for septic concentration

Date: 2026-10-06. Author: Lacia, /root/novel_bridge. Status: complete analytic assembly, frozen for a fresh uninvolved whole-source review. The cubic-septic corank-two product is a separately source-bound premise with its own independent replay and proof review. This assembly contains no matrix construction, rank computation, or certificate replay.

The parent proposed testing the sixteen-variable extension and perturbing its residual kernel. The author derived the relative-cokernel test and the strong-fifteen length-two witness. The child /root/novel_bridge/width_literature identified the accepted reconstruction theorem that supplies the repair, and independently checked its application with a further checker. The child /root/novel_bridge/matching_probe independently checked the length-one and length-two witnesses and their accepted depth premise. These participants are contributors, not fresh reviewers of this assembly. The previous dimension-33, 35, and 37 source remains unchanged.

## Statement

There is a nonempty open of actual septic coefficients on dimension 39 for which

$$
\boxed{\operatorname{supp}H_C\subseteq[16,23].}
\tag{1}
$$

Consequently GCW and the fixed RC statement hold at $(q,N)=(7,39)$.

More precisely, take any strong septic $D$ on a 23-dimensional space $V$, of depth two for one actual quadratic $L\in\Lambda^2V$. Such pairs exist by the accepted strong-seed and depth assembly in the [eight-variable source](odd-q-eight-auxiliary-extension.md). Let $X$ have dimension sixteen. A nonempty open of actual triples

$$
(\sigma,\rho,\Psi)\in
\mathcal P=\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X
$$

makes

$$
\boxed{C=D+\sigma+L\rho+L^2\Psi}
\tag{2}
$$

satisfy (1). Every summand has exterior degree seven. The coefficient open in $\mathcal P$ depends only on the possible old string types, so the argument works for every such pair $(D,L)$.

The one new finite-rank premise is the [sixteen-variable product theorem](cubic-septic-product-sixteen.md):

$$
\boxed{
\operatorname{corank}\bigl((\Psi\sigma):
\Lambda^3X\longrightarrow\Lambda^{13}X\bigr)=2
}
\tag{3}
$$

on a nonempty open in the full pair space. The product theorem has its own integer coefficient and bounded certificate. This proof imports precisely (3), not any unverified rank of an auxiliary block or physical septic matrix. Acceptance of that separately reviewed premise is required in addition to the whole-source review of this assembly.

## Exact model and complete maximal map

The old cohomology is supported in $[9,14]$. Depth two and exterior duality make its homogeneous quadratic strings have centers 11 or 12. Thus their possible bottom and length pairs are

$$
(a,r)=(9,3),(10,3),(10,2),(11,2),(11,1),(12,1).
\tag{4}
$$

Indeed depth gives center at least 11; self-adjointness of the even operator under the top pairing sends a center $c$ to $23-c$, giving center at most 12. Support limits the length to three. Zero multiplicities in this list cause no problem.

The accepted one-even-operator theorem in the [nonic foundation](nonic-seed-bridge.md) computes the actual cohomology of (2) by the direct sum of the shifted complexes

$$
R_r\otimes\Lambda X,\qquad
R_r=\mathbb C[t]/(t^r),\qquad |t|=2,\qquad
\delta=\sigma+t\rho+t^2\Psi.
\tag{5}
$$

The theorem applies uniformly at odd differential degree seven and includes the coefficient with $t$-power zero. It provides the exact cohomology model, so no higher transfer term is discarded by an unsupported degeneration assertion.

Ordering old variables before auxiliary variables gives the same sign $(-1)^{a+2j}=(-1)^a$ on every component of a string starting in degree $a$. Removing that common nonzero factor gives (5). Auxiliary coefficients below are always placed on the left of their input, and $t$ is even.

To prove (1), first remove every physical degree $p\le15$. Its incoming source in the exact model would have degree $p-7\le8$, below every old bottom in (4). Thus injection of the outgoing model maps suffices. The largest necessary offsets at lengths one, two, and three are respectively $4,5,6$, using the smaller starts $11,10,9$.

Injection at each largest offset gives injection at every smaller offset for that length. If a nonzero kernel vector $u=\sum_jt^ju_j$ occurs at offset $d$, right-wedge it with an auxiliary monomial of degree $d_{\max}-d$ that is nonzero on one nonzero component. Such a monomial exists because the resulting exterior degree is at most six, below sixteen. Distinct powers of $t$ cannot cancel; associativity gives $\delta(ub)=(\delta u)b=0$ at the largest offset, a contradiction.

The three literal maximal maps are

$$
\begin{aligned}
T_1:\Lambda^4X
&\longrightarrow\Lambda^{11}X,
&
\alpha&\longmapsto\sigma\alpha,
\\
T_2:\Lambda^5X\oplus t\Lambda^3X
&\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X,
&
(\alpha,\beta)&\longmapsto
(\sigma\alpha,\ \rho\alpha+\sigma\beta),
\\
T_3:\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X
&\longrightarrow\Lambda^{13}X\oplus t\Lambda^{11}X
\oplus t^2\Lambda^9X,
&
(\alpha,\beta,\gamma)&\longmapsto
(\sigma\alpha,\ \rho\alpha+\sigma\beta,
\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{6}
$$

All target rows are present. The omitted products have $t$-power at least the string length. No coefficient in (6) is an independent matrix entry.

## A strong-fifteen witness for the first two maps

The accepted [critical septic source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure.md) proves strong existence on dimension fifteen. Its Section 8 applies the depth inheritance theorem along

$$
7\longrightarrow11\longrightarrow15\longrightarrow19.
$$

Each step has $d=2$, $h=2$, and $d+2h=6=q-1$. Stopping at fifteen therefore supplies an actual pair $(S,\omega)$ on a fifteen-dimensional space $U$, with

$$
\operatorname{supp}H_S\subseteq[5,10],
\qquad
S:\Lambda^4U\xrightarrow{\sim}\Lambda^{11}U,
\qquad
\omega^2:H_S^5\hookrightarrow H_S^9.
\tag{7}
$$

This uses the intermediate inherited depth, not an unjustified jump from dimension seven to fifteen. Lower multiplication maps by $S$ in degrees at most three are injective: a nonzero lower kernel could be right-wedged nontrivially up to degree four.

Split

$$
X=U\oplus\mathbb Cy,\qquad
\sigma=S,\qquad \rho=y\omega^2.
\tag{8}
$$

The coefficient $\Psi$ is arbitrary for $T_1$ and $T_2$.

For $T_1$, write its source as $\alpha_4+y\alpha_3$, with old forms on $U$. Multiplication by $S$ gives

$$
S\alpha_4-yS\alpha_3.
$$

The two summands have different $y$-degrees. Their separate vanishing and (7) force both inputs to be zero. Thus the length-one open is nonempty.

For $T_2$, write

$$
\alpha=\alpha_5+y\alpha_4,\qquad
\beta=\beta_3+y\beta_2.
$$

With $y$ written on the left, the exact two output rows become

$$
\sigma\alpha=S\alpha_5-yS\alpha_4,
\qquad
\rho\alpha+\sigma\beta
=S\beta_3+y(\omega^2\alpha_5-S\beta_2).
\tag{9}
$$

The minus signs arise from moving the odd septic $S$ past $y$. The even form $\omega^2$ introduces no sign.

If (9) vanishes, critical injectivity gives $\alpha_4=0$ and lower injectivity gives $\beta_3=0$. Also $S\alpha_5=0$ and

$$
\omega^2\alpha_5=S\beta_2.
$$

Thus $\omega^2[\alpha_5]=0$ in $H_S^9$. The last injection in (7) forces $[\alpha_5]=0$ in $H_S^5$. There is no incoming boundary in degree five, because $5<7$, so $\alpha_5=0$. Now $S\beta_2=0$, and lower injectivity gives $\beta_2=0$. Every input vanishes, proving that the length-two open is nonempty.

## A generic septic has the required reconstruction property

There is a nonempty open $\mathcal U\subset\Lambda^7X$ with both of the following properties:

$$
\sigma:\Lambda^4X\hookrightarrow\Lambda^{11}X,
\qquad
\boxed{
\alpha\Lambda^5X\subseteq\sigma\Lambda^4X
\ \Longrightarrow\ \alpha=0
\quad\text{for }\alpha\in\Lambda^6X.
}
\tag{10}
$$

This is an application of the accepted [principal image reconstruction theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-reconstruction-and-annihilator-tail.md), with

$$
(N,q,u,a,t)=(16,7,4,6,5).
$$

Its deterministic hypotheses require injection in degree four both on $X$ and for generic line quotients. The theorem's usual uniform dimension range does not supply the latter at dimension sixteen; the separately accepted critical-fifteen theorem supplies it here. The following argument records that point explicitly.

Fix one line $\mathbb Cy\subset X$ and pull the nonempty critical coefficient open on $X/\mathbb Cy$ back under the surjective projection

$$
\Lambda^7X\longrightarrow\Lambda^7(X/\mathbb Cy).
$$

This gives a nonempty full open of $\sigma$. For any such $\sigma$, injection on $\Lambda^4X$ follows by decomposing $\sigma=S+y\theta$ and a putative kernel as $\alpha_4+y\alpha_3$. Reduction modulo $y$ gives $S\alpha_4=0$, hence $\alpha_4=0$. The remaining equation gives $S\alpha_3=0$, hence $\alpha_3=0$. Moreover, the set of lines on whose quotient the critical degree-four map is invertible is open and contains $\mathbb Cy$. Thus it is a nonempty open of lines for this fixed $\sigma$.

Now suppose $\alpha\Lambda^5X\subseteq\sigma\Lambda^4X$. Injectivity of $\sigma$ on $\Lambda^4X$ defines a unique linear map

$$
Q:\Lambda^5X\longrightarrow\Lambda^4X,
\qquad
\alpha x=\sigma Q(x).
$$

For every good quotient line $\mathbb Cv$ and every $x=vz$, reducing this equation modulo $v$ makes its left side zero. Quotient injectivity gives $Q(vz)\in v\Lambda^3X$. This factor-preserving condition is closed in $[v]$; equivalently, $vQ(vz)=0$ is polynomial in $v,z$. It therefore holds for every line.

For a decomposable five-volume, its image under $Q$ is divisible by each of its five independent factors. A four-form with that property is zero. Decomposable volumes span $\Lambda^5X$, so $Q=0$. Hence $\alpha\Lambda^5X=0$, forcing $\alpha=0$ by multiplying a nonzero degree-six monomial coefficient by a disjoint five-monomial. This proves (10) on the stated nonempty coefficient open.

In particular, for every $\sigma\in\mathcal U$ and every nonzero $\alpha\in\Lambda^6X$, some actual quintic $\rho$ satisfies

$$
\rho\alpha\notin\sigma\Lambda^4X.
\tag{11}
$$

There is no claim that degree-four injectivity alone implies this reconstruction property at every individual $\sigma$.

## The product leaves exactly one kernel direction

Choose $(\Psi,\sigma)$ in the intersection of three nonempty opens in the full irreducible pair space:

* The product corank-two open (3).
* The cubic concentration open on sixteen variables.
* The inverse image of $\mathcal U$ under projection to the septic factor.

The second condition is supplied by the accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex). Its window is $[7,9]$, so in particular

$$
\ker(\Psi:\Lambda^6X\to\Lambda^9X)=\Psi\Lambda^3X,
\qquad
\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi.
\tag{12}
$$

These retain the actual incoming cubic images. No property of the particular integer product witness beyond nonemptiness of its open is required.

Put $T=\Psi\sigma$. Product corank two implies that

$$
T:\Lambda^2X\longrightarrow\Lambda^{12}X
\quad\text{is injective}.
\tag{13}
$$

Indeed, if a nonzero quadratic $\gamma$ satisfies $T\gamma=0$, the whole subspace $\gamma X\subset\Lambda^3X$ lies in $\ker T$. A nonzero quadratic has at most two independent linear wedge annihilators: three such factors would force a degree-two form to be divisible by a degree-three volume. Therefore $\dim(\gamma X)\ge16-2=14$, contradicting the two-dimensional kernel in (3).

Since $\Psi$ is in the cubic kernel of $T$, choose $a\in\Lambda^3X$ so that

$$
\ker(T:\Lambda^3X\to\Lambda^{13}X)=
\operatorname{span}\{\Psi,a\}.
\tag{14}
$$

The second equality in (12) gives

$$
\alpha_0=\Psi a\ne0.
\tag{15}
$$

At $\rho=0$, the third map in (6) is

$$
M_0(\alpha,\beta,\gamma)=
(\sigma\alpha,\ \sigma\beta,\ \Psi\alpha+\sigma\gamma).
$$

If $M_0(\alpha,\beta,\gamma)=0$, multiplying its last row on the left by $\Psi$ gives $T\gamma=0$. Thus $\gamma=0$ by (13). Equation (12) gives $\alpha=\Psi b$ for some $b\in\Lambda^3X$. Its first row becomes $\sigma\Psi b=-Tb=0$, so (14) gives $\alpha\in\mathbb C\alpha_0$. Its second row and (10) give $\beta=0$. Conversely, $(\alpha_0,0,0)$ is visibly killed by every row. Consequently

$$
\boxed{\ker M_0=\mathbb C(\alpha_0,0,0).}
\tag{16}
$$

## An actual quintic removes the remaining kernel

By (11), choose an actual quintic $\rho$ such that

$$
\rho\alpha_0\notin\sigma\Lambda^4X.
\tag{17}
$$

Vary the actual coefficient from zero to $\varepsilon\rho$, keeping the chosen $\Psi,\sigma$ fixed. The length-three map is

$$
M_\varepsilon=M_0+\varepsilon M_1,\qquad
M_1(\alpha,\beta,\gamma)=(0,\rho\alpha,\rho\beta).
$$

On the generator in (16),

$$
M_1(\alpha_0,0,0)=(0,\rho\alpha_0,0).
$$

This vector belongs to $\operatorname{im}M_0$ exactly when $\rho\alpha_0\in\sigma\Lambda^4X$. Necessity follows from the second row of $M_0$; sufficiency uses an input $(0,\beta,0)$ with $\sigma\beta=\rho\alpha_0$. Thus (17) gives a nonzero map from the one-dimensional kernel to the cokernel.

Here is the finite-dimensional perturbation argument in full. Choose a complement to $\ker M_0$ in the source. On that complement $M_0$ is injective, so choose target coordinates in which its corresponding square block is invertible. Choose an additional target functional annihilating $\operatorname{im}M_0$ and nonzero on $M_1(\alpha_0,0,0)$; this exists by (17). The determinant of the minor formed by these rows and all source columns has coefficient of $\varepsilon$ equal to that nonzero functional value times the invertible old determinant. All other contributions to that coefficient vanish because the kernel column and the extra functional row are zero at $\varepsilon=0$.

This minor is therefore a nonzero polynomial in $\varepsilon$. For generic $\varepsilon$, $M_\varepsilon$ has full column rank. This proves that the length-three injectivity open is nonempty in the full actual coefficient space $\mathcal P$, without constructing its matrix or selecting independent block entries.

## Assembly and generic RC

Each of $T_1,T_2,T_3$ is polynomial in the same actual triple $(\sigma,\rho,\Psi)$. Each injectivity condition is open in the common irreducible affine space $\mathcal P$. The separate witnesses above make all three opens nonempty, so their finite intersection is nonempty.

The strong-fifteen witness for the first two maps and the perturbed product witness for the third map need not coincide. They establish nonemptiness of separate opens; irreducibility supplies one simultaneous triple with all three properties. In particular no final coefficient is required to satisfy both special witness formulas.

For that triple, the maximal-map argument gives injection on every old string in all physical degrees at most fifteen. There are no incoming model differentials in that range, so the exact model and its graded cohomology isomorphism give

$$
H_C^p=0\qquad(p\le15).
$$

Actual exterior duality on dimension 39 gives the corresponding vanishing for $p\ge24$. The remaining support is $[16,23]$, exactly

$$
\left[\frac{39-7}{2},\frac{39+7}{2}\right].
$$

The finitely many forbidden-degree cohomology vanishings are open in the full septic coefficient space: each cohomology dimension is its fixed chain dimension minus the ranks of the incoming and outgoing polynomial differential matrices. The constructed actual coefficient lies in their intersection. Hence they hold on a nonempty full coefficient open, not just on the displayed common-quadratic family.

The accepted GCW-to-RC argument in the frozen conjecture baseline gives the required multiplicities in the nonzero-index residues. The closed-window endpoints may survive in the zero-index residue, as permitted by the fixed statement. No strongness of $C$ is asserted.

## Scope and frozen dependency

The preceding reviewed result gives septic GCW at dimensions $33,35,37$. This assembly adds the single dimension $39$, after its own complete review and the separate product-premise review. Together with the prior accepted range and the separately established dimensions $29,31$, the covered set is

$$
\{7,8,\ldots,27\}\ \cup\ \{29,31,33,35,37,39\}.
$$

Dimension 28 remains the first uncovered septic dimension. This proof does not fill the intervening even dimensions, produce a strong output, or establish an all-dimensional recursion.

The exact main dependencies are bound below. The product code and retained output are listed only to identify the separately reviewed premise; they were not executed by this author.

| Source or artifact | SHA-256 |
| --- | --- |
| msg/nonic-seed-bridge.md | fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81 |
| msg/nonic-seed-bridge-review.md | 077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800 |
| msg/odd-q-eight-auxiliary-extension.md | 917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4 |
| msg/septic-larger-auxiliary-extension.md | fa8207fb2507bb7454248130e443086ab2e60c1e2750bf3e26e60eddfdb51f1b |
| msg/septic-larger-auxiliary-extension-review.md | 474641905f31d0b459996a33fd0428faaa4086be392073c2a8bd0b9409e23f5a |
| msg/cubic-septic-product-sixteen.md | 78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53 |
| msg/cubic-septic-product-sixteen.py | 9c4ccea6197e23850714083c388c57f59a6fef2ec4c1588119df931739d2161b |
| msg/cubic-septic-product-sixteen.json | 07d1b4d93a1ff9d0f6e0972d5ce86e4cfaa4fd3600941926aa08ee7223304bb3 |
| input/upstream/work/principal-image-reconstruction-and-annihilator-tail.md | 9f6a069f1950f02c4e1d9d9f7c7de996dce9ee30ad9659f4f605952646b47468 |
| Its principal-image-reconstruction-generator-gap-review.md | 2671ca77c4dadc5ecf3c1cf716de9d65704881096d74ad3f3abf10729f07e2f3 |
| input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md | b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae |
| Its -scaling-fresh-review.md | 693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03 |
| input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md | 97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8 |
| Its -fresh-review.md | 1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4 |
| input/upstream/output/cubic-concentration-all-dimensions.tex | b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c |
| input/conjectures.baseline.tex | 774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365 |

The author read the complete new product source, accepted principal-image reconstruction source and review, and critical-fifteen/depth source. The full one-operator foundation, old depth assembly, cubic theorem, and fixed baseline were read during the preceding work. Their historical proofs and certificates are imported through the bound sources and completed reviews. The new perturbation and physical assembly require a fresh uninvolved whole-source review; the contributor checks do not replace it.
