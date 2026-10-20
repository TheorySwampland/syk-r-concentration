# Undecic five-Fano route

Status: the proposed \(q=11,n=35\) family has an actual incoming-injection witness, zero degree-twelve common annihilator, and perfect matchings in all twelve complete monomial support graphs. These necessary gates do not prove a physical rank bound. The old unmixed family has large forced kernels, so the nonzero-character coupling is essential. Only small subset enumeration, integer polynomial convolution, and weighted graph flow were used.

## Physical family

Split the coordinate space into five seven-dimensional Fano regions. In each region, assign the seven nonzero charges of \(\mathbb F_2^3\) to its seven coordinates. The old group is

\[
G=(\mathbb F_2^3)^5.
\]

Quotient by \(v=(1,1,1,1,1)\). An allowed physical coefficient has old character zero or \(v\):

\[
C=C_0+C_v,\qquad
C_0\in E^{11}_0,\quad C_v\in E^{11}_v.
\tag{1}
\]

The coefficient space has dimension \(10430+12890=23320\). Its quotient grading has \(2^{14}=16384\) characters and twelve symmetry orbits. The maximum merged wall dimension is \(52300\); all orbit representatives and dimensions are in the [exact census](undecic-five-fano-census.md).

The wall is

\[
E^{12}\xrightarrow{C}E^{23},\qquad 35=2\cdot12+11.
\]

The top-wedge pairing is symmetric because the source degree is even. Thus a future block pencil has the convention

\[
\begin{pmatrix}A&tG\\tG^{\mathsf T}&D\end{pmatrix},
\]

and an invertible-partner Schur complement is \(A-t^2GD^{-1}G^{\mathsf T}\). Alternating rank parity and the nonic sign convention do not carry over unchanged.

## Incoming injection

There is an integral unit-minor witness for

\[
C:\Lambda^1\mathbb C^{35}\longrightarrow\Lambda^{12}\mathbb C^{35}
\]

already in the old charge-zero subspace.

Number coordinates from zero, with region offsets \(0,7,14,21,28\). Take disjoint degree-eleven monomials with supports

\[
\begin{aligned}
S_1={}&\{0,1,2,10,11,12,13,17,18,19,20\},\\
S_2={}&\{3,4,5,6,7,8,9,24,25,26,27\}.
\end{aligned}
\]

Their local degrees are \((3,4,4,0,0)\) and \((4,3,0,4,0)\). Each nonempty local support is either the Fano line with labels \(\{1,2,3\}\), or its complementary four-set \(\{4,5,6,7\}\); both have local charge zero. Put \(C=e_{S_1}+e_{S_2}\).

For each input coordinate \(i\), choose output row \(S_2\cup\{i\}\) if \(i\in S_1\), and \(S_1\cup\{i\}\) otherwise. These thirty-five rows are distinct and give a diagonal minor with entries \(\pm1\). The two support families cannot overlap because their union contains twenty-two coordinates, more than an output row's twelve.

Consequently generic incoming rank is exactly \(35\), over characteristic zero and over every field. In the quotient-character decomposition, incoming degree one occurs only in the orbit \((n_0,n_1,n_O)=(1,4,0)\), of multiplicity five, and \((0,4,1)\), of multiplicity thirty; each such character has incoming dimension one.

This open condition may be intersected with any future nonempty physical rank open in the same coefficient family. No numerical wall rank follows from the incoming witness.

## Common annihilator

The common annihilator in degree twelve of the entire coefficient space (1) is zero.

For a fixed coefficient monomial \(e_T\), multiplication sends every disjoint source monomial to a distinct output monomial. Hence its kernel is spanned by source monomials intersecting \(T\). Intersecting over all allowed coefficient monomials shows that the common annihilator is itself monomial. A source support \(S\) of size twelve lies in it precisely when its complementary twenty-three coordinates contain no degree-eleven subset of old character zero or \(v\).

This condition admits a small exact enumeration. For each of the \(128\) subsets \(R\) of one Fano region, record

\[
\left(
|R|,
\{\deg T:T\subseteq R,\ \operatorname{charge}T=0\},
\{\deg T:T\subseteq R,\ \operatorname{charge}T=1\}
\right).
\tag{2}
\]

There are only twenty-two distinct records. Convolve the two degree sets independently across five regions, retaining total complement degree twenty-three and degree-set entries through eleven. Weighted state counts after the five steps are

