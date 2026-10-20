# Nonic finite star census

Status: exact combinatorial planning for all \(18\) canonical \(G=(\mathbb F_2)^{11}\) character types. The original full-row-rank selection is preserved below; the planned route uses nine spectator square blocks and nine coordinate-star/Schur cases. Subsequent ranks found extra deficiencies and the batch is now stopped; see the [partial aggregate](nonic-finite-batch.json) and [combined proof record](nonic-finite-wall-certificate.md). This census calculation itself constructs no multiplication matrix and performs no additional rank calculation.

The [script](nonic-finite-star-census.py) and [complete record](nonic-finite-star-census.json) give all \(31\) coordinate choices for each canonical character, including dimensions, byte counts, every forced incoming partner coordinate, and all exclusions. The census took \(0.055\) seconds.

## Selection

Use the charges and invariant physical nine-form family from the [finite character census](nonic-finite-character-census.md). The type \((a,b,s)\) means that the first \(a\) full seven-coordinate regions have nonzero character \(1\), the first \(b\) partial regions have nonzero character \(1\), and the spectator character is \(s\). The resulting integer character is encoded with bit offsets \(0,3,6,8,10\).

For a coordinate \(v\), let \(W\) consist of degree-eleven monomials of character \(\chi\) containing \(v\), and let \(U\) contain the rest. Select the coordinate maximizing \(\dim W\), subject to:

* No forced degree-two incoming vector lies in \(W\), by the criterion proved below.
* \(\dim W\leq\dim U\).
* The float matrix allocation \(4\dim W\dim U\) is at most \(2^{31}\) bytes.

Ties use the smallest coordinate index. Coordinates are numbered from \(0\) to \(30\). Every coordinate in this census passes the matrix-size cap; only the incoming criterion excludes choices.

| Type \((a,b,s)\) | Character | \(\dim E^2_\chi\) | \(\dim E^{11}_\chi\) | Coordinate | \(W\times U\) | Residual dimension | Float bytes | Incoming exclusions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| \((0,0,0)\) | 0 | 10 | 39162 | 0 | \(14095\times25067\) | 10972 | 1413277460 | \(14[1]+3[2]\) |
| \((0,0,1)\) | 1024 | 6 | 37086 | 14 | \(13176\times23910\) | 10734 | 1260152640 | \(3[2]+2[3]\) |
| \((0,1,0)\) | 64 | 10 | 39206 | 0 | \(14108\times25098\) | 10990 | 1416330336 | \(7[2]+2[3]\) |
| \((0,1,1)\) | 1088 | 4 | 34720 | 15 | \(12912\times21808\) | 8896 | 1126339584 | \(4[2]\) |
| \((0,2,0)\) | 320 | 4 | 40440 | 0 | \(14752\times25688\) | 10936 | 1515797504 | \(4[2]\) |
| \((0,2,1)\) | 1344 | 0 | 35112 | 28 | \(17556\times17556\) | 0 | 1232852544 | None |
| \((1,0,0)\) | 1 | 6 | 40365 | 7 | \(14712\times25653\) | 10941 | 1509627744 | \(9[1]+1[3]\) |
| \((1,0,1)\) | 1025 | 2 | 35604 | 1 | \(12734\times22870\) | 10136 | 1164906320 | \(2[1]+1[2]\) |
| \((1,1,0)\) | 65 | 2 | 41524 | 7 | \(15316\times26208\) | 10892 | 1605606912 | \(2[1]+1[2]\) |
| \((1,1,1)\) | 1089 | 0 | 36488 | 28 | \(18244\times18244\) | 0 | 1331374144 | None |
| \((1,2,0)\) | 321 | 0 | 42608 | 7 | \(15880\times26728\) | 10848 | 1697762560 | None |
| \((1,2,1)\) | 1345 | 0 | 37864 | 28 | \(18932\times18932\) | 0 | 1433682496 | None |
| \((2,0,0)\) | 9 | 1 | 42555 | 14 | \(15580\times26975\) | 11395 | 1681082000 | \(2[1]\) |
| \((2,0,1)\) | 1033 | 0 | 37806 | 28 | \(18903\times18903\) | 0 | 1429293636 | None |
| \((2,1,0)\) | 73 | 0 | 43586 | 21 | \(16078\times27508\) | 11430 | 1769094496 | None |
| \((2,1,1)\) | 1097 | 0 | 39124 | 28 | \(19562\times19562\) | 0 | 1530687376 | None |
| \((2,2,0)\) | 329 | 0 | 44564 | 1 | \(16276\times28288\) | 12012 | 1841661952 | None |
| \((2,2,1)\) | 1353 | 0 | 40384 | 28 | \(20192\times20192\) | 0 | 1630867456 | None |

In the last column, \(m[d]\) means that \(m\) coordinates are excluded because each has \(d\) forced incoming degree-two basis vectors. The JSON record lists the actual coordinates and their incoming partners.

The largest selected matrix occupies \(1841661952\) bytes, approximately \(1.715\) GiB. The largest selected residual dimension is \(12012\). Six types with nonzero spectator character and zero incoming degree-two dimension have a balanced spectator star, so a full-rank square \(B\) would already determine the complete wall rank for that character.

