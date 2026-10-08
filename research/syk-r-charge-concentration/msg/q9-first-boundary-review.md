# Nonic first-boundary review

Date: 2026-10-06. Reviewer: Lacia (`pfaffian_review`). The unit entry, input guide, and fixed conjecture were read in full. This review reads the new theorem candidate, frozen search source, independent replay source and report, and the chosen accepted extension source in full. Detailed certificate replay was coordinated with `q9_certificate_review`, avoiding a redundant second whole replay. A separate mathematical assembly review was delegated to `invariant_audit`.

## Verdict

**Accepted:** [Nonic concentration in dimension twenty-eight and twenty-nine](q9-first-boundary.md), at the exact hash below, proves generic GCW and hence the fixed `conj:RC` at $(N,q)=(28,9)$ and $(29,9)$. Together with the accepted short range, this proves both statements for $q=9$ and every $9\le N\le29$.

The new finite input is a polynomial unit-coefficient certificate giving generic $h^9(27,9)\le2$. Its exhaustive independent replay passed. The assembly uses the accepted rank-$q$ coefficient theorem with all its hypotheses satisfied on one common nonempty open set. It does not treat the individual certificate specialization as automatically satisfying unrelated generic hypotheses.

The certificate does **not** establish $h^9(27,9)=0$ or $h^9(27,9)=2$. The remaining possibilities are $0$ and $2$. It does not prove canonical Pfaffian scalar nonvanishing at $q=9$. The assembly does not prove GCW at $N=30$ or universal RC.

## Binding

All values are SHA-256. No frozen input, generator, certificate, or candidate was edited in this review.

