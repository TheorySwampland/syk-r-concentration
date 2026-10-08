# Independent review of the Laughlin square contraction obstruction

Date: 2026-10-08. Reviewer: Lacia, `/root/principal_resolution_mechanism/square_contraction_fresh_review`.

**Verdict: PASS for the complete frozen source, without correction.** The cluster estimate produces the stated full contraction kernel, and its intersection with every subspace of the prescribed codimension gives the claimed positive corank. The order-six example, the distinction from top-exterior duality, and the seed limitations are valid at their stated scopes.

## Frozen source and scope

The complete reviewed source is [Laughlin square contraction obstruction](laughlin-square-contraction-obstruction.md), SHA-256 `0e3e252a3127b2123dae3b601570e1ba5d146bc33c650c32e5ed9b81b0cfcc32`.

This reviewer had no role in deriving or checking the source before this review. The unit entry and input guide were read in full before reviewing it. The review covers every mathematical assertion in the frozen source: the setup, theorem, cluster proof, evaluation-jet argument, restriction and corank proof, both specializations, accepted order-six example, dual-map translation, seed comparison, higher-codimension example, and final scope limitation. The author's and contributors' reported checks were not used as mathematical evidence for the new proof. No derivation messages or contributor discussions were consulted.

The accepted square result is a separate premise for the ordinary-multiplication side of the order-six example. Its source and complete review were inspected to verify their actual scope and source binding. This review does not reopen the accepted nested coefficient certificate or rational-pole theorem. No rank matrix, parameter scan, numerical test, or certificate execution was performed. The frozen source was left unchanged; only this review was written. The Markdown style skill is applied.

The following dependency hashes were checked against the files inspected:

| Dependency | SHA-256 | Scope used here |
| --- | --- | --- |
| [Critical square source](even-laughlin-square-critical.md) | `198b8bb399ae2bb25500f480166cf1492e1865644242cd3338615885337a9be1` | Complete order-six square map; one uniform highest-weight block at larger order. |
| [Order-six confluence source](even-laughlin-square-r6-confluence.md) | `eb8db7dfe6f77b07aee7150820da7bc59cfca10467b79ad19c14e3fe454e2a37` | Accepted proof of the order-six square isomorphism and the earlier five-variable cluster count. |
| [Complete square review](even-laughlin-square-review.md) | `e6bac97a756ed4198081bce17851f1d64e5cebf6fb0dc986a0efc7cbd263c079` | Acceptance bound to the two preceding source hashes and the first-power input. |
| [First-power input](even-laughlin-first-lefschetz.md) | `b55e850eeac830a13ee0c06e92caac58d88edb1ccc3c738265c0b8edee716f4d` | Its stated first-power maximal-rank theorem at cubic exponent, as imported by the accepted square package. |
| [Four-form-power analysis](fourform-power-uniform-progress.md) | `f131adf27d2111f8201da85fc923a6b801060d7271bf05a57ab08deda3b2fb94` | The spectator example illustrates the same distinction between ordinary multiplication and middle contraction. |
| [Inverse-four-form seed theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-fourform-seeds.tex) | `aeed56f4b0b1479b58d9a2b537ca4b590a7e563efd67b4e7e19f5a786258cade` | Previously accepted odd-dimensional existence at source degree two. |

