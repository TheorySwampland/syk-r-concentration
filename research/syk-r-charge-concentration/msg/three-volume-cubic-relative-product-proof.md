# Three-volume cubic relative product proof

Date: 2026-10-06. Status: complete analytic proof, accepted by the [independent full-source review](three-volume-cubic-relative-product-review.md) and the [separate two-model review](monomial-and-three-volume-cubic-review.md). Scope: the special principal cubic $C=\operatorname{vol}_X+\operatorname{vol}_Y+\operatorname{vol}_W$ on three three-dimensional blocks. This form has the lower gap $H_C^{<3}=0$ but is not of maximal rank in degree three. No generic implication is claimed.

## Statement and principal model

Let $V=X\oplus Y\oplus W$ with each summand of dimension three and set
\[
C=\operatorname{vol}_X+\operatorname{vol}_Y+\operatorname{vol}_W.
\]
Splitting the elementary acyclic pair $1\mapsto\operatorname{vol}$ in each block gives the exterior-module model
\[
H_C=(\Lambda^1X\oplus\Lambda^2X)\otimes
     (\Lambda^1Y\oplus\Lambda^2Y)\otimes
     (\Lambda^1W\oplus\Lambda^2W).
\]
In particular $U=H_C^3=X\otimes Y\otimes W$, of dimension $27$. The degree-five target is
\[
G=H_C^5=G_{XY}\oplus G_{XW}\oplus G_{YW},\qquad
G_{XY}=\Lambda^2X\otimes\Lambda^2Y\otimes W,
\]
with the analogous other two summands. Pure-block coefficients $\Lambda^2X$, $\Lambda^2Y$, $\Lambda^2W$ act as zero on this model. Thus for a nonzero $\alpha\in U$ the coefficient map splits as
\[
\mu_\alpha=M_{XY}\oplus M_{XW}\oplus M_{YW},\qquad
M_{XY}:X\otimes Y\longrightarrow G_{XY},\quad a\longmapsto a\alpha.
\]
Write $r_{ij}=\operatorname{rank}M_{ij}$, $D_{ij}=\ker M_{ij}$, $d_{ij}=9-r_{ij}$, and $\rho=r_{XY}+r_{XW}+r_{YW}$.

Let $D=\ker\mu_\alpha$ and let $K=\ker\mu_\alpha^*\subset H_C^4$, where the dual map is the literal exterior product with $\alpha$. Let $\mathcal Z_\alpha\subset U^*$ be the span of
\[
v\longmapsto[va\gamma]_{\mathrm{top}},\qquad a\in D,\quad\gamma\in K.
\]
Then
\[
\boxed{\dim\mathcal Z_\alpha\ge27-\rho=d_{XY}+d_{XW}+d_{YW}\quad\text{for every nonzero }\alpha\in U.}
\]
Consequently this special cubic satisfies the sufficient rank-stratum criterion and admits an injective degree-two coefficient action on $H_C^3$.

## Matrix multiplication lemma

Regard $a\in X\otimes Y$ as a $3\times3$ matrix and let
\[
L_a:X\otimes Y\longrightarrow\Lambda^2X\otimes\Lambda^2Y,
\qquad b\longmapsto ab.
\]
The ranks of $L_a$ for matrix ranks $1,2,3$ are respectively $4,6,9$.

For rank one, take $a=x_1y_1$. Its kernel is
\[
\ker L_a=x_1\otimes Y+X\otimes y_1,
\]
of dimension five. For rank two, take $a=x_1y_1+x_2y_2$. Its kernel has basis
\[
x_1y_2,\qquad x_2y_1,\qquad x_1y_1-x_2y_2,
\]
so its rank is six. For rank three, take $a=x_1y_1+x_2y_2+x_3y_3$. This is a nondegenerate symplectic form on $X\oplus Y$; linear Lefschetz makes $L_a:\Lambda^2(X\oplus Y)\to\Lambda^4(X\oplus Y)$ an isomorphism, and its mixed summand is precisely the displayed map of dimension nine. The same ranks hold for every $a$ of the corresponding matrix rank by change of bases.

## Fixed-coefficient conormal bound

For any nonzero $a\in D_{XY}$, the map
\[
U\longrightarrow G_{XY}/\operatorname{im}M_{XY},\qquad v\longmapsto av
\]
has its dual image inside $\mathcal Z_\alpha$. Indeed the dual of the target quotient is the $XY$ summand of $K$, and the resulting functionals are exactly $v\mapsto[va\gamma]_{\mathrm{top}}$.

The map $v\mapsto av$ before this quotient is $L_a\otimes\operatorname{id}_W$. Therefore
\[
\dim\mathcal Z_\alpha\ge3\operatorname{rank}L_a-r_{XY}.
\tag{1}
\]
In particular a matrix-rank-two coefficient gives $\dim\mathcal Z_\alpha\ge18-r_{XY}=9+d_{XY}$, and a matrix-rank-one coefficient gives $\dim\mathcal Z_\alpha\ge12-r_{XY}=3+d_{XY}$. A matrix-rank-three element cannot belong to $D_{XY}$ for $\alpha\ne0$, because $L_a\otimes\operatorname{id}_W$ is invertible.

## Minimum pair rank

For every nonzero $\alpha$ each $r_{ij}\ge4$. To see this for $XY$, choose a nonzero slice $\beta\in X\otimes Y$ of $\alpha$ by contracting $W$. The projected coefficient map is $L_\beta$, whose rank is at least four.

