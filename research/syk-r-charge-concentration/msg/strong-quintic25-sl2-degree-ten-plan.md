# Degree-ten feasibility plan for one invariant quintic on 25 variables

This is a prospective proposal, not an executed calculation. It fixes one rational quintic, one deterministic list of candidate vectors, the paired determinant criterion, descending spin order, rational lifting, exact arithmetic requirements, and count-derived cost. No degree-ten physical generator, tuple enumeration, vector, projector, matrix, or rank was constructed. No frozen degree-five or product artifact was changed.

The intended result is \(H_C^{10}=0\) for the already accepted fixed quintic
\[
V=\operatorname{Sym}^{24}(\mathbb Q^2),\qquad C=C_0+C_1+C_2+C_3+C_4.
\]
A success would give existential strong25 by intersecting a nonempty **full coefficient-space** open with the accepted full-space GCW25 open. Degrees six through nine need no new rank runs for that existential argument. It would not assert, without further evidence, that this same invariant \(C\) is strong.

The proposed calculation has 75 paired blocks, 69,529 fixed projected candidates, and total physical rank target 3,215,631. It avoids a full degree-ten highest-weight basis. Count bounds still expose substantial projection and pairing work. A few-GB full-bank implementation and a smaller panel implementation are both plausible memory choices on the reported 24 GiB machine; no runtime is promised and no artificial 1 GB or elapsed-time cap is imposed. The principal unresolved implementation issues are projection throughput and auditable full-precision arithmetic.

The [declarative proposal](strong-quintic25-sl2-degree-ten-plan.json) records all per-spin dimensions and bounds. The complete final frozen proposal must be read before any later implementation. No degree-ten physical execution is authorized by this document.

## Accepted input

* The frozen [character-count JSON](strong-quintic25-sl2-character-count.json), SHA-256 `9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99`, supplies the multiplicities. This proposal uses only arithmetic on those existing counts, not another exterior-character enumeration.
* The rational invariant basis is the exact ordered basis in the [frozen product recipe](strong-quintic25-sl2-product-plan.json), SHA-256 `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72`. The prime remains \(p=65521\), and the coefficient tuple remains \((1,1,1,1,1)\).
* The accepted [degree-five theorem](strong-quintic25-sl2-degree-five.md), SHA-256 `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522`, and [complete review](strong-quintic25-sl2-degree-five-review.md), SHA-256 `37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d`, were read in full. They establish rank 53,129 and all incoming multiplicities for this same \(C\). Their physical code and certificates were not replayed or modified.
* That accepted review fixes the invariant chart's free coordinates at \(1333,1369,1376,1391,1393\), with pivot determinant \(39434\) modulo \(p\). The canonical uint32 little-endian vector of all 1,394 reduced \(C\)-coefficients has SHA-256 `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`. Its observed modular support is 1,392; this proposal conservatively uses the rational support bound 1,394 in cost estimates.
* The accepted [GCW25 source](../input/upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md), SHA-256 `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3`, and [accepted review](../input/upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md), SHA-256 `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8`, are imported at their accepted scope: a nonempty open in the full quintic coefficient space with cohomology supported in degrees 10 through 15. This proposal does not repeat that review.

The degree-five certificate already supplies the needed incoming dimension. Since \(C\) is odd, \(C^2=0\) gives the exact inclusion of that incoming image in the next kernel. Recreating all discarded degree-five image columns just to check this symbolic identity is neither required nor proposed.

## Target

Let \(D_j=\operatorname{Sym}^{2j}(\mathbb Q^2)\), and write \(m_{q,j}\) for its multiplicity in \(\Lambda^qV\). Define
\[
b_j=m_{5,j}-\delta_{j0},\qquad
n_j=m_{10,j}-b_j,
\qquad w_j=\sum_{\ell\ge j}m_{10,\ell}.
\]
The accepted degree-five result identifies \(b_j\) as the actual incoming highest-weight multiplicity. The target is a nondegenerate restriction of order \(n_j\), not order \(m_{10,j}\). Exact totals are
\[
\sum_jn_j=69529,\qquad
\sum_j(2j+1)n_j=3215631
=\binom{25}{10}-53129.
\]
There are 75 active spins \(0,1,\ldots,73,75\); spin 74 is absent. The largest \(m_{10,j}\) is 2,356 and the largest \(n_j\) is 2,305, both at spin 19. Raw weight spaces have at most 70,922 coordinates.

