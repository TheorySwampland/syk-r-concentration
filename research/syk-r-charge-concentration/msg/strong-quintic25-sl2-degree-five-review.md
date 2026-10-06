# Fixed quintic25 degree-five review

Date: 2026-10-06. Reviewer: Lacia, `/root/critical_pfaffian`. Verdict: **PASS for the complete mathematical source, all 49 new source charts, and every retained physical proof minor**. The reviewed [complete theorem](strong-quintic25-sl2-degree-five.md) has SHA-256 `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522`.

For the single rational invariant quintic $C=C_0+C_1+C_2+C_3+C_4$ specified there, the certificate proves

$$
\operatorname{rank}(C\wedge-:\Lambda^5\operatorname{Sym}^{24}\mathbb Q^2\longrightarrow\Lambda^{10}\operatorname{Sym}^{24}\mathbb Q^2)=53129,
\qquad \operatorname{Ann}^5(C)=\mathbb QC.
$$

Consequently $H_C^p=0$ for every $0\le p\le5$, with the actual incoming line retained in degree five. The review establishes these full cohomology statements for this fixed coefficient, beyond the singlet conclusion of the previously accepted product theorem. It does not establish degrees six through ten, strong25, or an additional RC dimension.

## Independence and scope

The reviewer read the complete frozen prose and declarative plans first. Before receiving any author row selection or reading the new author generator, runner, certificate, or determinant values, the reviewer wrote and froze a separate Python/NumPy reconstruction. Its source hash was communicated before execution. After the author reported success, the reviewer received only a minimal file specifying physical target rows and provenance hashes, as expressly allowed by the agreed review scope. That file contained no source-chart coefficients, physical minor entries, or determinant values.

The independent program then rebuilt all 49 nonsinglet source charts and every entry of their selected physical square minors. It separately derived the singlet witness from the accepted stored product. This sole independent execution finished before the reviewer read the author's complete certificate, C++ generator, or Python runner. Both new author source files and the complete theorem were subsequently read in full. The author programs were never executed, compiled, or imported by the reviewer.

The author minimal row file used a different JSON key arrangement from the frozen independent reader and included the singlet rows. A separate, retained schema adapter renamed those keys and omitted the singlet record, because the latter witness was to be derived independently from the old stored product. It made no arithmetic or row-selection change. The independent numerical source stayed unchanged. Both the original minimal file and adapted input are bound below.

The reviewer had independently reconstructed and completely reviewed the earlier invariant-product package. The present calculation deliberately imports that accepted five-dimensional coefficient basis, its stored ten-row product witness, and the reviewer's old tuple and elimination function definitions. Importing the old Python module does not execute its old calculation. This is new independence from the present author implementation, not a claim that the old accepted coefficient basis was independently reconstructed a second time. Earlier common degree-ten reductions and the separate $\operatorname{Sym}^{12}\oplus4\operatorname{Sym}^2$ investigation supplied no new source coefficient or nonsinglet rank here.

A separate analytic helper, `/root/critical_pfaffian/q9_schur_criterion`, read the plans and checked the characteristic-zero lift, singlet sign, incoming line, and deduction of lower injection. It did not inspect the new author arithmetic or run a chart, rank, or character count. That helper previously checked the analytic scope of the accepted product theorem; this participation is disclosed rather than treated as an independent replay of that older package. The present reviewer also checked the complete mathematical argument in the final source.

The authorized reconstruction scope was all new source charts and complete retained proof minors. It did **not** include constructing all $59761085$ new raw image entries, independently discovering the earliest independent target rows, replaying the old product calculation, or rerunning the character-count program. No additional prime, coefficient tuple, rank target, or degree was tried. No aggregate, theorem source, or commit was changed. The Markdown style skill is applied.

## Source binding

Every digest below was checked against the retained file. Paths are relative to this review.

