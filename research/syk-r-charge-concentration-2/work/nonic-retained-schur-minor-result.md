# Retained Schur minor result

The specified ordered minors of the saved S27 and S24 snapshots are nonsingular over \(\mathbb F_{251}\). The [S27 report](nonic-retained-schur-minor-27-report.json) and [S24 report](nonic-retained-schur-minor-24-report.json) establish only
\[
\operatorname{rank}S_{27}^{\mathrm{saved}}\ge11394,\qquad
\operatorname{rank}S_{24}^{\mathrm{saved}}\ge10062.
\]
They do not establish the exact rank of either full snapshot or its physical Schur provenance.

| Saved snapshot | Source size | Selected minor size and exact rank | Determinant in selected order | Identity entries checked | Nonzero residual | Combined time | Peak resident bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S27 | \(11395\times11395\) | \(11394\) | \(132\) | \(129823236\) | \(0\) | \(21.621491\) s | \(1175371776\) |
| S24 | \(10941\times10941\) | \(10062\) | \(184\) | \(101243844\) | \(0\) | \(11.731765\) s | \(1004879872\) |

S27 used a new factorization of the selected minor through the safe recursive entry, followed by a complete independent identity check. S24 used only the existing retained minor factor and its complete identity check; no factorization or rank elimination was performed for S24. Both residual certificates verify bijective local permutations, injective source selectors, valid normalized entries, unit lower/upper factor structure, and every pivot diagonal nonzero. Direct `cblas_dgemm` checks use exact nonnegative binary64 integer products bounded by \(712125000\) and \(628875000\), respectively, below \(2^{53}\), followed by integer reduction modulo \(251\). The residual checker uses no FFLAS, FFPACK, or random probes.

The [source contract](nonic-retained-schur-minor-source-contract.json) distinguishes the producer's pre-factorization selectors \(R,C\) from the local permutations \(P,Q\):
\[
M[i,j]=S[R[i],C[j]],\qquad M[P[i],Q[j]]=(LU)[i,j].
\]
The source selectors refer to the saved snapshot, not physical support-mask indices. Their order is preserved, and local permutations are applied once. In both cases \(\operatorname{sign}P=\operatorname{sign}Q=+1\), so the verified selected-order determinants are \(132\) and \(184\), matching the historical values without assuming them.

| Closed record | SHA-256 |
| --- | --- |
| [Source contract](nonic-retained-schur-minor-source-contract.json) | `e1bf82e3f5849b1caac77141fbe47d73940ccc016fce3e6b818ddd245fa51c37` |
| [S27 manifest](nonic-retained-schur-minor-27-manifest.json) | `1fb8f9cf29879f2679b826396244827d7421dc790b8ac2dfe6fd2c9626bc4403` |
| [S27 candidate factor record](nonic-retained-schur-minor-27-factor.json) | `ebdc218b1a040aae975999e9f6fded22f72c50212014c2813ba0b8ec91db0066` |
| [S27 residual certificate](nonic-retained-schur-minor-27-residual.json) | `4eadedce8795759e2ebcf149259b1baeb34bc2f6169edeabf9e2a8d13f0db175` |
| [S27 report](nonic-retained-schur-minor-27-report.json) | `53a604f9a1c473827d903e03b4943c5f2c8802dd2b0a6a279f35fef8b1fec679` |
| [S24 manifest](nonic-retained-schur-minor-24-manifest.json) | `61e9bb96b29ca8e277b5cd60b73777362f4a6804b724eca1c543d5b3e7f46a67` |
| [S24 residual certificate](nonic-retained-schur-minor-24-residual.json) | `fd5fa8d5a5b89d75dee14db14c5186e97af1d1cd2eee6ef0b033b79e8e12e00e` |
| [S24 report](nonic-retained-schur-minor-24-report.json) | `ce31e90651a3c6dfa7cdff4813aef8651d6e508fa8ddd9cfdc623b61db2cf02e` |

The closed [wrapper](nonic-retained-schur-minor-check.py) has SHA-256 `e644f6be1b719d548d747e9fd801d56f8eef95c9c28ecf5bd10b08a25a8f5a4a`; its manifests identify the separate dense factor and residual engines. Physical restoration still requires \(B_{\mathrm{pivot}}X=B_{\mathrm{free}}\) and \(S=N^{\mathsf T}DN\). The χ24 physical kernel and all mixed coupling remain unaccepted. Historical JSON and notes are unchanged; this note records the closed evidence without further numerical work or large-array access.