The table is displayed in ascending order for lookup. A future run must process it in **descending** order \(75,73,72,\ldots,0\), so the small high-spin blocks come first. It must provide live block dimensions, completed consistency checks, determinant outcomes, elapsed time, and measured memory during the authorized calculation.

| Spin \(j\) | Raw \(w_j\) | \(m_{10,j}\) | Incoming \(b_j\) | Required \(n_j\) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 70922 | 80 | 4 | 76 |
| 1 | 70842 | 325 | 6 | 319 |
| 2 | 70517 | 475 | 16 | 459 |
| 3 | 70042 | 720 | 17 | 703 |
| 4 | 69322 | 860 | 26 | 834 |
| 5 | 68462 | 1087 | 27 | 1060 |
| 6 | 67375 | 1218 | 36 | 1182 |
| 7 | 66157 | 1425 | 36 | 1389 |
| 8 | 64732 | 1531 | 44 | 1487 |
| 9 | 63201 | 1720 | 43 | 1677 |
| 10 | 61481 | 1803 | 51 | 1752 |
| 11 | 59678 | 1959 | 49 | 1910 |
| 12 | 57719 | 2021 | 55 | 1966 |
| 13 | 55698 | 2147 | 52 | 2095 |
| 14 | 53551 | 2175 | 57 | 2118 |
| 15 | 51376 | 2277 | 54 | 2223 |
| 16 | 49099 | 2277 | 57 | 2220 |
| 17 | 46822 | 2342 | 53 | 2289 |
| 18 | 44480 | 2321 | 56 | 2265 |
| 19 | 42159 | 2356 | 51 | 2305 |
| 20 | 39803 | 2306 | 53 | 2253 |
| 21 | 37497 | 2319 | 48 | 2271 |
| 22 | 35178 | 2246 | 49 | 2197 |
| 23 | 32932 | 2231 | 44 | 2187 |
| 24 | 30701 | 2145 | 44 | 2101 |
| 25 | 28556 | 2110 | 39 | 2071 |
| 26 | 26446 | 2006 | 39 | 1967 |
| 27 | 24440 | 1959 | 34 | 1925 |
| 28 | 22481 | 1845 | 33 | 1812 |
| 29 | 20636 | 1782 | 28 | 1754 |
| 30 | 18854 | 1668 | 28 | 1640 |
| 31 | 17186 | 1597 | 23 | 1574 |
| 32 | 15589 | 1477 | 22 | 1455 |
| 33 | 14112 | 1407 | 18 | 1389 |
| 34 | 12705 | 1288 | 17 | 1271 |
| 35 | 11417 | 1215 | 14 | 1201 |
| 36 | 10202 | 1105 | 13 | 1092 |
| 37 | 9097 | 1033 | 10 | 1023 |
| 38 | 8064 | 928 | 10 | 918 |
| 39 | 7136 | 864 | 7 | 857 |
| 40 | 6272 | 768 | 7 | 761 |
| 41 | 5504 | 707 | 5 | 702 |
| 42 | 4797 | 624 | 5 | 619 |
| 43 | 4173 | 570 | 3 | 567 |
| 44 | 3603 | 495 | 3 | 492 |
| 45 | 3108 | 452 | 2 | 450 |
| 46 | 2656 | 387 | 2 | 385 |
| 47 | 2269 | 349 | 1 | 348 |
| 48 | 1920 | 297 | 1 | 296 |
| 49 | 1623 | 265 | 0 | 265 |
| 50 | 1358 | 221 | 1 | 220 |
| 51 | 1137 | 198 | 0 | 198 |
| 52 | 939 | 162 | 0 | 162 |
| 53 | 777 | 143 | 0 | 143 |
| 54 | 634 | 116 | 0 | 116 |
| 55 | 518 | 102 | 0 | 102 |
| 56 | 416 | 80 | 0 | 80 |
| 57 | 336 | 71 | 0 | 71 |
| 58 | 265 | 54 | 0 | 54 |
| 59 | 211 | 47 | 0 | 47 |
| 60 | 164 | 36 | 0 | 36 |
| 61 | 128 | 31 | 0 | 31 |
| 62 | 97 | 22 | 0 | 22 |
| 63 | 75 | 20 | 0 | 20 |
| 64 | 55 | 13 | 0 | 13 |
| 65 | 42 | 12 | 0 | 12 |
| 66 | 30 | 8 | 0 | 8 |
| 67 | 22 | 7 | 0 | 7 |
| 68 | 15 | 4 | 0 | 4 |
| 69 | 11 | 4 | 0 | 4 |
| 70 | 7 | 2 | 0 | 2 |
| 71 | 5 | 2 | 0 | 2 |
| 72 | 3 | 1 | 0 | 1 |
| 73 | 2 | 1 | 0 | 1 |
| 75 | 1 | 1 | 0 | 1 |

