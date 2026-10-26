# Diagonal mixed detection of the constant kernel

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform witness for the absence of a reduced constant kernel of the full actual pencil, using the diagonal singleton injection theorem and the positive-power radical theorem. The argument is complete below and awaits independent review. The witness does not require balancedness, and the resulting rank-open condition promotes to the full coefficient space. No statement about positive-degree polynomial kernels or RC follows from constant-kernel vanishing alone.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\quad L=\sum_i z_i,\quad D=L^s,
\tag{1}
$$

and write $E^j=\Lambda^jW$. The central Lefschetz isomorphism defines

$$
M=(D:E^{2s+3}\longrightarrow E^{4s+3})^{-1}.
$$

For actual coefficients $\alpha\in E^{2s+2}$ and $\beta\in E^{2s+3}$, consider

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha)
:E^{2s}/\mathbb CD\longrightarrow E^{4s+6}.
\tag{2}
$$

The scalar source is killed identically because $M((\tau\beta-v\alpha)D)=\tau\beta-v\alpha$ and this form has odd degree.

**Theorem.** For every $s\ge1$, there is a real diagonal coefficient

$$
\alpha\in(T_n)_{s+1},\qquad
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),
$$

and a single coefficient $\beta\in E^{2s+3}$, explicitly described below and independent of $\alpha$, such that

$$
\boxed{
T_{\tau,v}u=0\ \text{for every }(\tau,v)
\quad\Longrightarrow\quad u\in\mathbb CD.
}
\tag{3}
$$

Consequently (3) holds on a nonempty Zariski-open subset of the full actual coefficient space $E^{2s+2}\oplus E^{2s+3}$. The conclusion also holds generically when $\alpha$ remains diagonal and $\beta$ ranges through the restricted space (7) below. No balancedness hypothesis is used to construct the witness.

## Infinity reduction

For diagonal $\alpha$, define the infinity radical

$$
\mathcal R_\infty(\alpha)=
\{[u]\in E^{2s}/\mathbb CD:
(v\alpha)M(v\alpha)u=0\text{ for every }v\in W\}.
\tag{4}
$$

