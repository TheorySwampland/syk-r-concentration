# The actual web matrix and matching completion

Date: 2026-10-28. Status: the full matrix formula and its matching-completion identity below are proved. They do not prove nonvanishing of the projected-power determinant. A separate uniform sign obstruction excludes a direct nonnegative path-matrix interpretation in the literal web and monomial bases, even after diagonal changes of scale.

The unit [entry](../ENTRY.md) was read in full. This branch inspected the prior primitive Hodge and scalar-basis positivity limitations before considering the different web basis. The [balanced primitive-form obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-balanced-frobenius.md) and the [scalar-basis minor obstruction](scalar-boundary-minor.md) are not used as substitutes for the actual entry calculation here. No finite parameter enumeration or numerical rank calculation is used.

## Actual square map

Let $p\ge2$, $N=3p-1$, and put

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
$$

where $f_i$ is squarefree deletion. Let $P_p=\ker(f|(T_N)_p)$ and let $\pi_p$ be orthogonal projection in the coefficient inner product. For sites $a=(a_i)$ define

$$
W_a=\sum_i a_i z_i,\qquad h(a)=\pi_p(W_a^p),\qquad
M_h:P_p\longrightarrow(T_N)_{2p}.
$$

Both dimensions are $\binom{3p-1}{p-1}$. The accepted [Vandermonde theorem](../../syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md) gives

$$
\det M_h=c_p\Delta(a)^{\kappa_p},\qquad
\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1},
$$

with the scalar $c_p$ still allowed to be zero. For every primitive multilinear polynomial $g$,

$$
\langle h(a),g\rangle=p!g(a).
\tag{1}
$$

Equation (1) makes every individual pair-product overlap nonzero at distinct sites, but does not establish independence of the rows or columns of $M_h$.

## A primitive cup basis

Take a noncrossing matching $\mathcal M$ with $p$ cups on $[N]$, with $p-1$ unmatched sites, and require that no unmatched site lie inside a cup. Orient each cup $(b,c)$ with $b<c$. Set

$$
g_{\mathcal M}(z)=\prod_{(b,c)\in\mathcal M}(z_b-z_c),
\qquad
D_{\mathcal M}=[N]\setminus\bigcup_{(b,c)\in\mathcal M}\{b,c\}.
\tag{2}
$$

These products form a basis of $P_p$. One elementary construction indexes them by ballot $p$-subsets $B=\{b_1<\cdots<b_p\}$ with $b_i\ge2i$: successively pair each $b_i$ with the last still-unmatched earlier site. The cups are noncrossing and contain no defect. With a monomial order giving larger site indices priority, the leading monomial is $(-1)^p z_B$, so the resulting products are independent. Reflection of ballot paths gives their number as $\binom Np-\binom N{p-1}=\dim P_p$. Each product is primitive because $f$ kills every disjoint difference factor.

Index a target coefficient by a $(p-1)$-subset $S$: its row extracts the coefficient at $z_{[N]\setminus S}$.

## Full entry formula

Fix $S$ and $\mathcal M$. If $S$ contains both endpoints of a cup, then

$$
(M_h)_{S,\mathcal M}=0.
\tag{3}
$$

Otherwise let $l$ be the number of cups met by $S$, let $\mathcal M_0$ be the $p-l$ cups not met by $S$, and define

$$
A=D_{\mathcal M}\setminus S,\qquad
R=[N]\setminus\bigcup_{(b,c)\in\mathcal M_0}\{b,c\},\qquad
B=R\setminus A.
$$

Then

$$
|A|=l,\qquad |R|=p-1+2l,\qquad |B|=p-1+l.
$$

Let $\epsilon$ count the cut cups whose left endpoint lies in $S$. If $\pi_l^R$ is the primitive projector on the Boolean algebra of the residual site set $R$, the exact entry is

$$
\boxed{
(M_h)_{S,\mathcal M}
=(-1)^{p-l+\epsilon}p!
\prod_{(b,c)\in\mathcal M_0}(a_b-a_c)
\bigl(\pi_l^R z_A\bigr)(a_R).}
\tag{4}
$$

**Proof.** Transpose multiplication by (2) in the coefficient pairing. The row is $\langle h,g_{\mathcal M}(f)z_{[N]\setminus S}\rangle$. On one cup, deletion gives zero when both endpoints belong to $S$, gives $-(z_b-z_c)$ when neither does, gives $-1$ when only the left endpoint belongs to $S$, and gives $1$ when only the right endpoint belongs to $S$. Hence the polynomial paired with $h$ is exactly

$$
(-1)^{p-l+\epsilon}g_{\mathcal M_0}(z)z_A.
$$

Each intact difference is a two-site $\mathfrak{sl}_2$ singlet: both its total raising and lowering operators kill it. The subspace $g_{\mathcal M_0}T_R$ is therefore invariant under the total raising and lowering operators and their adjoints. Primitive projection restricts there to multiplication by $g_{\mathcal M_0}$ followed by the residual projector $\pi_l^R$. Applying (1) proves (4). Thus no old-image quotient or primitive correction has been omitted.

## The residual is an average over all completions

Write $(b)_{\underline l}=b(b-1)\cdots(b-l+1)$, with the value one at $l=0$. The residual projector in (4) has the explicit expression

$$
\boxed{
\pi_l^R z_A
=\frac{p}{p+l}
\sum_{k=0}^{l}
\frac{(-1)^k}{\binom{p-1+l}{k}}
e_{l-k}(z_A)e_k(z_B).}
\tag{5}
$$