| Artifact | SHA-256 |
| --- | --- |
| [Complete theorem](strong-quintic25-sl2-degree-five.md) | `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522` |
| [Complete prose plan](strong-quintic25-sl2-degree-five-plan.md) | `8988c242e5d7b60407511b8a252ba998fb956c4a906e5466e0e7b6567bc03dbc` |
| [Declarative plan](strong-quintic25-sl2-degree-five-plan.json) | `9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2` |
| [Executed C++ generator](strong-quintic25-sl2-degree-five.cpp) | `0eeb0485eadc117d357ad16d889c598e4cc3512cb0207a9d0810d8d80daa6417` |
| [Author runner](strong-quintic25-sl2-degree-five.py) | `662a161911aeee5886a7415973eb92d033ee3060d22356fe688f6d0f6e1dec8e` |
| [Fixed generator input](strong-quintic25-sl2-degree-five-input.txt) | `df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59` |
| [Full author certificate](strong-quintic25-sl2-degree-five-certificate.json) | `1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c` |
| [Author run record](strong-quintic25-sl2-degree-five-run.json) | `bf2a5aa2a35ec93635d0c0e1713401adf3516f5cdc0806fdae6df8979d18d63c` |
| [Minimal author row selection](strong-quintic25-sl2-degree-five-row-selection.json) | `1da4507b10c7a57035f1a729ec90dda76fa86d5980a70227c0a3a1e698972b61` |
| [Schema adapter](strong-quintic25-sl2-degree-five-row-adapter.py) | `2a500147ac3522e91b8685f38d7d32dad9525516a844c6827c4870d7c4c7b98a` |
| [Adapted minimal input](strong-quintic25-sl2-degree-five-independent-row-input.json) | `3d0e4bb6196d80c01cad982d4bdc29e9402118f3f4399b17b9d8114ff5cee0e2` |
| [Frozen independent reconstruction](strong-quintic25-sl2-degree-five-independent.py) | `badcaab1b7ccad8c3f797905ed294d14018ed395138a43928312533417fe00ab` |
| [Independent result](strong-quintic25-sl2-degree-five-independent.json) | `80f4f5d789a141dc45062e85b819e0c6fcdeb2b847bea3bb58521295816befe3` |
| [Complete independent chart and minor archive](strong-quintic25-sl2-degree-five-independent.npz) | `17a370dacd52f966063696f304661f6a00feb7f9cdeed6e40a6f051175fec645` |
| [Entry comparison source](strong-quintic25-sl2-degree-five-comparison.py) | `8ca505d6dedd5ca39bd2ca38bcb8f2f79dbb17ba7fabe2aa5d1fb5588ee412fe` |
| [Entry comparison result](strong-quintic25-sl2-degree-five-comparison.json) | `17abea32dfd1cb8b98b4da7e9380db0569622f49c3d6ed3bcd985bdae3af0aa4` |
| [Accepted product theorem](strong-quintic25-sl2-product.md) | `53f9337062aa88274441779908a21c59f734fd26733c463a1ab8ea118abd3fcf` |
| [Accepted complete product review](strong-quintic25-sl2-product-review.md) | `5f553fa9bafbb226e94cd546fe5a3f41d537acadfc49d06d8ff4175f1a0c6d8c` |
| [Imported independent product source](strong-quintic25-sl2-product-independent.py) | `d7f87daf110b3f690222a6808430d08c8766e4f5f755fe8093caa0071567c84c` |
| [Imported independent product result](strong-quintic25-sl2-product-independent.json) | `71cf22a3e060db018a6df98c0c2e494a5f5e2bf12f8b85c8b614fb8cfda9b3ff` |
| [Imported independent product archive](strong-quintic25-sl2-product-independent.npz) | `9918685793809112736a58d739176e7cdd820a28a760a897ae860f22eaf1f558` |

## Fixed coefficient and source chart

The accepted rational invariant basis is normalized by the five free physical coordinates $1333,1369,1376,1391,1393$. Its integer weight-zero raising matrix has pivot determinant $39434$ modulo $65521$, so its prescribed rational chart lies in $\mathbb Z_{(65521)}$. Summing its five columns fixes $C$ before any new arithmetic. All five free coordinates of $C$ are one; in particular the rational form and its modular reduction are nonzero.

The independent sum has $1392$ nonzero reduced coefficients among the $1394$ physical weight-zero coordinates. Its canonical unsigned 32-bit little-endian coefficient-vector hash is `67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af`. The theorem correctly describes $1392$ as a modular support count and does not equate it with the support of the rational coefficient.

