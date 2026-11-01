# The full raw second-compound kernel lies in the body ideal cube

Date: 2026-11-01. Status: complete common-open assembly of whole-channel injection theorems, pending independent review. For every odd $q\ge9$, the full raw second-compound kernel lies in the cube of the invariant body ideal. The conclusion retains every coefficient rank and symplectic multiplicity. It is not raw-kernel vanishing or an RC theorem.

The [entry](../ENTRY.md) was reread during the active exploration. The [ideal-square theorem](raw-second-ideal-layer.md) supplies the exact physical grading and the completed relative-degree-zero and relative-degree-one layers. No finite physical parameter enumeration or numerical rank certificate is used.

## Physical source and complete next layer

Write $q=2h+1\ge9$, $Z=E_{2h+2}\otimes H_2$, and let $\mathcal L\subset\Lambda^2Z$ be the actual invariant body three-space. Put $\mathcal I=(\mathcal L)\subset\Lambda Z$. The raw map is

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z.
$$

For the body type $V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c})\otimes M_{s,2c}$, the exact source degree is

$$
d=h-a-c=s+c-1,\qquad s=h+1-a-2c.
\tag{1}
$$

Thus $d=2$ has precisely the following physical possibilities:

| $c$ | $(a,2c,s)$ | Complete body channel | Whole-channel injection |
| --- | --- | --- | --- |
| $0$ | $(h-2,0,3)$ | $M_{3,0}$ | [Scalar depth three](scalar-depth-three-injection.md), $h\ge4$ |
| $1$ | $(h-3,2,2)$ | $M_{2,2}$ | [Second depth label two](second-depth-injection.md), $h\ge4$ |
| $2$ | $(h-4,4,1)$ | $M_{1,4}$ | [First depth label four](first-depth-four-injection.md), $h\ge4$ |
| $3$ | $(h-5,6,0)$ | $M_{0,6}$ | [Depth zero label six](depth-zero-six-injection.md), $h\ge5$ |

The final row is absent at $h=4$, because its symplectic exponent would be negative. It does not impose an additional hypothesis at that boundary. The table is therefore an exhaustive whole-layer closure for every $h\ge4$.

Every cited theorem uses the full critical source, its actual target quotient, and all occurrences of the original three alternating matrices. The full symplectic factor is tensored back in. In particular, these are not low-coefficient-rank or selected-highest-line exclusions.

## One open for the entire raw source

At each fixed $h$, all the cited theorems give nonempty Zariski-open subsets of the same irreducible affine space $(\Lambda^2U^*)^3$ of actual ternary nets. Intersect their opens with the open of the ideal-square theorem, omitting the physically absent final row when $h=4$. The intersection is nonempty.

The raw map preserves every full symplectic isotypic component. Its generic kernel therefore has zero projection to every component of relative degree $d=0,1,2$, even when a source mixes these components and has unrestricted coefficient rank. It follows that

$$
\ker K_\Omega\subseteq
\Lambda^2U\otimes\bigoplus_{d\ge3}
V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c})\otimes(M_{s,2c})_d.
\tag{2}
$$

Every complete body module is generated in relative degree zero, with all its Cartan relations retained. Its degree-$d$ piece is consequently $S_3(M_{s,2c})_{d-3}$ for $d\ge3$, and the same image is zero for $d<3$. The physical $S_3$ action is multiplication by three invariant body two-forms. Thus the direct sum in (2) is exactly

$$
(\mathcal I^3)^{q-1}
=\mathcal L^3\wedge\Lambda^{q-7}Z.
$$

We have proved

$$
\boxed{
\ker K_\Omega\subseteq
\Lambda^2U\otimes(\mathcal I^3)^{q-1}
=\Lambda^2U\otimes\bigl(\mathcal L^3\wedge\Lambda^{q-7}Z\bigr)
\qquad(q\ge9\text{ odd})}
\tag{3}
$$

on one nonempty actual-net open at every fixed $q$.

The right side has the required source degree $6+(q-7)=q-1$. This is an ideal-cube containment for the ordinary **second** compound; the power of the body ideal is not a change in compound order.

## The remaining weighted index set

The exact [weighted identity](compound-dimension.md) now reduces to

$$
\boxed{
\dim X_\Omega=q+
\sum_{\substack{a,c\ge0\\a+2c\le h+1\\a+c\le h-3}}
\dim V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c})\,
\kappa_{a,c}(\Omega).}
\tag{4}
$$

The canonical incoming Pfaffian term $q$ is retained, and $(a,c)=(0,0)$ remains in the sum for the additional invariant-channel nullity. No upper bound on the remaining sum is inferred.

The next source layer is $M_{4,0},M_{3,2},M_{2,4},M_{1,6},M_{0,8}$ whenever physically present. Removing this or any fixed number of layers would still leave arbitrarily large body parameters as $q$ grows. The uniform next-kernel, crossed-normal, and full-family Schur routes remain necessary candidates for controlling the complete budget.

Eta boundaries, spectators, incoming images, primitive repair, higher corrected compounds, and all-dimension propagation are not removed by (3). The first uniform missing RC group remains unresolved.
