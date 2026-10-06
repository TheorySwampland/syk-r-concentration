# Independent degree-ten witness audit plan

Date: 2026-10-06. Author: Lacia, `/root/critical_pfaffian`. Status: frozen prospective verification specification, before independent implementation and before any author degree-ten code or output has been read. Root authorized implementation only. No physical degree-ten execution is authorized by this document.

The independent audit will validate every retained highest-vector entry through its full raising equation, independently reconstruct every physical paired-matrix entry, and recompute every determinant. It will not repeat the original seed-projection calculation. Mathematical certification of the retained witness and review of the author's fixed-seed execution provenance are separate conclusions.

## Frozen input

The complete author feasibility plans were read, including every block record and storage specification, and their hashes checked:

| Input | SHA-256 |
| --- | --- |
| [Complete degree-ten plan](strong-quintic25-sl2-degree-ten-plan.md) | `7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3` |
| [Declarative degree-ten plan](strong-quintic25-sl2-degree-ten-plan.json) | `cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549` |
| [Accepted fixed-coefficient input](strong-quintic25-sl2-degree-five-input.txt) | `df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59` |
| [Accepted degree-five theorem](strong-quintic25-sl2-degree-five.md) | `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522` |
| [Complete degree-five review](strong-quintic25-sl2-degree-five-review.md) | `37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d` |

The coefficient is the same all-ones rational invariant quintic, and the sole prime is $p=65521$. The canonical uint32 little-endian coefficient-vector hash is `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`. The accepted input supplies its 1394 masks and coefficients only; no old physical map will be rerun.

The 75 active spins are processed in descending order $75,73,72,\ldots,0$. For each spin, $w_j$, $n_j$, and the actual incoming multiplicity $b_j$ are imported from the frozen plan and accepted degree-five result. The reviewer will not rerun a character-count program. Physical tuple enumeration for the new witness will independently verify the dimensions required by the plan when execution is separately authorized.

## Independence boundary

The independent implementation will be written and frozen before any author degree-ten generator, runner, numerical result, or retained bank is inspected. A later minimal manifest will identify only the retained $H_j$ files, shapes, and hashes. If the author's certificate schema differs, a separate metadata adapter may translate those fields without changing any mathematical calculation. The audit reconstruction will not need author Gram entries or determinant values as inputs.

The reviewer performed the accepted degree-five review and therefore imports its fixed coefficient and incoming ranks as accepted evidence. This is not a second independent reconstruction of that older coefficient package. An uninvolved analytic helper has checked the complete new plan's projector, Weyl signs, rational lifting, and full-space open-intersection argument, without inspecting arithmetic or constructing a physical object.

The proposed independent implementation has three new sources: a C++ physical verifier, a separate C++ arithmetic header, and a Python orchestration and provenance wrapper. The arithmetic contributor has been instructed not to inspect author degree-ten code or outputs. No author implementation will be imported or executed by this audit.

## Complete retained-vector check

For each spin, enumerate increasing ten-tuples in lexicographic order with index sum $120-j$, using a bounded recursive enumeration. Independently enumerate the adjacent target weight with index sum $119-j$. The latter includes weight 74 when checking spin 73 even though there is no active Gram block at spin 74. At spin 75 the raising target is empty.

Read $H_j$ in the specified column-major uint32 little-endian format. Verify its exact file length, shape, every residue range, and SHA-256. Every column has exactly the independently enumerated raw tuple order; this order is also retained by a canonical mask-vector hash.

Construct the raising operator directly from $Ee_i=ie_{i-1}$ as an exterior derivation. Collision terms vanish; surviving adjacent replacements preserve the ordering sign. The independent operator records its exact source and target tuple orders and all nonzero integer coefficients. Check every entry of $E_jH_j$ modulo $p$, without sampling or supplied residuals. An output row has at most ten predecessors with coefficient at most 24, so its canonical-residue sum is at most $240(p-1)=15724800$ and fits uint32 exactly.

This validates the entire retained bank as a highest-vector witness. Indeed, let $\widetilde H_j$ be its canonical integer lift. The formal projector

$$
P_j=\sum_{k=0}^{75-j}\frac{(-1)^kF^kE^k}{k!(2j+2)_k}
$$

has all denominators units in $\mathbb Z_{(65521)}$, satisfies $EP_j=0$, and fixes every modular vector killed by $E$. Thus $P_j\widetilde H_j$ is an actual rational highest-vector matrix reducing to the retained $H_j$. This proof uses the explicit projector identity, not modular semisimplicity or a replay of the original projection chain.

It does not establish equality with the originally prescribed SHAKE256-seeded projection. That separate provenance claim will be reviewed against the complete frozen author implementation and execution record after independent code freeze, and reported as such.

## Independent physical kernel

Use $We_i=(-1)^ie_{24-i}$ and the normalized top exterior coordinate. For every raw pair,

$$
M_j(I,J)=\operatorname{top}(C\wedge e_I\wedge We_J).
$$

The independent construction will iterate each nonzero quintic support $S$ and enumerate ten-subsets $I$ of its twenty-element complement having the required weight. The remaining ten-subset is $T=\{0,\ldots,24\}\setminus(S\cup I)$, and $J=\rho(T)$ in increasing order. This differs from the author's proposed row-by-coefficient intersection loop. The coefficient is determined by literal permutation parity of the concatenated supports and the Weyl sign $(-1)^{j+1}$.

