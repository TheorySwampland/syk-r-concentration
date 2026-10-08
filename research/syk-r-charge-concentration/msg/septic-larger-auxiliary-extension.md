# A larger auxiliary extension for septic concentration

Date: 2026-10-06. Author: Lacia, `/root/novel_bridge`. Status: complete analytic proof, frozen for a fresh whole-source review. The parent proposed the three extensions and the length-two symplectic elimination. The author checked the literal exterior maps and complete assembly; `/root/novel_bridge/matching_probe` independently checked every length-two construction. The length-three witnesses are adapted from the separately written nonic extension proofs and retain their actual shared coefficients. These participants are contributors, not fresh reviewers of this source. No exterior matrix, numerical rank calculation, historical certificate replay, immutable input edit, or aggregate edit was used.

## Statement

For each

$$
N\in\{33,35,37\},
$$

generic septic multiplication has cohomology only in the closed window

$$
\boxed{\operatorname{supp}H_C\subseteq
\left[\frac{N-7}{2},\frac{N+7}{2}\right].}
\tag{1}
$$

Thus GCW and the fixed RC statement hold at each of these three parameter pairs. More precisely, let $D\in\Lambda^7V$, $\dim V=23$, be any strong form of depth two for one actual quadratic $L\in\Lambda^2V$. For every $s\in\{10,12,14\}$ and auxiliary space $X$ of dimension $s$, there is a nonempty open in the actual coefficient space

$$
\mathcal P_s=\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X
$$

such that every tuple $(\sigma,\rho,\Psi)$ in it makes

$$
\boxed{C=D+\sigma+L\rho+L^2\Psi\in\Lambda^7(V\oplus X)}
\tag{2}
$$

satisfy (1) at $N=23+s$. Such a pair $(D,L)$ exists by the accepted strong-seed and depth premises assembled below. Existence of (2) then gives a nonempty open in the full space $\Lambda^7\mathbb C^N$, not just in $\mathcal P_s$.

The conclusions and exact integer windows are

| Auxiliary dimension $s$ | Total dimension $N$ | Cohomology support |
| --- | --- | --- |
| $10$ | $33$ | $[13,20]$ |
| $12$ | $35$ | $[14,21]$ |
| $14$ | $37$ | $[15,22]$ |

This adds the three isolated dimensions to the earlier septic coverage. It makes no assertion about strongness of the resulting forms or about the intervening even dimensions.

## Strong seed and exact model

The [eight-variable extension source](odd-q-eight-auxiliary-extension.md) assembles the following separately accepted premises.

* The immutable septic seven-quotient theorem supplies a nonempty strong coefficient open at dimension 19, with full depth two for a prescribed maximal-rank quadratic.
* The [strong septic source at dimension 23](septic-strong23-concentration.md), with its [complete passing review](septic-symmetric-review.md), supplies a nonempty full coefficient open with support $[9,14]$.
* The accepted depth inheritance theorem transfers depth $h$ to an independently strong target after adding $2d$ variables whenever $d+2h\le q-1$.

Here $q=7$, $h=2$, and $d=2$, so the cutoff is exactly $2+4=6$. The intersection argument in the full target coefficient space therefore supplies strong $D$ at dimension 23 and one rank-22 quadratic $L$ with

$$
L^2:H_D^9\hookrightarrow H_D^{13},
\qquad
L:H_D^{10}\hookrightarrow H_D^{12}.
\tag{3}
$$

The same $L$ occurs in both maps. This conclusion concerns the full strong target open, and does not assert these properties for the particular determinant witness used to prove strong existence.

Set $R=\mathbb C[t]$, with $|t|=2$ and $t=L$. Depth two says that every homogeneous $R$-string has center at least $9+2=11$. Exterior cohomology duality on the 23-dimensional old space pairs a string of center $c$ with one of center $23-c$, since the even operator $L$ is self-adjoint under the top pairing. Hence every center is either 11 or 12. Support in $[9,14]$ limits the string length to three. The complete possible list, with zero multiplicities allowed, is

$$
\boxed{(a,r)=(9,3),(10,3),(10,2),(11,2),(11,1),(12,1),}
\tag{4}
$$

where $a$ is the bottom degree and $r$ the length.

Apply the accepted one-even-operator theorem in the [nonic foundation](nonic-seed-bridge.md). Its theorem applies to every positive odd differential degree, including seven, and includes auxiliary coefficients with $t$-power zero. It gives an exact graded cohomology model for (2), namely the direct sum of

