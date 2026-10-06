# Degree-five exactness for a fixed invariant quintic on 25 variables

Date: 2026-10-06. Author: Lacia. Status: one fixed modular calculation completed, with a separate reconstruction reporting agreement; prepared for fresh whole-source review. This note proves the stated degree-five rank and lower injection after its certificates are checked. It does not assert strong25 or a new RC dimension.

## Result

Let \(V=\operatorname{Sym}^{24}(\mathbb Q^2)\), with the rational polynomial basis \(e_i=x^{24-i}y^i\), \(0\le i\le24\). Let \(C_0,\ldots,C_4\) be the ordered rational invariant quintics specified by the normalized source chart in the accepted [product theorem](strong-quintic25-sl2-product.md) and its [complete independent review](strong-quintic25-sl2-product-review.md). Define the single fixed rational form

\[
C=C_0+C_1+C_2+C_3+C_4.
\tag{1}
\]

Then

\[
\boxed{\operatorname{rank}(C\wedge-:\Lambda^5V\to\Lambda^{10}V)=53129
=\binom{25}{5}-1.}
\tag{2}
\]

In particular,

\[
\operatorname{Ann}^5(C)=\mathbb QC,\qquad H_C^5=0,
\tag{3}
\]

and \(C\wedge-\) is injective in every degree \(0\le p\le4\). All the resulting cohomology groups \(H_C^p\), \(0\le p\le5\), vanish with their actual incoming spaces retained.

These statements concern the fixed form (1). No new coefficient was chosen after seeing a rank, and no other prime was tried. The outgoing maps in degrees six through ten were not computed.

## Frozen coefficient and plan

The [complete plan](strong-quintic25-sl2-degree-five-plan.md) and [declarative count specification](strong-quintic25-sl2-degree-five-plan.json) were frozen and read before implementation. They fix the all-ones tuple in (1), the prime \(65521\), the imported singlet witness, the 49 remaining spin blocks in increasing order, the source RREF chart, and the stop-on-first-failure rule. The projector alternative in the plan was not used.

The coefficient basis is specified over \(\mathbb Z_{(65521)}\) by the original integer raising matrix on weight-zero quintics. Its earliest-column pivot submatrix has determinant \(39434\) modulo \(65521\). Its free columns are

\[
1333,\ 1369,\ 1376,\ 1391,\ 1393
\]

in zero-based lexicographic physical-tuple order. Setting the free-coordinate block to the identity defines the five rational columns, without expanding their rational denominators. The accepted product review establishes that these are the entire invariant quintic space and verifies all their reduced coefficients.

The runner checks the accepted source, review, and stored-product hashes before importing that basis. It sums the five columns modulo \(65521\), obtaining \(1392\) nonzero physical terms. Every free coordinate of this sum is one, so \(C\ne0\). The modular support count is an observation about the reduction, not a claim that every corresponding rational coefficient has the same support.

## Multiplicity target and rational source

Write \(D_j=\operatorname{Sym}^{2j}(\mathbb Q^2)\). In the decomposition

\[
\Lambda^5V=\bigoplus_j M_{5,j}\otimes D_j,
\]

there are fifty nonzero source multiplicity spaces: spins \(0,1,\ldots,48,50\). The source multiplicities \(m_{5,j}\) and physical weight counts are fixed in the plan. The largest multiplicity is \(57\). The target ranks are

\[
r_j=m_{5,j}-\delta_{j0},\qquad
\sum_j(2j+1)r_j=53129.
\tag{4}
\]

Only the singlet has a forced kernel, namely \(C\). Every other target is full source multiplicity rank.

For each nonsinglet \(j\), the generator constructs the integer raising map from source spin weight \(j\) to \(j+1\) in degree five. Physical tuples are increasing and lexicographically ordered; spin weight \(j\) means index sum \(60-j\). The raising action is the literal exterior derivation of \(Ee_i=ie_{i-1}\). Each surviving adjacent-index replacement preserves its position in the ordered wedge.

