# Trilinear kernel review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS at the final frozen hash below**, after one abstract-hypothesis qualification was corrected. This is a complete review of the assembled new source and its new supporting arguments. The results exclude weakened approaches and give conditional geometric restrictions; they prove no new RC case, uniform endpoint bound, or generic complete-kernel regularity theorem.

## Frozen source

| Artifact | SHA-256 |
| --- | --- |
| [Complete main source](trilinear-kernel-progress.md) | `07785effdf17de0978e42dff561db98ca2b06beb54e5623edab0d48aa991632d` |
| [Square-zero construction](square-zero-structure.md) | `568fe5a97894d9cf81406f1014530350f6743899ff10a6657aea1691e2e9c088` |
| [Literature companion](trilinear-literature.md) | `205130a8e5eb6d38d5f970a340e148067bb977dc534030e7d6d9b9fb22a36eef` |
| [Jacobi check](graded-jacobi-check.md) | `d5ff1bce99a38e395dad6562cc94918e2a72f2e7a9526792e99cfbbd68cc52de` |
| [Pencil check](trilinear-pencil-check.md) | `06a3e21f2485f7a7d5437ecb9a961448026b0dbb369462c4c8975aa7e096a400` |
| [Square-zero component review](square-zero-structure-review.md) | `548385712d4cefd947bc2fe80cc64ff75f898ba9f75b6f3da6613ba683c83d3e` |
| [Literature component review](trilinear-literature-review.md) | `066c4fbdc456026ae1b152fe4ecf093195ce8cfb6f265f53fda6a299fc2c839d` |

Every file in this table was read completely. The final main source was read again after the correction. The external theorem statements and definition used by the literature companion were checked directly against their primary sources. No additional reviewer thread, finite rank search, or certificate replay was used.

The pencil check records the older whole-source hash `b3901a4341527f9b1a84213a1187a1b4f2e14f2346bf2a3321358c0d7f3525ec`, but explicitly reviews only the section “Large exterior square-zero subspace.” Its exact section digest remains `55d3c85a53a2649d616f5663e4a6f987ebbe0f1572c4915335931e61be6da7e5` in the final main source, as independently checked here. The later qualification lies outside that section. There is therefore no ambiguity about which pencil proof received the component check; this report binds the entire final assembly.

## Accepted input

The Laughlin theorem, its direct polynomial-plane cycles, and the optional exact span formula are reused as accepted results. Their numerical or external-theorem evidence was not replayed. The following current hashes agree with the imported inventory:

| Accepted input | SHA-256 |
| --- | --- |
| [Adjacent isomorphism source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md) | `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce` |
| [Direct cycle source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-resultant-cycle-model.md) | `0d7de48c319cc7514805259028ca2238923c3c0bda896c54538303dad7428f76` |
| [Common-factor span source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/laughlin-polynomial-plane-intersections-and-square-zero-spans.md) | `f87e175c364edcbad44d47a84508b391e8821557c6741a744499980ff384924b` |
| [Common-factor algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/laughlin-polynomial-plane-square-zero-algebraic-review.md) | `a3e427af02fa9ca23de43d6d6a1d7c7a88fe93f546c2beddf3ac8f5e44100962` |
| [Commuting-kernel source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md) | `921437925cbbc27045952f5f00c9df1533324bc173b4c7bc2de920ccaf063e9b` |
| [Existing leaf test](kernel-leaf-regularity-test.md) | `d8dea3e6aa8a0d1a71488682efbf9b80b4e324cfa5ddf29b514c24f07cc5708b` |
| [Existing incidence criterion](kernel-incidence.md) | `16143376ce6665c9be5f19c6934916dcb1fafa2202712e54cf9db1e0a627edbf` |

The commuting-kernel source, leaf test, and incidence criterion were read to check their use in the new assembly. The relevant accepted span-review section was inspected to check the exact parameter substitution. This report does not replace those prior reviews or claim a new proof of their accepted inputs.

## Qualification and trilinear reduction

The original draft described the entire package of quotient-operator facts as valid for any fixed alternating three-form. Its injectivity assertion $K\to\operatorname{End}(W/K)$ requires zero radical: a vector in the tensor's global radical induces the zero operator. The author added “with zero radical” to that sentence before the final freeze. The actual exterior tensor already satisfies this condition, so the physical argument was unaffected. No accepted upstream file was changed.

For the physical tensor, the radical-free proof is correct: two complementary degree-$q$ monomials isolate any chosen nonzero coefficient of a degree-$q$ form. Perfect top pairing identifies its contraction kernel with the actual exterior annihilator. On the globally maximal-rank open, the accepted tangent identity gives square-zero of the full kernel, and the induced symplectic quotient operators have the stated normalization, commutativity, and self-adjointness.

The character factorization correctly uses primary-space dimensions. It does not assume diagonalizability or identify a character multiplicity with half the kernel jump. If $\alpha\in K_B$ also has maximal rank, then $K_B\subseteq K_\alpha$ and equal dimensions give equality. Conversely any maximal-rank form with kernel $K_B$ lies in that kernel because its square is zero. Thus the kernel-map fibers are exactly the stated linear spaces with their character hyperplanes removed. This recovers existing structure without adding a numerical bound.