Moreover $r_{XY}=4$ implies that $\alpha$ is a pure tensor. Let $S\subset X\otimes Y$ be its slice space. Every nonzero $\beta\in S$ has $\operatorname{rank}L_\beta\le4$, hence matrix rank one by the preceding lemma. If $S$ had two independent members, their sum having matrix rank at most one would force them to share a left or right factor. Suppose they are $x_1y_1,x_1y_2$ with $y_1,y_2$ independent. Then
\[
\ker L_{x_1y_1}\cap\ker L_{x_1y_2}=x_1\otimes Y
\]
has dimension three, so $\ker M_{XY}$ has dimension at most three and $r_{XY}\ge6$, a contradiction. The case of a shared right factor is identical. Thus $S$ is one-dimensional and spanned by a rank-one matrix, making $\alpha$ pure.

It follows that a nonpure tensor has $d_{ij}\le4$ in every pair block.

## Pure tensor

For $\alpha=x_1y_1w_1$, each pair map has rank four, so $\rho=12$ and $\sum d_{ij}=15$. In fact $\dim\mathcal Z_\alpha=20$.

Here is a direct tangent calculation. The $XY$ block has
\[
\operatorname{im}M_{XY}=(x_1\wedge X)\otimes(y_1\wedge Y)\otimes\mathbb Cw_1,
\qquad D_{XY}=x_1\otimes Y+X\otimes y_1.
\]
If $v\in\mathcal Z_\alpha^\perp$, then $av\in\operatorname{im}M_{XY}$ for every $a\in D_{XY}$. Using $a=x_1y_2,x_1y_3$ eliminates all coefficients $v_{ijk}$ with $i\ne1$ and $k\ne1$: for each such coefficient one can choose the $Y$ index of $a$ different from $j$, and its image has $W$ index different from one. Using $a=x_2y_1,x_3y_1$ similarly eliminates coefficients with $j\ne1$ and $k\ne1$. Finally, for $i,j\ne1$ and $k=1$, choose $a=x_1y_\ell$ with $\ell\in\{2,3\}\setminus\{j\}$. The image has $Y$-factor $y_2y_3$, outside $y_1\wedge Y$, so this coefficient also vanishes. For each fixed monomial $a$, its nonzero products with basis monomials have distinct supports, so these deductions admit no cancellation.

Thus $v$ has at most one index different from one. These seven directions form the tangent space to the affine cone of pure tensors and satisfy every pair-block tangent condition, since every nonzero pure tensor has coefficient rank twelve. Therefore $\dim\mathcal Z_\alpha^\perp=7$, proving the claim and the required inequality in this case.

## General tensor

Assume $\alpha$ is not pure. If any pair kernel contains a matrix-rank-two coefficient, relabel it $a\in D_{XY}$. Equation (1) and the minimum-pair-rank result give
\[
\dim\mathcal Z_\alpha\ge9+d_{XY}
 >d_{XY}+d_{XW}+d_{YW},
\]
because each other deficit is at most four. This settles that case.

It remains to suppose every matrix in every pair kernel has rank at most one. If each $d_{ij}\le1$, either all kernels are zero, when the desired bound is trivial, or choose a nonzero rank-one coefficient in a nonzero kernel. Equation (1) gives $\dim\mathcal Z_\alpha\ge4$, whereas $\sum d_{ij}\le3$.

Finally suppose, after relabeling, $d_{XY}\ge2$. Choose two independent rank-one elements of $D_{XY}$. Since their sum also has rank at most one, they share one factor. After changes of bases and possibly exchanging $X,Y$, they are $x_1y_1,x_1y_2$. Every slice $\beta$ of $\alpha$ lies in
\[
\ker L_{x_1y_1}\cap\ker L_{x_1y_2}=x_1\otimes Y.
\]
Hence $\alpha=x_1\otimes M$ for some matrix $M\in Y\otimes W$.

The matrix $M$ cannot have rank one because $\alpha$ is not pure. It cannot have rank two either: then $D_{YW}=\ker L_M$ contains a rank-two matrix, for example $y_1w_1-y_2w_2$ after reducing $M$ to $y_1w_1+y_2w_2$, contrary to the remaining-case assumption. Thus $M$ has rank three.

For rank-three $M$, the $YW$ map is invertible. The other two kernels are exactly $x_1\otimes Y$ and $x_1\otimes W$, because the three slice vectors of $M$ span each whole factor. Thus
\[
(d_{XY},d_{XW},d_{YW})=(3,3,0).
\]
Taking any nonzero $a\in x_1\otimes Y$ in (1) gives $\dim\mathcal Z_\alpha\ge12-6=6=\sum d_{ij}$. This completes the case division and the proof.

## Scope and consequence

The standard determinantal tangent inclusion now gives affine rank-$\rho$ locus dimension at most $27-\dim\mathcal Z_\alpha\le\rho$, hence projective rank-stratum dimension at most $\rho-1$. The fixed-coefficient incidence criterion therefore yields an injective quadratic action on $U$. This existence conclusion also has a direct simpler proof here: $\eta=x_1y_1+x_2y_2+x_3y_3$ has matrix rank three, so $\eta:U\to G_{XY}$ is the isomorphism $L_\eta\otimes\operatorname{id}_W$. The substantive conclusion of the preceding argument is the stronger all-class relative conormal inequality, not the existence of an injective coefficient itself.

This is a special principal example with a genuine lower gap, since its cohomology model starts in degree three. It is not a generic/maximal-rank theorem. For instance, $x_1y_1w_1$ and $x_2y_2w_2$ are degree-three cycles with nonzero product, violating the necessary square-zero annihilator identity at a maximal-rank cubic. The generic cubic endpoint already has a stronger accepted result; the value here is an explicit proof of the relative-product mechanism beyond the generic cubic calibration and in a non-maximal principal example.
