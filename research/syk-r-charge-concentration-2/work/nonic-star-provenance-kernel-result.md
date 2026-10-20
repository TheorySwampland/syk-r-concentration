# Star provenance and kernel result

The physical X, Schur, and retained-kernel checks for old χ27 and χ24 have passed over \(\mathbb F_{251}\). The retained physical kernels are now complete: \(42555\times1\) for χ27 and \(40365\times879\) for χ24. Mixed coupling and ledger release remain on hold.

| Closed check | Entries checked | Nonzero residual | Wall time | Peak resident bytes |
| --- | --- | --- | --- | --- |
| [X27](nonic-star-provenance-27-x-report.json) | \(177534100\) | \(0\) | \(6.221648\) s | \(896401408\) |
| [S27](nonic-star-provenance-27-schur-report.json) | \(129846025\) | \(0\) | \(30.777314\) s | \(1678344192\) |
| [X24](nonic-star-provenance-24-x-report.json) | \(160963992\) | \(0\) | \(5.064169\) s | \(822951936\) |
| [S24](nonic-star-provenance-24-schur-report.json) | \(119705481\) | \(0\) | \(27.452631\) s | \(1549074432\) |
| [Physical \(A_{27}K_{27}\)](nonic-retained-star-kernel-27-report.json) | \(42555\) | \(0\) | \(1.002948\) s | \(38895616\) |
| [Physical \(A_{24}K_{24}\)](nonic-retained-star-kernel-24-report.json) | \(35480835\) | \(0\) | \(3.004819\) s | \(536608768\) |

The [χ27 provenance manifest](nonic-star-provenance-27-manifest.json) and [χ24 provenance manifest](nonic-star-provenance-24-manifest.json) bind the physical column order and unchanged B, X, D, and S hashes. The X checks establish \(B_{\mathrm{pivot}}X=B_{\mathrm{free}}\); the Schur checks establish \(S=N^{\mathsf T}DN\), with \(N[\text{column order},:]=[-X;I]\), including physical D alternation and closure. Sparse products use exact signed integer accumulation; Schur compression also uses bounded exact binary64 integer products. No randomized probes or rank elimination are part of these checks.

The [K27 residual certificate](nonic-retained-star-kernel-27-residual.json) verifies \(A_{27}K_{27}=0\) and the prescribed \(I_1\) coordinate. The [K24 residual certificate](nonic-retained-star-kernel-24-residual.json) verifies \(A_{24}K_{24}=0\) and all \(772641\) entries of the prescribed \(I_{879}\). Thus the physical columns are independent. Both products use the original W-then-U order and \(A=\begin{pmatrix}0&B\\-B^{\mathsf T}&D\end{pmatrix}\).

For χ27, the closed [wall aggregate](nonic-chi27-wall-restoration.json) already proves rank \(42554\) and nullity one. The new K27 check discharges its recorded consumer gate and proves completeness of the stored column; that earlier aggregate remains unchanged.

For χ24, the [new aggregate](nonic-chi24-wall-restoration.json), SHA-256 `e8544ae91769ae07488d934c1e2352324eac2382b98bb5521fbcbc73c5aca88b`, combines the accepted B rank \(14712\), physical X/S provenance, and Schur minor of size \(10062\) and determinant \(184\) with the physical kernel:
\[
\operatorname{rank}A_{24}\ge2(14712)+10062=39486,\qquad
\operatorname{rank}A_{24}\le40365-879=39486.
\]
Consequently its exact wall rank is \(39486\), raw nullity is \(879\), and the retained \(879\)-column physical kernel is complete. The aggregate also links the unchanged [actual incoming certificate](nonic-mixed-incoming-24.json), rank six with determinant \(102\), and its structural kernel-inclusion pointer; no incoming proof was repeated.

This closes the old χ27 and χ24 physical dependencies only. Mixed coupling and ledger acceptance are not restored by these records. Historical files and the closed χ27 aggregate remain unchanged; this note and the χ24 aggregate required no numerical job or large-array read or hash.
