# Independent review of the exterior strength Koszul bridge

Date: 2026-10-08. Reviewer: Lacia (`/root/degree_ten_physical_review`). Verdict: **PASS for both complete frozen sources and the bounded exactness theorem.** No source correction is required.

## Source binding

The complete reviewed package consists of:

*    [Collective exterior strength forces bounded Koszul exactness](exterior-strength-koszul-bridge.md), SHA-256 `c27b35dec4820a7b6b8be0532baaab66cbc1fdd1aa3347f75b3da8f2853bc449`.
*    [Exterior collective strength and tuple universality](exterior-collective-strength-universality.md), SHA-256 `dce41952575353f1c3a88c7b0939571cbaf96625c37474551ab012870cc0080b`.

Lacia read both entire files and verified both supplied hashes. The review covers their complete statements, the block construction, all gradings, the actual Koszul maps, arbitrary spectators, the common-map specialization, the primary literature input, and the final Laughlin application and limitation.

The reviewer did not contribute to either derivation. A fresh read-only component audit by `/root/degree_ten_physical_review/exterior_tuple_universality_review` independently inspected the primary statements and the tuple deduction, including degree-zero parameters and dependent tuples. Its conclusion agrees with this review. Contributor checks were not substituted for independent review. No source was changed, and no matrix computation, parameter scan, certificate replay, aggregate edit, or commit was used.

## Primary input

The primary reference was opened and checked directly: Bik, Danelon, Draisma, and Eggermont, [*Universality of High-Strength Tensors*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9054888/). Corollary 2.5.4 supplies finitely many lower-functor exceptional images outside which specialization to a fixed target is surjective. Its ambient functor may be any pure polynomial functor over an algebraically closed characteristic-zero field. Lemma 3.2.3 uniformly bounds the strength of images of polynomial transformations from lower-degree functors to an irreducible functor. Its source need not be pure: the proof explicitly accommodates degree-zero parameters. The functor order and strength convention in Section 2 agree with those used in the companion.

These are the external premises. The companion correctly labels the collective-strength statement as a deduction from them, rather than presenting it as a separately numbered theorem of the paper.

## Tuple deduction

Take $P=(\Lambda^r)^{\oplus s}$ and fix a target $W$ of dimension $n$. This $P$ is pure and homogeneous of degree $r$. For any exceptional transformation $\alpha:Q\to P$, the relation $Q\prec P$ forces $\deg Q\le r$. Otherwise the highest nonzero component of $Q$ would have to be a quotient of zero.

Moreover, the degree-$r$ component is a proper quotient of $P$. If it were all of $P$, a lower positive or degree-zero component of $Q$ would again have to be a quotient of the corresponding zero component of $P$ at the highest remaining difference; if there were no difference, the functors would be isomorphic, contrary to the strict order. Semisimplicity therefore gives

\[
Q_r\simeq(\Lambda^r)^{\oplus a},\qquad a<s.
\]

Scalar naturality assigns positive weight equal to the functor degree to each positive-degree variable, and weight zero to $Q_0$. Every output has weight $r$. Thus a term involving $q_r$ is linear in that variable, cannot contain any other positive-degree variable, and can have polynomial coefficients in $q_0$. Naturality and the scalar endomorphism ring of the irreducible functor $\Lambda^r$ then give exactly

\[
\alpha(q_r,q_{<r})=M(q_0)q_r+\beta(q_{<r}),
\qquad M(q_0)\in\operatorname{Mat}_{s\times a}(\mathbb C).
\]

For each $q_0$, there is a nonzero row vector $c$ with $cM(q_0)=0$. No regular choice of this vector as a function of $q_0$ is needed. The single polynomial transformation

\[
\Psi:\mathbb C^s\oplus Q_{<r}\longrightarrow\Lambda^r,
\qquad(c,q)\longmapsto\sum_i c_i\beta_i(q)
\]