## Fixed vector

Raw source coordinates are increasing ten-tuples \(I\subset\{0,\ldots,24\}\), ordered lexicographically and satisfying \(\sum I=120-j\). For each active spin \(j\), use exactly \(n_j\) integer vectors \(v_{j,a}\), \(0\le a<n_j\), defined before any physical test by the following byte recipe.

1. The fixed ASCII seed is `syk-r-charge-concentration/strong-quintic25/p10-dense-v1/all-ones`.
2. Append one NUL byte, then \(j\) and \(a\), each encoded as unsigned 32-bit little-endian integers.
3. Apply SHAKE256 and request exactly \(2w_j\) output bytes.
4. At raw row \(t\), interpret bytes \(2t,2t+1\) as an unsigned 16-bit little-endian integer and reduce it modulo 65521 to its representative in \(0,\ldots,65520\).

These representatives define actual integer vectors over \(\mathbb Q\), not merely modular inputs. The seed is a deterministic specification, not a successful-independence claim. No vector has been generated while preparing this proposal. The total stream output would be 5,032,338,126 bytes, consumed column by column rather than archived as a separate dataset.

Use this one list only. A zero determinant does not authorize another seed, more candidates, a coordinate scan, another prime, or another coefficient tuple. Arbitrary dense projected vectors yield a congruence restriction determinant; it is not described as a principal submatrix of the raw physical matrix. Equivalently, it is the principal Gram determinant of this fixed candidate list.

## Rational projector

Use \(e_i=x^{24-i}y^i\), \(Ee_i=ie_{i-1}\), and \(Fe_i=(24-i)e_{i+1}\), extended as degree-zero exterior derivations. On the degree-ten spin-weight-\(j\) space, the maximum spin is 75, and the rational projector is
\[
P_j=\sum_{k=0}^{75-j}
\frac{(-1)^kF^kE^k}{k!(2j+2)_k},
\qquad (2j+2)_k=(2j+2)\cdots(2j+k+1).
\tag{1}
\]
It fixes \(\ker E\) and annihilates the weight-\(j\) components of higher-spin summands. The denominator starts at \(2j+2\). Every denominator factor is at most 150 and is a unit at 65521. The fixed invariant-chart denominators are also units. Thus
\[
h_{j,a}=P_jv_{j,a}
\]
is a specified rational highest-weight vector with a well-defined modular reduction. No rational coefficient expansion, dense raising inverse, or full highest-weight basis is required.

The identity follows from
\[
EF^kE^k=F^kE^{k+1}+k(2j+k+1)F^{k-1}E^k
\]
on weight \(j\): successive coefficients in (1) cancel, and \(E^{76-j}=0\). A future implementation must still check \(EH_j=0\) modulo \(p\), where \(H_j\) contains these \(n_j\) columns. A nonzero paired determinant will certify their independence modulo the incoming radical; independence is not assumed in advance.

For one vector, set \(K=75-j\), \(u_k=E^kv\), and \(a_k=(-1)^k/[k!(2j+2)_k]\). Compute the upward chain, then evaluate backward:
\[
s_K=a_Ku_K,\qquad s_k=a_ku_k+Fs_{k+1},\qquad h=s_0.
\]
This uses \(2K\) sparse operator applications. Each degree-ten output row of \(E\) or \(F\) has at most ten predecessors, each with coefficient at most 24. On canonical residues its unreduced row sum is at most \(240\cdot65520=15724800<2^{24}\). Exact uint32 accumulation followed by one row reduction is therefore available for those applications. Scalar multiplication by \(a_k\) requires uint64 arithmetic or its own reduction before addition; that larger operation must not be folded into the small-row bound.

## Physical pair