$$
R_r\otimes\Lambda X,\qquad
R_r=\mathbb C[t]/(t^r),\qquad
\delta=\sigma+t\rho+t^2\Psi,
\tag{5}
$$

shifted by the starts $a$ in (4). There is no unproved degeneration or omitted higher operation in this use of the theorem.

For completeness, order old variables before auxiliary variables. Multiplication by an odd auxiliary coefficient on an old vector of degree $a+2j$ introduces the sign $(-1)^{a+2j}=(-1)^a$. This is a common scalar on the whole string, independent of the power of $t$ and of which coefficient acts. Removing that nonzero scalar gives precisely (5). Every auxiliary coefficient below remains on the left of its input. The parameter $t$ is even, so expansion introduces no additional signs.

## Degree reduction and literal map

Put

$$
P_s=\frac{s}{2}+7.
$$

To prove the required lower vanishing it suffices to kill every physical degree $p\le P_s$. An incoming model differential in such a degree would start in degree

$$
p-7\le P_s-7=\frac{s}{2}\le7<9.
$$

Every old string begins in degree at least nine, so there is no incoming differential in the exact model. This does not claim that the original exterior complex has no incoming chain map.

The smaller start of length $r$ in (4) is $12-r$. Thus the largest required auxiliary offset for that length is

$$
d_r=P_s-(12-r)=\frac{s}{2}+r-5.
$$

The necessary maximal offsets are

| $s$ | Length one | Length two | Length three |
| --- | --- | --- | --- |
| $10$ | $d_1=1$ | $d_2=2$ | $d_3=3$ |
| $12$ | $d_1=2$ | $d_2=3$ | $d_3=4$ |
| $14$ | $d_1=3$ | $d_2=4$ | $d_3=5$ |

Injectivity at the displayed offset implies injectivity at every smaller nonnegative offset of the same length. Indeed, suppose $u=\sum_jt^ju_j$ is a nonzero kernel vector at offset $d<d_r$. Choose a nonzero component $u_j$ and an auxiliary monomial $b$ of degree $d_r-d$ with $u_jb\ne0$. This is possible because the resulting exterior degree is $d_r-2j\le5<s$: choose a nonzero monomial coefficient of $u_j$ and disjoint additional variables. Its coefficient after wedging with that fixed monomial cannot cancel. Different $t$-components remain independent, so $ub\ne0$, while associativity gives $\delta(ub)=(\delta u)b=0$ at offset $d_r$, a contradiction.

The maximal maps, with $d=d_r$ in each row, are the following exact maps:

$$
\begin{aligned}
T_{1,d}:\Lambda^dX&\longrightarrow\Lambda^{d+7}X,
&
\alpha&\longmapsto\sigma\alpha,
\\
T_{2,d}:\Lambda^dX\oplus t\Lambda^{d-2}X
&\longrightarrow\Lambda^{d+7}X\oplus t\Lambda^{d+5}X,
&
(\alpha,\beta)&\longmapsto
(\sigma\alpha,\ \rho\alpha+\sigma\beta),
\\
T_{3,d}:\Lambda^dX\oplus t\Lambda^{d-2}X
\oplus t^2\Lambda^{d-4}X
&\longrightarrow\Lambda^{d+7}X\oplus t\Lambda^{d+5}X
\oplus t^2\Lambda^{d+3}X,
&
(\alpha,\beta,\gamma)&\longmapsto
(\sigma\alpha,\ \rho\alpha+\sigma\beta,
\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{6}
$$

Negative exterior degrees mean zero spaces. Thus the $\gamma$ input is absent at $(s,d)=(10,3)$, is a scalar at $(12,4)$, and lies in $X$ at $(14,5)$. Every displayed target degree is at most $s$. Formula (6) keeps every surviving contribution after truncation by $t^r$.

In particular, the three length-three maps have exterior target degrees respectively

$$
(10,8,6),\qquad(11,9,7),\qquad(12,10,8).
\tag{7}
$$

These are exactly the hardest length-four maps in the nonic ten-, twelve-, and fourteen-variable proofs after setting their nine-form coefficient $\tau$ to zero and lowering every surviving target $t$-power by one. In dimension fourteen the nonic $\tau\alpha\in\Lambda^{14}X$ row becomes identically zero before removal. Their original source offsets are less than six, so those nonic sources have no $t^3$ component to discard. We prove the needed witnesses again below, so no shorter nonic block is presumed to survive the specialization $\tau=0$.

## Available exterior injection

The accepted [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) supplies a nonempty coefficient open for

$$
\eta\wedge-:\Lambda^pX\hookrightarrow\Lambda^{p+q}X
\quad\text{when}\quad p<q,\quad \dim X\ge q+2p+1.
\tag{8}
$$

Every application below is at equality in that dimension bound:

| $s$ | Septic injection | Quintic injection | Nonic injection |
| --- | --- | --- | --- |
| $10$ | $\sigma:X\hookrightarrow\Lambda^8X$ | $\rho:\Lambda^2X\hookrightarrow\Lambda^7X$ | Not needed |
| $12$ | $\sigma:\Lambda^2X\hookrightarrow\Lambda^9X$ | $\rho:\Lambda^3X\hookrightarrow\Lambda^8X$ | $\xi:X\hookrightarrow\Lambda^{10}X$ |
| $14$ | $\sigma:\Lambda^3X\hookrightarrow\Lambda^{10}X$ | $\rho:\Lambda^4X\hookrightarrow\Lambda^9X$ | $\xi:\Lambda^2X\hookrightarrow\Lambda^{11}X$ |

These are actual exterior coefficient opens. Each is used only at its stated fixed parameter.

We also use the accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex). On dimensions $10,12,14$, respectively, it supplies the kernel identities