includes every such choice. Its added coefficient space is a degree-zero functor, so the source still has degree less than $r$. The cited lemma bounds all its image strengths uniformly in the ambient vector space and in both sets of parameters. Consequently every tuple in this exceptional image has some nonzero coefficient combination of bounded strength. Taking a finite maximum gives the required collective-strength bound on all exceptional tuples.

The strength identification is exact. A nonzero map from a tensor product of two irreducible Schur functors to $\Lambda^r$ requires the one-column partition $(1^r)$ in that product. The Littlewood–Richardson condition makes both input diagrams columns, of positive lengths $b$ and $r-b$. The corresponding map is wedge multiplication, unique up to scalar; such scalars can be absorbed into a factor. Conversely every decomposition into the stated wedge products is an allowed functor-strength decomposition. Thus the bound just obtained is a bound for the exterior strength actually defined in the sources.

Applying the primary corollary to the entire direct-sum functor gives surjectivity of

\[
\operatorname{Hom}(V,W)\longrightarrow(\Lambda^rW)^s,
\qquad\phi\longmapsto((\Lambda^r\phi)A_i)_i.
\]

There is one common $\phi$ for the whole ordered target tuple. Separate specializations of individual forms are not being combined. The dependence of the threshold on $r,s,n$ alone is correct, and the target-zero cases $n<r$ cause no difficulty.

The convention on coefficient combinations is necessary and correctly retained. The vector $c$ must be nonzero, but its resulting form may be zero. In particular a dependent tuple has collective strength zero and cannot satisfy a sufficiently large positive-strength hypothesis. The same convention also handles a zero combination produced by the exceptional-map argument.

## Block injection

Put $t=K+1$. In one $r$-dimensional block, multiplication by its volume sends $1$ to the volume, kills the volume, and kills every partial-occupancy exterior degree. The decomposition in bridge equation (6) is therefore preserved. On its two-dimensional summand this is the usual raising operator with weights $-1,+1$.

Fix the partial blocks and their exterior degrees. If their number is $k$ and their total degree is $a$, then $a\ge k$. If $h$ of the remaining $t-k$ blocks are full, the total exterior degree is $p=a+rh$, and the tensor-product weight is $2h-(t-k)$. Raising is injective at negative weight: the kernel in an irreducible finite-dimensional $\mathfrak{sl}_2$ module occurs only at its highest, nonnegative weight.

The required strict inequality follows from

\[
k+2h\le a+rh=p\le K<t,
\]

using $r\ge2$. Because $r$ is even, moving a block volume past any previous exterior factor gives sign $+1$, so this sum of raising operators is the literal multiplication by $B$. Each sector and hence the whole map is injective through degree $K$.

The claimed first annihilator degree is also exact. A wedge of one nonzero vector from each of the $t$ disjoint blocks is nonzero, has degree $t$, and is killed by every block volume. Thus the annihilator begins in degree $K+1$, including the edge case $K=0$.

## Actual Koszul complex and spectator

For even $r$, the exterior multiplications commute. Directly from the displayed formulas,

\[
d_1d_2((e_i\wedge e_j)\otimes\gamma)
=(A_i\wedge A_j-A_j\wedge A_i)\wedge\gamma=0.
\]

Thus equation (2) is an actual complex. The $d_2$ convention differs from one common tensor-complex convention by a harmless homological sign; the boundary subspace is the stated one.

For the $s$ disjoint copies of the block construction, the complex is the tensor product over $\mathbb C$ of the two-term complexes $E_i(-r)\to E_i$. Give each Koszul generator internal degree $r$. Then a middle coefficient degree $p$ has internal degree $p+r$, and an incoming coefficient degree $p-r$ has the same internal degree after its two generators are counted.

Each factor has $H_1=\operatorname{Ann}(B_i)(-r)$, beginning at internal degree $K+1+r$, and $H_0=E_i/(B_i)$ in nonnegative degrees. Künneth over a field gives total $H_1$ as a sum with exactly one $H_1$ factor and all other factors in $H_0$. Its internal degree is therefore at least $K+1+r$, equivalently its middle coefficient degree is at least $K+1$. This proves precisely the claimed middle exactness through $K$, retaining every incoming Koszul boundary.

