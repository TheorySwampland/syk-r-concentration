# Undecic pilot 221 result

The physical symmetric block of type `221`, using the exact archived type-050 coefficient, is nonsingular over \(\mathbb F_{251}\):

\[
\operatorname{rank}B=16227,\qquad
\operatorname{rank}S=15576,\qquad
\operatorname{rank}Q=48030,\qquad
\dim\ker Q=0.
\]

Its determinant is \(46\bmod251\). No new coefficient was sampled. Types `050` and `221` now have accepted representative-block certificates for the same literal coefficient; the other ten canonical types and the whole undecic statement remain open.

## Physical input

The fixed parameters are ambient dimension 35, source degree 12, coefficient degree 11, coordinate 1 (zero based), prime 251, and old-character pair `8768,12297`. The physical wall is

\[
Q=\begin{pmatrix}0&B\\B^{\mathsf T}&D\end{pmatrix},
\quad B\in\mathbb F_{251}^{16227\times31803},
\quad D\in\mathbb F_{251}^{31803\times31803}.
\]

The literal coefficient binary has SHA256 `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`, identical to the archived 050 input. Its 23,320 records include 97 zeros. The seed `202610200351211251` is historical provenance. The new preparation copied both literal coefficient files byte for byte and enumerated only the selected degree-twelve source bases.

The B constructor emitted 1,460,408 nonzero triplets; D emitted 1,395,828, including both symmetric entries. Both constructors reported zero entries outside the requested row basis. Their respective binary hashes are `6726e319177d62b170069f31c8c848ea766d0a1e24eaabc8aefd7b392949fb2f` and `273969605c8ac0a950cd4bd4e2c0f6627aa58f7e6ed22f195ce2cd9e9bc58b2e`.

## Complete identity

Each candidate was accepted only after the corresponding full independent comparison:

| Identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 516,067,281 | 0 |
| \(B_PX=B_F\), in the actual saved solve order | 252,751,752 | 0 |
| \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 242,611,776 | 0 |
| Permuted saved S equals its captured \(LU\) | 242,611,776 | 0 |

The notation \(N_{[P,F],:}\) means row gathering by the physical column order, with pivots followed by free columns. The X and Schur gates use that order from the actual saved solve. The physical Schur gate also verifies D symmetry, closure and the bound input hashes.

All 1,254,042,585 comparisons are deterministic. The checkers use no FFLAS or FFPACK: sparse products use signed integers, and dense products use canonical binary64 integers with proved dot bounds below \(2^{53}\). The largest bound is 1,014,187,500. The final dense factor check uses identity selectors and checks the complete saved S, rather than a selected minor.

The independent B factor check verifies 16,227 nonzero U pivots and ordered pivot-minor determinant 90. Thus N is a complete 15,576-column kernel basis. The independent S factor check verifies 15,576 nonzero U pivots and determinant 51 in the saved S order. Consequently

\[
\operatorname{rank}Q=2(16227)+15576=48030.
\]

The odd row dimension contributes a minus sign:

\[
\det Q=(-1)^{16227}\det(B_P)^2\det S
=-90^2\cdot51
=183\cdot51
=46\pmod{251}.
\]

The saved S has 15,067 nonzero diagonal entries. Its certification uses the symmetric Schur identity. The S factor was retained during the single original candidate factorization and was not recomputed for certification.

## Retained certificate

The [aggregate certificate](undecic-pilot-221-certificate.json) has SHA256 `a5a0ff3dd431333c7399b10467b5a3a6a8e566647b1179d858bd64a52b08e653`. It aggregates the already accepted reports and their references without rerunning a numerical stage.

| Retained record | SHA256 |
| --- | --- |
| [B acceptance](undecic-pilot-221-B-certificate.json) | `54783821bf9ee14a5553427707dfc8355f3d4c69609a33fc52ba6a87e4bd3420` |
| [Complete B identity](undecic-pilot-221-B-factor-identity.json) | `81dd158e4dfe3fc7238225a74fc990b28d83df17bee879d97b8e696700d1f0d3` |
| [X acceptance](undecic-pilot-221-X-certificate.json) | `1828149250cf456679db76d9da5d51e7cb9bef1d995f1e86a0cb1fcb8b636bef` |
| [Complete X identity](undecic-pilot-221-X-identity.json) | `aa45b231cefd33491a8d4ddb5cfdd6c4531273e770d2e89eb10e9531590fd225` |
| [Physical Schur acceptance](undecic-pilot-221-S-schur-certificate.json) | `a41abb509c5530e596df157f0ff5188f4d6e80c3b926881124f52feaa0e47d07` |
| [Complete physical Schur identity](undecic-pilot-221-S-schur-identity.json) | `abbc73528fe93bc4da5c83eb8823d8e75783817f8bef11d7feb88b267f01ad5a` |
| [S factor and wall acceptance](undecic-pilot-221-S-factor-certificate.json) | `8f3d87c4369b604e311baeec9b232c821bf051253a8fa073bfa591891a24bf1d` |
| [Complete S factor identity](undecic-pilot-221-S-factor-identity.json) | `e82f38653e51588939e3fb93ee55f6cfd6381616d70949aa667135eae649d498` |

The common [build receipt](undecic-pilot-221-build.json), SHA256 `41bcb754cf99ca3b36025965b4b3ae73a69f8b911dc26f5ae79cbc7129cd66b8`, contains the shared source and toolchain evidence. Stage records refer to this immutable receipt and their predecessors by path and hash.

The [literal input archive](undecic-pilot-221-input/archive.json), SHA256 `8510dbfaf851fcb24d75d1d9854e29abc48a1c224f6e87e51cd51131d54dde76`, retains six byte-identical files totaling 2,496,927 bytes. The [small Schur capture archive](undecic-pilot-221-S-capture/archive.json), SHA256 `c57afb5347f4b905e8d74a4c6a4fc5db47900e95169210ba9fc9226c421a978c`, retains the capture metadata and all four raw/order permutation arrays, totaling 251,163 bytes. Both archives preserve original paths and digests; original inputs remain unchanged.

Large raw artifacts remain under `tmp/undecic-pilot-221`. S has SHA256 `49e099b3a19357ea2d1ea7b116f5bcc84f74d526d6467e334a4cfbbf55c7c04d`; its captured factor has SHA256 `a10cf32a889ea85716c29d328d955f0f49d9f5d922ec688b3b7d1434453d07a8`. Each complete residual stream is empty. Archiving and aggregation did not read, rehash or copy a large matrix or factor.

## Resource

All stages ran sequentially under the existing limits: 300 seconds per numerical stage, 8 GiB resident memory and 3 GiB per array. Every independent gate passed once.

| Independent native check | Total native time, seconds | Peak resident bytes |
| --- | ---: | ---: |
| B factor | 95.288 | 2,257,584,128 |
| X identity | 7.524 | 1,202,225,152 |
| Physical Schur identity | 60.732 | 2,480,685,056 |
| S factor | 43.773 | 2,120,925,184 |

The largest observed native peak was 3,678,552,064 bytes during Schur construction and capture. The actual B and S candidate factor times were 19.996 and 10.088 seconds. The earlier resource table remains a prediction record; these are the measured results. No additional undecic case, resampling, prime change, retry, refactor, deletion, movement or compression was performed to obtain this certificate.