Equivalently,

$$
\boxed{
\pi_l^R z_A
=\frac{p}{p+l}\frac1{(p-1+l)_{\underline l}}
\sum_{\phi:A\hookrightarrow B}
\prod_{d\in A}(z_d-z_{\phi(d)}).}
\tag{6}
$$

All injections in (6) use distinct endpoints. They complete the intact cups in (4) to full pair-product primitives, although the completed cups need not be noncrossing or consistently oriented by their site order.

To prove (5)--(6), the averaged product in (6), before the prefactor $p/(p+l)$, is primitive and invariant under $S_A\times S_B$. Expanding it gives coefficient $(-1)^k/\binom{|B|}{k}$ on each monomial with $l-k$ sites from $A$ and $k$ from $B$, proving the displayed symmetric-function expression.

The invariant degree-$l$ space has basis $e_j(z_A)e_{l-j}(z_B)$, $0\le j\le l$. Its primitive condition gives the recurrence

$$
(l-j)c_{j+1}+(|B|-l+j+1)c_j=0,
\qquad 0\le j<l.
$$

Thus its primitive subspace is one-dimensional. Orthogonal projection of $z_A$ belongs to it. The diagonal coefficient of this projection is constant over all $l$-subsets of $R$, and its trace is $\dim P_l(T_R)$. Therefore the diagonal coefficient equals

$$
\frac{\binom{|R|}{l}-\binom{|R|}{l-1}}{\binom{|R|}{l}}
=\frac{|R|-2l+1}{|R|-l+1}
=\frac{p}{p+l}.
$$

The averaged product has coefficient one at $z_A$, giving precisely the prefactor in (5)--(6). This also covers $l=0$.

The coefficients of the average in (6) are positive, but its oriented difference products have both signs in the ordered real chamber. Consequently the average is not a positive matrix-entry formula. In the first cut layer,

$$
\pi_1^R z_d=a_d-\frac1{p+1}\sum_{i\in R}a_i
\tag{7}
$$

after evaluation. The position of one residual site relative to the mean of the others is not fixed merely by their total order.

## A uniform obstruction to the literal network route

[Web sign structure](web-sign-structure.md) derives an actual two-by-two block from (4) using only $l=0,1$. For three consecutive sites with values $\alpha<\beta<\gamma$, common defects $D_0$ of size $p-2$, and common cups on the remaining sites, the block, after a common positive factor is removed, is

$$
\begin{pmatrix}
\beta-\alpha&\alpha-\mu\\
\mu-\gamma&\gamma-\beta
\end{pmatrix},\qquad
\mu=\frac{\alpha+\beta+\gamma+\sum_{d\in D_0}a_d}{p+1}.
\tag{8}
$$

For every $p\ge3$ there is an open ordered-site configuration with $\mu<\alpha$. The product of the four nonzero entries is then negative. Equivalently, their diagonal-to-off-diagonal cross ratio is negative and is unchanged by arbitrary nonzero row and column scalings, even complex scalings. Row and column permutations do not repair this obstruction. Thus this literal full matrix cannot be made entrywise nonnegative at those configurations by diagonal gauges, including site-dependent ones.

The block is nonsingular there; this is an obstruction to a proof architecture, not evidence that $M_h$ is singular. It leaves non-diagonal changes of basis, cancellation identities among determinant terms, and other exact full-matrix representations open.

## A deformation identity with no rank conclusion

The same calculation gives a useful elementary identity for the primitive-projector deformation considered by the Gaudin branch. On degree $l$, put

$$
Q_\tau=\sum_{j=0}^{l}
\frac{(-1)^jL^jf^j}{j!(\tau)_j}.
$$

At $\tau=1$,

$$
\boxed{Q_1z_A=(-1)^l e_l(z_{A^c}).}
\tag{9}
$$

Indeed, for another $l$-subset $J$ with $c=|A\cap J|$, its coefficient is $\sum_{j=l-c}^{l}(-1)^j\binom c{l-j}=(-1)^l(1-1)^c$. Therefore it vanishes unless $A$ and $J$ are disjoint, and is $(-1)^l$ when they are disjoint. This is the signed Boolean disjointness operator.

For $h_\tau=Q_\tau W_a^p$ the $\tau=1$ coefficient formula is consequently

$$
\boxed{(h_1)_J=(-1)^p p!e_p(a_{J^c}).}
\tag{10}
$$

The actual primitive projection uses $\tau=p+1$, not $\tau=1$. No determinant-preserving change between those parameters, nor a nonzero determinant at $\tau=1$, is established here. The raw-power limit is also unavailable as a nonzero seed: its primitive-domain singularity is already proved in the Vandermonde source.

## Remaining determinant obligation

Equations (4)--(6) give the complete square matrix in a constant primitive web basis and the original target monomial basis. They retain every primitive correction and every matching-completion sign. Equation (8) rules out replacing that matrix by a nonnegative planar path matrix through diagonal gauges alone. The checked primary positivity results and their exact applicability limits are recorded in the companion note.

To prove $c_p\ne0$ by this route, one still needs a non-diagonal full-matrix reorganization, a sign-controlled determinant identity after all cancellations, or a uniform nonzero coefficient in its exact expansion. No such identity is proved here. There is no rank gain, determinant nonvanishing theorem, or RC conclusion from the present web formulas alone.
