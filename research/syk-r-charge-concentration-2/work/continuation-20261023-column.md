# Four-column and binary-pencil continuation

Date: 2026-10-23. Author: Lacia research team.

The full RC proposition remains neither proved nor refuted. This batch proves ambient four-column boundary alignment for every odd $q\ge5$, eliminating the entire common-column obstruction in the current construction. It also proves injection for every binary form in a fixed pencil, including its actual principal-cohomology version, and excludes rank-one row tuples for the common-factor quartet. A separate degree-two extension now has its primary row map injective, leaving an actual secondary column condition. The independent four-term row condition of the original extension remains open. The work follows the [unit entry](../ENTRY.md): general arguments only, with no finite-instance enumeration or numerical rank certificates. These analytical results await independent review and do not change established RC coverage.

## Four-column alignment

Put $q=2s+3\ge5$, $\dim W=3q-1$, and $E=\Lambda W$. For a generic symplectic form $L$, a generic quartet $Q_0=L,Q_1,Q_2,Q_3$, and a generic actual coefficient $\beta\in E^q$, the [four-column theorem](paired-cube-column-reduction.md) proves

$$
\boxed{
E^{q+1}/\beta W\longrightarrow
\left(E^{2q-2}/\beta E^{q-2}\right)^4,
\qquad [a]\longmapsto([L^{s-1}Q_i a])_{i=0}^3
\quad\text{is injective}.
}
$$

No cycle condition on $a$ is needed. In particular, the corresponding four cohomology columns have zero common kernel. Their former rank-five and rank-six compatibility alternatives are both absent on the resulting nonempty parameter open.

The same theorem holds for four generic actual symplectic powers. At the witness below, $\eta_i^2=0$ and $(L+\eta_i)^s=L^s+sL^{s-1}\eta_i$, while every $L+\eta_i$ is symplectic. These four powers have the same column span. Joint rank openness then gives the assertion for a generic four-tuple of symplectic forms.

The proof uses three symplectic planes:

$$
W=H\oplus U_1\oplus U_2\oplus U_3,
\quad \dim H=6s+2,
\quad L=x+\eta_1+\eta_2+\eta_3,
\quad Q_i=\eta_i.
$$

Let $I=\bigcap_i\operatorname{Ann}(\eta_i)$ and let $\pi_T$ project onto $T=\ker L\subset E^{2q-4}$ along $L^{s-1}E^{q+1}$. The [residual theorem](paired-cube-column-residual.md), completed by the [endpoint argument](paired-cube-column-endpoint.md), proves that

$$
\beta b=xr,\qquad \pi_T(\beta h+r)=0,
\qquad (b,r,h)\in I^{q-2}\oplus I^{2q-4}\oplus E^{q-4}
$$

has exactly the forced solutions

$$
(b,r,h)=(xz,\beta z,-z+L^{s-1}v),
\qquad z\in I^{q-4},\quad v\in W.
$$

The same paired-cube coefficient slice as in the preceding batch suffices:

$$
\beta=x\gamma_0+\sum_i\eta_i\gamma_i+\sum_\sigma t_\sigma\delta_\sigma,
\quad \gamma_i\in P_H^{2s+1},\quad\delta_\sigma\in P_H^{2s}.
$$

Here each of the eight $t_\sigma$ selects one vector from each plane. For $s\ge4$, the new [upper mixed-row injection](paired-cube-upper-mixed-injection.md) controls two odd-source and eight even-source slots after their forced primitive summands are removed. The paired sectors and middle equations reduce the residual to these slots; the upper channel forces $b$ to be divisible by $x$. Subtracting its forced solution reduces to the already proved zero-compatibility witness.

At $s=2,3$, the top $H$-primitive part of $\beta b=xr$ directly kills the three-single primitive component. Its eight-row scalar-Gram slopes are $459/1001$ and $511/663$, both below one. The paired equations handle the other sectors; at $s=3$ the old mixed row also forces the last paired-volume coefficient to vanish. At $s=1$, independence of eight primitive two-forms kills $b$ directly. These are symbolic endpoint arguments, not finite exterior-matrix computations.