\[
22,\quad175,\quad642,\quad351,\quad26.
\]

The final state weights sum to

\[
\binom{35}{12}=834451800.
\]

Every final state contains degree eleven in at least one of its two degree sets. Thus every source monomial is detected by some actual allowed coefficient monomial, proving the claim.

The [enumeration script](undecic-five-fano-common-annihilator.py) and [integer record](undecic-five-fano-common-annihilator.json) retain this gate. For comparison, the old charge-zero coefficient space alone has common-annihilator dimension \(3073280\). Adding the charge-\(v\) coefficients removes this fixed obstruction.

The zero common annihilator is an intersection statement over all coefficients. It does not say that one coefficient has zero kernel.

## Region-degree support Hall gate

Fix a quotient-character representative with local character types \(0,1,O\), where \(O\) may be represented by \(2\). Its two old characters are \(\chi\) and \(\chi+v\); in an \(O\) region these are represented by \(2\) and \(3\).

A degree cell specifies the old half and the five local degrees, summing to twelve. Its weight is the product of the local character-space dimensions. Two cells are adjacent when actual disjoint local monomials exist in every region with their respective degrees and characters. Their complement then automatically has degree eleven and allowed character zero or \(v\).

The resulting bipartite cell graph gives a necessary Hall condition for full physical rank. It retains all zeros between local-degree cells; it does not replace the physical coefficient tensor by independently chosen entries when making any rank claim.

The graph can be compressed exactly by permutations of the regions preserving their \(0,1,O\) categories. A compressed cell records a multiset of degrees within each category and has weight equal to the sum of the original cell dimensions. An edge exists precisely when the two degree multisets admit a compatible matching in each category.

This compression preserves the capacitated Hall problem. Any flow on the original graph can be averaged over the finite permutation group. Conversely, a compressed edge can be expanded uniformly along the orbit of any corresponding original edge: transitivity on its two endpoint orbits makes their loads uniform. Dividing the compressed capacities among the equal-dimensional original cells therefore lifts the flow. This is a statement about the degree-cell graph, not about the finer monomial graph or the shared exterior coefficients.

All twelve compressed graphs admit full flow. They have at most \(133\) cells and \(2491\) directed support edges. Thus there is no forced raw-nullity contribution from any union of region-degree cells. The [script](undecic-five-fano-support-hall.py) and [record](undecic-five-fano-support-hall.json) contain all twelve results.

## Complete monomial support Hall gate

A finer test also passes: the actual disjointness graph on the monomial basis of each merged character has a perfect matching.

For a fixed representative, use the local linear group fixing the distinguished label \(1\) in each \(0/1\) region, and fixing both \(1\) and the representative label \(2\) in each \(O\) region. These groups have orders \(24\) and \(4\), respectively. Combine them with the region permutations preserving the \(0/1/O\) categories. Keep the two old-character halves separate.

Enumerate the group's local subset orbits, including all actual seven-bit members. A global monomial orbit is specified by multisets of these local orbits within the three region categories. Its weight is its actual number of monomials. Two global orbits are adjacent precisely when their local orbit multisets admit matchings of disjoint local members in each region.

The maximum compressed size is \(616\) monomial orbits, with \(10884\) directed support edges. All twelve weighted flows saturate the full monomial counts; the total flow for each case equals its wall dimension.

This orbit reduction is exact for the full monomial support graph. Between two orbit cells, every nonempty invariant edge graph is biregular because the group is transitive on each endpoint orbit. A quotient flow can therefore be spread uniformly over the corresponding expanded edges, giving equal load at every vertex in each cell. A saturated flow gives a fractional perfect matching in the expanded bipartite graph, and bipartite matching integrality gives a perfect matching. Conversely an expanded matching aggregates to a weighted quotient flow.

The [script](undecic-five-fano-projected-support-hall.py) and [compact certificate](undecic-five-fano-projected-support-hall.json) preserve all orbit weights, positive integer flow triples, local subset provenance, and adjacency hashes. The calculation took less than one second and did not construct a physical coefficient matrix.

Thus the actual monomial zero pattern has no Hall obstruction. Entries sharing an exterior coefficient can still satisfy determinant identities, including those forced by the incoming image. The perfect support matching is consequently not a physical full-rank witness.

## Old-family obstruction

