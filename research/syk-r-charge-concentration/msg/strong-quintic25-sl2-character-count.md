# Strong quintic 25 SL2 character count

Date: 2026-10-06. This is the explicitly authorized count-only calculation for the distinct representation $V=\operatorname{Sym}^{24}\mathbb C^2$. The Markdown style skill is applied. No physical differential, highest-weight basis, differential rank, or certificate replay was computed. The existing spin-two repair source and its review package were not changed.

## Result

The five-dimensional invariant quintic family passes every character and dimension check performed here:

* The necessary strong cohomology characters in degrees eleven and twelve have no negative irreducible multiplicities.
* The incoming-corrected degree-ten quotient character has no negative multiplicities.
* Every required rank through degree ten is nonnegative and fits both the source and target multiplicity spaces.

These are necessary conditions. The required physical minors have not been proved nonzero, and no strong25 form is supplied.

The compressed matrices are substantial: all degrees through ten have $339966061$ dense scalar slots at one coefficient specialization, or $1699830305$ slots for five separately stored coefficient pencils. The largest compressed block is $2356\times2356$. Physical weight spaces reach dimension $110780$, and one explicitly stored dense highest-weight basis can have $284373144$ scalar slots. Storing every such basis through degree twelve would use about $55.75$ GiB at four bytes per slot. These are storage counts, not observed memory use or runtime estimates.

A deliberately smaller prospective first gate tests only invariant quartic and quintic annihilators. The selected proposal is exactly two deterministic product-rank checks, with twenty and ten columns and $1613360$ raw output slots. Neither gate nor any later physical rank work has been run. Further authorization is required; passing this count does not trigger a physical calculation.

## Archive boundary

A bounded search for $\operatorname{Sym}^{24}$, quintic25/SL2 character material, and the quotient dimension searched the unit's message, work, and output material. A follow-up search for the representation and quintic25/SL2 phrases searched the upstream work and output snapshot. The dimension searches found existing quotient-dimension mentions, but the bounded check found no matching full character calculation for this invariant family. Filename checks found the separate four-quadratic reduction and spin-two repair routes. This is a record of the checked overlap, not an exhaustive novelty claim.

The present family uses a different representation from $\operatorname{Sym}^{12}\oplus4\operatorname{Sym}^2$ in [the spin-two repair note](strong-quintic25-spin-two-repair.md). Its protected spin-$25$ module is not imported into this calculation.

## Reproduction and exact arithmetic

The retained [count-only script](strong-quintic25-sl2-character-count.py) writes the adjacent [complete JSON result](strong-quintic25-sl2-character-count.json):

~~~sh
uv run research/syk-r-charge-concentration/msg/strong-quintic25-sl2-character-count.py
~~~

The command overwrites only its adjacent JSON. It uses exact Python integers and no external dependency. It constructs neither exterior differential entries nor any linear-algebra rank.

Spin $j$ means the irreducible $V_j=\operatorname{Sym}^{2j}\mathbb C^2$. In these units the weights of $V$ are the integers $-12,-11,\ldots,12$. The dynamic program expands

$$
\prod_{w=-12}^{12}(1+tz^w)
$$

through exterior degree twelve. Write $w_{p,j}$ for its coefficient of $t^pz^j$. The irreducible multiplicity is

$$
m_{p,j}=w_{p,j}-w_{p,j+1}.
\tag{1}
$$

The largest spin is $78$, attained at exterior degrees twelve and thirteen. Exterior duality and self-duality give $m_{25-p,j}=m_{p,j}$, supplying the remaining degrees.

The script checks weight symmetry, nonnegativity of every actual exterior multiplicity, and

$$
\sum_j(2j+1)m_{p,j}=\binom{25}{p}.
$$

It also checks the dimensions of the three virtual characters below. The JSON retains every exterior multiplicity, all $869$ degree/spin rank rows for $0\le p\le10$, and all $1264$ physical highest-weight cost rows for $0\le p\le15$, including zero rows. The physical-cost rows are arithmetic estimates from the characters; no listed chart was constructed.

An independent count component check used the Gaussian-binomial recurrence

$$
G_{n,k}(q)=G_{n-1,k}(q)+q^{n-k}G_{n-1,k-1}(q)
$$

