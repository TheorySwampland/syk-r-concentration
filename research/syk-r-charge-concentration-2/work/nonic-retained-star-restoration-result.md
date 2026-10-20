# Retained star factor restoration

The retained factors of the original \(B_{27}\) and \(B_{24}\) are now certified over \(\mathbb F_{251}\). The [B27 report](nonic-retained-star-27-report.json) and [B24 report](nonic-retained-star-24-report.json) restore only these two \(B\)-matrix identities and ranks.

| Matrix | Shape | Exact rank | Ordered pivot-minor determinant | Entries checked | Nonzero residual | Wall time | Peak resident bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \(B_{27}\) | \(15580\times26975\) | \(15580\) | \(156\) | \(420270500\) | \(0\) | \(65.799973\) s | \(1870577664\) |
| \(B_{24}\) | \(14712\times25653\) | \(14712\) | \(214\) | \(377406936\) | \(0\) | \(57.368131\) s | \(1688715264\) |

Both complete checks verify \(B[p,q]=LU\), bijective gather permutations, finite integral balanced factor entries, canonical input residues, and every pivot diagonal nonzero. With the unit lower and upper triangular structure, the nonzero pivot minors give the displayed lower bounds; each equals the number of rows, proving the exact rank. Duplicate sparse triplets are added modulo \(251\).

The independent checker uses direct `cblas_dgemm` on nonnegative binary64 integers, then integer reduction modulo \(251\), without FFLAS, FFPACK, random probes, factorization, or rank elimination. Its exact integer dot-product bounds are \(973750000\) for B27 and \(919500000\) for B24, both below \(2^{53}\). The [B27 residual certificate](nonic-retained-star-27-residual.json) and [B24 residual certificate](nonic-retained-star-24-residual.json) record all-entry checks and successful before/after factor hashes, input hashes, and permutation hashes. The original sparse matrices and retained factors are unchanged.

| Closed record | SHA-256 |
| --- | --- |
| [B27 preparation manifest](nonic-retained-star-27-manifest.json) | `d6178c983f382f908cecc61377645aba8a4d0c844b1ffdb2dd265ca1c250aa27` |
| [B27 residual certificate](nonic-retained-star-27-residual.json) | `6df237d9e64e6643e72a6efe545e70d7ed9c07998f82f57e2c1163b72c9a5cc6` |
| [B27 report](nonic-retained-star-27-report.json) | `4376154c74bd29c68b380f789d3a271918e494a1a897e7de071447062f66a897` |
| [B24 preparation manifest](nonic-retained-star-24-manifest.json) | `48beecd43066a71c0984ee28d0e35644ab3813d35f569a5d7f86f49a8d5333f4` |
| [B24 residual certificate](nonic-retained-star-24-residual.json) | `6077d4a87857156eb0b438f197e573244a2ad61ef763f76e60b51a075fcaaabd` |
| [B24 report](nonic-retained-star-24-report.json) | `32dada783b624401bda5de80903eda1bf365e16fe3c1ea4551682a2c4c3bd434` |

The remaining restoration gate requires the solve identity \(X=B_{\mathrm{pivot}}^{-1}B_{\mathrm{free}}\) and the physical compression identity \(S=N^{\mathsf T}DN\). Their provenance is still pending, as are the Schur-minor evidence, χ24 physical kernel, and every mixed coupling. Separate work is authorized to factor and check the stored S27 minor safely and to check the retained S24 minor. Even a successful check of either stored snapshot would certify only that snapshot until its physical compression provenance is established; this note claims no completed Schur result.

Historical JSON and result notes are preserved. This note records the closed checks without launching another numerical job or rereading large raw arrays; it restores no wall or orbit conclusion.
