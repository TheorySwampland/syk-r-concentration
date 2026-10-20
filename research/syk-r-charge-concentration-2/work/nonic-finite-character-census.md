# Finite-character nonic candidate

Status: exact character and support census, with an analytic full incoming-rank witness. The family passes the necessary gates recorded here, but the subsequent [local degree obstruction](nonic-finite-wall-obstruction.md) excludes it: every coefficient has \(h_C^{11}\ge515256\) and raw kernel at least \(515721\). The completed [physical block certificates](nonic-finite-wall-certificate.md) remain valid.

## Result

There is a finite diagonal group \(G\cong(\mathbb Z/2)^{11}\) acting on \(V=\mathbb C^{31}\) for which the full invariant coefficient space

\[
\mathcal C=(\Lambda^9V)^G
\]

has dimension \(11485\). Its degree-eleven wall has \(2048\) character blocks and eighteen normalizer orbit types. Their sizes range from \(34720\) to \(44564\).

The incoming map \(C:E^2\to E^{11}\) is generically injective, with rank \(465\). The elementary alternating character-block constraints force at least fourteen cohomology classes, giving a uniform raw kernel lower bound \(479\). Those preliminary bounds did not exclude the parity-effective desired raw upper bound \(919\); the later local degree obstruction does.

There is no common degree-eleven annihilator for the full coefficient space:

\[
\bigcap_{C\in\mathcal C}\ker(C:E^{11}\to E^{20})=0.
\tag{1}
\]

This is an exact support statement. It says that every nonzero degree-eleven vector is acted on nontrivially by some invariant nine-form; it does not say that one invariant nine-form is simultaneously injective on a large quotient.

The complete data and reproducible integer computation are in [the JSON record](nonic-finite-character-census.json) and [the census script](nonic-finite-character-census.py). The [incoming proof](nonic-finite-character-incoming.md) supplies an explicit coefficient, local determinant calculation, and normalizer action.

## Grading

Split \(V\) into four seven-dimensional blocks and a three-dimensional spectator space. Label coordinates in each seven-dimensional block by the seven nonzero elements \(v=1,\ldots,7\) of \(\mathbb F_2^3\), using binary coordinates.

The first two blocks retain the full \(\mathbb F_2^3\) charge. In the last two blocks project to \(\mathbb F_2^2\) by retaining the two low bits, \(v\mapsto v\mathbin{\&}3\). The spectator charges are \(1,1,0\) in one additional \(\mathbb F_2\) factor. All five charge factors are independent. Thus the total charge group has dimension \(3+3+2+2+1=11\).

Equivalently, as eleven-bit integers, the thirty-one coordinate charges are

* \(v\) for \(v=1,\ldots,7\) in the first block;
* \(v\ll3\) in the second block;
* \((v\mathbin{\&}3)\ll6\) in the third block;
* \((v\mathbin{\&}3)\ll8\) in the fourth block;
* \(1\ll10,1\ll10,0\) for the spectator coordinates.

These binary labels describe complex sign representations. Exterior algebra and rank are over \(\mathbb C\), or over an odd prime for any future specialization; they are not computed in characteristic two.

The XOR of all coordinate charges is zero. Consequently the top exterior power has trivial character, every character equals its negative, and every degree-eleven wall block is alternating.

## Character and orbit

The local exterior characters are:

| Region | Character | Multiplicity | Coefficient list in increasing degree |
| --- | --- | ---: | --- |
| Full seven-dimensional block | zero | 1 | \([1,0,0,7,7,0,0,1]\) |
| Full seven-dimensional block | nonzero | 7 | \([0,1,3,4,4,3,1,0]\) |
| Projected seven-dimensional block | zero | 1 | \([1,1,3,11,11,3,1,1]\) |
| Projected seven-dimensional block | nonzero | 3 | \([0,2,6,8,8,6,2,0]\) |
| Spectator | zero | 1 | \([1,1,1,1]\) |
| Spectator | nonzero | 1 | \([0,2,2,0]\) |