The existing first certificate for character \(329\) remains at coordinate \(0\), with \(B\) of size \(15808\times28756\) and residual dimension \(12948\). The new planning optimum at coordinate \(1\) does not replace or repeat that completed certificate.

## Preferred route

For every character with spectator value \(1\), a source monomial contains exactly one of coordinates \(28\) and \(29\). Taking \(v=28\) partitions the source into two equal halves: every row contains coordinate \(28\), and every column contains coordinate \(29\). Both halves are isotropic, so

$$
A=
\begin{pmatrix}
0&B\\
-B^{\mathsf T}&0
\end{pmatrix},
\qquad
\operatorname{rank}A=2\operatorname{rank}B.
$$

This identity also holds when \(B\) is deficient. Thus all nine spectator-value-one cases use the square block at coordinate \(28\), including the three cases excluded by the earlier full-row-rank criterion. Their incoming subspaces split equally between the two halves, giving the incoming-only nullity bounds below. These are not sufficient predictions of the actual generic nullity.

| Type | Character | Square dimension | Float bytes | Nullity from incoming alone |
| --- | ---: | ---: | ---: | ---: |
| \((0,0,1)\) | 1024 | 18543 | 1375371396 | 3 |
| \((0,1,1)\) | 1088 | 17360 | 1205478400 | 2 |
| \((0,2,1)\) | 1344 | 17556 | 1232852544 | 0 |
| \((1,0,1)\) | 1025 | 17802 | 1267644816 | 1 |
| \((1,1,1)\) | 1089 | 18244 | 1331374144 | 0 |
| \((1,2,1)\) | 1345 | 18932 | 1433682496 | 0 |
| \((2,0,1)\) | 1033 | 18903 | 1429293636 | 0 |
| \((2,1,1)\) | 1097 | 19562 | 1530687376 | 0 |
| \((2,2,1)\) | 1353 | 20192 | 1630867456 | 0 |

The other nine cases have spectator value zero and use the admissible coordinate-star choices above, except that character \(329\) retains its completed coordinate-zero decomposition. Their residual matrices are considered only after full row rank of \(B\) is established.

The JSON retains all original coordinate records and `selected` optima. Its additional `preferred` field records this revised route, expected incoming deficiency, and the applicable rank identity. The maximum preferred cross-block allocation is \(1818299392\) bytes; the largest preferred residual dimension is \(12948\).

The separately authorized [case \(221\)](nonic-finite-case-221-result.md) achieved nullity zero. The subsequent batch completed all nine square cases and observed larger cross-block nullities \(357,156,564\) in cases \(101,111,121\), respectively. Those results supersede the optimistic incoming-only planning targets. The remaining numerical stages are on hold.

## Incoming obstruction

Write

$$
C=e_v\wedge A+C_0,
$$

where \(C_0\) contains no coordinate \(v\). If \(w\neq v\) has charge \(q_w=\chi\oplus q_v\), then

$$
z_w=C\wedge e_v\wedge e_w
    =e_v\wedge e_w\wedge C_0
    \in W,
\qquad
C\wedge z_w=0.
$$

Thus \(z_w\) lies in the left kernel of the cross block \(B\). The component \(e_v\wedge A\) cannot remove this relation. The support gate supplies an invariant degree-nine support disjoint from \(\{v,w\}\), so \(z_w\) is not identically zero as a polynomial vector in the coefficient parameters.

Consequently, full row rank requires

$$
E^1_{\chi\oplus q_v}=0\quad\text{if }\chi\neq0,
\qquad
E^1_{q_v}=\langle e_v\rangle\quad\text{if }\chi=0.
$$

The subtraction in the zero-character case occurs because \(e_v\wedge e_v=0\). On the generic incoming-injection locus established in the [incoming argument](nonic-finite-character-incoming.md), the forced deficiency is at least

$$
\dim E^1_{\chi\oplus q_v}-\mathbf 1_{\chi=0}.
$$

For example, a character supported in one full region can use a coordinate in the other full region. When both full regions have nonzero characters, a coordinate in a full region must avoid its matching local charge; in the \((2,0,0)\) case the maximizer instead lies in a partial region.

This is a necessary condition for full row rank. Passing it does not prove any rank beyond the existing certificate.

## Support gate

The established full-family support calculation states that every twenty-coordinate subset contains an invariant degree-nine support. A star row \(R\) contains \(v\), so its twenty-coordinate complement already excludes \(v\). Choose an invariant support \(S\subset R^c\); then

$$
T=[31]\setminus(R\cup S)
$$

is a degree-eleven support of character \(\chi\) avoiding \(v\), and \(B_{R,T}=\pm c_S\). Therefore every coordinate-star choice has zero symbolic zero rows.

A symbolic zero column requires a different test. For a column support \(T\) avoiding \(v\), it occurs exactly when the nineteen-coordinate set

$$
[31]\setminus(T\cup\{v\})
$$

contains no invariant degree-nine support. The twenty-coordinate gate does not settle this condition. The optional nineteen-coordinate profile census was not performed.

## Scope

This plan preserves the exact family, character grading, and coefficient correlations. It changes only the coordinate used for future decompositions. The complete orbit census still has incoming dimension \(465\) and forced cohomology parity contribution \(14\). The census itself supplies no rank, Schur matrix, or conclusion for an untested character type.