and the weight offset $12p-p(p-1)/2$. It matched all $2054$ exterior irreducible multiplicities for degrees zero through twenty-five in the retained JSON. This is an independent count check, not a fresh review of the complete note or a physical rank certificate. Separate source/JSON component audits found no defect in the count, cost formulas, or modular-chart lift explanation.

## Necessary character

For a strong quintic, the only allowed cohomology degrees are eleven through fourteen. Euler characteristics in each residue modulo five, together with exterior duality, require

$$
[H^{11}]
=[\Lambda^{11}V]-[\Lambda^9V]-[\Lambda^6V]
+[\Lambda^4V]+[V],
\tag{2}
$$

$$
[H^{12}]
=[\Lambda^{12}V]-[\Lambda^8V]-[\Lambda^7V]
+[\Lambda^3V]+[\Lambda^2V].
\tag{3}
$$

The characters in degrees fourteen and thirteen are the respective dual characters.

Under the required exactness below degree ten, the incoming map in degree ten has character $[\Lambda^5V]-1$, not zero. Thus the quotient on which its symmetric middle pairing must become nondegenerate has character

$$
[Q^{10}]=[\Lambda^{10}V]-[\Lambda^5V]+1.
\tag{4}
$$

| Necessary representation | Dimension | Singlet multiplicity | Negative multiplicity |
| --- | ---: | ---: | --- |
| $H^{11}$ | $2250000$ | $28$ | None |
| $H^{12}$ | $3640625$ | $114$ | None |
| $Q^{10}$ | $3215631$ | $76$ | None |

The full spin multiplicities of (2)–(4) are recorded in the table at the end and in the JSON. In particular, the incoming rank is $\binom{25}{5}-1=53129$, and the target degree-ten rank is $3215631$.

The invariant dimensions in exterior degrees zero through twelve are

$$
(1,0,0,0,4,5,2,13,54,84,80,110,181).
$$

Hence the invariant quintic coefficient space has dimension five. There is no invariant cubic on this representation. The degree-ten pairing is symmetric, and every occurring $SL_2$ irreducible has even highest weight and an invariant symmetric bilinear form. Odd multiplicity alone therefore supplies no alternating-matrix obstruction here.

## Required rank and exact criterion

Choose an actual basis $C_1,\ldots,C_5$ of invariant quintics, if and when a physical calculation is authorized. On multiplicity spaces, exterior multiplication by $C(c)=\sum_\alpha c_\alpha C_\alpha$ gives linear pencils

$$
D_{p,j}(c):M_{p,j}\longrightarrow M_{p+5,j},
\qquad
\dim M_{p,j}=m_{p,j}.
$$

The required ranks through degree ten are

$$
r_{p,j}
=\sum_{a=0}^{\lfloor p/5\rfloor}(-1)^a m_{p-5a,j},
\qquad 0\le p\le10.
\tag{5}
$$

Every number in (5) is nonnegative and at most both $m_{p,j}$ and $m_{p+5,j}$.

A strong invariant quintic exists if and only if every pencil $D_{p,j}$ has an $r_{p,j}$-minor that is not identically zero. Zero-size minors count as one. Necessity follows from exactness. Conversely, each nonzero minor defines a nonempty open subset of the same irreducible five-dimensional coefficient space. Their finite intersection is nonempty. At an intersection point, $D_pD_{p-5}=0$ and induction force the ranks to equal (5), giving exactness through degree ten. Exterior duality then gives exactness from degree fifteen onward.

This criterion permits different coefficient witnesses for different blocks; it would prove generic existence in the family, without necessarily specifying one common finite tuple. The count has not verified any of these polynomial minors.

There is an exact reduction of the required lower-degree rank work. If a nonzero quintic has $\operatorname{Ann}^5(C)=\mathbb CC$, then $d_C$ is injective in degree four. Otherwise a nonzero four-cycle $\alpha$ would satisfy $\alpha\wedge V\subseteq\mathbb CC$. But $\dim(\alpha\wedge V)\ge25-4=21$: choose a nonzero coordinate coefficient of $\alpha$, and its products with the twenty-one coordinates outside that support have independent corresponding coefficients. This contradicts containment in a line.

Degree-four injectivity propagates to all smaller degrees by wedging any putative lower kernel element to a nonzero four-vector. Hence a complete physical certificate can test all spin blocks only in degrees five through ten. Degree-five rank targets imply its one-dimensional kernel, and then the argument gives every lower injection. This reduction applies to the entire degree-five map; passing only its singlet block is not enough. The count and cost table retain all degrees zero through ten as requested.

