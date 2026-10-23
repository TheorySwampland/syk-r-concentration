# A row criterion for the first wall

Date: 2026-10-23. Author: Lacia.

Status: a uniform reduction using the actual compatibility products and polynomial boundary alignment, awaiting independent review. The remaining row condition is not proved here, and no RC vanishing is asserted.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note combines existing coefficient opens; it does not replace an actual multiplier by an independent matrix.

The subsequent [four-column theorem](paired-cube-column-reduction.md) independently proves $M=0$ for every odd $q\ge5$ on an intersecting nonempty parameter open. Thus the sufficient row condition below is now the only remaining condition in this first-wall criterion. The triangle construction is retained as a structural implication under the preceding hypotheses.

## Common parameter open

Let $q=2s+3\ge5$, let $\dim W=3q-1$, and fix a symplectic form $\omega$. Choose a quadratic four-space

$$
L=\langle Q_1,Q_2,Q_3,Q_4\rangle,
\qquad Q_1=\omega,
\qquad H=\omega^{s-1},\qquad D_i=HQ_i.
$$

Choose $(\beta,L)$ in the intersection of the following nonempty coefficient and quartet opens: the lower gap, [the high-rank compatibility criterion](high-rank-compatibility-criterion.md), [zero-compatibility exclusion](paired-cube-zero-compatibility-witness.md), [the actual product identities](actual-compatibility-product-identity.md), and [polynomial row boundary alignment](polynomial-row-boundary-alignment.md#fixed-symplectic-factor). The parameter space is irreducible, so this intersection is nonempty. Write

$$
\begin{aligned}
M&=\ker\left[H_\beta^{q+1}\xrightarrow{(D_i)}
(H_\beta^{2q-2})^4\right],\\
R_D&=\ker\left[(H_\beta^q)^4\xrightarrow{\sum_iD_i}
H_\beta^{2q-3}\right].
\end{aligned}
$$

A row tuple is called pairwise zero-product when it has actual cycle representatives $h_i$ satisfying $h_ih_j=0$ literally for every $i,j$. This is independent of changing $h_i$ by a degree-$q$ boundary: those boundaries are scalar multiples of $\beta$, and $\beta h_i=\beta^2=0$. It is stronger than vanishing of the cohomology products, which occur in an already vanishing cohomology degree.

The cohomological rank of a row tuple is the dimension of the span of its four classes in $H_\beta^q$.

## A column class gives a rank-three row

Take $[a]\in M$. Its unique division primitives satisfy

$$
\beta b_i=Q_iHa,
\qquad b_i\in\Lambda^{q-2}W,
\qquad k_{ij}=Q_i b_j-Q_j b_i.
$$

They give literal cycles $\beta k_{ij}=0$ and the literal triangle equation

$$
Q_1k_{23}-Q_2k_{13}+Q_3k_{12}=0.
$$

Multiplication by $H$ therefore gives an actual row relation for the same four multipliers:

$$
D_1k_{23}-D_2k_{13}+D_3k_{12}+D_4\,0=0.
$$

Consequently there is a linear map

$$
\boxed{\qquad
\tau:M\longrightarrow R_D,
\qquad [a]\longmapsto([k_{23}],-[k_{13}],[k_{12}],0).
\qquad}
\tag{1}
$$

This map is well-defined on source cohomology. Replacing $a$ by $a+\beta v$ replaces $b_i$ by $b_i+Q_iHv$, so the $k_{ij}$ do not change.

**Proposition.** The map (1) is injective. Every nonzero element of its image is pairwise zero-product and has cohomological rank exactly three.

The actual product theorem gives $k_{ij}k_{lm}=0$ for all indices. For independence, let $F=\mathbb C^4$ index the quadrics and let $A=\langle e_1,e_2,e_3\rangle\subset F$. Every nonzero element of $\Lambda^2A$ is decomposable. The high-rank criterion says that for nonzero compatibility, the kernel of

$$
K_a:\Lambda^2F\longrightarrow H_\beta^q,
\qquad e_i\wedge e_j\longmapsto[k_{ij}]
$$

contains no nonzero decomposable bivector. Thus its restriction to $\Lambda^2A$ is injective. The three entries in (1) are independent whenever $[a]\ne0$, because zero compatibility has already been excluded. This proves both assertions.

The same proof works for every three-dimensional subspace of the four-dimensional multiplier-index space. Thus a surviving column space produces a linear family of rank-three row obstructions, with the triangle relation retained. The construction does not identify every rank-three row with a column source.

## Rank one is absent

The boundary-alignment theorem makes every nonzero $D=HQ$, $Q\in L$, injective on $H_\beta^q$. Suppose a nonzero row tuple has cohomological rank one. Write its classes as $[h_i]=t_i[h]$, with $[h]\ne0$ and some $t_i\ne0$. Its row relation becomes

$$
\left(H\sum_i t_iQ_i\right)[h]=0.
$$

The evaluated multiplier is nonzero and has the boundary-alignment property. Therefore $[h]=0$, a contradiction. This excludes every rank-one row tuple, without a pairwise zero-product hypothesis.

## Sufficient first-wall condition

**Corollary.** Suppose one actual tuple $(\beta,L)$ on the common open above has no nonzero pairwise zero-product row tuple of cohomological rank two, three, or four. Then generic degree-$(q+1)$ cohomology vanishes for $q$-forms on a $(3q+3)$-dimensional space.

Indeed, rank one is already absent, so the stated hypothesis excludes every nonzero pairwise zero-product row tuple. By (1), it forces $M=0$, giving the column injection with these same multipliers.

Now use the actual four-variable extension from [the cubic extension note](four-variable-cubic-extension.md):

$$
V=W\oplus U,\qquad \dim U=4,
\qquad C_0=\beta+\sum_i\nu_iD_i,
$$

where the $\nu_i$ are signed complementary three-volumes in $U$. Its exact transfer has degree-$(q+1)$ cohomology $M\oplus R_D$. If a generic full coefficient on $V$ had nonzero degree-$(q+1)$ cohomology, a Grassmannian limit of its cycle spaces at $C_0$ would give a pairwise zero-product cycle space properly containing the boundary space $C_0V$.

Since $M=0$, a nonboundary class in that limiting space has a nonzero leading part $\sum_i u_i h_i$, with $\beta h_i=0$ and $([h_i])\in R_D$. The coefficient of $u_i u_j$ in its square is a nonzero scalar multiple of $h_i h_j$, so all these literal products vanish. This is exactly a nonzero row tuple excluded by the hypothesis. The contradiction proves the corollary.

The limiting cycle-space argument retains the actual boundary and the same $D_i$; its justification is the square-zero specialization criterion in the linked extension note. The resulting statement concerns the first wall $N=3q+3$. It does not imply the all-$N$ RC proposition by itself.

## Remaining condition

Within this common-factor multiplier construction, the remaining sufficient target consists of cohomological ranks two, three, and four. The subsequent full-column theorem already supplies $M=0$. Before that theorem, the rank-three triangle rows encoded every potential column class, including the rank-five and rank-six compatibility alternatives.

The criterion does not prove absence of these row tuples, classify their supports, or assert that the full row kernel is zero. It places the column and row obstructions in one actual row problem while preserving their principal boundary equations.