The same Hall calculation for the unmixed old group gives substantial forced raw kernels. Let \(k\) be the number of nonzero old local characters.

| \(k\) | Old wall dimension | Hall raw-kernel lower bound | Cut source dimension | Cut neighbor dimension |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 15,435 | 8,575 | 12,005 | 3,430 |
| 1 | 25,534 | 406 | 5,782 | 5,376 |
| 2 | 23,533 | 2,023 | 12,778 | 10,755 |
| 3 | 24,015 | 1,933 | 7,811 | 5,878 |
| 4 | 25,001 | 7,293 | 16,147 | 8,854 |
| 5 | 26,150 | 6,480 | 8,160 | 1,680 |

The retained JSON records the cut cells and their neighbors. For \(k=0\), the proof is especially short: degree twelve in \(A(t)^5\) has only the local degree patterns

\[
(3,3,3,3,0),\qquad(4,4,4,0,0).
\]

Their dimensions are \(5\cdot7^4=12005\) and \(10\cdot7^3=3430\). The first subspace can pair only with the second, forcing kernel at least \(12005-3430=8575\).

Weighted over the old character multiplicities \(\binom5k7^k\), the six bounds force total raw kernel at least \(204106070\) in the old family. This lower bound concerns every old coefficient and disappears as a support obstruction after allowing the new charge-\(v\) terms; it must not be transferred to the mixed family.

The requested single zero-Fano isotropic cut is weaker. For \(k\le4\), its source dimension is

\[
U_k=
7[t^9]A(t)^{4-k}M(t)^k
+[t^5]A(t)^{4-k}M(t)^k,
\]

giving

\[
U_k=(9604,12057,10672,11386,12220)
\]

and raw bounds \((3773,0,0,0,0)\); at \(k=5\) there is no zero-character region. This is also recorded in the census.

## Resource consequence

The old six character types have minimum coordinate-star shapes

\[
\begin{gathered}
5292\times10143,\quad7152\times18382,\quad7724\times15809,\\
7866\times16149,\quad8304\times16697,\quad8928\times17222.
\end{gathered}
\]

The largest corresponding float32 cross array is \(615032064\) bytes, or \(0.573\) GiB. By contrast, the worst minimum merged-character star needs \(17856\times34444\), or \(2.291\) GiB for one array. These are storage counts, excluding factorization workspace.

The old Hall bounds show why small cross arrays alone do not make the old-base route inexpensive: several old kernels are necessarily many thousands of dimensions, and an old coordinate star need not have full row rank. Any future numerical plan must accommodate those defects before projecting the physical coupling. No such rank computation was authorized or performed here.

For a symmetric coordinate-star form

\[
\begin{pmatrix}0&B\\B^{\mathsf T}&D\end{pmatrix},
\]

the full rank is at least \(2\operatorname{rank}B\). Comparing this with the old Hall rank upper bounds gives the following gate for the selected minimum stars:

| Old \(k\) | Minimum \(W\times U\) | Hall full-rank upper bound | \(2W\) | Full row rank excluded? |
| ---: | --- | ---: | ---: | --- |
| 0 | \(5292\times10143\) | 6,860 | 10,584 | Yes; row defect at least 1,862 |
| 1 | \(7152\times18382\) | 25,128 | 14,304 | Not by this bound |
| 2 | \(7724\times15809\) | 21,510 | 15,448 | Not by this bound |
| 3 | \(7866\times16149\) | 22,082 | 15,732 | Not by this bound |
| 4 | \(8304\times16697\) | 17,708 | 16,608 | Not by this bound |
| 5 | \(8928\times17222\) | 19,670 | 17,856 | Not by this bound |

In particular, the old type-zero route requires a star method allowing a rank-deficient cross block. This is an obstruction to the old full-row implementation, not to the mixed family.

For the direct mixed route, the raw minimum stars in types \((1,4,0)\) and \((0,4,1)\) use their unique incoming coordinate. Such a choice has \(C e_a\in W\), so generic incoming injectivity forces a row defect in \(B\). Exclude that coordinate before minimizing array size. This gives the following direct-star table; coordinate indices refer to the literal representatives in the census and start at zero.

