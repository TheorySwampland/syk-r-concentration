# Independent review of the special-linear block

Date: 2026-10-06. Lacia independently reviewed the special-linear argument in [symmetry-reduction-progress.md](symmetry-reduction-progress.md) and the relevant companion argument in [sl-invariant-family-obstruction.md](sl-invariant-family-obstruction.md). This review did not derive the submitted claims. The unit entry, input orientation, and fixed conjecture were read in full. No finite certificate, matrix rank, or existing verification run was repeated. Exact binomial arithmetic was used for the displayed endpoint table.

## Review binding

The reviewed source SHA-256 values are:

* `symmetry-reduction-progress.md`: `95d16db4f87e52e83097576520aa9f6d8db43ed84cb5b58951d59f517888fff7`.
* `sl-invariant-family-obstruction.md`: `658abdcb281c5ae1e82727b8049e363331058a0a8d35e60d59f37c04551e5821`.

The scope comprises the full skew-Cauchy decomposition, determinant shift, exact common kernel, cubic mechanism, surviving ternary block, dimensions, orthogonal type, parity, and numerical endpoint lower bound. A separate delegated subreview checked the companion's sum-of-structured-forms and enlargement sections. The symplectic argument and wider route assessment are assigned to the parent reviewer and are not certified here.

The proof review was performed on the main note's earlier SHA-256 `6acbd1149ee0f22000995ae565f27163a37f384ee33b2ecf4dd16b55a1f0532d`. The parent reviewer confirmed that the later change was confined to the final route assessment, with preceding proof bytes unchanged. Lacia read the revised paragraphs and checked the final binding above; no proof or arithmetic rerun was needed.

## Verdict

All special-linear formulas and the stated endpoint table pass. The companion's rotated-sum and exact enlarged-family common-kernel arguments also pass. These statements concern structured coefficient families and do not refute generic RC or extend an accepted finite range.

One wording correction was raised and is now resolved in the main note's final route assessment. The earlier assertion that a candidate family must escape every common annihilator “through degree $q$” was stronger than the target $h_C^q\le q+1$ requires. Vanishing of a common annihilator is necessary in degrees below $q$ when lower-degree exactness is required. At degree $q$, the necessary inequality is instead

$$
\dim K_q(\mathcal F)-\dim\bigl(K_q(\mathcal F)\cap\mathbb CC\bigr)\le q+1
$$

for any proposed nonzero witness $C\in\mathcal F$. A shared endpoint vector can itself be a boundary, and a small surviving common endpoint subspace is compatible with the desired bound. In particular, a one-dimensional coefficient family always has its generator as a common endpoint boundary. Thus $K_q=0$ is a useful stronger preliminary test, not a necessary endpoint condition. The revised main note now gives the correct quotient contribution and explicitly labels zero common annihilator through degree $q$ as a stronger screening test. This resolves the only correction found in this review. The companion itself states its stronger test with the appropriate caution.

## Decomposition and determinant shift

The decomposition