| Artifact | Digest |
| --- | --- |
| [Theorem candidate](q9-first-boundary.md) | `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` |
| [Frozen certificate](critical-pfaffian-q9-certificate.json) | `c8c8c4a3e2440d7ddc8be58efb601329955246e0f3bdd1114090e56d468d8868` |
| [Search source](critical-pfaffian-q9.cpp) | `2ce8048d12f3a094ba518333d30f7d78e5c9d592798d9dbfd74662dc967dc3f5` |
| [Independent replay source](critical-pfaffian-q9-review.cpp) | `bfcefea38327d84a336ec3be0674b6554d0d06a39bb78acc24955f1467f19f6b` |
| [Independent replay output](critical-pfaffian-q9-review.json) | `dd133e184afeea64f602b29108a3110cb4ddad7ee2efda9717f16b736d4e650d` |
| [Independent certificate review](critical-pfaffian-q9-review.md) | `cf8891fef21be5b527771f49e967e89413f9f51d65bfc6b5f5480a3a5aa5e63f` |
| [Independent assembly review](q9-first-boundary-assembly-review.md) | `436290f488177989d29749b6933cdadaa5c6bedf9cb9e7ca1a6ed34539f84952` |
| [Rank-$q$ theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-refinement.md) | `280edfc859a159485b94388af5ecacfd4ff4bcca9bef12d09e60b97198fa3ddc` |
| [Accepted rank-$q$ review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-algebraic-review.md) | `914dc5cc4df2c570c99d18806715087d6bbce844444b7b2629cee0044a8fcdd7` |
| [Partial-factor and cone dependency](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/partial-factor-rigidity-and-quantitative-kernel-descent.md) | `50fec6e16078c902543b96122e124e1c2f25d2a213188b6439fe7678d85ef7bb` |
| [Uniform lower injection](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| [Actual cone source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-cone-product-criterion.md) | `f0d56d22f667a864c91ff23ddce96ded13ce6dd822d10ded44151b394d48d435` |
| [Fixed conjecture](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The rank-$q$ result is accepted in upstream `RESULTS.md`, item 64; the density theorem is accepted in item 46. This reviewer read their complete source statements and derivations, the complete accepted rank-$q$ review, and the full actual-cone and partial-factor dependencies. Their established rank proof was not subjected to a redundant fresh proof audit; this review checks the new use and its exact quantifiers.

## Search algorithm

The frozen generator uses only exact unsigned-integer and combinatorial operations for certificate construction. Randomness chooses proposed colors; it supplies no rank evidence. For $q=9$, all masks fit in 27 bits and the numbers of vertices, group indices, and selected colors fit in the declared integer types.

The initial Gosper enumeration lists every nine-subset of $[27]$ once. Its active-vector/direct-position-array structure removes vertices by swapping with the last live entry. For a fixed color $K$, the opposite endpoint to a disjoint vertex $I$ is exactly $[27]\setminus(K\cup I)$. The active-scan branch deletes the whole same-color matching. Deleting endpoints cannot create any new available edge; therefore a previously scanned surviving vertex never needs reconsideration.

The complementary-partition branch enumerates the nine-subsets of an 18-element complement that omit its greatest coordinate. This gives exactly one member of each unordered complementary pair, namely $\binom{17}{9}=24,310$ pairs. Its two deposit tables map the low and high nine local bits into the actual complement coordinates. A pair is taken exactly when both endpoints are active. Fixed-color edges are disjoint, so deleting during enumeration agrees with deleting all such edges simultaneously.

At the explicit-graph stage, the generator lists every disjoint pair of surviving vertices and groups edges by their complementary color. Removing a vertex marks each live incident edge once and updates that color's count. The heap discards stale counts and exhausts every selected group of multiplicity greater than one. Once the heap is empty, every surviving color has multiplicity at most one. Any ordinary matching in that residual graph can then be appended as singleton color stages. The generator's matching-library assertion is unnecessary for correctness because the retained full sequence is independently replayed.

Search time, seed, and earlier failed attempts are provenance. The fixed certificate's proof does not require replaying the search, proving that its heuristic always terminates, or obtaining a one-vertex omission.

## Independent replay

The independent verifier was written by a separate reviewer who did not read the generator. It uses a direct bitset rather than the generator's mutable position vector. For each color it fixes the **least** complementary coordinate in the first endpoint and recursively chooses eight more coordinates from the remaining seventeen. Thus it independently enumerates all $24,310$ unordered complement partitions, checks every candidate, and deletes every pair whose endpoints are both present.

This reviewer read that verifier in full. The initial subset enumeration is strictly increasing, preserves nine-element cardinality, and has the required total count. The recursive partition enumeration covers exactly one endpoint from each unordered pair. Because each fixed-color class is a matching, its in-place deletions do not hide another edge of that color. Mask, count, distinctness, final-set, prefix, and explicit-tail checks are adequate for the stated certificate. The certificate was also parsed independently with Python's JSON parser during this review, and its tail masks, pairwise disjoint matched endpoints, color order, positive counts, and vertex accounting were checked directly.

The completed independent replay verifies:

| Quantity | Value |
| --- | ---: |
| Initial vertex count | $4,686,825$ |
| Distinct selected color count | $21,600$ |
| Complement partitions checked | $525,096,000$ |
| Matched edge count | $2,343,411$ |
| Principal minor size | $4,686,822$ |
| Omitted vertex count | $3$ |
| Singleton-tail vertex count | $3,255$ |
| Singleton-tail distinct edge-color count | $38,399$ |
| Singleton-tail isolated vertex count | $3$ |
| Explicit matched tail edge count | $1,626$ |

The exact omitted masks are $15204758,34180124,79767577$. The verifier checks the whole residual tail graph, not merely the selected tail edges, and verifies that every tail color occurs once. Its $1,626$ edges cover all $3,252$ nonisolated vertices. Therefore the tail is maximum for its fixed prefix, independently of any library claim. This optimality is additional metadata; the full verified color exhaustion is already sufficient for the minor proof.

## Polynomial minor

Put $M=\binom{27}{9}$ and $B=\sum_Kc_Ke_K$. With the top-wedge pairing, the actual degree-nine multiplication matrix has entries $0$ for intersecting supports, and $\pm c_K$ for a disjoint pair whose complementary support is $K$. These are the original shared physical coefficient variables. No independent variable has been assigned to an individual edge.

Let $E_i$ be all available edges of the $i$th selected color $K_i$, and let $a_i=|E_i|$. Let $O$ be the verified final omitted set and $T$ its complement. Since vertex removal is permanent and every member of $O$ survives, no edge selected at any stage touches $O$. Thus restriction to the principal vertex set $T$ removes none of the $a_i$ edges available at that stage. This establishes the omitted-vertex condition needed in the uniqueness proof.

Any perfect matching of $T$ yielding $\prod_i c_{K_i}^{a_i}$ must use all $a_1$ edges of color $K_1$, because those are all the available edges of that color. Remove their endpoints. The same argument forces all $a_2$ edges of color $K_2$, and induction forces the entire recorded matching. Distinct selected colors make this an argument about the exact coordinate monomial, including multiplicities. There is exactly one Pfaffian matching term for it.

Under the standard Pfaffian normalization, each perfect matching contributes once with coefficient $\pm1$, and each exterior-matrix entry has coefficient $\pm1$. Hence the certified monomial has coefficient $\pm1$ in $\operatorname{Pf}(A_T)$. Its normalized sign is irrelevant to nonvanishing and has not been claimed. The two reviews' equivalent top-wedge matrix conventions may differ by a global minus sign; this does not affect the result.

Therefore $\operatorname{Pf}(A_T)$ is a nonzero integer polynomial. Since

$$
\det A_T=\operatorname{Pf}(A_T)^2
$$

and the complex polynomial ring is a domain, the determinant is nonzero. This is a symbolic proof of generic rank at least $M-3$, with no finite-field or floating-point matrix-rank inference.

For a nonzero nine-form the incoming degree-nine image is the line $\mathbb CB$. The perfect top pairing identifies the alternating radical with $\operatorname{Ann}^9(B)$. On the nonempty full-parameter-space open $U_{\mathrm{cert}}$,

$$
\dim\operatorname{Ann}^9(B)\le3,
\qquad h_B^9=\dim\operatorname{Ann}^9(B)-1\le2.
$$

Skew parity and the universal kernel line give odd corank. Thus generic corank is either $1$ or $3$, and generic $h_B^9$ is either $0$ or $2$. Deleting three vertices does not certify the larger one-vertex-deletion Pfaffian.

## Lower gap

The candidate's new direct lower-gap argument is valid for every $B\in U_{\mathrm{cert}}$, without a separate generic-injection assumption. If $0\ne\alpha\in\Lambda^p\mathbb C^{27}$ with $p<9$ obeyed $B\alpha=0$, then

$$
\alpha\Lambda^{9-p}\mathbb C^{27}\subset\operatorname{Ann}^9(B).
$$

Choose a nonzero coefficient $\alpha_S$ with $|S|=p$. Restrict multiplication inputs to $\Lambda^{9-p}\mathbb C^{S^c}$ and project outputs to basis monomials containing all of $S$. Only $\alpha_S$ contributes: the input has no coordinate in $S$, so any other $p$-support misses a necessary coordinate of $S$. This gives a scalar multiple of the injective map $\beta\mapsto e_S\wedge\beta$ and proves multiplication rank at least

$$
\binom{27-p}{9-p}=\binom{18+(9-p)}{9-p}\ge19.
$$

This contradicts $\dim\operatorname{Ann}^9(B)\le3$. Hence $H_B^p=0$ for every $0\le p<9$. Negative degrees are zero by convention.

## Common open and coefficient action

The chosen accepted extension theorem applies at $N=3q=27$ and gives rank at least $q=9$ for every nonboundary coefficient action of one fixed admissible $B$. Its required open set is nonempty: the accepted density theorem supplies injection in degree eight on 27 variables and on a fixed 26-dimensional line quotient, since $26=9+2\cdot8+1$. The quotient map on nine-forms is surjective, so its quotient-injection open pulls back to a nonempty open. For the resulting fixed $B$, good quotient lines form a nonempty open of the line space. These are the theorem's generic-line hypotheses, not an assertion about every quotient line.

Intersect that admissible open with $U_{\mathrm{cert}}$ inside the irreducible affine space $\Lambda^9\mathbb C^{27}$. The intersection is nonempty. Choose $B$ there and put $H=H_B^9$, $h=\dim H\le2$, and $Q=\Lambda^8\mathbb C^{27}$. For each nonzero $[\alpha]\in H$, the actual coefficient map

$$
Q\longrightarrow H_B^{17},\qquad \eta\longmapsto[\eta\alpha]
$$

has rank at least nine by the accepted theorem. Its rank is precisely the dimension of $(\alpha Q+BQ)/(BQ)$; the products are cycles because $B\alpha=0$, and $BQ$ is exactly the incoming boundary space in degree seventeen. Thus this step respects actual cohomology and the shared exterior coefficients.

If $h=0$, every action is injective. If $h>0$, the incidence of $([\alpha],\eta)\in\mathbb P(H)\times Q$ with $[\eta\alpha]=0$ has dimension at most

$$
\dim Q+(h-1)-9\le\dim Q-8.
$$

The projection is closed because the first factor is projective, and its image is proper by that dimension bound. A single $\eta$ outside the image acts injectively on all of $H$. There is no exchange of generic quantifiers over $B$, $\alpha$, and $\eta$. Equivalently, the accepted numerical decrement gives $k_{28}\le\max(1,k_{27}-9)\le1$, but the incidence construction also displays why one common witness suffices.

## Dimension twenty-eight

Take $C=B+z\wedge\eta$. Its literal differential on $x+z\wedge y$ is $Bx+z\wedge(\eta x-By)$, yielding

$$
H_B^{p-9}\xrightarrow{\eta}H_B^{p-1}\longrightarrow H_C^p
\longrightarrow H_B^p\xrightarrow{\eta}H_B^{p+8}.
$$

For $0\le p<9$, the adjacent old groups vanish. At $p=9$, $H_B^8=0$ gives $H_C^9=\ker(\eta:H_B^9\to H_B^{17})=0$. Duality gives upper vanishing for $p\ge19$. Therefore this one actual form has cohomology supported in $10\le p\le18$, exactly the integer points of the required closed interval $[9.5,18.5]$.

For each forbidden degree, $h_C^p=\binom{28}{p}-r_{p-9}(C)-r_p(C)$ is upper semicontinuous. The finitely many vanishing opens contain the constructed witness. Their intersection is consequently a nonempty dense open in the full coefficient space. This proves $\mathrm{GCW}_{28,9}$, and the fixed index lemma plus Euler characteristic gives all required RC multiplicities. In particular the degree-nine map has generic rank $\binom{28}{9}-1=6,906,899$.

## Dimension twenty-nine

Regard the same form on 29 variables with one unused coordinate $w$. The exact decomposition

$$
H_C^p(V_{28}\oplus\mathbb Cw)
\cong H_C^p(V_{28})\oplus w\wedge H_C^{p-1}(V_{28})
$$

puts its support inside $10\le p\le19$, precisely the closed window $[(29-9)/2,(29+9)/2]$. The same finite-open argument proves $\mathrm{GCW}_{29,9}$ on the full coefficient space and hence $\mathrm{RC}_{29,9}$. The endpoint pair in degrees ten and nineteen lies in residue $1\bmod9$, the zero-index residue allowed by the fixed conjecture.

The candidate's further statement that generic degree-nine cohomology vanishes for every $N\ge28$ is also valid: repeated unused-coordinate extension preserves the whole lower gap through degree nine, and each dimension can be generified separately. This does not control the moving concentration window in all higher dimensions. At $N=30$, degree ten becomes a newly required lower vanishing and remains outside this argument.

## Review scope

The independent [certificate review](critical-pfaffian-q9-review.md) establishes the exhaustive combinatorial input. The separate [assembly review](q9-first-boundary-assembly-review.md) checks the accepted-source hypotheses, cone, duality, spectator, and genericity steps. This report additionally reviews the complete candidate, its new direct lower-gap proof, the generator algorithm, and the independent verifier's coverage. No omitted sign normalization, heuristic matching claim, sparse-family genericity assumption, or finite-field specialization is needed for the accepted conclusions.