The fixed conjecture was also read in full and has its recorded SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`.

## Form and map type

The polynomial $\Delta_p^m$ is alternating because $m$ is odd, and its separate degree is exactly $m(p-1)$. It therefore represents an element of $\Lambda^pW$ for the stated $n=m(p-1)+1$. Since $E=W^*$, the square is a covariant form on $E$:

\[
F\in\Lambda^{2p}W=\Lambda^{2p}E^*.
\]

Restriction to $H\subset E$ consequently gives an actual element of $\Lambda^{2p}H^*$. Evaluation on $x\wedge y$ defines the displayed map from $\Lambda^pH$ to $\Lambda^pH^*$. It is symmetric because exchanging the two inputs contributes $(-1)^{p^2}=1$. Its domain and codomain have equal dimension, so its kernel dimension is its corank.

The proof does not require $F\ne0$ or any genericity of $A$, $H$, or the evaluation point. If restriction makes $F_H$ zero, the asserted lower bound remains valid. The conditions $N\ge p$ and $d\le p$ ensure that the binomial coefficient in the conclusion is meaningful and positive.

## Cluster estimate

Exterior multiplication is represented, up to a fixed nonzero convention factor, by the signed shuffle sum of the two Vandermonde powers. Distribute the chosen $d$ coordinates between the two size-$p$ blocks, with occupancies $h$ and $d-h$. Their internal pair factors contribute at least

\[
m\left(\binom h2+\binom{d-h}{2}\right)
\]

to the order in the cluster displacements. Since $d\le p$, a balanced distribution is feasible in the two blocks. For $d=2k$ the minimum is $k(k-1)$, and for $d=2k+1$ it is $k^2$. Both equal $\lfloor(d-1)^2/4\rfloor$.

After substituting $z_i=t+x_i$, each internal difference is a difference of two displacement variables. All other factors are polynomial. Every shuffle summand therefore lies in $(x_1,\ldots,x_d)^{m\mu_d}$, and summing cannot lower this ideal membership. This proves vanishing of every derivative of total selected-slot order strictly below $m\mu_d$, with the unselected variables still arbitrary.

No division by a Vandermonde is involved in this argument. In particular, no separate regularity or limit assertion about rational shuffle summands is needed. The earlier five-variable count in the confluence source is consistent with this calculation, but the general count here follows directly from the displayed shuffle expression.

## Jet contraction

For $s<n$, the functionals $e_t^{(0)},\ldots,e_t^{(s)}$ are linearly independent: on $(u-t)^b$, $0\le b\le s$, their evaluation matrix is diagonal with entries $b!$. Taking $s=d+c-1$ is permitted by $d+c\le n$, so the osculating space has dimension exactly $d+c$.

The increasing $d$-tuples of derivative orders form a basis of its $d$th exterior power. Their maximal total order is attained by the last $d$ available orders, namely $c,c+1,\ldots,c+d-1$, and is

\[
dc+\binom d2.
\]

The strict inequality in the theorem places every such tuple within the vanishing range of the cluster estimate. Differentiating the evaluation polynomial in its selected slots is precisely evaluation of $F$ on the corresponding derivative functionals, with the same fixed normalization as the original alternating-polynomial convention. Thus the displayed vanishing on derivative inputs and ordinary evaluations is valid.

Ordinary evaluations span $E$: their common annihilator in $W$ consists of polynomials vanishing at every complex number, hence is zero. Multilinearity then extends the vanishing independently in every remaining slot. This proves $\iota_\xi F=0$ as a full $(2p-d)$-form for every $\xi\in\Lambda^dO_{d+c-1}(t)$. The argument does not stop at a single confluent value or a restricted class of residual inputs.

## Restriction and radical dimension

The intersection estimate is

\[
\dim(H\cap O_{d+c-1}(t))\ge(n-c)+(d+c)-n=d.
\]

Choose any $d$-plane $D$ in this intersection and any nonzero $\eta\in\Lambda^dD$. The full contraction identity gives

\[
F(\eta\wedge\alpha\wedge y)=0
\qquad
\left(\alpha\in\Lambda^{p-d}H,\quad y\in\Lambda^pH\right).
\]

Consequently the entire image of wedge multiplication by $\eta$ lies in the radical of the restricted middle pairing.

This image has the claimed dimension even when $\alpha$ is not decomposable. Choose a complement $H=D\oplus K$. Every component of $\Lambda^{p-d}H$ containing a factor from $D$ is killed by wedging with $\eta$, while the map from $\Lambda^{p-d}K$ is injective in an exterior basis. Equivalently, its image is the copy of $\Lambda^{p-d}(H/D)$ obtained after choosing the nonzero generator $\eta$. Hence

\[
\dim\ker T_{F_H}\ge\binom{N-d}{p-d}>0.
\]

This proves the theorem for every eligible $H$, without any transversality hypothesis. Different choices of the evaluation point may yield additional radical vectors, but the source neither needs nor asserts their independence.

## Specialization and accepted example

For $d=5$, $\mu_5=4$. At $c=0,m=3$, the required comparison is $12>10$, giving $\binom{n-5}{p-5}$. At $c=1$ and odd $m\ge5$, it is $4m>15$, giving $\binom{n-6}{p-5}$. In both stated applications $p\ge6$, so $d\le p$; the remaining dimension hypotheses also hold. Since $m$ and $p-1$ are odd, $n$ is even and every hyperplane has odd dimension.

At $p=6,m=3$, the ambient dimension is $16$. The new theorem gives corank at least $\binom{11}{1}=11$ for

\[
T_{A^2}:\Lambda^6W^*\longrightarrow\Lambda^6W.
\]

The accepted package, with the matching hashes above, separately proves

\[
A^2\wedge-:\Lambda^2W\longrightarrow\Lambda^{14}W
\]

is an isomorphism. Its complete-power conclusion uses the accepted first-power theorem, propagation of the square's critical isomorphism to lower and upper degree by exterior multiplication and duality, and the fact that $A^3$ has degree $18>16$. This is exactly the ordinary-multiplication assertion imported by the source. The newly proved degree-six contraction kernel concerns a different map, so the two conclusions coexist.

The linked spectator example is also an appropriate comparison. Extending a symplectic power from an even-dimensional space by a direction on which it vanishes gives contraction-kernel vectors containing that direction. Its ordinary multiplication splits into the two adjacent symplectic Lefschetz maps. The present order-six example establishes the distinction directly for the accepted Laughlin form, without that extension. Neither example is a generic counterexample.

## Top dual and seed boundary

Let $a=(r-2)/2$ and $n_r=3r-2$. With a nonzero top covector $\nu$, as required for the perfect top pairing, the dual form has degree

\[
n_r-2r=r-2=2a.
\]

For $x,y\in\Lambda^aW_r$, its pairing is

\[
F_r^{\mathrm{dual}}(x\wedge y)
=\nu(A_r^2\wedge x\wedge y).
\]

The right side pairs $A_r^2\wedge x\in\Lambda^{n_r-a}W_r$ with $y$ by perfect top duality. Thus the dual form's middle contraction has exactly the rank of the critical ordinary square map. At $r=6$ its degree is four and its source degree is two. This does not identify it with the literal degree-twelve form on $W_r^*$.

The desired inverse degree $4j$ forces $r=4j+2$ in this construction. The accepted complete order-six theorem supplies the corresponding nonsingular degree-four form only on its even ambient dimension. No passage from that even-dimensional conclusion to an odd-dimensional restriction is asserted or established. The independent accepted inverse-four-form seed theorem covers $j=1$ in every required odd dimension $N=q+4\ge7$. For $j\ge2$, importing full ambient nonsingularity by this square-map route would require the still-missing complete critical maps at $r\ge10$; the cited uniform highest-weight block alone is insufficient.

For the literal-square seed proposal, $p=2j$, $N=q+2p$, and odd $q>p$ give $N\ge3p+1$. At $m=3$, the entire available ambient dimension is $3p-2$, so it cannot contain such a target subspace. For odd $m\ge5$ and $p\ge6$, every hyperplane restriction is singular by the proved bound. These are valid obstructions to those prescribed constructions.

The higher-codimension limitation is stated correctly. At $p=6,m=5$, one has $n=26$ and the proposed dimension $21$ has $c=5$. For $1\le d\le6$,

\[
5\mu_d\le\frac54d(d-1)
<\frac12d(d-1)+5d,
\]

where the second inequality follows from $3(d-1)<20$. Hence no eligible $d$ satisfies the strict criterion. Failure of this sufficient obstruction says nothing about the actual invertibility of that restriction. Other larger codimensions may satisfy the criterion at other parameters; the source claims no blanket exclusion beyond it.

The final limitations agree with the fixed conjecture. The theorem concerns one structured family of even covariant forms. It supplies neither a full-parameter generic obstruction for an odd SYK differential nor a new strong seed. RC quantifies over generic odd forms and nonzero-index residues, while the strong-seed critical degree discussed here is the zero-index endpoint in odd dimension. The result therefore adds no accepted RC parameter and does not prove or refute universal RC.