A canonical orbit is specified by \((a,b,e)\), where \(a,b\in\{0,1,2\}\) count the nonzero characters among the two full and two projected blocks, and \(e\in\{0,1\}\) is the spectator character. Its size is

\[
n_{a,b,e}=\binom2a7^a\binom2b3^b.
\tag{2}
\]

The local normalizers act transitively on the nonzero characters: \(\operatorname{GL}_3(\mathbb F_2)\) permutes the full-block coordinates, and \(\operatorname{GL}_2(\mathbb F_2)\) permutes the three nonzero projected-charge fibers. Swapping the two blocks of each kind supplies the binomial factors in (2). These transformations preserve the full coefficient space \(\mathcal C\). No preservation of a particular cubic is required.

For each character let \(d_\chi=\dim E^{11}_\chi\) and \(i_\chi=\dim E^2_\chi\). The table includes the dimension after quotienting by the incoming radical on its full-rank open. There is no assertion of a further hyperbolic reduction for this full coefficient family.

| \(a\) | \(b\) | \(e\) | Orbit size | \(d_\chi\) | \(i_\chi\) | \(d_\chi-i_\chi\) | Additional parity kernel |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 | 39162 | 10 | 39152 | 0 |
| 0 | 0 | 1 | 1 | 37086 | 6 | 37080 | 0 |
| 0 | 1 | 0 | 6 | 39206 | 10 | 39196 | 0 |
| 0 | 1 | 1 | 6 | 34720 | 4 | 34716 | 0 |
| 0 | 2 | 0 | 9 | 40440 | 4 | 40436 | 0 |
| 0 | 2 | 1 | 9 | 35112 | 0 | 35112 | 0 |
| 1 | 0 | 0 | 14 | 40365 | 6 | 40359 | 1 |
| 1 | 0 | 1 | 14 | 35604 | 2 | 35602 | 0 |
| 1 | 1 | 0 | 84 | 41524 | 2 | 41522 | 0 |
| 1 | 1 | 1 | 84 | 36488 | 0 | 36488 | 0 |
| 1 | 2 | 0 | 126 | 42608 | 0 | 42608 | 0 |
| 1 | 2 | 1 | 126 | 37864 | 0 | 37864 | 0 |
| 2 | 0 | 0 | 49 | 42555 | 1 | 42554 | 0 |
| 2 | 0 | 1 | 49 | 37806 | 0 | 37806 | 0 |
| 2 | 1 | 0 | 294 | 43586 | 0 | 43586 | 0 |
| 2 | 1 | 1 | 294 | 39124 | 0 | 39124 | 0 |
| 2 | 2 | 0 | 441 | 44564 | 0 | 44564 | 0 |
| 2 | 2 | 1 | 441 | 40384 | 0 | 40384 | 0 |

The weighted totals are

\[
\sum_\chi d_\chi=84672315,\qquad
\sum_\chi i_\chi=465,\qquad
\sum_\chi(d_\chi-i_\chi)=84671850.
\]

## Actual incoming witness

In a full seven-dimensional label set, let

\[
\phi=\sum_{\substack{\{a,b,c\}\subset\mathbb F_2^3\setminus\{0\}\\
a+b+c=0}}e_a e_b e_c,
\]

where each triple is written in increasing coordinate order. All seven line coefficients are one. Every term has charge zero, including after projection to \(\mathbb F_2^2\).

The [local proof](nonic-finite-character-incoming.md) shows that

\[
\phi:\Lambda^2\mathbb C^7\longrightarrow\Lambda^5\mathbb C^7
\]

is an isomorphism. Its seven nonzero-character blocks have size three; their symmetric matrices have zero diagonal and three nonzero off-diagonal entries. Each determinant is \(\pm2\). Local injection in degrees zero and one follows as well.

Let \(\phi_i\) denote this cubic in block \(i\). Then

\[
C_0=\phi_1\phi_2\phi_3\in\mathcal C
\]

