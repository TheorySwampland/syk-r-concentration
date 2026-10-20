# A bounded rank-twelve refinement screen

Status: **all \(1199\) nonzero refinement profiles are excluded** by the later [single-Fano-factor obstruction](nonic-single-fano-obstruction.md), which gives \(h_C^{11}\ge239782\) and raw wall kernel at least \(240247\) throughout every family considered here. The exact character and support screen below is retained as an earlier, bounded calculation; its \(475\) unexcluded profiles were unresolved only by those screening gates. No physical wall matrix was constructed.

## Outcome and scope

Starting from the [rank-eleven finite grading](nonic-finite-character-census.md), add one independent binary charge row. This gives a rank-twelve diagonal sign group and retains **all** invariant physical nine-forms. The new row may couple different original coordinate regions. Every refinement still contains a full Fano sign subgroup acting on seven coordinates and trivially on the other twenty-four, so its coefficient family is a subfamily of the single-Fano family. The later obstruction therefore excludes the base family and every refinement in this note.

The [normalizer classification](nonic-finite-refinement-classification.md) reduces these refinements to \(1199\) nonzero profiles: \(599\) have trivial determinant character and \(600\) have nontrivial determinant character. The exact character screen excludes all \(600\) determinant-nontrivial profiles and \(81\) determinant-trivial profiles with an analytic incoming-injection witness.

Among the profiles remaining after those earlier gates, \(48\) have the analytic incoming witness and pass the ordinary character-parity bound. Their exact common-annihilator support gates and the additional arguments below exclude \(43\). Five were unresolved by this screen. The other \(470\) determinant-trivial profiles do not have an incoming witness from the particular local-cubic criterion used here; this is not an assertion that their incoming maps fail.

The scope of that earlier screen was:

| Stage | Number of profiles excluded |
| --- | ---: |
| Nontrivial determinant: unequal complementary character dimensions | 600 |
| Trivial determinant, certified incoming, ordinary character parity | 81 |
| Common annihilator larger than the raw target | 40 |
| Additional \(\mathrm{SL}_2^3\) multiplicity parity | 1 |
| Previously proved spectator-refinement obstruction | 1 |
| Forced three-variable volume factor | 1 |
| Total excluded in this screen | 724 |

The \(475\) profiles unexcluded by those gates consist of the five support cases and the \(470\) profiles without the chosen incoming certificate. The later single-Fano obstruction excludes all of them. The resulting exclusion covers every one-row refinement of this rank-eleven grading; it does not classify arbitrary rank-twelve gradings.

The one profile in the forty-eight-case cohort with zero common annihilator initially appeared promising. Its combined old and new parity constraints force a three-variable volume factor, and the resulting cohomology lower bound is

\[
h_C^{11}\ge18648546.
\tag{1}
\]

Thus passing the common-annihilator and ordinary parity tests does not establish a usable wall family.

## Profile and computation

The original grading has two full seven-dimensional charge blocks, two projected seven-dimensional blocks, a pair of equally charged spectator variables, and three neutral coordinates in total. A new charge row is considered modulo the old row space and coordinate normalizers.

For a full block the four local row classes are:

| Name | Representative new-row support |
| --- | --- |
| \(F_0\) | Empty |
| \(F_1\) | One coordinate |
| \(F_6\) | Complement of one coordinate |
| \(F_7\) | All seven coordinates |

In a projected block, separate its neutral coordinate and its three equally charged coordinate pairs. The five charged row types are:

| Name | New-row support in the three pairs |
| --- | --- |
| \(P_0\) | Empty |
| \(P_1\) | Both coordinates of one pair |
| \(M_1\) | One coordinate in one pair |
| \(M_2\) | One coordinate in each of two pairs |
| \(M_3\) | One coordinate in each of all three pairs |

The two full block types and the two projected charged types are unordered pairs. The spectator charged pair contributes a mixed-bit choice \(s\in\{0,1\}\), and the three neutral coordinates contribute only their number \(h\in\{0,1,2,3\}\) carrying the new charge. Permuting neutral coordinates across their original regions is allowed because the full invariant coefficient space is used.

This gives

\[
\binom{4+1}{2}\binom{5+1}{2}\cdot2\cdot4=1200
\]

profiles including the zero refinement. Exactly half have even total row weight; removing the zero row leaves \(599\) with trivial determinant. The full classification and local incoming-cubic criterion are proved in the linked classification note.

The [character executable](nonic-finite-cross-refinement-census.py) and [record](nonic-finite-cross-refinement-census.json) enumerate all \(1199\) nonzero profiles. The [support executable](nonic-finite-cross-refinement-support.py) and [record](nonic-finite-cross-refinement-support.json) treat the forty-eight-case cohort.