For each $j=1,\ldots,48,50$, the independent program enumerates all increasing five-tuples with index sum $60-j$ in lexicographic order. The raising matrix is the literal derivation induced by $Ee_i=ie_{i-1}$, with target index sum $59-j$. A replacement colliding with an existing index vanishes; every surviving adjacent replacement remains in the same position and has positive sorting sign.

Each source chart follows the frozen earliest-column, first-available-row Gauss–Jordan rule. The product of its original pivot values, with the row-swap sign, gives the determinant of the selected original square pivot matrix. The normalized free-coordinate identity then determines the chart uniquely. All 49 raising matrices have full row rank; all 49 source pivot determinants are nonzero. The spin-$50$ source is the specified one-dimensional chart with zero raising rows and empty pivot determinant one. Every complete raising equation and free-coordinate identity passes.

The full independently retained source charts contain $993492$ entries. Comparison checks every one against the author certificate, together with all source masks, pivots, free columns, row swaps, and determinant values. The observed chart dimensions agree with the frozen source multiplicities. The old five singlet dimensions and all reconstructed nonsinglet dimensions exhaust the source because

$$
5+\sum_{j\in\{1,\ldots,48,50\}}(2j+1)m_{5,j}=53130=\binom{25}{5}.
$$

This dimension identity and the actual highest-weight charts provide the needed characteristic-zero completeness check. No target decomposition and no finite-field semisimplicity assertion is required.

## Independent physical minor

The independent code does not apply $C$ to every source vector at every target coordinate. Instead, for each supplied physical ten-tuple $T$, it visits its $\binom{10}{5}=252$ five-element subsets $I$. The complementary five-tuple is $J=T\setminus I$. Only an invariant coefficient support with index sum $60$ contributes. It accumulates

$$
(C\wedge H_{j,b})_T
=\sum_{I\sqcup J=T}\epsilon(I,J)C_I(H_{j,b})_J.
$$

If the positions of $I$ in $T$ are numbered $0\le s_1<\cdots<s_5\le9$, then $\epsilon(I,J)=(-1)^{s_1+\cdots+s_5-10}$. This is the sign counting cross inversions between the left and right wedge supports. Thus the independent construction recovers each complete selected row directly from the physical coefficient definition and the newly constructed chart; it does not import the author's image coefficients or follow the author's support-pair loop.

Every supplied tuple is checked for strict order, length, allowed index range, and target weight. Its claimed lexicographic index is independently checked by counting bounded increasing tuple completions. These checks validate the row labels but do not claim that no earlier target row could have been selected.

The independent result retains all physical rows, every square-minor entry, and a separately computed modular determinant for all 49 blocks. Every minor is nonsingular. Their orders equal the respective full source multiplicities, including the largest order $57$. All source and witness data remain in the NPZ archive and JSON record.

## Imported singlet

Let $T$ denote the accepted invertible ten-row restriction of the product map from $\Lambda^2\langle C_0,\ldots,C_4\rangle$. For $i=0,1,2,3$, the coefficient of $C_a\wedge C_b$ in $C\wedge C_i$ is

$$
Q_{(a,b),i}=\delta_{b,i}-\delta_{a,i},\qquad a<b.
$$

The sign follows from the physical odd degree five. In particular the rows $(i,4)$ form $-I_4$, proving that $Q$ has rank four. The independent reconstruction reads only the old retained product rows and constructs $TQ$, without rebuilding that product map.

The earliest four independent rows within the accepted ten-row restriction are $0,1,2,4$. Their raw physical target row indices are $21,23,31,43$. The retained $4\times4$ minor has determinant $30596$ modulo $65521$. Every one of its sixteen entries agrees with the new author certificate, and comparison also checks the complete imported $10\times4$ restriction. The four vectors $C_0,\ldots,C_3$ complement $\mathbb QC$ since the coefficient of $C_4$ in $C$ is one.

## Complete comparison

After the independent run, the separate comparison script checked all $1394$ reduced coefficients of the fixed $C$, all $993492$ new chart entries, and all $57679$ physical square-witness entries including the singlet. All source and target masks, selected physical tuple lists, source pivots, free columns, row-swap counts, and source and witness determinants agree. The independent data also reconstruct the author's complete fixed input file byte for byte, including its imported singlet restriction and all block specifications.

