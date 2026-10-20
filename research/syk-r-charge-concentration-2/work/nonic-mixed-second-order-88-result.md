# Mixed result for literal character 88

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

Both mixed orbits using the new literal χ88 kernel have generically \(H^{11}=0\):

| Orbit | Weight | First-order cross rank | Second-order rank | Generic raw nullity | Incoming rank |
| --- | ---: | ---: | ---: | ---: | ---: |
| \((0O,b=1)\) | 72 | — | \(1398/1400\) | 2 | 2 |
| \((01,b=1)\) | 12 | \(312/312\) | \(1086/1088\) | 2 | 2 |

The respective weighted cohomology bounds are \(72(2-2)=0\) and \(12(2-2)=0\). These orbit results remain pending independent review.

## Physical calculation

The new [literal B certificate](nonic-mixed-chi88-rank.json) and [Schur certificate](nonic-mixed-chi88-schur.json) establish
\[
\operatorname{rank}B_{88}=15316,\qquad
\operatorname{rank}S_{88}=9492\ \text{in dimension }10892,
\]
\[
\dim A_{88}=41524,\qquad
\operatorname{rank}A_{88}=2(15316)+9492=40124,\qquad
k=\dim\ker A_{88}=\boxed{1400}.
\]
This measured \(k\) supersedes the earlier prediction \(1396\). The ordered Schur minor has determinant \(152\pmod{251}\). The [kernel recovery](nonic-mixed-second-order-88-kernel.json) retains \(K\in\mathbb F_{251}^{41524\times1400}\) in the original W-then-U basis.

The same physical K was reused in both couplings. The [0O manifest](nonic-mixed-second-order-88-manifest.json) reuses the charge-\(1041\) perturbation from the χ344 calculation; the [01 manifest](nonic-mixed-two-kernel-88-manifest.json) reuses its charge-\(1049\) counterpart. These are exact signed inverse transports of the original charge-\(1033\) pilot under \((I,T)\) and \((I,U)\), respectively. Both have top sign \(+1\), exact signed round trip, and no full-region exchange. Both literal probes keep \(C_0\) unchanged and resample nothing. Each forward whole-family map sends \(C_0+t\gamma\) to the transported old coefficient plus \(t\gamma_{1033}\), inside the original mixed family.

## Orbit \((0O,b=1)\)

The [211 factor](nonic-mixed-second-order-factor.json) from the first pilot supplies an invertible physical partner \(A_{1097}\) of dimension \(39124\), without refactorization. The [production certificate](nonic-mixed-second-order-88-coupling.json) gives \(H_2\in\mathbb F_{251}^{1400\times1400}\) of rank \(1398\), with ordered minor determinant **\(206\pmod{251}\)**.

With the [literal cross matrix](nonic-mixed-second-order-88-cross.json) \(G\), eliminate the invertible partner and then a nondegenerate complement of \(\ker A_{88}\). The remaining form is
\[
t^2H_2+O(t^4),\qquad H_2=K^TGA_{1097}^{-1}G^TK.
\]
The certified minor gives generic merged rank at least
\[
40124+39124+1398=80646
\]
in dimension \(80648\), hence raw nullity at most two. The production calculation constructs the literal incoming vectors \(V=C_0\wedge E^2_{88}\) and verifies
\[
V=KC_{\mathrm{in}},\qquad \operatorname{rank}V=2,\qquad H_2C_{\mathrm{in}}=0.
\]
The incoming coordinate minor has determinant \(42\pmod{251}\); both columns and all coordinates are retained.

## Orbit \((01,b=1)\)

Here the partner is the old χ1089 (`111`) wall of dimension \(36488\), rank \(36176\), and kernel dimension \(312\). The retained χ88 K and the already recovered partner kernel give
\[
T=K_{88}^{T}GK_{1089}\in\mathbb F_{251}^{1400\times312}.
\]
The [first-order certificate](nonic-mixed-two-kernel-88-residual.json) has rank \(312\), with ordered minor determinant \(176\pmod{251}\). Its alternating rank gain is \(624\), leaving the \(1088\)-dimensional space \(\ker T^T\).

The [residual second-order certificate](nonic-mixed-two-kernel-88-coupling.json) gives rank \(1086\) on that space, with ordered minor determinant **\(6\pmod{251}\)**. The compatible projected solve reuses the old-111 minor factor and compact kernels; both left and right compatibility identities pass, so the form is independent of the chosen solution. The same two literal incoming boundaries transfer to this residual space and are annihilated by its second-order form. Consequently the generic merged rank is at least
\[
40124+36176+2(312)+1086=78010
\]
in dimension \(78012\), again leaving raw nullity at most two.

For both orbits, the exterior boundary identity supplies two incoming kernel vectors under deformation, with rank at least two on a nonempty open set. Therefore generic raw nullity is exactly two and \(H^{11}=0\). The certified nonzero polynomial minors lift from \(\mathbb F_{251}\) to characteristic-zero existence; whole-family and normalizer transport cover the stated orbit weights.

## Artifact

The shared physical K, both sparse cross matrices, incoming vectors, first-order residual basis, compatible right-hand side, and untouched second-order forms remain under `../tmp/`, with source and closed-input hashes in their certificates.

| Artifact | SHA256 |
| --- | --- |
| Physical K | `9fe89bb53528b73a16658bcae1c65a3e9d5e00023e020d4ff50e202e77473131` |
| Untouched \(H_2\), 0O | `56471b488803a09a49504e34f30485d35d3e0873bd56951edce5f0998df61e23` |
| Untouched \(H_2\), 01 | `a6bb1206f5fe7b553caf05714db1fa33cfa408b453ada61f4dc6adc6da5b58b3` |
| Final 0O coupling certificate | `30faa427a034d1cf6e84633019eadbc857703ca4627a63c5a49375feb8a476b5` |
| Final 01 coupling certificate | `5a79fe7e41be181551a9107c2d9e557baf3192a88f7dbbaf8b846b97f0fdcce3` |

Recorded wrapper times were \(15.92\) s for the new B factor, \(14.97\) s for Schur, and \(8.29\) s for the shared K. The 0O form and incoming checks took \(5.17\) s at peak \(1.97\) GiB; the 01 first-order stage took \(1.95\) s and its residual form took \(2.88\) s at peak \(1.61\) GiB. All closed predecessor certificates remained unchanged; this note adds no numerical check or rerun.
