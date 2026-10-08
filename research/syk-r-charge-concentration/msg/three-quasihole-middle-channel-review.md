# Review of the three-quasihole highest-source channel

Date: 2026-10-08. Reviewer: `/root/ballot_generic_multiplier`. Verdict: **PASS**, with the scope stated below. The reviewer was not involved in either mathematical derivation. No correction to either source is required.

## Source and review scope

The following sources were read completely and their SHA-256 hashes independently verified:

| Source | SHA-256 |
| --- | --- |
| [Highest-source channel](three-quasihole-middle-channel.md) | `5b7d8609c93778fe56f8cb9c8a7406b92de26631e7e0536231d106b6010b62f3` |
| [Smooth cubic channel criterion](smooth-cubic-channel-injectivity.md) | `9885bc2f318439c50427cb82bd7bbee7fcc733a3a37211f6e80e81fb2415d8e7` |

[ENTRY](../ENTRY.md) and the [input description](../input/README.md) were read in full. The [candidate source](three-quasihole-low-spin-candidate.md), hash `0f234aaeb9842ccc5ca33fa534e5375dcd194f483279b7e55b4a5f08bc71693e`, was read completely; the imports needed here are the polarization convention, the nonzero $S^3$ component, its physical lowering operator, and the smooth coefficient in that same component. This review does not repromote its other claims.

The accepted [contravariant ideal-descent source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), hash `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`, was also read completely. The present argument needs its abstract Theorem 1 and the contravariant-form facts in Section 2, with coupling $+2$. It does not import its negative-coupling exterior application. The primary Sahi and Feigin–Jimbo–Miwa–Mukhin passages cited below were checked directly.

The two displayed coefficient evaluations had already been evaluated independently by two methods. As instructed for this review, their raw finite sums were not replayed. The review checks their finite coefficient formulas, signs, orbit normalization, displayed rational arithmetic, and exact channel implications. No matrix-rank trial, parameter scan, or certificate replay was performed.

## Actual coefficient and orthogonal complement

For $V=S^{3q}$, the exterior basis vector

\[
\alpha_0=v_0\wedge\cdots\wedge v_{q-1}
\]

is the unique vector of maximum weight $A=q(2q+1)$, so it generates the unique highest source component $M_q=S^A$. Wedge multiplication by this fixed basis vector kills exactly the Slater terms sharing one of its indices. On terms supported in $\{q,\ldots,3q\}$ it is injective, since each target basis vector has a unique complementary $q$-subset. There is therefore no cancellation hidden in the first coefficient reduction.

For increasing indices $a_i=i-1+\lambda_{q+1-i}$, the condition $a_i\ge q$ for every $i$ is exactly $\lambda_q\ge q$. Writing $\lambda=(q^q)+\nu$ proves the coefficient selection in equation (5) of the channel source. The separate-degree bound ensures that a formally selected partition whose largest index exceeds $3q$ has coefficient zero; enlarging the test to all partitions introduces no extra condition.

The torus constant-term identity has the correct sign and power of $e_q$. In detail,

\[
s_{(q^q)+\nu}(z^{-1})=e_q^{-q}s_\nu(z^{-1}),
\qquad
\Delta_q(z^{-1})=(-1)^{\binom q2}\Delta_q(z)e_q^{-(q-1)}.
\]

Consequently the product inside Schur orthogonality is

\[
(-1)^{\binom q2}\Delta_q^4e_q^{-(2q-1)}P\,s_\nu(z^{-1})
=(-1)^{\binom q2}\mathcal D_2\frac{P}{e_q}s_\nu(z^{-1}).
\]

The Weyl normalization is $1/q!$. This verifies equation (7), including its final interpretation as $\langle P,e_qs_\nu\rangle_2$. Since the Schur polynomials span the full symmetric ring, equation (8) is exact for the physical exterior map.

## Shared Jack basis and descent

