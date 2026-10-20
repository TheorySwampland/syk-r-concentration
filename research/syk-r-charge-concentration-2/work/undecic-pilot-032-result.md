# Undecic pilot 032 result

The type-`032` physical symmetric block is nonsingular over \(\mathbb F_{251}\) for the exact archived coefficient:

\[
\operatorname{rank}B=16652,\qquad
\operatorname{rank}S=16379,\qquad
\operatorname{rank}Q=2(16652)+16379=49683.
\]

The wall nullity, incoming-domain dimension, and homology dimension are zero for this representative. The certified ordered physical full minor has determinant \(73\pmod{251}\). Canonical S and wall determinants remain unclaimed.

## Physical input

The calculation uses ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(1\) (zero based), and old-character pair `9289,13824`. The shapes are \(B:16652\times33031\), \(D:33031\times33031\), and \(S:16379\times16379\), with symmetric wall \(Q=\left(\begin{smallmatrix}0&B\\B^{\mathsf T}&D\end{smallmatrix}\right)\).

Both coefficient files were copied literally from the accepted 050 archive. The binary SHA256 is `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. Seed `202610200351211251` records historical provenance; no new random draw occurred.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 550,032,212 | 0 |
| \(B_PX=B_F\), in the saved solve order | 272,743,108 | 0 |
| Physical \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 268,271,641 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 268,271,641 | 0 |

All **1,359,318,602** comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. Complete B and S identities certify all 16652 and 16379 pivots respectively. The S factor is the retained original candidate factorization; aggregation performs no numerical replay.

## Ordered determinant

The independently checked ordered B pivot minor is \(27\); the ordered S full minor is \(112\). Thus

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{16652}27^2\cdot112
=227\cdot112
=73\pmod{251}.
\]

The complete unsorted row and column index arrays are in the [final S-factor certificate](undecic-pilot-032-S-factor-certificate.json), SHA256 `cbcfc18181e9b2daf13cd34b42cb2f2f696010fb15e0e9795cca9fdf7f706080`. The aggregate uses its `certified_S_ordered_minor` and `certified_physical_wall_ordered_minor` fields. No principal-minor assumption or permutation parity calculation is made. The nonzero full-size ordered minor proves nonsingularity.

## Retained certificate

The [aggregate certificate](undecic-pilot-032-certificate.json) is 19,232 bytes, SHA256 `7db6e2f8b15a70790bf94b55db795453675164bde87a30a21ae12ca03ddc11d7`. It binds the actual case, four complete gates and identities, nine numerical stages, ten outer terminals including preparation, initial disk evidence, campaign admission, frozen profile/build/source closure, and both small archives.

| Gate | SHA256 |
| --- | --- |
| [B-certificate](undecic-pilot-032-B-certificate.json) | `a8e823a57b83db79d72569524b57aff999ba324fdb14a7f0f92693e48c6e3cc6` |
| [X-certificate](undecic-pilot-032-X-certificate.json) | `456445c3ddc6d66ea91d12ac66a9352cc1aa3d20f4a1196c4074586047c18b98` |
| [S-schur-certificate](undecic-pilot-032-S-schur-certificate.json) | `f0b3393da458930265a050b28581b9d795343a59f688f53d2f979c51e2537eb8` |
| [S-factor-certificate](undecic-pilot-032-S-factor-certificate.json) | `cbcfc18181e9b2daf13cd34b42cb2f2f696010fb15e0e9795cca9fdf7f706080` |

The [input archive](undecic-pilot-032-input/archive.json), SHA256 `f32d8bd891cf53fcc36e6694367d35a47b65912a112cf6f0c8f3c88e6d7355bb`, contains seven files totaling 2,526,799 bytes. The [small capture archive](undecic-pilot-032-S-capture/archive.json), SHA256 `a9e46fca88501a6de6edc1fbf8de5a1ca81c2b1520a8232de66bc405e12c57de`, contains six files totaling 267,203 bytes. Original inputs and raw artifacts remain retained. Aggregation read JSON reports of at most 8 MiB each and did not open or hash a large array or compressed object.

## Resource

Preparation and each numerical stage passed separately under 300-second and aggregate 8-GiB RSS limits, with a 3-GiB single-array cap. Initial free space was 35,295,166,464 bytes, exceeding the 28,213,975,944-byte guard; fresh guards applied at each stage.

| Independent native check | Native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B-factor-identity | 87.064 | 2,400,092,160 |
| X-identity | 5.947 | 1,286,291,456 |
| S-schur-identity | 60.834 | 2,675,343,360 |
| S-factor-identity | 42.416 | 2,331,148,288 |

The maximum observed native peak was 4,103,913,472 bytes. All ten outer terminals and four complete independent identities passed once.

## Scope

Seven representative blocks are closed for the shared coefficient: `050`, `221`, `140`, `230`, `122`, `131`, and `032`. The five types `113`, `023`, `041`, `014`, and `005`, and the whole undecic theorem, remain open. This result authorizes no further numerical, archive, or retirement operation.
