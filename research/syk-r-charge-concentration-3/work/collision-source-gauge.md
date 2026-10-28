# A finite actual source gauge for the coupled collision family

Date: 2026-10-28. Status: the all-order source formulas and the exact coefficient-map conjugation below are proved by operator identities. They do not assert that the displayed source section is killed by the collision map. Independent review is pending.

The exponential coupled graph has an exact finite gauge respecting the actual even and odd source spaces. After diagonal scaling of every site along the genuine mixed affine curve, the even source needs only one global height-three correction and the odd source only two primitive corrections. All even correction fields lie in the same two-dimensional D-field span. This supplies an explicit generating input for the [Möbius resolvent calculation](mobius-collision-resolvent.md), while retaining the remaining obligation to cancel all four actual rows.

The complete third-normal repair and its finite intrinsic moment target remain frozen in [the preceding coupled-family note](coupled-moment-third-repair.md). No new higher-normal rank gain or exact collision kernel is claimed here.

## Actual mixed curve and diagonal gauge

Retain $|C|=q$, $|D|=2q$, $q\ge5$, and the actual nonzero base weights

$$
c=\frac q{q+2},\qquad d=-\frac2{q+2},\qquad
\alpha=c^{-1},\quad\beta=d^{-1}.
$$

Let v and w be the same centered C and D directions used in the collision calculation. Set

$$
W_0=cX+dY,\qquad W(t)=W_0+t(Z_v+Z_w),
$$

and let $\mathcal D_t$ be the Boolean algebra automorphism scaling each C site by $1+t\alpha v_i$ and each D site by $1+t\beta w_i$. Thus

$$
\mathcal D_tW_0=W(t),\qquad
\mathcal D_t^{-1}f\mathcal D_t=f_t=f+tF_U,
\qquad F_U=\alpha F_C+\beta F_D.
\tag{1}
$$

All factors are units as formal series at zero. Equation (1) is exact, not a Taylor approximation.

Choose $c_0=1$, $F_Cc_1=c_0$, $F_Cc_2=c_1$, with $c_l\in P_l(T_C)$. For

$$
z\in P_q(T_D)\cap\ker F_D^3,
$$

put

$$
d_1=F_Dz,\qquad d_0=F_D^2z,\qquad
\zeta_l=c_lF_D^lz\quad(0\le l\le2).
\tag{2}
$$

Every even source in the actual bottom-zero graph is a linear combination of $X\zeta_l$ and $Y\zeta_l$. Every odd source is a linear combination of the $\zeta_l$. This follows directly from the middle and one-step highest source formulas: at total primitive index q their even string has degree one and their odd string has degree zero. The actual scalar graph coefficients are retained, rather than chosen freely in the argument below.

## A two-field identity at the D bottom

Write $M_D=f_{w^2}$ and $H_w=\sum_{i\in D}w_i(1-2z_if_i)$. The top primitive identity $H_wz=-L_DF_Dz$ and the commutators

$$
[F_D^2,H_w]=-4M_DF_D,\qquad
[F_D^2,L_D]=2H_wF_D-2M_D
$$

give, using $F_D^3z=0$,

$$
H_wd_0-4M_Dd_1=-2H_wd_0+2M_Dd_1.
$$

Therefore

$$
\boxed{H_wd_0=2M_Dd_1.}
\tag{3}
$$

Applying $F_D$ to (3), and using $[F_D,H_w]=-2M_D$, gives $M_Dd_0=0$. Consequently both fields

$$
d_0,\qquad s_1=M_Dd_1
\tag{4}
$$

are killed by $f_D$ and $F_D$. Their diagonal gauges are therefore still ordinary primitive:

$$
f\mathcal D_td_0=f\mathcal D_ts_1=0.
\tag{5}
$$

The three-field span used in the earlier third-normal proof was valid but redundant; equation (3) reduces it to the two-field span (4). No change to that frozen proof is needed.

## Exact height truncation

The primary contractions on the fields (2) satisfy

