# Uniform positivity and rank review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for all three complete frozen sources, without correction.**

## Frozen source

Paths are relative to `research/syk-r-charge-concentration/`.

| Complete source | SHA-256 |
| --- | --- |
| `msg/uniform-positivity-and-rank-progress.md` | `2404dfc0d2df8d37054c12429e95da60df35fd2483c10f5a5684aa18178524cf` |
| `msg/whole-complex-positivity-obstruction.md` | `d018bcf3c16b207e5b1d14869913cf78ce094644ea9a3d9dd1fc4c8147f3185d` |
| `msg/gaussian-pfaffian-factor-reduction.md` | `878cec7bf807e1abc9a9486aa05c34652f0456a797649bfb4578b4a396849043` |

The companion hashes in the main source agree with the actual complete companion files. All three sources were read in full and remain unchanged.

## Independence and method

This reviewer had no discovery, derivation, drafting, or preliminary-check involvement in these results or their contributor checks. The review independently checked every theorem, proof, consequence, stated exception, and RC interpretation in the three sources. The two external inputs were checked directly in their primary papers.

The uninvolved child `bounded_block_check` independently checked the complete main source's raw matrix-space arguments and relation-preserving algebra, including both rectangular orientations and the empty-relation case $N<2q$, and returned PASS. The uninvolved child `string_edge_audit` independently checked the complete Gaussian source's algebraic factorization, incoming-aware cohomology bounds, and border argument, and returned PASS at the bound hash. The present reviewer independently checked these arguments and the complete fixed-basis positivity companion.

No numerical rank run, matrix computation, certificate replay, source edit, aggregate edit, or commit was made. The review distinguishes raw free-field rank, actual relation-preserving matrix coefficients, and scalar exterior multiplication throughout.

## Raw exterior matrix space

For $q\ge1$ and $0\le p\le N-q$, both source and target dimensions are positive. In the exterior monomial bases, $A_S^*A_S$ is the projection onto source supports disjoint from $S$, while $A_SA_S^*$ is the projection onto target supports containing $S$. Counting those supports gives exactly

$$
\sum_SA_S^*A_S=\binom{N-p}{q}I_U,
\qquad
\sum_SA_SA_S^*=\binom{p+q}{q}I_W.
$$

The equality $au=bw$ follows by factorial cancellation. It uses neither oddness nor a representation-theoretic assumption.

For any complex subspace $E\subseteq U$, the operator $M_E=\sum_SA_SP_EA_S^*$ is positive semidefinite, is bounded above by $bI_W$, and has image contained in $\mathcal AE$. Cyclicity gives $\operatorname{tr}M_E=a\dim E$. Its trace is at most $b$ times its rank, and its rank is at most $\dim\mathcal AE$. This proves the full normalized expansion inequality for every subspace, including non-coordinate subspaces. The identical argument for the adjoint family proves the reciprocal inequality.

The imported free-field criterion was verified directly in the cited primary PDF. Fortin–Reutenauer's Theorem 1 on printed page 4 identifies rank at most $r<\min(w,u)$ with constant row and column transformations displaying the corresponding zero rectangle. It covers rectangular linear pencils over a commutative base field, including the homogeneous complex pencil here. [Fortin–Reutenauer, Theorem 1](https://www.mat.univie.ac.at/~slc/s/s52reut.pdf).

When $w\ge u$, such a rectangle supplies an input subspace of dimension $u-j$ whose image has dimension at most $i$, with $i+j<u$. This contradicts the expansion inequality, whose factor $w/u$ is at least one. When $u\ge w$, transpose-adjoint of the same zero rectangle supplies an adjoint input of dimension $w-i$ with output of dimension at most $j$; $i+j<w$ and the reciprocal expansion yield the contradiction. Thus the proof establishes $\operatorname{ncrk}\mathcal A=\min(u,w)$ in both rectangular orientations. It does not merely rule out a common kernel or prove the square case.

## Scalar boundary and coefficient relation

Oddness is needed only for the complex comparison. For scalar coefficients, $C^2=0$, so the incoming image lies in the outgoing kernel. If $C\ne0$ and $q\le p\le N$, select a nonzero coefficient with support $I$ and a disjoint $(p-q)$-set $J$. In $C e_J$, the coefficient of $e_{I\cup J}$ comes only from $I$, and is nonzero. Hence the incoming image is genuinely nonzero in the stated range.

