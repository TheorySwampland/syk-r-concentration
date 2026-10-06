# Thirteen-variable septic Schur repair review

Date: 2026-10-06. Reviewer: Lacia, `/root/pfaffian_review`. Verdict: **PASS for the complete frozen positive source, the newly reconstructed fifty-five block premises, all four exact Schur scalars, and the full old-seed assembly. No correction is required.**

The original thirteen-variable candidate has exactly a two-dimensional radical in its length-three pairing. The declared cubic perturbation produces a nonzero second-order Schur form on that radical. Its full length-three determinant is therefore a nonzero polynomial in the perturbation parameter, while the first two maps remain invertible and unchanged. This establishes a nonempty full auxiliary coefficient open and generic GCW/RC at `(q,N)=(7,30),(7,32),(7,36)`. Dimension 36, with support `[15,21]`, is the new application; dimensions 30 and 32 overlap accepted results.

No new value of the perturbation parameter was tried. The accepted ninety-two-dimensional rank was not replayed, and no dense 1586-dimensional or physical septic matrix was constructed.

## Frozen source and computational binding

The complete positive main was read after its freeze. The new Schur computation was independently implemented and completed before the author's new Schur script or output was read. The following hashes were independently verified:

| Source or author artifact in `msg/` | SHA-256 |
| --- | --- |
| `septic-thirteen-schur-repair.md` | `c2f8d7c57d4f41ff178c4b51d1e68d9f5faf9206b41bb58345729d382dd80e84` |
| `septic-thirteen-opposite-weight-schur-diagnostic.py` | `7d7151b1128ca344e64b1ef280dfec90dcd76faad01eb59d512f04899248bf10` |
| `septic-thirteen-opposite-weight-schur-diagnostic.json` | `cd474c4af615eb36f9727f7e77b84dcca93857baac3cb376e768514bf8b60250` |
| `septic-auxiliary13-torus.json` | `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6` |

The new author script was subsequently read in full for a static audit. It was never imported or executed by this reviewer. The complete original auxiliary generator had previously been read during the finished fifteen-variable review, after that review's independent reconstruction. This prior exposure is disclosed; it is not presented as an unseen generator. The present implementation adapts the reviewer's coefficient-first algorithm, rather than using the author's row-pair routine, and its new Schur implementation was written before reading the new author implementation.

The retained independent artifact is:

| Review artifact in `msg/` | SHA-256 |
| --- | --- |
| `septic-thirteen-schur-repair-review.py` | `d3b19ec3cc6bfad1968a8e9a7bfbf557b2850265eb38be04c363380a16ad8059` |
| `septic-thirteen-schur-repair-review.json` | `46082cb71689ac24a04e03f8471cbd6d150bff73cb0e398c6404950198d4b191` |
| `septic-thirteen-schur-repair-array-comparison.py` | `623fbbfaa27fbf33976d5ee9a9462b59b8fa000c094cb2bf6340b0e102478dee` |
| `septic-thirteen-schur-repair-array-comparison.json` | `74ab607ac3e338637697296609b8639470c5519a859acfe6a2ec38371ab0e64a` |

The independent output retains all 185 reconstructed integer coefficients, the ordered bases and complete integer arrays of the 55 new blocks, their modular hashes and determinants, the reused integer weight-15 matrix, the accepted kernel columns and basis, every new pairing row, all four right-hand sides and exact solutions, and the four rational Schur scalars. The comparison output verifies all those new quantities against the frozen author artifacts. Its generator-exposure fields distinguish the old shared generator from the initially unread new Schur script.

## Independence and accepted premise

The reviewer did not derive the positive repair, choose its four directions, run its original diagnostic, write its plan or main, or contribute to its development checks. Earlier independent reviews concern the conditional auxiliary criterion, the successful fifteen-variable construction, and the accepted strong-seventeen premise. They do not supply the new Schur coefficient or the previously unreviewed fifty-five blocks.

The complete exact diagnostic, torus-obstruction source, and their complete accepted review were read in full. The accepted premise is bound as follows:

| Accepted zero-block source or artifact in `msg/` | SHA-256 |
| --- | --- |
| `septic-thirteen-zero-block-diagnostic.md` | `9222180a1be6e66cc7d8eaf0b9e539d15cef6fc87dc4ebdebe45eaef6b1f54a9` |
| `septic-thirteen-torus-obstruction-progress.md` | `282e3f3500b2ac468e243c18124afb29c7336c7ff0f180fda69bd8574aadcd0e` |
| `septic-thirteen-torus-obstruction-review.md` | `39ea34048e9187d15463d1a5f1dc9e644e23f96c783bb3d61bb275d9c2a4875e` |
| `septic-thirteen-zero-block-diagnostic.json` | `af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e` |
| `septic-thirteen-zero-block-independent.json` | `b4404327c30511c9ed5b001114efbe7fb6c5f77d7969f6e9c4b1bbf05fda30f1` |

