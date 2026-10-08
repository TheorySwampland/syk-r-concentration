# Independent review of the lower-irregular kernel-wall theorem

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete mathematical theorem and its stated scope.** No correction to the frozen source is required.

## Source binding and independence

The complete reviewed source is [Lower irregularity and multiplicity on a reachable kernel wall](kernel-leaf-lower-irregular-wall.md), SHA-256 `7e8a109de5f8f7fd6c9001fd566225ab9a4d7558356fdc46a494c9d0fb63fc88`. The hash was verified before the complete reading and again before this review was written. The source was not read before the author's freeze notice and was not modified.

The reviewer did not participate in the contributor derivation. Before the source froze, the reviewer read the accepted dependencies, independently checked their quantifiers, and checked the proposed all-dimensional growth statement from a short preview. The complete proof, including that extension, was then checked against the frozen source. A separate dependency-only check by `/root/kernel_wall_whole_review/dependency_quantifier_check` confirmed the incidence-component and general-wall quantifiers; that agent did not read or contribute to the candidate source. No rank trial, finite parameter scan, or certificate replay was performed.

The following source identities were read back:

| Dependency | SHA-256 |
| --- | --- |
| [Commuting kernel operator](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md) | `921437925cbbc27045952f5f00c9df1533324bc173b4c7bc2de920ccaf063e9b` |
| [Commuting operator review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-independent-review.md) | `ee975a2ecc23026d95296bc1143de5daa355129bbd036d5437288af84fdb0508` |
| [Abstract-scope clarification](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-abstract-scope-clarification.md) | `3637269d9e3a799921383957f3244d9c0f7ecf716c60b55471f924a0c6bf1ed1` |
| [Reachable-jump small product](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products.md) | `ffa0b3048a32ebcdf080f10ad0a747a69ce01a2fa28b803d192c40c4f90c3c93` |
| [Small-product review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products-independent-review.md) | `be8fe1cb144b34318efc6d2136f4ba9db4722c25e1fbb87f185c33a814d89552` |
| [Exterior density and rank-stratum theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| [Density review cited by the source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-betti-independent-review.md) | `5e5c7ed3390c686f15ab1dfe77ae0c0166b512a1480762aa6380a4bd63c5347f` |

The other two complete density reviews were also read: [generator-gap review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-generator-gap-review.md), hash `c469c0acd9b844cfc95ce716a1a350c0782898464bdab58e3973622a6a6b44be`, and [compressed-forms review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-compressed-independent-review.md), hash `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b`.

## Principal-image avoidance

The elementary multiplication bound (1) is correct without requiring a leading monomial. For a fixed nonzero coefficient indexed by \(S\), the selected row \(S\cup I\) and selected column \(I'\subseteq V\setminus S\) can meet only when \(I'=I\). The resulting diagonal minor has \(\binom{N-s}{t}\) nonzero diagonal entries.

The factor cone \(F_a\) is closed. The source's projective bundle parametrizes actual divisible exterior forms, since wedging with \(\Lambda^a A\) makes the choice of lift from \(V/A\) irrelevant. Its projective map is proper. Its total dimension gives the stated upper bound \(D_a\), even when a form admits more than one possible factor space. For nonzero \(\theta\), the equivalence
\[
\theta\in F_a\quad\Longleftrightarrow\quad
\dim\operatorname{Ann}^1(\theta)\ge a
\]
follows from the literal exterior monomial expansion in a basis containing an annihilating \(a\)-space. Zero is included in the cone.

The density input is applied with form degree \(q-1\), multiplication degree \(q\), and complementary kernel degree \(q+1\). Thus its coefficient is exactly
\[
\vartheta=\frac{3q+1}{4q+2}<1.
\]
The rank-stratum bound concerns the actual multiplication rank \(r_\eta\). It does not assume independent matrix entries or a generic rank for \(\eta\). Combining that projective parameter dimension with the inverse-image dimension for the linear map \(C\mapsto C\eta\) gives
\[
\dim\{(C,[\eta]):r_\eta=r,\ C\eta\in F_a\}
\le M-(1-\vartheta)r+D_a.
\]
The loss of one dimension from projectivizing \(\eta\) and the gain of one dimension from the affine cone \(F_a\) cancel exactly as written. Replacing \(r\) by its lower bound is valid because \(1-\vartheta>0\). The identity
\[
(1-\vartheta)\binom{2q+1}{q}=\frac12\binom{2q}{q}
\]
checks.

The full incidence is closed in \(W\times\mathbf P(E_{q-1})\), including the condition \(C\eta=0\). Proper projection and the finite rank stratification therefore produce one nonempty open that works for every nonzero \(\eta\) simultaneously. This is stronger than choosing a separate generic \(C\) for each \(\eta\), and the proof establishes precisely the stronger quantifier. Its exclusion of zero also proves lower injectivity.

The uniform parameter arithmetic checks: for \(a=q+1\), the codimension bound is
\[
\operatorname{Cat}_q-(q+1)(2q-1)+1.
\]
At \(q=7\) it is \(326\). The displayed growth comparison proves positivity for every integer \(q\ge7\), without a finite scan. At \(q=5,a=7\), it is \(43\). Hence the bounds \(d=2q\) and \(d=9\), respectively, follow. For a merely lower-injective \(C\), the weaker \(d=q+1\) follows by applying (1) to the nonzero \((2q-1)\)-form \(C\eta\).

## Extension in the ambient dimension

The same rank-stratum incidence applies for each fixed \(N\ge3q\). Its complementary degree is \(N-2q+1\), whose binomial dimension equals \(\binom N{2q-1}\), giving exactly \(\vartheta_N\). Both binomial ratios in \(\vartheta_N\) strictly decrease with \(N\), so \(1-\vartheta_N\) remains positive and increases.

The ratio for the minimum-rank factor is
\[
\frac{\binom{N-q+2}{q}}{\binom{N-q+1}{q}}
=\frac{N-q+2}{N-2q+2}=R_N.
\]
Consequently \(S_{N+1}/S_N>R_N\). Both positive summands of \(T_N\) grow more slowly than \(R_N\): the source's binomial ratios are exact, and the two linear-term comparisons reduce respectively to
\[
(q-1)(N-q)-2>0,\qquad 4N-27>0.
\]
These inequalities hold throughout their stated parameter ranges. The initial differences are positive even before adding the incidence's final \(+1\): they are \(325\) at \(q=7,N=21\), persist for all \(q\ge7\) by the same Catalan argument, and equal \(42\) at \(q=5,N=15\). Induction proves \(S_N>T_N\) for all the claimed \(N\).

Thus (7b) is proved on a separate nonempty open for each fixed \((N,q)\). No countable intersection or common form across different dimensions is used. Only this principal-image statement is extended; the later symplectic and wall arguments correctly retain \(N=3q\).

## Rank drop and square condition

For \(\alpha\in K\), the accepted square-zero identity \(K^2=0\) gives \(K\subseteq L\), so \(E=L/K=\ker T_\alpha\) is exact. Since \(C:U\to CW\) is an isomorphism, its restriction identifies \([V\eta]\) with \(C(V\eta)=-V(C\eta)\). The sign follows from odd \(q\); it has no effect on the dimension.

For every nonzero \(\eta\in R\), the equation \(\alpha\eta=0\) gives \(V\eta\subseteq L\). Therefore \(j\ge d\), and evenness of the actual alternating rank drop gives \(j\ge2\lceil d/2\rceil\). This part is pointwise for every lower-irregular \(\alpha\in K\) and uses no hypothesis (H).

Since \(\eta\) has even degree, \((v\eta)(w\eta)=vw\eta^2\). If \(\eta^2\ne0\), the same elementary rank bound gives
\[
\dim L^2\ge\dim(\Lambda^2V\,\eta^2)\ge\binom{q+2}{2}.
\]
Under (H), this forces \(j+1\ge\binom{q+2}{2}\). The strict threshold in (9) is therefore correct. If every square vanishes, polarization in characteristic zero gives every mixed product zero, so the conclusion really is \(R^2=0\).

## Pfaffian multiplicity and nilpotence

The generalized zero eigenspace \(U_0\) is the sum of all joint-primary blocks whose character vanishes at \(\alpha\). Each block is symplectic, so \(U_0\) is symplectic and contains \(E\); hence \(2m_0\ge j\). This does not require simultaneous diagonalization.

Fix \(0\ne\eta\in R\). If \(C\eta^2=0\), then \([V\eta]\) is isotropic in \(U_0\), because its pairings are \(\operatorname{top}(Cvw\eta^2)\). Its dimension is at least \(d\), forcing \(m_0\ge d\). If \(C\eta^2\ne0\), then the square estimate and (H) instead give
\[
2m_0\ge j\ge\binom{q+2}{2}-1=\frac{q(q+3)}2\ge2d.
\]
The last inequality holds in all three stated cases: \(d=q+1\) for \(q\ge3\), \(d=9\) at \(q=5\), and \(d=2q\) for odd \(q\ge7\). Thus the two alternatives exhaust every possibility and prove \(m_0\ge d\).

If zero is a semisimple eigenvalue of \(T_\alpha\), then \(E=U_0\), so \(j=2m_0\ge2d\). The stated equivalent condition \(\ker T_\alpha\cap\operatorname{im}T_\alpha=0\) is correct: it excludes precisely the zero-eigenvalue Jordan blocks of size greater than one, while imposing no diagonalizability on the other blocks. The nilpotent conclusion for \(j<2d\), and every entry of the final table, follow.

Away from intersections of character hyperplanes, \(m_0\) is exactly the single wall's Pfaffian exponent. At an intersection it is the sum of all zero-character exponents. The source retains this distinction; it does not assign the bound to each individual exponent at an intersection.

## General-wall quantifier

The imported small-product bound is available on a common dense open of each bad-incidence component's image closure, with its generic jump fixed there. At such an \(\alpha\), its conclusion applies to every \(C\in\Omega\cap\operatorname{Ann}^q(\alpha)\), including choices not tied to a selected incidence component.

Each component \(Z\) of \(\mathcal I_{\rm bad}\) dominates \(\Omega\): its dimension is \(M+k-1\), whereas every base fiber has dimension \(k-1\). Pulling back the accepted image open gives a dense open of \(Z\), whose exceptional closed subset has dimension at most \(M+k-2\). Over a smaller dense open of \(\Omega\), its fibers have dimension at most \(k-2\). No wall of dimension \(k-1\) can be contained in those exceptional fibers. Finitely many components permit one common base open and then intersection with the principal-image open. If \(k=1\), the exceptional fibers are empty over a suitable base open, so that edge case also causes no problem.

This proves (H) at a general point of every wall for one generic \(C\). It does not prove (H) for an arbitrary \(C\in\Omega\), at every special point of a wall, or on a special lower-irregular sublocus of a wall. The pointwise multiplicity conclusion remains explicitly conditional on (H), exactly as required.

## Ancillary example and remaining scope

The final nonsemisimplicity warning is consistent with the cited actual exterior example. Its [source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md), hash `dbbac536db990e9ce13c314a9512caa6dbf7eb19c71b222fd2486450a3b00bba`, and [accepted review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-nilpotent-and-generic-nonclosure-independent-review.md), hash `01d8a0dbaa1d06e4cf0089e44b064849dece395a069ca6e35210b8ac01f66323`, were read. The lower-injectivity datum is recorded in the cited [leaf-regularity test](kernel-leaf-regularity-test.md), hash `d8dea3e6aa8a0d1a71488682efbf9b80b4e324cfa5ddf29b514c24f07cc5708b`. These prior exact data were not recomputed; none is an input to the new uniform proof. The source correctly distinguishes this special example from an assertion of generic nonsemisimplicity.

The accepted result is a uniform principal-image restriction and, at the critical dimension, a conditional restriction on lower-irregular rank drops and Pfaffian multiplicities. It leaves large or nilpotent lower-irregular walls possible. It proves neither whole-leaf lower regularity nor an upper bound on \(k\), and it supplies no new RC range or resolution of the first boundary \(N=3q+1\). These limitations agree with the frozen RC quantifiers.
