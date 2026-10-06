# Symmetry reduction review

## Verdict

Accept the corrected main source and the two companion derivations in the scopes detailed below. The special-linear common-kernel calculation and both symplectic obstruction mechanisms are valid. The main source's initial claim that zero common annihilator through degree $q$ was necessary for a critical witness was too strong; its author corrected that statement during this review. The actual obstruction proofs were unchanged.

| Reviewed source | SHA-256 |
| --- | --- |
| [Symmetry reduction](symmetry-reduction-progress.md) | `95d16db4f87e52e83097576520aa9f6d8db43ed84cb5b58951d59f517888fff7` |
| [Special-linear derivation](sl-invariant-family-obstruction.md) | `658abdcb281c5ae1e82727b8049e363331058a0a8d35e60d59f37c04551e5821` |
| [Two-copy symplectic derivation](sp-two-copy-obstruction.md) | `1894c20c904ac8133279dd801ff6ca72f591585561cc312dce8c19dc1bbe7c17` |

All three sources were read in full. The main source was initially read at hash `6acbd1149ee0f22000995ae565f27163a37f384ee33b2ecf4dd16b55a1f0532d`. The corrected final paragraphs were then read, and restoring their old text reproduced that exact initial hash, establishing that the preceding proofs were unchanged. The reviewer did not participate in any of the derivations, including the symplectic argument coauthored by the earlier component reviewer. A fresh delegated [special-linear block review](sl-block-independent-review.md) checks the decomposition, form type, parity, table, and companion enlargement claims. Its subordinate companion check is disclosed there. The existing [component review](symmetry-reduction-component-review.md) was read for provenance, not treated as an independent audit of its coauthored symplectic section.

These results exclude specified construction families. They do not refute generic RC or establish a new concentration range. In particular, the two-copy symplectic result is an obstruction to the sufficient small-endpoint target, not a claim of off-window cohomology.

## Full decomposition and determinant shift

