# Fixed septic27 degree-ten certificate

Date: 2026-10-08. Author: Lacia. Status: complete proposed certificate and implementation contract, submitted for independent preflight review before any critical physical execution. One fixed coefficient has passed the author and independent degree-three incoming calculations; their complete proof review is being finalized separately. The present critical rank remains untested. This source is conditional until all 85 critical blocks and their independent reconstruction pass.

## Same coefficient and actual quotient

Work over $R=\mathbb Z_{(65521)}$ and $V=\operatorname{Sym}^{26}\mathbb Q^2$. The fixed rational invariant $C=P_{7,0}v\in\Lambda^7V$ is defined by the exact SHAKE recipe and rational projector in the [candidate proof](strong-septic27-sl2-candidate.md). The input to this calculation is its retained [coefficient text](strong-septic27-sl2-candidate-artifact/coefficient.txt), SHA-256 `95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798`. Its complete 19,138-entry uint32 vector has SHA-256 `774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327`; 19,136 entries are nonzero modulo the prime.

The same-coefficient incoming premise is

\[
C\wedge-:\Lambda^3V\hookrightarrow\Lambda^{10}V,
\qquad I_C=C\Lambda^3V,\qquad \dim I_C=2925.
\tag{1}
\]

Its retained 35 small Gram certificates and independent reconstruction are separate evidence. The critical calculation may be launched only after that complete source-bound review passes. A different invariant coefficient, an arbitrary modular lift, or a generic incoming dimension would not supply (1) for this calculation.

Define the actual symmetric pairing

\[
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}},
\qquad x,y\in\Lambda^{10}V,
\qquad [e_0\wedge\cdots\wedge e_{26}]_{\mathrm{top}}=1.
\tag{2}
\]

Perfect exterior duality identifies its radical with $\ker(C:\Lambda^{10}V\to\Lambda^{17}V)$. Oddness gives $C^2=0$, hence $I_C\subseteq\operatorname{rad}A_C$. The desired outgoing rank and cohomology are therefore

\[
\boxed{\operatorname{rank}A_C=8433360=\binom{27}{10}-2925,
\qquad H_C^{10}=0.}
\tag{3}
\]

The pairing is symmetric because ten is even. A zero diagonal on exterior basis monomials does not make it alternating over $\mathbb Q$.

## Character and highest-weight certificate

Let $D_j=\operatorname{Sym}^{2j}\mathbb Q^2$, and denote its multiplicity in $\Lambda^kV$ by $m_{k,j}$. Put

\[
b_j=m_{3,j},\qquad n_j=m_{10,j}-b_j,\qquad
w_j=\dim(\Lambda^{10}V)_j.
\tag{4}
\]

Here $b_j$ is the actual incoming multiplicity by (1). The [independently counted character](strong-septic27-sl2-degree-ten-feasibility.md) and literal arrays in the [implementation](strong-septic27-sl2-degree-ten.cpp) give

\[
\sum_jn_j=165736,\quad \sum_j(2j+1)n_j=8433360,
\quad \max_jw_j=165821,\quad \max_jn_j=4976.
\tag{5}
\]

There are 85 active spins $0,\ldots,83,85$. The spin-84 highest multiplicity is zero, but its one-dimensional raw weight bank is retained for the projector. Raw weight-$j$ rows are all increasing ten-tuples with index sum $130-j$, in lexicographic order. The largest spin is 85.

For each active $j$, prescribe exactly $n_j$ integer raw vectors $v_{j,a}$, $0\le a<n_j$, using SHAKE256 of the ASCII string

```text
syk-r-charge-concentration/strong-septic27/p10-dense-v1/projected-c7-v1
```

followed by one NUL byte, uint32 little-endian $j$, and uint32 little-endian $a$. Request $2w_j$ bytes. Consecutive pairs interpreted as little-endian uint16 values and reduced to $0,\ldots,65520$ define the integer raw coordinates. This fixes the entire list before execution; no candidate replacement is permitted.