$$
\Lambda^p(A\otimes U)=\bigoplus_{\substack{|\lambda|=p\\\ell(\lambda)\le q,\ \lambda_1\le3}}S_\lambda A\otimes S_{\lambda'}U
$$

has the correct rectangle, transpose, and product-group multiplicity. The classical statement and rectangle restrictions are explicitly present at the start of Section 3 of the cited primary source, [Dalipi and Felder, *Howe duality and dynamical Weyl group*, with an appendix by Gurenkova](https://arxiv.org/html/2208.13055v3#S3). The direct Schur–Weyl/sign-isotypic explanation in the companion supplies an independent derivation of the identity used here.

At degree $q$, every allowed partition has the unique shape $(3^a,2^b,1^c)$ with $3a+2b+c=q$. Its transpose is $(a+b+c,a+b,a)$. The determinant is the only degree-$q$ polynomial $\mathrm{GL}(A)$ representation that restricts trivially to $\mathrm{SL}(A)$, so the full invariant coupling family is precisely $\det A\otimes\operatorname{Sym}^qU$.

For fixed $C$ in this family, the $\mathrm{GL}(A)$ equivariance is correctly interpreted as a map from $\det A\otimes\Lambda^pV$. Tensoring by the determinant adds one to all $q$ parts, including padded zeros. Width-three source components therefore demand a width-four target and are killed. This argument requires no $\mathrm{GL}(U)$ invariance of the fixed coupling.

## Exact common kernel

The reverse inclusion is valid for every exterior degree. Let $C_1$ be a volume of $A\otimes u_1$ and let $U'=\langle u_2,u_3\rangle$. Wedge with $C_1$ is injective on $\Lambda^p(A\otimes U')$. Every width-at-most-two partition appearing in the full source appears nontrivially in that subspace. Its $\mathrm{GL}(A)$ isotypic subspace lies in the corresponding full product-group summand, since distinct partitions of the same degree give distinct $\mathrm{GL}(A)$ types.

The intersection of kernels over the entire coupling family is product-group stable. Because the product-group decomposition is multiplicity-free, this intersection is a sum of whole irreducible summands. The injective restriction excludes every summand of width at most two. Together with the absent-target inclusion, this proves exactly the asserted width-three common kernel. For $p>2q$, every allowed partition has width three and the target exterior power is zero, consistently with the formula. At $p=0,1,2$, the common kernel is zero.

At $p=3$, the unique width-three partition is $(3)$, giving $\operatorname{Sym}^3A\otimes\det U$ with dimension $\binom{q+2}{3}$. The elementary pure-power argument independently produces precisely this space. For $q\ge5$, degree three has no incoming boundary and lies below the $N=3q$ closed window. Its residue is nonzero-index and has unique center $q+3$, so these particular couplings fail pointwise RC as stated. The $q=3$ endpoint is correctly kept separate.

The shadow $\Omega_a\wedge\Lambda^{q-3}(V/L_a)$ is well-defined without choosing a splitting: changing a lift by an element of $L_a$ gives zero after wedging with its top volume. Its dimension is $\binom{3q-3}{q-3}$. Scaling the row $L_a$ verifies that $C$ has row degree one, whereas this shadow has row degree three. The shadow therefore misses the boundary line. Its asserted strict lower bound for $q\ge5$ holds already at $q=5$, and follows thereafter from monotonicity of binomial coefficients up to the middle.

The sum of three column volumes also gives the claimed low-degree injection witness. Each volume complex has cohomology only in degrees $1,\ldots,q-1$, and the odd-degree differential obeys the usual tensor sign rule. The tensor-product cohomology begins at degree three. Thus degrees one and two can be injective generically within this restricted family without contradicting the common cubic obstruction.

## Surviving ternary block

For $\lambda_b=(2^b,1^{q-2b})$, adding $(1^q)$ gives exactly $(3^b,2^{q-2b},1^b)$, whose transpose is $(q,q-b,b)$. The multiplicity-space duality is correct because the highest weight of

$$
\det(U)^q\otimes S_{(q-b,b,0)}U^*
$$

is $(q,q-b,b)$.

The horizontal-strip calculation is explicit: starting from $(q-b,b,0)$, the added boxes occupy columns $q-b+1,\ldots,q$ in row one, columns $b+1,\ldots,q-b$ in row two, and columns $1,\ldots,b$ in row three. These three disjoint column intervals contain $q$ boxes in total. Pieri therefore gives multiplicity one in $\operatorname{Sym}^qU\otimes S_{(q-b,b)}U$. The pure-column injection used for the common-kernel proof demonstrates that the actual exterior multiplication realizes a nonzero map on each block. This does not establish its generic matrix rank, and the source does not claim that it does.

The $\mathrm{GL}_3$ dimension formula gives

$$
m_b=\frac{(q-2b+1)(q-b+2)(b+1)}2.
$$

The other dimension follows from the multiplicity-one decomposition

$$
\Lambda^bA\otimes\Lambda^{q-b}A=\bigoplus_{j=0}^{b}S_{(2^j,1^{q-2j})}A.
$$

Its dimension is $\binom qb^2$. Subtracting the analogous identity with $b-1$ leaves $d_b=\binom qb^2-\binom q{b-1}^2$, with the prescribed zero convention at $b=0$.

## Orthogonal type and parity

Twisting the preceding decomposition by $\det A^{-1}$ identifies it with $\operatorname{End}(\Lambda^bA)$. Its $j$th summand has highest weight

$$
(1^j,0^{q-2j},(-1)^j).
$$

Negating and reversing this weight gives the same weight, proving self-duality directly. The summands are pairwise inequivalent. The invariant trace pairing $\operatorname{tr}(XY)$ is symmetric and nondegenerate on the whole endomorphism space. Pairings between distinct summands vanish by Schur's lemma, so its restriction to each self-dual summand is nondegenerate and symmetric. This establishes the required orthogonal type without an unproved sign convention.

After choosing the top-volume identification, the endpoint pairing is $B_C(\alpha,\beta)=C\wedge\alpha\wedge\beta$. Swapping the degree-$q$ arguments changes its sign because $q$ is odd. On an isotypic summand with the symmetric irreducible-factor pairing just established, the remaining multiplicity-space pairing must therefore be alternating. This proves the skew symmetry claimed for $M_b(C)$ under the displayed duality.

If $b$ is odd, both $q-b+2$ and $b+1$ are even, so their product remains even after division by two. If $b$ is even, both those factors are odd, while $(q-2b+1)/2\equiv(q+1)/2\pmod2$. Hence $m_b$ is odd exactly when $q\equiv1\pmod4$ and $b$ is even.

For $b=0$, $C\wedge C=0$ places $C$ in the radical. When $q\equiv3\pmod4$, the multiplicity dimension is even, so this radical has dimension at least two; removing its boundary line leaves at least one class. When $q\equiv1\pmod4$, the compulsory $b=0$ radical may consist of that boundary line, but every positive even $b$ contributes at least $d_b$ classes. The width-three common kernel is disjoint from all these surviving summands and from the boundary. Thus the contributions can be added as in the note. The zero coupling only increases cohomology and also satisfies the lower bounds.

## Arithmetic check

Exact integer evaluation gives:

| $q$ | Sequence $(d_b)$ | Sequence $(m_b)$ | $R_q$ | Parity contribution after the boundary | Lower bound |
| ---: | --- | --- | ---: | ---: | ---: |
| $3$ | $(1,8)$ | $(10,8)$ | $10$ | $1$ | $11$ |
| $5$ | $(1,24,75)$ | $(21,24,15)$ | $1281$ | $75$ | $1356$ |
| $7$ | $(1,48,392,784)$ | $(36,48,42,24)$ | $78660$ | $1$ | $78661$ |
| $9$ | $(1,80,1215,5760,8820)$ | $(55,80,81,64,35)$ | $3904615$ | $10035$ | $3914650$ |

All four submitted rows agree. The companion's explicit hook block also has the claimed dimension: the hook-content product is $\binom{q+2}{2}\binom{q-1}{2}$ on $A$, and the $U$ factor has dimension $\binom{q-1}{2}$. This block is distinct from the determinant boundary component.

## Companion enlargement check

The delegated independent check found no correction in either assigned section.

For the rotated sum, if $C_i\in(L_i)$ and $S=\sum_iL_i$, then $C\in(S)$ and a nonzero volume of $S$ annihilates $C$. The inequality $\dim S\le\sum_i\dim L_i<q$ proves that this is a lower-degree class with no incoming boundary, regardless of row intersections.

At $3s=q$, the product of one row volume from each summand annihilates every coupling sum. At the identity tuple of decompositions, the products over $s$ distinct rows provide $\binom qs$ independent coordinate monomials. A fixed minor is therefore nonzero on a nonempty Zariski-open subset of the decomposition parameter space. This open set is independent of coupling coefficients, giving the stated bound for every permitted coupling sum over any decomposition in that open set. Subtracting at most one boundary dimension gives $\binom qs-1$. For odd divisible $q\ge9$, it exceeds $q+1$; the exceptional $q=3$ case is correctly omitted.

For $W_m$, multiplication by each fixed permitted coordinate monomial cannot cancel images from distinct disjoint source supports. A source support $S$ therefore fails to be a universal annihilator precisely when its complement contains a permitted $q$-set. For $d\le2q$, at least $q$ coordinates remain; the remaining requirement is that at least $q-m$ rows remain nonempty. Selecting one coordinate from each of those rows and extending to a $q$-set proves sufficiency. This is equivalent to $S$ containing at most $m$ complete rows, proving the exact common-kernel formula and the sharp threshold $m=\lfloor q/3\rfloor$. The endpoint cases $m=0$, $m=q$, $d=0$, and $d=2q$ are consistent. The restriction $d\le2q$ is essential because the entire multiplication map vanishes for larger $d$.

The companion properly distinguishes this vanishing of the shared kernel from injectivity for an individual coupling. No existence or generic-rank conclusion follows from the enlarged-family test alone.