Fix the top coordinate by \(\operatorname{top}(e_0\wedge\cdots\wedge e_{24})=1\), and let the Weyl element act by
\[
We_i=(-1)^ie_{24-i}.
\]
It has \(W^2=1\), \(\det W=1\), and \(WC=C\). On an increasing degree-ten tuple of spin weight \(j\), reversal and sorting give
\[
We_J=(-1)^{\sum J+45}e_{\rho(J)}
=(-1)^{j+1}e_{\rho(J)},\qquad \rho(i)=24-i.
\]
Define the raw symmetric matrix
\[
M_j(I,J)=\operatorname{top}\bigl(C\wedge e_I\wedge We_J\bigr).
\tag{2}
\]
Its entry is zero unless \(I\cap\rho(J)=\varnothing\). Otherwise the quintic tuple is uniquely
\[
S=\{0,\ldots,24\}\setminus\bigl(I\cup\rho(J)\bigr),
\]
and the entry is the coefficient \(C_S\) times the literal exterior sorting sign and Weyl sign. There is no sum over several quintic coefficients in one physical entry.

One direct sparse assembly loops over each raw row \(I\) and each nonzero quintic support \(S\), rejects intersections, and sets \(J=\rho(\{0,\ldots,24\}\setminus(I\cup S))\). Store sorted CSR coordinates, coalesce any implementation duplicates, and reduce coefficients to canonical residues. Check the complete exact symmetry \(M_j=M_j^T\); no target highest-weight chart is constructed.

Symmetry has an analytic proof. The form \(A(u,v)=\operatorname{top}(Cuv)\) is symmetric because the degree-ten factors commute. Weyl invariance and \(W^2=1\) give
\[
A(v,Wu)=A(Wv,u)=A(u,Wv).
\]
Thus \(B_j(u,v)=A(u,Wv)\), and consequently (2), are symmetric. On the highest-weight multiplicity space, this pairing has radical exactly the kernel of multiplication by \(C\): the invariant pairing on each irreducible pairs a highest vector nontrivially with its Weyl lowest vector.

Form only
\[
F_j=M_jH_j\pmod p,\qquad
B_j=H_j^TF_j\pmod p.
\tag{3}
\]
The intended witness is \(\det B_j\ne0\) for the entire fixed \(n_j\)-element candidate list. Check \(B_j=B_j^T\) before exact modular determinant elimination. No complete source basis or explicit complement to the incoming image is needed.

## Sparse bound

The raw kernel is appreciably sparser than the crude 1,394-per-row estimate. Fix a raw ten-tuple \(I\). Any contributing quintic support is a five-subset \(S\) of the 15-element complement with \(\sum S=60\). Every such \(S\) contains five four-subsets. Each four-subset extends to at most one valid \(S\), because its required fifth index is determined by the sum. Therefore
\[
\operatorname{nnz}(\text{one row of }M_j)
\le\frac{\binom{15}{4}}5=273,
\qquad
\operatorname{nnz}M_j\le\min(273w_j,w_j^2).
\tag{4}
\]
This is a rigorous counting bound with no physical enumeration. It bounds the largest raw kernel by 19,361,706 entries and its packed uint32 CSR storage by 155,177,340 bytes, including one row-pointer array.

A second bound controls aggregate sparse action. The unevaluated universal potential-entry count is
\[
A_j=[a^5b^{10}x^{60}y^{120-j}]
\prod_{i=0}^{24}(1+ax^i+by^i).
\]
It counts disjoint quintic and ten-tuples. Complementing the ten-tuple inside the remaining twenty indices gives \(A_j=A_{-j}\), and
\[
\sum_{j=-75}^{75}A_j=1394\binom{20}{10}=257549864.
\]
This coefficient was not evaluated block by block. Since \(n_j\le2305\) and \(n_0=76<2305/2\), it gives
\[
\sum_{j\ge0}n_j\operatorname{nnz}M_j
\le\frac{2305}{2}\,257549864
=296826218260.
\tag{5}
\]
The count for actual nonzero modular coefficients can be smaller. Neither sparsity bound is a measured support count.

## Exact arithmetic option

All proof statements concern rational maps and exact residues. Binary64 multiplication can implement (3) exactly under a stated arithmetic contract; it is not an approximate rank test. For canonical entries in \(0,\ldots,65520\), every nonnegative dot product of length at most 70,922 satisfies
\[
70922\cdot65520^2=304458954508800<2^{49}<2^{53}.
\tag{6}
\]
Each product, every positive partial sum, and every correctly rounded full-binary64 FMA is therefore an exactly represented integer. In particular, the sparse \(M_jH_j\) rows have at most 273 terms. Reduce \(F_j\) to canonical residues **before** forming \(H_j^TF_j\). Use scale factors \(\alpha=1,\beta=0\) for a fresh ordinary GEMM output, then convert its exact integer entries to int64 and apply integer remainder modulo \(p\).

