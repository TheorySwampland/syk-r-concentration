# Independent septic degree-ten reconstruction plan

Date: 2026-10-08. Author: Lacia. Status: implementation and conditional proof prepared for fresh preflight; **no independent physical execution**. The author's critical calculation is a separate run monitored by root. This independent reconstruction may start only after that run completes with full success and root supplies its bound immutable highest-bank manifest.

## Input and independence

The [mathematical candidate plan](strong-septic27-sl2-degree-ten-plan.md), [static character and capacity analysis](strong-septic27-sl2-degree-ten-feasibility.md), and complete accepted [incoming reconstruction proof](strong-septic27-sl2-incoming-independent.md) and [review](strong-septic27-sl2-incoming-independent-review.md) were read. The new author critical C++ program, backend, projector, and runner were not read or imported. Their physical Gram entries and determinant values are not reconstruction inputs.

The implementation adapts the previously accepted independent [quintic verifier](strong-quintic25-sl2-degree-ten-audit.cpp), [arithmetic header](strong-quintic25-sl2-degree-ten-audit-arithmetic.hpp), and [wrapper](strong-quintic25-sl2-degree-ten-audit.py). Their [complete acceptance review](strong-quintic25-sl2-degree-ten-review.md) was read. This is a new adaptation, with new dimension bounds and a fresh review; no old physical certificate is replayed. The author septic implementation is not a dependency.

The imported bindings are:

| Input | SHA-256 |
| --- | --- |
| Author mathematical critical plan | `6fb2429488b2ccd7b086b76d50b7504609af12b5f34a6b4096b0c5b884513585` |
| Static character and capacity analysis | `404f6e247fa0644da32d2a4397c6517bc90708aac37808a32526d4a0dc348964` |
| Original rational coefficient definition | `fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b` |
| Accepted independent incoming proof | `a694bb823da70aa6510bc7880e5adf162c8d52b325d48ce50006942fda5ebf6f` |
| Accepted complete incoming review | `bca6d22905eb30ead4a73dd9965a4a94d252737cf82d6c8dd0d8d66c205803fd` |
| Fixed coefficient text | `95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798` |
| Fixed coefficient uint32 vector | `774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327` |

The coefficient is the originally prescribed rational invariant

\[
C=P_{7,0}v\in\Lambda^7\operatorname{Sym}^{26}\mathbb Q^2,
\qquad R=\mathbb Z_{(65521)}.
\tag{1}
\]

Its reduction has $19,138$ weight-zero coordinates and $19,136$ nonzero entries. The accepted incoming result, committed separately in `23d63c1`, proves for this same rational $C$ that

\[
C\wedge-:\Lambda^3V\hookrightarrow\Lambda^{10}V,
\qquad \dim I_C=2925,
\qquad I_C=C\Lambda^3V.
\tag{2}
\]

No generic incoming dimension or arbitrary lift of a modular coefficient replaces this premise.

## Character and retained-bank contract

The independent Python wrapper computes the entire character by an integer subset-sum dynamic program:

\[
d_{k,s}=[z^kx^s]\prod_{i=0}^{26}(1+zx^i),\quad
w_{k,j}=d_{k,13k-j},\quad
m_{k,j}=w_{k,j}-w_{k,j+1}.
\tag{3}
\]

It derives

\[
w_j=w_{10,j},\qquad b_j=m_{3,j},\qquad n_j=m_{10,j}-b_j.
\tag{4}
\]

Thus incoming directions are retained in the target rank calculation. The required totals are

\[
\begin{aligned}
\sum_jb_j&=85,&\sum_j(2j+1)b_j&=2925,\\
\sum_jn_j&=165736,&\sum_j(2j+1)n_j&=8433360.
\end{aligned}
\tag{5}
\]

There are $85$ active spins, in descending order $85,83,82,\ldots,0$. The largest raw width is $165821$; the largest Gram order is $4976$. The raw weight-84 space has dimension one and must still be included as the raising target for spin 83.

