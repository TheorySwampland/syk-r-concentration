# Undecic pilot 050 result

The fixed physical symmetric block of type `050` is nonsingular over \(\mathbb F_{251}\):

\[
\operatorname{rank} B=14220,\qquad
\operatorname{rank} S=13145,\qquad
\operatorname{rank} Q=41585,\qquad
\dim\ker Q=0.
\]

Its determinant is \(128\bmod251\). This result certifies one representative block for one literal coefficient. It does not certify the remaining eleven canonical types or the whole undecic statement.

## Parameter

The ambient dimension is 35, source degree 12, coefficient degree 11, coordinate 1 (zero based), prime 251, and seed `202610200351211251`. The wall has the physical form

\[
Q=\begin{pmatrix}0&B\\ B^{\mathsf T}&D\end{pmatrix},
\quad B\in\mathbb F_{251}^{14220\times27365},
\quad D\in\mathbb F_{251}^{27365\times27365}.
\]

The [archived literal coefficient](undecic-pilot-050-input/coefficient.bin) has SHA256 `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`; its 23,320 records include zero coefficients. The physical B and D constructors used the same coefficient and literal bases, with zero entries outside the requested row basis. B has 1,068,395 nonzero triplets; D has 1,001,344 and emits both symmetric entries.

## Complete identity

The safe factorization and Schur construction supplied candidates. Separate checkers then verified four complete identities against the saved physical inputs:

| Identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 389,130,300 | 0 |
| \(B_PX=B_F\), in the actual saved solve order | 186,921,900 | 0 |
| \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 172,791,025 | 0 |
| Permuted saved S equals its captured \(LU\) | 172,791,025 | 0 |

Here \(N_{[P,F],:}=[-X;I]\) denotes row gathering by the complete physical column order, with the pivot rows followed by the free rows. The X check uses this order from the actual solve. The physical Schur check establishes D symmetry and closure and binds S to the same X, D and order.

Together the four checks cover 921,634,250 entries. They are deterministic and use no FFLAS or FFPACK. Sparse products use signed integer arithmetic; dense checker products use canonical binary64 integers with proved dot bounds below \(2^{53}\). The largest bound actually used by these checks is 888,750,000. The S factor check uses identity selectors and all 172,791,025 source entries; it is not a selected-minor check.

The independent B check verifies 14,220 nonzero U pivots and ordered pivot-minor determinant 2. Thus the 13,145 columns of N are a complete kernel basis. The independent S factor check verifies 13,145 nonzero U pivots and determinant 32 in the original saved S order. The symmetric block identity therefore gives

\[
\operatorname{rank}Q=2(14220)+13145=41585,
\qquad
\det Q=(-1)^{14220}\det(B_P)^2\det S
=2^2\cdot32=128\pmod{251}.
\]

The saved S has 12,977 nonzero diagonal entries. Its certification uses the symmetric identity and makes no alternating-matrix parity assumption.

## Retained certificate

The [aggregate certificate](undecic-pilot-050-certificate.json) records the accepted rank, determinant, scope and immutable references. Its SHA256 is `615d3b72ce72ff551e11bf1ed8b84cf35defed3845e62e5770f141684cf3507b`. It aggregates existing accepted reports and does not run another numerical check.

| Retained record | SHA256 |
| --- | --- |
| [B acceptance](undecic-pilot-050-B-certificate.json) | `6b1229a1e99f6fdfb036ca99f084ee8f65cee0e53e939fe8e5b6ab71775d4374` |
| [Complete B identity](undecic-pilot-050-B-factor-identity.json) | `4d0c2d7693cc4a83eda71346da9bd991add83d702a721a8049c1667bb921eedc` |
| [X acceptance](undecic-pilot-050-X-certificate.json) | `bbe05e62382ace9734e073fbbee5c3756035fcc5f500c23ed34db2e7549d6ebf` |
| [Complete X identity](undecic-pilot-050-X-identity.json) | `7cdbc0fa2dc803a9873bafeb9055112be3bb53dbf24c28280e8c3b8e199a0ce3` |
| [Physical Schur acceptance](undecic-pilot-050-S-schur-certificate.json) | `c2046e3ccda96a6ef2064738e5b91150ec7993c0f883cdb3a5deb3a42b1f6378` |
| [Complete physical Schur identity](undecic-pilot-050-S-schur-identity.json) | `fe75fa3d9889e4bc855da3e85c85bcfca2ab33d6ff0828d5d7ea90e90545c6cb` |
| [S factor and wall acceptance](undecic-pilot-050-S-factor-certificate.json) | `2a93e4597c11c923a94180bb6174968896041c56b22c0e3f972bf19bb4ee70b3` |
| [Complete S factor identity](undecic-pilot-050-S-factor-identity.json) | `d8c4b1de53bd3dfe98c3a99e168c98395adb2b9bd25edddb83aae3622bf7a2d5` |

Raw matrix, factor and permutation artifacts remain under the unit's `tmp/undecic-pilot-050` prefix. The immutable reports bind their paths, formats and hashes, including S hash `f38e5b9c38e7813c92c40eb3a8490463e7eac6461bb42a32243208fd5e93561c` and captured S factor hash `3f305a17abbfd11a319f28a022f879378ef6038362e6113144c641585367f6be`. Each independent residual stream is empty. The Schur factor was captured during the single original candidate factorization; certification did not refactor S.

The small capture metadata and all four raw/order permutation arrays also have byte-identical copies in [the durable capture archive](undecic-pilot-050-S-capture/archive.json). The archive retains 212,267 bytes and records each original path, byte count and digest; its manifest SHA256 is `ec598137e7dd04cc171b7b50c6d031b472f95409c6286ae050f601604e8dbaad`. Original files remain unchanged. The large factor was neither copied nor rehashed during archiving.

## Resource

All numerical stages ran sequentially with a 300-second stage limit, 8-GiB resident-memory cap and 3-GiB single-array cap.

| Independent native check | Total native time, seconds | Peak resident bytes |
| --- | ---: | ---: |
| B factor | 55.148 | 1,726,611,456 |
| X identity | 4.137 | 914,227,200 |
| Physical Schur identity | 36.629 | 1,869,070,336 |
| S factor | 22.555 | 1,534,164,992 |

The largest observed native peak among the pilot's factor, solve, Schur and independent-check stages was 2,764,947,456 bytes during Schur construction and capture. All four independent gates passed once. The existing 050 source and generated certificates were preserved unchanged when this result and its aggregate were written.
