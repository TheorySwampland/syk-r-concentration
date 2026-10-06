# An injective low-degree invariant product for the quintic25 family

Date: 2026-10-06. Author: Lacia. Status: exact modular certificate and characteristic-zero consequence, frozen for fresh whole-source review. The two prescribed product maps pass. This establishes only the invariant parts of two low-degree cohomology groups; strong25 and RC38 remain unresolved.

## Result

Over characteristic zero, let

\[
V=\operatorname{Sym}^{24}\mathbb C^2,\qquad
A_p=(\Lambda^pV)^{SL_2}.
\]

The source dimensions are \(\dim A_4=4\) and \(\dim A_5=5\). The literal exterior multiplication maps

\[
A_5\otimes A_4\longrightarrow\Lambda^9V,
\qquad
\Lambda^2A_5\longrightarrow\Lambda^{10}V
\tag{1}
\]

are injective. The first has rank \(20\), and the second has rank \(10\).

Consequently, for every nonzero invariant quintic \(C\in A_5\),

\[
\ker(C\wedge-:A_4\to A_9)=0,
\qquad
\ker(C\wedge-:A_5\to A_{10})=\mathbb CC.
\tag{2}
\]

The second kernel is exactly the incoming degree-five boundary line. Since invariants are exact on characteristic-zero \(SL_2\) representations, (2) gives

\[
\boxed{(H_C^4)^{SL_2}=(H_C^5)^{SL_2}=0
\quad\text{for every }C\in A_5\setminus\{0\}.}
\tag{3}
\]

No vanishing of the full \(H_C^4\) or \(H_C^5\) is asserted. Nontrivial irreducible summands and all later strongness requirements remain outside this calculation.

## Frozen recipe and actual coefficient

The [declarative recipe](strong-quintic25-sl2-product-plan.json) was frozen before the generator was written. It fixes the prime \(65521\), both source charts, all physical basis orders, the wedge sign, the two product maps, and the stopping and conclusion rules. Its SHA-256 is

990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72.

The preceding [count report](strong-quintic25-sl2-character-count.md) costs this gate and distinguishes it from the substantially larger full character-block problem. No higher-degree matrix from that prospective plan was constructed.

Use the rational polynomial basis

\[
e_i=x^{24-i}y^i,\qquad 0\le i\le24,
\]

of spin weight \(12-i\). The raising and lowering operators are

\[
\mathsf E e_i=i e_{i-1},\qquad
\mathsf F e_i=(24-i)e_{i+1}.
\]

Exterior monomials use increasing index tuples in lexicographic order. The weight-zero tuples of degree \(p\) have index sum \(12p\), and the weight-one tuples have sum \(12p-1\). The integer raising matrices therefore have sizes

\[
358\times362\quad(p=4),\qquad
1389\times1394\quad(p=5).
\]

The prescribed earliest-column Gauss–Jordan charts are full row rank modulo \(65521\). Their original pivot-minor determinants and free columns, using zero-based indices, are:

| Degree | Raising rank | Free column | Pivot determinant modulo \(65521\) |
| --- | ---: | --- | ---: |
| \(4\) | \(358\) | \(322,344,356,361\) | \(40633\) |
| \(5\) | \(1389\) | \(1333,1369,1376,1391,1393\) | \(39434\) |

For each free column, set that coordinate to one and the other free coordinates to zero. The pivot coordinates are \(-P^{-1}R_f\), where \(P\) is the original integer pivot submatrix and \(R_f\) is the original free column. These formulas define actual rational bases \(B_0,\ldots,B_3\) of \(A_4\) and \(C_0,\ldots,C_4\) of \(A_5\). Their coefficients lie in \(\mathbb Z_{(65521)}\), because each pivot determinant is a unit there.

The reduction of this rational chart is exactly the modular basis retained in the [certificate](strong-quintic25-sl2-product-certificate.json). A weight-zero vector killed by raising is invariant in a finite-dimensional characteristic-zero \(SL_2\) representation. Thus the rational chart consists of actual invariant forms. The implementation additionally checks both raising and lowering on every reduced basis column; all checks pass.

This lifts explicitly defined physical coefficients. The conclusion does not follow merely from an abstract multiplicity-space dimension.

## Product certificate

For disjoint increasing tuples \(I,J\), the coefficient sign of the sorted product is

\[
(-1)^{|\{(i,j)\in I\times J:i>j\}|}.
\]

Intersecting supports contribute zero. The twenty columns are \(C_aB_b\), ordered lexicographically by \((a,b)\); the ten columns are \(C_aC_b\), ordered by \(a<b\). Since both quintic factors have odd degree, the latter is exactly the multiplication map from \(\Lambda^2A_5\).

The targets use raw physical weight-zero coordinates. No target highest-weight chart is used.