For each active spin, the only large supplied object is the immutable matrix $\overline H_j$ of shape $w_j\times n_j$, stored as **column-major uint32 little-endian**, with canonical residues from $0$ through $65520$. Its rows are increasing ten-tuples with index sum $130-j$, ordered lexicographically. Root explicitly confirmed this storage layout. Every file is checked for exact shape, length, digest, and residue range; no bank is copied to a second archive.

The future minimal manifest has schema `septic27-degree-ten-retained-H-v1`. It specifies the prime, both fixed-coefficient hashes, an `author_execution` record containing a path, digest string, and status `FULL_PASS`, and the explicit storage and row-order strings. Its `H` list must contain exactly the descending active spins, each with `spin`, `path`, `shape`, `bytes`, and a SHA-256 string. The author execution file is hash-bound as raw bytes without reading its Gram or determinant values. Root provides the full-success attestation only after the author run is complete. Every digest must be a 64-character hexadecimal string; a nested hash object is rejected before any physical process starts.

The explicit execution mode also requires the independent build record and a new output directory. Source, executable, assembly, mathematical input, coefficient, manifest, and retained-bank bindings are checked. The current preparation does not supply that execution authorization or a successful author manifest.

## Complete highest equation and rational lift

For one spin, independently enumerate the source tuples of index sum $130-j$ and target tuples of index sum $129-j$. Their dimensions must equal the independently computed character. Construct the exterior derivation directly from

\[
Ee_i=i e_{i-1},\qquad Fe_i=(26-i)e_{i+1}.
\tag{6}
\]

The verifier processes source supports. A replacement that collides with another index vanishes; a surviving adjacent replacement crosses no index and retains positive sign. It checks every coordinate of

\[
E_j\overline H_j=0,
\tag{7}
\]

not a sample, compressed residual, or author-supplied equation. Each target coordinate has at most ten predecessors, with coefficient at most $26$, so the complete unsigned accumulation is bounded by

\[
10\cdot26\cdot65520=17035200<2^{25}<2^{32}.
\tag{8}
\]

For the canonical integer lift $\widetilde H_j$, define

\[
H_{j,\mathbb Q}=P_j\widetilde H_j,
\qquad
P_j=\sum_{a=0}^{85-j}\frac{(-1)^aF^aE^a}{a!(2j+2)_a}.
\tag{9}
\]

The commutator identity

\[
EF^aE^a=F^aE^{a+1}+a(2j+a+1)F^{a-1}E^a
\]

gives adjacent cancellation in $EP_j$; its top term vanishes because the largest spin is $85$. Thus $EP_j=0$, and $P_j$ fixes every vector killed by $E$. Every denominator factor is at most $170$, hence a unit in $R$. By (7), the rational highest matrix (9) reduces to the entire retained bank. This does not require modular semisimplicity.

The rational lifts in (9) need not equal the author's original SHAKE-projected rational columns. They give the identical modular determinant witness for the original rational $C$. Compliance with the author's frozen seed list remains a separately reviewed author-source and execution-provenance claim. The independent reconstruction neither repeats the seed projection nor infers seed compliance from (7).

## Literal physical pairing

Normalize the top exterior coordinate by $[e_0\wedge\cdots\wedge e_{26}]_{\mathrm{top}}=1$. The physical pairing is

\[
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}},
\qquad x,y\in\Lambda^{10}V.
\tag{10}
\]

It is symmetric because ten is even. Perfect exterior duality identifies its radical with $\ker(C:\Lambda^{10}V\to\Lambda^{17}V)$. In particular, a zero diagonal in the exterior monomial basis is not a characteristic-zero alternating-form argument.

Put $We_i=(-1)^ie_{26-i}$. Then $W^2=1$, $\det W=1$, and $WC=C$. The raw Weyl pairing

