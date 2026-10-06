# Quintic25 invariant product review

Date: 2026-10-06. Reviewer: Lacia, `/root/critical_pfaffian`. Verdict: **PASS for the complete mathematical source and both executed certificates**, with the explicitly disclosed unused failure-branch deviation below. The reviewed [theorem source](strong-quintic25-sl2-product.md) has SHA-256 `53f9337062aa88274441779908a21c59f734fd26733c463a1ab8ea118abd3fcf`.

Both prescribed product maps are injective in characteristic zero. For every nonzero invariant quintic on $V=\operatorname{Sym}^{24}\mathbb C^2$, this proves exactly

$$
(H_C^4)^{SL_2}=(H_C^5)^{SL_2}=0.
$$

The degree-five incoming line is retained. Full low-degree exactness, strong25, and RC38 remain unproved by this package.

## Independence and scope

The reviewer first read the entire frozen declarative plan and complete count note and verified their specified hashes. The reviewer then wrote, froze, and ran a separate Python/NumPy reconstruction before reading the author's C++ generator, certificate, raw matrices, or numerical results. The independent run had already produced both full physical product matrices and all four determinant values when the author package became available. The author source was subsequently read in full but was never compiled, executed, or imported by the reviewer.

The reviewer had participated in earlier common degree-ten reductions and coordinated an independent review of the distinct strong-quintic25 package on $\operatorname{Sym}^{12}\oplus4\operatorname{Sym}^2$. Those earlier tasks supplied no coefficient, source chart, or product rank for the present $\operatorname{Sym}^{24}$ family. The reviewer did not contribute to the frozen product recipe, invariant coefficient construction, author generator, or its arithmetic. The final theorem source accurately incorporates the reviewer's disclosed comparison result and inactive-branch finding; those are audit findings, not prior participation in the submitted calculation.

A separate analytic helper, `/root/critical_pfaffian/q9_schur_criterion`, read the full plan and count note and independently checked the rational lift and precise cohomological scope. It did not read the physical generator or compute any chart, product, rank, or character count. The present reviewer separately checked those arguments in the complete theorem source.

Only the two authorized source raising charts and two prescribed product ranks were reconstructed, at the sole prime $65521$. No coefficient candidate, candidate sweep, second prime, larger physical differential, historical certificate, or count-program replay was used. The earlier Gaussian-binomial count check was not repeated. The actual source-chart dimensions needed here were independently verified by explicit physical basis construction. No source, aggregate, or commit was changed. The Markdown style skill is applied.

## Source binding

All paths are relative to this review. Every digest below was checked against the retained file.

| Artifact | SHA-256 |
| --- | --- |
| [Complete theorem](strong-quintic25-sl2-product.md) | `53f9337062aa88274441779908a21c59f734fd26733c463a1ab8ea118abd3fcf` |
| [Frozen declarative plan](strong-quintic25-sl2-product-plan.json) | `990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72` |
| [Complete count note](strong-quintic25-sl2-character-count.md) | `f569abcafd60a8b61a030732e4f840838c45a969baa581f1a5459df1ad93fd41` |
| [Executed author generator](strong-quintic25-sl2-product.cpp) | `26183f7a22c2b1ed2beda0b0237ae4d68da4c6e83f1fa7ac3aab57a2072663c0` |
| [Author certificate](strong-quintic25-sl2-product-certificate.json) | `9ef5f8f0220365960e264abd7cf58ba6c46133a2c021ed412bfcfd777e5bb4f9` |
| [Author degree-nine matrix](strong-quintic25-sl2-product-degree-nine.bin) | `81d87f31b01a9229becdbe2f735a9dbbc8f77e4cdf0159cce8f3273b8672f1e2` |
| [Author degree-ten matrix](strong-quintic25-sl2-product-degree-ten.bin) | `8a48b48996c1cefbf6a8aa48000d5fe3ef3712b86f3fa1677f3ab33f4ad256ea` |
| [Author run record](strong-quintic25-sl2-product-run.json) | `e0f8256f40dbe424bb4bf21e30b3ad0bd1394baf193d0de2e4b196eff564c402` |
| [Independent reconstruction](strong-quintic25-sl2-product-independent.py) | `d7f87daf110b3f690222a6808430d08c8766e4f5f755fe8093caa0071567c84c` |
| [Independent result](strong-quintic25-sl2-product-independent.json) | `71cf22a3e060db018a6df98c0c2e494a5f5e2bf12f8b85c8b614fb8cfda9b3ff` |
| [Complete independent array archive](strong-quintic25-sl2-product-independent.npz) | `9918685793809112736a58d739176e7cdd820a28a760a897ae860f22eaf1f558` |
| [Entry comparison script](strong-quintic25-sl2-product-comparison.py) | `625be089a341119192ce257723b1849880c5d08049835af411e3d0eada4a2592` |
| [Entry comparison result](strong-quintic25-sl2-product-comparison.json) | `8ed6fb7d4bf664da2b28e00d67e5982626ec865279dc8d3d6c2da585b367843a` |