| Mixed type | Coordinate | \(W\) | \(U\) | Conditional residual \(U-W\) | Float32 bytes | GiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \((0,5,0)\) | 1 | 14,220 | 27,365 | 13,145 | 1,556,521,200 | 1.450 |
| \((1,4,0)\) | 1 | 17,314 | 33,221 | 15,907 | 2,300,753,576 | 2.143 |
| \((2,3,0)\) | 15 | 16,085 | 31,463 | 15,378 | 2,024,329,420 | 1.885 |
| \((0,4,1)\) | 1 | 17,685 | 33,999 | 16,314 | 2,405,089,260 | 2.240 |
| \((1,3,1)\) | 8 | 16,292 | 32,242 | 15,950 | 2,101,146,656 | 1.957 |
| \((2,2,1)\) | 1 | 16,227 | 31,803 | 15,576 | 2,064,269,124 | 1.923 |
| \((0,3,2)\) | 1 | 16,652 | 33,031 | 16,379 | 2,200,128,848 | 2.049 |
| \((1,2,2)\) | 8 | 16,434 | 32,582 | 16,148 | 2,141,810,352 | 1.995 |
| \((0,2,3)\) | 1 | 16,794 | 33,371 | 16,577 | 2,241,730,296 | 2.088 |
| \((1,1,3)\) | 1 | 16,872 | 33,130 | 16,258 | 2,235,877,440 | 2.082 |
| \((0,1,4)\) | 1 | 17,232 | 33,919 | 16,687 | 2,337,968,832 | 2.177 |
| \((0,0,5)\) | 0 | 17,856 | 34,444 | 16,588 | 2,460,128,256 | 2.291 |

The residual column assumes that the actual \(B\) has full row rank. None has been ranked here. If its row defect is \(\delta\), the remaining dimension after removing the \(2\operatorname{rank}B\) hyperbolic part is \(U-W+2\delta\).

Every coordinate star passes its monomial support row-Hall gate: its source monomials share a coordinate, so all their support neighbors lie in \(U\); restrict a perfect matching of the full monomial graph to those rows. This includes the two excluded incoming-coordinate stars, illustrating again that support matching does not capture coefficient identities. The displayed choices avoid that known incoming identity; they do not certify physical full row rank.

All displayed cross arrays fit below \(3\) GiB, with maximum \(2.291\) GiB. That is a dimension-level resource statement, not a bound on total process memory; factorization, Schur formation, sparse data, and workspace must be planned separately.

## Uniform scope

The [fixed-core obstruction](fixed-core-lefschetz-obstruction.md) rules out retaining a bounded Fano or cubic core while only its even-form body grows. More generally, if every coefficient term meets a fixed \(d\)-dimensional subspace, then for odd \(q>d\), at \(n=3q+2b\) with \(b=1,2\), it has nonzero cohomology in the forbidden degree \(q+b-1\). Thus a scalable construction must enlarge its active core at least linearly, or include terms supported entirely outside that core.

There is a direct grading version. For any binary grading and any linear character \(\lambda\), every invariant odd monomial meets the coordinates whose \(\lambda\)-value is zero: an odd number of coordinates of value one cannot have total value zero. These zero-value coordinates therefore form a core to which that obstruction applies.

For \(k\) complete Fano regions and \(r\) neutral coordinates, a character nonzero on every region has exactly \(3k+r\) zero-value coordinates. This remains possible in the quotient by the all-ones vector by choosing each local character to annihilate the distinguished label. At \(7k+r=3q+2b\),

\[
3k+r-q=\frac{2k+2r+2b}{3}>0.
\]

Hence this immediate grading-core obstruction does not exclude the growing Fano architecture. This compatibility is not a generic rank theorem.

The same architecture gives an algebraically uniform family for any number of regions: quotient the product Fano grading by the all-ones vector and allow both old coefficient characters. Character orbits are classified by \((n_0,n_1,n_O)\), modulo swapping \(n_0,n_1\), giving

\[
\left\lfloor\frac{(k+2)^2}{4}\right\rfloor
\]

orbits. Coefficient and wall dimensions follow from \(A(t),M(t)\), with a factor \((1+t)^r\) for neutral coordinates. Orbit growth is polynomial, but wall dimensions and the required physical rank work still grow rapidly. The present exact gates concern \(k=5,r=0,q=11\) only.

The unresolved step is a nonzero physical minor with a sufficiently small full kernel in each required character. Passing the incoming, common-annihilator, and support gates supplies a viable candidate for that step; it does not supply the minor or establish RC at a new dimension.