| Target degree | Raw row count | Column count | Rank modulo \(65521\) | Retained minor determinant |
| --- | ---: | ---: | ---: | ---: |
| \(9\) | \(45207\) | \(20\) | \(20\) | \(33099\) |
| \(10\) | \(70922\) | \(10\) | \(10\) | \(6387\) |

The earliest independent target-row indices retained by the fixed recipe are

\[
\begin{split}
p=9:\;&0,2,4,7,9,43,45,48,50,53,59,75,78,80,83,90,115,128,1028,1141,\\
p=10:\;&21,23,31,33,43,45,48,50,319,324.
\end{split}
\]

The certificate also retains their physical bit masks, source pivots, complete normalized coefficient vectors, and all determinant values. The two complete raw product matrices are retained as unsigned 16-bit little-endian entries, in row-major order, with rows and columns fixed above.

All their rational entries lie in \(\mathbb Z_{(65521)}\). Each displayed modular determinant is nonzero, so the corresponding rational determinant is nonzero. Since the source dimensions are exactly twenty and ten, these lower bounds prove the two injections in (1).

For a nonzero \(C\in A_5\), the map \(A_4\to A_5\otimes A_4\), \(\alpha\mapsto C\otimes\alpha\), is injective. The map \(A_5\to\Lambda^2A_5\), \(\eta\mapsto C\wedge\eta\), has kernel exactly \(\mathbb CC\). Composing with the injections (1) proves (2). The representation-theoretic exterior square here is distinguished from its image under literal exterior multiplication in the physical space.

## Execution and independent reconstruction

The [generator](strong-quintic25-sl2-product.cpp) was frozen and compiled before the author received the independent reconstruction's result. It was then executed once, at the prescribed prime, with no source changes after that result. Both source gates and both product ranks passed.

The source has one unused failure-branch deviation from the final frozen recipe. It stops before degree ten if the degree-nine product is deficient, whereas the final recipe requires finishing both prescribed product ranks before stopping. The author had retained an earlier draft's stop wording for that branch. No such deficiency occurred: both authorized products were computed and attained full rank. The executed source and outputs are preserved without correction or reexecution; the deviation affects neither the retained certificate nor its mathematical conclusion.

The exact build and run command, platform, stdout, raw time report, and artifact hashes are retained in the [run record](strong-quintic25-sl2-product-run.json). Compilation with the following options produced no warnings:

~~~text
clang++ -O3 -std=c++20 -Wall -Wextra -pedantic
~~~

Observed author-run measurements are:

* Wall time reported by the time utility: \(1.38\) seconds.
* Internal generation time before the certificate write: \(0.630315\) seconds.
* Wrapper elapsed time: \(1.3924579170998186\) seconds.
* Maximum resident set size: \(21184512\) bytes on macOS.

These observations are separate from the earlier storage estimates. The two raw product matrices contain \(1613360\) field entries and occupy \(3226720\) bytes in the retained 16-bit encoding. The generator examined \(9054474\) and \(18205835\) nonzero-coefficient monomial pairs respectively, below the frozen \(29524920\) total upper bound. These counts include intersecting-support pairs that are subsequently discarded.

The independent reviewer wrote and ran a separate implementation from the frozen recipe before inspecting the author's generator, certificate, or raw matrices. It obtained the same source and product determinants and ranks. It then compared all \(8418\) normalized source coefficients and all \(1613360\) raw product entries, and reported exact agreement, including all pivots and selected minors. Its complete whole-source mathematical audit is to be recorded separately; the component comparison is not substituted for that final review.

## Artifact binding

All paths below are in the message directory. The executed source and data are frozen.

| Artifact | SHA-256 |
| --- | --- |
| [Generator](strong-quintic25-sl2-product.cpp) | 26183f7a22c2b1ed2beda0b0237ae4d68da4c6e83f1fa7ac3aab57a2072663c0 |
| [Certificate](strong-quintic25-sl2-product-certificate.json) | 9ef5f8f0220365960e264abd7cf58ba6c46133a2c021ed412bfcfd777e5bb4f9 |
| [Degree-nine raw matrix](strong-quintic25-sl2-product-degree-nine.bin) | 81d87f31b01a9229becdbe2f735a9dbbc8f77e4cdf0159cce8f3273b8672f1e2 |
| [Degree-ten raw matrix](strong-quintic25-sl2-product-degree-ten.bin) | 8a48b48996c1cefbf6a8aa48000d5fe3ef3712b86f3fa1677f3ab33f4ad256ea |

The proof uses only these low-degree physical products and their rational source charts. It does not assume that all character-block minors are nonzero, that the full degree-five map has rank \(53129\), or that the full degree-ten quotient is nonsingular. There was no coefficient search, second prime, higher physical rank calculation, or historical replay.
