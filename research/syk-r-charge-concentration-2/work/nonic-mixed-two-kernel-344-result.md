# Two-kernel result for literal character 344

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((01,b=2)\), of weight 18 characters, has generically \(H^{11}=0\). The [first-order certificate](nonic-mixed-two-kernel-344-residual.json) and [second-order certificate](nonic-mixed-two-kernel-344-coupling.json) establish over \(\mathbb F_{251}\)
\[
T\in\mathbb F_{251}^{1824\times1128},
\quad \operatorname{rank}T=1128,
\qquad
H_2\in\mathbb F_{251}^{696\times696},
\quad \operatorname{rank}H_2=696.
\]
Their ordered maximal minors have determinants **\(65\)** and **\(45\pmod{251}\)**, respectively. Complete index lists and upper diagonals are retained. The merged wall has full generic rank \(80472\); its incoming dimension is zero. This closes one orbit, pending independent review, without resolving the complete mixed family.

## Coefficient

The [manifest](nonic-mixed-two-kernel-344-manifest.json) pairs literal characters \(344\) and \(1345\), the latter old case `121`. The perturbation \(\gamma_{1049}\) is the exact signed inverse transport of the original charge-\(1033\) perturbation, seed `202610201033452442`, with \(8544\) nonzero terms among \(8568\) permitted supports. No coefficient was resampled.

The forward coordinate map \(P\) applies \((I,U)\) without exchanging the full regions. Its top-orientation sign is \(+1\); all monomial inversion signs are included, and the signed round trip is exact. The literal probe keeps the stored \(C_0\) unchanged. Whole-family transport sends
\[
C_0+t\gamma_{1049}\longmapsto P(C_0)+t\gamma_{1033}.
\]
The transported perturbation binary SHA256 is `fdd502ec94d6b91f8934e7967d724164922d2335b302c10c268fc556a737447b`.

## Old kernel

The physical \(A=A_{344}\) has dimension \(42608\), rank \(40784\), and kernel dimension \(1824\). Its [saved kernel \(K_A\)](nonic-mixed-second-order-344-kernel.json) is reused unchanged from the successful [\((0O,b=2)\) calculation](nonic-mixed-second-order-344-result.md).

The partner is
\[
D=\begin{pmatrix}0&b\\-b^T&0\end{pmatrix},
\quad b\in\mathbb F_{251}^{18932\times18932},
\quad \operatorname{rank}b=18368.
\]
Thus \(\operatorname{rank}D=36736\) and \(\dim\ker D=1128\). The [new solve materialization](nonic-mixed-two-kernel-344-d-kernel.json) factors only the existing certified \(18368\times18368\) minor \(M=b[R,C]\), determinant \(215\pmod{251}\). Its left and right 564-dimensional kernels form \(K_D\); the full old block rank is inherited from its closed certificate.

## First-order residual

The [literal cross construction](nonic-mixed-two-kernel-344-cross.json) records \(2\,715\,702\) nonzero entries of \(G\), in the original physical bases. The residual stage computes
\[
U=G^TK_A,\qquad T=U^TK_D,\qquad
L_A:\ker T^T,\qquad U_{\rm res}=UL_A.
\]
The measured full column rank of \(T\) leaves \(L_A\in\mathbb F_{251}^{1824\times696}\), with selected rows equal to the identity. Exact production checks establish
\[
T^TL_A=0,\qquad K_D^TU_{\rm res}=0.
\]
Consequently \(DV=U_{\rm res}\) is compatible. There is no remaining kernel on the \(D\) side because \(\ker T=0\).

## Compatible second order

Split \(U_{\rm res}=(U_W;U_U)\). With retained compact kernel coefficients
\[
X=M^{-1}b[R,C^c],\qquad Y=M^{-T}b[R^c,C]^T,
\]
the [singular spectator engine](nonic-spectator-projected-engine.cpp) verifies both
\[
U_W[R^c]=Y^TU_W[R],\qquad U_U[C^c]=X^TU_U[C].
\]
It then solves only
\[
Z[C]=M^{-1}U_W[R],\qquad Z[C^c]=0,
\qquad H_2=U_U^TZ-Z^TU_U.
\]
The certified rank and compatibility give \(bZ=U_W\). The resulting form equals \(U_{\rm res}^TV\) for any \(DV=U_{\rm res}\), independently of the solution choice. The [targeted physical interface check](nonic-spectator-projected-check.json) covers this identity, both compatibility conditions, and nontrivial permutations.

## Rank implication

Use the [two-kernel Schur argument](nonic-mixed-coupling-higher-order.md#two-kernel-second-stage) on the physical pencil \(\left(\begin{smallmatrix}A&tG\\-tG^T&D\end{smallmatrix}\right)\). Eliminating old nondegenerate complements exposes the first-order alternating form built from \(T\), of rank \(2(1128)\). Eliminating that block leaves leading term \(t^2H_2+O(t^3)\) on \(K_AL_A\); first-order elimination does not alter this second coefficient. Therefore
\[
\operatorname{rank}M(t)\ge
40784+36736+2(1128)+696
=\boxed{80472}=42608+37864.
\]
The nonzero polynomial minor modulo \(251\) lifts to characteristic-zero existence. With no incoming degree-two space, raw nullity and \(H^{11}\) vanish generically. Whole-family and normalizer transport cover this orbit's 18 characters.

## Artifact

Both physical kernels, the partner minor factor and compact solves, G, U, T and its factor, \(L_A\), \(U_{\rm res}\), Z, and untouched H₂ remain under `../tmp/`, linked by certificate hashes.

| Artifact | SHA256 |
| --- | --- |
| T | `cdec7c90f9a8c242d99c11078a5a907ff60826992f76d65c8a2c7003b402dc15` |
| \(L_A\) | `ca1d0bd9da862727d593fc1ceba89cc1b70a277c9421e116c9ba95f12cd8c0f4` |
| \(U_{\rm res}\) | `e21beb5d839d79f0e958e15d4870dfbdde5ef40429ba465e9ba33c8d66ddafe3` |
| Z | `59a01baa69478802a01253ffde67744c252ea00fe93d257d49037d5db43cc4ea` |
| H₂ | `bf9d3a58ca44f64f579f2511431eb2b337f2670676379cfe12151ea59d862b61` |

| Production stage | Wall time | Peak resident memory |
| --- | ---: | ---: |
| Partner minor and kernel materialization | 17.17 s | 1.83 GiB |
| Literal cross construction | 0.20 s | Not recorded |
| First-order residual | 3.05 s | 0.68 GiB |
| Compatible second-order form | 3.41 s | 1.55 GiB |

All stages completed within 300 seconds, each dense array remained below 2 GiB, and closed predecessor certificates were preserved. This note required no numerical or interface-check rerun.