This argument requires ordinary full-binary64 products and sums. It does not cover TF32, float32, a hidden lower-precision path, unbounded unreduced weights, or Strassen-style subtractive intermediates. Symmetry, integrality, range checks, and sampled comparisons alone do not establish this arithmetic contract. Either pin and audit an ordinary GEMM implementation or independently reconstruct the complete retained certificate with exact modular arithmetic.

If a packaged GEMM path is hard to certify, an explicit blocked FMA implementation is an alternative with the same mathematical test. For each output entry in a fixed column batch and raw-row panel, initialize a binary64 accumulator to positive zero; traverse that panel's raw rows and perform only
\[
z\leftarrow\operatorname{fma}(\operatorname{double}(H_{r,a}),
\operatorname{double}(F_{r,b}),z).
\]
After the panel, convert the exact integer \(z\) to int64, reduce it modulo \(p\), and add it modulo \(p\) to the stored Gram entry. Independent output entries may be blocked or vectorized for cache use. Pin full-binary64 FMA semantics, disallow fast-math or lower-precision substitutions, and keep every accumulator a sum of nonnegative products. With a 4,096-row panel, its bound is only \(17583597158400\). The same explicit row-dot procedure can perform sparse \(M_jH_j\). This is a prospective arithmetic recipe, not written or executed degree-ten code.

The determinant calculation itself must use exact modular elimination with the first available nonzero row pivot. Record row permutations, pivots, determinant, and all matrix entries needed for reconstruction. A floating determinant or numerical singular-value test is not part of this proposal.

## Operation count

Let \(U_{75}=0\), and for \(j<75\) let
\[
U_j=10\left(w_j+w_{75}+2\sum_{s=j+1}^{74}w_s\right).
\]
This bounds sparse multiply-accumulate updates for one projector evaluation. The largest \(U_j\) is 32,687,590. All figures below are count-derived bounds or dense array-loop counts, not runtime measurements. A multiply-accumulate may account for more than one primitive machine operation; exact row reduction can amortize modular reductions.

| Work | Count |
| --- | ---: |
| Fixed projector candidates \(\sum_j n_j\) | 69,529 |
| Projector sparse updates \(\sum_j n_jU_j\), upper bound | 671,518,702,220 |
| Projector scalar-combination entries, upper bound | 34,834,054,407 |
| Highest-weight check \(EH_j=0\), upper bound | 25,161,690,630 |
| Raw-kernel support-intersection checks, upper bound | 2,327,756,960 |
| Sparse action \(F_j=M_jH_j\), upper bound (5) | 296,826,218,260 |
| Full paired contraction \(\sum_jw_jn_j^2\) | 4,579,760,435,623 multiply-accumulates |
| Exact forward determinant trailing-entry updates | 74,172,009,649 |

The last row is \(\sum_j n_j(n_j-1)(2n_j-1)/6\), excluding pivot search, inversion, and swaps. A triangle-only contraction could reduce the Gram work to 2,291,138,302,343 multiply-accumulates, but that saving does not apply to a full GEMM call. It would need its own implementation specification before use.

A scan of every raw coordinate candidate would involve 1,669,840 candidates and at most 27,883,672,954,380 projector updates. That is not the proposed run. The specified list has exactly \(n_j\) candidates per block and stops on failure; its smaller count does not assume that independence succeeds.

Initial operators are sparse, but projected vectors can be dense. The proposal does not infer cheap physical work from a 2,305-by-2,305 compressed Gram matrix alone. Conversely, these deliberately conservative bounds do not by themselves rule out a practical compiled calculation; throughput must be measured during any authorized implementation/run before giving a duration claim.

## Storage choice

Across blocks, \(\sum_jw_jn_j=2516169063\), but only one block is kept live. The largest candidate bank occurs at spin 13:
\[
w_{13}n_{13}=55698\cdot2095=116687310.
\]
It occupies 466,749,240 bytes as uint32 or 933,498,480 bytes as binary64. The largest Gram has \(2305^2=5313025\) entries, about 21.25 MB as uint32. The peak projector upward chain plus one downward accumulator has 1,740,763 residues, about 6.96 MB.

Two explicit implementation choices preserve exactly the same fixed-vector determinant test. The executable proposal should select and audit one before running.

