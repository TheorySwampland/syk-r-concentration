# Nonic fourteen-variable extension review

Date: 2026-10-06. Reviewer: Lacia (`critical_pfaffian`). Verdict: **PASS for the complete analytic assembly and the fixed GCW/RC conclusion at $(N,q)=(39,9)$**, bound to source SHA-256 `c9d5e87d1d17d791f63a976f98045163b917abe4f4da2b1d27ce65d3d4d48c09`.

The four maximal auxiliary maps have the stated domains, targets, signs, and nonempty injectivity opens. Their simultaneous actual tuple, combined with the accepted strong nonic pair and exact one-operator model, yields an actual coefficient with cohomology supported in $[15,24]$. This proves GCW on a nonempty full coefficient open and hence the frozen RC statement at dimension 39. No source correction is required.

## Source and review boundary

| Artifact | SHA-256 |
| --- | --- |
| [Complete extension source](nonic-auxiliary-fourteen.md) | `c9d5e87d1d17d791f63a976f98045163b917abe4f4da2b1d27ce65d3d4d48c09` |
| [Contributing auxiliary derivation](nonic-auxiliary-fourteen-criterion.md) | `ff83c6264f5a290936c7db4c421dd3972c0b01663b073422deba1729563d9cac` |
| [New product theorem](cubic-septic-product-fourteen.md) | `4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119` |
| [Fresh complete product review](cubic-septic-product-fourteen-review.md) | `f7da1498d1c72683d9726c5ea0dbb5694292bd8435609f69f43917851fb1c5c4` |
| [Seed and one-operator foundation](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| [Complete foundation review](nonic-seed-bridge-review.md) | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| [Previous complete dimension-35 assembly review](nonic-auxiliary-ten-review.md) | `793dac16dc2f84f4c2579be3cb9701d102d0d0ead3f4149ee2ef2e96b972ddf4` |

The new extension source, contributing criterion, product theorem, and completed product review were read in full. The unchanged foundation and its full review were already read in the immediately preceding dimension-35 audit and are reused at their checked hashes. That audit records the exact strong alphabet, depth inheritance, one-operator proof, and all associated premise bindings. No accepted seed or historical determinant was replayed.

The reviewer did not contribute to the dimension-39 derivation or to the new product theorem. A fresh component checker independently checked the new offsets, four maps, symplectic surjection, and kernel/open-intersection arguments at the bound source hash. The present review covers the entire assembly, including the product dependency and actual full-space GCW/RC conclusion. The contributing criterion is not counted as an uninvolved review. No matrix, rank experiment, source edit, or commit was used.

## Foundation and complete degree range

The accepted foundation supplies one actual strong nonic $D$ on a 25-dimensional space and one actual quadratic $L$ with

$$
\operatorname{supp}H_D\subseteq[9,16],\qquad
L^3:H_D^9\hookrightarrow H_D^{15},\quad
L^2:H_D^{10}\hookrightarrow H_D^{14},\quad
L:H_D^{11}\hookrightarrow H_D^{13}.
$$

Its nonic strong alphabet is complete at dimensions $9,13,17,21,25$, with the independently certified strong-21 seed filling the formerly missing member. Every four-variable step satisfies the exact depth cutoff $2+2\cdot3=8=q-1$. The same physical quadratic is used in all three injections. The accepted open-intersection argument supplies an actual pair $(D,L)$; it does not assume a particular displayed seed already has those properties.

Depth and duality force all homogeneous $L$-string centers to be twelve or thirteen. Support in $[9,16]$ then gives exactly the same eight possible string types as before. At dimension 39 the complete low-degree table is:

| Bottom $a$ | Length $r$ | Required offsets $d=p-a$ for $p\le14$ |
| ---: | ---: | --- |
| $9$ | $4$ | $0,1,2,3,4,5$ |
| $10$ | $4$ | $0,1,2,3,4$ |
| $10$ | $3$ | $0,1,2,3,4$ |
| $11$ | $3$ | $0,1,2,3$ |
| $11$ | $2$ | $0,1,2,3$ |
| $12$ | $2$ | $0,1,2$ |
| $12$ | $1$ | $0,1,2$ |
| $13$ | $1$ | $0,1$ |

Thus the maximal offsets for lengths one through four are respectively $2,3,4,5$. A model term of physical degree at most fourteen has no incoming differential: its source would have degree at most five, below the smallest old bottom nine.

The exact one-operator theorem applies because every auxiliary coefficient has positive odd degree and every old coefficient is a power of the same even operator. For $R_r=\mathbb C[t]/(t^r)$, $|t|=2$, it gives the actual cohomology model with

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi.
$$

The theorem is a graded quasi-isomorphism proved through an explicit free-resolution zigzag and a finite auxiliary filtration. It is not merely a first transferred differential. Therefore the absence of low-degree cohomology in these string complexes is sufficient for the actual exterior differential.

On a string, a degree-$d$ source is $\sum_jt^ju_j$ with $u_j\in\Lambda^{d-2j}X$. If a nonzero lower-offset kernel vector existed, right-wedging a nonzero component with a suitable monomial would produce a nonzero vector at the maximal offset. Such a multiplier exists since the final exterior degree is at most five, below fourteen. The different $t$ powers cannot cancel that component, and associativity preserves the kernel equation. Hence maximal-offset injectivity gives every row of the table.

## Literal maximal map

Moving an odd auxiliary coefficient past an old string vector of degree $a+2j$ contributes only the common sign $(-1)^a$. With auxiliary coefficients kept on the left, the four maps are exactly

$$
\begin{aligned}
T_1(\alpha)&=\tau\alpha,\\
T_2(\alpha,\beta)&=(\tau\alpha,\sigma\alpha+\tau\beta),\\
T_3(\alpha,\beta,\gamma)&=(\tau\alpha,\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma),\\
T_4(\alpha,\beta,\gamma)&=(\tau\alpha,\sigma\alpha+\tau\beta,
\rho\alpha+\sigma\beta+\tau\gamma,
\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
$$

Their complete source and target spaces are:

| Map | Source | Target | Dimension |
| --- | --- | --- | --- |
| $T_1$ | $\Lambda^2X$ | $\Lambda^{11}X$ | $91\to364$ |
| $T_2$ | $\Lambda^3X\oplus tX$ | $\Lambda^{12}X\oplus t\Lambda^{10}X$ | $378\to1092$ |
| $T_3$ | $\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbb C$ | $\Lambda^{13}X\oplus t\Lambda^{11}X\oplus t^2\Lambda^9X$ | $1093\to2380$ |
| $T_4$ | $\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$ | $\Lambda^{14}X\oplus t\Lambda^{12}X\oplus t^2\Lambda^{10}X\oplus t^3\Lambda^8X$ | $2380\to4096$ |

All rows are retained. In particular, the leading $\Lambda^{13}X$ and $\Lambda^{14}X$ rows in the last two maps do not vanish by dimension. It is legitimate that the chosen injectivity arguments need only their other rows.

## Accepted auxiliary input

The [generic injection source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md), SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-generator-gap-review.md), SHA-256 `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be`, were read in full. The theorem applies when $p<q$ and $N\ge q+2p+1$, including equality. At $N=14$ the four uses are precisely

$$
(q,p)=(9,2),(7,3),(5,4),(11,1).
$$

They provide nonempty full coefficient opens for the stated maps of $\tau$, $\sigma$, $\rho$, and $\xi$. The $(5,4)$ case lies at the theorem's equality boundary and is included; it is not inferred from an unproved critical square map.

The accepted [cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), with unchanged SHA-256 `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c`, gives zero degree-five cohomology at $N=14$. The actual incoming map has source degree two, so its exact consequence is

$$
\ker(\Psi:\Lambda^5X\to\Lambda^8X)=\Psi\Lambda^2X.
$$

This is a boundary-space identity, not injection of the cubic in degree five.

The new product theorem and its fresh completed review prove that the actual determinant locus

$$
U_{\mathrm{prod}}=
\{(\Psi,\sigma): (\Psi\sigma):\Lambda^2X\xrightarrow{\sim}\Lambda^{12}X\}
$$

is a nonempty open in the full irreducible pair space. Its existence proof is valid: a concise primitive cubic with nondegenerate annihilating two-form gives a rational local section over a nonempty full cubic open; this open intersects cubic concentration. Primitivity gives $\Psi\omega^5=0$, and cubic exactness in degree ten gives an actual factorization $\omega^5=\Psi\sigma$. Ordinary symplectic Lefschetz makes its quadratic-source map an isomorphism.

The resulting determinant-open statement permits intersection with the independent cubic-kernel and septic-injection opens. Thus one actual pair $(\Psi,\sigma)$ has all three properties needed below. The final intersected pair need not retain the specially normalized factorization used to prove nonemptiness; the product isomorphism itself is retained and is all the assembly uses. This avoids imposing genericity on a particular boundary solution for $\sigma$.

For such a pair, product injection on $\Lambda^2X$ also implies injection on $X$. A nonzero linear kernel vector could be wedged with an independent vector to give a nonzero quadratic kernel vector. This implication uses ordinary multiplication in the actual exterior algebra.

## Nonemptiness of each maximal map

For $T_1$, the generic nine-form degree-two injection directly provides a witness.

For $T_2$, fix a nondegenerate symplectic bivector $\omega$ on the fourteen-dimensional space. Symplectic Lefschetz gives

$$
\omega^4:\Lambda^3X\xrightarrow{\sim}\Lambda^{11}X.
$$

Factoring this isomorphism through $\omega^2:\Lambda^3X\to\Lambda^7X$ shows that

$$
\omega^2:\Lambda^7X\twoheadrightarrow\Lambda^{11}X
$$

is surjective. Equivalently, this is the transpose, under perfect exterior pairings, of the injective first map. Thus the inverse image of the nonempty open of eleven-forms with injective multiplication on $X$ is a nonempty open in $\Lambda^7X$. Intersect it with the independent septic degree-three injection open and choose $\sigma$ there. Set $\tau=\sigma\omega$.

The second equation of $T_2=0$ is $\sigma(\alpha+\omega\beta)=0$, so $\alpha=-\omega\beta$. The first then becomes $-\sigma\omega^2\beta=0$. The chosen eleven-form injection forces $\beta=0$, then $\alpha=0$. The symplectic power is even, so these substitutions introduce no additional wedge sign. The relation between $\tau$ and $\sigma$ is only a witness for nonemptiness of the ambient rank open.

For $T_3$, fix an injective $\rho:\Lambda^4X\to\Lambda^9X$ and set $\sigma=0$. Its image is a fixed proper linear subspace of dimension $1001$ inside the $2002$-dimensional nine-form space. Its complement intersects the nonempty open where $\tau:\Lambda^2X\to\Lambda^{11}X$ is injective. Choose $\tau$ in that intersection. The last equation $\rho\alpha+\tau\gamma=0$ forces first $\gamma=0$ and then $\alpha=0$. The middle equation forces $\beta=0$. The choices are made in the full nine-form space for this fixed $\rho$, so no unproved relative genericity is used.

For $T_4$, set $\rho=0$, let $\tau$ be arbitrary, and use the common product/cubic/septic pair. From its last equation,

$$
\Psi\alpha+\sigma\gamma=0,
$$

left multiplication by $\Psi$ gives $(\Psi\sigma)\gamma=0$, because the odd cubic squares to zero. Product injection on $X$ gives $\gamma=0$, and the cubic kernel identity then gives $\alpha=\Psi a$ for some $a\in\Lambda^2X$. The third equation becomes $\sigma\beta=0$, so $\beta=0$. The second becomes

$$
\sigma\Psi a=-\Psi\sigma a=0.
$$

The product isomorphism gives $a=0$, hence $\alpha=0$. The minus sign is exactly the sign of interchanging the odd septic and cubic; it does not change the original all-plus coordinate formulas.

Each witness proves that its maximal-column-rank open is nonempty in

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

These are four opens in the same irreducible affine space. Their finite intersection therefore contains a single actual tuple satisfying every required injection. The special relations used for the separate witnesses are not imposed on that common tuple. In particular, the length-three choice $\sigma=0$ and the length-four choice $\rho=0$ create no incompatibility in this argument.

## Actual cohomology and generic conclusion

The common tuple gives injectivity on every old string through physical degree fourteen, and the model has no incoming terms there. Hence its cohomology vanishes in that entire range. The accepted exact one-operator theorem transports these vanishings to the actual nonic form

$$
C=D+\tau+L\sigma+L^2\rho+L^3\Psi
\in\Lambda^9(V\oplus X),\qquad \dim(V\oplus X)=39.
$$

Actual exterior duality gives $h_C^p=h_C^{39-p}$, so all degrees at least twenty-five vanish too. The remaining support is contained in

$$
[15,24]
=\left[\frac{39-9}{2},\frac{39+9}{2}\right],
$$

the required closed GCW window.

Each forbidden-degree cohomology dimension is upper semicontinuous on the full affine space $\Lambda^9\mathbb C^{39}$, since it is a fixed chain-space dimension minus the ranks of its two adjacent polynomial differentials. The finitely many vanishing opens contain the actual constructed coefficient. Their intersection is therefore a nonempty dense open in the full coefficient space, rather than merely an open inside the displayed family.

The unchanged [frozen baseline](../input/conjectures.baseline.tex), SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`, gives the exact duality and fixed GCW-to-RC implication used here. At $(39,9)$ the zero-index residue is $6$, with endpoint degrees $15,24$. Every nonzero-index residue has exactly one degree in this window; Euler--Poincare supplies the stipulated multiplicity $|\chi_a(39,9)|$. This proves the actual fixed RC statement, with its generic full-space quantifier.

No vanishing of the allowed endpoint pair is claimed. The result consequently does not assert strongness at dimension 39, a dimension-38 theorem, or universal nonic concentration. The product theorem is now separately reviewed, so no unreviewed new product premise remains in this assembly. The complete dimension-39 proof passes at the bound source hash.
