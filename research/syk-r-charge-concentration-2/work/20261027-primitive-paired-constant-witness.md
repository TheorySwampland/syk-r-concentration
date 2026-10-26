# Primitive paired coefficient and compact constant witness

Date: 2026-10-27. Author: Lacia research team.

Status: a same-family witness for constant-kernel vanishing and compact forced-image positivity is proved uniformly for every odd $q\ge5$. The even coefficient is primitive and paired; the odd coefficient is primitive, all-singleton, and in the real rotation-weight $\pm1$ family. The remaining zero-image forced row is retained and is not proved injective.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. This extends the [diagonal singleton theorem](20261027-diagonal-singleton-primitive-injection.md) to a constrained even-coefficient family and supplies a quadratic detector in the odd-coefficient family covered by [compact positivity](compact-orbit-forced-image-positivity-20261027.md).

## Coefficient family

Let $q=2s+3\ge5$, $n=3s+3$, and

$$
W=\bigoplus_{i=1}^n V_i,\qquad
V_i=\langle e_i,f_i\rangle,\qquad
z_i=e_if_i,\qquad L=\sum_i z_i,\qquad D=L^s.
$$

Write $T_I=\mathbb C[z_i:i\in I]/(z_i^2)$, let $\Lambda_I$ be Boolean lowering, and denote its degree-$r$ harmonic space by $\mathcal P_r(T_I)$. The actual even-coefficient space is

$$
\mathcal A=\mathcal P_{s+1}(T_{[n]})\subset P_L^{q-1}W.
\tag{1}
$$

Define the infinitesimal rotation and all-singleton odd space by

$$
\mathsf J=\sum_i(f_i\partial_{e_i}-e_i\partial_{f_i}),\qquad
\mathcal Z=\bigoplus_{|K|=q}\bigotimes_{i\in K}V_i,\qquad
\mathcal Z_{\pm1}=\ker(\mathsf J^2+1)\cap\mathcal Z.
\tag{2}
$$

Every element of $\mathcal Z$ is symplectically primitive. The complex space $\mathcal Z_{\pm1}$ is defined over ordinary real Darboux coordinates: conjugation exchanges its two rotation eigenspaces. Its real locus is a real form and is Zariski dense. A real coefficient in it satisfies $\sigma\beta=\mathsf J\beta$ for compact conjugation $\sigma$.

**Theorem.** There are nonempty real coefficient opens in $\mathcal A$ and $\mathcal Z_{\pm1}$ such that the same actual pair $(\alpha,\beta)$ has both properties:

* The reduced constant kernel of $(\tau\beta-v\alpha)M(\tau\beta-v\alpha)$ is zero.
* Every full forced linear solution $\tau u_0+v\xi$ has primitive image $C_\alpha(u_0)+C_\beta(\xi)=0$.

Here $M=(L^s:\Lambda^qW\to\Lambda^{2q-3}W)^{-1}$. The second assertion does not say that every zero-image pair is a full solution, or that the surviving zero-image row has no solution.

## Harmonic extension

The primitive restriction in (1) still permits the coefficient witnesses used for nonzero-singleton injection. Fix a source singleton set $I$ of size $2a$, where $1\le a\le s$, and put

$$
U=I^c,\quad j=s-a,\quad m=|U|=s+2j+3,\quad
k=j+2,\quad t=a-1.
\tag{3}
$$

The prior singleton theorem proves injection using the neutral coefficient subspace $L_U^t\mathcal P_k(T_U)\subset(T_U)_{s+1}$. Every member of this subspace is the restriction of a global harmonic of the required degree.

For $h\in\mathcal P_k(T_U)$, define

$$
\widetilde h=\sum_{r=0}^{t}c_rL_U^{t-r}h\,L_I^r,\qquad
c_0=1,\qquad
c_{r+1}=-c_r
\frac{(t-r)(m-2k-t+r+1)}{(r+1)(2a-r)}.
\tag{4}
$$

All denominators are nonzero. The Lefschetz identities

$$
\Lambda_U(L_U^b h)=b(m-2k-b+1)L_U^{b-1}h,\qquad
\Lambda_I(L_I^r)=r(2a-r+1)L_I^{r-1}
$$

show that the recursion cancels adjacent terms after applying $\Lambda_U+\Lambda_I$. Hence