For $q\le p\le(N-q)/2$, the raw pencil therefore has full noncommutative column rank while each nonzero scalar specialization has a nonzero kernel. At $N=3q+1,p=q$, the scalar incoming image is exactly $\mathbb CC$, yielding the stated upper bound $\operatorname{crk}\mathcal A\le\binom{3q+1}{q}-1$. The zero specialization also satisfies it. GCW at this degree requires that the scalar kernel equal the incoming line; full raw column rank is a different question and cannot establish that equality.

A fixed linear map killing $C$ on a nonempty coefficient-open set is zero, since that open set spans the full coefficient space. This verifies the precise moving-line quotient obstruction, without excluding a coefficient-dependent quotient.

For matrix coefficients, terms with overlapping supports vanish. For each disjoint unordered pair, oddness gives

$$
\mu_{e_S}\mu_{e_T}\otimes X_SX_T
+\mu_{e_T}\mu_{e_S}\otimes X_TX_S
=\epsilon(S,T)\mu_{e_{S\cup T}}\otimes[X_S,X_T].
$$

Thus equations (9)–(10) have the correct signs and no missing factor of two. Applying the squared operator to exterior degree zero proves necessity of each relation, since the $e_K$ are independent; the expansion proves sufficiency in every degree. If $N<2q$, the relation set is empty and every substitution squares to zero for the exterior-degree reason, exactly as the formulas assert. In that range the raw nonzero maps have $p<q$, so this creates no conflict with the scalar-boundary discussion.

The quadratic quotient algebra consequently represents exactly the matrix substitutions defining an odd exterior differential on the full exterior algebra. Commuting coefficient matrices satisfy its relations, but the source makes no unsupported claim that all solutions commute. On the relation locus, image containment gives

$$
\operatorname{rank}\mathcal D_{X,p}
\le d\binom Np-\operatorname{rank}\mathcal D_{X,p-q}.
$$

At $p=q$, a rank-$d$ stacked incoming column gives the displayed deficit of $d$. One invertible coefficient block suffices for that incoming rank. These are direct statements about the complex, not applications of a free-field rank theorem to the relation algebra. A further implication back to the scalar family is explicitly left unproved.

## Fixed-basis positivity

For two nonnegative matrices with zero product, each summand in each product entry is nonnegative. A nonzero incoming row and a nonzero outgoing column at the same intermediate coordinate would make one product entry positive. This proves both directions of the nonnegative chain lemma.

In arbitrary fixed real bases of degrees $0,q,2q$, the first differential's coordinates are independent nonzero linear functionals of $C$, up to the fixed nonzero scalar basis of degree zero. A full-dimensional nonempty Euclidean-open set cannot lie in their finite union of zero hyperplanes. If that column is nonnegative on the open set, there is therefore a point where all entries are strictly positive. At this point $C\ne0$. The zero composition forces the second matrix to be identically zero, while a disjoint-support coefficient proves $C:\Lambda^qV\to\Lambda^{2q}V$ is nonzero when $N\ge2q$. This contradiction covers all the stated fixed real basis changes and also the endpoint case $q=1$.

The path-model consequence requires the same intermediate basis for the two maps, as the source expressly states. Finite sums of products of nonnegative edge weights give nonnegative matrix entries, so such a simultaneous representation of the first two differentials is impossible on a full-dimensional open coefficient set. Both source degrees $0$ and $q$ are strictly below $(N-q)/2$ when $N>3q$, so omitting only midpoint maps does not remove this obstruction. The theorem does not assert that every arbitrary pair of adjacent maps in every degree is obstructed; its proved pair is $d_0,d_q$.

For an individual finite real complex, choosing boundary vectors, their preimages, and homology representatives gives the stated $0$–$1$ normal form. On the chart $\ell(C)\ne0$, the formula

$$
P_C(v)=v-\frac{\ell(v)}{\ell(C)}C
$$

has kernel $\mathbb RC$ and image $\ker\ell$. It identifies the actual boundary quotient with this fixed complement, and the induced differential is $d_q(C)|_{\ker\ell}$. The rational dependence of the identification is correct. Once the incoming line is removed, the earlier positive incoming column is absent, so the positivity argument supplies no obstruction to a separate quotient construction. The source's listed exceptions and limitations follow.

