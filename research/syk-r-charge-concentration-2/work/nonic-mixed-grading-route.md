# Coupled finite grading

Status: the selected rank-ten quotient passes the degree/charge Hall gate including all five original regions, as well as the ordinary parity gate. Incoming injection and zero common annihilator are inherited. Thirteen of its eighteen character orbits now have generic degree-eleven cohomology zero: five from old-block rank certificates, six from physical second-order kernel computations, and two from a first-order pairing followed by a second-order residual form. They cover \(961\) characters. The remaining five orbits cover \(63\) characters and all have \(b=0\); the [upper-bound ledger](nonic-mixed-grading-ledger.json) retains a missing global upper bound.

## Coefficient family

Retain the old coordinate ordering and old character space

$$
X=\mathbb F_2^3\oplus\mathbb F_2^3\oplus\mathbb F_2^2\oplus\mathbb F_2^2\oplus\mathbb F_2.
$$

The coordinate charges are

$$
(1,\ldots,7),\quad
8(1,\ldots,7),\quad
64(1,2,3,0,1,2,3),\quad
256(1,2,3,0,1,2,3),\quad
(1024,1024,0).
$$

Quotient the character space by

$$
v=(1,1,0,0,1),\qquad v_{\mathrm{integer}}=1033.
$$

Equivalently, restrict the old sign group to the rank-ten subgroup annihilating \(v\). For an old character \(x\), its quotient representative is \(x\) if its spectator bit is zero and \(x\mathbin{\mathrm{xor}}1033\) otherwise. Thus representatives are the integers \(0,\ldots,1023\).

The physical coefficient family is exactly

$$
\mathcal C=(\Lambda^9V)_0^{\mathrm{old}}\oplus(\Lambda^9V)_v^{\mathrm{old}},
\qquad C=\alpha+\gamma,
$$

with arbitrary coefficients in both summands. Their dimensions are \(11485\) and \(8568\), giving \(\dim\mathcal C=20053\).

For a quotient character represented by \(\chi\), its source is the literal direct sum

$$
E^{11}_{[\chi]}=E^{11}_{\chi,\mathrm{old}}\oplus E^{11}_{\chi+v,\mathrm{old}}.
$$

In these bases the physical alternating wall has form

$$
A_{[\chi]}(\alpha+\gamma)=
\begin{pmatrix}
A_\chi(\alpha)&B_\chi(\gamma)\\
-B_\chi(\gamma)^{\mathsf T}&A_{\chi+v}(\alpha)
\end{pmatrix}.
\tag{1}
$$

The same physical \(\alpha,\gamma\) occur throughout all character blocks. Equation (1) does not replace their entries by independent variables.

The old incoming-injective coefficient belongs to \(\mathcal C\), so incoming rank \(465\) remains generic. The old coefficient family has zero common degree-eleven annihilator; enlarging it preserves that conclusion. Neither fact proves that a generic wall kernel is small.

## Removal of every independent full Fano factor

The removal is intrinsic to the sign action, rather than to a chosen basis of its generators. An independent full Fano factor would be a three-dimensional sign subgroup acting nontrivially on exactly seven coordinate dimensions.

Let \(D\) be any three-dimensional subspace of the new sign group, viewed inside the old direct sum of five local sign groups. Its support is the sum of the supports of its local projections, because the coordinate regions are disjoint. In a full seven-coordinate region, a projection of dimension \(d=1,2,3\) has support \(4,6,7\), respectively. In a projected seven-coordinate region, dimensions \(d=1,2\) have support \(4,6\). A nonzero spectator projection has support \(2\).

If \(D\) had support at most seven, it could have nonzero projection onto at most one seven-coordinate region. Adding a spectator projection to a two-dimensional main projection already gives support \(6+2=8\); a main projection of dimension at most one together with the spectator has total dimension at most two. Therefore \(D\) would have to be the full three-dimensional sign group of one original full Fano region, acting trivially elsewhere.

That is impossible: the relation \(v\) has nonzero component in both full regions, and its annihilator intersects either isolated full sign group in dimension two. Thus no three-dimensional subgroup has support seven. In particular, changing the sign-generator basis cannot restore an independent full Fano factor. The same argument applies to all six quotient types considered below.

## Character orbit

Fix a nonzero distinguished character \(1\) in each full Fano region. Its stabilizer in \(\operatorname{GL}_3(\mathbb F_2)\) has three character orbits