No chart, rank, or determinant was recomputed during this comparison; it compares the retained independently computed arrays and scalar records. The comparison scope is every entry used in the proof certificates. It does not assert equality of every raw image entry discarded by the author or independently reproduce the author's earliest-row search across those full images. Neither assertion is needed: a nonzero square minor on any verified physical rows proves the required column independence.

## Characteristic-zero conclusion

For each integer raising matrix, the selected pivot determinant is a unit in $\mathbb Z_{(65521)}$. Therefore the normalized chart formula $-P_j^{-1}R_{j,\mathrm{free}}$, with identity free block, defines actual rational highest-weight vectors whose reductions are exactly the computed columns. Its verified full row rank fixes the kernel dimension over $\mathbb Q$. Characteristic-zero $SL_2$ representation theory identifies those kernels with the highest-weight multiplicity spaces.

The fixed rational $C$ is invariant by the accepted coefficient construction. Literal wedge multiplication is therefore equivariant. Each reconstructed physical minor belongs to that actual rational map and has a nonzero modular reduction, so its rational determinant is nonzero. Full source multiplicity injection holds for every nonsinglet, and the singlet restriction has rank four. Characteristic-zero equivariance yields

$$
\operatorname{rank}_{\mathbb Q}d_C^5\ge4+\sum_{j\in\{1,\ldots,48,50\}}(2j+1)m_{5,j}=53129.
$$

Since $C$ has odd degree and is nonzero, $C\wedge C=0$ supplies a kernel line. The whole source has dimension $53130$, so this lower bound is also the upper bound. Thus $\operatorname{Ann}^5(C)=\mathbb QC$. The argument uses semisimplicity only over characteristic zero, never for a modular representation.

For a nonzero four-form $\alpha$, choose a physical four-support $I$ with nonzero coefficient. The products $\alpha e_i$, with $i$ outside $I$, have an invertible diagonal restriction to the $21$ coordinates $I\cup\{i\}$. Hence $\dim(\alpha V)\ge21$. If $C\alpha=0$, all these products would lie in the one-dimensional $\operatorname{Ann}^5(C)$, a contradiction. Any nonzero exterior form in smaller degree has some nonzero extension to degree four; extending an annihilator remains an annihilator. Therefore $d_C^p$ is injective for every $0\le p\le4$.

The incoming space is zero in those degrees. In degree five it is exactly $d_C^0(1)=C$, the complete kernel just proved. This establishes the claimed full $H_C^p=0$ for $0\le p\le5$ with its actual boundaries, and the same statement after scalar extension to $\mathbb C$.

## Execution and plan compliance

The complete C++ and Python sources implement the fixed tuple, prime, ascending block order, normalized source charts, literal physical wedges, retained minors, and stop-on-first-failure rule specified by the plan. The runner checks its accepted input hashes and refuses overwriting its output artifacts. The observed run reaches all 49 blocks with no failure or retry. The independent review found no recipe deviation in this new calculation. The unused failure-branch deviation in the older product generator remains disclosed in that older review and is not present in the new degree-five loop.

The sole independent reconstruction took $13.79155358299613$ seconds with NumPy $2.5.3$. Its recorded maximum resident set size on Darwin was $352206848$ bytes. These are measurements of the independent selected-minor reconstruction, including its chart archive and elimination workspace.

The frozen author record reports $5.25$ seconds from the time utility, $4.53514$ seconds internally before writing the certificate, $5.26231808308512$ seconds from the wrapper, and $69402624$ bytes maximum resident set size. The reviewer read those measurements; it did not rerun the author process. The record's source-elimination update count $4217819705$, coefficient-pair count $891092976$, physical-image update count $265762322$, and image-rank update count $13066378$ match the final theorem. Their stated frozen count bounds and provenance checks pass. These observations are not forecasts for a higher-degree calculation.

## Acceptance boundary

The complete frozen theorem and all retained evidence pass without correction. The established result is one specified rational invariant quintic with degree-five rank $53129$, exact incoming kernel line, and full cohomology vanishing through degree five. It supplies the actual degree-ten incoming rank $53129$ for future work. The proposed degree-ten outgoing target $\binom{25}{10}-53129=3215631$ is stated correctly but is not certified here. There is no outgoing-rank computation in degrees six through ten and no strong25 or RC38 conclusion from this package.