\[
M_j(I,J)=[C\,e_I\,We_J]_{\mathrm{top}}
\tag{11}
\]

is symmetric on weight $j$. For an increasing ten-tuple $J$, reflection followed by sorting gives $We_J=(-1)^{j+1}e_{\rho(J)}$.

The independent construction iterates each nonzero septic support $S$ and enumerates ten-subsets $I$ of its twenty-element complement with sum $130-j$. Put

\[
T=\{0,\ldots,26\}\setminus(S\cup I),\qquad J=\rho(T).
\]

Its coefficient uses the **literal** parity of the concatenation $(S,I,T)$ and the Weyl sorting sign:

\[
(-1)^{\operatorname{inv}(S,I)+\operatorname{inv}(S\cup I,T)+j+1}C_S.
\tag{12}
\]

Here $\sum S=91$, $\sum I=130-j$, and $\sum T=130+j$, so $J$ has the required weight. Also $\operatorname{inv}(S\cup I,T)$ has parity $85-j$, reducing (12) to $(-1)^{\operatorname{inv}(S,I)}C_S$, consistently with the mathematical author plan. The implementation evaluates the unsimplified literal parity. Repeated occurrences use the same fixed coefficient value.

Each matrix coordinate has at most one completing support $S$. The verifier sorts all sparse rows, rejects duplicates, checks every index and canonical residue, and checks every transpose entry for exact symmetry. This coefficient-first complement enumeration is independent of an author kernel or projected target chart.

For a fixed row $I$, any six-subset of its seventeen-element complement determines at most one seventh index completing sum $91$. Every allowed seven-subset contains seven such six-subsets. Hence the enforced row cap is

\[
R_0=\binom{17}{6}/7=1768.
\tag{13}
\]

## Exact image, Gram, and determinant

The entire physical image bank is reconstructed as $F_j=M_j\overline H_j$. All sparse products and sums use uint64, with unreduced row bound

\[
1768\cdot65520^2=7589794867200<2^{43}<2^{64}.
\tag{14}
\]

Each image entry is reduced by integer remainder before conversion to binary64. The canonical image bytes are hash-bound. There is no floating-point sparse action in this independent implementation.

The separate independent arithmetic header computes every entry of

\[
B_j=\overline H_j^{\mathsf T}M_j\overline H_j
\tag{15}
\]

using explicit ordinary binary64 FMA on nonnegative canonical integer inputs. Its contracted panels have at most $4096$ rows. Its $4\times4$ output tiles retain the accepted independent two-lane summation order, followed by an exact horizontal addition and possible scalar tail. Each panel result is converted exactly to uint64, reduced by integer remainder modulo $65521$, and added as a canonical residue.

Four workers at most own disjoint output tile-row groups; there are no bank copies or shared output entries. Every entry keeps its original increasing panel order and original within-panel summation order. Each worker verifies round-to-nearest. All workers are joined before an exception is rethrown, including partial thread-launch failure. The exactness argument is entrywise and does not depend on worker scheduling.

Every product and every positive partial sum is an exactly represented integer, because

\[
\begin{aligned}
4096\cdot65520^2&=17583597158400<2^{44},\\
165821\cdot65520^2&=711848062598400<2^{50}<2^{53}.
\end{aligned}
\tag{16}
\]

The source requires IEEE binary64 with $53$ significand bits, rejects fast-math, validates every input as a canonical integer, and requires round-to-nearest mode. No external BLAS, mixed precision, subtractive fast matrix method, tolerance, or floating-point remainder is used. Synthetic scalar and ARM64 checks are implementation checks on small fixed arrays, not physical degree-ten tests. Compilation uses C++20, optimization, `-pthread`, `-fno-fast-math`, and `-ffp-contract=off`, with explicit FMA preserved.

