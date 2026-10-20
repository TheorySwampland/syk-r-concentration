# Undecic pilot 140 result

The physical symmetric block of type `140`, for the exact archived type-050 coefficient over \(\mathbb F_{251}\), has rank \(50534\) and nullity \(1\). The actual incoming map has rank \(1\), so this representative has homology dimension \(0\):

\[
\operatorname{rank}B=17314,\qquad
\operatorname{rank}S=15906,\qquad
\operatorname{rank}Q=2(17314)+15906=50534.
\]

The full \(50535\times50535\) wall and \(15907\times15907\) Schur matrix have determinant zero. The retained ordered wall minor of size \(50534\) has determinant \(212\bmod251\). These are actual results of the complete independent identities, with no retry or additional factorization.

## Physical input

The fixed parameters are ambient dimension \(35\), source degree \(12\), coefficient degree \(11\), star coordinate \(1\) (zero based), prime \(251\), and old-character pair `4680,1`. The wall is

\[
Q=\begin{pmatrix}0&B\\B^{\mathsf T}&D\end{pmatrix},
\qquad B\in\mathbb F_{251}^{17314\times33221},
\qquad D\in\mathbb F_{251}^{33221\times33221}.
\]

The literal coefficient binary has SHA256 `fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9`, shared by the accepted `050` and `221` representatives. Its \(23320\) records include \(97\) zero residues. Seed `202610200351211251` records historical provenance; this preparation made no random draw.

The B constructor emitted \(1845447\) nonzero triplets; D emitted \(1600218\), including both symmetric entries. Both reported zero entries outside the requested row basis. Their SHA256 values are `40b209d20751336bfd1391a664d45e57b7599a2f9f72a67ba95448767df99d37` and `7dcb3320911707fcf3f11f0872149db4e0501613698564158ce0bc44265aed9d`.

## Complete identity

| Independent identity | Entries checked | Nonzero residual |
| --- | ---: | ---: |
| Permuted physical B equals its saved \(LU\) | 575,188,394 | 0 |
| \(B_PX=B_F\), in the saved solve order | 275,413,798 | 0 |
| \(S=N^{\mathsf T}DN\), with \(N_{[P,F],:}=[-X;I]\) | 253,032,649 | 0 |
| Permuted complete saved S equals its captured \(LU\) | 253,032,649 | 0 |

All \(1356667490\) entry comparisons are deterministic. The independent checkers use no FFLAS or FFPACK. Sparse arithmetic uses signed integers; dense arithmetic uses canonical nonnegative binary64 integers with exact dot bounds below \(2^{53}\). The largest bound is \(1082125000\). The physical Schur check verifies D symmetry and closure, the actual solve column order, and all bound input hashes.

The independent B identity certifies all \(17314\) nonzero U pivots, so the saved \(N\) is a complete \(15907\)-column basis of \(\ker B\). The independent S identity checks all \(15907^2\) entries with identity source selectors and certifies exactly \(15906\) nonzero U pivots, including the deficient-rank remainder. Its factor was captured during the original candidate factorization.

## Ordered minor

The B ordered pivot-minor determinant is \(42\); the S ordered minor of size \(15906\) has determinant \(102\). Let \(W\) be the B factor row order, \(P\) the actual B pivot-column order, and \(I,J\) the independently recorded S factor row and column prefix orders. The physical ordered minor satisfies

\[
\det Q[(W,P,I),(W,P,J)]
=(-1)^{17314}\,42^2\,102
=7\cdot102
=212\pmod{251}.
\]

Here the free-column positions in \(I,J\) are mapped through the actual saved physical column order. The [final S-factor certificate](undecic-pilot-140-S-factor-certificate.json) retains the complete ordered row and column index arrays of both minors. Each order is preserved separately; no sorting or principal-minor assumption enters the determinant.

## Incoming image

The incoming domain has dimension one, with generator \(e_0\). The actual archived coefficient record at index \(7\) has support mask `16286`, coefficient \(53\), and avoids coordinate \(0\). In \(C\wedge e_0\), its \(11\) inversions give coefficient \(-53=198\bmod251\) at mask `16287`. That mask is source-basis index \(0\), also row-basis index \(0\), in the selected old-character pair.

Thus \(C\wedge e_0\ne0\). Since \(\deg C=11\) and the characteristic is odd, \(C\wedge C=0\), which puts this image in the physical wall kernel. The incoming map therefore has rank one. Together with the independently certified wall nullity one, this proves homology dimension zero for this literal representative. The incoming argument uses the exact literal witness and the exterior-algebra identity; no separate full-wall incoming-vector numerical stage was performed.

## Retained certificate

The [aggregate certificate](undecic-pilot-140-certificate.json) is `15875` bytes, SHA256 `c600e5f15655f1d9d8b3e369bd4966d1abc92ebb4ce8cd5a7c4b93ea854552e5`. It binds the exact case, four gate certificates and native identities, source/build closure, ordered-minor certificate, incoming witness, preparation archive, capture archive, and all nine successful stage records.

| Gate record | SHA256 |
| --- | --- |
| [B acceptance](undecic-pilot-140-B-certificate.json) | `a2e67982477552f90bd2180cabb7e0ecbb53adeda9d5af7f285ec03405e7524f` |
| [X acceptance](undecic-pilot-140-X-certificate.json) | `f77fb0a96ea16390d72f6c9aebf83054f50da64f27a8ab84304ccf16ce13d10a` |
| [Physical Schur acceptance](undecic-pilot-140-S-schur-certificate.json) | `5a203283455fe7db9dd36f035d1e865019827467e241e6f84fe853ce7cf9abff` |
| [S-factor and wall acceptance](undecic-pilot-140-S-factor-certificate.json) | `adbbf89741b8e5c64803dcc50ff5f3cd09fcdc4779fd0ce8ce52bea8747c73db` |

The final [build-v2 receipt](undecic-pilot-140-build-v2.json) has SHA256 `603dd26f4254807bb3f4b92efec15854c2dfeea0510f409258c4d20df1056097`. The [literal input archive](undecic-pilot-140-input/archive.json) has SHA256 `d4506c7fe601ef2336e036efcccd47300ef0ab87d223cdb5bad973f333f75464`. The [small S-capture archive](undecic-pilot-140-S-capture/archive.json) has SHA256 `f04692b06efa34c8a8c4c3989770e232c6ecbcc86973e73438bcc5857f012d91`; its six files total \(259651\) bytes.

Original raw B, X, D, S, factor, and permutation artifacts remain in `tmp/`. Every complete residual stream is empty. This aggregation read bounded metadata only; it did not reopen, hash, copy, or recompute a large matrix or factor.

## Resource

All stages ran sequentially under the existing \(300\)-second, \(8\)-GiB RSS, and \(3\)-GiB single-array limits.

| Independent native check | Total native seconds | Peak resident bytes |
| --- | ---: | ---: |
| B factor | 93.200 | 2,511,454,208 |
| X identity | 6.658 | 1,309,327,360 |
| Physical Schur identity | 59.243 | 2,638,004,224 |
| S factor | 38.186 | 2,204,991,488 |

The largest observed native peak was \(4062461952\) bytes during Schur construction and capture. The actual B and S candidate factor times were \(20.806\) and \(8.095\) seconds. Every required identity passed once.

## Scope

The shared literal coefficient now has closed representative-block results for `050`, `221`, and `140`. Nine canonical types and the whole undecic theorem remain open at this closure. The separately authorized next case is the single `230` profile, after the seven additional copy-only operations have closed and a fresh storage guard passes. This certificate grants no other case admission or raw retirement.