[Sahi, Introduction](https://arxiv.org/html/q-alg/9608013), states torus orthogonality with density $\prod_{i\ne j}(1-z_i/z_j)^{1/\alpha}$. Thus $\alpha=1/2$ gives precisely $\mathcal D_2$. This use does not identify Sahi's separate combinatorial pairing with the Dunkl Fischer pairing.

The plus-sign Dunkl and Cherednik operators, their commutativity, and the Jack eigenvalue polynomial in equation (10) agree with [Feigin–Jimbo–Miwa–Mukhin, Section 2.1, equations (2.1)–(2.7)](https://arxiv.org/html/math/0112127#S2.SS1). At coupling two the monic Jack basis is regular; the same section also gives the absence of positive-parameter poles.

The Fischer orthogonality argument is valid independently of the torus product. The adjoint relations imply

\[
(z_iT_i)^\dagger=z_iT_i,
\qquad s_{ij}^\dagger=s_{ij}.
\]

Therefore each Cherednik operator is self-adjoint, and their commuting product is self-adjoint. The numbers $\lambda_i+2(q-i)$ are strictly decreasing; equality of their eigenvalue polynomials forces equality of the partitions. Distinct Jack polynomials are consequently Fischer-orthogonal.

For any $S_q$-invariant positive Hermitian inner product on homogeneous degree $d>0$, each $1-s_{ij}$ is positive semidefinite. Thus

\[
\sum_i z_iT_i=d+2\sum_{i<j}(1-s_{ij})
\]

is positive definite and excludes a nonzero common Dunkl kernel in positive degree. The minimal-degree-radical argument in Section 2 of the imported source then proves Fischer nondegeneracy; averaging proves it on the symmetric ring. This is enough to make every orthogonal Jack norm nonzero. The torus norms are likewise nonzero by its positive Hermitian realization and the real Jack coefficients.

Because $e_q$ is symmetric, the product rule gives $\mathcal C_i e_q=e_q(\mathcal C_i+1)$. Monicity and the shifted eigenvalues establish

\[
e_qJ_\lambda=J_{\lambda+(1^q)}.
\]

Hence $e_qR$ is the span of exactly the Jack basis elements with last part at least one. The two nondegenerate diagonal pairings have the same orthogonal complement to this subspace. Finally,

\[
B_2(P,e_qh)=B_2(e_q(T)P,h)
\]

and nondegeneracy on the full symmetric ring prove equation (13). No assertion of nondegeneracy on a truncated rectangle is needed.

After extracting $\Delta_q^3$ from the physical lowering action, its contribution is $3(q-1)e_1$, leaving exactly $F_3=3e_1-\sum_i z_i^2\partial_i$. Thus the parameter copy of $S^3$ is $F_3$-stable. If all channels vanished, equation (13) would place that entire nonzero copy in $\ker e_q(T)$. The imported ideal descent applies with $D=3$, $\kappa=2$: regularity was just verified and every required coefficient $3+2j$ is nonzero. This is a contradiction. The same argument applies to the $SL_2$-stable subspace of the full three-quasihole family annihilating all of $M_q$, proving the slightly broader statement in the source at exactly its stated scope.

## Uniform bound and smooth channel table

For every active channel, Schur's lemma identifies its contribution with a nonzero multiplicity vector times the corresponding transvectant. The four source irreducibles are distinct, so different active channels cannot cancel in the target. Their fixed-cubic kernels must be intersected, as in equation (4) of the smooth-cubic source.

For a nonzero cubic with affine representative $p(z)$, the coefficient of the highest derivative in the order-$r$ transvectant is $(3)_r p(z)$. This follows by collecting the leading $F^{(r)}$ terms: their cubic derivatives combine into the $r$-th radial derivative of a homogeneous cubic. At an ordinary point with $p\ne0$, the local solution space has dimension at most $r$. Polynomial restriction is injective into that local solution space. Since some channel is active, every nonzero $C\in L_q$ therefore has highest-source kernel dimension at most three, including singular cubics.

For smooth cubics, projective $GL_2$ equivalence permits $P=X^3+Y^3$ without changing the kernel dimensions. The formulas (6)–(7) in the smooth-cubic source follow from the stated transvectant convention. Re-expanding their coefficients gives exactly the second- and third-order recurrences (9) and (11). In the second-order recurrence, the constant equation kills $f_2$, and the only permitted terminating indices are $a$ and $a-1$. Thus the chains starting at zero and one survive in precisely the stated congruence classes. In the third-order recurrence, every residue class terminates at one of $a,a-1,a-2$, leaving three independent solutions.

For the first channel, smoothness makes each root multiplicity of a nonzero solution equal to $a/3$, so the kernel is zero unless $3\mid a$, and then it is the line $\mathbb CP^{a/3}$. The identities (12)–(13) show that the second and third channels have no common kernel for $a\ge3$. The two explicit evaluations in (14) are

\[
18b(3b+1)z(1+z^3)^{b-1},
\qquad
-162b^2(b-1)(1-z^3)(1+z^3)^{b-2}.
\]

They are nonzero in the required ranges, including $b\ge2$ for the first/third pair under $a\ge4$. These checks prove every row of the complete active-channel table. The stated exception at $a=3$ is real and is correctly excluded.

## Targeted coefficient and channel identification

The polarization convention makes each exponent orbit contribute its raw sum times its displayed coefficient divided by its orbit size. The orbit sizes are $3,6,1$ at $q=3$ and $10,60,10,20,30$ at $q=5$.

For equation (15) of the channel source, expanding

\[
(z_2-z_1)^3(z_3-z_1)^3(z_3-z_2)^3
\]

with first-factor $z_1$ exponent $j$ gives the sign $(-1)^{a+b-3+j}$ and the three binomial factors exactly as printed. Equation (17) is also the exact finite coefficient formula: write each ascending Vandermonde as $\det(z_i^{j-1})$, choose the first two exponent permutations, and require the residual exponent vector to be the third permutation. There is no extra factorial or orientation sign. The displayed normalized contributions sum respectively to $-56$ and

\[
\frac{783+1854-864+1152-738}{10}=\frac{2187}{10}.
\]

The raw integer sums are the previously twice-evaluated finite arithmetic input; this review does not claim a third evaluation of them.

At $q=3$, the indices $(3,4,5)$ are disjoint from the highest source indices $(0,1,2)$, so the nonzero coefficient gives a nonzero Cartan highest product. An active Cartan channel is injective after fixing the smooth coefficient, as asserted.

At $q=5$, $\Lambda^{10}S^{15}$ has highest weight $60$ and only one vector of weight $58$: the unique one-step move from the highest wedge. That line is the lowering of the highest line and contains no highest vector. Thus the Cartan channel of weight $A+3=58$ vanishes. Directly,

\[
F\alpha_0=11\,v_0\wedge v_1\wedge v_2\wedge v_3\wedge v_5,
\qquad \alpha_1=F\alpha_0/55.
\]

The tensor $C_+\otimes\alpha_1-(FC_+/3)\otimes\alpha_0$ is a highest vector in the first channel. Lowering the vanished Cartan product gives its actual image as $(1+55/3)C_+\wedge\alpha_1=(58/3)C_+\wedge\alpha_1$. The coefficient indices $(4,6,7,8,11)$ are disjoint from those of $\alpha_1$, so this image is nonzero. Since $3\nmid55$, the smooth first-channel criterion proves the claimed injection.

## Acceptance boundary

The review accepts the exact physical coefficient-to-positive-Dunkl equivalence, nonemptiness of the actual channel set for every odd $q\ge3$, the bound $\dim\ker(m_C^q|_{M_q})\le3$ for every nonzero $C\in L_q$, the complete smooth-cubic active-channel table, and injection on $M_3$ and $M_5$ for the specified smooth coefficients, of dimensions $22$ and $56$.

The actual incoming image is exactly $\mathbb CC\subset L_q\cong S^3$. Since $M_q\cong S^{q(2q+1)}$ and $q(2q+1)>3$, its intersection with that line is zero. Thus any kernel left on $M_q$ consists of actual nonboundary cycles. Neither source controls the other irreducible source components or proves $\ker m_C^q=\mathbb CC$, and neither adds generic RC coverage.

An uninvolved contributor independently re-derived the complete smooth-cubic source and its physical interface, with a full-source PASS. A second uninvolved contributor checked the coefficient-to-Dunkl and ideal-descent portion separately. The author of this review read both complete target sources and all imported local sources stated above; no earlier proof-author verdict was used as a substitute for these mathematical checks.