$$
F_U^3\zeta_l=0,\qquad
F_U^2\zeta_l=\gamma_l d_0,
\qquad
(\gamma_0,\gamma_1,\gamma_2)=(\beta^2,2\alpha\beta,\alpha^2).
\tag{6}
$$

For example, in a surviving term of the square the C lowering must occur exactly l times; every other distribution either kills $c_l$ or produces $F_D^3z$. Since every $\zeta_l$ is ordinary primitive, (1) and (6) give

$$
f^k\mathcal D_t\zeta_l=t^k\mathcal D_tF_U^k\zeta_l,
\qquad f^3\mathcal D_t\zeta_l=0.
\tag{7}
$$

For any weighted lowering A and unweighted block raising Z, the current-algebra commutators imply

$$
A^3Z=ZA^3+3[A,Z]A^2-6M_ZA,
\qquad M_Z=-\tfrac12[A,[A,Z]].
\tag{8}
$$

In the present case, $[f_t,X]=H_{1+t\alpha v,C}$ and $M_X=f_{(1+t\alpha v)^2,C}$, with the corresponding D formulas for Y. Put

$$
\delta=(0,\beta,\alpha),\qquad
\kappa=(0,\alpha\beta,\alpha^2),\qquad
m_1=M_Cc_1\in\mathbb C.
$$

Direct substitution in (8), retaining the weight-zero and first/second moment terms, gives the exact polynomial identities

$$
\boxed{
f_t^3(X\zeta_l)
=t^2(3q\gamma_l-12\alpha\delta_l)d_0
-6t^3\alpha^2m_1\delta_l d_0,}
\tag{9}
$$

$$
\boxed{
f_t^3(Y\zeta_l)
=12t^2\kappa_l d_0+6t^3\beta\kappa_l s_1.}
\tag{10}
$$

Here is enough detail to track the mixed terms. One has

$$
F_CF_U\zeta_l=\delta_l d_0,\qquad
M_CF_U\zeta_l=m_1\delta_l d_0,
$$

and

$$
F_DF_U\zeta_l=\eta_l d_0,\qquad
M_DF_U\zeta_l=\eta_l s_1,
\qquad\eta=(\beta,\alpha,0).
$$

The C Euler operator on $d_0$ is the scalar q because v is centered. The D Euler operator is $4d_0+t\beta H_wd_0=4d_0+2t\beta s_1$, by (3). Inserting these facts into (8) gives (9) and (10), since $\kappa_l=\gamma_l-\beta\eta_l$.

Both right sides are killed by $f_t$, by (4). Consequently

$$
\boxed{f^4\mathcal D_t(X\zeta_l)
=f^4\mathcal D_t(Y\zeta_l)=0.}
\tag{11}
$$

This is an all-order statement along the actual mixed curve. It is stronger than a bound on the first three Taylor coefficients.

## Explicit even and odd source section

The actual even source is

$$
E=P_{q+1}\oplus LP_q\oplus L^2P_{q-1}
=\ker f^3\cap(T_{3q})_{q+1}.
$$

For an even graph source $\phi$, define $r_\phi(t)=f_t^3\phi$, explicitly given by (9)–(10). It lies in $t^2\operatorname{span}\{d_0,s_1\}$ and has degree at most three in t. Since $\mathcal D_tr_\phi(t)$ is primitive of degree $q-2$, its global capacity is $q+4$. The identity

$$
f^3L^3a=6(q+2)(q+3)(q+4)a\qquad(a\in P_{q-2}(T_{3q}))
$$

therefore proves

$$
\boxed{
J_E(t)\phi
=\mathcal D_t\phi
-\frac{L^3\mathcal D_tr_\phi(t)}{6(q+2)(q+3)(q+4)}
\in E.}
\tag{12}
$$

By (11), this is precisely the fixed orthogonal projection $\Pi_E\mathcal D_t\phi$; there is no hidden higher-height correction.

For an odd graph source $\eta\in\operatorname{span}\{\zeta_0,\zeta_1,\zeta_2\}$, (7) similarly gives the exact primitive projection