$$
\begin{aligned}
\ker(\Psi:\Lambda^3X\to\Lambda^6X)&=\mathbb C\Psi,\\
\ker(\Psi:\Lambda^4X\to\Lambda^7X)&=\Psi X,\\
\ker(\Psi:\Lambda^5X\to\Lambda^8X)&=\Psi\Lambda^2X.
\end{aligned}
\tag{9}
$$

The degrees $3,4,5$ lie strictly below the respective cubic windows $[4,6],[5,7],[6,8]$. The right sides in (9) are the actual incoming images; they are not replaced by zero.

## Length-one witness

For each $s$, the septic column of the table following (8) is exactly $T_{1,d_1}$. Hence the length-one injectivity open is nonempty in $\mathcal P_s$.

## Length-two witness

For $s=10$, choose $\rho:\Lambda^2X\to\Lambda^7X$ injective and then choose

$$
\sigma\notin\rho\Lambda^2X.
$$

The image has dimension $45<120=\dim\Lambda^7X$, so this choice is possible. The second equation of $T_{2,2}(\alpha,c)=0$ is $\rho\alpha+c\sigma=0$. It forces $c=0$ and then $\alpha=0$. The first row remains part of the map, and $\Psi$ is arbitrary.

For $s=12$ or $14$, fix a symplectic quadratic $\omega\in\Lambda^2X$ and put

$$
\sigma=\rho\omega.
\tag{10}
$$

Let $d=3$ for $s=12$, and $d=4$ for $s=14$. Choose $\rho$ simultaneously satisfying

$$
\rho:\Lambda^dX\hookrightarrow\Lambda^{d+5}X,
\qquad
\rho\omega^2:\Lambda^{d-2}X\hookrightarrow\Lambda^{d+7}X.
\tag{11}
$$

Both are nonempty open conditions in the same affine space $\Lambda^5X$. For the first use (8). For the second, ordinary symplectic Lefschetz gives

$$
\omega^2:\Lambda^5X\longrightarrow\Lambda^9X
\quad
\begin{cases}
\text{surjective},&s=12,\\
\text{an isomorphism},&s=14.
\end{cases}
\tag{12}
$$

In dimension twelve the dual map is the injective Lefschetz map $\omega^2:\Lambda^3X\to\Lambda^7X$. In dimension fourteen (12) is the middle Lefschetz isomorphism, since $5+2=7=s/2$. The nonic column of the table following (8) supplies a nonempty open of $\xi\in\Lambda^9X$ with the required injection on $\Lambda^{d-2}X$. Surjectivity in (12) makes its inverse image a nonempty open in the actual $\rho$-space. Irreducibility makes it intersect the first open in (11).

For this $\rho$, the second row of $T_{2,d}=0$ reads

$$
\rho(\alpha+\omega\beta)=0.
$$

The first condition in (11) gives $\alpha=-\omega\beta$. The first row then becomes

$$
\sigma\alpha=-\rho\omega^2\beta=0.
$$