is a physical invariant nine-form. On every tensor multidegree summand of \(E^2\), multiplication by each \(\phi_i\) is injective, and the remaining ten coordinates act as spectators. Different source multidegrees have different target multidegrees. Hence

\[
\operatorname{rank}(C_0:E^2\to E^{11})=465.
\tag{3}
\]

Equation (3) proves the nonempty incoming-injection open in the full invariant coefficient space.

## Parity consequence

For invariant \(C\), the wall pairing on a character block is

\[
B_C(u,v)=[Cuv]_{\mathrm{top}},
\qquad u,v\in E^{11}_\chi.
\]

It is alternating because \(u,v\) have odd degree. The incoming image is in its radical since \(C^2=0\). On the open from (3), quotienting by that image leaves an alternating form of size \(d_\chi-i_\chi\). Its radical therefore has dimension at least

\[
(d_\chi-i_\chi)\bmod2.
\]

Only the fourteen characters in the orbit \((a,b,e)=(1,0,0)\) have odd quotient size. Thus the generic bounds are

\[
h_C^{11}\ge14,\qquad
\dim\ker(C:E^{11}\to E^{20})\ge465+14=479.
\tag{4}
\]

Both inequalities extend to every coefficient in \(\mathcal C\). Kernel dimension is upper semicontinuous. Cohomology dimension is also upper semicontinuous here, since

\[
h_C^{11}=\dim E^{11}
-\operatorname{rank}(C:E^{11}\to E^{20})
-\operatorname{rank}(C:E^2\to E^{11}).
\]

Thus the corresponding lower-bound conditions are closed and contain a dense open subset of the irreducible coefficient space.

The parity argument supplies a necessary lower bound, not an upper bound on the remaining kernel. No claim is made that the fourteen classes are the only generic classes in this family.

## Complete common-annihilator gate

An invariant coefficient basis consists of all degree-nine coordinate monomials with total charge zero. For any fixed such monomial \(m\), multiplication by \(m\) maps the source monomials disjoint from \(m\) injectively to distinct target monomials. Therefore

\[
\bigcap_m\ker(m\wedge-)
\]

is the span of source monomials whose supports intersect every invariant coefficient monomial. There can be no additional common kernel created by cancellation among different source monomials.

Consequently (1) is equivalent to this finite combinatorial statement:

> Every twenty-coordinate subset of the thirty-one coordinates contains a charge-zero nine-coordinate subset.

The census script proves this by an exact small dynamic program. For every available-coordinate subset in one region, it records:

* the size of the available subset;
* the set of degrees of its charge-zero subsubsets;
* the number of available subsets with that same profile.

The full seven-dimensional region has ten such profiles, the projected region twenty, and the spectator region six. When two independent charge regions are combined, attainable invariant degrees combine by addition. Profile multiplicities multiply and identical combined profiles are added. This is exact because global charge zero is equivalent to zero charge in every independent region.

The successive combined profile counts are \(10,43,431,730,846\). Restricting to available size twenty counts exactly

\[
\binom{31}{20}=84672315
\]

available subsets. Every final profile of that size contains attainable degree nine. The count of failing subsets is zero. Thus every degree-eleven source monomial has a disjoint invariant coefficient monomial, proving (1).

This calculation uses local subset enumeration of at most \(128\) subsets and at most \(846\) combined profiles. It constructs no physical wall matrix.

## Remaining requirement

The full invariant family has an actual incoming-injection witness and no universal support annihilator. The known symmetry-forced raw kernel is \(479\), leaving \(440\) dimensions below the parity-effective sufficient target \(919\). A qualifying physical wall-rank witness remains necessary; the character table and the common-annihilator calculation do not supply it.

Refining only the spectator charges to \((1,2,3)\) in \((\mathbb F_2)^2\) is excluded by the [finite refinement obstruction](nonic-finite-refinement-obstruction.md). Although its character-parity bound is only \(238\), it has \(432\) common-annihilator monomials in disjoint characters, forcing \(670\) genuine classes and raw kernel at least \(1135\). The active candidate therefore retains the spectator charges \((1,1,0)\) used above.
