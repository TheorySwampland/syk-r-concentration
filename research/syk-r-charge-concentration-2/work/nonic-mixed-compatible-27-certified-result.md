# Compatible χ27 result

The new \((1O,b=0)\) calculation proves the generic bound \(h^{11}=0\) for this weight-12 orbit. It uses the certified \(744\)-column old χ101 kernel and the certified one-column χ27 kernel over \(\mathbb F_{251}\). The exact second-order rank is \(742\), established by the complete physical and factor-identity checks below. The [aggregate certificate](nonic-mixed-compatible-27-restoration.json), SHA-256 `96b72eeb7223fc33d3d8fdc43835801e75600a93204780a2e5c69b92f49a9a40`, binds the new chain.

## Physical input

The [preparation manifest](nonic-mixed-compatible-27-certified-manifest.json) binds the unchanged \(C_0\), the reused transported \(\gamma_{1050}\), original W-then-U basis orders, the [complete old χ101 kernel](nonic-mixed-compatible-27-row-kernel.json), the [χ27 wall restoration](nonic-chi27-wall-restoration.json), and the [direct physical K27 certificate](nonic-retained-star-kernel-27-report.json). The original transport and generic-rank mapping are reused from the [compatible preparation](nonic-mixed-compatible-27-manifest.json); its historical \(714\)-column numerical budget is not used.

\[
\dim A_{101}=35604,\quad \operatorname{rank}A_{101}=34860,\quad
\dim A_{27}=42555,\quad \operatorname{rank}A_{27}=42554.
\]

Thus the merged dimension is \(78159\), the old wall rank is \(77414\), and the initial raw kernel dimension is \(745=744+1\). The accepted actual incoming certificates have ranks [two](nonic-mixed-incoming-101.json) and [one](nonic-mixed-incoming-27.json).

## Certificate

| Stage | Closed evidence | Result |
| --- | --- | --- |
| Physical cross block | [Cross report](nonic-mixed-compatible-27-certified-cross-report.json) | New \(35604\times42555\) G, 2,736,799 sparse records |
| Exact projection | [Project report](nonic-mixed-compatible-27-certified-project-report.json) | \(U=G^{\mathsf T}K_{101}\), \(T=U^{\mathsf T}K_{27}\); all 744 entries of T are zero |
| Retained solve | [Solve report](nonic-mixed-compatible-27-certified-solve-report.json) | Saved physical \(V\), z and projected RHS; no wall or Schur factorization |
| Full physical identity | [Verify report](nonic-mixed-compatible-27-certified-verify-report.json) | All \(31660920\) entries of \(A_{27}V-U\) are zero; all \(553536\) entries of \(H_2=U^{\mathsf T}V\) computed, and H2 is alternating |
| Exact H2 rank | [Adoption report](nonic-mixed-compatible-27-rank-adoption-report.json), with [full integer oracle](nonic-mixed-compatible-27-rank-adoption-residual.json) | All \(553536\) entries of the saved \(744\times744\) factor identity have zero residual; 742 nonzero U pivots prove exact rank 742; ordered pivot-minor determinant \(10\pmod{251}\) |

For the certified terminal rank \(q=\operatorname{rank}H_2=742\), the accepted second-order reduction gives the generic bounds
\[
\operatorname{rank}A_{\mathrm{mixed}}\ge77414+742=78156,\qquad
\dim\ker A_{\mathrm{mixed}}\le78159-78156=3,
\]
\[
h^{11}_{(1O,b=0)}\le3-(2+1)=0,\qquad
\text{weighted contribution}=12\cdot0=0.
\]
The previous finite-field nonzero-minor lifting, whole-family transport and generic open-set argument are reused. The generic bound does not assert an exact nullity at a particular scalar parameter.

## Adoption

The original wrapper saved its [candidate factor](nonic-mixed-compatible-27-certified-rank-factor-native.json), then stopped before the full oracle when recursive metadata inspection tried to resolve null paths for implicit identity source selectors. The [new adoption adapter](nonic-mixed-compatible-27-rank-adopt.py) authenticated the accepted physical-form report, the saved H2/factor/mathematical P/Q bytes, and both implicit identity selector hashes. It then ran only the frozen independent dense oracle once, without recomputing the factor. The exact rank and its parity/upper-bound consistency were accepted only after that full check passed. The original wrapper, saved candidate and failed-launch evidence remain preserved.

## Execution

The sole numerical operator ran the new stages sequentially. Cross, project, solve and verify took approximately \(0.79\), \(2.33\), \(9.41\) and \(2.58\) seconds of native wall time; the adoption stage took \(0.58\) seconds including its final checks. The largest sampled resident memory was \(3307634688\) bytes during the retained solve. Each numerical stage used a 300-second limit, resident memory below 8 GiB and each array below 3 GiB. After the original rank-stage metadata failure, the authorized adoption used its own 300-second budget.

This note aggregates the closed reports without launching another numerical job. The frozen wrapper and native sources, historical K714 records, incoming proofs and old ledger remain unchanged.