## Compressed matrix cost

Each raw compressed block has $m_{p,j}m_{p+5,j}$ scalar entries. These are dense slots, not independent parameters or predicted nonzero entries.

The block sizes in the next table are source multiplicity times target multiplicity. Physical raising-chart sizes below are rows times columns.

| Source degree $p$ | Required total rank | Nonzero raw block count | Raw dense entry sum | Largest raw block | Its spin |
| --- | ---: | ---: | ---: | --- | ---: |
| $0$ | $1$ | $1$ | $5$ | $1\times5$ | $0$ |
| $1$ | $25$ | $1$ | $146$ | $1\times146$ | $12$ |
| $2$ | $300$ | $12$ | $3714$ | $1\times410$ | $17$ |
| $3$ | $2300$ | $31$ | $49971$ | $4\times816$ | $15$ |
| $4$ | $12650$ | $41$ | $439443$ | $17\times1533$ | $18$ |
| $5$ | $53129$ | $50$ | $2584088$ | $56\times2321$ | $18$ |
| $6$ | $177075$ | $57$ | $10643421$ | $169\times3105$ | $17$ |
| $7$ | $480400$ | $63$ | $31315915$ | $406\times3565$ | $19$ |
| $8$ | $1079275$ | $68$ | $67040987$ | $861\times3604$ | $18$ |
| $9$ | $2030325$ | $72$ | $105390783$ | $1533\times3089$ | $18$ |
| $10$ | $3215631$ | $75$ | $122497588$ | $2356\times2356$ | $19$ |

The sum is $339966061$ slots, approximately $1.27$ GiB at four bytes per slot, if all raw blocks at one specialization were simultaneously retained. Storing all five coefficient pencils multiplies this by five, to approximately $6.33$ GiB. Streaming one block at one coefficient specialization is the planned organization; no need to store all five large pencils has been established.

The largest raw block has $5550736$ slots, about $21.17$ MiB at four bytes per slot. Its required rank is $2305$, because the spin-$19$ incoming multiplicity is $51$. Across all degrees, the largest target multiplicity is $3604$.

The sum of $r_{p,j}^2$ is $186574391$: this is the number of slots in one square maximal-minor witness per block, before omitting redundant lower-degree tests. In degree ten alone, the symmetric quotient dimensions in (4) give $58728390$ upper-triangular slots. These quotients depend on the coefficient and assume lower exactness; this last count does not define a fixed five-coefficient quotient pencil.

## Physical basis and lift cost

Multiplicity matrices require actual bases or charts in the physical exterior weight spaces. For each $p,j\ge0$, the highest-weight space is the kernel of the raising map

$$
\mathsf E_{p,j}:(\Lambda^pV)_j\longrightarrow(\Lambda^pV)_{j+1}.
\tag{6}
$$

Its dimensions are $w_{p,j}$ and $w_{p,j+1}$; in characteristic zero it is surjective, with kernel dimension $m_{p,j}$. In the monomial basis, each source column of (6) has at most $p$ entries. This initial sparsity does not bound elimination fill or the density of its kernel basis.

An explicitly materialized dense highest-weight basis has $w_{p,j}m_{p,j}$ slots. A normalized chart can leave the free-coordinate identity block implicit, saving $m_{p,j}^2$ of those slots. The JSON reports the uncompressed dense-basis count consistently. The counts cover highest vectors only, not all lowered descendants.

| Physical degree | Largest weight-space dimension |
| --- | ---: |
| $4$ | $362$ |
| $5$ | $1394$ |
| $6$ | $4370$ |
| $7$ | $11322$ |
| $8$ | $24591$ |
| $9$ | $45207$ |
| $10$ | $70922$ |
| $11$ | $95514$ |
| $12,13$ | $110780$ |
| $14$ | $95514$ |
| $15$ | $70922$ |

Three concrete physical sizes illustrate the construction burden:

* The invariant quintic coefficient basis is a five-dimensional kernel of a $1389\times1394$ raising matrix. Its initial raising matrix has at most $6970$ entries.
* The largest raw middle block, at $p=10,j=19$, uses a $39803\times42159$ raising matrix and a highest-weight kernel of dimension $2356$. Its dense kernel basis has $99326604$ slots, about $379$ MiB at four bytes per slot.
* The largest dense highest-weight basis in the full degree range occurs at $p=12,j=14$, and at its dual degree thirteen: the raising matrix is $81118\times84484$, its kernel dimension is $3366$, and the dense basis has $284373144$ slots, about $1.06$ GiB at four bytes per slot. The initial raising matrix has at most $1013808$ entries. Separately, the degree-twelve singlet chart has dimensions $110599\times110780$.