That accepted review independently reconstructed the 92-dimensional zero block, proved rank at least ninety from a fixed principal minor equal to 61646 modulo 65521, and checked two independent integer kernel columns. It therefore establishes exact rational rank ninety and nullity two. The present review imports that result. Its matrix and rank are not reconstructed or recalculated here. The basis is independently enumerated only to place the imported kernel columns in the new pairing calculations.

The unchanged exact criterion and its complete review are bound to `septic-thirteen-fifteen-auxiliary-extension.md`, SHA-256 `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358`, and `septic-fifteen-auxiliary-review.md`, SHA-256 `5cb3dd514cc0eb60793968763b072c0fb9cdd4c33d4731b7750d05be7b5e3f04`. The original shared generator remains at `933309b3a9cb0dc8c69f365896868b143df76dc323b1e65d6a692bb7db9f2017`. The prior review deliberately treated the failed thirteen-variable trial as recorded metadata only; it did not certify its other fifty-five blocks. Those are newly verified below.

The one-operator and old-depth premises are imported through their completed reviews, with unchanged verified hashes:

| Accepted source or complete review | SHA-256 |
| --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` |
| `msg/odd-q-eight-auxiliary-extension-review.md` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` |
| `msg/septic-strong17-review.md` | `856b17d8a3c8a4bd831684a603ede0bea5a0a56501206621809abc938e11e33e` |

