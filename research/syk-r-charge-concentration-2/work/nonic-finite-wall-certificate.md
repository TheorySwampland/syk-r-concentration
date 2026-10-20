# Nonic finite wall certificate

Status: the batch stopped after twelve complete canonical physical wall certificates and one further cross-block certificate. A [universal degree obstruction](nonic-finite-wall-obstruction.md) now excludes this coefficient family, forcing \(h_C^{11}\ge515256\), even after removing spectator symmetry. No new RC coverage follows. The successful physical block certificates and exact reduction remain valid.

## Parameter

Let \(V\) have \(31\) exterior coordinates, with the \(G=(\mathbb F_2)^{11}\) charges specified in the [finite character census](nonic-finite-character-census.md). The independent coordinate regions are two full Fano seven-dimensional blocks, two projected seven-dimensional blocks, and a three-dimensional spectator block with charges \((1,1,0)\).

Use the full \(11485\)-dimensional invariant physical coefficient space

$$
\mathcal C=(\Lambda^9V)^G.
$$

This space is not restricted to the earlier coupled cubic ideal. The [stored coefficient](nonic-finite-star-coefficient.json) uses prime \(251\), seed \(202610213111485251\), and all invariant degree-nine supports; \(11442\) coefficients are nonzero modulo \(251\). Every canonical calculation in this batch uses this same coefficient tuple.

The wall form is

$$
Q_C(\alpha,\beta)=\operatorname{top}(\alpha C\beta),
\qquad \alpha,\beta\in\Lambda^{11}V.
$$

It is alternating. Every character of \(G\) is self-inverse, and the top exterior form has character zero, so \(Q_C\) is block diagonal by character.

The incoming map \(C:\Lambda^2V\to\Lambda^{11}V\) is injective on a nonempty open in \(\mathcal C\), with rank \(465\), by the explicit invariant coefficient in the finite character proof. If \(n_\chi=\dim E^{11}_\chi\) and \(i_\chi=\dim E^2_\chi\), the smallest possible raw nullity in a character block on this open is

$$
i_\chi+\bigl(n_\chi-i_\chi\bmod2\bigr).
$$

The weighted sum of these elementary lower bounds is \(479\): \(465\) incoming dimensions and \(14\) parity dimensions. The desired parity-effective raw upper bound was \(919\), leaving \(440\) dimensions above this preliminary lower bound. The later local degree obstruction is much stronger; the elementary lower bound was not an attainable-rank prediction.

## Rank ledger

The case label \((a,b,e)\) records the number of nonzero characters among the two full regions, the number among the two projected regions, and the spectator character. The orbit size includes all independent local character automorphisms and permutations of equal region types.

| Case | Character | Orbit size | Wall dimension | Incoming dimension | Certified wall rank | Raw nullity upper bound |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 000 | 0 | 1 | 39162 | 10 | 39152 | 10 |
| 001 | 1024 | 1 | 37086 | 6 | 37080 | 6 |
| 010 | 64 | 6 | 39206 | 10 | 38754 | 452 |
| 011 | 1088 | 6 | 34720 | 4 | 34716 | 4 |
| 020 | 320 | 9 | 40440 | 4 | \(\ge29504\), cross block only | \(\le10936\) |
| 021 | 1344 | 9 | 35112 | 0 | 35112 | 0 |
| 100 | 1 | 14 | 40365 | 6 | Not computed | Not computed |
| 101 | 1025 | 14 | 35604 | 2 | 34890 | 714 |
| 110 | 65 | 84 | 41524 | 2 | Not computed | Not computed |
| 111 | 1089 | 84 | 36488 | 0 | 36176 | 312 |
| 120 | 321 | 126 | 42608 | 0 | Not computed | Not computed |
| 121 | 1345 | 126 | 37864 | 0 | 36736 | 1128 |
| 200 | 9 | 49 | 42555 | 1 | Not computed | Not computed |
| 201 | 1033 | 49 | 37806 | 0 | 37806 | 0 |
| 210 | 73 | 294 | 43586 | 0 | Not computed | Not computed |
| 211 | 1097 | 294 | 39124 | 0 | 39124 | 0 |
| 220 | 329 | 441 | 44564 | 0 | 44564 | 0 |
| 221 | 1353 | 441 | 40384 | 0 | 40384 | 0 |

The [partial aggregate](nonic-finite-batch.json) retains the twelve completed cases, covering \(1472\) characters and \(59987142\) source dimensions. Their weighted rank lower bound is \(59806058\), hence raw-nullity upper bound \(181084\), with \(128\) incoming dimensions and cohomology upper bound \(180956\). These are upper bounds on the covered characters only. The separate partial case \(020\) has a full-row-rank cross block of rank \(14752\), giving the displayed physical rank lower bound \(29504\); its solve and Schur calculation were not performed.

