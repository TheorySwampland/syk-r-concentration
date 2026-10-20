# Mixed second-order certificate

**Validation hold.** Numerical rank conclusions in this record are provisional following the [exact factorization inconsistency](nonic-mixed-101-minor-diagnostic-result.md) in the shared backend. The historical values are preserved; the [current ledger](nonic-mixed-grading-ledger.json) suspends their acceptance pending diagnosis and repair. This does not assert that every reported value is false.

The mixed orbit \((00,b=1)\) has generically \(H^{11}=0\). This is one new orbit of six characters in the rank-ten quotient by \(v=(1,1,0,0,1)\), encoded \(1033\). The certificate is an actual coefficient deformation, not a matrix with independently chosen entries. The complete mixed family remains unresolved; this new result is pending independent review.

The [production certificate](nonic-mixed-second-order-coupling.json) gives
\[
\boxed{\operatorname{rank}_{\mathbb F_{251}}H_2=442},
\qquad H_2\in\mathbb F_{251}^{452\times452}.
\]
Its stored ordered \(442\times442\) minor has determinant
\[
\boxed{202\pmod{251}}.
\]
The certificate preserves the complete row and column index lists, upper diagonal, input hashes, and raw H₂ before destructive factorization.

## Actual coefficient

The old coefficient \(C_0\) is unchanged from the completed finite-character batch: seed `202610213111485251`, prime \(251\), and the full \(11\,485\)-dimensional old charge-zero nine-form space. The two old wall blocks are the literal saved characters \(64\) and \(1097\), in one common original coordinate system.

The new perturbation \(\gamma\) uses all \(8568\) permitted old charge-\(1033\) nine-supports, with one fixed seed `202610201033452442`; \(8544\) coefficients are nonzero. There was no seed retry. The [preparation manifest](nonic-mixed-second-order-manifest.json) records both coefficient files and all original and combined physical bases. The [cross-stream record](nonic-mixed-second-order-cross.json) contains \(2\,559\,476\) actual nonzero entries of
\[
G_{ij}=\operatorname{top}(e_i\wedge\gamma\wedge e_j),
\qquad G\in\mathbb F_{251}^{39206\times39124}.
\]

## Rank implication

Write the merged physical wall for \(C_0+t\gamma\) as
\[
M(t)=
\begin{pmatrix}
A&tG\\
-tG^T&D
\end{pmatrix},
\]
where the completed old evidence gives
\[
\dim A=39206,\quad \operatorname{rank}A=38754,
\qquad
\dim D=\operatorname{rank}D=39124.
\]
The [kernel recovery record](nonic-mixed-second-order-kernel.json) produces an exact physical basis \(K\in\mathbb F_{251}^{39206\times452}\) for \(\ker A\), using the old star factors, solved X, sparse D stream, and the already certified rank-\(10538\) Schur minor. Original W and U basis orders are restored.

Since \(D\) is invertible,
\[
\operatorname{rank}M(t)
=39124+\operatorname{rank}\!\left(A+t^2GD^{-1}G^T\right).
\]
Eliminating a nondegenerate complement of \(\ker A\), the remaining matrix has leading term
\[
t^2H_2+O(t^4),
\qquad H_2=K^TGD^{-1}G^TK.
\]
The nonzero \(442\)-minor therefore proves, over \(\mathbb F_{251}(t)\),
\[
\operatorname{rank}M(t)
\ge 39124+38754+442
=\boxed{78320}.
\]
The merged dimension is \(78330\), so its raw nullity is at most \(10\). A nonzero polynomial minor modulo \(251\) remains a nonzero integer polynomial after lifting the two coefficient vectors. Thus the bound supplies characteristic-zero existence and a nonempty rank-open subset of the actual quotient-invariant coefficient family; no special nonzero numerical value of \(t\) is asserted.

The ten literal incoming vectors \(V=C_0\wedge E^2_{64}\) were constructed in the saved physical basis. The new production check certifies
\[
\operatorname{rank}V=10,\qquad V=KC_{\rm in},\qquad H_2C_{\rm in}=0.
\]
Their complete kernel coordinates and an ordered rank-ten minor are retained in the production certificate. Independently, the exact boundary identity makes these ten vectors a constant kernel of the effective Schur matrix. On the incoming-injection open set, raw nullity \(10\) therefore gives \(H^{11}=0\). Normalizer transport extends the conclusion to the six characters of this one mixed orbit.

## One-solve construction

The old spectator block is
\[
D=\begin{pmatrix}0&b\\-b^T&0\end{pmatrix},
\qquad b\in\mathbb F_{251}^{19562\times19562}.
\]
The [new factor record](nonic-mixed-second-order-factor.json) materializes the solve factors of this already certified full-rank matrix; its ordered determinant is \(148\pmod{251}\). It does not replace or modify the old closed certificate.

After streaming
\[
U=G^TK=\binom{U_W}{U_U},
\]
the calculation uses only
\[
Z=b^{-1}U_W,\qquad H_2=U_U^TZ-Z^TU_U.
\]
The [new physical integration check](nonic-mixed-second-order-check.json) passed on two literal nine-coordinate cubic fixtures. It exercised zero and positive Schur rank, both row and column permutations, exact kernel lifting, incoming identities, and entrywise agreement of U, Z, and H₂ with direct finite-field calculations. No unchanged old fixture was rerun.

## Retained artifact

All raw files are under `../tmp/`; source, basis, coefficient, certificate, and permutation hashes are linked in the JSON records.

| Artifact | Shape | SHA256 |
| --- | --- | --- |
| `nonic-mixed-second-order-kernel.f32` | \(39206\times452\) | `18d641b6707b6d3da1a25f4f42ed2069e53b26860529445c7d2e749a37876244` |
| `nonic-mixed-second-order-U.f32` | \(39124\times452\) | `b3d98bf0e6dd57a654041b6b523ad595863d3c35500fd9da8b17c70548932f5b` |
| `nonic-mixed-second-order-Z.f32` | \(19562\times452\) | `7c047ce14ace38a98490a5b21ad22dc731a0c5e1f9a4ee4fcd82ecbb48fba92b` |
| `nonic-mixed-second-order-H2.f32` | \(452\times452\) | `1aa1dd176849c7d6e95a81942a102d598cb9ca853398d849cdbe491713d26afd` |

The reconstructed \(10538\times10538\) old Schur-minor factor and the \(19562\times19562\) partner B factor are also retained, including both permutation representations. Their sizes are \(444\,197\,776\) and \(1\,530\,687\,376\) bytes. The old Schur minor determinant is \(177\pmod{251}\).

| Production stage | Wall time | Peak resident memory |
| --- | ---: | ---: |
| Old kernel recovery | 7.38 s | 1.99 GiB |
| Necessary partner factor materialization | 16.94 s | 1.85 GiB |
| Literal sparse cross construction | 0.72 s | No dense array |
| Second-order form and certificate | 2.96 s | 1.60 GiB |

Every numerical stage finished within its \(300\)-second limit, with one process active at a time. Every individual array was below \(2\) GiB, and every old closed certificate remained unchanged. No heavy process remains live. Further mixed work is described separately in the [algorithm plan](nonic-mixed-rank-plan.md).