## Singular auxiliary Gaussian factorization

The finite exterior exponential has principal Pfaffian coefficients with the stated normalization: even pair factors commute, their ordering multiplicity cancels the exponential factorial, and reordering the exterior generators supplies the Pfaffian signs. Extracting the ordered full auxiliary volume therefore gives the desired physical generating function.

Every auxiliary alternating form admits a decomposition into a nondegenerate even block and its radical. The basis change alters full auxiliary extraction by a nonzero determinant scalar. The radical dimension $r$ is odd and positive because the auxiliary dimension is odd. An empty nondegenerate block is allowed.

The two triangular factors in equation (7) are transposes of one another because $(B^{-1})^{\mathsf T}=-B^{-1}$. Direct multiplication gives exactly the lower block $H'+(P')^{\mathsf T}B^{-1}P'$, with determinant-one congruence. Thus the Pfaffian Schur correction has the claimed plus sign. In the adapted matrix the eliminated coupling to the radical is zero, so no radical-radical or new radical-physical correction appears. Applying the identity to every remaining even subset gives equation (8), including the empty-block convention.

The factors $a_\mu L_\mu$ are even, mutually commuting, and square-zero. Extracting all radical generators moves each $L_\mu$ past the later auxiliary generators, producing $(-1)^{r(r-1)/2}$. The degree-$q$ part is consequently precisely the product of all $L_i$ with the indicated power of the effective two-form, up to a nonzero scalar. No inverse of an odd-dimensional skew block is used.

If $r>q$ or the $L_i$ are dependent, that degree-$q$ component is zero. Otherwise wedging with their volume kills exactly the terms containing the forced-factor subspace, reducing the residual power to the quotient $V/U$. Alternating normal form proves that its power of order $(q-r)/2$ is nonzero exactly when the quotient two-form has rank at least $q-r$. This verifies every zero case and equation (11), including $r=q$, where the remaining power is zero and the rank threshold is vacuous.

## Positive specialization and individual cohomology

Okada's Proposition 2.2, equation (2.7), was checked directly in `1706.01029v1`. Its convention uses $(x_j-x_i)/(x_j+x_i)$ and the matching product over $i<j$, exactly as in the source. With the auxiliary parameter zero and positive increasing physical parameters, all off-diagonal denominators used in the specialization are nonzero; the skew diagonal is zero by definition. [Okada, Proposition 2.2](https://arxiv.org/pdf/1706.01029v1).

The auxiliary-to-physical entries are all one. Hence extracting that auxiliary generator from $\exp(a_0\ell+\omega)$ gives exactly $\ell\omega^{(q-1)/2}/((q-1)/2)!$. Its displayed Pfaffian coefficients are all strictly positive, yet it has the nonzero linear annihilator $\ell$. This is a valid positive-coefficient example; the source correctly makes no stronger total-positivity or positive-Grassmannian assertion.

For a nonzero Gaussian coefficient with independent forced factors spanning an $r$-plane $U$, every element of $(U)$ annihilates it. The degree-$p$ part of that ideal has dimension $\binom Np-\binom{N-r}p$. When $p<q$ there are no incoming boundaries, so the stated cohomology lower bound follows. In degree one it is positive, and degree one lies strictly below the GCW window for $N\ge q+3$. A nonzero linear factor can also be extended to every source degree between one and $q-1$, proving the stated critical-injection obstruction in that range. These claims do not infer a new deficit for arbitrary unfactored coefficients.

## Small sum and border

Choose one linear factor from every nonzero summand. Their span has dimension $r\le R$, and the total coefficient belongs to the ideal it generates even when the summands have different auxiliary dimensions or physical coordinate choices. For $C\ne0$, its degree-$q$ cycle space contains $\Omega_U\Lambda^{q-r}W$, of dimension $\binom{N-r}{q-r}$. The complete incoming boundary in degree $q$ is the one-dimensional line $\mathbb CC$. Subtracting at most this one dimension gives equation (18), so the proof does not confuse annihilators with cohomology.

