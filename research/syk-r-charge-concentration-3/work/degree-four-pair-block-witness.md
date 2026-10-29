# A nonmonomial pair-block witness and the three-dimensional gap

Date: 2026-10-28. Status: the uniform nonmonomial degree-four generation witness on a space of dimension $2q$ is proved below. The requested space has dimension $2q+3$; generation there remains unresolved. This note freezes the completed construction and its precise limitation at the quota stop, without a finite physical-instance calculation.

The unit [entry](../ENTRY.md) was reread in full. No numerical exterior rank certificate, RESULT edit, or commit is used.

## The smaller body

Let

$$
V=\bigoplus_{i=1}^q H_i,\qquad\dim H_i=2,
\qquad q\ge4.
$$

Choose one two-form

$$
\beta_{ij}\in H_i\wedge H_j\simeq H_i\otimes H_j
\quad(1\le i<j\le q)
$$

independently for every pair, and let $D_0$ be their span. Their distinct block multidegrees make these forms independent whenever they are nonzero, so

$$
\dim D_0=\binom q2.
$$

**Theorem.** For a nonempty open of these actual pair-block coefficients,

$$
\boxed{D_0\wedge\Lambda^2V=\Lambda^4V.}
\tag{1}
$$

The result also holds for generic unrestricted $\binom q2$ two-forms on $V$, by rank openness.

## Dual block reduction

It suffices to show that a four-form $\phi\in\Lambda^4V^*$ annihilated by contraction with every $\beta_{ij}$ is zero. Because $\beta_{ij}$ has block degree one in blocks $i,j$, its contraction equations separate the block multidegrees of $\phi$.

Since each block has dimension two, only the following degree-four patterns occur:

* $(2,2)$ on two blocks;
* $(2,1,1)$ on three blocks;
* $(1,1,1,1)$ on four blocks.

Choose every pair matrix $\beta_{ij}$ invertible as a $2\times2$ tensor. In pattern $(2,2)$, its contraction of the one-dimensional product of the two block volumes is nonzero, so that component vanishes. In pattern $(2,1,1)$, contract between the degree-two block and either degree-one block. The block-volume identification turns the invertible pair tensor into an invertible map on the degree-one factor. Tensoring with the third factor remains injective, so this component also vanishes.

It remains to treat four distinct blocks.

## A symbolic four-block test

Identify four two-dimensional blocks with one fixed two-dimensional space $H$. Their dual four-form component is a tensor in $(H^*)^{\otimes4}$. A pair contraction is one linear functional on two of its factors, tensored with the identity on the remaining two factors.

For the three pairs $12,23,34$, choose the alternating pairing on $H^*\otimes H^*$. Vanishing of these contractions makes the tensor invariant under the three corresponding transpositions. Those transpositions generate the symmetric group, so the tensor lies in

$$
\operatorname{Sym}^4H^*.
$$

Choose coordinates $x,y$ on $H^*$. On two further available pairs, choose the pair functionals selecting respectively $x\otimes x$ and $y\otimes y$. On a symmetric fourth tensor, the first contraction removes every coefficient with at least two $x$ factors, and the second removes every coefficient with at least two $y$ factors. Every monomial of total degree four satisfies one of these conditions. Hence the tensor is zero.

This proves injectivity of the six-pair contraction map at one symbolic choice; the unused sixth pairing is arbitrary. Some chosen pair matrices in this witness have rank one, which is harmless: injectivity defines a nonempty open in the space of all six pair tensors, and invertibility of each pair is another dense open. Their intersection is nonempty.

For each four-element set of block labels, the projection from the full pair-coefficient space to its six pair tensors is surjective. Pull back the corresponding nonempty injectivity open and intersect over the finitely many four-element sets, together with all pair-invertibility opens. The total coefficient space is irreducible, so the intersection is nonempty.

Every block multidegree of $\phi$ is therefore zero on this common open. This proves (1). The argument is uniform in the number of blocks; it does not enumerate physical parameter instances or compute a numerical rank.

## Why three spectators cannot be added without a new argument

The requested body is

$$
W=V\oplus S,\qquad\dim S=3,
\qquad\dim W=2q+3.
$$

Keeping the forms above inside $\Lambda^2V$ does not give the requested witness. Indeed,

$$
\Lambda W/(D_0)
\simeq\bigl(\Lambda V/(D_0)\bigr)\otimes\Lambda S.
$$

Its degree-four part contains the nonzero summand

$$
V\otimes\Lambda^3S,
\tag{2}
$$

because the ideal has no degree-one relation on $V$. Other surviving mixed summands may also occur. Thus adding unused directions to a generation witness is invalid here.

A deformation involving those directions could change (2), but no uniform construction proving that it kills every degree-four class has been completed. The result (1) is therefore a smaller-body witness, not a proof for the actual $2q+3$-dimensional family.

## The exact algebraic consequence if the requested generation is proved

For the actual entry span $D\subseteq\Lambda^2W$, the desired statement is

$$
D\wedge\Lambda^2W=\Lambda^4W.
\tag{3}
$$

If (3) holds, the exterior ideal $(D)$ contains every degree at least four, by further exterior multiplication. For any exterior module $M$ and any element $u$ annihilated by every entry in $D$, it follows exactly that

$$
\Lambda^4W\cdot u=0.
\tag{4}
$$

In the free exterior module itself, this kills a homogeneous $u$ of degree at most $\dim W-4$: any nonzero monomial coefficient can be multiplied by a complementary four-fold monomial to detect it. Equivalently, failure of (3) is dual to a nonzero common entry-annihilated element in degree $\dim W-4$.

For a cohomology or cokernel module, (4) requires a separate annihilator or socle theorem before it gives $u=0$. Most importantly, matrix multiplication by $\Omega$ only supplies sums of entry actions, not entrywise annihilation of each coefficient. Generation (3) alone therefore does not prove injectivity of $\Omega$ or a compound map.

The canonical maximal-Pfaffian vector of an odd skew matrix illustrates that distinction: the identity $\Omega\operatorname{Pfvec}(\Omega)=0$ persists over the even exterior subalgebra. It cannot be removed merely by an assertion about the ideal generated by the entries. The actual mixed obstruction would need an explicit map into an entrywise-annihilated module and an appropriate bound on that module's fourth annihilator.

## Frozen scope

The companion [contraction-incidence note](degree-four-contraction-incidence.md) excludes all linearly divisible dual four-forms for the requested dimensions and leaves the indivisible rank strata explicit. The [construction and literature ledger](degree-four-generation-construction.md) records the verified external theorem range and a separate construction barrier.

Together these notes do not determine whether (3) holds generically for every odd $q\ge5$ at $\dim W=2q+3$. That is the exact remaining degree-four generation question. No compound rank or RC consequence is asserted.

This note is frozen at the quota stop. No further proof extension or search is included.
