# Certified old 101 kernel

The [canonical kernel certificate](nonic-mixed-compatible-27-row-kernel.json) now proves that the unchanged old `101` wall over \(\mathbb F_{251}\) has a complete physical kernel basis \(K\) of size \(35604\times744\). The [accepted full-\(B\) certificate](nonic-pluq-safe-full-certificate.json) gives \(\operatorname{rank}B=17430\), hence wall rank \(34860\) and kernel dimension \(744\).

Recovery used only the newly certified full factor, whose SHA-256 is `66cfaa2f0f75cfde54fa5b62c573b724d8bf50512bd1dc6eb372ebf3ec368eae`, with ordered-minor determinant \(151\). It reused the retained triangular factors without another factorization or rank computation. The original sparse \(B\), SHA-256 `8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0`, and its physical basis and coefficient data were unchanged.

In physical \(W\)-then-\(U\) order,
\[
D=\begin{pmatrix}0&B\\-B^{\mathsf T}&0\end{pmatrix},
\qquad K=\operatorname{diag}(L,N).
\]
The [integer residual certificate](nonic-mixed-101-certified-residual.json) checks every entry of \(BN\) and \(B^{\mathsf T}L\), each \(17802\times372\), by signed integer accumulation followed by reduction modulo \(251\). Both residuals are zero. It also verifies the zero off-diagonal blocks and the free-coordinate identity \(K[I,:]=I_{744}\), proving that the \(744\) columns are independent. Together with the separately certified wall nullity, these facts prove completeness.

The recovery and residual check took \(7.434025\) seconds combined, with peak resident memory \(1{,}384{,}185{,}856\) bytes. The previously absent canonical consumer certificate was published exclusively after the residual and structure checks passed; the separate recovery record remains explicitly unchecked on its own.

| Record | SHA-256 |
| --- | --- |
| [Canonical kernel certificate](nonic-mixed-compatible-27-row-kernel.json) | `293a9de11121a39f11da55d2f94ccbc998dd6327ca21bfd3f8530ab47632fa26` |
| [Normalized rank certificate](nonic-mixed-101-certified-rank.json) | `f2da6225ceb1af5488c866603845ea1fa2ca4ff513716c4ad19118c4d918277f` |
| [Preparation manifest](nonic-mixed-101-certified-manifest.json) | `56cc95960efa04bd7d52b70511bead98852bbfa5d163658f2e87908be2fd69ac` |
| [Recovery record](nonic-mixed-101-certified-kernel.json) | `f2967fe52dec386f0f650d8cfdd4240a7eb819f92eeb10868c829cb448231b8a` |
| [Integer residual certificate](nonic-mixed-101-certified-residual.json) | `1d5aa4e2821c9884eed8c09c648e2807cfd29e7834c14336993cae1d2c55913a` |
| Physical kernel array, as recorded in the certificate | `82b2d0cd264578b7359815053f81472a0cb919c93ce8830c90da8c0b93996be8` |

This result restores only the fixed old `101` rank and physical kernel evidence at prime \(251\). The χ27 \(B/X/S\) data and minor, χ24 kernel, and every mixed coupling remain provisional. Historical failed evidence is preserved. This note records the closed certificates without recomputation or rereading large raw arrays.