On weight $j$, use

\[
P_j=\sum_{k=0}^{85-j}\frac{(-1)^kF^kE^k}{k!(2j+2)_k},
\qquad Ee_i=i e_{i-1},\quad Fe_i=(26-i)e_{i+1},
\tag{6}
\]

and set $H_j=(P_jv_{j,a})_a$. The identity (3) in the candidate proof gives $EP_j=0$ and $P_j|_{\ker E}=1$. Every denominator factor is at most 170, hence a unit of $R$. The program evaluates this rational projector modulo the prime and checks the complete equation $E\overline H_j=0$ for every batch. It retains every column, not a digest-only sketch.

For an independent verifier, the full retained highest equation suffices to define rational columns $P_j\widetilde H_j$ reducing to the retained modular bank, where $\widetilde H_j$ is the canonical integer lift. These need not equal the author's original rational columns, but give the identical modular determinant witness for the same rational $C$. Compliance with the prescribed SHAKE list is separately bound by the reviewed author implementation and execution provenance; a highest equation alone does not prove seed compliance.

## Literal Weyl pairing

Let $We_i=(-1)^i e_{26-i}$. Then $W^2=1$, $\det W=1$, and $WC=C$. Consequently

\[
M_j(I,J)=[C\,e_I\,We_J]_{\mathrm{top}}
\tag{7}
\]

is symmetric on the raw weight-$j$ space. If $\rho(J)$ is the reflected support restored to increasing order, then

\[
We_J=(-1)^{130-j+45}e_{\rho(J)}=(-1)^{j+1}e_{\rho(J)}.
\]

The entry vanishes when $I\cap\rho(J)\ne\varnothing$. Otherwise let $S$ be the unique seven-element complement. Its sum is $91$. Literal top sorting contributes $\operatorname{inv}(S,I)+85-j$; the two additional parity terms cancel, leaving

\[
\boxed{M_j(I,J)=(-1)^{\operatorname{inv}(S,I)}C_S.}
\tag{8}
\]

The implementation constructs exactly these entries with shared coefficient values, checks every transpose entry, and forms the complete Gram

\[
B_j=H_j^{\mathsf T}M_jH_j\quad\text{of order }n_j.
\tag{9}
\]

It checks full Gram symmetry and retains its complete upper triangle, together with pivot rows and values from exact modular elimination. No rank is inferred from the position of a zero pivot.

If every $\det\overline B_j$ is nonzero, the corresponding rational Gram has nonzero determinant. In characteristic zero, (2) is invariant and different irreducible types pair orthogonally. On each $D_j$-isotypic component, Weyl pairing of highest vectors is a nonzero scalar multiple of its multiplicity-space pairing. Its radical already contains the $b_j$ incoming multiplicity directions, so that pairing has rank at most $m_{10,j}-b_j=n_j$. The nonsingular order-$n_j$ Gram proves equality. Summing the weighted ranks gives (3). This argument does not assume that the chosen highest columns form a complement in advance, and uses no modular semisimplicity.

## Exact arithmetic and memory

All modular inputs are canonical nonnegative residues. For one raw row of (8), any six-subset of the 17-element complement determines at most one completing orbital of a weight-zero seven-subset. Each allowed seven-subset contains seven six-subsets, so the row support is at most

\[
R_0=\binom{17}{6}/7=1768.
\tag{10}
\]

The sparse multiplication accumulates nonnegative products in binary64, with bound

\[
1768\cdot65520^2=7589794867200<2^{43}.
\]

It checks integer-valued, finite output, converts exactly to int64, and reduces modulo the prime before the Gram multiplication. The largest Gram dot then satisfies

\[
w_j65520^2\le711848062598400<2^{50}<2^{53}.
\tag{11}
\]