The target translation is correct: for nonzero $B$ at $N=3q$, the incoming degree-zero map has rank one, hence $h_B^q=k-1$. Therefore $k\le q+1$ is precisely $h_B^q\le q$. It remains a desired bound.

## Abstract comparison

For a fixed nonzero contraction vector, the decomposition $\widetilde\omega=b^*\wedge\sigma+\tau$ realizes a maximal-rank alternating form on a complementary space. Openness then gives the parity-minimal contraction nullity for a general tensor. Varying that tensor is different from varying its contraction point. The accepted cubic exterior nullity $4$ in dimension $84$ is indeed larger than the parity minimum $2$.

The opposite example also works exactly: a direct sum of $s$ three-dimensional volume forms has zero radical, and contracting at a vector nonzero in every block gives rank $2s$ and kernel $\bigoplus_i\mathbb Cb_i$ of dimension $s$. Two kernel vectors contribute proportional components in each volume block, so the kernel is 2-singular. This rules out uniformly small contraction kernels for arbitrary radical-free three-forms; it asserts nothing about the additional lower-degree exterior maps.

## Physical pencil construction

The elementary pencil proof is complete relative to the two accepted Laughlin inputs. Every $\alpha_{s+tz}$ lies in $\Lambda^q\mathbb C[z]_{\le q+1}$, a one-particle space of dimension $q+2<2q$. Thus products of any two pencil-span vectors vanish literally in the exterior algebra.

The dimension $2q+1$ is exact. Each coefficient of $s^{2q-j}t^j$ in $\prod_i(s+tx_i)^2$ is nonzero, homogeneous of total degree $j$, and remains nonzero after multiplication by the Vandermonde. Distinct total degrees make the resulting vectors independent. Evaluation at $2q+1$ distinct affine parameter values recovers every coefficient by an invertible Vandermonde system. Therefore the values and coefficients span the same $(2q+1)$-dimensional space.

The adjacent injection forces full support of $D$. Restricting a hypothetical hyperplane-supported form would inject a space of dimension $\binom{3q-3}{q-1}$ into one of dimension $\binom{3q-3}{q-2}$, which is smaller. Hence $D$ is outside the pencil span, and adjoining it increases the dimension by one.

Injection in every smaller old degree follows by extending a nonzero coefficient of a hypothetical cycle with a disjoint monomial to degree $q-1$. After adding two spectators, multiplication preserves spectator degree, so these lower injections prove degree-$(q-1)$ injection on the enlarged space. The resulting $K=\mathbb CD\oplus P$ has dimension $2q+2$, contains a lower-regular $D$, and is square-zero.

The distinction from a complete maximal-rank kernel is decisive and correctly proved. The cycles $\alpha_1$ and $\alpha_{z^{q-1}}$ have disjoint monomial supports, so their product is nonzero. The full annihilator is therefore not square-zero; it strictly contains $K$, and the accepted maximal-rank tangent theorem excludes $D$ from the globally maximal-rank locus. Extending $K$ to an inclusion-maximal square-zero subspace cannot repair the weakened premise: finite dimensionality guarantees such an extension, which still contains $D$ and retains at least this dimension. Inclusion-maximal square-zero subspace and full annihilator remain different conditions.

## Stronger square-zero companion

The companion's exponential construction passes as well. For $q=2m+1$, restricting $g$ to degree at most $m$ puts all its polynomial planes inside a space of dimension $2q-1$, so their span is square-zero. The same full-support and spectator arguments apply.

Its elementary dimension lower bound does not rely on the optional square-power theorem. After removing the fixed Vandermonde factor, evaluation of the symmetric polynomial $Q_g=\prod_i g(x_i)^2$ at repeated interpolation nodes gives the distinct monomials $\prod_j u_j^{2c_j}$ in independent coordinates $u_j=g(t_j)$. Their independence proves a span dimension at least $\binom{q+m}{m}$. Repeated-node evaluation is applied only to the symmetric quotient, so alternant vanishing causes no problem. Each factor in the displayed product for $\binom{3m+1}{m}$ exceeds three, proving the claimed exponential growth and strict inequality over $q+1$.

The exact dimension $1+\binom{2q+m}{m}$ is correctly labeled as an accepted stronger input. Homogenizing to degree $2m$ introduces a fixed degree-$m$ factor at infinity, so the common-factor theorem's parameter is exactly the one stated. The elementary obstruction remains valid independently of this exact value.

The full-annihilator equality after adding spectators follows because its other spectator-degree components would be lower-degree old annihilators. The separate cubic construction $\mathbb C(a+f+g)\oplus x(A\wedge F)$ has dimension ten, has square-zero products, and has a lower-regular distinguished form by the three-block Künneth calculation. For higher odd $q$, a product of one vector from each of three volume blocks is a degree-three annihilator, so that smaller construction does fail the required lower gap.

