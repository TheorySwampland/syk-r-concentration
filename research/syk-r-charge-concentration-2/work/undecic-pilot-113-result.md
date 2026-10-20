# Undecic pilot 113 result

The type-`113` physical symmetric block is nonsingular over \(\mathbb F_{251}\) for the exact archived coefficient:

\[
\operatorname{rank}B=16872,\qquad
\operatorname{rank}S=16258,\qquad
\operatorname{rank}Q=2(16872)+16258=50002.
\]

The wall nullity, incoming-domain dimension, and homology dimension are zero for this representative. The certified ordered physical full minor has determinant \(87\pmod{251}\). Canonical S and wall determinants remain unclaimed.

## Physical input

The calculation uses ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(1\) (zero based), and old-character pair `9352,14017`. The shapes are \(B:16872\times33130\), \(D:33130\times33130\), and \(S:16258\times16258\), with symmetric wall \(Q=\left(\begin{smallmatrix}0&B\\B^{\mathsf T}&D\end{smallmatrix}\right)\).

Both coefficient files were copied literally from the accepted 050 archive. The binary SHA256 is `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. Seed `202610200351211251` records historical provenance; no new random draw occurred.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 558,969,360 | 0 |
| \(B_PX=B_F\), in the saved solve order | 274,304,976 | 0 |
| Physical \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 264,322,564 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 264,322,564 | 0 |

All **1,361,919,464** comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. Complete B and S identities certify all 16872 and 16258 pivots respectively. The S factor is the retained original candidate factorization; aggregation performs no numerical replay.

## Ordered determinant

The independently checked ordered B pivot minor is \(126\); the ordered S full minor is \(97\). Thus

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{16872}126^2\cdot97
=63\cdot97
=87\pmod{251}.
\]

The complete unsorted row and column index arrays are in the [final S-factor certificate](undecic-pilot-113-S-factor-certificate.json), SHA256 `073ac4b0fc9c39f5c29c9ddb068b0d6f4ebed7b333a07100abedb93e5b4379b4`. The aggregate uses its certified ordered-minor fields. No principal-minor assumption or permutation parity calculation is made. The nonzero full-size ordered minor proves nonsingularity.

## Retained certificate

The [aggregate certificate](undecic-pilot-113-certificate.json) is 21,424 bytes, SHA256 `7574ea5cb921d92142c15ef2aa3c1d811719e4e9492e47aef208c6642222816b`. It binds the actual case, four complete gates and identities, nine numerical stages, ten outer terminals including preparation, initial disk evidence, campaign admission, frozen profile/build/source closure, both worklist versions, and both small archives.

| Gate | SHA256 |
| --- | --- |
| [B-certificate](undecic-pilot-113-B-certificate.json) | `e45477aab47d8773be3dc389571e89509a7df7dd56f9c533ad99fc2b585d12c5` |
| [X-certificate](undecic-pilot-113-X-certificate.json) | `3d88c9c583dad572efc33ab394bd351ba6d319a44444f67542cc26c9b38f963d` |
| [S-schur-certificate](undecic-pilot-113-S-schur-certificate.json) | `b6b61c7fa0fe70695fba3306cda33dce7a482d17b5a7bbc9d65a823d38efa8c7` |
| [S-factor-certificate](undecic-pilot-113-S-factor-certificate.json) | `073ac4b0fc9c39f5c29c9ddb068b0d6f4ebed7b333a07100abedb93e5b4379b4` |

The [input archive](undecic-pilot-113-input/archive.json), SHA256 `2d0fa063faaee40a76c93dbf094f5b0fd6af38a3f3582c8cc6af2f6d0a14d81b`, contains seven files totaling 2,531,904 bytes. The [small capture archive](undecic-pilot-113-S-capture/archive.json), SHA256 `eb6cd3ccd31fd562e5ac644a4a951363b25ab976d964a119ca30c03216a8a14e`, contains six files totaling 265,267 bytes. Original 113 inputs and raw artifacts remain retained. Aggregation read bounded reports and sources of at most 8 MiB each; it did not open or hash a large array or compressed object.

## Worklist correction

A case-label text replacement corrupted the inherited accepted-140 S-schur hash in [v1](undecic-pilot-113-runtime-worklist.json). This was caught before any 113 launch; v1 remains preserved and was never executed. [V2](undecic-pilot-113-runtime-worklist-v2.json), SHA256 `ddf72a5e85e557c7026d99bacc70752aa9d26fa0347ef39c179343f4396dacc7`, repaired exactly `accepted_140_gate_pin.S-schur.sha256` from `5a211383455fe7db9dd36f035d1e865019827467e241e6f84fe853ce7cf9abff` to `5a203283455fe7db9dd36f035d1e865019827467e241e6f84fe853ce7cf9abff`; every other field was unchanged.

All 11 referenced source/JSON pins passed direct bounded hash and length checks. The literal binary pin was checked through the frozen profile, directly hashed archive and manifest, and actual file length, without reopening binary content. New root authorization bound v2; the initial disk record and all ten outer terminals record that exact v2 hash. Both worklists are retained in the exact runtime file list.

## Resource

Preparation and each numerical stage passed separately under 300-second and aggregate 8-GiB RSS limits, with a 3-GiB single-array cap. Initial free space was 37,930,139,648 bytes, exceeding the 28,311,879,932-byte guard; fresh guards applied at each stage.

| Independent native check | Native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B-factor-identity | 87.980 | 2,437,988,352 |
| X-identity | 5.948 | 1,293,828,096 |
| S-schur-identity | 59.334 | 2,667,970,560 |
| S-factor-identity | 40.601 | 2,298,265,600 |

The maximum observed native peak was 4,103,667,712 bytes. All ten outer terminals and four complete independent identities passed once. The retained [idle audit](undecic-pilot-113-runtime-idle-audit.json) records no surviving descendant from the completed launch chain.

## Scope

Eight representative blocks are closed for the shared coefficient: `050`, `221`, `140`, `230`, `122`, `131`, `032`, and `113`. The four types `023`, `041`, `014`, and `005`, and the whole undecic theorem, remain open. No 113 copy plan or later-case work is authorized by this result.