$$
\boxed{\widetilde h\in\mathcal A,\qquad
\widetilde h|_{z_I=0}=L_U^{a-1}h.}
\tag{5}
$$

The powers are legitimate: $m-2k=s-1$ and $t=a-1\le s-1$. The lift is real when $h$ is real. It lies in the actual primitive coefficient space.

For each fixed singleton set, use this lift of the previous injection witness. Injection is therefore a nonempty rank-open condition on $\mathcal A$. Intersecting the finitely many opens proves

$$
\boxed{\text{Generic }\alpha\in\mathcal A
\text{ makes }C_\alpha\text{ injective on every nonzero singleton sector.}}
\tag{6}
$$

The opens have real points. No injection on the paired source is asserted.

## Quadratic paired detector

The following assertion is independent of $\alpha$:

$$
\boxed{\beta M\beta:
(T_n)_s/\mathbb CL^s\longrightarrow\Lambda^{4s+6}W
\text{ is injective for generic }\beta\in\mathcal Z_{\pm1}.}
\tag{7}
$$

Write a paired source and the all-singleton coefficient as

$$
u=\sum_{|H|=s}u_Hz_H,\qquad
\beta=\sum_{|K|=q}\beta_K,\qquad
\beta_K\in\bigotimes_{i\in K}V_i.
$$

The complement of $K$ has exactly $s$ indices. The middle inverse preserves its singleton pattern, and $L^s\beta_K=s!\,z_{K^c}\beta_K$. Thus

$$
\boxed{M(\beta u)=\frac1{s!}\sum_{|K|=q}u_{K^c}\beta_K.}
\tag{8}
$$

Fix $T\subset[n]$ of size $s-1$ and distinct $i,j\notin T$. Put

$$
H=T\cup\{i\},\quad H'=T\cup\{j\},\quad
R=[n]\setminus(T\cup\{i,j\}),
$$

so $|R|=2s+2$. Consider the output with empty pairs precisely $T$, singleton pairs precisely $i,j$, and full pairs precisely $R$. In a product of two all-singleton coefficient blocks, this pattern uniquely determines their supports as $R\cup\{j\}$ and $R\cup\{i\}$, up to interchange. Since both blocks have odd degree, (8) gives