Their complete relevant statements were already read in the preceding audits and are unchanged. The nineteen- and twenty-three-dimensional pairs have full depth two for one actual quadratic. The strong-seventeen review supplies the same premise at bottom six. The fixed baseline and GCW-to-RC implication remain at SHA-256 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`.

No frozen source, previous review, aggregate, or old certificate was changed. No commit was made. The Markdown style skill was used for this new report.

## New verification of all remaining original blocks

The independent program reconstructs every allowed coefficient from the original declared thirteen-variable SHA-256 recipe. The weights are `j-6`; degree-seven, degree-five, and degree-three supports have index sums `6*degree` and counts 94, 73, and 18. The first-eight-byte big-endian rule and signed nonzero mapping produce the same 185 integer coefficients in every occurrence.

At length `r`, source degree is `r+2`. Labels are ordered first by `t` power and then by lexicographic exterior support. The program independently enumerates opposite-weight bases and constructs exactly:

* All 16 length-one blocks, at weights zero through fifteen.
* All 19 length-two blocks, at weights zero through eighteen.
* All 20 positive-weight length-three blocks, at weights one through twenty.

It explicitly omits the length-three zero-weight matrix. The 55 new blocks contain exactly 65072 entries and have maximum size ninety. Their integer arrays have 12629 nonzero entries.

Construction iterates a coefficient support and the permitted pair of `t` exponents. It splits the exterior complement into the required row and column degrees, then inserts the actual shared coefficient with the literal inversion sign of `(I,K,J)`. No matrix supplied by the author is an input, and no independent entry variables replace repeated exterior coefficients. Every occupied position is assigned once, with a duplicate-assignment check. The two retained zero-weight blocks satisfy the expected alternating or symmetric identity directly over the integers.

Trial division verifies that 65521 is prime. Independent exact Python modular elimination gives nonzero determinants for every one of these 55 blocks. The zero-weight determinants at lengths one and two are 41285 and 28233. The length-three weight-15 block has dimension eight and determinant 46224 modulo the same prime.

Subsequent comparison checks every coefficient, each ordered row and column label, all 65072 entries, all packed-array hashes, and all 55 determinants against the original frozen JSON. All comparisons pass. The modular nonzero determinants prove the corresponding integer blocks nonsingular over the rationals.

The opposite-weight decomposition is complete: at the original torus point, length one and length two are now fully proved invertible. In length three, all nonzero-weight summands are nonsingular, while the accepted zero block has rank ninety and a two-dimensional kernel. Hence the full 1586-dimensional pairing has rational rank 1584 and radical exactly the imported two-dimensional space. This is a deduction from complete block premises, not a new full-matrix rank calculation.

## Exact kernel and new perturbation row

The ordered kernel basis is precisely `(alpha,beta)` from the accepted diagnostic JSON. Independent basis enumeration matches all 92 ordered labels. The first vector is `alpha=e4 e5 e6 e7 e8`, at basis index 72, and the second is the accepted primitive integer column with zero alpha coordinate and 91 nonzero coordinates. No rescaling or replacement of that second column is made.

The accepted complement argument proves `alpha v=0` for every weight-zero source vector `v`: the complementary weights `-6,-5,-4,-3,3,4,5,6` have no zero-sum odd subset of the relevant sizes. Alternation then kills the first-order restriction to the two-dimensional kernel for any actual coefficient variation. In the particular pencil here, weight conservation also directly makes that restriction zero, since both kernel vectors have weight zero and the two new coefficients have nonzero weights.

The four specified directions are actual exterior monomials with coefficient one:

| Direction | `t` power | Exterior support | Weight |
| --- | --- | --- | --- |
| Positive cubic | 2 | `(10,11,12)` | 15 |
| Negative cubic | 2 | `(0,1,2)` | -15 |
| Positive quintic | 1 | `(3,9,10,11,12)` | 15 |
| Negative quintic | 1 | `(0,1,2,3,9)` | -15 |

The independent pairing calculation sums over the accepted kernel column and the independently enumerated target basis. A contribution survives only if the three `t` powers sum to two and the three exterior supports are disjoint and cover all thirteen coordinates. The literal order is again `(kernel support, coefficient support, target support)`.

This reconstructs all eight integer pairing rows, two for each direction. The positive rows pair the kernel with `E_-15`; the negative rows pair it with `E_15`. These targets each consist of seven exterior degree-five monomials and one `t` times degree-three monomial. For the cubic directions, the latter entry vanishes by `t` degree, as the literal calculation records. As a direct sign check, the alpha row of the positive cubic is `(-1,0,...,0)`, while that of the negative cubic is `(1,0,...,0)` in the stated basis orders.

The integer matrix `A` on `E_15 times E_-15` is reused from the single reconstruction among the 55 blocks. It is not rebuilt or independently probed again for the Schur calculation. All 64 entries and both ordered bases match the new Schur artifact exactly.

## Four exact solves and scalar

The independent rational solver uses forward elimination followed by back substitution on the one eight-dimensional integer matrix, with four right-hand sides handled together. These are the alpha and beta rows of the negative cubic followed by the alpha and beta rows of the negative quintic, transposed. This implementation differs from the later-inspected author's normalized Gauss-Jordan solver.

Every solution is checked by exact multiplication with the original integer `A`, using Python `Fraction` arithmetic. All residuals vanish. Subsequent comparison verifies every right-hand side, all 32 rational solution entries, and both contractions making up each of the four Schur scalars. All quantities agree exactly with the frozen author output.

In particular the cubic/cubic scalar is independently recovered as

$$
s=\frac{308164418237076898522769552764689603098290757164703725777654324524255970118523748323326952771016011}{268550846059727}\ne0.
$$

All three other declared scalars are also nonzero; their exact values and contractions are retained in the bound independent output. Only the displayed cubic/cubic scalar is used for the final pencil. The large numerator reflects the chosen primitive integer beta normalization and has no special structural role.

The independent combined run reports approximately 0.096 seconds and retains a 238399-byte output. These are observations of this run. It evaluates the newly required old-block determinants and the four specified rational scalars only. No other perturbation direction, scalar trial, full perturbed matrix, or chosen epsilon value is tested.

## Actual Schur identity and noncancellation

Order the old weight pair as `E_15 plus E_-15`. Its alternating matrix and inverse are exactly

$$
J=\begin{pmatrix}0&A\\-A^{\mathsf T}&0\end{pmatrix},
\qquad
J^{-1}=\begin{pmatrix}0&-A^{-\mathsf T}\\A^{-1}&0\end{pmatrix}.
$$

For coefficients `a` and `b` on the positive and negative directions, the kernel-first row to this sum is `(b P_-,a P_+)`. A kernel-first skew block matrix has Schur complement `R J^{-1} R^T`, because its other off-diagonal block is `-R^T`. Multiplication therefore gives the quadratic coefficient

$$
ab\left(P_+A^{-1}P_-^{\mathsf T}
       -P_-A^{-\mathsf T}P_+^{\mathsf T}\right).
$$

Its upper-right entry is exactly the independently calculated difference of two contractions. This checks both the transpose placement and the sign. It is an alternating two-by-two form, not a single nonzero row whose effect on rank is being guessed.

At second order, a kernel row from a coefficient of weight 15 can reach only weight -15, and the coefficient of weight -15 can reach only weight 15. The old inverse pairs opposite weights. Thus the pure `a^2` and `b^2` terms vanish, and every mixed second-order path is included by the displayed eight-dimensional block. Other complementary weight blocks cannot contribute at this order. The variation of the complementary inverse first contributes at order three. These facts justify using exactly this block and rule out an omitted cancellation with another second-order term.

The full old radical is now certified to be exactly two-dimensional. Choose a rational complementary space on which its old alternating pairing is nonsingular; one may combine a complement in the accepted zero block with all nonzero-weight spaces. Such a complement exists by the certified rank and kernel. Its pairing along the actual pencil has an invertible constant term and hence a formal inverse near zero.

Set `a=b=epsilon` using the two cubic directions. The Schur form is

$$
\varepsilon^2\begin{pmatrix}0&s\\-s&0\end{pmatrix}
+O(\varepsilon^3).
$$

Its determinant has nonzero leading coefficient `s^2` at order four. Multiplication by the complementary determinant, whose constant term is nonzero, gives a nonzero order-four term in the determinant of the full length-three pairing. A fixed rational change of basis contributes only a nonzero constant factor and cannot alter this conclusion.

The full pairing entries are linear polynomial functions of epsilon for the declared actual coefficient pencil. Thus this formal calculation proves that its ordinary rational determinant polynomial is nonzero. It is not a claim that the old zero-weight block alone has become invertible: that block remains unchanged, and the repair occurs through the newly coupled nonzero-weight spaces.

## One actual pencil for all three maps

The proved pencil changes only

    Psi(epsilon)=Psi0+epsilon(e0 e1 e2+e10 e11 e12),

with sigma and rho fixed. The `t^2 Psi` term vanishes in both `R_1` and `R_2`, so the complete first two maps remain exactly the already certified invertible maps. The third determinant is a nonzero rational polynomial. Consequently every rational parameter outside its finite root set gives simultaneous invertibility for the same actual triple. Existence does not require a new full-rank trial or naming a tested parameter.

Each of the three determinants is a polynomial on the full actual triple space. The pencil therefore proves that their common nonvanishing locus is nonempty there. It leaves the obstructed weight-zero family by adding coefficients of opposite nonzero weights; the accepted torus obstruction and the original candidate's exact singularity remain valid. No old negative record is reinterpreted as a positive witness.

## Complete physical assembly

On any accepted strong depth-two septic seed of dimension `2m+5`, support `[m,m+5]`, and one actual quadratic, the complete possible string list is the six types stated in the source. Their smallest bottoms at lengths one, two, and three are `m+2,m+1,m`. Through physical degree `m+5`, their maximal offsets are therefore three, four, and five, exactly the now invertible auxiliary maps.

Right-wedging a nonzero lower-offset kernel with a suitable auxiliary monomial would produce a nonzero maximal-offset kernel. A fixed surviving coefficient and unchanged `t` exponent prevent cancellation, and the resulting exterior degree is at most five, below thirteen. Thus all smaller required offsets are injective. Multiplicities or absent possible string types cannot impair this sufficient argument.

Every incoming physical model degree is at most `m+5-7=m-2<m`, below the old cohomology. The exact one-operator model therefore has zero cohomology through degree `m+5`, with no ignored boundary. Actual exterior duality on `N=2m+18` removes every degree at least `m+13`. The remaining support is `[m+6,m+12]`, exactly the integer degrees in the closed septic GCW interval.

The accepted seed applications are:

| Old dimension | Bottom | New dimension | Integer support |
| --- | --- | --- | --- |
| 17 | 6 | 30 | `[12,18]` |
| 19 | 7 | 32 | `[13,19]` |
| 23 | 9 | 36 | `[15,21]` |

One auxiliary rational parameter outside the finite exceptional set works with each of these old pairs; the auxiliary determinant does not depend on the old seed formula or its multiplicities. In particular dimension 36 uses the accepted twenty-three-dimensional depth pair and does not require the newer strong-seventeen certificate.

For each physical dimension, the actual witness lies in all finitely many required cohomology-vanishing opens on the full septic coefficient space. This proves full generic GCW. Each dimension is even, so all residue indices are nonzero; the fixed GCW-to-RC implication gives the required central multiplicity in every residue. The argument supplies no strong odd-dimensional output, unrestricted iteration, or universal septic theorem.

**Final disposition: PASS for the entire positive source.** The new 55-block verification closes the previously conditional full-kernel premise, the exact cubic-only Schur coefficient proves the actual shared-coefficient repair, and the complete assembly establishes the new dimension-36 GCW/RC conclusion together with the stated overlaps. No additional rank trial, accepted zero-block replay, or source correction is required.
