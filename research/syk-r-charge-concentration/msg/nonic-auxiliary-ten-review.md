# Nonic ten-variable extension review

Date: 2026-10-06. Reviewer: Lacia (`critical_pfaffian`). Verdict: **PASS for the complete analytic proof and its GCW/RC conclusion at $(N,q)=(35,9)$**, bound to the final source SHA-256 `85d59d30ed8c861dc109d84ccc421e4f2fa4d1c94bfbb34195b4c9c420133fd9`.

The accepted strong alphabet and depth theorem supply one actual strong nonic $D$ on dimension 25 and one actual quadratic $L$ with the required depth-three action. The exact one-operator model, the complete eight-string list, and the four auxiliary injectivity conditions are valid. Their analytic nonemptiness proofs yield one simultaneous tuple of actual exterior forms. The resulting actual nonic coefficient on dimension 35 has cohomology supported in $[13,22]$. Rank openness promotes this to the full coefficient space, and the frozen GCW-to-RC implication gives the claimed fixed-parameter RC statement.

The optional modular auxiliary tuple is not a premise of this verdict. No matrix or determinant was computed or replayed for this review, including the accepted nonic seed determinant.

## Source binding and independence

| Artifact | SHA-256 |
| --- | --- |
| [Complete extension proof](nonic-auxiliary-ten.md) | `85d59d30ed8c861dc109d84ccc421e4f2fa4d1c94bfbb34195b4c9c420133fd9` |
| [Complete seed and one-operator foundation](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| [Source-bound foundation review](nonic-seed-bridge-review.md) | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| [Contributing auxiliary derivation](nonic-auxiliary-ten-criterion-review.md) | `a4c933668e96a13d5dfeed89a899fc21b01c68796717f9e4baf2f67f443c572e` |
| [Optional auxiliary script](nonic-auxiliary-ten.py) | `ea86229212b17e8333b31fe6c33ac1b994680f54e8c07954f7b18935409f6d81` |
| [Optional auxiliary output](nonic-auxiliary-ten.json) | `71a037677bf54ba5c31ec902de205051ef327d47d876117ee5cd331434741cfa` |

The complete main source, foundation, foundation review, and contributing criterion note were read. The initial main source had SHA-256 `4a8c96e75a88c0a47404721d5101bc27082daf8ed98935418a94a90c77701284`. During this review the author corrected only the missing backslash in the displayed cubic's `epsilon_3`; the mathematical content, script, and optional output were unchanged. This report binds the corrected final source above. No mathematical correction remains outstanding.

The reviewer did not derive or draft the extension, its auxiliary criterion, or the one-operator foundation. Prior work included reviewing the separate uniform Casimir analysis, not contributing to this dimension-35 derivation. A fresh component checker independently checked the eight strings, signs, lower-offset reduction, four maps, and open-intersection argument against the final source. The present review additionally checks the foundation dependencies, exact cohomology model, and full generic conclusion. The contributing criterion note is not counted as an uninvolved review.

The optional artifact hashes were checked for provenance, but their recorded ranks and determinants were not independently certified here. The analytic proof below does not use them.

## Exact strong alphabet

For $q=9$, a strong form on $n=2m+7$ variables has support $[m,m+7]$. The complete alphabet needed for the depth argument is

| Dimension | Critical source degree | Strong bottom | Strong support | Accepted premise |
| ---: | ---: | ---: | --- | --- |
| $9$ | $0$ | $1$ | $[1,8]$ | Volume form |
| $13$ | $2$ | $3$ | $[3,10]$ | Uniform inverse-four-form theorem |
| $17$ | $4$ | $5$ | $[5,12]$ | Unrestricted quartic-source tail |
| $21$ | $6$ | $7$ | $[7,14]$ | Independently certified corrected Casimir seed |
| $25$ | $8$ | $9$ | $[9,16]$ | Uniform adjacent Laughlin theorem |

The foundation and its complete review supply this exact assembly. The dimension-17 theorem really covers $q=9$: its two-stratum argument gives

$$
2\left(2\binom{13}{4}-1-\binom94\right)=2606>2380=\binom{17}{4},
\qquad
15+\binom{16}{3}=575<715=\binom{13}{4}.
$$

Thus it supplies strong existence in the full coefficient space, without relying on the weaker numerical sufficient criterion or a fixed symplectic slice. The adjacent theorem supplies the critical isomorphism in degree eight at dimension 25; it does not itself assert depth for the displayed Laughlin coefficient. The new strong-21 result is used only after its separate complete proof and independent determinant review.

The current source/review bindings for these accepted premises were checked:

| Artifact | SHA-256 |
| --- | --- |
| [Inverse-four-form source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md) | `e5c8a0e91369df2fa09fb3197da62e43ceb82895bd13e9ac62d2680b6700307d` |
| [Its completed review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-independent-review.md) | `67f7f3d3543037fd9e3570dc0b60e5d7febbe90c939c878914c381ab7044292f` |
| [Quartic-tail source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-refined-incidence-and-quartic-tail.md) | `1dec28f49dceb6c149521c36a38ba8f6a238143e7bb93329b896daf844a8dbdf` |
| [Its completed review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-refined-incidence-and-quartic-tail-fresh-review.md) | `e31a8a2244372cebe4dca77604accdf72106fd1f04f8be0d4a6b6f81a192f006` |
| [Adjacent source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md) | `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce` |
| [Complete adjacent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-uniform-algebraic-review.md) | `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128` |
| [Strong-21 source](casimir-strong-nonic-seed.md) | `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba` |
| [Independent strong-21 review](nonic-casimir-review.md) | `1b56dc19658ff36a7c4316994c6330d235caeb0bb01f839f2a799389d7563c50` |

The accepted result entries 8, 91, and 146 agree with these conclusions. The strong-21 proof and review had also been read completely in the preceding audit and were hash-checked unchanged here. Historical computations and the transitive proofs behind the other accepted seed theorems are imported through their completed reviews, rather than recertified numerically.

## Depth on one actual quadratic

The full depth source and its completed review were read:

| Artifact | SHA-256 |
| --- | --- |
| [Depth theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| [Depth review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md) | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |

For a degree-two operator, a homogeneous string beginning in degree $a$ with length $r$ has center $a+r-1$. Depth three at bottom $m$ is equivalent to the complete list

$$
L^3:H^m\hookrightarrow H^{m+6},\qquad
L^2:H^{m+1}\hookrightarrow H^{m+5},\qquad
L:H^{m+2}\hookrightarrow H^{m+4}.
$$

A nine-dimensional volume form has centers four and five at bottom one, hence depth three. Every alphabet step adds four variables, so the inheritance theorem has $d=2$, $h=3$, and its exact cutoff is satisfied at equality:

$$
d+2h=2+6=8=q-1.
$$

At each step the same spectator coefficient satisfies all three weighted-cone vanishing tests for one fixed extended quadratic. Their common nonempty open meets the independently nonempty strong target open in the full irreducible coefficient space. This yields the next strong coefficient with all three injections for the same quadratic. It does not require successive strong witnesses to restrict to each other or require the original displayed seed itself to have the desired depth.

Thus the complete alphabet supplies one actual strong $D$ on dimension 25 and one actual rank-24 quadratic $L$ satisfying

$$
L^3:H_D^9\hookrightarrow H_D^{15},\qquad
L^2:H_D^{10}\hookrightarrow H_D^{14},\qquad
L:H_D^{11}\hookrightarrow H_D^{13}.
$$

There is no remaining conditional strong-alphabet member at $q=9$. The uniform theorem for arbitrary odd $q$ still has unsupplied interior members; only this specific alphabet is complete.

## Exact one-operator model

The foundation's formality proof applies to $M=\Lambda V$, $d=D\wedge-$, and the single operator $t=L\wedge-$ of degree two. Its explicit free resolution is valid in the physical grading: for a cohomology generator $x$ with relation $t^rx=0$, choose $Da=0$ and $Dc=t^ra$, and use

$$
P_x=\mathbb C[t]u\oplus\mathbb C[t]v,
\qquad |u|=|x|,\quad |v|=|x|+2r-9,
\qquad dv=t^ru.
$$

Multiplication by $t^r$ is injective on the free polynomial summand, so this module has precisely the desired cyclic cohomology. The maps to $M$ and to $H_D$ are degree-preserving, $t$-linear quasi-isomorphisms. This construction does not assume that a chosen contraction commutes with $L$.

For the proposed coefficient, every auxiliary form has positive odd degree, and

$$
\theta=\tau+t\sigma+t^2\rho+t^3\Psi
$$

has total degree nine and square zero. The tensor sign makes the old and auxiliary differentials anticommute. Tensoring the free-resolution zigzag with $\mathbb C[t]\otimes\Lambda X$ gives chain maps. The finite descending auxiliary-degree filtration has associated-graded differential equal to the old differential, so its associated-graded maps are finite sums of shifted quasi-isomorphisms. Induction over that finite filtration proves the total maps are quasi-isomorphisms. The unbounded vector-space dimension of the free resolution introduces no convergence assumption.

This establishes an exact graded cohomology model for the actual coefficient

$$
C=D+\tau+L\sigma+L^2\rho+L^3\Psi\in\Lambda^9(V\oplus X).
$$

All powers use the same actual $L$. The model is consequently sufficient for the full exterior cohomology, rather than only a first page or primary approximation.

## Complete string and degree check

Strongness gives support $[9,16]$. Depth gives every center at least twelve, and exterior duality sends a string center $c$ to $25-c$. Applying the same lower bound to the dual string gives $c\le13$. Thus the only centers are twelve and thirteen. Support width seven forces $1\le r\le4$. Solving $a+r-1\in\{12,13\}$ with the endpoint restrictions gives exactly the eight listed possibilities.

The complete low-degree requirement is:

| Bottom $a$ | Length $r$ | Required offset $d=p-a$ for $p\le12$ |
| ---: | ---: | --- |
| $9$ | $4$ | $0,1,2,3$ |
| $10$ | $4$ | $0,1,2$ |
| $10$ | $3$ | $0,1,2$ |
| $11$ | $3$ | $0,1$ |
| $11$ | $2$ | $0,1$ |
| $12$ | $2$ | $0$ |
| $12$ | $1$ | $0$ |
| $13$ | $1$ | None |

Zero multiplicities cause no problem. On each string, the degree-$d$ space is

$$
\bigoplus_{j=0}^{r-1}t^j\Lambda^{d-2j}X.
$$

Every required offset is at most $r-1$. There are no incoming terms in physical degrees $p\le12$, because their source would have degree $p-9\le3$, below the model's minimum degree nine. In particular the degree range below nine is already zero in the model.

The propagation from the top required offset is correct. If $u=\sum_jt^ju_j\ne0$ is killed at offset $d<r-1$, choose a nonzero component and a monomial $\beta$ of degree $r-1-d$ with $u_j\beta\ne0$. A basis monomial outside one nonzero coefficient's support gives such a choice because the resulting exterior degree is $r-1-2j\le3<10$. Distinct $t$ powers cannot cancel that component, and associativity gives $\delta(u\beta)=(\delta u)\beta=0$. This contradicts injectivity at offset $r-1$.

## Literal four-map calculation

Ordering old variables first, moving any odd auxiliary coefficient past the old string vector of degree $a+2j$ gives the same sign $(-1)^a$. Removing that common factor leaves ordinary left multiplication by $\theta$ on the string model. No two odd factors are exchanged within the displayed coordinate formulas.

Discarding $t^r$ and exterior degrees above ten gives precisely the source's four maximal maps:

$$
\begin{aligned}
T_1(c)&=c\tau,\\
T_2(x)&=(\tau x,\sigma x),\\
T_3(x,c)&=(\sigma x+\tau c,\rho x+\sigma c),\\
T_4(x,y)&=(\sigma x+\tau y,\rho x+\sigma y,\Psi x+\rho y).
\end{aligned}
$$

Their source-to-target dimensions are respectively $1\to10$, $10\to46$, $46\to130$, and $130\to256$. For example, in the length-four case the degree-twelve target has $t\Lambda^{10}X$, $t^2\Lambda^8X$, and $t^3\Lambda^6X$; its putative $t^0\Lambda^{12}X$ component is zero. The four formulas include every surviving contribution.

The component checker independently confirmed the literal signs, all eight rows of the degree table, and the lower-offset argument. Only the dimension arithmetic was evaluated computationally in this audit; no rank calculation was used.

## Auxiliary nonemptiness

The explicit covariant cubic $G$ used for the seven-form test has injective contraction. Its coordinate pairs

$$
12,02,01,45,35,34,78,68,67,03
$$

detect the ten coefficients of the input vector separately, each with coefficient $\pm1$. The other contraction terms do not overlap these detecting positions. Volume duality identifies this with injection of $\sigma:X\to\Lambda^8X$, up to a harmless overall sign. Hence that injectivity locus is a nonempty open.

For the five-form test, every nonzero bivector admits a Darboux decomposition $\alpha=x_0x_1+\alpha'$ on $\mathbb Cx_0\oplus\mathbb Cx_1\oplus W$, with $\dim W=8$. Restricting the coefficient variable to $\Lambda^5W$ and projecting $\alpha\rho$ to $x_0x_1\Lambda^5W$ gives an injection. Thus the coefficient-map rank is at least $\binom85=56$ for every projective $\alpha$. The incidence dimension is at most

$$
44+252-56=240<252.
$$

The projective parameter for $\alpha$ makes the projection closed; the dimension bound makes it proper. Its complement supplies actual five-forms with injective multiplication $\Lambda^2X\to\Lambda^7X$.

The cubic input is the accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), SHA-256 `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c`. That complete theorem source was read. At dimension ten its closed window contains only integer degrees four through six, so it supplies an actual nonzero $\Psi$ with $H_\Psi^3=0$. The incoming image in degree three is precisely $\mathbb C\Psi$. Therefore the required kernel identity

$$
\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi
$$

is exactly its consequence. No cubic endpoint conjecture, higher-interaction result, or new cubic certificate is needed.

The four separate witnesses then work as follows:

* $T_1$ is injective whenever $\tau\ne0$.
* The established degree-one injection for $\sigma$ makes $T_2$ injective through its second component.
* For $T_3$, fix an injective $\rho$ and choose $\sigma\notin\rho\Lambda^2X$. The image has dimension $45<120$. Its second equation forces first $c=0$, then $x=0$.
* For $T_4$, choose the cubic $\Psi$ above and set $\rho=0$. The injective-seven-form open meets the complement of the hyperplane $\sigma\Psi=0$, because the top pairing with nonzero $\Psi$ is nonzero. The third equation gives $x=c\Psi$, the second gives $y=0$, and the first then gives $c=0$.

Each condition is a maximal-column-rank open on the same full affine space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

Each has an actual coefficient witness. Irreducibility implies their finite intersection is nonempty, producing one simultaneous tuple. In particular the witness with $\rho=0$ proves that the fourth open is nonempty in the ambient space; the final common tuple is not constrained to that closed slice. No matrix block has been replaced by independent abstract entries, and there is no need to synchronize the four initial witnesses.

## Actual GCW and full generic RC

For the common tuple, the top-offset injections and the wedge argument give injectivity on every possible old string in every physical degree at most twelve. There are no incoming maps there, so the exact model has zero cohomology in that entire range. The graded quasi-isomorphism transfers these vanishings to the actual principal exterior complex of $C$.

Top-wedge duality on the actual 35-dimensional space gives

$$
h_C^p=h_C^{35-p}.
$$

Consequently all degrees at least twenty-three vanish too. The remaining support is

$$
[13,22]
=\left[\frac{35-9}{2},\frac{35+9}{2}\right],
$$

which is precisely the closed GCW window.

For a coefficient in the full affine space $\Lambda^9\mathbb C^{35}$,

$$
h_C^p=\binom{35}{p}-\operatorname{rank}d_C|_{\Lambda^{p-9}}-\operatorname{rank}d_C|_{\Lambda^p}
$$

is upper semicontinuous. The finitely many required zero conditions are therefore open and their intersection contains the constructed actual coefficient. This is a nonempty dense open in the full coefficient space, regardless of the restricted family used to find its witness.

The model, duality, closed-window definition, exact residue-index statement, and fixed-parameter GCW-to-RC implication were checked in the [frozen conjecture baseline](../input/conjectures.baseline.tex), SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`. At $(N,q)=(35,9)$ the zero-index residue is $4$, with allowed endpoint pair $13,22$. Every other residue has exactly one degree in the window, and Euler--Poincare gives the prescribed multiplicity $|\chi_a(35,9)|$ there. Thus the proof reaches the actual frozen RC statement.

The result does not require the endpoint pair to vanish. It consequently proves GCW and RC at dimension 35, while leaving strongness at 35, dimension 34, and universal nonic concentration outside its claim. The accepted seven-variable obstruction in the foundation does not apply to this ten-variable construction.

**Final disposition: PASS for the complete analytic dimension-35 proof at the bound final source hash.** The optional integer tuple is unnecessary to the theorem and has not been independently replayed here. No accepted source, immutable input, aggregate, or historical certificate was edited, and no commit was made by this reviewer.