The bridge to four independent division primitives is essential. On additional full coefficient opens, multiplication by the quotient of $\beta$ is injective on degree $q-2$ after removing one plane and on degree $q-4$ after removing two planes. Starting with

$$
L^s a=\beta b_0,\qquad \eta_iL^{s-1}a=\beta b_i,
$$

the lower gap gives $b_i=\eta_i h_i$. Pairwise quotient injection glues the $h_i$ to one $h$, after which

$$
r=L^{s-1}a-\beta h\in I,
\qquad b=b_0-Lh\in I
$$

satisfy the residual system. Its forced form gives $L^{s-1}a=L^{s-1}\beta v$, and ambient Lefschetz injection yields $a=\beta v$.

Each residual kernel contains a forced subspace of constant dimension. The witness therefore makes its minimal-kernel condition a nonempty open in the full coefficient space. The quotient-injection opens can be intersected there; they are not assumed to meet the special coefficient slice. A final joint rank-open argument releases the pair quadrics and yields the stated generic quartet.

The [scalar-block calculation](paired-cube-scalar-block.md) records a useful feature of this slice. Its four universal degree-$(q+1)$ cycles have base-column pairing determinant $-s^4(s^2-1)$ for $s\ge2$, so they are nonboundary classes but cause no column obstruction.

## Polynomial row alignment

Let $F\subset\mathbb C[X_1,\ldots,X_r]_s$ be any fixed linear space of dimension $d\le6$. The [polynomial boundary theorem](polynomial-row-boundary-alignment.md) proves that generic actual $(\beta,Q_1,\ldots,Q_r)$ satisfy, simultaneously for every $0\ne f\in F$,

$$
f(Q)h=\beta b
\quad\Longrightarrow\quad
(h,b)=t(\beta,f(Q)),
\qquad h\in E^q,\quad b\in E^{q-3}.
$$

This is a literal ambient boundary statement; $h$ need not be assumed a cycle. For fixed $f$, a proportional-quadric linear slice reduces to a pure power. Corank at least four costs six parameters, while the pure-power coefficient failure costs more than six. The conical rank-locus dimension inequality gives joint bad codimension at least six. Projectivizing $F$ leaves bad codimension at least $7-d$.

In particular, take $F=X_1^{s-1}\langle X_1,X_2,X_3,X_4\rangle$. After fixing the first symplectic form by transitivity, every nonzero member of the exact quartet $D_i=L^{s-1}Q_i$ injects on $H_\beta^q$. Thus every nonzero row tuple has cohomological rank at least two. This open intersects the full-column open above.

The [row criterion](row-only-first-wall-criterion.md) records a weaker sufficient target than full row injection: absence of pairwise zero-product row tuples of ranks two, three, and four. A nonzero common-column source had supplied a rank-three triangle row by the compatibility products. The new column theorem independently eliminates that source. The Grassmannian specialization argument now leaves only the stated row condition for this first-wall construction. It still concerns $N=3q+3$, not all $N$.

The [cubic-cycle avoidance theorem](power-cubic-cycle-avoidance.md) also excludes ordinary ambient Koszul row tuples consisting of actual cycles for odd $q\ge9$. More generally, generic $\beta$ avoids every nonzero cycle of the form $\sum_{i=1}^8\Omega_i^s z_i$, with arbitrary quadrics $\Omega_i$ and cubic forms $z_i$. The required uniform inequality is $\binom{2q-1}{q}>8\binom{3q}{3}$. Non-Koszul ambient relations remain, so this does not give full row injection.

The [paired-cube row obstruction](paired-cube-row-obstruction.md) rules out reusing the exact column witness as a row witness. Its pure three-single sector contains actual nonboundary degree-$q$ cycles of dimension at least

$$
\frac{3(8s+7)}{(4s+3)(2s+2)}\binom{6s+2}{2s+1}>0.
$$