$$
0,\qquad1,\qquad O=\mathbb F_2^3\setminus\{0,1\},
$$

of sizes \(1,1,6\). The two full regions can be exchanged. Each projected region has character type zero or nonzero, and those regions can also be exchanged.

An explicit coordinate normalizer subgroup therefore has eighteen quotient-character orbits: six unordered full-type pairs times the number \(b=0,1,2\) of nonzero projected characters. We use the unique old representative with spectator character zero. Its mate toggles the distinguished character in both full regions and has spectator character one. The following are exact orbits for this explicit subgroup; no claim that it is the entire coordinate normalizer is needed.

The old type notation is \(abs\), where \(a\) is the number of nonzero full-region characters, \(b\) the number of nonzero projected-region characters, and \(s\) the spectator character. The notation \(H=0\) refers to generic cohomology, rather than raw nullity.

| Full type | \(b\) | Character count | Old type pair | Source dimension | Incoming dimension | \(H=0\) evidence |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| \(00\) | 0 | 1 | \(000+201\) | 76968 | 10 | Inherited |
| \(00\) | 1 | 6 | \(010+211\) | 78330 | 10 | Second order |
| \(00\) | 2 | 9 | \(020+221\) | 80824 | 4 | Second order |
| \(01\) | 0 | 2 | \(100+101\) | 75969 | 8 | No |
| \(01\) | 1 | 12 | \(110+111\) | 78012 | 2 | First and second order |
| \(01\) | 2 | 18 | \(120+121\) | 80472 | 0 | First and second order |
| \(0O\) | 0 | 12 | \(100+201\) | 78171 | 6 | No |
| \(0O\) | 1 | 72 | \(110+211\) | 80648 | 2 | Second order |
| \(0O\) | 2 | 108 | \(120+221\) | 82992 | 0 | Second order |
| \(11\) | 0 | 1 | \(200+001\) | 79641 | 7 | No |
| \(11\) | 1 | 6 | \(210+011\) | 78306 | 4 | New literal old \(210\) |
| \(11\) | 2 | 9 | \(220+021\) | 79676 | 0 | Inherited |
| \(1O\) | 0 | 12 | \(200+101\) | 78159 | 3 | No |
| \(1O\) | 1 | 72 | \(210+111\) | 80074 | 0 | Second order |
| \(1O\) | 2 | 108 | \(220+121\) | 82428 | 0 | Second order |
| \(OO\) | 0 | 36 | \(200+201\) | 80361 | 1 | No |
| \(OO\) | 1 | 216 | \(210+211\) | 82710 | 0 | New literal old \(210\) |
| \(OO\) | 2 | 324 | \(220+221\) | 84948 | 0 | Inherited |

The counts sum to \(1024\), and the incoming dimensions sum with these weights to \(465\). Ordinary alternating parity forces only fourteen cohomology dimensions, hence raw kernel at least \(479\).

The initial three inherited cases cover \(334\) characters. At \(\gamma=0\), both old summands have zero generic cohomology. Their nonempty rank-open sets intersect inside the old irreducible coefficient space, so the direct sum has the claimed rank at some common \(\alpha\). The corresponding nonzero minor persists as a nonzero polynomial on the enlarged family. This uses existing certificates without rerunning their computations.

The successful [second-order pilot](nonic-mixed-second-order-result.md) uses the literal old characters \(64\) and \(1097\), with the same old physical coefficient \(C_0\). The old \(010\) kernel has dimension \(452\); the old \(211\) partner is invertible. For one fixed allowed \(\gamma\), the \(452\times452\) effective second-order form has rank \(442\). Its actual ten incoming vectors have rank ten and are annihilated by this form. The resulting formal coefficient pencil therefore has generic raw nullity ten and \(H^{11}=0\) on the six characters of \(00,b=1\). This is a physical rank certificate, rather than a support argument.

The second successful [physical coupling record](nonic-mixed-second-order-020-coupling.json) closes \(00,b=2\). Its new [old \(020\) Schur certificate](nonic-mixed-second-order-020-schur.json) gives wall rank \(39372\) in dimension \(40440\), hence raw nullity \(1068\). With the actual old \(221\) partner and the same fixed \(\gamma\), the effective form has rank \(1064\), leaving exactly the four verified incoming dimensions. Thus the nine characters of this orbit also have generic \(H^{11}=0\).

