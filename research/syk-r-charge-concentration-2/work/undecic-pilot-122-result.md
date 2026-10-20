# Undecic pilot 122 result

The type-`122` physical symmetric block is nonsingular over \(\mathbb F_{251}\) for the exact archived coefficient:

\[
\operatorname{rank}B=16434,\qquad
\operatorname{rank}S=16148,\qquad
\operatorname{rank}Q=2(16434)+16148=49016.
\]

The wall nullity and incoming-domain dimension are both zero, giving homology dimension zero for this representative. The retained ordered physical full minor has determinant \(91\bmod251\). This determinant uses the exact recorded row and column orders; no canonical-basis determinant is asserted.

## Physical input

The shared campaign used ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(8\) (zero based), prime \(251\), and old-character pair `9288,13825`. Its block dimensions are

\[
Q=\begin{pmatrix}0&B\\B^{\mathsf T}&D\end{pmatrix},
\qquad B\in\mathbb F_{251}^{16434\times32582},
\qquad D\in\mathbb F_{251}^{32582\times32582}.
\]

Both coefficient files were copied literally from the accepted archive. The coefficient binary SHA256 remains `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`. Seed `202610200351211251` is historical provenance; no new random draw occurred.

B and D emitted \(1362198\) and \(1346394\) nonzero triplets, respectively. D includes both symmetric entries, and both constructors reported zero entries outside the selected row basis. Their binary SHA256 values are `35081f97246e5455c817a7bc62763012da5ed83ad43d5186aba97c35fa03a47b` and `cb83d41576ecfeada50ea686f37d478324dcd8dc5c78ee5f1447c5151606ded1`.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 535,452,588 | 0 |
| \(B_PX=B_F\), in the actual saved solve order | 265,376,232 | 0 |
| \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 260,757,904 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 260,757,904 | 0 |

All \(1322344628\) comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. Sparse products use signed integers; dense products use canonical nonnegative binary64 integers with proved dot bounds below \(2^{53}\). The largest bound is \(1027125000\).

The B identity certifies all \(16434\) nonzero U pivots, so the saved \(N\) is a complete \(16148\)-column basis of \(\ker B\). The physical Schur identity also verifies D symmetry and closure, actual column order, and the bound input hashes. The final identity checks the complete saved S with identity source selectors and certifies all \(16148\) nonzero U pivots. Its factor was captured during the original candidate factorization.

## Ordered determinant

The B ordered pivot minor has determinant \(163\), and the S ordered full minor has determinant \(140\). With \(W,P\) the actual B factor row and pivot-column orders and \(I,J\) the independent S factor row and column orders mapped through the saved free-column order,

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{16434}\,163^2\,140
=214\cdot140
=91\pmod{251}.
\]

The complete size-\(49016\) row and column index arrays are retained in the [final S-factor certificate](undecic-pilot-122-S-factor-certificate.json). Their orders are preserved without sorting or a principal-minor assumption. This aggregation does not apply their permutation parities to make a determinant claim in the canonical original basis. The nonzero full-size minor establishes nonsingularity.

## Retained certificate

The [aggregate certificate](undecic-pilot-122-certificate.json) is `19186` bytes, SHA256 `04393a9b5a6dc13d9ea35c88eed584fe7237539ee1c65ca3ecf735f4cf5fbd19`. It binds the exact case, four complete gates and native identities, nine numerical stages, ten outer terminal records including preparation, the initial disk observation, campaign admission, source/profile/build closure, and both small archives.

| Gate record | SHA256 |
| --- | --- |
| [B acceptance](undecic-pilot-122-B-certificate.json) | `033adf8b5d00bcf77c0d00cc93220854218b48faa9d53d21f3d44a403b0f18f2` |
| [X acceptance](undecic-pilot-122-X-certificate.json) | `836aa6cfc93117101456d5d87dc61bfc3e88ad61c91c6abab2f29be6a95fe954` |
| [Physical Schur acceptance](undecic-pilot-122-S-schur-certificate.json) | `b96499a7c34ea4af173c43a6bef1e35cc82bbd0ce07f29a85b40ff568afd6fec` |
| [S-factor and wall acceptance](undecic-pilot-122-S-factor-certificate.json) | `e59f43e9fcec5bff1dd5e9558bb511ee569e05ade1a0ad86921285e934d5e934` |

The [shared build-v2 receipt](undecic-campaign-build-v2.json) remains SHA256 `c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271`; the [profile](undecic-campaign-profile.json) remains SHA256 `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648`.

The [input archive](undecic-pilot-122-input/archive.json), SHA256 `427bba065277cd5b39c8c4cb367b3b5b9fe01a8cdea02ad019a4b722dae18cd1`, contains seven files totaling \(2516128\) bytes. The [small S-capture archive](undecic-pilot-122-S-capture/archive.json), SHA256 `2cd0efa8ab448384bf575572df434c52863b6e1290d0b91472275e9113fe150d`, contains six files totaling \(263507\) bytes. Original inputs and all 122 raw artifacts remain retained.

Every complete residual stream is empty. Aggregation used bounded reports only, with no large-array read, hash, numerical replay, retry, or additional factorization.

## Resource

Preparation and each numerical stage ran separately under \(300\)-second and aggregate \(8\)-GiB RSS limits; numerical arrays retained the \(3\)-GiB cap. The fresh initial free-space observation was \(36986523648\) bytes, above the \(27919689976\)-byte guard. Each numerical stage also applied its own fresh storage guard.

| Independent native check | Total native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B factor | 83.329 | 2,337,308,672 |
| X identity | 5.794 | 1,254,457,344 |
| Physical Schur identity | 57.034 | 2,609,348,608 |
| S factor | 40.260 | 2,269,036,544 |

The largest observed native peak was \(4003381248\) bytes during Schur construction and capture. Candidate B and S factor times were \(19.225\) and \(9.556\) seconds. All ten outer terminal records and all four complete independent identities passed once.

## Scope

The shared coefficient now has closed representative-block results for `050`, `221`, `140`, `230`, and `122`. Seven canonical types and the whole undecic theorem remain open. Subsequent numerical and archive operations have separate explicit admission; this result launches none.