The complete independent archive contains both source raising and lowering matrices, both full invariant bases, the complete source and target tuple orders, and both full raw product matrices. Its integer arrays allow direct entry comparison without any rank recomputation. The independent JSON retains every source pivot, free column, row interchange, raw pivot value, selected product row, selected square minor entry, and determinant.

## Physical invariant basis

The reconstruction uses the prescribed rational polynomial basis $e_i=x^{24-i}y^i$. The formulas $Ee_i=ie_{i-1}$ and $Fe_i=(24-i)e_{i+1}$ agree with its normalization. Degree-$p$ physical weight zero means index sum $12p$, and weight one means sum $12p-1$.

A bounded-composition recursion enumerated all increasing tuples in lexicographic order. Direct exterior derivation built the integer raising and lowering matrices: a repeated replacement is zero, and every other replacement is sorted with its exterior sign. In this adjacent-index situation the surviving replacement preserves its position, agreeing with the simpler positive-entry rule in the author generator.

The independent implementation follows the prescribed Gauss–Jordan rule: earliest available pivot column, first available nonzero row, normalization, and elimination from every other row. The product of unnormalized pivots, corrected for row interchanges, is the determinant of the original selected-column square submatrix. Each free coordinate is successively set to one, with the remaining free coordinates zero.

| Exterior degree | Raising size | Raising rank | Free column | Original pivot determinant modulo $65521$ |
| --- | --- | ---: | --- | ---: |
| $4$ | $358\times362$ | $358$ | $322,344,356,361$ | $40633$ |
| $5$ | $1389\times1394$ | $1389$ | $1333,1369,1376,1391,1393$ | $39434$ |

The original raising matrices contain respectively $1260$ and $5800$ nonzero integer entries. Multiplication of every normalized kernel column by the complete independently built raising and lowering matrices gives zero modulo $65521$. The free-coordinate identity matrices also prove independence of the four and five columns. The primality of $65521$ was checked directly by trial division.

After the independent run, the comparison verified all $362\cdot4+1394\cdot5=8418$ source coefficients against the author certificate. Every source mask, pivot column, free column, row-interchange count, and source determinant also agrees. The source coefficients were not taken from the author certificate for the reconstruction.

## Complete product reconstruction

The independent construction uses literal signed wedge multiplication on the physical source coefficients. For $A_5\otimes A_4$, it accumulates the outer product of the two coefficient rows at each disjoint pair of supports, producing all twenty columns together. For $\Lambda^2A_5$, it visits unordered disjoint quintic supports and uses

$$
c_a(I)c_b(J)-c_a(J)c_b(I),\qquad a<b.
$$

The minus sign is forced by the odd physical degree five. This differs from the author's column-by-column ordered-support construction and introduces neither a factor of two nor a divided-power normalization. Both implementations use the sign counting pairs $i>j$ between the ordered left and right supports.

All target weight-zero tuples were independently enumerated in the prescribed order. No target highest-weight basis or target raising rank was constructed. Integer accumulation in the independent implementation stays within signed 64-bit range by the explicit support-pair bounds; it then reduces modulo the fixed prime. The author implementation reduces each update immediately. Its multiplication uses 64-bit intermediates, and its smaller additions and subtractions stay within their unsigned 32-bit bounds.

| Physical target degree | Full matrix size | Reconstructed rank | Nonzero matrix entry | Selected determinant |
| --- | --- | ---: | ---: | ---: |
| $9$ | $45207\times20$ | $20$ | $895720$ | $33099$ |
| $10$ | $70922\times10$ | $10$ | $699352$ | $6387$ |

An incremental exact row-space basis selected the earliest independent raw rows. A separate plain-Python modular elimination computed each retained square determinant. The selected row lists are

$$
\begin{split}
p=9:\;&0,2,4,7,9,43,45,48,50,53,59,75,78,80,83,90,115,128,1028,1141,\\
p=10:\;&21,23,31,33,43,45,48,50,319,324.
\end{split}
$$

The two nonzero square minors attain the respective column dimensions, so these are exact ranks. The author certificate lists the same rows, physical row masks, and determinant values.

The subsequent comparison checked **all $1613360$ physical product entries**, not just these minors. It also checked every entry of both selected square minors, their complete row lists, and both determinant values against the independent result. Converting the independent arrays to unsigned 16-bit little-endian row-major data reproduces both author binary-file hashes exactly. No rank was rerun during that comparison.

The independently retained unsigned 32-bit little-endian row-major matrix hashes are:

| Target degree | Canonical independent matrix SHA-256 |
| --- | --- |
| $9$ | `9291f74e4445c760a73ec4d494c9769775aa2d3cf1edc024b2cce3dcdf942a13` |
| $10$ | `5bb7ad5e874ae6e27ba4363112b934a6e77378a37b877e2d4b3e7530e8f4f25b` |

## Characteristic-zero lift