After reconstructing both Gram triangles, the verifier checks complete symmetry, writes the full matrix for hashing, and retains its entire upper triangle in row order as uint32 little-endian. Its exact determinant routine receives the independently reconstructed matrix, chooses the first nonzero row at each pivot, swaps full rows, and performs uint64 modular multiplication and subtraction. It records every pivot row, raw pivot, row-swap sign through the determinant, and trailing update count. Author pivots are not inputs. A zero determinant or any earlier check failure stops the prescribed calculation; no replacement coefficient, prime, seed, or column is tried.

## Memory and retention

One authoritative highest-bank archive contains

\[
\sum_jw_jn_j=14041567823
\]

uint32 entries, or $56,166,271,292$ bytes. The verifier reads this archive in place, keeps one spin live, and creates no second highest-bank archive. Hash reads do not create an additional archive.

The main program frees the raising operator and target lookup after the complete highest check, frees the physical kernel after reconstructing its image, and frees the uint32 highest bank after conversion to binary64. The two large binary64 banks are freed before determinant elimination. The largest $w_jn_j$ is $587,850,892$, so overlapping uint32 $H$ and binary64 $H,F$ during conversion contribute at most $11,757,017,840$ requested bytes. Tuple lookups, the small coefficient, bookkeeping, allocator overhead, and runtime memory are additional. The kernel-construction row vectors and exact CSR reservations are released before that conversion phase. No dense raw-weight matrix is allocated.

The independently reconstructed complete Grams have $605,626,730$ entries. Their retained upper triangles contain $302,896,233$ entries, or $1,211,584,932$ bytes. Source and raising-target mask lists are retained as well. Per-spin coefficient, raising CSR, physical CSR, image, and full-Gram work files are hash-bound and then removed using file-only deletion; the supplied highest banks and independent proof triangles remain preserved.

The wrapper performs a static disk check using the retained numeric output, the largest single-spin scratch requirement, and a margin. It refuses existing output, verifies source and input bindings before and after execution, records measured resources and per-phase timing, and stops on the first failure. It does not promise a duration from static operation counts.

## Complete comparison and rational implication

All independent physical outputs must be complete before author Gram entries, determinants, or pivot values are read for comparison. A subsequent metadata adapter may identify the author's retained triangles and records without changing the frozen reconstruction. The final comparison checks every upper-triangle byte and determinant, binds both sides to their completed manifests, and separately records the comparison implementation and result. Seed-projection provenance remains the separately reviewed author claim.

For the rational lifts (9), every entry of the corresponding physical Gram lies in $R$ and reduces to (15). If every reconstructed determinant is nonzero modulo $65521$, it is nonzero over $\mathbb Q$. A linear combination of the selected rational highest vectors killed by $C\wedge-$ would pair to zero with all selected Weyl-transformed vectors, contradicting Gram nonsingularity. Thus the outgoing image contains at least $n_j$ independent highest vectors of each spin $j$.

Characteristic-zero equivariance and complete reducibility then give

\[
\operatorname{rank}(C:\Lambda^{10}V\to\Lambda^{17}V)
\ge\sum_j(2j+1)n_j=8433360.
\tag{17}
\]

The actual incoming image (2) remains inside the kernel because $C$ has odd degree and $C^2=0$. Hence

\[
\operatorname{rank}(C:\Lambda^{10}V\to\Lambda^{17}V)
\le\binom{27}{10}-2925=8433360.
\tag{18}
\]

Only a complete passing reconstruction and comparison would therefore establish equality and $H_C^{10}=0$ for the original rational coefficient. This argument assumes neither that the retained highest bank already complements the incoming image nor modular irreducible decomposition.

## Current boundary

This document is a staged verification specification and conditional proof. It certifies no degree-ten determinant or rank before execution. The sole accepted new physical premise available here is the incoming rank $2925$.

The strong septic27 conclusion and the common seed bridge remain conditional on the missing critical certificate. Even a passing finite certificate would not settle universal RC. No aggregate or existing accepted artifact is edited by this preparation, and no commit is made by this contributor.
