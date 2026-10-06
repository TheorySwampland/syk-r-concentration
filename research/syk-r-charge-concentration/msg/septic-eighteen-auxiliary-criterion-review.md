# Septic eighteen-auxiliary criterion review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS for the entire frozen conditional criterion, without correction.**

The product hypothesis (P) implies the required length-three boundary exactness, and the shadow lemma correctly propagates it to every lower offset. Together with the separate length-two existence hypothesis (Q), the accepted strong-23 depth pair gives an actual septic coefficient on dimension 41 with cohomology supported in `[17,24]`. The full coefficient-space genericity and fixed GCW-to-RC deduction are valid.

Both (P) and (Q) are hypotheses in this review. No eighteen-variable product certificate is certified or imported here, and no existence proof for (Q) is supplied. This passing review therefore does not establish an unconditional new septic dimension.

## Source binding and review boundary

The complete new source was read after freezing, and its SHA-256 was independently verified:

    msg/septic-eighteen-auxiliary-criterion.md
    a524099ccca39b6655d0287886514fbb237ee1d4993785cbda48adfb787bcad6

The reviewer did not participate in deriving, drafting, or developmentally checking the new criterion, its boundary-shadow lemma, or its length-three proof. Earlier work consisted of independent reviews of accepted foundations and earlier dimensional extensions. Those established premises are reused here at their previously reviewed scope.

The previous complete dimension-39 review was read again to check the unchanged model and old-pair premises. The generic-injection source and its review were checked for the exact new parameters, and the accepted cubic theorem and fixed GCW-to-RC statements were checked at their new uses. The following source and review bindings were independently verified:

