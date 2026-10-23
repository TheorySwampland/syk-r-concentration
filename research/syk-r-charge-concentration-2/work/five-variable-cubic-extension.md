# Five variable cubic extension

Date: 2026-10-23. Author: Lacia.

Status: an exact conditional first-wall criterion, awaiting independent review. Its two-class row specialization is now known to fail for every actual pair at $q=5$; the [three-term chain](five-variable-chain-criterion.md) gives a different carrier pencil that is not excluded by that obstruction. Neither the required principal row witness nor its collective odd-base column witness is proved. No new RC vanishing is asserted.

The unit [entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical rank computation is used. The construction changes the base dimension of the [four-variable extension](four-variable-cubic-extension.md); it does not restrict its generic coefficient theorem to an unproved special slice.

## Balanced odd base

Let $q\ge5$ be odd. Let $R$ have dimension $3q-2$, and choose an actual coefficient $\gamma\in\Lambda^qR$ for which multiplication by $\gamma$ is injective through degree $q-1$. The degree-$(q-1)$ map is square and hence an isomorphism. This is the accepted adjacent injection open, also used in the [odd-multiplier theorem](odd-multiplier-row-injection.md).

Put

$$
A=H_\gamma^q,\qquad B=H_\gamma^{q+1}.
$$

After choosing a top-wedge functional, exterior cohomology duality identifies

$$
H_\gamma^{2q-2}=A^*,\qquad
H_\gamma^{2q-3}=B^*.
$$

Let $T$ be five-dimensional, with basis $t_1,\ldots,t_5$. For ten actual even multipliers $F_I\in\Lambda^{q-3}R$, indexed by three-element subsets $I\subset\{1,\ldots,5\}$, set

$$
V=R\oplus T,\qquad \dim V=3q+3,
\qquad C=\gamma+\Delta,
\qquad \Delta=\sum_{|I|=3}t_I F_I.
\tag{1}
$$

The $t_I$ are increasing exterior products. Thus $C$ has the required odd degree $q$.

## Exact transfer

**Proposition.** The wall cohomology of (1) is the direct sum

$$
\boxed{
H_C^{q+1}\cong\ker\Phi_F\oplus\ker\Psi_F,
}
\tag{2}
$$

where

$$
\begin{aligned}
\Phi_F &:B\longrightarrow\Lambda^3T\otimes A^*,
&[a]&\longmapsto\sum_{|I|=3}t_I[F_Ia],\\
\Psi_F &:T\otimes A\longrightarrow\Lambda^4T\otimes B^*,
&h&\longmapsto[\Delta h].
\end{aligned}
\tag{3}
$$

The target of the row is coefficientwise actual $\gamma$-cohomology. Its signs are those of multiplication in $\Lambda(R\oplus T)$.

To prove the formula, first split the finite $\gamma$-complex into its cohomology and contractible summands, choosing its contraction to preserve $T$-degree. Every perturbation term increases $T$-degree by three. A transferred term containing two perturbations increases that degree by at least six and vanishes because $\dim T=5$. Thus the transferred differential is exactly multiplication by $\Delta$ on $H_\gamma\otimes\Lambda T$.

In total degree $q+1$, the lower gap leaves only $B$ in $T$-degree zero and $T\otimes A$ in $T$-degree one. Their images lie in distinct $T$-degrees three and four and are exactly (3). The transferred source of incoming boundaries has total degree one and is zero, since every relevant degree of $H_\gamma$ is below $q$. Therefore its cohomology is precisely (2). This argument keeps the actual principal boundaries of $C$ through the contraction; it does not replace the $F_I$ by independent induced maps.

On the balanced coefficient open, $A$ and $B$ have constant dimension, since all relevant multiplication ranks are fixed by the lower gap and duality. Both injections in (3) are consequently ordinary rank-open conditions in the full joint parameter space of $\gamma$ and the ten actual multipliers.

## Pair row witness

Suppose that for one balanced $\gamma$ there are actual even multipliers $D,E\in\Lambda^{q-3}R$ for which

$$
\boxed{
A\oplus A\longrightarrow B^*,
\qquad (a,b)\longmapsto Da+Eb
\quad\text{is injective}.
}
\tag{4}
$$

Then the row injection in (3) has an actual witness. Choose two three-forms $\Theta,\Xi\in\Lambda^3T$ such that

$$
\ker(\Theta\wedge-:T\to\Lambda^4T)
\cap
\ker(\Xi\wedge-:T\to\Lambda^4T)=0.
\tag{5}
$$

For example, take

$$
\Theta=t_1(t_2t_3+t_4t_5),\qquad
\Xi=t_2(t_1t_3+t_4t_5).
$$

Their kernels are respectively $\mathbb Ct_1$ and $\mathbb Ct_2$. Define the ten coefficients by the single actual expression

$$
\Delta=\Theta D+\Xi E.
\tag{6}
$$

If $\Psi_F(h)=0$, each coefficient in $\Lambda^4T$ gives a relation of the form $Da+Eb=0$. Equation (4) makes both coefficients zero. Therefore

$$
(\Theta\wedge-\otimes1_A)h=0,
\qquad (\Xi\wedge-\otimes1_A)h=0.
$$

Condition (5) gives $h=0$. Thus (6) proves that the full joint row-injection open is nonempty.

The specialization (6) cannot generally prove the column condition: its coefficient span has dimension at most two. It is used only for row openness. Pointwise injection of every nonzero scalar combination of $D,E$ is weaker than (4) and cannot be substituted for it.

## Product-restricted pair

The explicit choice above gives the sharper expression

$$
\Delta=(D-E)t_1t_2t_3+D t_1t_4t_5+E t_2t_4t_5.
\tag{7}
$$

Assume only that $D$, $E$, and $D-E$ act injectively on $A$. For $h=\sum_i t_i[h_i]\in\ker\Psi_F$, its coefficients in the ordered four-volumes are

$$
\begin{array}{c|c}
1234&(D-E)[h_4]\\
1235&(D-E)[h_5]\\
1245&D[h_2]-E[h_1]\\
1345&D[h_3]\\
2345&E[h_3].
\end{array}
$$

Consequently

$$
\boxed{
\ker\Psi_F=
\{t_1[h_1]+t_2[h_2]:D[h_2]=E[h_1]\}.
}
\tag{8}
$$

This keeps an arbitrary principal boundary in the pair equation. It does not replace it by a literal zero row.

For actual degree-$q$ cycle representatives, the product $h_1h_2$ is unchanged by adding scalar multiples of $\gamma$ to either representative. Thus the equation $h_1h_2=0$ is well-defined on $A\oplus A$. If every nonzero scalar combination of $D,E$ acts injectively on $A$, a nonzero pair in (8) has cohomological rank exactly two.

It follows that the pair-row hypothesis (4) can be weakened to

$$
\boxed{
D[h_2]=E[h_1],\qquad h_1h_2=0
\quad\Longrightarrow\quad [h_1]=[h_2]=0.
}
\tag{9}
$$

Here memberwise injection is retained as a separate hypothesis. For a fixed odd Kronecker pencil, it is supplied by the odd boundary theorem in the [principal binary proof](binary-pencil-principal-injection.md#odd-coefficient-bound). That theorem supplies no claim about (9).

To justify the weakening, the no-product-row condition for the ten-coefficient row (3) is open. Its failure is the projection of the closed incidence in the projectivization of $T\otimes A$ defined by the row equation and all literal products $h_i h_j=0$. The product is well-defined on cohomology as above, and the projective projection is proper. Equations (8)--(9) give an actual witness for that open, even when the full row map has a kernel.

Intersect this open with a nonempty column-injection open as in the next section. If generic wall cohomology on $V$ were nonzero, specialization of its cycle spaces to a coefficient in that intersection would give a pairwise zero-product cycle space properly containing $CV$. This is the same principal-boundary specialization criterion as in the four-variable extension. Since $\Phi_F$ is injective, a nonboundary limiting class has leading term $\sum_i t_i h_i$ with a nonzero cohomology tuple in $\ker\Psi_F$. Its square has $t_it_j$ coefficients proportional to $h_i h_j$. All those products vanish, contradicting the no-product-row condition. Hence (9) and a column witness suffice for generic first-wall vanishing.

## Independent column witness

Suppose, possibly for a different balanced coefficient $\gamma'$, that ten actual even multipliers have zero common kernel on $H_{\gamma'}^{q+1}$. This is exactly a witness for $\Phi_F$ in (3). If this hypothesis and the pair hypothesis (4) both hold, their two nonempty opens meet in the same irreducible full joint parameter space. Equations (2)--(3) then prove generic $H_C^{q+1}=0$ on dimension $3q+3$.

Consequently the following two actual assertions suffice together:

1. One balanced odd coefficient admits an injective pair row on $H_\gamma^q$, or satisfies the weaker product-restricted condition (9) with the stated memberwise injections.
2. One balanced odd coefficient admits at most ten even multipliers jointly separating $H_\gamma^{q+1}$.

The coefficients and initial specializations in these two assertions need not agree. Their ambient dimensions, lower-gap locus, multiplier degrees, and final parameter space do agree. In contrast, the known four-column theorem on the even base of dimension $3q-1$ does not automatically supply assertion 2 on this odd base.

The [pair-product obstruction](odd-pair-product-obstruction.md#symbolic-threshold) proves that assertion 1 in this two-class form is impossible at $q=5$, even for arbitrary actual quadratic multipliers. The [three-term carrier chain](five-variable-chain-criterion.md) replaces that row specialization by two consecutive equations in three classes, with sufficient target capacity for every odd $q\ge5$. Its principal injection remains open, as does assertion 2. These criteria concern the first wall only and do not imply the all-$N$ RC proposition without further work.