| Buffer choice | Peak counted bytes |
| --- | ---: |
| Full uint32 \(H,F\) plus their full binary64 copies | 2,800,495,440 |
| Those full banks, binary64/int64/uint32 Gram conversion buffers, and CSR bound (4) | 3,010,143,168 |
| uint32 \(H,B\), 32-column uint32 \(F\) batch, and binary64 panels of 4,096 contracted rows | 562,204,860 |
| Those batched arrays/panels plus CSR bound (4) | 684,072,088 |

For the full-bank estimate the per-block budget is \(24w_jn_j+20n_j^2+\mathrm{CSR}_j\) bytes. It permits the binary64 output, int64 conversion, and final uint32 Gram buffers to overlap conservatively. For the panel estimate, set \(b=\min(32,n_j)\) and \(q=\min(4096,w_j)\). Its explicit array count is
\[
4(w_jn_j+n_j^2+w_jb)
+8(qn_j+qb+2n_jb),
\]
plus CSR, with each panel result converted and reduced before accumulation. The second term includes separate binary64 output and int64 conversion buffers of shape n_j by b; additional implementation temporaries must also be counted. Paneling lowers storage without lowering the full contraction count and may change throughput.

All estimates exclude tuple/mask indexes, sparse \(E/F\) adjacency storage, allocator overhead, runtime libraries, hidden BLAS copies, and any independent review process. An explicit transition cache must be separately counted; a coarse two-operator bound is \(2\cdot10\cdot1669841\) transition entries before row pointers. The figures are not claims about observed peak resident memory.

The parent reports the current machine observation: installed RAM 25,769,803,776 bytes (24 GiB), a 45% free indicator from memory pressure, and 131,958,908 KiB available in the workspace (about 125.85 GiB). The pressure indicator is not a guaranteed allocatable byte count. These observations do not justify an artificial 1 GB cap; a reasonable few-GB variant remains available. No Owner compute budget has been supplied.

Archive each symmetric Gram's upper triangle, its determinant/pivots, candidate identifiers, denominator recipe, exact input hashes, and reconstruction metadata. Across all blocks, 58,728,390 triangular residues occupy 234,913,560 bytes as uint32. Retain every modular projected-vector bank as well, one block at a time: its total 2,516,169,063 uint32 entries occupy 10,064,676,252 bytes before compression. This archive supports a complete independent witness check without requiring another full projector-chain run. It is a disk archive, not a requirement to keep all blocks in memory.

## Retained witness and review

Retain each \(H_j\) in candidate-column order, with each column's raw tuple rows in the fixed lexicographic order, encoded as canonical uint32 little-endian residues. Record its dimensions and file hash. An independent reviewer can check **every** entry of \(E_jH_j=0\) modulo \(p\), lift the retained matrix to its canonical integer representative \(\widetilde H_j\), and define
\[
H_{j,\mathbb Q}=P_j\widetilde H_j.
\]
Because \(P_j\) fixes \(\ker E\) also modulo \(p\), this is an actual rational highest-weight lift reducing exactly to the stored \(H_j\). Reconstructing every physical Gram entry and its exact determinant therefore validates the entire rank witness without replaying the original projector chain for every seed vector. All denominators remain units, and the fixed \(C\) is unchanged.

This cheaper witness validation does **not** establish that the retained \(H_j\) equals the originally specified projection of the dense SHAKE256 vectors. Deterministic-seed compliance must be addressed separately by complete implementation/provenance review, or by projection replay if that is requested. The final review must distinguish these two scopes; no seed compliance claim may be inferred from \(EH=0\) alone.

The future artifact list is concrete: frozen generator/runner and backend specification; a run record with descending block progress and measured resources; a certificate index binding all inputs, incoming multiplicities, rational lifts, and determinants; one complete uint32 highest-vector bank and one uint32 upper-triangular Gram archive per spin; exact pivot/permutation data; and an independent reconstruction/whole-source review. Gram triangles are stored in increasing row order, then increasing column at or above the diagonal. The accepted degree-five fixed-input artifact may supply \(C\)'s coefficients, checked against the canonical coefficient hash above; no old physical map is replayed.

An audited optimized ordinary binary64 backend is the preferred arithmetic implementation. The full-bank, panel, and explicit-FMA descriptions are implementations of the same fixed dense-seed calculation, not additional vector trials. The final source/backend contract is frozen before physical execution.

## Lift and conclusion