Summed over all unique degree/spin pairs from degrees zero through fifteen, the dense basis count is $28493871737$ slots, about $106.15$ GiB at four bytes per slot. Through degree twelve it is $14963916748$ slots, about $55.75$ GiB. Duality can avoid independently reconstructing the higher-degree representation data, but obtaining compatible target coordinate charts still needs a construction. Target basis vectors need not all be stored when normalized free coordinates suffice to extract an equivariant image.

These are estimates for a specified dense representation, not lower bounds on every algorithm. A naive dense factorization of a raising pivot would additionally use $w_{p,j+1}^2$ slots. Sparse or implicit charts may reduce memory; their fill and runtime have not been measured. The exact physical-basis construction is therefore a material feasibility question left by the count.

## Prospective small gate

This first gate is deliberately limited to invariant quartic and quintic annihilators. It is separate from a full strongness certificate and has not been run.

First construct rational bases

$$
A_5=(\Lambda^5V)^{SL_2},\quad\dim A_5=5,
\qquad
A_4=(\Lambda^4V)^{SL_2},\quad\dim A_4=4.
$$

Their source raising charts have dimensions $1389\times1394$ and $358\times362$. Normalized bases occupy at most $6970$ and $1448$ dense scalar slots. Their rational lift must use a nonzero full-row-rank pivot minor as described in the later plan; no target highest-weight chart is needed for this gate.

If stored densely, the two raising matrices themselves have $2065862$ scalar slots, about $8.26$ MB at four bytes per slot, before elimination workspace. This is separate from the output counts below.

Two bounded options are available:

| Prospective option | Physical output | Dense output slots | Naive monomial-pair checks |
| --- | --- | ---: | ---: |
| One fixed nonzero coefficient candidate | $C\wedge A_4$ in weight-zero degree nine, and $C\wedge A_5$ in weight-zero degree ten | $45207\cdot4+70922\cdot5=535438$ | At most $4\cdot1394\cdot362+5\cdot1394^2=11734692$ |
| Full small coefficient-product test | $A_5\otimes A_4$ and $\Lambda^2A_5$ | $45207\cdot20+70922\cdot10=1613360$ | At most $20\cdot1394\cdot362+10\cdot1394^2=29524920$ |

The outputs use raw weight-zero physical coordinates, of dimensions $45207$ and $70922$. The first option needs approximately $2.14$ MB of output at four bytes per slot; the second approximately $6.45$ MB. These figures exclude basis-chart work, coefficient heights, and rank workspace. The monomial-pair bounds are before removing intersecting supports and collecting repeated outputs; they are not runtime measurements.

For the first option, fix a rational coefficient tuple and a good prime before testing. Required ranks are four for $C\wedge A_4$ and four for $C\wedge A_5$, the latter retaining the forced line $\mathbb CC$. Passing proves only absence of extra invariant quartic and quintic annihilators at that point. It does not prove full degree-four injection, full degree-five exactness, or strongness. A failed candidate is inconclusive about the whole family and does not authorize an automatic search.

The second option has a stronger possible conclusion. If the twenty $A_5A_4$ product vectors and the ten $\Lambda^2A_5$ product vectors are each independent, then every nonzero invariant $C$ passes both singlet gates. Indeed the first product map is then injective on $C\otimes A_4$, and the second is injective on the four-dimensional space $C\wedge A_5\subset\Lambda^2A_5$. No such injectivity is asserted.

The selected prospective gate is this stronger two-product test, with fixed prime $65521$ and no candidate search or retry. Its exact declarative construction, ordering, rational lift, stop rule, and output scope are frozen separately in [the product plan](strong-quintic25-sl2-product-plan.json), before any physical generator is written or run. That plan uses $e_i=x^{24-i}y^i$, lexicographically ordered increasing wedge tuples, the raising rule $\mathsf E e_i=i e_{i-1}$, earliest pivot columns, and free-coordinate identity kernel bases. It prescribes exactly the two product ranks $20$ and $10$ and retains their nonzero minors if attained.