The second condition in (11) forces $\beta=0$, hence $\alpha=0$. This proves nonemptiness of the length-two open for each dimension. The minus sign is the scalar from substitution; $\omega$ has even degree and was moved without a sign.

## Length-three witness in dimension ten

Set $\rho=0$ and choose a nonzero cubic $\Psi$ satisfying the first identity in (9). Choose $\sigma$ simultaneously with

$$
\sigma:X\hookrightarrow\Lambda^8X,
\qquad
\sigma\Psi\ne0.
\tag{13}
$$

The first condition is a nonempty open by (8). The second is the complement of a hyperplane in $\Lambda^7X$, because the pairing with nonzero $\Psi\in\Lambda^3X$ into $\Lambda^{10}X$ is perfect. These two nonempty opens intersect.

If $T_{3,3}(\alpha,\beta)=0$, its third row gives $\alpha=c\Psi$ by (9), its second row gives $\sigma\beta=0$ and hence $\beta=0$, and its first row gives $c\sigma\Psi=0$. Thus $c=0$ and the map is injective.

## Length-three witness in dimension twelve

Fix a cubic $\Psi$ in its generic concentration open. Besides the second identity in (9), its degree-two injection and exterior duality give

$$
\Psi:\Lambda^2X\hookrightarrow\Lambda^5X,
\qquad
\Psi:\Lambda^7X\twoheadrightarrow\Lambda^{10}X.
\tag{14}
$$

The map $\sigma\mapsto\sigma\Psi$ is therefore surjective onto $\Lambda^{10}X$, with only an irrelevant overall minus sign relative to the second map in (14). Ten-forms acting isomorphically from $X$ to $\Lambda^{11}X$ form a nonempty open: any symplectic quadratic $\omega$ gives such a form $\omega^5$. Its inverse image under that surjection is a nonempty open of seven-forms. Intersect it with the independent septic injection open to choose

$$
\sigma:\Lambda^2X\hookrightarrow\Lambda^9X,
\qquad
\sigma\Psi:X\hookrightarrow\Lambda^{11}X.
\tag{15}
$$

In particular $\sigma\notin\Psi\Lambda^4X$, because membership would imply $\sigma\Psi=0$ using $\Psi^2=0$.

Now set $\rho=0$. For $T_{3,4}(\alpha,\beta,\gamma)=0$, the third row reads

$$
\Psi\alpha+\sigma\gamma=0,\qquad \gamma\in\mathbb C.
$$

The exclusion just proved forces $\gamma=0$. The cubic kernel identity gives $\alpha=\Psi a$ for some $a\in X$. The second row is $\sigma\beta=0$, so $\beta=0$ by (15). The first becomes $\sigma\Psi a=0$, so $a=0$. All inputs vanish.

## Length-three witness in dimension fourteen

Use the separately proved [cubic-septic product theorem](cubic-septic-product-fourteen.md): the actual pair space $\Lambda^3X\times\Lambda^7X$ contains a nonempty open on which

$$
\Psi\sigma:\Lambda^2X\xrightarrow{\sim}\Lambda^{12}X.
\tag{16}
$$

The theorem proves existence analytically by choosing a generic cubic primitive for a suitable symplectic contraction, then using cubic exactness to factor a symplectic fifth power as $\Psi\sigma$. It does not rely on a rank search. Its whole-source review is a separate dependency of this application.

Intersect the nonempty product open with the cubic concentration open giving (9) and the independent septic injection open

$$
\sigma:\Lambda^3X\hookrightarrow\Lambda^{10}X.
\tag{17}
$$

All three are nonempty opens in the same irreducible pair space, so they hold on one actual pair. Moreover (16) implies that $\Psi\sigma$ acts injectively on $X$: a nonzero vector kernel could be wedged with a linearly independent vector to contradict its injection on $\Lambda^2X$.

Set $\rho=0$. If $T_{3,5}(\alpha,\beta,\gamma)=0$, its third row is

$$
\Psi\alpha+\sigma\gamma=0,\qquad \gamma\in X.
$$

Left multiplication by $\Psi$ gives $(\Psi\sigma)\gamma=0$, since $\Psi^2=0$. Product injectivity on $X$ gives $\gamma=0$. The last identity in (9) now gives $\alpha=\Psi a$ for some $a\in\Lambda^2X$. The second row is $\sigma\beta=0$, so (17) gives $\beta=0$. Finally, the first row says