```sh
uv run --no-project --with numpy python research/syk-r-charge-concentration-2/work/nonic-finite-cross-refinement-census.py
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-finite-cross-refinement-support.py
```

The character computation uses integer Walsh transforms. If a sign-group element negates \(k\) coordinates, its degree-\(p\) exterior trace is

\[
K_p(k)=\sum_j(-1)^j\binom{k}{j}\binom{31-k}{p-j}.
\]

Fourier inversion on the finite sign group gives every character dimension. All arithmetic fits in signed 64-bit integers. The code retains the original \(2048\) sign words and evaluates their one new coset; no exterior multiplication entries are formed.

The support dynamic program extends the earlier complement argument. Within each original independent charge region, it records attainable invariant-subset degrees separately for new charge zero and one. When regions are combined, the new charges add modulo two. Thus the new row is allowed to couple regions; the algorithm does not incorrectly require each region to have new charge zero separately. A degree-eleven source monomial is a common annihilator exactly when its twenty-coordinate complement has no degree-nine subset of old charge zero and new charge zero.

The full character screen and the forty-eight support gates completed in approximately one second each on the exploration machine. Their purpose is exclusion and resource selection, not a wall-rank certificate.

## Incoming and ordinary character bound

The local classification supplies homogeneous cubics that are injective in degrees zero, one, and two. When three usable local cubics have total new charge zero, their product is a physical invariant nine-form whose incoming map has rank \(465\). This proves incoming injection for \(129\) of the \(599\) determinant-trivial profiles.

For trivial determinant character, every wall block is alternating. On the incoming-injection open, a character with dimensions \(d_\chi=\dim E^{11}_\chi\) and \(i_\chi=\dim E^2_\chi\) contributes at least

\[
(d_\chi-i_\chi)\bmod2
\]

cohomology dimensions. Eighty-one of the \(129\) profiles already exceed the sufficient raw bound. Forty-eight remain for the support gate.

For nontrivial determinant character, the new determinant charge pairs the two refinements of each original character. Write their source dimensions as \(d_0,d_1\). The corresponding wall maps are transposes under exterior duality, so the pair has raw kernel at least \(|d_0-d_1|\), without an incoming hypothesis. Across the six hundred determinant-nontrivial profiles, the smallest resulting global lower bound is \(9751\). All are excluded.

The main threshold is raw kernel at most \(920\). In the determinant-trivial setting the full alternating wall has odd size, so a qualifying raw kernel must in fact be at most \(919\).

## The eight small-annihilator cases

The status column records the earlier bounded screen. Every row is now excluded by the single-Fano obstruction.

Forty of the forty-eight support cases have a common raw annihilator of dimension greater than \(920\), which directly excludes them without an incoming-overlap issue. The remaining eight are:

| Full type pair | Projected charged type pair | \(s\) | \(h\) | Coefficient dimension | Maximum wall block | Ordinary raw parity bound | Common annihilator | Status after the additional argument |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| \(F_0,F_0\) | \(P_0,P_1\) | 0 | 0 | 7525 | 24578 | 479 | 339 | Excluded by \(\mathrm{SL}_2^3\) |
| \(F_0,F_6\) | \(P_0,P_0\) | 0 | 0 | 7569 | 25556 | 479 | 63 | Unresolved by this screen |
| \(F_0,F_1\) | \(P_0,P_0\) | 0 | 1 | 6490 | 23744 | 481 | 189 | Unresolved by this screen |
| \(F_0,F_6\) | \(P_0,P_0\) | 1 | 1 | 5848 | 23264 | 703 | 846 | Unresolved by this screen |
| \(F_0,F_0\) | \(P_0,P_0\) | 1 | 1 | 7044 | 24372 | 703 | 432 | Excluded by spectator refinement |
| \(F_0,F_7\) | \(P_0,P_0\) | 1 | 0 | 5731 | 23264 | 705 | 846 | Unresolved by this screen |
| \(F_0,F_1\) | \(P_0,P_0\) | 1 | 0 | 6927 | 25632 | 705 | 0 | Excluded by the triple-volume factor |
| \(F_0,F_0\) | \(P_0,M_2\) | 0 | 0 | 6775 | 24372 | 731 | 648 | Unresolved by this screen |

A positive common annihilator smaller than the raw target is not by itself an exclusion. In particular the table does not add its dimension to the incoming \(465\)-space without controlling their intersection. The known [spectator refinement](nonic-finite-refinement-obstruction.md) separately proves that its \(432\) annihilator classes and \(238\) parity classes occur in disjoint characters, giving raw kernel at least \(1135\).

## Additional pair symmetry

