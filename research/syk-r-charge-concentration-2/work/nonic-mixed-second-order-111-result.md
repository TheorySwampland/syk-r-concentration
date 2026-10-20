# Mixed second-order result for old case 111

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((1O,b=1)\), of weight 72 characters, has generically \(H^{11}=0\). The [production certificate](nonic-mixed-second-order-111-coupling.json) gives
\[
\operatorname{rank}_{\mathbb F_{251}}H_2=312=\dim H_2,
\qquad
\det H_2[\text{ordered rows},\text{ordered columns}]
=\boxed{119\pmod{251}}.
\]
It retains every minor index and upper diagonal entry. This establishes one mixed orbit; the complete mixed family remains unresolved, and the result awaits independent review.

## Coefficient transport

The [manifest](nonic-mixed-second-order-111-manifest.json) pairs literal old character \(1089\), case `111`, with literal character \(91\). Their perturbation has charge \(1050\). It is the exact signed inverse coordinate transport of the first pilot's charge-\(1033\) perturbation, with seed `202610201033452442`, \(8568\) permitted supports, and \(8544\) nonzero coefficients. No resampling occurred.

Let \(P\) be the recorded charge-\(1050\)-to-\(1033\) coordinate map. It applies the label maps \((T,U)\), then exchanges the two full seven-coordinate regions. Every exterior monomial receives its coordinate-inversion sign; the top-orientation sign is \(-1\). The manifest records an exact signed round trip and
\[
\gamma_{1050}=P^{-1}\gamma_{1033}.
\]
The literal probe retains the original \(C_0\), seed `202610213111485251`. Transporting the entire deformation and both physical bases gives
\[
P(C_0+t\gamma_{1050})=P(C_0)+t\gamma_{1033},
\]
which lies in the selected charge-\(1033\) family. This statement does not require \(P(C_0)=C_0\).

## Kernel

The old-111 physical wall has dimension \(36488\) and certified rank \(36176=2(18088)\). Its two \(18244\)-dimensional isotropic halves have a cross block of certified rank \(18088\).

The [kernel record](nonic-mixed-second-order-111-kernel.json) factors only the saved ordered \(18088\times18088\) minor, whose determinant is \(135\pmod{251}\). Solving against that minor constructs a 156-dimensional left kernel and a 156-dimensional right kernel, giving
\[
K=\operatorname{diag}(L,N)\in\mathbb F_{251}^{36488\times312}
\]
in original W-then-U order. This construction uses the existing full-block rank certificate; it does not recompute that rank.

Kernel materialization preceded the perturbation manifest, so its manifest field is null. Its basis authority is [the old-111 rank certificate](nonic-finite-case-111-rank.json), and its native spectator-engine SHA256 is `146a4c2f0be11fbc5664faf7b3bc8d63456deaff6a677c36f3fec923c62e34de`. The later wrapper CLI-key correction leaves that native provenance intact; coupling consumes the identical recorded K hash.

## Rank implication

The [literal χ91 result](nonic-mixed-chi91-result.md) establishes \(\operatorname{rank}A_{91}=\dim A_{91}=43586\). The [cross stream](nonic-mixed-second-order-111-cross.json) contains \(2\,780\,403\) literal entries of \(G_{ij}=\operatorname{top}(e_i\wedge\gamma_{1050}\wedge e_j)\).

For the merged wall of \(C_0+t\gamma_{1050}\), eliminate the invertible \(A_{91}\). The remaining matrix is \(A_{111}+t^2GA_{91}^{-1}G^T\); eliminating a nondegenerate complement of \(\ker A_{111}\) leaves
\[
t^2H_2+O(t^4),
\qquad H_2=K^TGA_{91}^{-1}G^TK.
\]
Its nonzero determinant proves generic merged rank
\[
36176+43586+312=\boxed{80074}=36488+43586.
\]
There is no incoming degree-two space. Thus raw nullity and \(H^{11}\) both vanish. The nonzero polynomial minor modulo \(251\) lifts to characteristic-zero existence; whole-family transport and normalizer transport establish the nonempty rank-open condition for this orbit's 72 characters. No particular nonzero numerical value of \(t\) is asserted.

## Projected inverse

Here \(A_{91}=\left(\begin{smallmatrix}0&B\\-B^T&F\end{smallmatrix}\right)\) has nonzero \(F\). Write \(U=G^TK=(f;g)\), choose \(By_0=f\) supported on pivot columns, let \(N_{91}\) span \(\ker B\), and set \(v=N_{91}^T(g-Fy_0)\), \(S=N_{91}^TFN_{91}\). The [projected engine](nonic-star-projected-engine.cpp) computes
\[
H_2=y_0^TFy_0+g^Ty_0-y_0^Tg+v^TS^{-1}v.
\]
The [single targeted physical check](nonic-star-projected-check.json) compared all streamed, inverse-action, and form entries against direct finite-field calculations with nonzero \(F\), invertible \(S\), and nontrivial factor permutations.

## Artifact

Raw arrays remain under `../tmp/`; the certificates retain both kernel compact solves, the old-111 minor factor, χ91 inputs, and the newly materialized \(11430\times11430\) Schur factor with determinant \(222\pmod{251}\).

| Artifact | Shape | SHA256 |
| --- | --- | --- |
| K | \(36488\times312\) | `002fac1f9bd5243d0a3308d71132187476ed9dc764e1643fc4d5348996f91e64` |
| U | \(43586\times312\) | `7e5252b11bf8f16adf61e4dbce293f65b9be3e7898907427b8980c899edebb14` |
| H₂ | \(312\times312\) | `a2f9511d48883218c0fd7a65d491373ac905596193a89d88c5c37f8d71ea3dd6` |
| χ91 Schur factor | \(11430\times11430\) | `3d1569c26fa1d4ac70e69bc9c3efe63583d06617659b761cf54cdb612060cf16` |

| Production stage | Wall time | Peak resident memory |
| --- | ---: | ---: |
| Certified-minor kernel reconstruction | 15.38 s | 1.56 GiB |
| Literal cross construction | 0.28 s | Not recorded |
| Projected second-order form and certificate | 10.09 s | 1.18 GiB |

Each stage completed within its 300-second limit. Individual dense arrays remained below 2 GiB, and closed certificates were preserved.
