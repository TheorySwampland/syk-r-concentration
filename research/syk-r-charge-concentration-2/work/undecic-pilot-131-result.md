# Undecic pilot 131 result

The type-`131` physical symmetric block is nonsingular over \(\mathbb F_{251}\) for the exact archived coefficient:

\[
\operatorname{rank}B=16292,\qquad
\operatorname{rank}S=15950,\qquad
\operatorname{rank}Q=2(16292)+15950=48534.
\]

The wall nullity and incoming-domain dimension are both zero, giving homology dimension zero for this representative. The ordered physical full minor has determinant \(123\bmod251\), in exactly the recorded row and column orders. This aggregation makes no canonical-basis determinant claim.

## Physical input

The calculation uses ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(8\) (zero based), prime \(251\), and old-character pair `8776,12289`. Here \(B\) has shape \(16292\times32242\), \(D\) has shape \(32242\times32242\), and the symmetric wall is \(Q=\left(\begin{smallmatrix}0&B\\B^{\mathsf T}&D\end{smallmatrix}\right)\).

Both coefficient files were copied literally from the accepted 050 archive. The binary SHA256 remains `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. Seed `202610200351211251` is historical provenance; no new random draw occurred.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 525,286,664 | 0 |
| \(B_PX=B_F\), in the actual saved solve order | 259,857,400 | 0 |
| Physical \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 254,402,500 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 254,402,500 | 0 |

All **1,293,949,064** comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. The full B identity certifies all 16292 pivots, and the final complete S identity certifies all 15950 pivots. The saved Schur factor came from the original candidate factorization; this aggregation performed no refactorization or numerical replay.

## Ordered determinant

The independently checked ordered B pivot minor has determinant \(237\), and the ordered S full minor has determinant \(194\). Therefore

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{16292}237^2\cdot194
=196\cdot194
=123\pmod{251}.
\]

The complete row and column index arrays are retained in the [final S-factor certificate](undecic-pilot-131-S-factor-certificate.json), SHA256 `ce620f2729d2e1db595bc6cc1ecd6be35cf5dc550370b1404e10f1329c8cdb23`. The selected orders are preserved without sorting or a principal-minor assumption. No permutation parity is computed here: canonical S and wall determinant fields in the aggregate are explicitly null. The nonzero full-size ordered minor proves nonsingularity.

## Retained certificate

The [aggregate certificate](undecic-pilot-131-certificate.json) is 19,227 bytes, SHA256 `2ffd4473a3d1ab82b848371e0a5f00e7dc5cf64915a707e395eef0a62e1b8d6b`. It binds the actual case, all four complete gates and native identities, nine numerical stage records, ten outer terminal records including preparation, initial disk evidence, campaign admission, profile/build/source closure, and both small archives.

| Gate | SHA256 |
| --- | --- |
| [B-certificate](undecic-pilot-131-B-certificate.json) | `4f20a33cc347c1cbe2866feef1948ff7fc8d1ee675aaf6827d0864b3b4f5de78` |
| [X-certificate](undecic-pilot-131-X-certificate.json) | `9a8df988fb431d56b95cc9bd33bd88aa77753ec357549214c95297790f43922d` |
| [S-schur-certificate](undecic-pilot-131-S-schur-certificate.json) | `2d01e174703568f493e5f23c6fc0bac68f5e759dff4bf9e206ee6ac481174fad` |
| [S-factor-certificate](undecic-pilot-131-S-factor-certificate.json) | `ce620f2729d2e1db595bc6cc1ecd6be35cf5dc550370b1404e10f1329c8cdb23` |

The [shared build-v2 receipt](undecic-campaign-build-v2.json) remains SHA256 `c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271`; the [fixed profile](undecic-campaign-profile.json) remains SHA256 `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648`.

The [input archive](undecic-pilot-131-input/archive.json), SHA256 `bbbae730c0eecbccf894740d3e51fd947cb4cffee7eaf7013cdb8378412752a8`, contains seven files totaling 2,508,415 bytes. The [small capture archive](undecic-pilot-131-S-capture/archive.json), SHA256 `b4ce8861081014d9353e9f659fd781f21535e8c9f57e503fc897b7e869c9a230`, contains six files totaling 260,339 bytes. Original 131 inputs and raw artifacts remain retained. This aggregation read bounded JSON reports of at most 8 MiB each; it did not read or hash a large array or compressed object.

## Resource

Preparation and each numerical stage passed separately under 300-second and aggregate 8-GiB RSS limits, with a 3-GiB single-array cap. Initial free space was 42,104,434,688 bytes, above the 27,705,674,572-byte guard. Each numerical stage applied its own fresh storage guard.

| Independent native check | Native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B-factor-identity | 82.687 | 2,294,677,504 |
| X-identity | 5.789 | 1,231,536,128 |
| S-schur-identity | 56.670 | 2,557,575,168 |
| S-factor-identity | 38.501 | 2,215,755,776 |

The maximum observed native peak was 3,899,817,984 bytes. All ten outer terminals and all four complete independent identities passed once.

## Scope

Six representative blocks are closed for the shared coefficient: `050`, `221`, `140`, `230`, `122`, and `131`. The six types `032`, `113`, `023`, `041`, `014`, and `005`, and the whole undecic theorem, remain open. This result authorizes no further numerical, archive, or retirement operation.