Finally, a lower-regular member excludes a common annihilating one-form. Substitution $n=3q$, $k=q$ into the exterior [Hilton–Milner theorem, Theorem 1.5](https://arxiv.org/html/2406.17857v3), gives exactly the companion's upper bound. It is consistent with the exponential examples and does not impose the missing full-annihilator condition.

## Jacobi obstruction

The full higher-degree obstruction is correct and independent of any classification theorem. For $2\le a=|D\cap A|\le q-2$, the two mixed input weights have respectively $q-a$ and $a$ positive entries and the same numbers of negative entries. They cannot be zero or roots of $\mathfrak{sl}(V)$. Their coordinate sums are zero, so quotienting characters by the determinant character cannot change this conclusion. Equivariance therefore kills both mixed brackets.

The wedge of the disjoint $A$ and $B$ volumes is nonzero; its dual support is $C$, while the dual support of the third input is $D$. Those supports are disjoint, so the dual-wedge bracket is nonzero. The Jacobi sum has exactly this one nonzero term. Nonzero rescalings and sign conventions cannot cancel it.

The integer range exists for every odd $q\ge5$ and is empty at $q=3$. The cited cubic comparison is supported by the explicit $E_8$ grading in [Borovoi–de Graaf–Lê, Section 4](https://arxiv.org/pdf/2108.00790). The new argument excludes only the stated three-component ordinary Lie algebra with both prescribed same-grade brackets nonzero. It supplies no exclusion of larger graded constructions or of the original concentration target.

## Geometric application

The external applications were checked at the level of their precise hypotheses and numerical direction.

* [Gow, Theorem 1 and Lemma 2](https://arxiv.org/pdf/1801.07529), require a maximal-rank member of a linear form space, with the stated field-size condition; they do not require the entire space to have constant rank. Their application over $\mathbb C$ recovers square-zero of the complete regular contraction kernel.
* The proof of [Draisma–Shaw, Theorem 4.1](https://arxiv.org/pdf/0909.5676), injects a 2-singular space into the second exterior power of its quotient dual. This gives $k\le\binom r2$. The radical-free hypothesis holds here. The odd-dimensional singular-line polynomial detects existence of a second kernel vector and need not detect drops from an already larger generic nullity. These statements give no linear-in-$q$ bound.
* [Graham, Corollary 1.2 and Theorem 1.3](https://arxiv.org/pdf/math/0305221), apply to complete projective families of positive constant rank, with the stated ampleness condition. For nonempty rank-drop locus of codimension $\delta$, a general $\mathbb P^{\delta-1}$ avoids it, and injectivity of contraction gives a $\delta$-dimensional constant-rank matrix space. Thus $\delta\le2k+1$ is valid. It is an upper codimension bound, not the lower bound required by the bad-incidence argument.
* The expected dimension $M-2$ and smoothness in [De Poi–Faenzi–Mezzetti–Ranestad, Theorems 3.4 and 3.8](https://aif.centre-mersenne.org/item/10.5802/aif.3131.pdf), concern a general three-form. Their stronger genericity conditions cannot be inferred merely from radical-freeness of the fixed exterior tensor.
* The smooth-conic requirement in [Jardim–Verbitsky, Definition 3.1](https://arxiv.org/pdf/1103.4431), excludes the natural quotient family described here when a three-dimensional parameter subspace exists. Its induced family is injective, and every restricted character is nonzero because it takes value one at $B$. Its degeneration set contains a projective line, which cannot lie in a smooth conic.

The internal geometry agrees with these restrictions. A positive-degree quotient Pfaffian nonzero at $B$ must have a projective zero on every parameter subspace containing $B$ of dimension at least two. Passing to its nonvanishing open does not produce a complete constant-rank projective family.

For $k\ge2$, lines through a regular point are parameterized by $\mathbb P(K_B/\mathbb CB)$, giving incidence dimension $M+k-3$. Each fiber over a line meeting the regular locus is a nonempty open of $\mathbb P^1$, so the line locus has dimension $M+k-4$. The equivalent reformulation of $k\le q+1$ follows. The $k=1$ case is correctly excluded, and the $k=2$ statement does not control components supported wholly over special points. The cubic comparison $84$ versus $82$ is arithmetically correct.

## Retained scope

The new note correctly preserves the distinction between a pointwise implication and a generic theorem. The earlier cubic counterexample rules out complete leaf regularity from only maximal endpoint rank and lower injectivity at the chosen form, while the earlier generic cubic result is compatible with it. Neither resolves the higher-degree generic question.

The condition $\dim(L^2+RT)\ge\dim L$ remains a sufficient, unproved estimate on lower-bad strata reachable from a globally maximal-rank, lower-regular form. Its lower-degree spaces $R$ and $T$ are extra exterior data absent from an abstract three-form. The new negative constructions do not satisfy all those hypotheses, and the geometric upper bounds do not supply the needed estimate.

No further correction is required at the final source hash. The accepted new conclusions are the square-zero counterexamples to weakened dimension premises, the direct higher-degree Jacobi obstruction, and the accurately scoped geometric comparisons. The full maximal-kernel bound, generic higher-degree leaf regularity, and universal RC remain open in this package.