The observed square-block nullities \(156\) and \(564\) for cases \(111\) and \(121\) are explained exactly by the [universal degree cut](nonic-finite-wall-obstruction.md). The much larger generic lower bound from that proof excludes the family, so completing the remaining blocks cannot reach the desired target.

## Physical reduction

The [star reduction](nonic-finite-star-reduction.md) gives the exact linear algebra used for every rank claim. All matrix entries are induced by the same physical exterior coefficient \(C\), with literal exterior monomial bases and signs.

For spectator character zero, choose a coordinate star \(W\) of source monomials containing a fixed coordinate, with complementary monomial span \(U\). The wall matrix is

$$
A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}.
$$

Once \(B\) has full row rank \(r\), choose a pivot block \(B_P\), write \(X=B_P^{-1}B_Q\), and form

$$
Y=\tfrac12D_{PP}X-D_{PQ},
\qquad
S=D_{QQ}+X^{\mathsf T}Y-Y^{\mathsf T}X.
$$

Then \(\operatorname{rank}A=2r+\operatorname{rank}S\). The saved factorization is reused for the solve; the same \(B\) rank is not repeated.

For spectator character one, the two charged spectator coordinates split the source into two equal isotropic subspaces. Hence

$$
A=\begin{pmatrix}0&B\\-B^{\mathsf T}&0\end{pmatrix},
\qquad \operatorname{rank}A=2\operatorname{rank}B.
$$

All nine such cases therefore require only a square-\(B\) rank. Incoming dimensions \(6,4,2\) force respective \(B\)-nullities at least \(3,2,1\); the last of these is far from sufficient to describe the actual defect in case \(101\).

The [partition census](nonic-finite-star-census.md) records all coordinate choices and the preferred route for every case. Actual incoming dimensions are retained throughout; the expected incoming defects are not counted as genuine cohomology.

## Completed certificate

For case \(220\), the rectangular block has size \(15808\times28756\), full row rank \(15808\), and selected maximal-minor determinant \(202\). The residual has dimension \(12948\), full rank, and determinant \(75\). Thus the complete physical wall block has

$$
\det A=202^2\cdot75=108\pmod{251}\ne0.
$$

See the [rectangular rank](nonic-finite-star-rank.json), [saved-factor solve](nonic-finite-star-solve.json), and [Schur rank](nonic-finite-star-schur-rank.json). The rectangular rank took \(14.872\) seconds; the solve took \(5.782\) seconds; the Schur construction and rank took \(19.992\) seconds. The maximum recorded peak process memory was \(2.724\) GiB.

For case \(221\), the square block has size \(20192\), full rank, and determinant \(224\). The complete \(40384\)-dimensional wall determinant is

$$
\det A=224^2=227\pmod{251}\ne0.
$$

See the [rank record](nonic-finite-case-221-rank.json) and [case report](nonic-finite-case-221-result.md). Its rank calculation took \(16.411\) seconds.

Persistent records retain the coefficient tuple, physical bases, matrix digests, selected nonzero minors, executable provenance, and reduction identities. Bulk sparse streams, native float arrays, and reusable factors reside in the research unit's temporary directory.

The native arrays store exact balanced residues modulo \(251\). The [rank-engine account](nonic-rank-engine-plan.md) explains the field-aware FFLAS arithmetic and the sparse accumulation bound: reduction after at most \(1073\) products keeps every integer accumulator below the exact-integer limit \(2^{24}\) of the float representation. Thus these are finite-field rank computations, not numerical rank estimates.

## Characteristic-zero implication

Every exterior matrix entry is an integer linear expression in the stored physical coefficient tuple. A nonzero minor modulo \(251\) is therefore a nonzero integer minor at the corresponding characteristic-zero coefficient. The factor solves and Schur expressions use only pivot minors already certified nonzero modulo \(251\), so their denominators are invertible at that prime. The resulting rank certificates consequently imply nonempty Zariski-open rank conditions in \(\mathcal C\).

The character automorphisms are realized by coordinate permutations: \(\mathrm{GL}_3(\mathbb F_2)\) permutes the seven nonzero labels in a full Fano region, and \(\mathrm{GL}_2(\mathbb F_2)\) permutes the three nonzero two-coordinate charge fibers in a projected region. Equal region types may also be exchanged. These operations preserve the full invariant coefficient space and act transitively on each tabulated character orbit.

Transporting a certified nonempty open by these operations supplies a nonempty open for every character in that orbit. Their finite intersection is taken inside the common irreducible space \(\mathcal C\), together with the incoming-injection open. At a point in that intersection, the weight blocks do not mix, so the certified raw nullity bounds add with the tabulated orbit multiplicities. This justifies the stated partial aggregation.

This is a generic existence argument. A single coefficient tuple certified on the twelve completed representatives is not automatically claimed to have those ranks on every untested character.

No full-wall upper bound is asserted from this incomplete ledger. The separate universal obstruction proves that the chosen coefficient family cannot supply the desired witness.