Every partial sum is nonnegative and no larger than the complete dot. The fixed ordinary binary64 FMA implementation therefore represents every product and partial sum exactly. It uses neither mixed precision nor an undocumented BLAS kernel. Compile-time IEEE checks, forbidden fast-math, round-to-nearest validation, full input-residue checks, complete integer-output checks, and modular symmetry checks are retained. The backend uses four fixed workers on disjoint output tiles. Synthetic edge and padding tests are recorded separately and do not evaluate the physical coefficient or pairing.

The projector gather sum is at most $10\cdot26\cdot65520=17035200$, safely uint32. All modular products use uint64. Masks and local CSR indices fit uint32; aggregate work and storage counts use uint64. No coefficient arithmetic is inferred from a floating-point tolerance.

The main implementation removes the unused uint32 image bank from the old quintic version and frees the uint32 highest bank after its complete archival write and canonical conversion to binary64. With the otherwise unchanged allocation scheme, the [static count](strong-septic27-sl2-degree-ten-feasibility.md) bounds named dominant live arrays by **12,491,624,112 bytes = 11.6337 GiB**. This includes basis/cache, CSR reserves, both binary64 physical banks, both Gram arrays, and backend packing space. The separate batch projector phase does not exceed this peak. Small bookkeeping, allocator/runtime overhead, and other processes are outside that payload estimate; actual peak RSS is recorded.

One complete uint32 highest-bank archive occupies 56,166,271,292 bytes. The Gram triangles occupy 1,211,584,932 bytes and active raw masks 17,204,208 bytes, for 57,395,060,432 bytes total before small metadata. Independent reconstruction reads this same immutable bank; a second 56 GB bank copy is unnecessary. Existing quintic banks are preserved. The launcher checks available disk before starting, binds every implementation and coefficient hash, and records resource and artifact metadata.

## Execution and retention

The only physical command is

```sh
<executable> --execute-fixed-septic27 <accepted-coefficient.txt> <new-artifact-directory>
```

The program refuses an existing artifact directory. It processes spins in descending order $85,83,\ldots,0$. After the first zero determinant, failed exactness check, or runtime error, it writes its terminal record and stops; no later block, alternate seed, prime, or coefficient is tried. A zero selected Gram is not a proof of a physical rank defect. A successful result requires all 85 blocks and weighted rank 8,433,360, followed by complete independent physical reconstruction and proof review.

The C++ input reader verifies the coefficient's dimension, ordering, weight, Weyl symmetry, and modular support. The exact coefficient identity is additionally enforced by the launcher's SHA-256 comparison with the first section. A file matching only those structural checks cannot silently replace the bound input.

The source and revised headers are distinct files; all accepted quintic files remain unchanged. The SHAKE header is reused read-only. Compilation uses

```sh
clang++ -std=c++20 -O3 -fno-fast-math -ffp-contract=off -Wall -Wextra research/syk-r-charge-concentration/msg/strong-septic27-sl2-degree-ten.cpp -o <executable>
```

Before launching, independent preflight must bind the complete mathematical source, main program, revised headers, synthetic checks, coefficient input, and accepted incoming review. Execution provenance additionally binds the actual executable and build command. Highest banks, full Gram triangles, source masks, every block record, final generator certificate, log, and hash manifest are retained. Source-bound independent reconstruction is a separate required step, not replaced by the author's checks.

## Conditional research consequence

If (3) is established, the accepted [common seed bridge](common-degree-ten-seed-bridge.md) intersects the nonempty degree-ten vanishing open with the accepted full-space GCW27 open. Exterior duality then gives strong support $[11,16]$. The same bridge supplies a common maximal-rank quadratic with depth two and the actual thirteen-variable repaired extension, proving septic RC at $N=40$. These conclusions use the same established existence premise; they do not assert that the original invariant coefficient itself has every required lower gap or port.

Until the critical certificate and its independent reconstruction pass, the strong septic27 premise and the resulting RC extension remain unproved. Even a passing certificate is a finite improvement and does not settle the universal conjecture.
