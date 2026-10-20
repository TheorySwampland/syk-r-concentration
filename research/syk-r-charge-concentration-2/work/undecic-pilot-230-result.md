# Undecic pilot 230 result

The physical symmetric block of type `230`, for the same archived literal coefficient over \(\mathbb F_{251}\), is nonsingular:

\[
\operatorname{rank}B=16085,\qquad
\operatorname{rank}S=15378,\qquad
\operatorname{rank}Q=2(16085)+15378=47548.
\]

The wall nullity is zero. The incoming domain has dimension zero, so this representative has homology dimension zero. Its retained ordered physical full minor has determinant \(19\bmod251\). The determinant statement uses the exact recorded row and column orders; this note does not assert a determinant in the canonical original basis.

## Physical input

The fixed parameters are ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(15\) (zero based), prime \(251\), and old-character pair `4672,9`. Thus

\[
Q=\begin{pmatrix}0&B\\B^{\mathsf T}&D\end{pmatrix},
\qquad
B\in\mathbb F_{251}^{16085\times31463},\qquad
D\in\mathbb F_{251}^{31463\times31463}.
\]

This is the first numerical case using the shared campaign profile, preparer, and runner. Preparation reused both literal coefficient files byte for byte. The binary SHA256 remains `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`; historical seed `202610200351211251` generated no new random draw.

B contains \(1521303\) emitted nonzero triplets and D contains \(1440190\), including both symmetric entries. Both constructors reported zero entries outside the selected row basis. The actual B and D binary hashes are `b47565195d70eb8f1e8489a306f0e002e419aa0ebc24b99f0b87bbb1f299cd99` and `c4ddd8a9586c96b211021eccf0116fce8d50c6f34512a8c7ec56afba9ff50ca0`.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 506,082,355 | 0 |
| \(B_PX=B_F\), in the actual saved solve order | 247,355,130 | 0 |
| \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 236,482,884 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 236,482,884 | 0 |

All \(1226403253\) entry comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. Sparse products use signed integers, and dense products use canonical nonnegative binary64 integers with exact dot bounds below \(2^{53}\). The largest bound is \(1005312500\).

The B identity certifies \(16085\) nonzero U pivots, making \(N\) a complete \(15378\)-column kernel basis. The physical Schur identity verifies D symmetry and closure, actual solve order, and all input hashes. The final S identity checks the complete saved matrix with identity source selectors and certifies all \(15378\) nonzero pivots. The S factor was retained during the original candidate factorization.

## Ordered determinant

The ordered B pivot minor has determinant \(90\); the complete S factor minor has determinant \(92\). Let \(W,P\) be the actual B factor row and pivot-column orders, and let \(I,J\) be the independently recorded S factor row and column orders, mapped through the actual free-column order. Then

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{16085}\,90^2\,92
=183\cdot92
=19\pmod{251}.
\]

The [final S-factor certificate](undecic-pilot-230-S-factor-certificate.json) retains the complete ordered index arrays for this size-\(47548\) minor. Their order is preserved, with no sorting or principal-minor assumption. Full size and nonzero determinant prove nonsingularity independently of the determinant's sign in another basis order. The aggregate records only these ordered minor values; it does not apply permutation parities to claim a canonical-basis determinant.

## Retained certificate

The [aggregate certificate](undecic-pilot-230-certificate.json) is `18651` bytes, SHA256 `d5aa2b9f280cb04d10b6e9304309eb978565421259775f809a11cb524898cfb3`. It binds the exact case, four complete gates and native identities, all nine numerical stage records, ten outer terminal records including preparation, campaign admission, profile/build closure, input archive, and capture archive.

| Gate record | SHA256 |
| --- | --- |
| [B acceptance](undecic-pilot-230-B-certificate.json) | `64bdf945af2a15d687408900e217a79e1560bac8b35288774b398d42c8fb56f7` |
| [X acceptance](undecic-pilot-230-X-certificate.json) | `c50531e7ecfbeb50449809513269526aeae824107ec903c220a0a901f4f2881f` |
| [Physical Schur acceptance](undecic-pilot-230-S-schur-certificate.json) | `bbeea66bd3f9432a14001bf2789ca119d33ddc253185d7d21c64ec06df7b0043` |
| [S-factor and wall acceptance](undecic-pilot-230-S-factor-certificate.json) | `68d66822e577bb1b9436193ee842c5f8819933a5c79c296f8c2bd672e4d47612` |

The shared [build-v2 receipt](undecic-campaign-build-v2.json) has SHA256 `c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271`; the [campaign profile](undecic-campaign-profile.json) has SHA256 `d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648`.

The [literal input archive](undecic-pilot-230-input/archive.json), SHA256 `7fbeb5b4ca201b05a17ada29af3df9534566da751f3f4238b0757a5bc9a05b02`, contains seven files totaling \(2492630\) bytes. The [small S-capture archive](undecic-pilot-230-S-capture/archive.json), SHA256 `562242c6fa92570d6d0efe503969d288cad59fa7550c8372be586d1b608179ea`, contains six files totaling \(251186\) bytes. Both preserve their original input paths and hashes.

All 230 raw artifacts remain retained. Every complete residual stream is empty. This aggregation read bounded reports only and performed no large-array read, hash, copy, numerical replay, or additional factorization.

## Resource

The sole launcher executed preparation and each numerical stage separately under a \(300\)-second deadline and an aggregate \(8\)-GiB RSS bound. Numerical stages retained the \(3\)-GiB single-array cap. Fresh initial free space was \(36288024576\) bytes, exceeding the \(27244716290\)-byte guard; each subsequent stage applied its own fresh storage guard.

| Independent native check | Total native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B factor | 76.493 | 2,216,296,448 |
| X identity | 5.556 | 1,180,565,504 |
| Physical Schur identity | 53.059 | 2,428,977,152 |
| S factor | 35.603 | 2,069,086,208 |

The largest observed native peak was \(3691167744\) bytes during Schur construction and capture. The B and S candidate factor times were \(16.643\) and \(8.287\) seconds. All ten outer terminal records and all four complete independent identities passed once.

## Scope

The shared literal coefficient now has closed representative-block results for `050`, `221`, `140`, and `230`. Eight canonical types and the whole undecic theorem remain open. Later numerical cases, archive copies, and raw retirement require their separately specified admission; this result launches none.