$$
\boxed{\operatorname{pr}_{T;i,j}(\beta M\beta\,u)
=\frac{u_{H'}-u_H}{s!}\,\Gamma_{T;i,j}(\beta),}
\tag{9}
$$

where $\Gamma_{T;i,j}$ is the projection of $\beta_{R\cup\{j\}}\beta_{R\cup\{i\}}$ to $V_i\otimes V_j\otimes\mathbb Cz_R$. Fixed exterior orientation signs are absorbed in this tensor. No other source coefficient contributes to this output.

## Nonzero compact edge

Every tensor polynomial $\Gamma_{T;i,j}$ is nonzero on $\mathcal Z_{\pm1}$, including at a real point. Take

$$
x_h=e_h-if_h,\qquad y_h=e_h+if_h,\qquad
\mathsf Jx_h=ix_h,\quad\mathsf Jy_h=-iy_h.
$$

Split $R$ into two sets of equal size $s+1$. Let $h_R$ use $x$ on the first set and $y$ on the second, and let $\overline h_R$ exchange them. Both have total rotation weight zero, and their product is a nonzero multiple of $z_R$. The blocks $a=x_jh_R$ and $b=x_i\overline h_R$ both have rotation weight $+1$. Choose

$$
\beta=a+b+\overline a+\overline b\in\mathcal Z_{\pm1}.
\tag{10}
$$

This coefficient has ordinary real Darboux coordinates. The $x_ix_jz_R$ component of $\Gamma_{T;i,j}(\beta)$ comes from $ab$ and is nonzero. Terms with a conjugate block have a different outer orientation and cannot cancel it.

Nonvanishing of each edge tensor is therefore a nonempty open condition in the same complex linear coefficient space. Their finite intersection has real points. For a coefficient in it, (9) and $\beta M\beta\,u=0$ force $u_{T\cup\{i\}}=u_{T\cup\{j\}}$ for every edge. The graph of $s$-subsets under one-element exchanges is connected, so all $u_H$ are equal. Since $L^s=s!\sum_{|H|=s}z_H$, this is exactly $u\in\mathbb CL^s$, proving (7).

## Constant kernel in the same family

Take real $\alpha\in\mathcal A$ satisfying (6), and real $\beta\in\mathcal Z_{\pm1}$ satisfying (7). A reduced constant kernel vector obeys

$$
(v\alpha)M(v\alpha)u=0\quad(v\in W),\qquad
\beta M\beta\,u=0.
$$

The real diagonal infinity argument from the [mixed constant theorem](20261027-diagonal-mixed-constant-kernel.md) makes $u$ paired. Explicitly, its primitive image lies in the compact-stable actual image $S_\alpha$. Testing each individual Darboux pair makes the corresponding product-group Lie derivatives lie both in $S_\alpha$ and in its orthogonal complement. Definiteness makes these derivatives zero. The primitive image is paired; injection on nonzero singleton sectors then makes the source paired.

Equation (7) now gives

$$
\boxed{\ker_{\rm const}T_{\tau,v}=0
\quad\text{for this same primitive-paired }\alpha
\text{ and compact all-singleton }\beta.}
\tag{11}
$$

Only the infinity and quadratic equations were needed. This proof does not attempt to recover the missing scalar direction of the primitive mixed detector.

## Forced primitive image

For a full forced solution $u(\tau,v)=\tau u_0+v\xi$, write

$$
a=\alpha u_0+\beta\xi=Dc+L^{s-1}p,\qquad b=M(\beta u_0).
$$

The full equations imply $\alpha\rho(\mathfrak{sp})p=\beta\rho(\mathfrak{sp})p=0$. Here $\alpha$ lies in the single summand $P_L^{q-1}$ and is fixed by compact conjugation; $\beta\in P_L^q$ satisfies $\sigma\beta=\mathsf J\beta$. The [compact actual-image theorem](compact-orbit-forced-image-positivity-20261027.md#actual-image-theorem), including its even-coefficient version, gives

$$
\boxed{p=C_\alpha(u_0)+C_\beta(\xi)=0.}
\tag{12}
$$

The remaining full forced equations are exactly

$$
\boxed{\alpha u_0+\beta\xi=Dc,\qquad
\beta u_0=Db,\qquad
\beta b=0,\qquad
\alpha b=\beta c.}
\tag{13}
$$

The compact argument uses the actual image; it does not assert vanishing of the orbit-annihilator intersection on all primitives. Equations (11) and (12) hold simultaneously inside the same coefficient spaces (1) and (2).

Projection of the solution space of (13) to $\xi$ is injective: two solutions with the same $\xi$ differ by a reduced constant kernel vector. This is uniqueness of $u_0$, not existence or vanishing.

## Auxiliary normal detector

For any diagonal $\alpha$, the image $C_\alpha(\Lambda^{2s}W)$ has no component with $2s+2$ singleton pairs, because diagonal multiplication preserves singleton patterns. Thus (12) implies

$$
\operatorname{pr}_{2s+2}C_\beta(\xi)=0.
\tag{14}
$$

Choose any auxiliary positive distinct-weight form $A=\sum_i\lambda_i z_i$. Applying $A^s$ to (14) gives the highest-singleton scalar detector from the [normal cutoff theorem](20261027-singleton-cutoff-normal-incidence.md). It depends on this auxiliary $A$ and the actual $\beta$; the actual $\alpha$ in (1) need not be a power of $A$.

A simultaneous cutoff still requires one-coefficient injection inside $\mathcal Z_{\pm1}$. The [rotation-slice cutoff theorem](20261027-rotation-slice-normal-incidence.md) supplies that restriction separately. Its nonempty coefficient open intersects the edge open above, so constant-kernel vanishing, zero primitive image, and the cutoff restriction can hold for one actual coefficient.

## Remaining row

The result removes the same-family constant-witness gap on the primitive-paired even slice and forces the remaining actual primitive image to vanish there. It does not prove injection of (13), or transfer constant-kernel vanishing to the positive-power even slice, whose nonpaired primitive multiplication kernel remains present.

All assertions concern the displayed constrained coefficient family. No generic-kernel inclusion is promoted to arbitrary even coefficients through a jump of primitive multiplication rank. Full forced-kernel vanishing and RC remain open.
