# Nonic finite case 221

Status: a complete exact wall-rank certificate for canonical character \(1353\) of the \(G=(\mathbb F_2)^{11}\) invariant physical nine-form family.

## Result

The [case manifest](nonic-finite-case-221-manifest.json) preserves the \(40384\)-dimensional degree-eleven source, split at coordinate \(28\) into two \(20192\)-dimensional halves. It uses exactly the same physical coefficient tuple as the earlier character-\(329\) certificate: prime \(251\), seed \(202610213111485251\), and coefficient-record SHA256 `87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831`.

Because the spectator character is \(1\), every source monomial contains exactly one of coordinates \(28\) and \(29\). The row half shares coordinate \(28\), and the column half shares coordinate \(29\). Both halves are isotropic. Therefore

$$
A=
\begin{pmatrix}
0&B\\
-B^{\mathsf T}&0
\end{pmatrix},
\qquad
\operatorname{rank}A=2\operatorname{rank}B.
$$

The single [rank certificate](nonic-finite-case-221-rank.json) gives

$$
\operatorname{rank}_{\mathbb F_{251}}B=20192,
\qquad
\det B_{\mathrm{pivot}}=224,
\qquad
\det A=(\det B)^2=224^2=227\pmod{251}.
$$

Here \(B_{\mathrm{pivot}}\) uses the ordered row and column permutations in the certificate; these permutations can change \(\det B\) only by a sign. The full wall rank is \(40384\). Since this character has no incoming degree-two source, its degree-eleven cohomology vanishes at the recorded coefficient tuple over \(\mathbb F_{251}\).

## Computation

The native constructor generated \(1672304\) nonzero cross-block entries in \(0.121\) seconds. The raw stream remains at `../tmp/nonic-finite-case-221-cross-block.bin`, with SHA256 `15bbd39fe59cdf1eca76a901d569926473580d65bdf60a7d93325d2dcdd2114a`.

The native in-place rank calculation took \(16.411\) seconds, with \(1630867456\) bytes of matrix storage and peak resident memory \(2133508096\) bytes. It completed within its \(300\)-second limit. No factor array or Schur calculation was needed, and the same rank was not repeated.

The exact basis-construction script used for this case is preserved as [a snapshot](nonic-finite-case-221-prepare-snapshot.py). The generalized [preparer](nonic-finite-case-prepare.py) can prepare later cases from the same saved coefficient tuple but never launches ranks itself.

## Scope

The nonzero determinant modulo \(251\) certifies a nonzero integer determinant at the recorded integer lift, hence a nonempty rank-open condition over characteristic zero. Coordinate permutations transport this condition to each of the \(441\) characters in the same type orbit. Intersecting those finitely many nonempty opens gives generic cohomology vanishing throughout the orbit.

Only the canonical character \(1353\) was ranked at the stored coefficient tuple. The orbit argument does not assert that all \(441\) characters were evaluated at that tuple, and this one orbit does not settle the full-wall question.
