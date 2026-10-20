# Old χ27 wall restoration

The unchanged old literal χ27 wall at the actual \(C_0\) over \(\mathbb F_{251}\) is restored: its dimension is \(42555\), exact rank is \(42554\), raw nullity is one, and \(H^{11}_{27}=0\). The [aggregate certificate](nonic-chi27-wall-restoration.json), SHA-256 `799dbfe9597430c55eaaeb95a3fa35cca337baccdd5938e9ffec2263d3f7ee6c`, links the closed evidence and its hashes. This restores only old χ27.

| Accepted evidence | Complete identity check | Result |
| --- | --- | --- |
| [B27 full factor identity](nonic-retained-star-27-residual.json), with [report](nonic-retained-star-27-report.json) | \(420270500\) entries, zero residual | \(B\) has full row rank \(15580\); pivot-minor determinant \(156\) |
| [Physical X identity](nonic-star-provenance-27-x.json), with [report](nonic-star-provenance-27-x-report.json) | \(177534100\) entries, zero residual | \(B_{\mathrm{pivot}}X=B_{\mathrm{free}}\) |
| [Physical Schur identity](nonic-star-provenance-27-schur.json), with [report](nonic-star-provenance-27-schur-report.json) | \(129846025\) entries, zero residual | \(S=N^{\mathsf T}DN\); physical D alternation and closure verified |
| [New S27 minor factor identity](nonic-retained-schur-minor-27-residual.json), with [report](nonic-retained-schur-minor-27-report.json) | \(129823236\) entries, zero residual | Selected \(11394\times11394\) minor nonsingular, determinant \(132\) |

The shared physical column order and hashes bind these records to the same B, X, D, and S. With \(N[\text{column order},:]=[-X;I_{11395}]\), the X identity and full row rank of B make N a complete basis of \(\ker B\). Physical D alternation and the full compression identity make S alternating. Its odd dimension \(11395\) gives rank at most \(11394\), while the certified minor gives the matching lower bound. Thus the previously accepted star-wall reduction yields
\[
\operatorname{rank}A_{27}=2\operatorname{rank}B+\operatorname{rank}S
=2(15580)+11394=42554,\qquad
\dim\ker A_{27}=1.
\]

The unchanged [actual incoming certificate](nonic-mixed-incoming-27.json), SHA-256 `98efaeb256b866818606ec29f23d3fc6a50ab3c95e1a5ad45e5ab2a8c6a2b634`, proves rank one with minor determinant \(28\). Its `kernel_identity` records the structural inclusion \(C_0\wedge(C_0\wedge\Lambda^2)=0\), since \(C_0\) has odd degree nine. Hence the one-dimensional wall kernel equals the actual incoming image, and \(\dim H^{11}_{27}=1-1=0\). No incoming proof or computation was repeated.

The stored physical K27 column still needs its direct residual check before consumer acceptance. The mixed \((OO,b=0)\) and \((11,b=0)\) conclusions remain on hold pending restoration of old partners `201` and `001`, respectively. This aggregate releases no ledger entry or mixed coupling. Historical files remain unchanged; only closed JSON and the existing mapping pointer were used, with no numerical job or large-binary read or hash.
