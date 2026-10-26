# Deleted-pair mixed pencil and general-sum reduction

Date: 2026-10-27. Author: Lacia research team.

Status: for every odd $q\ge19$, a nonempty diagonal-even and full-odd coefficient open forces the leading term of every full raw degree-one kernel to be vector-Koszul. The proof retains all odd infinity types and one actual odd coefficient. It uses the newly proved three-image infinity theorem and an elementary sparse-matrix incidence estimate. The remaining forced vector-Koszul branch, and hence full degree-one kernel vanishing and RC, are not settled here.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Statement

Let $q=2s+3$, $n=3s+3$, and

$$
W=\bigoplus_{j=1}^n\langle e_j,f_j\rangle,
\qquad z_j=e_jf_j,\qquad L=\sum_jz_j,\qquad D=L^s.
$$

Put

$$
B=\Lambda^{2s}W/\mathbb CD,
\qquad M=(D:\Lambda^{2s+3}W\longrightarrow\Lambda^{4s+3}W)^{-1},
$$

and retain the actual pencil

$$
T_{\tau,v}=(\tau\beta-v\alpha)M(\tau\beta-v\alpha).
\tag{1}
$$

The infinity space and its forced subspace are

$$
\mathcal I_\alpha=
\{u_1\in W^*\otimes B:(v\alpha)M(v\alpha)u_1(v)=0\},
\qquad
\kappa(\xi)(v)=v\xi,\quad \xi\in\Lambda^{2s-1}W.
\tag{2}
$$

The map $\kappa$ is injective after the scalar quotient: if $v\xi=c(v)D$, multiplication by $v$ and Lefschetz injection of $v\mapsto vD$ give $c(v)=0$, then $\xi=0$.

**Theorem.** For $s\ge8$, there is a nonempty diagonal coefficient open for real $\alpha\in(T_n)_{s+1}$ and, for each such coefficient, a nonempty open of actual $\beta\in\Lambda^{2s+3}W$ such that

$$
\boxed{
u(\tau,v)=\tau u_0+u_1(v),\qquad
T_{\tau,v}u=0
\quad\Longrightarrow\quad
u_1(v)=v\xi\text{ for a unique }\xi\in\Lambda^{2s-1}W.
}
\tag{3}
$$

No assumption that $u_1$ is paired or lies in one infinity type is made. The conclusion is a mixed-equation reduction on the diagonal coefficient family, not a claim that the remaining forced branch extends or vanishes.

## Deleted inside value

Fix an index $j$ and let

$$
V=W_{\widehat j}=\bigoplus_{i\ne j}\langle e_i,f_i\rangle,
\qquad N=\dim V=6s+4,
\qquad \ell=L|_V,\quad d=\ell^s.
$$

There are $n'=3s+2$ pair indices in $V$. Set

$$
X_j=\Lambda^{2s}V/\mathbb Cd.
$$