The prescribed earliest-column, first-available-row Gauss–Jordan calculation has full row rank in all 49 blocks. Its original pivot determinant is nonzero modulo \(65521\). If \(P_j\) is that integer pivot matrix, the normalized columns

\[
H_j=\begin{pmatrix}-P_j^{-1}R_{j,\mathrm{free}}\\I\end{pmatrix}
\tag{5}
\]

are placed in the original physical coordinate order. The certificate retains every source pivot and free column, pivot determinant, source mask, and normalized column entry. It checks the complete raising equation and free-coordinate identity for every block.

Since \(\det P_j\) is a unit in \(\mathbb Z_{(65521)}\), (5) defines actual rational highest-weight vectors whose reductions are exactly the computed columns. Full row rank gives the prescribed kernel dimension \(m_{5,j}\). At spin \(50\), the raising matrix has zero rows, and the source chart is the single physical highest vector with empty pivot determinant one.

The total number of newly retained source-chart entries is \(993492\). The characteristic-zero lift uses the integer pivot matrices and their nonzero determinants; no modular semisimplicity assumption is needed.

## Imported singlet

The reviewed product certificate already gives an invertible \(10\times10\) restriction \(T\) of

\[
\Lambda^2\langle C_0,\ldots,C_4\rangle\longrightarrow\Lambda^{10}V.
\]

The runner reads only those ten retained physical rows from the accepted stored artifact. It does not regenerate the product map. For columns \(i=0,1,2,3\), set

\[
Q_{(a,b),i}=\delta_{b,i}-\delta_{a,i},\qquad 0\le a<b\le4.
\]

Then \(TQ\) is the restriction of \(C\wedge C_i\) to those ten rows. The rows \((i,4)\) of \(Q\) are \(-I_4\), so its rank is four. The four input vectors \(C_0,\ldots,C_3\) complement the line \(\mathbb QC\).

The derived physical \(4\times4\) minor uses raw target lexicographic rows

\[
21,\ 23,\ 31,\ 43
\]

and has determinant \(30596\) modulo \(65521\). The certificate retains the entire \(10\times4\) imported restriction and the selected square minor. This is a small exact calculation on accepted stored evidence, not a replay of the physical product gate.

## Physical nonsinglet minor

For each of the 49 nonsinglet source charts, the generator applies the fixed form (1) by literal signed wedge multiplication. Disjoint tuples \(I,J\) have sign

\[
(-1)^{|\{(i,k)\in I\times J:i>k\}|};
\]

intersecting supports contribute zero. The target coordinates are raw increasing ten-tuples of spin weight \(j\), with index sum \(120-j\). No target highest-weight basis or quotient basis is constructed.

The implementation shares a support-union and sign lookup across source columns. This is a loop interchange of the specified column images and leaves all physical coefficients unchanged. Each complete raw image is released after selecting its earliest independent target rows.

All 49 images have full source multiplicity rank. Every selected square minor is nonzero modulo \(65521\); its entries, determinant, physical target masks, and lexicographic row indices are retained in the [full certificate](strong-quintic25-sl2-degree-five-certificate.json). Including the imported singlet, the fifty square witnesses contain \(57679\) field entries.

Each witness is a minor of a specified rational physical map with entries in \(\mathbb Z_{(65521)}\). Its nonzero reduction proves nonzero rational determinant. Since \(C\) is invariant, these are the ranks on the highest-weight multiplicity spaces. Characteristic-zero equivariance therefore gives the lower bound

\[
\operatorname{rank}_{\mathbb Q}d_C^5\ge\sum_j(2j+1)r_j=53129.
\]

Oddness gives \(C\wedge C=0\), while \(C\ne0\). Thus the source kernel already contains a line, giving the reverse rank bound and proving (2).

## Lower injection

Suppose a nonzero \(\alpha\in\Lambda^4V\) satisfies \(C\alpha=0\). Then \(\alpha V\subseteq\operatorname{Ann}^5(C)=\mathbb QC\). But every nonzero four-form on a 25-dimensional space has