The new [literal old-\(210\) certificate](nonic-mixed-chi91-schur.json) has character \(91=(3,3,1,0,0)\), full physical wall rank \(43586/43586\), and full residual rank \(11430/11430\), at the same stored \(C_0\). Pairing it with literal old \(211\) character \(1097\) closes \(OO,b=1\), covering \(216\) characters. Pairing it with literal old \(011\) character \(1088\) gives raw nullity four, equal to incoming dimension, and closes \(11,b=1\), covering six more. The common coordinate transports in the continuation record place both conclusions in the selected \(1033\) family.

The third successful [second-order coupling](nonic-mixed-second-order-111-coupling.json) uses this literal character-\(91\) block and old \(111\) character \(1089\). Its effective form has rank \(312/312\), giving full merged rank \(80074/80074\) and closing the \(72\) characters of \(1O,b=1\). The actual perturbation has old charge \(1050\), obtained by transporting the original perturbation with exterior signs. One common coordinate permutation then maps the whole coefficient witness and both bases into the selected charge-\(1033\) family.

The fourth successful [second-order coupling](nonic-mixed-second-order-344-coupling.json) uses literal old character \(344\) and the invertible old \(221\) partner \(1353\). The new [old-\(120\) wall certificate](nonic-mixed-chi344-schur.json) gives rank \(40784/42608\), hence an actual kernel of dimension \(1824\). The charge-\(1041\) perturbation induces a full-rank \(1824\times1824\) second-order form, giving full merged rank \(82992\). After the common transport to charge \(1033\), this closes the \(108\) characters of \(0O,b=2\).

The same literal kernel and the old \(121\) kernel at character \(1345\) now close \(01,b=2\). The [first-order pairing](nonic-mixed-two-kernel-344-residual.json), of size \(1824\times1128\), has rank \(1128\), leaving a \(696\)-dimensional residual. Its [second-order residual form](nonic-mixed-two-kernel-344-coupling.json) has full rank \(696\), with both compatible-solve conditions verified. The resulting physical rank bound is

$$
40784+36736+2\cdot1128+696=80472,
$$

the full merged dimension. Thus these eighteen characters also have generic \(H^{11}=0\).

The fifth completed [second-order coupling](nonic-mixed-second-order-1346-coupling.json) closes \(1O,b=2\), covering \(108\) characters. Its separately constructed literal old \(121\) block has character \(1346\): the [cross-block certificate](nonic-mixed-chi1346-rank.json) has rank \(18368/18932\), giving physical old rank \(36736/37864\) and an actual kernel of dimension \(1128\). The [kernel materialization](nonic-mixed-second-order-1346-kernel.json) uses this literal factor, independently of the saved character-\(1345\) kernel. Coupling against the full old \(220\) block at character \(329\) with charge \(1035\) gives second-order rank \(1128\), with ordered minor determinant \(208\) modulo \(251\). Thus the merged rank is \(36736+44564+1128=82428\), its full dimension. The common transport places the entire witness in the charge-\(1033\) family.

The new [literal old-\(110\) certificate](nonic-mixed-chi88-schur.json) at character \(88\) gives physical wall rank \(40124/41524\) and a \(1400\)-dimensional kernel. Its [one-sided second-order form](nonic-mixed-second-order-88-coupling.json), against old \(211\) character \(1097\), has rank \(1398\). The two actual incoming vectors are independent and annihilated by the form. This closes \(0O,b=1\), with merged raw nullity two and generic \(H^{11}=0\), covering \(72\) characters.

The same literal kernel also closes \(01,b=1\), with old \(111\) character \(1089\). Its [first-order pairing](nonic-mixed-two-kernel-88-residual.json) has rank \(312\) on a \(1400\times312\) matrix, leaving a \(1088\)-dimensional residual. The [second-order residual form](nonic-mixed-two-kernel-88-coupling.json) has rank \(1086\), with ordered minor determinant \(6\) modulo \(251\), and annihilates the two verified actual incoming vectors. The resulting rank bound is \(40124+36176+624+1086=78010\) in dimension \(78012\), so these twelve characters have generic \(H^{11}=0\).

The [star record](nonic-mixed-grading-star.json) supplies the exact old representative and mate for every row, the current certificate status, and all thirty-one coordinate choices. The [stopped old batch](nonic-finite-batch.json) is the source of the inherited evidence. In particular, old \(010,101,111,121\) had excess kernels at the stored specialization. Old \(100,200\) still lack a completed wall certificate in this snapshot.