A failed modular rank would not prove a characteristic-zero deficiency. Even an independently established characteristic-zero kernel of a full product map would not by itself exclude the desired singlet gates: a kernel in $A_5\otimes A_4$ might contain no nonzero decomposable $C\otimes\alpha$, and a kernel in $\Lambda^2A_5$ might contain no nonzero decomposable $C\wedge D$. Thus failure would defeat this sufficient test, not establish an invariant-family obstruction. Success would prove only $H_C^4{}^{SL_2}=H_C^5{}^{SL_2}=0$ for every nonzero invariant $C$, with the degree-five incoming line retained. It would not prove the full groups vanish.

## Prospective full certificate

This is a proposal for a later authorized phase. No physical basis or differential in this plan has been constructed.

1. **Certify the five actual coefficients.** Use the physical polynomial basis $v_m=x^{12+m}y^{12-m}$ and its ordered exterior monomials. Construct the integer raising matrix on the weight-zero quintic space and produce a rational normalized five-column kernel chart. Check the resulting exterior quintics are killed by raising and lowering and are independent. A proposed binary-form or Vandermonde formula is useful only if it supplies these physical coefficients and efficient evaluation; no such formula is assumed here.

2. **Construct reusable highest-weight charts with a rational lift.** For each required $(p,j)$, retain a modular full-row-rank pivot minor of (6), of size $w_{p,j+1}$. The known characteristic-zero character fixes the exact kernel dimension. Inverting that pivot produces a rational chart over the localization at its determinant, whose reduction is the modular chart used later. Thus subsequent compressed minors concern actual characteristic-zero maps. Equality of an observed kernel dimension alone is not the whole lift argument: the pivot and its invertibility must be retained. Charts depend on the representation and can be reused across coefficient tuples.

3. **Budget physical construction before the expensive blocks.** Bound or measure sparse factorization fill and streamed kernel-column memory for the physical sizes above. Both the $39803\times42159$ middle chart and larger target charts matter. Fully retaining all dense bases is outside the proposed organization. There is no elapsed-time forecast from the count alone.

4. **Evaluate one fixed coefficient specialization at a time.** For a chosen rational tuple, combine the five physical quintics first, then apply that single form by literal signed wedge multiplication to streamed highest-weight basis columns. Use normalized target free coordinates to extract compressed images, or use exterior duality and the Weyl pairing where that supplies the target chart. Verify that the image satisfies the target highest-weight equations. Store one compressed block and its needed chart data. Do not materialize all five large pencils. The paired degree-ten calculation needs only its source highest chart and its Weyl image, rather than a separately stored dual target basis.

5. **Retain exact minors in every necessary degree.** Prove the targets (5) in all spin blocks for degrees five through ten. Full degree-five exactness then implies all lower injections by the lemma above. A nonzero $r_{p,j}$-minor modulo a good prime proves a nonzero rational minor on the lifted chart. Different blocks may use different coefficient tuples and primes, since the resulting nonempty open conditions intersect. A generic existence proof is distinct from a certified common finite tuple.

6. **Keep the degree-ten incoming image.** At spin $j$, its multiplicity is $b_j=m_{5,j}-\delta_{j0}$ and the quotient size is $n_j=m_{10,j}-b_j$. A nonzero $n_j\times n_j$ principal minor of the symmetric paired highest-weight block suffices together with the separately certified degree-five ranks. At the common open intersection, the incoming image lies in the radical and has dimension $b_j$, so this minor forces maximal rank modulo that image. It does not assert that the full $m_{10,j}\times m_{10,j}$ block is invertible.

7. **Audit lifting and assemble the conclusion.** A prime such as $65521$ avoids the small ladder and Casimir normalization factors through highest weight $156$, but each actual chart denominator and recorded pivot must still be nonzero modulo the chosen prime. A fresh reconstruction must verify physical coefficient invariance, exterior signs, basis-chart compatibility, incoming annihilation, and the retained minors. The finite open-intersection argument and exterior duality then give strong support $[11,14]$. The representation count alone supplies none of those physical minors.

The stored evidence would identify the actual rational coefficient basis, physical chart pivots, coefficient tuple, prime, selected row and column indices, and nonzero determinant for each required minor. Repeated primes or a reconstructed full ambient rank are not necessary merely to corroborate a nonzero exact minor.

This plan accounts for lower-degree exactness and the physical lift. Its later feasibility gate is actual chart construction and assembly cost. Further authorization is required before either the small gate or this full phase.