For either integer raising matrix $R$, let $P$ be its original pivot-column square matrix. The verified determinant is a unit in $\mathbb Z_{(65521)}$. Consequently $P^{-1}$ exists over that local ring. Setting the free-coordinate block to the identity and the pivot block to $-P^{-1}R_{\mathrm{free}}$ gives a uniquely specified rational kernel basis whose reduction is exactly the computed modular chart.

Full row rank modulo $65521$ implies full row rank over $\mathbb Q$. The rational kernels therefore have dimensions four and five; they are not hypothetical kernels inferred solely from a modular multiplicity count. In a finite-dimensional characteristic-zero $SL_2$ representation, a weight-zero vector killed by $E$ is a sum of highest-weight-zero vectors and hence is invariant. This identifies the rational kernels with the entire spaces $A_4$ and $A_5$. Rational annihilation by $F$ follows from this argument. The separate modular lowering checks are useful consistency checks, not a replacement for the characteristic-zero argument.

Literal wedge multiplication of these rational basis vectors has entries in $\mathbb Z_{(65521)}$. Each selected determinant reduces to the verified nonzero field value, so it is nonzero over $\mathbb Q$ and hence over $\mathbb C$. This proves injectivity of the entire two product maps, rather than a lower rank at one selected quintic coefficient. The exact tuple order and pivot formula supply the rational coefficient definition without expanding large rational denominators.

## Fixed coefficient and incoming boundary

Fix any nonzero $C\in A_5$. The map $A_4\to A_5\otimes A_4$, $\alpha\mapsto C\otimes\alpha$, is injective. Composing it with the verified tensor-product injection proves that no nonzero invariant quartic annihilates $C$.

The abstract vector-space map $A_5\to\Lambda^2A_5$, $\eta\mapsto C\wedge\eta$, has kernel exactly $\mathbb CC$. The verified exterior-square injection then proves that the kernel of actual physical multiplication by $C$ on $A_5$ is exactly this line. This distinguishes the abstract exterior square of the five-dimensional coefficient space from its image inside $\Lambda^{10}V$.

In degree four, the incoming chain space has degree $-1$ and is zero. In degree five, the incoming map is $\Lambda^0V\to\Lambda^5V$, $1\mapsto C$, with image exactly $\mathbb CC$. Since $C$ is invariant, the complex is $SL_2$ equivariant, and invariants are exact in characteristic zero. Thus these invariant kernels modulo their actual invariant boundaries give precisely

$$
(H_C^4)^{SL_2}=0,\qquad (H_C^5)^{SL_2}=0.
$$

This holds for every nonzero invariant $C$, with no genericity qualification. It says nothing about nontrivial irreducible summands of those cohomology groups. In particular, the ten-column product map has physical target degree ten but concerns the differential **from degree five**; it does not certify the outgoing degree-ten differential or its incoming-corrected middle pairing.

The source's failure caveats are also correct. A deficient modular rank need not be a rational deficiency. Even a true rational product kernel need not contain a nonzero decomposable tensor $C\otimes\alpha$ or decomposable bivector $C\wedge\eta$, so failure of this sufficient product test would not itself give a fixed-coefficient annihilator.

## Execution record and inactive branch

The independent reconstruction completed once in $4.267293292097747$ seconds using NumPy $2.5.3$. The recorded `getrusage` maximum resident set size was $350306304$ bytes on Darwin. Those are observed measurements for this implementation and include its full-array retention and vectorized elimination workspace. They are not cost forecasts for larger charts.

The author run record reports $1.38$ seconds from the time utility, $0.630315$ seconds internally before the certificate write, $1.3924579170998186$ seconds from its wrapper, and $21184512$ bytes maximum resident set size. These were read from the frozen author record, not independently remeasured by rerunning its generator. The two raw author matrices occupy exactly $3226720$ bytes. The retained nonzero-coefficient support-pair counts, $9054474$ and $18205835$, agree with the invariant coefficient arrays and their sum is below the frozen bound $29524920$.

The executed C++ source has one precise unused deviation from the frozen plan. Its `main` constructs the degree-ten product only if the degree-nine product is full rank. The final plan's `conclusion_boundary.failed_modular_rank` instead says to “finish only the other already-prescribed product rank if it has not yet been computed, and stop”; its `rank_and_evidence.execution_boundary` also requires stopping after the two prescribed ranks. The author source therefore would not follow that instruction on a first-product deficiency.

Both authorized products actually ran and attained full rank, so that branch was never used. The final theorem source discloses the deviation accurately. The executed source, outputs, and hashes remain unchanged; no correction or reexecution is required to establish the actual certificates. This review does not certify the generator's deficient-first-map behavior as compliant with the plan.

## Acceptance

The complete frozen theorem, rational source-chart definition, all invariant basis coefficients, both entire physical product matrices, nonzero minors, and characteristic-zero implications pass. The exact scope is the two invariant annihilator statements and their singlet cohomology consequence for every nonzero member of the five-dimensional invariant quintic family. No full degree-five rank, degree-ten maximal rank, strong25 witness, RC38 extension, or universal RC conclusion follows.