Consider \((F_0,F_0;P_0,P_1;s=0,h=0)\). In the modified projected block, the three coordinate-pair charges become linearly independent. A coefficient monomial therefore uses either both or neither coordinate in each pair. Every invariant coefficient is consequently invariant under an actual \(\mathrm{SL}_2\) acting on each pair, giving an \(\mathrm{SL}_2^3\) symmetry in that block.

If \(u\) of the three pair characters are nonzero, the local representation has dimension \(2^u\), and its multiplicity polynomial is

\[
t^u(1+t)(1+t^2)^{3-u}.
\tag{2}
\]

The factor \(t^u\) records one vector in each active pair; its two-dimensional choice belongs to the representation factor. The exterior top pairing on that representation is symmetric for even \(u\) and alternating for odd \(u\). Hence the wall pairing on its multiplicity space is alternating for even \(u\).

Use \(a\in\{0,1,2\}\) for the number of nonzero full-block characters, \(b\in\{0,1\}\) for the other projected-block character, and \(e\in\{0,1\}\) for the spectator character. Multiplying (2) by the remaining local character polynomials gives exactly three odd-dimensional alternating quotients after incoming:

| \(a\) | \(b\) | \(e\) | \(u\) | Multiplicity source dimension | Incoming multiplicity | Number of character choices | Representation dimension | Forced cohomology |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 2 | 4566 | 1 | 3 | 4 | 12 |
| 1 | 0 | 0 | 0 | 23557 | 6 | 14 | 1 | 14 |
| 2 | 0 | 0 | 2 | 5205 | 0 | 147 | 4 | 588 |

The incoming injection can be witnessed by the product of cubics in the other three seven-dimensional blocks, so the incoming multiplicities in this table are actual generic ranks. The cohomology bound is therefore

\[
h_C^{11}\ge12+14+588=614,
\]

and the generic raw kernel is at least \(465+614=1079\). Upper semicontinuity extends both inequalities to the entire coefficient family. The common-annihilator count \(339\) is not needed for this exclusion.

## Combined parity forces a triple volume

The unique zero-common-annihilator profile in the forty-eight-case cohort is

\[
(F_0,F_1;P_0,P_0;s=1,h=0).
\]

In the coordinate convention of the rank-eleven note, add the new charge to coordinates \(8\) and \(29\), using one-based indexing. Write

\[
u=e_8,\qquad x=e_{29},\qquad y=e_{30}.
\]

The old spectator charge imposes

\[
\#x+\#y=0\pmod2
\]

on every coefficient monomial. The new charge imposes

\[
\#u+\#x=0\pmod2.
\]

Since an exterior monomial uses each coordinate at most once, these equations force the three occupation numbers to be equal. A coefficient therefore contains either none or all of \(u,x,y\).

Let \(T=\operatorname{span}(u,x,y)\) and choose the complementary coordinate space \(R\), with \(\dim R=28\). Every coefficient in this refined family has the physical form

\[
C=\beta+\operatorname{vol}_T\,\theta,
\qquad
\beta\in\Lambda^9R,\quad \theta\in\Lambda^6R.
\tag{3}
\]

Further charge restrictions on \(\beta,\theta\) can only restrict this family and are unnecessary for the following bound.

The \(T\)-degree-one subspace is an independent summand of the complex: \(\beta\) preserves \(T\)-degree, while \(\operatorname{vol}_T\theta\) acts as zero there, and no lower \(T\)-degree can map into degree one under a shift of three. Thus

\[
\Lambda^1T\otimes H_\beta^{10}(\Lambda R)
\]

is a direct summand of \(H_C^{11}\). For every \(\beta\), elementary rank bounds give

\[
\begin{aligned}
h_\beta^{10}
&\ge
\dim\Lambda^{10}R
-\dim\Lambda^{19}R
-\dim\Lambda^1R\\
&=
\binom{28}{10}-\binom{28}{19}-28\\
&=6216182.
\end{aligned}
\]

Therefore

\[
\boxed{h_C^{11}\ge3\cdot6216182=18648546.}
\]

This proves (1) and excludes the family without a rank computation. Its zero common annihilator is fully consistent with this conclusion: the forced cycles can depend on \(\beta\), so their common intersection over all coefficients can still be zero.

## Continuation

The rank-eleven construction and all its one-row refinements are closed as wall-witness candidates. The common cause is already present in one full Fano sign factor: its invariant local degrees force a large isotropic source subspace and hence a coefficient-dependent kernel. The earlier character and support data remain useful examples of why ordinary parity and a small common annihilator do not certify a small generic kernel. Any continuation must leave coefficient families invariant under a full Fano sign factor on seven coordinates with trivial action on the remaining twenty-four.