Take a real diagonal $\alpha$ in the established singleton-injection open. The one-pair tests in the [actual infinity reduction](20261027-diagonal-linear-infinity-intersection.md#one-pair-test) imply that, for $v=xe_j+yf_j$, every $u_1\in\mathcal I_\alpha$ has the unique local form

$$
u_1(v)=F_j(x,y)+z_jG_j(x,y)+vH_j,
\tag{4}
$$

before the scalar quotient, where $F_j,G_j$ are linear in $x,y$ with coefficients in $\Lambda^{2s}V$ and $\Lambda^{2s-2}V$, respectively, while $H_j\in\Lambda^{2s-1}V$ is constant. The absence of a traceless endomorphism in the singleton-at-$j$ source gives precisely the last term $vH_j$.

Changing the representative by a linear multiple of $D=d+sz_j\ell^{s-1}$ changes $F_j$ by the corresponding multiple of $d$. Thus

$$
\delta_j(u_1)=[F_j]\in\langle x,y\rangle\otimes X_j
\tag{5}
$$

is well-defined. This map takes the pair-trivial inside value and deletes $z_j$; it does not discard arbitrary nonpaired coefficients elsewhere.

The joint map has exactly the forced kernel:

$$
\boxed{
\ker\left[\delta:\mathcal I_\alpha\longrightarrow
\bigoplus_j\langle x_j,y_j\rangle\otimes X_j\right]
=\kappa(\Lambda^{2s-1}W).
}
\tag{6}
$$

Every forced family has zero deletion: its pair-trivial inside part is divisible by $z_j$. Conversely, use the product-group decomposition of the actual infinity space. For a type $V_J$ with $|J|=1$, the [single-pair deletion quotient](20261027-single-pair-linear-infinity-reconstruction.md#deletion-quotient) gives exactly this assertion.

For $|J|\ge3$, write its inside source coefficients as $F_i$ for $i\in J$, following the [actual-image intersection](20261027-diagonal-linear-infinity-intersection.md#common-primitive-space). Zero deletion implies $F_i=z_iw_i$. The actual infinity equation gives equality of their primitive images. The common forced map $w\mapsto C_i(z_iw)$ is independent of $i$ and injective, so all $w_i$ agree. Subtract the resulting vector-Koszul family. Every inside value is now zero, and the established zero-inside argument kills all outside values. Since the deletion maps respect the product-group types, this proves (6) for arbitrary sums. A possibly nonzero paired primitive kernel is retained; its deletion is injective by the single-pair theorem.

## Actual local skew pencil

Write

$$
\alpha=\alpha_j+z_j\alpha'_j,
\qquad
\beta=\beta_j^{(0)}+e_jP_j+f_jQ_j+z_j\beta_j^{(2)},
\tag{7}
$$

where $\alpha_j,P_j,Q_j\in\Lambda^{2s+2}V$, with $\alpha_j$ diagonal. The two even forms $P_j,Q_j$ are components of the same actual $\beta$.

Define the central inverse on $V$ by

$$
M_j=(d:\Lambda^{2s+2}V\longrightarrow\Lambda^{4s+2}V)^{-1}.
$$

For an even coefficient $R\in\Lambda^{2s+2}V$, define

$$
\boxed{
K_R(F)=R M_j(\alpha_jF)-\alpha_j M_j(RF)
\in\Lambda^{4s+4}V.
}
\tag{8}
$$

One has $K_R(d)=0$ and $dK_R(F)=0$, so (8) is a map $X_j\to X_j^*$ under top exterior pairing. It is skew: self-transposition of the central inverse gives

$$
\operatorname{top}(F'K_R(F))
=-\operatorname{top}(FK_R(F')).
\tag{9}
$$

The mixed coefficient of the full pencil is

$$
B_{\beta,v}(u)=\beta M(v\alpha u)+(v\alpha)M(\beta u).
$$

Restrict $v=xe_j+yf_j$ and use (4). In the component with exterior factor $z_j$ and local representation $\operatorname{Sym}^2\langle e_j,f_j\rangle$, direct multiplication gives

$$
\boxed{
B_{\beta,v}(u_1(v))
\longmapsto
z_jK_{yP_j-xQ_j}(F_j(x,y)).
}
\tag{10}
$$

Indeed, for the pair-trivial term $F=F_j(x,y)$,

$$
\begin{aligned}
\beta M(v\alpha F)
&=z_j(yP_j-xQ_j)M_j(\alpha_jF),\\
(v\alpha)M(\beta F)
&=z_j\alpha_j\bigl(xM_j(Q_jF)-yM_j(P_jF)\bigr).
\end{aligned}
$$

The $z_jG_j$ term is killed before the middle inverse. The $vH_j$ term has trivial local product-group type, and the other components of $\beta$ have trivial type at $j$; neither can contribute to this local symmetric-square component. This is a projection of the actual sum, not a separation assumed for different infinity types.

The full mixed equation is $C_vu_0=B_{\beta,v}u_1(v)$, where $C_v=(v\alpha)M(v\alpha)$. The map $u_0\mapsto C_vu_0$ is product-group equivariant, and its source has only trivial or standard representations at each pair. Its local symmetric-square component is zero. Writing $F_j=xF_e+yF_f$, equation (10) therefore gives

$$
\boxed{
K_{Q_j}F_e=0,\qquad
K_{P_j}F_f=0,\qquad
K_{P_j}F_e=K_{Q_j}F_f.
}
\tag{11}
$$

These are exactly the degree-one kernel equations for the constrained skew pencil $K_{yP_j-xQ_j}$.

The coefficient dependence in (8) factors through

$$
R\in\Lambda^{2s+2}V/(d\Lambda^2V+\mathbb C\alpha_j).
\tag{12}
$$

For $R=d\eta$, both terms are $\eta\alpha_jF$; for $R=\alpha_j$ they agree by definition. Thus the local reduction retains the removed directions of the actual global odd coefficient.

## Remaining low-singleton source

Impose also the [three-image infinity open](20261027-three-image-linear-infinity-intersection.md). Every odd type of size at least five is then forced and has zero deletion. Only types of size one and three contribute to (5). Consequently

$$
\boxed{
\delta_j(\mathcal I_\alpha)
\subseteq\langle x,y\rangle\otimes\mathcal A_j,
\qquad
\mathcal A_j=\mathcal A_0\oplus\mathcal A_2,
}
\tag{13}
$$

where $\mathcal A_0=(T_{n'})_s/\mathbb C\ell^s$ is paired and

$$
\mathcal A_2=
\bigoplus_{|I|=2}
\left(\bigotimes_{i\in I}\langle e_i,f_i\rangle\right)
\otimes(T_{[n']\setminus I})_{s-1}
$$

is the sum of exactly two-singleton sectors in $\Lambda^{2s}V$. These are fixed source spaces. In particular, no generic vanishing of the paired primitive kernel has been assumed.

We now prove degree-one injection of the pencil (11) on $\mathcal A_j$ for $s\ge8$.

## Two coefficient spaces

Within the local even coefficient space, choose

$$
\begin{aligned}
\mathcal C_0&=\{R:\text{every monomial has }2s+2\text{ singletons and no full pair}\},\\
\mathcal C_1&=\{R:\text{every monomial has }2s\text{ singletons and one full pair}\}.
\end{aligned}
\tag{14}
$$

Let $\mathcal H$ be the part of $\Lambda^{4s+4}V$ with exactly $2s$ singleton pairs. Its remaining $s+2$ pairs are all full. Degree counting gives

$$
K_{R_0}(\mathcal A_0)=0,\qquad
K_{R_0}(\mathcal A_2)\subset\mathcal H,\qquad
K_{R_1}(\mathcal A_0)\subset\mathcal H
\quad(R_0\in\mathcal C_0,\ R_1\in\mathcal C_1).
\tag{15}
$$

For the middle inclusion, a nonzero product requires the two source singleton indices to belong to the coefficient singleton set with opposite orientations. Otherwise the output would have more than $2s$ singleton pairs, or would repeat an exterior generator. The middle inverse preserves singleton patterns, so this applies to both terms of (8).

Consider one actual joint map

$$
\boxed{
\Psi_{R_0,R_1}:\mathcal A_2\oplus\mathcal A_0\longrightarrow\mathcal H,
\qquad (a,b)\longmapsto K_{R_0}(a)+K_{R_1}(b).
}
\tag{16}
$$

Its two coefficient slots will be the two members of the local pencil, rather than independent replacements for the two terms of one $K_R$.

## Universal detector

Index the output blocks by singleton sets $T$ of size $2s$. Put $U=T^c$, so $|U|=s+2$. Each block has $2^{2s}$ singleton orientations and one top-paired output for each orientation.

For a paired source $b$, write $t=M_j(\alpha_jb)$ and define $B_U\in(T_U)_1$ by $\ell_U^sB_U=\alpha_j|_U$. The scalar output for $R_1=h_Tc$, $c\in(T_U)_1$, is, up to its fixed orientation sign,

$$
\operatorname{top}_{T_U}c\bigl(t|_U-B_Ub|_U\bigr).
\tag{17}
$$

For generic diagonal $\alpha_j$, the combined map $b\mapsto(t|_U-B_Ub|_U)_U$ is injective modulo $\mathbb C\ell^s$. This is exactly the fixed deleted-pair descent on $3s+2$ variables from the [paired mixed-separation theorem](20261027-paired-mixed-separation.md#descent-on-each-deleted-pair): it is injective at a distinct nonzero power coefficient, hence on a nonempty diagonal rank open.

For a two-singleton source with index set $I$, let $Z=[n']\setminus I$, and write the source as $h_Iw$, where $w\in(T_Z)_{s-1}$. Define

$$
b_I=(\ell_Z^s:(T_Z)_s\longrightarrow(T_Z)_{2s})^{-1}
(\alpha_j|_Z\,w).
\tag{18}
$$

Here $|Z|=3s$, so the inverse is central. For an output set $T$ disjoint from $I$, the relevant all-singleton coefficient has support $T\cup I$ and opposite orientations on $I$. Put $U_0=[n']\setminus(T\cup I)$, of size $s$. Its scalar output is, up to a fixed sign,

$$
\boxed{
a_{I,T}(w)=
\operatorname{top}_{T_{U_0}}
\left(b_I|_{U_0}-B_{I\cup U_0}|_{U_0}\,w|_{U_0}\right).
}
\tag{19}
$$

The first term comes from coefficient multiplication by $M_j(\alpha_jh_Iw)=h_Ib_I$. For the second, use the central inverse on the output singleton complement $I\cup U_0$, and move it across top pairing as in (17). The paired factors $z_I$ are already full, leaving exactly the restriction displayed in (19).

For each fixed $I$, the combined map $w\mapsto(a_{I,T}(w))_T$ is generically injective. To give a uniform witness, specialize

$$
\alpha_j=A^{s+1},\qquad A=\sum_{h\in Z}\lambda_hz_h,
\qquad \lambda_h\ne0,
$$

with the two weights on $I$ set to zero. Then $\alpha_j|_{I\cup U_0}=0$: only $s$ nonzero pair variables remain there, fewer than its degree $s+1$. Hence the second term of (19) is zero. As $U_0$ ranges over all $s$-subsets of $Z$, the first terms recover every coefficient of $b_I$. Finally, $w\mapsto A^{s+1}w$ is injective on $(T_Z)_{s-1}$ by Boolean Lefschetz, since $2(s-1)+(s+1)=3s-1\le|Z|$. Thus $w=0$.

This proves a nonempty rank open for each $I$, uniformly in all four singleton orientations. Intersect these finitely many opens with the paired detector open. For a fixed resulting diagonal $\alpha_j$, define the block detector $\mathcal D_T(a,b)$ to consist of

* all four orientation values (19) for every $I\subset U$ of size two;
* the $s+2$ coefficients of the paired defect in (17).

The combined detector $\mathcal D=\bigoplus_T\mathcal D_T$ is injective on $\mathcal A_2\oplus\mathcal A_0$. Each block has dimension

$$
d_*=4\binom{s+2}{2}+(s+2)=(s+2)(2s+3).
\tag{20}
$$

## Sparse incidence estimate

Fix a nonzero source $w=(a,b)$ in (16), and let $c(w)$ be the rank of its coefficient-evaluation map $(R_0,R_1)\mapsto\Psi_{R_0,R_1}(w)$. If $\mathcal D_T(w)\ne0$, every one of the $2^{2s}$ output orientation rows indexed by $T$ is nonzero.

Indeed, a nonzero paired defect is seen by some coefficient $h_Tz_h$ separately for every orientation of $h_T$. A nonzero two-singleton detector is seen by the all-singleton coefficient on $T\cup I$, with the prescribed opposite source orientations on $I$ and arbitrary output orientations on $T$. In a fixed row and coefficient column, the set $I$ and its orientation are determined, so these entries do not cancel.

Each coefficient column from $\mathcal C_1$ meets only one output row. Each column from $\mathcal C_0$, with singleton support of size $2s+2$, meets at most

$$
\Delta=\binom{2s+2}{2}
\tag{21}
$$

rows, one for each possible two-singleton input support inside that coefficient support. A column basis of a matrix must cover every nonzero row. Therefore a matrix with column support at most $\Delta$ has rank at least its number of nonzero rows divided by $\Delta$. In the present actual coefficient matrix this gives

$$
c(w)\ge\frac{2^{2s}}\Delta
\#\{T:\mathcal D_T(w)\ne0\}.
\tag{22}
$$

Since $\mathcal D$ is a linear injection, the projective locus $c(w)\le r$ lies in the inverse image of a finite union of detector coordinate spaces with at most $\lfloor r\Delta/2^{2s}\rfloor$ nonzero blocks. Its dimension is at most

$$
\boxed{
d_*\left\lfloor\frac{r\Delta}{2^{2s}}\right\rfloor-1
\le\theta_s r-1,
\qquad
\theta_s=
\frac{(s+1)(s+2)(2s+1)(2s+3)}{4^s}.
}
\tag{23}
$$

For a fixed projective source of evaluation rank $r$, vanishing of (16) imposes exactly $r$ linear conditions on its actual coefficient pair. Thus $\theta_s\le1$ makes every bad-coefficient incidence have dimension strictly smaller than the coefficient space. Finite rank stratification and projection over the projective source prove generic injection of (16).

The elementary inequality

$$
4^s>(s+1)(s+2)(2s+1)(2s+3)
\qquad(s\ge8)
\tag{24}
$$

holds uniformly. It holds at the initial integer $s=8$, and the ratio of successive right sides is

$$
\frac{(s+3)(2s+5)}{(s+1)(2s+1)}<4
\qquad(s\ge8),
$$

whereas the left side grows by exactly four. This is only an inequality between the symbolic dimension bounds, not a finite exterior rank test.

## Pencil injection

Choose $R_0\in\mathcal C_0$ and $R_1\in\mathcal C_1$ for which (16) is injective, and set $P_j=R_0$, $Q_j=R_1$. Suppose $F_e,F_f\in\mathcal A_0\oplus\mathcal A_2$ satisfy (11).

The equation $K_{R_0}F_f=0$, together with (15) and injection of (16) on $\mathcal A_2$, makes $F_f$ paired. The cross equation becomes

$$
K_{R_0}(F_e^{[2]})-K_{R_1}(F_f)=0,
$$

where $F_e^{[2]}$ is the two-singleton part of $F_e$. Injection of (16) gives $F_e^{[2]}=F_f=0$. The remaining equation is $K_{R_1}F_e=0$ with $F_e$ paired, and the other restriction of (16) gives $F_e=0$. Hence

$$
\boxed{
K_{yP_j-xQ_j}(xF_e+yF_f)=0,
\quad F_e,F_f\in\mathcal A_j
\quad\Longrightarrow\quad F_e=F_f=0.
}
\tag{25}
$$

This is injection of one fixed coefficient matrix on the fixed source $\mathcal A_j^{\oplus2}$. Its entries are polynomial in the actual pair $(P_j,Q_j)$, so (25) holds on a nonempty open of the full local coefficient-pair space. The restricted shapes in (14) were used only to construct this open.

## One global coefficient

The detector conditions used above define nonempty opens in the diagonal space for $\alpha_j$. Restriction of the global diagonal coefficient to any deleted pair is surjective. Intersect their pullbacks for all $j$ with the singleton-injection and three-image opens. Choose a real $\alpha$ in the resulting nonempty open.

For this fixed coefficient, the good local pair condition (25) pulls back to a nonempty open in the full global odd coefficient space: the map $\beta\mapsto(P_j,Q_j)$ in (7) is surjective for each fixed $j$. The finitely many pullback opens intersect in that same irreducible coefficient space. Choose one actual $\beta$ in the intersection.

The local pairs for different $j$ have not been prescribed independently. They are restrictions of this single $\beta$; open-set intersection supplies simultaneous validity of their rank conditions.

For a full degree-one kernel, its infinity equation puts $u_1$ in $\mathcal I_\alpha$. Equation (13) places every deleted value in the low-singleton source of (25). The actual mixed equation gives (11), so (25) makes every $\delta_j(u_1)$ zero. Equation (6) then gives $u_1=\kappa(\xi)$, proving (3).

## Surviving forced normal equation

For the surviving form $u(\tau,v)=\tau u_0+v\xi$, set

$$
a=\alpha u_0+\beta\xi\in\Lambda^{4s+2}W,
\qquad b=M(\beta u_0)\in\Lambda^{2s+3}W.
$$

Direct expansion of the same actual pencil gives

$$
M\bigl((\tau\beta-v\alpha)u\bigr)
=\tau^2b-\tau M(va).
$$

Consequently its full kernel equation is exactly

$$
\boxed{
\beta b=0,\qquad
\beta M(va)+(v\alpha)b=0\ \text{for every }v,\qquad
(v\alpha)M(va)=0\ \text{for every }v.
}
\tag{26}
$$

All occurrences of $\beta$ in these equations are the same coefficient. Ordinary injection of $\beta$ in degree $q-4$ only removes the evident subbranch $u_0=0$, $\beta\xi=0$; it does not eliminate (26).

Intersect the diagonal coefficient opens above with the previously established [constant-kernel open](20261027-diagonal-mixed-constant-kernel.md#promotion-and-scope). On that intersection, projection of the remaining solution space to $\xi$ is injective. Two solutions with the same $\xi$ differ by $\tau u_0$ for a constant reduced kernel vector, which must be zero. This is a uniqueness statement for the remaining lift $u_0$, not an assertion that the forced normal solution space vanishes.

## Scope

The result is a uniform general-sum mixed reduction for every odd $q\ge19$. It controls the collisions between the remaining one- and three-singleton infinity types through one actual local skew pencil, rather than treating those types as independent equations. The paired primitive kernel is retained throughout and detected by the paired source in (16).

The surviving full unknown has the form $u(\tau,v)=\tau u_0+v\xi$ and still must satisfy the remaining actual coefficient equations. Their forced-branch elimination is separate. The argument does not by itself prove raw degree-one kernel vanishing, promote the reduction to arbitrary non-diagonal $\alpha$, establish the smaller odd range $5\le q\le17$, or establish RC.
