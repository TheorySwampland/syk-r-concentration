# Corrected Schur operator at the one-site Gaudin boundary

Date: 2026-10-28. Status: the complete reduction, explicit pole-kernel graph, and first corrected normal below are proved. The remaining determinant coefficient is not shown nonzero. The original determinant constant and RC remain unresolved.

The unit entry was reread in full. This continues the frozen [hierarchy determinant note](gaudin-hierarchy-determinant.md), retaining its exact one-site pencil. The reciprocal and fusion collision notes were consulted to keep this reduction separate from their multi-cluster Schur hierarchy. No finite matrix instance or numerical rank calculation is used.

## A proved ambient inverse

Use the old algebra $T'=T_m$, $m=3p-2$, $p\ge2$, and suppress primes on $L,f$ and the old primitive projectors. Put

$$
U=P_p(T'),\quad V=P_{p-1}(T'),\quad
E=T'_{p-1},\quad F=T'_{p-2},\quad D=T'_{2p}.
$$

Let

$$
G=\pi_{p-1}(W^{p-1}),\quad H=\pi_p(W^p),\quad
Q=\pi_{p-1}f(W^p),\quad B_0=-\frac Q{p+1}.
$$

All coefficients use the same old-site weight vector. The inherited [forced-kernel theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-forced-kernel.md) gives