All three pair quadrics kill these cycles literally. Placing one in a single row coordinate gives a rank-one pairwise zero-product tuple. Thus the generic rank-one row open cannot be intersected with this exact special slice. The full column open is established in the full parameter space, where it can still meet a row open proved by a different witness.

## Quadratic extension

There is a complementary construction with six actual odd forms $B_{ij}\in\Lambda^{q-2}W$:

$$
C=\beta+\Delta,
\qquad \Delta=\sum_{i<j}u_i u_jB_{ij},
\qquad \dim U=4.
$$

The [exact quadratic transfer](four-variable-quadratic-extension.md) has primary maps

$$
\Phi_B:H_\beta^{q+1}\longrightarrow\Lambda^2U\otimes H_\beta^{2q-1},
\qquad
\Psi_B:U\otimes H_\beta^q\longrightarrow\Lambda^3U\otimes H_\beta^{2q-2}.
$$

For a primary-null column $a$, retain the unique primitives $\beta b_{ij}=B_{ij}a$. Its secondary class is

$$
\Sigma_B[a]=[
B_{12}b_{34}+B_{34}b_{12}
-B_{13}b_{24}-B_{24}b_{13}
+B_{14}b_{23}+B_{23}b_{14}].
$$

The class is well-defined in $H_\beta^{2q-3}$, and the exact wall decomposition is

$$
H_C^{q+1}\cong\ker\Psi_B\oplus
\ker(\Sigma_B:\ker\Phi_B\longrightarrow H_\beta^{2q-3}).
$$

The [odd-multiplier theorem](odd-multiplier-row-injection.md) proves $\Psi_B$ injective on a nonempty full joint parameter open for every odd $q\ge5$. It constructs $W=R\oplus\mathbb Cx$, a balanced odd coefficient $\gamma$ on $R$, and $\beta=\gamma+x\alpha$ with arbitrary $\alpha$. A maximal-rank symplectic power $D$ on $R$ has literal boundary alignment for generic $\gamma$. Together with the adjacent degree-$(q-1)$ injection, this makes $B=xD:H_\beta^q\to H_\beta^{2q-2}$ injective. The specialization $\Delta=\Omega_U B$, with $\Omega_U$ symplectic, makes $\Psi_B$ four copies of this map. Rank openness releases all six coefficients.

The boundary proof retains two actual primitive coefficient blocks. Its normalized scalar-Gram slope is less than $7/12$, with every source summand coupled. The balanced quotient gap is the accepted generalized Laughlin adjacent injection, rather than a conclusion inferred from a closed RC window.

This row witness cannot itself solve the column condition. More generally, if all six multipliers lie in the exterior ideal of one line or plane, the exact transfer has nonzero wall cohomology for every lower-gap $\beta$. Multiplication by a volume of that plane supplies quotient cycles, and the lower gap controls their intersection with actual boundaries. A common three-plane ideal also fails on the infinite symbolic family $q=2^t+1$, $t\ge2$, by parity of an alternating middle map. These obstructions do not exclude unrestricted six-tuples.

The two constructions therefore have complementary remaining conditions: the cubic extension has its columns settled and its collective row open; the quadratic extension has its primary row settled and its combined primary-secondary column open. Their special witnesses cannot be identified or combined without controlling the resulting transfer equations.

The [fixed-core obstruction](odd-column-shear-obstruction.md) rules out one proposed hybrid uniformly: if the added cubic multipliers all restrict to the line of the original multiplier on one hyperplane, a linear change of variables puts all transverse coefficients in one two-plane ideal. Nonboundary wall classes then survive for every odd $q\ge5$. An additional alternating-form argument shows that such multipliers also fail the odd-base column condition itself on an infinite symbolic degree family. Independent changes of the symplectic core remain available.

## Odd-base pair criterion