The [diagonal singleton injection theorem](20261027-diagonal-singleton-primitive-injection.md#infinity-radical) supplies a nonempty rank-open condition on the diagonal coefficient space with the following property: for every real coefficient in that open,

$$
\mathcal R_\infty(\alpha)\subset
\mathcal B_0:=(T_n)_s/\mathbb CL^s.
\tag{5}
$$

Its proof retains the actual primitive image. Compact reality first forces $C_\alpha(u)$ to be paired, and injectivity of $C_\alpha$ on every nonzero singleton sector then forces $u$ to be paired. Injectivity on the paired sector is not required.

The mixed coefficient of (2), up to its irrelevant overall minus sign, is

$$
\mathcal B_{\beta,v}(u)
=\beta M(v\alpha u)+(v\alpha)M(\beta u)
\in E^{4s+6}.
\tag{6}
$$

It is linear in each of $\beta$, $v$, and $u$, and vanishes for $u=D$. We will use this coefficient to eliminate (5); the $\tau^2$ coefficient is not needed.

## Coefficient block

Put $r=2s+1$ and $m=s+2$, so $n=r+m$. For each subset $S\subset\{1,\ldots,n\}$ of size $r$, let $U=S^c$, and set

$$
V_S=\bigotimes_{i\in S}\langle e_i,f_i\rangle,
\qquad F_U=(T_U)_1=\operatorname{span}\{z_h:h\in U\}.
$$

Regard $V_S$ as its exterior singleton subspace, with the pair indices in increasing order. Restrict the actual odd coefficient to

$$
\boxed{
\mathcal Z=\bigoplus_{|S|=r}V_S\otimes F_U
\subset E^{2s+3}.
}
\tag{7}
$$

A term in this space has $r$ singleton pairs and one full pair. The summands are actual disjoint exterior coefficient blocks.

Fix paired $u$ and diagonal $\alpha$. Both are fixed by

$$
G=\prod_{i=1}^n\operatorname{SL}(\langle e_i,f_i\rangle),
$$

and $M$ commutes with this group. For a singleton monomial $h_\sigma\in V_S$, consider $\beta=h_\sigma c$ with $c\in F_U$.

If $v\in\langle e_j,f_j\rangle$ with $j\in U$, both terms of (6), if nonzero, would have $r+1=2s+2$ singleton pairs. Their exterior degree $4s+6$ would require $s+2$ full pairs on the remaining $n-(r+1)=s+1$ pair indices. This is impossible, so this component vanishes.

If $j\in S$ and $v$ has the same singleton orientation as $h_\sigma$ at $j$, the repeated exterior generator kills both terms. If $v$ has the opposite orientation, the output has exactly the $2s$ singleton pairs $S\setminus\{j\}$. Its exterior degree forces every remaining pair, namely $U\cup\{j\}$, to be full. Thus this output is a scalar multiple of one exterior monomial.

There are consequently linear maps

$$
\boxed{
\mathsf M_U^\alpha(u):F_U\longrightarrow\mathbb C^S,
\qquad
\mathsf M_U^\alpha(u)\in
\operatorname{Mat}_{r\times m}(\mathbb C),
}
\tag{8}
$$

such that the restriction of $\beta\mapsto(v\mapsto\mathcal B_{\beta,v}(u))$ to the block $V_S\otimes F_U$ is, after fixed equivariant identifications,

$$
\boxed{
\operatorname{id}_{V_S}\otimes\mathsf M_U^\alpha(u).
}
\tag{9}
$$

The matrices are linear in $u$ and in $\alpha$. They are defined on the scalar quotient $\mathcal B_0$ because (6) kills $D$.

For completeness, the $r$ possible nonzero output rows correspond to the opposite-orientation test at $j\in S$. For each such row, the $G$-equivariant identification $\langle e_j,f_j\rangle\simeq\langle e_j,f_j\rangle^*$ converts the vector slot and the remaining singleton factors back into $V_S$. Equivariance makes the scalar matrix independent of the singleton orientation. Alternatively, this follows by applying the pairwise substitutions $e_i\mapsto f_i$, $f_i\mapsto-e_i$ to the all-$e$ orientation.

The output coordinate consisting of the vector basis label and the exterior output monomial recovers $S$ and the original singleton orientation. Thus different $S$ and different orientation copies have disjoint output support. In representation language, different $S$ label inequivalent $G$-types. In particular, no cancellation between distinct blocks is possible, and

$$
\operatorname{rank}\bigl[
\mathcal Z\longrightarrow\operatorname{Hom}(W,E^{4s+6}),
\ \beta\longmapsto\mathcal B_{\beta,-}(u)\bigr]
=2^r\sum_{|U|=m}\operatorname{rank}\mathsf M_U^\alpha(u).
\tag{10}
$$

## One actual coefficient

Write a coefficient block as

$$
\beta_S=\sum_\sigma h_\sigma c_{S,\sigma},
\qquad c_{S,\sigma}\in F_U.
$$

Suppose that, for every $S$, its coefficient vectors span the multiplicity space:

$$
\operatorname{span}\{c_{S,\sigma}:\sigma\}=F_U.
\tag{11}
$$

Equations (9) and the disjoint output support give, for every paired $u$,

$$
\boxed{
\mathcal B_{\beta,v}(u)=0\ \text{for every }v
\quad\Longleftrightarrow\quad
\mathsf M_U^\alpha(u)=0\ \text{for every }U.
}
\tag{12}
$$

Indeed, the left side says that each matrix in (8) kills every vector $c_{S,\sigma}$, and (11) then makes the matrix zero. This uses one and the same $\beta$ in both terms of (6).

Condition (11) is a nonempty Zariski-open condition on $\mathcal Z$, because $\dim V_S=2^{2s+1}\ge s+2$. An explicit coefficient needs only $r\ge m$ singleton orientations. Order

$$
S=\{i_1<\cdots<i_r\},\qquad U=\{u_1<\cdots<u_m\}.
$$

Let $h_{S,k}$ be the ordered singleton monomial with $f_{i_k}$ at its $k$th position and $e_i$ at every other position of $S$. Set

$$
\boxed{
\beta_0=\sum_{|S|=r}\sum_{k=1}^m h_{S,k}z_{u_k}.
}
\tag{13}
$$

For each $S$, the distinct orientations $h_{S,k}$ have coefficient vectors $z_{u_k}$, a basis of $F_U$. Thus (11) holds. Formula (13) is a uniform symbolic construction for every $s\ge1$, independent of $\alpha$; it is not a rank certificate obtained by instance computation. Every term has $q-2$ generators of type $e$ and two of type $f$.

## Joint detector at the power coefficient

We next show that a nonempty rank-open condition on diagonal $\alpha$ gives

$$
\boxed{
[u]\in\mathcal B_0,\quad
(v\alpha)M(v\alpha)u=0\ \text{for every }v,\quad
\mathsf M_U^\alpha(u)=0\ \text{for every }U
\quad\Longrightarrow\quad [u]=0.
}
\tag{14}
$$

For this step only, specialize to

$$
\alpha=A^{s+1},\qquad
A=\sum_i\lambda_i z_i,
\qquad \lambda_i>0\text{ pairwise distinct}.
$$

The [positive-power radical theorem](20261025-positive-power-moment-radical.md#actual-multiplication-image) gives

$$
\mathcal R_\infty(\alpha)=\ker C_\alpha.
\tag{15}
$$

Hence a paired vector in the left side of (14) has the unique paired companion $b\in(T_n)_{s+1}$ satisfying

$$
\alpha u=Db.
$$

For every actual coefficient $\beta$, define the retained row

$$
\Phi_\beta(u)=\alpha M(\beta u)-\beta b.
$$

Since $M(v\alpha u)=vb$, oddness of $\beta$ gives

$$
\mathcal B_{\beta,v}(u)=v\Phi_\beta(u).
\tag{16}
$$

If all matrices in (14) vanish, (9) implies that (16) vanishes for every $v$ and every $\beta\in\mathcal Z$. The exterior degree of $\Phi_\beta(u)$ is $4s+5<\dim W$, so annihilation by every vector implies

$$
\Phi_\beta(u)=0\qquad(\beta\in\mathcal Z).
\tag{17}
$$

The paired part of the [universal row-radical proof](20261025-two-power-universal-row-radical.md#paired-descent) uses precisely these coefficient blocks. Here is the restriction explicitly. For a singleton monomial $t$ supported on a set $S$ of size $2s+1$, with $U=S^c$, write

$$
J(t):=M(\alpha t)=tB_U,
\qquad B_U\in(T_U)_1,
\qquad L_U^sB_U=\alpha|_U.
\tag{18}
$$

The transpose row expression is

$$
uJ(t)-bt=t\bigl(u|_U B_U-b|_U\bigr).
\tag{19}
$$

It has $2s+1$ singleton pairs and paired degree $s+1$ on $U$. Its perfect exterior dual coefficient therefore has the same singleton set, the opposite orientations, and one paired index in $U$: exactly the corresponding summand of $\mathcal Z$. Thus (17), tested against these $t$, forces every defect in parentheses in (19) to vanish.

At the power coefficient, put $\mu_i=\lambda_i^{-1}$. Formula (18) is

$$
B_U=\Bigl(\prod_{i\in U}\lambda_i\Bigr)
\sum_{i\in U}
\left(\sum_{h\in U}\mu_h-(s+1)\mu_i\right)z_i.
$$

As shown in the cited paired descent, comparing the coefficient on a fixed $(s+1)$-subset and varying the extra element of $U$ gives

$$
L N_\mu u=sL_\mu u,
\qquad N_\mu=\sum_i\mu_i z_i\partial_i,
\qquad L_\mu=\sum_i\mu_i z_i.
\tag{20}
$$

The linear quotient injection from that note, followed by repeated cancellation of $L$, implies $u\in\mathbb CL^s$. Therefore (14) holds at this positive-power coefficient.

## Rank-open continuation

Work on the fixed vector space $\mathcal B_0$, independently of the dimension of $\mathcal R_\infty(\alpha)$. Stack the finitely many coefficients of

$$
u\longmapsto(v\alpha)M(v\alpha)u
$$

as a polynomial in $v$, together with all entries of the matrices $\mathsf M_U^\alpha(u)$. This gives one linear map on $\mathcal B_0$, with matrix entries polynomial in $\alpha$: quadratic for the infinity coefficient and linear for the mixed matrices. Its injection at the positive-power coefficient proves that (14) holds on a nonempty Zariski-open subset of the full diagonal coefficient space.

This construction does not assume that $\ker C_\alpha$ or the infinity radical has constant dimension near the power coefficient. It continues the joint linear system on a fixed source.

Intersect this open with the nonempty open from the diagonal singleton injection theorem. Both are rank conditions defined over the reals, and their intersection has real points. Choose such a real $\alpha$. Equation (5) puts the entire infinity radical in $\mathcal B_0$, and (14) says that the mixed matrices jointly detect every nonzero class there.

Now take the single coefficient $\beta_0$ in (13), or any coefficient satisfying (11). If $T_{\tau,v}u=0$ identically, its $\tau^0$ coefficient puts $[u]$ in $\mathcal R_\infty(\alpha)$. Its mixed coefficient and (12) make every $\mathsf M_U^\alpha(u)$ zero. Equation (14) yields $[u]=0$. This proves (3).

## Actual coefficient quotient

The mixed test on the infinity radical retains the actual coefficient quotient

$$
\boxed{
\beta\in E^{2s+3}/(D E^3+\alpha W).
}
\tag{21}
$$

For $\beta=D\eta$ with $\eta\in E^3$, the two terms of (6) are

$$
\eta v\alpha u+v\alpha\eta u=0,
$$

so this coefficient acts trivially for every $u$. For $\beta=\alpha x$ with $x\in W$, the mixed expression is

$$
(x\alpha)M(v\alpha)u+(v\alpha)M(x\alpha)u,
$$

the polarization in $x,v$ of the infinity equation. It therefore vanishes on $\mathcal R_\infty(\alpha)$. Formula (13) is one representative of an actual coefficient class; the two mixed terms have never been varied independently.

## Promotion and scope

For fixed $D$, stack all coefficients of the quadratic polynomial (2). This is a linear map from the fixed reduced source $E^{2s}/\mathbb CD$, with entries polynomial in the actual pair $(\alpha,\beta)$. The witness above makes this map injective. A nonzero maximal minor consequently proves generic reduced constant-kernel vanishing in the full coefficient space, as well as in the diagonal-restricted coefficient family containing the witness.

The witness itself is not asserted to be balanced. Any previously established nonempty balanced open in the full coefficient space intersects this new nonempty constant-kernel open, since that coefficient space is irreducible. No intersection of the balanced locus with the special power family, or with the fixed coefficient (13), is needed for this promotion.

The proved conclusion is the absence of a constant reduced kernel of the full actual pencil. It does not remove polynomial kernels of positive coefficient degree, determine generic corank, or establish RC. Those retain their separate compatibility conditions.