The [continuation plan](nonic-mixed-grading-next.md) prioritizes shared literal factors and the weighted global bound \(h^{11}\le454\), rather than requiring optimal rank in every small orbit. Every numerical transport must move the whole \(C_0+\gamma\), both source bases, and the exterior signs by one common coordinate permutation.

The [conditional coverage note](nonic-wall-consequence.md) records the exact consequence if the full bound is reached: the accepted action theorem would add RC at \((q,N)=(9,32)\); the inherited propagation does not automatically add any larger even dimension.

## Initial degree gate

The [census executable](nonic-mixed-grading-census.py) enumerates the six normalizer types of relations whose components in both full regions are nonzero:

$$
v=(1,1,b_1,b_2,s),\qquad
\#\{i:b_i\ne0\}=b\in\{0,1,2\},\quad s\in\{0,1\}.
$$

All six retain incoming injection and zero common annihilator. Their exact character dimensions and initial Hall bounds are:

| \(b\) | \(s\) | Explicit-subgroup orbit count | Coefficient dimension | Minimum wall dimension | Maximum wall dimension | Ordinary raw bound | Initial Hall deficit |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 24 | 22723 | 71208 | 89128 | 477 | 0 |
| 0 | 1 | 18 | 20053 | 75969 | 84948 | 479 | 0 |
| 1 | 0 | 40 | 22753 | 72092 | 89128 | 479 | 0 |
| 1 | 1 | 36 | 19809 | 76853 | 84948 | 479 | 0 |
| 2 | 0 | 40 | 22873 | 72918 | 89128 | 479 | 0 |
| 2 | 1 | 36 | 19749 | 77667 | 84948 | 479 | 0 |

For the initial Hall gate, a source cell records its old character sector and its exterior degrees in the two full Fano regions. Its capacity is the exact source dimension. Two cells are adjacent only when disjoint subsets of their specified local charges and degrees exist in each full region, and when the required remaining coefficient degree and character occur. This is a supergraph of the physical nonzero-entry pattern.

The maximum-flow deficit is therefore a valid universal kernel lower bound: a cell union can pair with at most the total dimension of its neighbor cells. A zero deficit says only that this particular dimension obstruction is absent. It supplies no lower bound on the physical matrix rank. The complete record is [nonic-mixed-grading-census.json](nonic-mixed-grading-census.json).

The separate [coupled local calculation](nonic-mixed-grading-local.md) explains why the old single-Fano degree cut ceases to exclude the family after the coupling.

For the selected relation \(v=(1,1,0,0,1)\), the [full-region Hall executable](nonic-mixed-grading-full-hall.py) strengthens the partition to record exterior degree in **all five** original coordinate regions. Local adjacency uses the exact existence of disjoint source subsets, with their prescribed local characters and degrees, in both full regions, both projected regions, and the spectator region. All eighteen orbit representatives again have zero weighted Hall deficit. There are \(263\)–\(764\) nonempty source cells per side. The [record](nonic-mixed-grading-full-hall.json) reports approximately \(0.259\) seconds and \(62947328\) peak resident bytes. This stronger support gate still does not address physical coefficient sharing or cancellation.

## Coordinate star and resource

The [star executable](nonic-mixed-grading-star.py) uses exact exterior character dimensions. It does not enumerate wall entries. For each character it selects the coordinate star with the largest row count among stars satisfying the necessary incoming gate and having no more rows than columns. No memory cap is imposed on this planning calculation.

Across all eighteen representatives, the largest selected cross block has dimensions

$$
30228\times54720,
$$

requiring \(6616304640\) bytes for one float32 array. Its conditional residual has dimension \(24492\), requiring \(2399432256\) bytes for a dense float32 square array. This largest case is \(OO,b=2\), which is already covered by inherited zero cohomology.

Among the five representatives currently unresolved, the largest selected cross array is \(OO,b=0\):

$$
29173\times51188,\qquad
5973230096\text{ bytes}.
$$

Every selected direct star exceeds the old two-GiB per-array limit. The family therefore needs a reduction exploiting the old block decomposition (1), or a different exact algorithm; a direct reuse of the former dense star workflow is not yet authorized or resource-compatible. The record gives conditional residual sizes, without asserting full row rank.