The [five-variable extension](five-variable-cubic-extension.md) gives a further exact reduction. Take a balanced coefficient $\gamma$ on $R$ of dimension $3q-2$, put $A=H_\gamma^q$ and $B=H_\gamma^{q+1}$, and adjoin a five-space $T$. With ten even coefficients $F_I$ in the cubic $T$-layer, transfer has no higher terms and gives

$$
H_C^{q+1}\cong
\ker[B\longrightarrow\Lambda^3T\otimes A^*]
\oplus
\ker[T\otimes A\longrightarrow\Lambda^4T\otimes B^*].
$$

For the row witness, choose

$$
\Delta=(D-E)t_1t_2t_3+D t_1t_4t_5+E t_2t_4t_5.
$$

If $D,E,D-E$ are individually injective on $A$, its row kernel is exactly $t_1[h_1]+t_2[h_2]$ with $D[h_2]=E[h_1]$. Under the all-binary memberwise injection, every nonzero such pair has rank two. Hence the weaker square-zero specialization needs only to exclude pairs satisfying the additional literal product $h_1h_2=0$.

Absence of product-restricted rows is a projective-incidence open. A witness for this pair condition and an independent witness for at most ten odd-base columns therefore suffice together. Their special coefficients need not agree. Both witnesses remain open targets; the known even-base four-column theorem does not automatically descend to this odd base.

The [collective binary residual](binary-pencil-collective-row-residual.md) explains the relevant capacity and boundary constraints. On the balanced odd base, $\dim B<3\dim A$, so every three-term row has actual relations despite memberwise injection. A two-term row is dimensionally impossible for odd $5\le q\le9$ and becomes possible for every odd $q\ge11$. This dimension obstruction does not itself force the product-restricted pairs. For an even line extension, the note retains the canonical lifted cycles, the actual linear residual in $H_\gamma^{2q-4}$, and all product constraints as common kernels of actual commutators. It also excludes the adjacent polynomial-syzygy module in the eligible even symplectic case. The remaining principal-boundary intersection is unproved; parity and a primitive ambiguity prevent copying the even cancellation arguments to the odd base.

## Every binary multiplier

The [ambient binary theorem](binary-pencil-all-form-injection.md) proves the full statement left open by the nodal calculations. Let $V$ have dimension $2n$ and let $\langle\omega_0,\omega_1\rangle$ be any pencil whose nonzero members have corank at most two. For every nonzero binary form $f$ of degree $s$,

$$
\boxed{
f(\omega_0,\omega_1):\Lambda^pV\hookrightarrow\Lambda^{p+2s}V
\qquad\text{if }p+s\le n-1.
}
$$

For a regular pencil, a cyclic quotient line gives one odd Kronecker block. Its actual $\operatorname{GL}_2$ action implements changes of the pencil parameters. Every binary form degenerates within its projective orbit closure to a pure power, whose injection is Lefschetz injection. The line-ideal filtration lifts the assertion back to the even space. An everywhere-singular pencil is a sum of two odd Kronecker blocks and carries the same parameter action directly. Repeated Pfaffian roots are allowed.

Consequently, in the Boolean algebra with distinct nodes, every nonzero binary form $f(L,M)$ injects degree $j$ whenever $2j+s\le\ell-1$. This holds for every distinct-node configuration. The previous moving-root and one-node derivative gaps are closed.

The [principal binary theorem](binary-pencil-principal-injection.md) retains the actual coefficient and boundary. For each fixed eligible pencil on dimension $3q-1$, one nonempty full coefficient open works simultaneously for every degree-$s$ binary form:

$$
\boxed{
D_f:H_\beta^q\hookrightarrow H_\beta^{2q-3}
\qquad(0\ne f\in\mathbb C[X,Y]_s).
}
$$

On the odd Kronecker quotient, the pure-power bad coefficient codimension is greater than $c_s=(13/24)\operatorname{Cat}_{s+4}+1$. Proper projective incidence and the actual parameter action transfer this bound to every $f$. Since $c_s>s$, one coefficient open works for the entire projective binary space. Intersecting it with the balanced degree-$(q-1)$ injection open then lifts the result to every $\beta=\gamma+z\delta$, with arbitrary transverse coefficient $\delta$.