The accepted invariant chart and all projector denominators are units at 65521. Every candidate has a specified integer lift. Thus every entry of \(B_j\) is the reduction of the actual rational Gram entry \(\operatorname{top}(C h_{j,a}Wh_{j,b})\). If its determinant is nonzero modulo \(p\), the rational restriction is nonsingular. This proves the candidates independent modulo the radical without assuming their independence beforehand.

The accepted degree-five incoming space has dimension \(b_j\) in the highest-weight space, and \(C^2=0\) puts it in that radical. Consequently the rank is at most \(m_{10,j}-b_j=n_j\). A nonzero order-\(n_j\) restriction reaches the upper bound and proves that spin's quotient cohomology vanishes. Applying this to all 75 spins yields
\[
\operatorname{rank}d_C^{10}=3215631,
\qquad \ker d_C^{10}=\operatorname{im}d_C^5,
\qquad H_C^{10}=0.
\]
The rational representation argument supplies the conclusion; no modular target semisimplicity assumption is needed.

The cohomology-vanishing condition \(H_D^{10}=0\) is open in the **full** affine coefficient space \(\Lambda^5V\): it says the adjacent differential ranks sum to \(\dim\Lambda^{10}V\). A successful \(C\) makes this open nonempty. Intersect it with the accepted nonempty full-space GCW25 open. The full affine space is irreducible, so the intersection is nonempty. At an intersection point \(D\), GCW gives support in \([10,15]\); \(H_D^{10}=0\) and exterior duality give \(H_D^{15}=0\), leaving support in \([11,14]\). This is existential strong25.

The two opens are not intersected inside the five-dimensional invariant family. The argument may change the witness from \(C\) to \(D\). It requires no degree-six through degree-nine rank runs and does not claim those groups vanish for this fixed \(C\). Until the proposed degree-ten determinants are executed and accepted, strong25 remains unproved by this route.

## Weight-zero alternative

A separate exact alternative avoids projectors entirely. All irreducibles in these exterior spaces have integer spin; each has a one-dimensional weight-zero line. The characteristic-zero cohomology is an \(SL_2\)-module, so
\[
H_C^{10}=0\quad\Longleftrightarrow\quad (H_C^{10})_0=0.
\]
The raw weight-zero source has dimension 70,922. The already known incoming weight-zero rank is \(\sum_jb_j=1393\), leaving quotient dimension 69,529. Thus the single symmetric raw matrix \(M_0\) has the required rank exactly when it has a nonzero 69,529-square physical principal minor. An explicitly chosen exact symmetric pivoting rule could select such a principal minor if this alternative were separately adopted; an explicit dense quotient basis is not logically required.

The rigorous row cap (4) gives at most 19,361,706 raw entries and at most 155,177,340 bytes of packed CSR storage. The suggested scale of approximately five million nonzeros is **unverified**; it is not used as a certified count. Even a small initial sparse matrix can develop substantial factorization fill. Existing counts do not bound that fill or establish a practical sparse exact determinant algorithm.

For scale, a dense raw matrix has 5,029,930,084 entries, about 20.12 GB as uint32. A dense 69,529-square quotient minor has 4,834,281,841 entries, about 19.34 GB as uint32; ordinary dense forward elimination would have 112,038,510,244,964 trailing-entry updates. Those dense costs are not mandatory for a sparse method, but they show why raw sparsity alone does not settle factorization feasibility. A dense projected quotient presentation is unnecessary and would further increase storage and contraction cost.

This alternative trades the explicit projector and many small determinants for one large exact sparse factorization. It is useful to keep as a separate feasibility choice, not an automatic fallback after a failed fixed-vector determinant.

## Execution boundary

Before any later physical work, the final complete frozen Markdown and JSON must be read, the selected arithmetic/memory implementation must be frozen and audited, and the same-C input bindings must be verified. The coefficient tuple, prime, dense-vector seed/encoding, candidate count, descending spin order, raw pairing convention, and retained rational lifts are fixed by this proposal.

A future authorized run stops at the first failed required binding, denominator, consistency check, or determinant. It records that outcome without another tuple, seed, prime, candidate batch, degree, or alternative method. A zero modular determinant is inconclusive about characteristic-zero vanishing and does not disprove strong25. Success requires every retained Gram determinant and then a complete reconstruction/whole-source review; sampled checks cannot replace the arithmetic evidence. No such execution or review has occurred in preparing this proposal.
