# Exact repaired rank of the old 101 block

The [final certificate](nonic-pluq-safe-full-certificate.json) proves that the unchanged old `101` matrix \(B\in\mathbb F_{251}^{17802\times17802}\) has exact rank \(17430\), with left and right nullity \(372\). The historical rank \(17445\) is therefore incorrect for this same matrix and prime. The corresponding graded wall has kernel dimension \(744\), rather than the previously reported \(714\). This batch certifies the full `101` block; it does not recover its kernel bases or restore any other orbit result.

## Repair and provenance

The calculation follows the [overlapping-copy localization](nonic-pluq-overlap-result.md) and the [exact fixed-child repair](nonic-pluq-safe-child-result.md). The [preparation manifest](nonic-pluq-safe-full-manifest.json) fixes the same original sparse \(B\), prime \(251\), and leading dimension \(17802\). Duplicate triplets are combined by addition modulo \(251\), in both matrix construction and the independent comparison.

The [generic factor engine](nonic-pluq-safe-full-factor-engine.cpp) uses the frozen [local PLUQ implementation with safe S/T moves](nonic-pluq-safe-st.inl). The [tiled residual checker](nonic-pluq-safe-full-residual-engine.cpp) and [parent wrapper](nonic-pluq-safe-full.py) are separately hashed in the manifest. All \(545\) entered recursive calls complete; safe S and T execute \(118\) and \(129\) times. The [candidate factor record](nonic-pluq-safe-full-factor.json) preserves the full float32 factor, raw LAPACK pivots, and decoded mathematical permutations.

## Exact rank proof

The [independent residual certificate](nonic-pluq-safe-full-residual.json) verifies
\[
B[p,q]=LU,\qquad
L\in\mathbb F_{251}^{17802\times17430},\qquad
U\in\mathbb F_{251}^{17430\times17802}.
\]
All \(17802^2=316911204\) entries are checked, with zero nonzero residuals. The checker also verifies bijective permutations, valid canonical input residues, finite integral balanced factor entries, unit lower-trapezoidal \(L\), upper-trapezoidal \(U\), and all \(17430\) nonzero U diagonal entries.

The rectangular identity gives \(\operatorname{rank}B\le17430\). The leading square blocks of \(L\) and \(U\) are invertible, giving \(\operatorname{rank}B\ge17430\). The resulting ordered pivot minor has determinant \(151\pmod{251}\). This certifies both rank bounds.

The checker uses direct binary64 `cblas_dgemm` on nonnegative exact integer residues, followed by integer reduction modulo \(251\). Its dot-product bound is \(1089375000<2^{53}\), and product finiteness, integrality, and bounds are checked. No FFLAS, FFPACK, randomized probe, or new rank elimination is used by the checker. The factor hash is verified before and after comparison; the original sparse input hash is verified on both input passes. The preserved residual triplet stream is empty because every entry passed.

## Graded consequence and scope

For this same specialization over \(\mathbb F_{251}\),
\[
A_{101}=
\begin{pmatrix}
0&B\\
-B^{\mathsf T}&0
\end{pmatrix},
\qquad
\operatorname{rank}A_{101}=2(17430)=34860,
\]
\[
\dim A_{101}=35604,\qquad
\dim\ker A_{101}=2(17802-17430)=744.
\]
These are certified dimensions; no physical kernel basis has yet been recovered in this batch. The \(16\) shared numerical orbit results remain on hold. No other orbit rank, compatible projected form, or cohomology closure is restored here.

## Artifact

| Fixed artifact | SHA256 |
| --- | --- |
| Final certificate | `8f30b0f2d40a89c47e7d75324f1a76bf8114763d96defdb42b728a97a9f0e476` |
| Preparation manifest | `20dbdb9a6ed872deda3f7fc16c22d5b8fd37cd858a6b7d442d64092b363391e8` |
| Candidate factor record | `343b2701c43b46c55aaf41d5d409e6073381885099a13a2837f84a4d47d577e0` |
| Complete residual certificate | `509155e2d041d884e39e571e1a68b980eef2043f37683226786f1f9eeaba1e84` |
| Unchanged original \(B\) | `8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0` |
| New full float32 factor | `66cfaa2f0f75cfde54fa5b62c573b724d8bf50512bd1dc6eb372ebf3ec368eae` |
| Empty residual stream | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The factor stage took \(13.2375\) s, the checker \(54.7006\) s, and the combined run \(68.6766\) s. Peak resident storage was \(1607106560\) bytes. Original files and previous closed notes remain frozen and unchanged. This repaired full-block certificate remains pending independent review.