## Full virtual multiplicity

All spins above $78$ have multiplicity zero.

| Spin $j$ | $H^{11}$ | $H^{12}$ | $Q^{10}$ |
| ---: | ---: | ---: | ---: |
| 0 | 28 | 114 | 76 |
| 1 | 204 | 268 | 319 |
| 2 | 268 | 490 | 459 |
| 3 | 432 | 643 | 703 |
| 4 | 490 | 854 | 834 |
| 5 | 655 | 992 | 1060 |
| 6 | 699 | 1198 | 1182 |
| 7 | 854 | 1321 | 1389 |
| 8 | 894 | 1501 | 1487 |
| 9 | 1028 | 1610 | 1677 |
| 10 | 1058 | 1771 | 1752 |
| 11 | 1185 | 1854 | 1910 |
| 12 | 1193 | 1992 | 1966 |
| 13 | 1302 | 2051 | 2095 |
| 14 | 1304 | 2160 | 2118 |
| 15 | 1389 | 2198 | 2223 |
| 16 | 1374 | 2278 | 2220 |
| 17 | 1449 | 2286 | 2289 |
| 18 | 1415 | 2346 | 2265 |
| 19 | 1471 | 2330 | 2305 |
| 20 | 1429 | 2356 | 2253 |
| 21 | 1462 | 2322 | 2271 |
| 22 | 1409 | 2327 | 2197 |
| 23 | 1433 | 2268 | 2187 |
| 24 | 1362 | 2253 | 2101 |
| 25 | 1372 | 2177 | 2071 |
| 26 | 1301 | 2142 | 1967 |
| 27 | 1293 | 2056 | 1925 |
| 28 | 1214 | 2004 | 1812 |
| 29 | 1203 | 1904 | 1754 |
| 30 | 1116 | 1847 | 1640 |
| 31 | 1097 | 1740 | 1574 |
| 32 | 1013 | 1669 | 1455 |
| 33 | 984 | 1563 | 1389 |
| 34 | 901 | 1490 | 1271 |
| 35 | 874 | 1380 | 1201 |
| 36 | 788 | 1307 | 1092 |
| 37 | 759 | 1201 | 1023 |
| 38 | 683 | 1128 | 918 |
| 39 | 650 | 1029 | 857 |
| 40 | 577 | 958 | 761 |
| 41 | 550 | 864 | 702 |
| 42 | 481 | 802 | 619 |
| 43 | 455 | 717 | 567 |
| 44 | 396 | 657 | 492 |
| 45 | 370 | 583 | 450 |
| 46 | 318 | 532 | 385 |
| 47 | 299 | 465 | 348 |
| 48 | 250 | 422 | 296 |
| 49 | 234 | 365 | 265 |
| 50 | 196 | 328 | 220 |
| 51 | 180 | 281 | 198 |
| 52 | 147 | 250 | 162 |
| 53 | 138 | 210 | 143 |
| 54 | 109 | 188 | 116 |
| 55 | 102 | 156 | 102 |
| 56 | 80 | 136 | 80 |
| 57 | 73 | 112 | 71 |
| 58 | 56 | 98 | 54 |
| 59 | 53 | 78 | 47 |
| 60 | 38 | 68 | 36 |
| 61 | 36 | 53 | 31 |
| 62 | 26 | 46 | 22 |
| 63 | 24 | 35 | 20 |
| 64 | 16 | 30 | 13 |
| 65 | 16 | 22 | 12 |
| 66 | 10 | 20 | 8 |
| 67 | 10 | 14 | 7 |
| 68 | 6 | 11 | 4 |
| 69 | 6 | 8 | 4 |
| 70 | 3 | 7 | 2 |
| 71 | 4 | 4 | 2 |
| 72 | 1 | 4 | 1 |
| 73 | 2 | 2 | 1 |
| 74 | 1 | 2 | 0 |
| 75 | 1 | 1 | 1 |
| 76 | 0 | 1 | 0 |
| 77 | 1 | 0 | 0 |
| 78 | 0 | 1 | 0 |

## Scope

This note establishes the exact character counts, required rank sizes, and explicit dense storage estimates. It leaves actual basis construction, the physical coefficient family, and every required nonzero differential minor to a separate authorized and reviewed phase. The count result and prospective plan are separate from the frozen spin-two repair review package.