In fact, every lift $D=\bar D_f+zC$ works on that same open, and $H_\beta^q\cong H_\gamma^q$. For an everywhere-singular pencil, the proof gives the stronger ambient boundary alignment without a cycle assumption. Duality gives simultaneous surjection $D_f:H_\beta^{q+2}\twoheadrightarrow H_\beta^{2q-1}$. Four distinct nonsingular powers are independent when $s\ge3$, yielding another rank-one row exclusion. None of these memberwise assertions excludes relations with independent source classes.

## Retained compatibility structure

Several results obtained before full-column closure remain useful as structural deductions. The [rank-five parallelism theorem](rank-five-relation-parallelism.md) makes the relation fixed along the entire affine plane $\beta+\mathcal K_a$. Its proof uses the finite relation incidence as an étale cover; it does not assume a source lift exists. Residual injection supplies uniqueness of a fixed-curvature lift if solvable, but not its existence or cycle condition. The full-column theorem subsequently removes the generic nonzero sources to which this conditional analysis applied.

The [moving-line pair theorem](moving-line-quotient-pair.md) supplies one generic quadratic four-space such that every physical line admits an exact projected pair, even within any prescribed quadratic three-space. A Picard-one witness makes the bad projected set finite; proper incidence promotes finiteness to a Zariski-open condition. This proves the previously conditional pair hypothesis in the [source-lift note](compatibility-source-lift-obstruction.md). That note also excludes a common-column source with a linear factor using the odd pure-power boundary lemma.

The [rank-six exterior construction](rank-six-exterior-common-line-obstruction.md) shows why the earlier product identities alone could not have closed the high-rank branch: genuine $\delta_Q$ expressions can give six independent pairwise zero-product forms with no common line. The construction does not satisfy the actual coefficient-division equations. It also proves that every quadric annihilates every triple primitive product and that these products are invariant under source boundary changes. The new full-column proof uses the retained division equations and residual lift, avoiding this insufficiency.

## Radical extension

For the remaining common-line row branch, the [Cartan obstruction theorem](line-radical-cartan-obstruction.md) proves that a secondary-null vector $z$ carries a nonzero quadratic Cartan class, even in ordinary quotient cohomology. Killing this class by a primitive gauge would make the actual transverse product $cz$ a boundary, contrary to the lower gap. Its zero-product space has dimension at least $\dim Z+2q+2$. The same endpoint and all lower kernels persist throughout the exact affine family $\gamma+xz$, with the same primitives. These identities give actual integrability, not an incidence exclusion.

The separate [global radical-lift theorem](radical-direction-global-gluing.md), for odd $q\ge51$ in the moderate cross-module range $t\le E/2$, proves that the third-curvature image rank satisfies $R_3<h-E/9$. When $h\le E/8$, simultaneous second-stage lifts have dimension greater than $E/120$. The remaining top obstruction is a canonical affine pencil with fixed source and target as the actual top coefficient varies. No fourth-direction lift or exclusion follows yet.

## Remaining target

The present common-factor construction now has four-column injection and excludes every rank-one row tuple, on one common parameter open for every odd $q\ge5$. A sufficient remaining first-wall target is absence of actual pairwise zero-product row tuples of ranks two, three, and four. The quadratic extension instead leaves its combined column condition. The subsequent [odd-base continuation](continuation-20261023-odd-base.md) proves that the first two-class specialization of the five-variable row fails at $q=5$ for every multiplier pair, and replaces it by a three-term principal chain with sufficient capacity in every degree. Its new seven-carrier construction determines the common ambient column kernel exactly; principal-boundary alignment and the at-most-ten-column witness remain open. The ambient and principal binary theorems do not transfer these collective injections automatically. The radical incidence and simultaneous-lift problems remain useful alternative approaches.

Even a complete first-wall witness would not alone establish the proposition for every $N$. The universal RC objective is still active; no new finite case or full theorem is asserted in this batch.