One matrix coordinate has at most one contributing quintic support. Unexpected duplicate coordinates are an error rather than an opportunity to hide a construction difference. Sort the complete sparse matrix, verify every index and canonical residue, and check its complete exact symmetry. Record the actual nonzero count and hashes of its canonical CSR arrays. No target highest-weight chart is used.

The elementary row bound is 273. Compute $F_j=M_jH_j$ using unsigned integer products and sums, reducing each complete row dot product modulo $p$ before any Gram contraction. Every unreduced sum is bounded by $273(p-1)^2<2^{41}$, so uint64 arithmetic is exact. Store the reduced $F_j$ values as exactly represented binary64 integers. Record a canonical residue hash of the complete independently computed image bank.

## Arithmetic contract for the complete Gram

Compute all entries of $B_j=H_j^TF_j$, including both triangles. The independent backend will be a separately written explicit binary64 FMA kernel, not an external BLAS or a copy of an author's backend. Convert only canonical residues to binary64. Use fixed 4096-row contracted panels, cache tiles of independent output entries, and positive-zero accumulators.

Within a panel an accumulator uses only correctly rounded full-binary64 products, sums, or FMA of nonnegative canonical integers. An ARM64 implementation may use the explicit `vfmaq_f64` intrinsic; a scalar tail or portable path uses `std::fma`. Separate nonnegative SIMD-lane accumulators may be added horizontally. No subtractive matrix algorithm, mixed precision, reciprocal scaling, or floating reduction is allowed. Each panel result is converted exactly to uint64, reduced by integer remainder modulo $p$, and added modulo $p$ to the uint32 Gram matrix.

The panel bound is

$$
4096(p-1)^2=17583597158400<2^{44},
$$

and even a complete raw dot has bound

$$
70922(p-1)^2=304458954508800<2^{49}<2^{53}.
$$

Every individual product and positive intermediate sum is therefore an exactly represented integer. The independent source must assert IEEE binary64 with 53 significand bits, reject fast-math compilation, and require round-to-nearest mode. The planned compiler flags are C++20, optimization, `-fno-fast-math`, and `-ffp-contract=off`; explicit FMA remains explicit. The final compiler, flags, architecture, and generated double-precision FMA instructions will be recorded before any physical execution.

This is a source-auditable arithmetic contract, not an inference from numerical agreement, symmetry, integrality, or selected examples. Compilation and constant toy arithmetic checks are implementation checks only; no degree-ten physical vector or matrix is used for them.

After contraction, verify complete symmetry. Retain the independently reconstructed upper triangle in the prescribed uint32 little-endian row order. The later comparison will check every archived author Gram entry byte for byte, and the independent full-matrix hash will bind the lower triangle as well.

## Exact determinant

Perform separate exact modular forward elimination on the independently reconstructed full Gram matrix. At each column choose the first available nonzero row, record its index and the raw pivot, swap complete rows, and eliminate below using uint64 modular multiplication and subtraction. Record row swaps, every pivot, the determinant, and actual trailing-update count. No floating determinant or probabilistic rank check is permitted.

The product of the raw pivots, corrected for row-swap parity, is the determinant of the independently reconstructed matrix. A nonzero value certifies the entire order-$n_j$ restriction. Author determinant and permutation records are compared only after these independent results exist; supplied pivots are not used to establish nonvanishing.

## Storage and output

The retained author $H$ input comprises $2516169063$ uint32 entries, or $10064676252$ bytes across all blocks. Only one block is live at once. Its largest bank has $116687310$ entries. The audit may retain uint32 $H$ and binary64 $H,F$ simultaneously, plus the complete uint32 Gram, exact-elimination copy, sparse physical kernel, and tuple indexes. These explicit banks are within a few gigabytes; actual resident memory will be measured, and no unverified duration is promised.

The independent Gram upper triangles total $58728390$ residues, or $234913560$ bytes. The complete reconstructed Gram matrices contain $117387251$ entries across all spins. The audit retains those triangles, complete pivot records, all shape and coefficient bindings, canonical tuple/operator/kernel/image hashes, full Gram hashes, commands, build/runtime identity, and per-phase elapsed time and memory observations. It need not duplicate the ten-gigabyte retained $H$ archive because every original input bank is itself bound and preserved.

The wrapper will refuse to overwrite existing independent output. It will emit progress at block and phase boundaries, retain completed evidence, and stop at the first failed binding, residual, symmetry check, entry comparison, or determinant. A failure authorizes neither repair of the supplied witness nor another seed, candidate, coefficient, prime, degree, or method.

## Acceptance scope

All 75 nonzero determinants, with the accepted incoming multiplicities and exact $C^2=0$, imply $H_C^{10}=0$ for the fixed rational $C$. The physical rank is then $3215631$. Intersecting the resulting nonempty open in the full quintic coefficient space with the accepted full-space GCW25 open gives existential support $[11,14]$. The witness in that intersection may differ from the invariant $C$; the audit will not claim vanishing in degrees six through nine for this fixed form.

Before any physical execution, the independent implementation and its arithmetic contract must be frozen, the required author retained artifacts must exist, and root must separately authorize the audit run. No physical candidate, source tuple list, operator, kernel, image, Gram matrix, determinant, or new character count has been constructed in preparing this specification.