Adding arbitrary exterior spectators tensors the complex with their exterior algebra and zero differential. Every spectator degree is nonnegative, so it cannot introduce $H_1$ below the proved cutoff. Equivalently, the coefficient-$p$ homology after enlargement is a direct sum of old homology in coefficient degrees $p-j$, tensored with spectator degree $j$. All relevant old degrees vanish when $p\le K$.

## Whole-complex transfer

The target witness has full joint support. If a covector contracts every $B_i$ to zero, the contractions in distinct $\Lambda^{r-1}U_{ij}$ cannot cancel. Nondegeneracy of volume contraction forces that covector to vanish on every block. Hence it vanishes on all of $W$.

If a common map $\phi:V\to W$ sends $A_i$ to $B_i$, each $B_i$ belongs to $\Lambda^r(\operatorname{im}\phi)$. A covector annihilating that image would contract every $B_i$ to zero, so full support forces $\phi$ to be onto. A linear splitting therefore identifies $V$ with $W\oplus Z$ so that $\phi$ is projection.

Scaling $Z$ by $\tau$ makes every coefficient of the tuple and both differentials polynomial in $\tau$. At zero the tuple is exactly $B$ together with the spectator space $Z$. At every nonzero parameter it is carried from the original tuple by an invertible change of variables; these changes induce isomorphisms of the complete Koszul complexes.

In each fixed strand the vector spaces have constant dimension, and

\[
\dim H_1=\dim K_1-\operatorname{rank}d_1-\operatorname{rank}d_2.
\]

The inclusion of the image of $d_2$ in the kernel of $d_1$ holds in every fiber. At the exact special fiber, choose nonzero minors witnessing both ranks. They remain nonzero on a common open neighborhood of zero; the complex condition then forces equality of the rank sum with $\dim K_1$ there. This explicitly verifies the semicontinuity argument and produces a nonzero parameter with exactness. All nonzero parameters are equivalent, so the original tuple is exact. There are only finitely many strands through $K$, so they may also be treated on one common open neighborhood.

This reasoning controls the entire complex, including coefficients in $\ker\phi$. It does not assume a chosen non-Koszul relation survives projection. Extending $\phi$ by zero on any further spectators, or applying the preceding tensor argument after transfer, proves the full enlargement assertion.

## Threshold and actual coefficient scope

The witness dimension is $n=sr(K+1)$. Substituting it into the proved tuple-universality statement gives the finite threshold $S(r,s,K)=C(r,s,sr(K+1))$, independent of $\dim V$. The sources correctly extract no effective value.

At $s=3$ and $K=r$, the incoming coefficient degree is zero. Its image is exactly the span of $e_i\otimes A_j-e_j\otimes A_i$ for $i<j$, so bridge equation (4) is the claimed full coefficient-syzygy equality, rather than just the vanishing of relations with scalar coefficients.

For the three actual Laughlin coefficients, multiplying $\Delta_r^m$ by the degree-$j$ coefficient of $\prod_a(1-zu_a)^m$ adds at most $j\le2$ to each variable's cutoff. Thus the common containing space in the source is correct. The coefficients at $j=0,1,2$ are nonzero and homogeneous of distinct total degrees $mr(r-1)/2+j$, which proves their linear independence. They form an even-degree ordered tuple to which the abstract theorem applies if the stated collective-strength bound is established.

For this application the block target has dimension $3r(r+1)$. Since every specialization to it must be surjective, the necessary dimension inequality $m(r-1)+3\ge3r(r+1)$ is correct. It is only necessary and does not prove the existence of that specialization or the required strength bound.

The package establishes a sufficient structural bridge. It supplies neither an actual Laughlin collective-strength estimate nor a common specialization of that tuple. Individual wedge injection, contraction rank, scalar linear independence, or independence of quadratic products is not used as a replacement. No higher-order Laughlin exactness, new generic RC range, or full RC conclusion is asserted or follows without the missing hypothesis.