$$
\boxed{I=M_{LG}:E\xrightarrow{\sim}T'_{2p-1}}
\tag{1}
$$

on a nonempty generic old-weight open. Its multiplier degree is $p$, its primitive degree is $p-1$, and its residual raising exponent is $p$. The source degree $p-1$ is below that exponent, so the forced kernel is zero. Source and target dimensions agree.

Extend $R=I^{-1}M_G:T'_p\to E$. Then $RL=1_E$, so $\mathscr A=1-LR$ is the projection onto $\operatorname{Ann}_p(G)$ along $LE$. Therefore

$$
\boxed{\mathscr A|_U:U\xrightarrow{\sim}\operatorname{Ann}_p(G).}
\tag{2}
$$

This follows from the ordinary Lefschetz decomposition $T'_p=U\oplus LE$. It does not require the primitive restriction of $M_G$ to be injective. With $\nu=\binom{3p-2}{p-2}$, one has $\dim U=2\nu$, $\dim F=\dim D=\nu$, and $\dim V=d-2\nu$, where $d=\binom{3p-1}{p-1}$.

## Exact pole-kernel graph

Adjoin the final site $z$ and put $q=z-L/p$. The original primitive source is $U\oplus qV$. The leading coefficient of the normalized family is multiplication by $qG$, whose kernel is exactly

$$
\boxed{
\ker(M_{qG}|_{P_p(T_{m+1})})
=
\left\{
w-\frac12\left(z+\frac Lp\right)fw:
w\in\operatorname{Ann}_p(G),\
f^2w=0,\
L^2Gfw=0
\right\}.}
\tag{3}
$$

This parametrization is injective. Indeed $f^2w=0$ gives $fw\in V$ and

$$
f_{\rm total}\left[\left(z+\frac Lp\right)fw\right]=2fw,
$$

so the displayed vector is primitive. Since $Gw=0$ and $q(z+L/p)=-L^2/p^2$, its actual product is

$$
qG\left[w-\frac12\left(z+\frac Lp\right)fw\right]
=\frac1{2p^2}L^2Gfw.
\tag{4}
$$

Conversely, a killed primitive vector $u+qv$, $u\in U$, $v\in V$, obeys

$$
Gu=\frac2pLGv,\qquad L^2Gv=0
$$

by its two site coefficients. Thus $w=u-2Lv/p$ lies in $\operatorname{Ann}_p(G)$, satisfies $fw=-2v$ and $f^2w=0$, and recovers (3). Its $z$ coefficient recovers $fw$, and then its old coefficient recovers $w$, proving injectivity.

Equivalently, in the $u$ coordinate of (2),

$$
\boxed{
\ker M_{qG}\cong\{u\in U:Ru\in V,\ LGu=0\},
\qquad v=\frac p2Ru.}
\tag{5}
$$

Both joint conditions are retained. Their generic joint dimension is not determined here.

## Full normalized pencil

Let $\rho=p^2/(p+1)$ and $\epsilon=(\rho a_N)^{-1}$. Multiplying the original coefficient by $\epsilon$ gives exactly

$$
\widetilde h_\epsilon=qG+\epsilon(H+qB_0).
\tag{6}
$$

After the fixed target row operation in the preceding note, its actual product on $u+qv$ has rows

$$
\begin{aligned}
y_D&=\epsilon Hu-\frac1{p^2}L^2(G+\epsilon B_0)v,\\
y_E&=(G+\epsilon B_0)u+
\left(\epsilon H-\frac2pL(G+\epsilon B_0)\right)v.
\end{aligned}
\tag{7}
$$

Apply (1) to the second row. Define

$$
R_0=I^{-1}M_{B_0}|_U,\quad
S=I^{-1}M_H|_E,\quad
D_0=I^{-1}M_{LB_0}|_E,\quad
Z=S-\frac2pD_0.
$$

Then

$$
I^{-1}y_E=(R+\epsilon R_0)u-\frac2pv+\epsilon Zv.
\tag{8}
$$

Let $\Pi:E\to V$ be ordinary primitive projection and $C:E\to F$ the fixed map with $1-\Pi=LC$. Explicitly $C=(fL|_F)^{-1}f|_E$. The primitive row of (8) is

$$
\Pi(R+\epsilon R_0)u+
\left(-\frac2p1_V+\epsilon\Pi Z|_V\right)v.
$$

Its coefficient of $v$ is invertible as a power series, with constant term $-2/p$. Its exact vanishing therefore determines the source correction

$$
\boxed{
v=V_\epsilon u
=\frac p2\left(1_V-\frac{p\epsilon}{2}\Pi Z|_V\right)^{-1}
\Pi(R+\epsilon R_0)u.}
\tag{9}
$$

The inverse is justified by its explicit constant term, independently of the unknown critical determinant.

## Complete reduced square

Put $K=M_{L^2G}:E\to D$ and $K_0=M_{L^2B_0}:E\to D$. Substitution of (9) into the remaining rows gives the exact square

$$
\boxed{
\begin{aligned}
\mathcal S(\epsilon):U&\longrightarrow F\oplus D,\\
u&\longmapsto
\left(
C[(R+\epsilon R_0)u+\epsilon ZV_\epsilon u],\
\epsilon Hu-\frac1{p^2}(K+\epsilon K_0)V_\epsilon u
\right).
\end{aligned}}
\tag{10}
$$

Its dimension is $2\nu$. The original normalized square is equivalent over the old-weight rational field and $\mathbb C[[\epsilon]]$ to its invertible $V$ block plus (10). All operations are units at $\epsilon=0$.

Its leading coefficient is

$$
\boxed{\mathcal S_0u=
\left(CRu,-\frac1{2p}K\Pi Ru\right).}
\tag{11}
$$

Subtracting $L^3G/(2p)$ times its first row from its second changes (11) to

$$
\left(CRu,-\frac1{2p}LGu\right),
\tag{12}
$$

because $K\Pi Ru=LGu-L^3GCRu$. Thus (11) has exactly the kernel (5). Equation (12) is a row equivalence; it does not claim that either row has maximal rank.

## First corrected normal

Expanding (9) gives

$$
V_\epsilon=V_0+\epsilon V_1+O(\epsilon^2),\qquad
\boxed{
V_0=\frac p2\Pi R,\quad
V_1=\frac p2\Pi R_0+\frac{p^2}{4}\Pi Z\Pi R.}
\tag{13}
$$

The first coefficient of the reduced square is therefore

$$
\boxed{
\mathcal S_1u=
\left(
C(R_0u+ZV_0u),\
Hu-\frac1{p^2}(KV_1u+K_0V_0u)
\right).}
\tag{14}
$$

The actual first normal is the class of (14) in $\operatorname{coker}\mathcal S_0$, restricted to $\ker\mathcal S_0$. The term $KV_1u$ is part of this actual normal: it is forced by eliminating the primitive row. Replacing the source by its limiting coupling path drops that term.

Equations (9)--(10) retain every higher correction as well. They are a finite rational expression for the entire corrected pencil, rather than just a first-order ansatz.

## Remaining determinant coefficient

The inherited determinant formula and $\kappa(3p-2)=d-\nu$ give, up to the fixed basis sign,

$$
\det M_{\widetilde h_\epsilon}
=c_p\rho^{-(d-\nu)}\Delta(a_1,\ldots,a_m)^\kappa
\epsilon^\nu\prod_{i=1}^m(1-\rho a_i\epsilon)^\kappa.
$$

The operations leading to (10) have nonzero determinant at zero. Consequently

$$
\boxed{
\det\mathcal S(\epsilon)
=c_p\Delta(a_1,\ldots,a_m)^\kappa\epsilon^\nu u(\epsilon),
\qquad u(0)\ne0.}
\tag{15}
$$

The unit includes the displayed site factors, the inverse (1), and the invertible block in (9). Thus its order-$\nu$ coefficient is exactly the original remaining nonvanishing question, now on a square of size $2\nu$ with all corrections explicit.

If the generic nullity of (11) is $\nu$, that coefficient is nonzero precisely when (14) induces an isomorphism from its kernel to its cokernel. Neither this nullity statement nor that normal isomorphism has been proved. If the nullity is smaller, higher corrected terms can be needed because (15) still forces total order $\nu$. No recurrence to $c_{p-1}$ is asserted.

The completed gain is the exact annihilator parametrization (3), elimination of the entire $V$ block by justified inverses, and the corrected square (10) with its literal normal (14). The joint conditions in (3) and the order-$\nu$ coefficient in (15) remain the full-gap obligation.