| Source or completed review | SHA-256 |
| --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` |
| `msg/odd-q-eight-auxiliary-extension-review.md` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` |
| `msg/septic-sixteen-auxiliary-extension.md` | `ca1bbe51ca81d774ea70cb90ef31e9e3e02f7be71071c1fc3938ae079018946d` |
| `msg/septic-sixteen-auxiliary-extension-review.md` | `210066019cbf1291e773481982a39825b4da444e4bfbf1e7079f9f7d58e00351` |
| `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md` | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| `input/upstream/work/exterior-product-density-compressed-independent-review.md` | `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

No matrix was constructed, no numerical rank was computed, and no certificate was replayed. A standard-library calculation through `uv` checked only these hashes, binomial dimensions, and the six possible old string types. No source, accepted artifact, aggregate, or TeX file was changed, and no commit was made. This report uses the Markdown style skill.

## Boundary shadow lemma

For a nonzero degree-`a` exterior form, each vector in its linear wedge annihilator must divide every surviving monomial after that vector is included in a basis. If `b` independent vectors annihilate the form, all `b` are simultaneous factors, so `b<=a`. This proves the stated bound, including degree zero, without a decomposability assumption on the form. Rank-nullity gives `dim(alpha X)>=dim X-a`.

Let a nonzero cycle `u` have total offset `D-1` in the truncated polynomial exterior algebra of the lemma. Associativity puts its entire right-wedge shadow `uX` in the offset-`D` kernel, which by hypothesis is the line spanned by `theta`. A nonzero component `t^j u_j` has exterior degree `D-1-2j`; projection to this component shows

    dim(uX) >= dim(u_j X) >= dim X-(D-1-2j) >= 2.

This contradicts containment in a line. Different `t` components cannot cancel, and projection can only decrease the dimension of the shadow. No assertion about a particular vector multiplier being injective is used.

For a smaller offset, choose a nonzero monomial coefficient in one component and multiply by an exterior monomial of the required complementary degree. Its final exterior degree is at most `D-1`, strictly less than `dim X`, so a disjoint multiplier exists. For this fixed multiplier, its support and the output support determine the original support uniquely; the chosen nonzero coefficient cannot cancel. The `t` exponent is unchanged. Associativity then produces a nonzero cycle at offset `D-1`, giving the same contradiction.

The incoming map at offset `D` has source `M_0=C` and image exactly `C theta`. Since `theta` is odd, its square is zero over the stated characteristic-zero field. Thus the assumed one-dimensional kernel is exactly the incoming image, and cohomology at offset `D` vanishes. The lemma proves injection only at the lower offsets, as required. It needs no target-degree restriction and applies to the stated truncated algebra.

## Descent of the product kernel

The extra cubic injection on `Lambda^2 X` is available on an independent nonempty coefficient open. It also implies injection on `X`, since a nonzero vector kernel could be wedged with an independent vector to give a nonzero quadratic kernel.

Assume (P), and let `gamma` be a cubic killed by `T=Psi sigma`. For every vector `v`, the form `gamma v` belongs to the degree-four kernel `Psi X`. Injection of `Psi` on vectors therefore defines a unique linear operator `A` by `gamma v=Psi A(v)`.

Wedging with `v` gives `Psi(A(v)v)=0`. Quadratic injection forces `A(v)v=0`, so `A(v)` lies on the line through `v`. A linear operator preserving every line is scalar: its values on basis vectors are diagonal, and the lines through each sum of two basis vectors force the diagonal entries to agree. Consequently `(gamma-lambda Psi)X=0`. A nonzero cubic on eighteen variables cannot have all eighteen vectors as wedge annihilators, by the already proved bound. Hence `gamma=lambda Psi`.

Conversely `T Psi=0` follows from the odd square `Psi^2=0`, with the indicated anticommutation past `sigma`. This proves the exact degree-three product-kernel identity. It is not merely a dimension inequality.

## Actual length-three boundary exactness

The accepted cubic theorem at dimension eighteen has integer support `[8,10]`. It gives both injection of `Psi` on `Lambda^2 X` and

    ker(Psi:Lambda^7 X -> Lambda^10 X) = Psi Lambda^4 X.

The generic exterior-injection theorem applies to `(q,p,N)=(7,5,18)`: `q>=p+1` and `N=q+2p+1`. It gives a nonempty septic coefficient open with injection on `Lambda^5 X`. These two opens pull back to nonempty opens in the full cubic-septic pair space. They intersect the nonempty actual product open postulated by (P), because that pair space is irreducible. No additional property of a particular product witness is assumed.

At `rho=0`, all rows of the offset-seven map are present:

    (alpha,beta,gamma) -> (sigma alpha, sigma beta, Psi alpha+sigma gamma).

Left-multiplication of the last row by `Psi` gives `T gamma=0`. The preceding descent result gives `gamma=c Psi`. Since `sigma Psi=-Psi sigma`, the same row is `Psi(alpha-c sigma)=0`; cubic exactness yields `alpha=c sigma+Psi a` for a degree-four form `a`. The first row then gives `-T a=0`. Hypothesis (P) forces `a=Psi v`, and therefore `Psi a=0`. Thus `alpha=c sigma`. The middle row forces `beta=0` by the septic degree-five injection.

The converse inclusion follows directly from the odd squares and anticommutation. The kernel is exactly the line

    C (sigma,0,Psi).

Its generator is the image of the scalar under `delta=sigma+t^2 Psi`. It is nonzero because the chosen septic map is injective. Hence the outgoing map has rank one less than its source dimension, and its cohomology is zero after taking the incoming boundary. The source correctly does not assert outgoing injectivity here.

For arbitrary triples, `delta=sigma+t rho+t^2 Psi` remains odd and has square zero. The nonzero scalar boundary is therefore always in its offset-seven kernel. On the locus `delta(1)!=0`, the kernel has dimension at least one, and equality is a maximal-rank open condition. The displayed `rho=0` witness shows that this open is nonempty in the full triple space. Every triple in it has boundary exactness at offset seven, and the shadow lemma gives injection at every smaller offset. No perturbation calculation or extra rank premise is needed.

## Exact model and physical degree

The unchanged accepted old pair has support `[9,14]` and depth two for one quadratic. Depth and exterior duality give string centers 11 or 12. Combining those centers with the support endpoints gives exactly the six possible types

    (9,3),(10,3),(10,2),(11,2),(11,1),(12,1).

The exact one-operator theorem applies to `D+sigma+L rho+L^2 Psi`: all auxiliary degrees are positive, all powers use the same old even operator, and every perturbing term has total degree seven. It gives the direct sum of the stated shifted truncated-polynomial complexes. All old degrees in a string have parity equal to its bottom `a`; the tensor sign is the constant scalar `(-1)^a`. Suppressing it preserves kernels and images, including the incoming scalar line.

The smallest bottom at each length yields the following independently checked maximal tests through physical degree sixteen:

| Length | Smallest bottom | Offset | Source dimension | Target dimension | Required property |
| --- | --- | --- | --- | --- | --- |
| 1 | 11 | 5 | 8568 | 18564 | Injection |
| 2 | 10 | 6 | 21624 | 40392 | Injection (Q) |
| 3 | 9 | 7 | 41208 | 65382 | Kernel equals the one-dimensional incoming image |

The length-one offset is five. The length-two source has components of exterior degrees six and four. The length-three source has components of exterior degrees seven, five, and three, with no fourth component because `t^3=0`. Its rank on the open just proved is 41207.

At lengths one and two, a nonzero lower-offset kernel could be right-wedged to the maximal tested offset. The same unique-support argument used in the shadow proof makes the result nonzero; all resulting exterior degrees are at most six, below eighteen. Thus their maximal injections give every lower injection. At length three, the shadow lemma applies with `D=7` and gives the needed lower injections from top boundary exactness.

Every physical degree below sixteen has possible incoming source at degree at most eight, below the minimum old bottom nine. Its outgoing map is injective on every contributing string, so its cohomology vanishes.

At physical degree sixteen, the only possible incoming source is degree nine. The string list shows that this source consists precisely of scalar bottoms of the `(9,3)` strings. On each such string, the offset-seven kernel is exactly the image of that scalar. Other strings at degree sixteen have lower offsets or lengths at most two, and their outgoing maps are injective. The direct sum therefore has zero cohomology in degree sixteen as well. There is no omitted incoming component and no unjustified global-injectivity assertion.

## Simultaneous coefficient and full genericity

Each needed property is an open condition on the same full affine space of actual triples `(sigma,rho,Psi)`.

* The first injection is nonempty by the accepted density theorem and places no restriction on the other two coefficients.
* The second injection is nonempty by the explicit existence hypothesis (Q), with arbitrary cubic coefficient.
* The third exactness condition is nonempty by the proof from (P).

Their finite intersection is nonempty by irreducibility. The special tuple with zero quintic used to establish the third open does not have to establish the second open. Conversely, the existence tuple in (Q) need not have the product property used to construct the third open. The final tuple is selected from the intersection of the proved open conditions.

The exact graded model transfers the complete lower vanishing through degree sixteen to the actual septic coefficient on dimension 41. Perfect exterior duality gives the upper vanishing in every degree at least twenty-five. The resulting support is exactly the required closed interval `[17,24]` as a support bound.

The finitely many cohomology vanishings are open conditions on the full septic coefficient space: each cohomology dimension is the fixed exterior dimension minus its two adjacent map ranks. The actual constructed witness therefore gives a nonempty full coefficient open, even though it was found in the common-quadratic family. The accepted fixed GCW-to-RC implication then determines the prescribed nonzero-index residue multiplicities. It leaves the allowed degree-17 and degree-24 zero-index endpoint pair undetermined. Strongness is not inferred.

## Exact length-two cohomology condition

On the stated degree-four injection open, projection to `alpha` identifies the kernel of (Q) with the kernel of the actual cohomology action by `rho`.

The first equation makes `alpha` a degree-six `sigma`-cycle. There is no incoming map in degree six, so the cycle itself is its cohomology class. Anticommutation gives `sigma(rho alpha)=-rho(sigma alpha)=0`; hence `rho alpha` really belongs to the numerator of degree-eleven cohomology. Its class vanishes exactly when it is in `sigma Lambda^4 X`. This is equivalent to the existence of a solution `beta` of the second row, with the appropriate minus sign. Degree-four injectivity makes that `beta` unique. These observations prove the kernel identification in both directions.

The target is therefore

    ker(sigma:Lambda^11 X -> Lambda^18 X) / sigma Lambda^4 X,

as written in the source. Retaining its outgoing map is essential to the meaning of the induced cohomology action, although the particular vector `rho alpha` is automatically in that kernel. A quotient by the boundary subspace alone would be a larger ambient space.

In fact (Q) itself forces degree-four injection, by setting `alpha=0`; using that open in the equivalence does not omit any possible witness for (Q). On the stronger degree-five injection open used elsewhere in the assembly, duality gives `dim H_sigma^6=9996`, while the nonzero top pairing and degree-four injection give `dim H_sigma^11=28763`. These binomial counts are consistent with the conditional injection but do not prove its existence.

## Disposition

**PASS for the complete conditional source.** The boundary-shadow argument, product-kernel descent, length-three incoming boundary, physical degree-sixteen accounting, full-space open intersection, and actual length-two cohomology quotient are all correct.

The report does not discharge either (P) or (Q), does not accept a pending product computation, and does not promote dimension 41. Those premises and the final unconditional assembly require their separate source-bound acceptance. No even-dimensional, strong-output, or universal septic conclusion is supplied by this conditional result.