For $R\le q-1$, the binomial coefficient decreases as $r$ increases, yielding equation (19). Since $N>q$, the resulting bound is positive. At $r=q$, the volume cycle survives unless $C$ is proportional to it. In that exceptional case an exterior monomial using $q-1$ independent vectors of $U$ and one vector outside $U$ is a nonzero cycle independent of $C$. Such an outside vector exists because $N>q$. This handles the potential boundary exception and proves equation (20). The zero coefficient has full cohomology and causes no exception.

For fixed $R\le q$, the set of pairs $(U,C)$ with $U\in\operatorname{Gr}(R,V)$ and $C$ mapping to zero in $\Lambda^q(V/U)$ is closed. Its projection to the coefficient space is closed because the Grassmannian is projective. Spans of fewer than $R$ chosen factors can be enlarged to $R$-planes. Therefore the entire border of the sum family remains in this ideal-incidence image. The same cycle argument applies there; no convergent choice of individual factors is assumed.

At $N=3q+1$, the weakest bound with $R\le q-1$ is $\binom{2q+2}{1}-1=2q+1$. The $R=q$ argument still gives positive degree-$q$ cohomology. This degree lies below the first permitted integer degree $q+1$. The residue-zero Euler sum is exactly

$$
1-\binom{3q+1}{q}+\binom{3q+1}{2q}-(3q+1)
=\frac{q}{q+1}\binom{3q+1}{q}-3q>0.
$$

For example, uniform positivity follows from $\binom{3q+1}{q}\ge\binom{3q+1}{2}>3(q+1)$ for $q\ge3$. The unique central degree in that residue is $2q$, so the surviving degree-$q$ class violates the fixed RC placement as well as GCW. This validates the necessary lower bound of $q+1$ Gaussian summands, including border sums, while giving no sufficiency at that number.

## Archive comparison and scope

The fixed baseline and current route map were checked. The complete symmetric-chain sign and uniform color-weight sources were read for the stated comparison: their local color cancellations do not replace the new simultaneous nonnegative-complex argument. The complete Clifford coherent-orbit source and its independent review, and the complete symplectic Schur source and its independent review, were read. The former's all-chart factor normal form is unconditional; its separate representation-label premise is not imported here. The latter supplies the prior small-factor obstruction, not a general positivity theorem. The complete ballot Vandermonde source was read for its distinct failure of a blanket total-positivity implication. No archived numerical evidence was rerun or used as a premise for these new direct proofs.

| Comparison source or review | SHA-256 |
| --- | --- |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
| `msg/symmetric-chain-sign.md` | `5f65e46b61bb8a9a1baffd3904115b5cb00548161d4a2e7472748b888dc45b30` |
| `msg/uniform-color-weight.md` | `b39ebf4e65e423e2d731365fcaf1ed61046dca9b3b396bf8fbaad46266577011` |
| `input/upstream/work/primary-so3-clifford-coherent-obstruction.md` | `0d575d50ebe2a7d7175fa1d4bd8ce3d21daae7c10e4cde10c7c26efadd95d4e8` |
| `input/upstream/work/primary-so3-clifford-coherent-independent-review.md` | `c735197ffc1777ba0ddcd0951064c895fde6d7a05941a391bfeeed68e52e8cba` |
| `input/upstream/work/strongodd-symplectic-schur.md` | `0ab8f9d036e145a560d6daaf408a2ab3c9ade005a072712e5408c135ff780e13` |
| `input/upstream/work/strongodd-symplectic-schur-independent-review.md` | `aaa30c186ffe43f790db9d85f7839b75c86c5647022d524c30485e3322967bcf` |
| `input/upstream/work/ballot-vandermonde-frontier.md` | `0bb11b6541ac21e5d8c36bd70d83a2b9affc88c1c89ae70bf3336dbff05e72c0` |

The package proves raw noncommutative full rank and its scalar limitation, an obstruction to a common nonnegative model of the first two differentials, and a factorization with quantitative cohomology obstructions for the stated Gaussian families and their small border sums. It neither supplies a generic scalar exactness theorem nor refutes generic RC. A positive determinant on an actual coefficient-dependent boundary quotient, richer non-Gaussian coefficients, or a relation-preserving approach with a proved scalar implication remain outside these exclusions. All three complete frozen sources pass as stated.