\[
\dim(\alpha V)\ge25-4=21.
\]

Indeed, choose a nonzero coordinate coefficient on a four-element support \(I\). Project the products of \(\alpha\) with the 21 complementary basis vectors onto the coordinates \(I\cup\{i\}\). The resulting \(21\times21\) coefficient matrix is diagonal with the chosen nonzero coefficient, up to the exterior signs. This contradicts containment in a line.

A nonzero annihilator in smaller degree can be wedged to a nonzero degree-four annihilator: any nonzero exterior form of degree at most four has a nonzero product in degree four. Hence every map in degrees zero through four is injective. There are no incoming terms in those degrees; in degree five the entire kernel is exactly the incoming line \(C\Lambda^0V\). This proves (3) and the stated cohomology vanishing.

## Execution and review

The [C++ generator](strong-quintic25-sl2-degree-five.cpp) and [input-checking runner](strong-quintic25-sl2-degree-five.py) were frozen before the sole execution. Compilation with warnings enabled and the runner syntax check passed. The runner refused existing output artifacts, checked all input hashes, and used the fixed prime and tuple. Every source, consistency, and rank condition passed; no failure branch was entered, no retry occurred, and no recipe deviation was introduced.

The [run record](strong-quintic25-sl2-degree-five-run.json) records commands, platform, raw timing output, all count-bound checks, and artifact hashes. Observed generator measurements are \(5.25\) seconds wall time and \(69402624\) bytes maximum resident set size on macOS. Its internal time before writing the full certificate was \(4.53514\) seconds; wrapper elapsed time was \(5.26231808308512\) seconds.

Actual operation counts were:

| Recorded operation | Count |
| --- | ---: |
| Source-elimination update slots | \(4217819705\) |
| Nonzero-coefficient monomial-pair checks, before intersection rejection | \(891092976\) |
| Nonzero-coefficient image updates after intersection rejection | \(265762322\) |
| Image-rank update slots | \(13066378\) |

These observations are distinct from the plan's deliberately loose upper bounds. All recorded count-bound and provenance checks passed. They do not forecast the cost of degree ten.

The separate reviewer froze its reconstruction before reading the minimal author row selection. It rebuilt the 49 source charts and calculated each selected physical minor directly from the five-element subsets of its ten-element target tuples, without constructing the author's full image matrices. It reported that all fifty targets pass, including the imported singlet. The [minimal row selection](strong-quintic25-sl2-degree-five-row-selection.json) supplied only physical rows and recipe/certificate bindings; it supplied no source coefficients, determinant values, or minor entries. Complete entry comparison and the whole mathematical audit are to be recorded in a separate final review.

## Binding and remaining degree

| Artifact | SHA-256 |
| --- | --- |
| [Generator](strong-quintic25-sl2-degree-five.cpp) | 0eeb0485eadc117d357ad16d889c598e4cc3512cb0207a9d0810d8d80daa6417 |
| [Runner](strong-quintic25-sl2-degree-five.py) | 662a161911aeee5886a7415973eb92d033ee3060d22356fe688f6d0f6e1dec8e |
| [Certificate](strong-quintic25-sl2-degree-five-certificate.json) | 1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c |
| [Run record](strong-quintic25-sl2-degree-five-run.json) | bf2a5aa2a35ec93635d0c0e1713401adf3516f5cdc0806fdae6df8979d18d63c |
| [Minimal row selection](strong-quintic25-sl2-degree-five-row-selection.json) | 1da4507b10c7a57035f1a729ec90dda76fa86d5980a70227c0a3a1e698972b61 |

For a future degree-ten calculation, (2) supplies the actual incoming rank \(53129\), with multiplicities \(m_{5,j}-\delta_{j0}\). The critical outgoing target would be

\[
\binom{25}{10}-53129=3215631.
\]

No such outgoing rank is proved here. The present certificate establishes a fixed invariant form's degree-five exactness and lower injection, with all incoming boundaries retained.