$$
\boxed{
J_P(t)\eta
=\mathcal D_t\eta
-\frac{tL\mathcal D_tF_U\eta}{q+2}
+\frac{t^2L^2\mathcal D_tF_U^2\eta}{2(q+2)(q+3)}
\in P_q(T_{3q}).}
\tag{13}
$$

Both maps equal the identity at zero on their displayed source spaces. Thus (12)–(13) give a genuine rational source section with the prescribed complete leading graph and no loss of its independent parameters. They do not yet solve the four target-row equations.

There is also a general finite form useful beyond the bottom-zero family. If a primitive field $\zeta$ obeys $F_U^k\zeta=0$, then $f^k\mathcal D_t\zeta=0$, and the double-commutator identity implies $f^{k+2}\mathcal D_t(Z\zeta)=0$ for any block-linear Z. Hence its actual source projection involves only finitely many ordinary Lefschetz components. The additional top-bottom identity (3) is what improves the present even truncation from $f^5=0$ to $f^4=0$.

## Exact conjugation of all four coefficient rows

The source gauge can be inserted into the actual augmented map without dropping any companion row. Define

$$
L_t=\mathcal D_t^{-1}L\mathcal D_t
=\sum_{i\in C}\frac{z_i}{1+t\alpha v_i}
+\sum_{i\in D}\frac{z_i}{1+t\beta w_i},
$$

and conjugate the fixed primitive and S2 projectors by $\mathcal D_t$. They are the same scalar Lefschetz formulas evaluated at $(L_t,f_t)$, because conjugation preserves their degree operator. In particular, put

$$
\overline G_t=\mathcal D_t^{-1}G(t)
=\pi_{q,t}(W_0^q),\qquad
\overline H_t=\mathcal D_t^{-1}H(t)
=\sigma_q^{-1}S_{2,q+1,t}(W_0^{q+1}).
\tag{14}
$$

Write $\widehat\phi_t=\mathcal D_t^{-1}J_E(t)\phi$ and $\widehat\eta_t=\mathcal D_t^{-1}J_P(t)\eta$. Then, row by row,

$$
\boxed{
\begin{aligned}
\mathcal D_t^{-1}\mathfrak A_{H(t)}(J_E(t)\phi,J_P(t)\eta)
=\biggl(&\overline H_t\widehat\phi_t,\\
&-\tfrac12\bigl(\overline H_t f_t\widehat\phi_t
+(f_t\overline H_t)\widehat\phi_t\bigr),\\
&\tfrac14\bigl(\overline H_t f_t^2\widehat\phi_t
+(f_t\overline H_t)(f_t\widehat\phi_t)
+(f_t^2\overline H_t)\widehat\phi_t\bigr)
-\overline G_t\widehat\eta_t,\\
&\overline H_t\widehat\eta_t\biggr).
\end{aligned}}
\tag{15}
$$

The row-wise $\mathcal D_t^{-1}$ uses its appropriate degree in each target. Equation (15) follows solely from the Boolean algebra automorphism and (1); it retains the same actual H and G and the forced cross row. The source constraints become $f_t^3\widehat\phi_t=0$ and $f_t\widehat\eta_t=0$.

Equations (12)–(15) are a finite actual-source generating formulation. They are not an intertwining asserting that an old kernel stays a kernel: the right side of (15) still has to vanish after legitimate further source corrections. The resolvent denominators in $L_t$ are exactly of the Möbius type treated in the companion note. That provides a specified way to combine the two calculations while preserving all C factors and the four target equations.

## Remaining compatibility

The even correction and odd primitive section are now explicit at all orders for the whole exponential graph. The unresolved step is a simultaneous generating solution of (15), or a proof that one of its residual source-image quotients is detected by the finite intrinsic $F_3,F_4,F_5$ filtration. Independent primitive preimages remain allowed; no common upward chain is imposed.

In particular, the mere existence of the finite source gauge does not imply a rational kernel of the augmented square. The actual coefficient family can still produce a nonzero residual in (15). Any elimination or continuation theorem must evaluate that residual with all lower-normal images, or prove the eventual-state compatibility from [the normal recursion criterion](normal-recursion-termination.md). No finite physical instance or numerical exterior rank certificate was used.