The exterior Cauchy decomposition includes all partitions with at most $q$ rows and first row at most three. Taking the sign-isotypic part of the tensor-power Schur–Weyl decomposition yields the conjugate partition on $U$ and multiplicity one for the product group. The classical statement and both rectangular restrictions were checked directly in [Dalipi–Felder, Section 3](https://arxiv.org/html/2208.13055v3#S3), whose paper has an appendix by Gurenkova. The multiplication-map arguments here are deductions from that statement, rather than claims supplied by that paper.

At total degree $q$, all partitions are $(3^a,2^b,1^c)$ with $3a+2b+c=q$. Restricting to the two-column case would omit genuine source components. The unique special-linear invariant type in degree $q$ has highest weight $(1^q)$, so its entire invariant coefficient space is exactly $\det A\otimes\operatorname{Sym}^qU$.

For fixed $C$ in that space, its determinant transformation makes multiplication a $\mathrm{GL}(A)$ map from $\det A\otimes\Lambda^pV$. A source highest weight $\lambda$ must consequently map to $\lambda+(1^q)$, with zero parts padded to length $q$. If $\lambda_1=3$, the required first row is four and is absent from the target exterior decomposition. This kills the whole component for every $C$, independently of multiplicity-space parity or any symmetry in $U$ of that individual coefficient.

## Exact common kernel

The reverse inclusion in the common-kernel statement is sound. A pure column volume $C(u_1)$ wedges injectively with the exterior algebra of the complementary two columns. Every width-at-most-two partition in degree $p$ has a nonzero corresponding subspace in those columns. Its source component is therefore not killed by every coupling.

The intersection of all family kernels is stable under $\mathrm{GL}(A)\times\mathrm{GL}(U)$ because the family itself is stable. The Cauchy components are pairwise distinct irreducibles for that product group, each occurring once. A stable intersection must be a direct sum of whole components, so none of the surviving width-at-most-two components can contribute. This proves the exact equality, not just a lower bound.

The argument also handles high degrees: when $p>2q$, no width-at-most-two partition can fit in $q$ rows, and all source components are killed, consistently with the exterior target being zero. At degrees zero, one, and two the common kernel is zero. At degree three it is precisely $\operatorname{Sym}^3A\otimes\det U$, of dimension $\binom{q+2}{3}$. None of these common-kernel assertions identifies the kernel of an individual generic coupling.

The elementary row-volume argument independently confirms the cubic mechanism. Pure powers span $\operatorname{Sym}^qU$; after extending any nonzero $a\in A$ to a basis, every pure column volume contains one factor in $a\otimes U$. Its row volume therefore annihilates every allowed $C$. In the one-factor-per-column component those row volumes correspond to $a^{\otimes3}$, whose span is the symmetric cube.

For odd $q\geq5$, degree three has no incoming boundary and lies below the closed window $[q,2q]$. Its residue is nonzero-index because the omitted residue at $N=3q$ is residue zero, whereas $q$ does not divide three. Its unique central degree is $q+3$. Thus the special forms violate the pointwise profile in that residue, without contradicting the full-space generic conjecture.

The endpoint shadow of one row volume has dimension $\binom{3q-3}{q-3}$. Its row degree is three, while $C$ has row degree one, so it is disjoint from the boundary line. The displayed endpoint lower bound therefore needs no subtraction of one in the special-linear case. For $q\geq5$, it exceeds $q+1$, already excluding both odd congruence classes. The three-column-volume witness has tensor-product cohomology starting in degree three, which correctly demonstrates that lower injection in degrees one and two can coexist with this obstruction.

## Surviving block and parity

For $\lambda_b=(2^b,1^{q-2b})$, adding the determinant gives $\mu_b=(3^b,2^{q-2b},1^b)$ and conjugate $(q,q-b,b)$. The target $U$-module is the dual of $S_{(q-b,b)}U$ twisted by $\det(U)^q$. The Pieri strip is horizontal: its new boxes occupy disjoint columns in the three rows, with total size $q$. Thus the bilinear covariant has multiplicity one. The pure-column injection proves that the actual wedge block is nonzero; it does not prove invertibility for generic $C$.

The multiplicity-space dimension is the three-variable Weyl dimension

\[
m_b=\frac{(q-2b+1)(q-b+2)(b+1)}2.
\]

Exterior Pieri gives the multiplicity-free decomposition of $\operatorname{End}(\Lambda^bA)$ into the determinant-untwisted components indexed by $j=0,\ldots,b$. Subtracting the consecutive decompositions yields $d_b=\binom qb^2-\binom q{b-1}^2$. Their highest weights are $(1^j,0^{q-2j},-1^j)$, hence self-dual and pairwise inequivalent. The invariant symmetric trace form on the endomorphism space cannot pair two inequivalent such summands; its restriction to each is therefore nondegenerate. This justifies orthogonal type rather than assuming it from self-duality alone.

The full endpoint pairing is alternating because $q$ is odd. Its restriction to an orthogonal irreducible factor must therefore be symmetric on that factor and alternating on the multiplicity space. This establishes the alternating nature of every $M_b(C)$.

For odd $b$, the last two factors in the numerator of $m_b$ are even, leaving an even result after division by two. For even $b$, both are odd, and the remaining parity is that of $(q+1)/2-b$, hence of $(q+1)/2$. Therefore the stated parity equivalence is exact.

The $b=0$ component contains the boundary vector $C$ in its radical. When $q\equiv3\pmod4$, its multiplicity dimension is even, so a nonzero radical has dimension at least two; quotienting by the boundary leaves an additional class. When $q\equiv1\pmod4$, every positive even $b$ has odd multiplicity and contributes at least $d_b$ classes, while the forced $b=0$ line can be the boundary. The width-three common kernel is disjoint from that boundary component.

The dimension formula and these parity additions give exactly the displayed pairs $(R_q,\text{cohomology lower bound})$: $(10,11)$, $(1281,1356)$, $(78660,78661)$, and $(3904615,3914650)$ for $q=3,5,7,9$. These are lower bounds from exact representation dimensions; no rank of an individual covariant matrix is inferred. In particular the $q=3$ family is excluded from the small-endpoint target even though its endpoint degrees are allowed by GCW.

## Three-copy symplectic obstruction

The central element $-I_A$ acts by $(-1)^r$ on old exterior degree $r$ and trivially on $Z$. Invariance therefore forces even old degree. An odd total degree requires positive odd spectator degree, so every invariant coupling lies in the ideal generated by $Z$. This proves the obstruction for the entire invariant coefficient space, including all mixed invariant quadratics, without a commutation or simultaneous-diagonalization premise.

The spectator volume is a nonzero annihilator. For $\dim Z=3$ and $q\geq5$, it gives genuine lower-degree cohomology. Its endpoint shadow has dimension $\binom{3q-3}{q-3}$; subtracting at most the one-dimensional incoming image gives the stated bound minus one, still strictly greater than $q+1$. Unlike the special-linear case, no disjointness from the boundary line has been assumed.

The general involution statement is valid when the fixed space has dimension below $q$: its volume gives a lower cycle; if that dimension is zero, every invariant odd coupling is itself zero. This argument excludes the stated three-spectator family for $q\geq5$. It does not supply the same exclusion at $q=3$, where the spectator volume has endpoint degree rather than lower degree.

## Two-copy symplectic obstruction

This part was checked independently of the contributing component review. Write $q=2s+1$ with $s\geq1$. In the two-copy old space, weight coordinate $+2$ requires selecting both positive-weight copies and no negative copy for that coordinate. Obtaining $(2,\ldots,2)$ therefore determines exactly one exterior monomial and forces old degree $2s$. No other old degree contains this weight. The simple raising operators kill that monomial: positive-to-positive replacements repeat an already selected vector, and the remaining raising operator acts on an absent negative vector.

Complete reducibility then puts this unique highest vector in one copy of $R_{2\omega_s}$. No other copy can occur in any old exterior degree, since every such copy would contain its highest weight. At total degree $q$, it must be tensored with exactly one spectator, giving the entire isotypic component $R_{2\omega_s}\otimes Z$, with odd multiplicity $\dim Z=2s+3$.

Orthogonal type is proved directly. The old space has dimension $4s$; its middle wedge pairing on degree $2s$ is symmetric and symplectic-group invariant. A Weyl representative sends the highest vector to the wedge of both negative copies in every coordinate. Both vectors lie in the same irreducible, and their wedge is a nonzero old volume. The restricted invariant pairing is therefore nonzero, hence nondegenerate by irreducibility, and symmetric.

For invariant $C$, the endpoint pairing is invariant and alternating. No inequivalent isotypic component can pair with this self-dual irreducible. Schur's lemma therefore gives a tensor product of its symmetric form with an alternating form on the odd-dimensional multiplicity space. The latter has nonzero radical, so at least one full copy of the irreducible lies in the literal endpoint kernel. The boundary line is trivial representation type and cannot meet this nontrivial copy. This proves the claimed cohomology lower bound, including $C=0$ when the boundary disappears.

Signed permutations give $2^s$ weights in the highest-weight orbit. The negative long-root action is nonzero: it replaces either of the two selected final positive vectors by its negative partner, producing two distinct noncancelling exterior monomials. Its weight has one zero coordinate, and its orbit has $s2^{s-1}$ elements, disjoint from the first orbit. Thus the dimension bound $(s+2)2^{s-1}$ follows without a dimension classification. For $s\geq2$, it is at least $2(s+2)>2s+2=q+1$. For $s=1$, the irreducible is the three-dimensional symmetric square, so the strict obstruction is not obtained. The main source and companion preserve that exception.

## Broader family and enlargement

The rectangular special-linear argument has the correct divisibility and degree restrictions. Central scalars eliminate invariants unless $r\mid q$. For $q=rk$ and a nontrivial factor $r\geq3$, invariants transform by $\det(A)^k$, forcing row degree exactly $k$ under scaling any chosen row. Multiplication by a $(2k+1)$-form from that $3k$-dimensional row is zero. The degree is below $q$ except at $(r,k)=(3,1)$, handled by the cubic endpoint result.

For a sum of forms in ideals generated by $L_i$, the volume of $\sum_iL_i$ annihilates the sum. Its nonvanishing uses the volume of the actual span, not a product of volumes that might vanish on intersecting subspaces. Therefore $3r<q$ excludes every sum of $r$ rotated three-row-ideal forms, with no transversality assumption.

The special-linear companion's endpoint case $3r=q$ also has the right quantifiers. Products of one row volume from each decomposition annihilate every permitted sum. At coincident decompositions, selecting distinct rows gives $\binom qr$ independent monomials. The corresponding polynomial minor remains nonzero on a nonempty open of decomposition choices, uniformly over the coupling coefficients. Subtracting at most one boundary gives its claimed generic-decomposition endpoint bound. No successful family beyond this threshold is asserted.

For $W_m$, wedging with a fixed coordinate coupling cannot cancel two distinct source supports. A support $S$ of degree $d\leq2q$ fails to annihilate the whole family exactly when its complement contains $q$ coordinates meeting at least $q-m$ rows. There are at least $q$ complementary coordinates; the remaining condition is precisely that at most $m$ rows are completely contained in $S$. This proves the companion's exact common-kernel formula, including $m=0,q$ and the degree endpoints. At $m=\lfloor q/3\rfloor$, the required $m+1$ full rows would have degree greater than $q$, giving the announced vanishing through that degree. Smaller $m$ has the explicit product-of-row-volumes obstruction, so the threshold is sharp for this sequence.

## Corrected acceptance boundary

The corrected final paragraph distinguishes two different requirements. Any common cycle below degree $q$ is a genuine lower cohomology class; moreover its endpoint shadow has cohomology dimension at least $2q>q+1$, so it rules out the small-endpoint target. At degree $q$, however, the relevant common contribution is

\[
K_q(\mathcal G)/(K_q(\mathcal G)\cap\mathbb CC),
\]

and it may be nonzero while fitting within the allowed endpoint bound. Thus zero common kernel through degree $q$ is a stronger useful screening condition, not a necessary condition for a critical witness. The author-applied correction now states this accurately.

The enlarged family's passing that screen does not control a kernel varying with the coefficient. No generic rank conclusion follows from it. The special-linear family fails the small-endpoint target for every odd $q\geq3$; both symplectic variants are excluded by the stated arguments for odd $q\geq5$, with their cubic limitations retained. Only the lower-degree obstructions assert pointwise off-window failure. No conclusion here is a generic counterexample to RC.

No finite matrix or certificate was rerun. The only numerical work used by the block subreview was exact binomial arithmetic for the displayed representation dimensions. No source or input was edited by this reviewer, and no commit was made.
