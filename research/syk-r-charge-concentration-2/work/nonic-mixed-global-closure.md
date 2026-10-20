# Global mixed closure

All 18 mixed character orbits are closed, covering 1024 characters. The accepted generic bounds for the degree-nine coefficient problem in ambient dimension 31 are
\[
\operatorname{rank}L_C^{11}\ge84671576,
\qquad \dim\ker L_C^{11}\le739,
\qquad \dim H_C^{11}\le274.
\]
The [machine-readable closure](nonic-mixed-global-closure.json) binds the final [restored ledger](nonic-mixed-restored-ledger.json) and one immutable aggregate for every orbit, with byte counts and SHA256 hashes. No pending or historical suspended bound contributes to this result.

## Orbit bound

Each rank bound is generic in the common family. The incoming column is the established generic incoming rank lower bound. Orbit weights count characters.

| Orbit | Weight | Wall dimension | Wall rank lower bound | Raw nullity upper bound | Incoming | H11 upper bound | Aggregate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 00,b0 | 1 | 76968 | 76958 | 10 | 10 | 0 | [closed](nonic-mixed-inherited-000-201-restoration.json) |
| 00,b1 | 6 | 78330 | 78320 | 10 | 10 | 0 | [closed](nonic-mixed-saved-product-010-restoration.json) |
| 00,b2 | 9 | 80824 | 80820 | 4 | 4 | 0 | [closed](nonic-mixed-saved-product-020-restoration.json) |
| 01,b0 | 2 | 75969 | 75830 | 139 | 8 | 131 | [closed](nonic-exact-first-pairing-result.json) |
| 01,b1 | 12 | 78012 | 78010 | 2 | 2 | 0 | [closed](nonic-mixed-two-kernel-restoration-88-restoration.json) |
| 01,b2 | 18 | 80472 | 80472 | 0 | 0 | 0 | [closed](nonic-mixed-two-kernel-restoration-344-restoration.json) |
| 0O,b0 | 12 | 78171 | 78164 | 7 | 6 | 1 | [closed](nonic-mixed-saved-product-24-restoration.json) |
| 0O,b1 | 72 | 80648 | 80646 | 2 | 2 | 0 | [closed](nonic-mixed-saved-product-88-restoration.json) |
| 0O,b2 | 108 | 82992 | 82992 | 0 | 0 | 0 | [closed](nonic-mixed-saved-product-344-restoration.json) |
| 11,b0 | 1 | 79641 | 79634 | 7 | 7 | 0 | [closed](nonic-mixed-inherited-27-001-restoration.json) |
| 11,b1 | 6 | 78306 | 78302 | 4 | 4 | 0 | [closed](nonic-mixed-inherited-91-011-restoration.json) |
| 11,b2 | 9 | 79676 | 79676 | 0 | 0 | 0 | [closed](nonic-mixed-inherited-220-021-restoration.json) |
| 1O,b0 | 12 | 78159 | 78156 | 3 | 3 | 0 | [closed](nonic-mixed-compatible-27-restoration.json) |
| 1O,b1 | 72 | 80074 | 80074 | 0 | 0 | 0 | [closed](nonic-star-inverse-111-complete.json) |
| 1O,b2 | 108 | 82428 | 82428 | 0 | 0 | 0 | [closed](nonic-star-inverse-1346-complete.json) |
| OO,b0 | 36 | 80361 | 80360 | 1 | 1 | 0 | [closed](nonic-mixed-inherited-27-201-restoration.json) |
| OO,b1 | 216 | 82710 | 82710 | 0 | 0 | 0 | [closed](nonic-mixed-inherited-91-211-restoration.json) |
| OO,b2 | 324 | 84948 | 84948 | 0 | 0 | 0 | [closed](nonic-mixed-inherited-220-221-restoration.json) |

The direct weighted sums are
\[
\sum_\omega w_\omega\dim A_\omega=84672315,
\qquad
\sum_\omega w_\omega r_\omega=84671576,
\]
\[
\sum_\omega w_\omega\operatorname{nullity}(A_\omega)\le739,
\qquad
\sum_\omega w_\omega\operatorname{rank}(\mathrm{incoming}_\omega)=465.
\]
Hence
\[
\dim H_C^{11}\le739-465=2(131)+12(1)=274\le454,
\qquad739\le919.
\]
Sixteen orbits, covering 1010 characters, have zero cohomology bound. The two nonzero allowances have weights two and twelve, respectively.

## Final inherited closure

The last new leaf, [old000/201](nonic-mixed-inherited-000-201-restoration.json), uses the accepted physical B/X/S chain and the specified 10962-dimensional physical S minor. Their complete residual counts are 353319365, 154650340, 120384784 and 120165444, all zero. The old000 wall therefore has rank at least \(2(14095)+10962=39152\). Combining the accepted old201 wall gives rank at least \(39152+37806=76958\) in dimension 76968. Generic incoming rank ten removes its raw-nullity allowance.

The [χ27/201 leaf](nonic-mixed-inherited-27-201-restoration.json) packages the already accepted zero-perturbation consequence for \((OO,b=0)\), making one aggregate per orbit. Its constituent old-root certificates remain unchanged.

## Common family

Use the previously established irreducible affine family \(C=C_0+\gamma\), with old coefficient charges zero and 1033 and \(11485+8568=20053\) parameters. The [mixed grading argument](nonic-mixed-grading-route.md), together with the accepted reduction and whole-family transport arguments linked by the individual leaves, makes each row's rank lower bound a nonempty open condition in this same family. For inherited rows, the old-orbit rank-open intersection and zero-perturbation specialization provide the required witness. The separate retained numerical certificates need not share one unchanged coefficient tuple.

There are finitely many row conditions and incoming conditions. Their nonempty opens intersect in the irreducible family over the algebraic closure of \(\mathbf F_{251}\). At a point of that intersection the 1024 character blocks give the rank sum above, and the degree-two incoming map has rank 465. Since the degree-nine differential squares to zero, the cohomology dimension is bounded by raw nullity minus incoming rank. The accepted minor-lifting argument transfers these nonzero polynomial conditions to characteristic zero. Existence in this family also makes the corresponding rank opens nonempty in the full coefficient space.

This record assembles accepted analytic implications and closed numerical certificates; it adds no numerical job or independent proof check. The main research owner records the intersection with the separate action open and the resulting statement for \(N=32\). The research result remains subject to independent review.