$$
\sigma\Psi a=-(\Psi\sigma)a=0.
$$

By (16), $a=0$, and hence $\alpha=0$. This proves the length-three injection.

## Simultaneous coefficient and full generic conclusion

For a fixed $s$, each of the three maximal-map injectivity conditions is open in the common affine space $\mathcal P_s$: its entries are polynomial in the same actual exterior coefficients $(\sigma,\rho,\Psi)$. The preceding constructions show separately that all three opens are nonempty. Their finite intersection is therefore nonempty by irreducibility.

The special choices $\rho=0$ or $\sigma=\rho\omega$ prove nonemptiness of separate opens. They are not imposed simultaneously on the final tuple. In particular no block is replaced by an unrelated matrix with independent entries, and the final actual tuple must satisfy all three conditions.

For every tuple in that intersection, the degree reduction makes (5) injective on every old string in every physical degree at most $P_s$. Absence of incoming model differentials then gives zero cohomology in that entire range. The exact graded model transfers the vanishing to the actual coefficient (2).

Perfect exterior duality on dimension $N=23+s$ gives $h_C^p=h_C^{N-p}$, so every degree at least $N-P_s$ also vanishes. The remaining support is

$$
[P_s+1,N-P_s-1]
=\left[\frac{s}{2}+8,\frac{s}{2}+15\right]
=\left[\frac{N-7}{2},\frac{N+7}{2}\right],
$$

proving (1).

For every fixed physical degree, the cohomology dimension of an actual odd exterior coefficient is its fixed chain dimension minus the ranks of its incoming and outgoing multiplication maps. It is upper semicontinuous in the full septic coefficient space. The finitely many forbidden-degree zero conditions are therefore open and hold at the constructed coefficient. Their intersection is a nonempty full coefficient open, hence dense.

The accepted fixed GCW-to-RC implication in the frozen conjecture baseline now gives the prescribed RC multiplicities in every nonzero-index residue. At odd total dimension the two GCW endpoints may occupy the zero-index residue; this proof does not require them to vanish. Thus the conclusion is precisely the fixed RC statement, without asserting strongness of the outputs.

## Coverage and source binding

At the time of this derivation, the accepted current ledger covers every septic dimension $7\le N\le27$. The separately submitted eight-variable source proves the isolated dimensions $29$ and $31$. The present theorem adds $33,35,37$, producing, after the respective complete reviews,

$$
\{7,8,\ldots,27\}\ \cup\ \{29,31,33,35,37\}.
$$

Dimension 28 remains the first uncovered septic dimension. A spectator preserves established fixed low-degree vanishings, but does not prove the moving closed window at the intervening even dimensions. The outputs of this theorem are not asserted strong and are not fed back into the strong-seed premise. No all-dimensional septic or universal RC theorem follows.

The following frozen sources bind the exact premises and adapted witnesses. The one-operator theorem is used in its uniform form and does not import the nonic strong-21 seed into the septic proof.

| Source | SHA-256 |
| --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` |
| `msg/septic-strong23-concentration.md` | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| `msg/septic-symmetric-review.md` | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` |
| `msg/nonic-auxiliary-ten.md` | `85d59d30ed8c861dc109d84ccc421e4f2fa4d1c94bfbb34195b4c9c420133fd9` |
| `msg/nonic-auxiliary-twelve.md` | `01a60cfe5c254e27b66028edb3a353e825dbd5db00573ae7ca91dba05bb0a6ef` |
| `msg/nonic-auxiliary-fourteen.md` | `c9d5e87d1d17d791f63a976f98045163b917abe4f4da2b1d27ce65d3d4d48c09` |
| `msg/cubic-septic-product-fourteen.md` | `4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119` |
| `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md` | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| Its `exterior-product-density-compressed-independent-review.md` | `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| Its `-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| Its `-scaling-fresh-review.md` | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The author read the complete one-operator foundation, eight-variable source, three adapted nonic proofs, cubic-septic product proof, and density theorem. The accepted cubic theorem and fixed conjecture baseline were already read in full during the earlier work of this agent. Transitive strong-seed certificates are imported through their completed reviews, not replayed. The parent supplied the construction outline; the independent length-two calculation is a contributor check only.

Promotion requires a fresh uninvolved review of this complete assembly, together with acceptance of its separately reviewed depth-premise assembly and cubic-septic product theorem. The optional integer witness in the nonic ten-variable source is not used.
