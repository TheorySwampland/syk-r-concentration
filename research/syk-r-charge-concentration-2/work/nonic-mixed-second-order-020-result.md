# Mixed second-order result for old case 020

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((00,b=2)\), containing nine characters, has generically \(H^{11}=0\). The [production certificate](nonic-mixed-second-order-020-coupling.json) establishes
\[
\operatorname{rank}_{\mathbb F_{251}}H_2=1064=1068-4,
\qquad H_2\in\mathbb F_{251}^{1068\times1068}.
\]
Its ordered \(1064\)-minor has determinant **\(93\pmod{251}\)**. Complete row and column lists and the upper diagonal are retained. This result concerns one mixed orbit and remains pending independent review; the complete mixed family is unresolved.

## Coefficient

The [preparation manifest](nonic-mixed-second-order-020-manifest.json) reuses exactly the first pilot's charge-\(1033\) perturbation \(\gamma\), seed `202610201033452442`, with \(8544\) nonzero terms among \(8568\) permitted nine-supports. No coefficient was resampled. Its binary SHA256 is `12c60660d7188048b0a59c2b3d94bdf95dbb9379d8f74b0a8352e8483ac22579`. The old coefficient \(C_0\), seed `202610213111485251`, is unchanged.

Old case `020` is character \(320\); its partner `221` is character \(1353\). Both physical bases retain their original W-then-U order. The [cross construction](nonic-mixed-second-order-020-cross.json) records \(2\,671\,118\) nonzero entries of the literal pairing
\[
G_{ij}=\operatorname{top}(e_i\wedge\gamma\wedge e_j),
\qquad G\in\mathbb F_{251}^{40440\times40384}.
\]

## Physical rank

The [new solve](nonic-mixed-second-order-020-solve.json), [literal D construction](nonic-mixed-second-order-020-D-construction.json), and [new physical Schur certificate](nonic-mixed-second-order-020-schur.json) complete the previously missing old-020 physical calculation:
\[
\operatorname{rank}S=9868,\quad \dim S=10936,
\qquad
\operatorname{rank}A_{020}=2(14752)+9868=39372,
\quad \dim A_{020}=40440.
\]
The ordered Schur minor has determinant \(233\pmod{251}\). Thus the physical kernel has dimension \(1068\); the [kernel recovery](nonic-mixed-second-order-020-kernel.json) constructs \(K\) in the original basis using this certified rank and retained factors.

The [partner factor materialization](nonic-mixed-second-order-020-factor.json) retains a full-rank \(20192\times20192\) cross block, with ordered determinant \(224\pmod{251}\). Consequently \(A_{221}\) is invertible of dimension \(40384\). These new records preserve the closed old certificates and their historical stopping record.

## Rank implication

Apply the [first result's formal Schur argument](nonic-mixed-second-order-result.md#rank-implication) to the physical wall of \(C_0+t\gamma\). Eliminating \(A_{221}\), then a nondegenerate complement of \(\ker A_{020}\), gives
\[
A_{020}+t^2GA_{221}^{-1}G^T,
\qquad
t^2H_2+O(t^4),
\qquad
H_2=K^TGA_{221}^{-1}G^TK.
\]
The certified minor proves generic merged rank at least
\[
40384+39372+1064=\boxed{80820}
\]
in dimension \(80824\), so raw nullity is at most four. The nonzero polynomial minor modulo \(251\) lifts to characteristic-zero existence and a nonempty rank-open subset; no numerical specialization of \(t\) is asserted.

Four literal incoming vectors \(V=C_0\wedge E^2_{320}\) satisfy the production checks
\[
\operatorname{rank}V=4,\qquad V=KC_{\rm in},\qquad H_2C_{\rm in}=0.
\]
Their coordinate minor has determinant \(113\pmod{251}\); all coordinates are stored. The exact boundary identity supplies the corresponding incoming kernel under deformation. Hence the generic raw nullity is four and \(H^{11}=0\); normalizer transport covers this orbit's nine characters.

## Artifact

All factors, X, sparse D and G, physical Schur matrix, K, U, Z, and untouched H₂ remain under `../tmp/`, with paths, permutations, and hashes in the linked certificates. The one-solve construction is \(U=G^TK\), \(Z=b_{221}^{-1}U_W\), \(H_2=U_U^TZ-Z^TU_U\).

| Raw artifact | Shape | SHA256 |
| --- | --- | --- |
| K | \(40440\times1068\) | `2c23bb544d6bc942e764c2c0e0b9dc1de8b12df94689ef9315bfef1860703f22` |
| U | \(40384\times1068\) | `32e075ba67d8df009fb7273b1b76b7c74741489f74312b21b6e8f8f30c104c66` |
| Z | \(20192\times1068\) | `ca0eee3a1808640bd0e53f59b90dee4906c5d06da3b84d020e98d5081ade0170` |
| H₂ | \(1068\times1068\) | `87fffb17ef140f9215f52c7f16424a1ba4cc5e1469529c0ad94a6f837d0885a0` |

The coupling certificate SHA256 is `c5bcf275c25c37dedd1558df3e5d8b58cc2b19ea4e77d051cf5be6ad5a85921f`; it links source, coefficient, basis, preparation, and predecessor-certificate hashes.

## Execution

| Stage | Recorded time | Peak resident memory |
| --- | ---: | ---: |
| Old-020 pivot solve | 6.17 s | 1.43 GiB |
| Literal D construction | 0.58 s | Not recorded |
| Old-020 physical Schur | 14.35 s | 2.20 GiB |
| Physical kernel recovery | 8.12 s | 2.42 GiB |
| Partner factor materialization | 19.24 s | 1.99 GiB |
| Literal cross construction | 0.20 s | Not recorded |
| Second-order form and certificate | 4.84 s | 1.94 GiB |

Solve and Schur times sum their recorded native phases; other entries use wrapper wall time. Every stage completed within its 300-second limit, and every individual dense array remained below 2 GiB.
