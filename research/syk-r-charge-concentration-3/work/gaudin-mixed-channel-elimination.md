# Uniform channel deletion and the first mixed transfer

Date: 2026-10-28. Status: the partial-channel accretivity theorem, exact packet recursion, explicit \(r=1,2\) transfer data, and positivity of the fully corrected first mixed source for \(p\ge7\) below are proved; independent review pending. The endpoint cofactor is not yet shown to be nonzero.

The first endpoint elimination in [gaudin-pieri-path-comparison.md](gaudin-pieri-path-comparison.md) is accepted as input. This note continues with the actual residual operator; it does not replace its \(r=2\) channel or its Schur correction by the \(r=1\) model.

## A uniform deletion theorem

Put \(p=n+1\), and use the positive Fock product at parameter \(1/2\). For every degree \(p-r\), choose an orthonormal Jack basis \(\widehat J_\nu\). Write

\[
q_r=h_r[2X],\qquad E_r=e_r[2X],\qquad
q_r^\pm=\frac{q_r\pm E_r}{2},\qquad
c_r=\binom{2p-2}{r}^{-1}.
\]

For a channel \(c=(r,\nu)\), \(1\le r\le p-1\), set

\[
u_c=E_r\widehat J_\nu,\qquad
v_c=q_r\widehat J_\nu.
\]

The actual operator is

\[
T=I+\sum_c c_r\,u_cv_c^*.
\]

For arbitrary real channel parameters \(0\le t_c\le1\), define

\[
T(t)=I+\sum_c t_c c_r\,u_cv_c^*.
\]

Then every such operator is strictly accretive, with the same inherited lower bound:

\[
\boxed{\operatorname{Re}T(t)\ge\varepsilon_p I,\qquad
\varepsilon_p=1-B_{p-1,p}>0.}
\tag{1}
\]

Indeed, channel by channel,

\[
\operatorname{Re}(u_cv_c^*)
=
|q_r^+\widehat J_\nu\rangle
 \langle q_r^+\widehat J_\nu|
-
|q_r^-\widehat J_\nu\rangle
 \langle q_r^-\widehat J_\nu|.
\]

Consequently

\[
\begin{aligned}
\operatorname{Re}T(t)
&\ge I-\sum_c t_c c_r
 |q_r^-\widehat J_\nu\rangle
 \langle q_r^-\widehat J_\nu|\\
&\ge I-\sum_{r=1}^{p-1}c_rM_{q_r^-}M_{q_r^-}^*
\ge(1-B_{p-1,p})I.
\end{aligned}
\]

The last estimate is exactly the accepted [stable accretivity bound](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-stable-accretivity.md). No condition that \(\widehat J_\nu\) be an \(\omega\)-eigenvector is needed: the displayed positive-minus-negative identity holds before any involution acts on the lower vector.

Thus deleting any set of complete rank-one Jack channels leaves an invertible operator. Every principal coordinate compression of every such residual operator is also strictly accretive. This strengthens the previous deletion of one positive \(r=1\) channel to arbitrary mixed-channel packets.

## An exact recursion for any input packet

Let \(\mathscr A\) be a set of retained channels and let

\[
R=I+\sum_{c\in\mathscr A}c_r u_cv_c^*.
\]

Fix an input basis vector \(e_h\), and let \(\mathscr P\subset\mathscr A\) consist of all retained channels with \(v_c^*e_h\ne0\). Remove this entire packet:

\[
Z=R-\sum_{c\in\mathscr P}c_r u_cv_c^*.
\]

By construction \(Ze_h=e_h\), and by (1) \(Z\) is invertible. Let \(U\) have columns \(c_ru_c\), \(V\) have columns \(v_c\), and put

\[
v_h=V^*e_h,\qquad
J=I+V^*Z^{-1}U.
\]

For any different output endpoint \(a\),

\[
\boxed{
(R^{-1})_{ah}
=-e_a^*Z^{-1}U\,J^{-1}v_h.
}
\tag{2}
\]

This is Woodbury applied to \(R=Z+UV^*\), using \(Z^{-1}e_h=e_h\). It retains every source correction and every remaining channel of \(Z\).

Every principal minor of the packet matrix \(J\) is positive:

\[
\boxed{
\det J_{\mathscr Q}
=
\frac{\det\!\left(Z+U_{\mathscr Q}V_{\mathscr Q}^*\right)}
     {\det Z}>0
\qquad(\mathscr Q\subseteq\mathscr P).
}
\tag{3}
\]

The numerator and denominator are positive real determinants by (1). Thus the packet transfer is always well-defined. Formula (3) does not assert that \(J^{-1}v_h\) is coordinatewise positive.

Equations (1)--(3) give a uniform recursive elimination procedure on the actual channel set. Its unresolved issue is the sign of the transferred observation in (2), not the existence of its pivots.

## The exact first mixed packet

Assume \(p\ge4\), and use the abbreviations

\[
b=(1^p),\qquad
h=(2,1^{p-2}),\qquad
j=(3,1^{p-3}),\qquad
k=(2,2,1^{p-4}).
\]

Start from the accepted residual \(R\) obtained by removing the first column channel \((1,(1^{p-1}))\), and compress away the now-identity \(b\)-column. The input \(h\) has precisely two remaining channels:

\[
c_1=(1,(2,1^{p-3})),\qquad
c_2=(2,(1^{p-2})).
\tag{4}
\]

Horizontal-strip removal proves this list. Removing both channels gives \(Z\), with \(Ze_h=e_h\). The uniform theorem (1) proves invertibility of this mixed residual; it is not an assumed continuation of the first pivot.

Let

\[
\nu_1=\widehat J_{(2,1^{p-3})},\qquad
\nu_2=\widehat J_{(1^{p-2})},
\]

and write

\[
a=\langle q_1\nu_1,\widehat J_h\rangle>0,\qquad
b_2=\langle q_2\nu_2,\widehat J_h\rangle>0.
\]

The name \(b_2\) denotes this scalar and is distinct from the column partition \(b\). After restricting away from \(b,h\), put

\[
u=(q_1\nu_1)|_{\{b,h\}^{\perp}},\qquad
v=(q_2\nu_2)|_{\{b,h\}^{\perp}}.
\]

The first vector is supported exactly at \(j,k\); the second is supported only at \(j\). All their indicated coordinates are positive.

There is an exact dependence between the left and right packet columns. In degree two,

\[
E_2=q_1^2-q_2.
\]

The one-box Pieri expansion has

\[
q_1\nu_2=A\,\widehat J_{(1^{p-1})}+B\,\nu_1,
\qquad A,B>0.
\]

The first term, after multiplication by \(q_1\), is supported only at \(b,h\). Hence

\[
\boxed{
(E_2\nu_2)|_{\{b,h\}^{\perp}}=Bu-v.
}
\tag{5}
\]

This relation retains the actual \(r=2\) contribution and is not a proportionality assumption.

## Explicit normalization and the two output directions

Set

\[
\eta_m=\|e_m\|_{1/2}^2=\frac{(1/2)_m}{m!},
\qquad
H_m=p_1e_{m-1}-\frac{m}{2m-1}e_m.
\]

The polynomial \(H_m\) is the monic Jack function of shape \((2,1^{m-2})\): it has that leading monomial and is orthogonal to the only lower shape \(e_m\). Direct Fock adjunction gives

\[
\zeta_m:=\|H_m\|_{1/2}^2
=
\frac{4m(m-1)^2}{(2m-1)^2(2m-3)}\,\eta_m.
\tag{6}
\]

Also \(d_1H_p=H_{p-1}+\text{a multiple of }e_{p-1}\) and \(d_2H_p=e_{p-2}\). Therefore

\[
a^2=\frac{\zeta_{p-1}}{\zeta_p}
=
\frac{2(p-2)^2(2p-1)}
     {(p-1)(2p-3)(2p-5)},
\qquad
b_2^2=\frac{\eta_{p-2}}{\zeta_p}
=\frac{2p-1}{p-1},
\]

\[
\boxed{
B=\frac{2a}{b_2},\qquad
B^2=\frac{8(p-2)^2}{(2p-3)(2p-5)}.
}
\tag{7}
\]

Write \(u_j=s>0\) and \(u_k=t>0\). The remaining \(q_2\) coordinate satisfies the exact ratio

\[
\boxed{v_j=\frac{3B}{4}s,\qquad v_k=0.}
\tag{8}
\]

Here is a derivation retaining normalizations. Let
\(\rho=\eta_{p-3}/\eta_{p-2}=2(p-2)/(2p-5)\).
The Heisenberg identities
\(d_1q_2=q_2d_1+2q_1\) and
\(d_2q_2=q_2d_2+2q_1d_1+3\) give

\[
sv_j=\rho\,\frac{b_2}{a}
+4\frac{a}{b_2}-ab_2,
\qquad
v_j^2=3+2\rho-b_2^2.
\]

Substitution of (7) yields \(v_j/s=3B/4\), proving (8).

For clarity, denote the actual scalar weights by

\[
w_1=\binom{2p-2}{1}^{-1},\qquad
w_2=\binom{2p-2}{2}^{-1}.
\]

On the two output directions \(j,k\), the packet matrices are therefore exactly

\[
\boxed{
U_0=
\begin{pmatrix}
w_1s&w_2Bs/4\\
w_1t&w_2Bt
\end{pmatrix},
\qquad
V_0=
\begin{pmatrix}
s&3Bs/4\\
t&0
\end{pmatrix},
\qquad
v_h=\binom{a}{b_2}.
}
\tag{9}
\]

The actual positive input column left after removing \(h\) is

\[
\boxed{
U_0v_h
=
a\binom{(w_1+w_2/2)s}{(w_1+2w_2)t}
=
a\binom{s/(2p-3)}
{(2p+1)t/[2(p-1)(2p-3)]}.
}
\tag{10}
\]

The two directions have different weights; replacing them by a single one-box channel would change the actual operator.

The two channel orientations are opposite:

\[
\det U_0=\frac34w_1w_2Bst>0,\qquad
\det V_0=-\frac34Bst<0.
\tag{11}
\]

Thus the mixed packet itself is not a positive Gram update on these two directions, even though every full partial-channel operator is accretive by (1).

## The remaining full Schur correction

After the \(b\)-compression, write the residual with respect to \(h\) and all other coordinates as

\[
Z=
\begin{pmatrix}
1&z^*\\
0&Z_0
\end{pmatrix},
\qquad
U=\binom{u_h^*}{U_0},
\qquad
V=\binom{v_h^*}{V_0}.
\]

Here \(U_0,V_0\) are supported at \(j,k\), while \(Z_0\) contains every remaining actual channel. In particular, \(z^*\) need not vanish.

The packet matrix in (2) is

\[
J=I+v_hu_h^*
+(V_0^*-v_hz^*)Z_0^{-1}U_0.
\tag{12}
\]

Both the residual row \(z^*\) and the inverse \(Z_0^{-1}\) are required. They are the mixed source correction that a bare two-channel comparison would omit.

There is a useful numerator cancellation specific to the two-channel size. Put

\[
G=(Z_0^{-1})_{\{j,k\},\{j,k\}},\qquad
K_0=U_0V_0^*,\qquad g_0=U_0v_h.
\]

Using \(\operatorname{adj}(A+v_hw^*)v_h=\operatorname{adj}(A)v_h\) for \(2\times2\) matrices gives

\[
\boxed{
(R^{-1})_{ah}
=
-\frac{
(e_a^*Z_0^{-1})_{\{j,k\}}\,
\operatorname{adj}(I+K_0G)\,g_0
}{\det J}.
}
\tag{13}
\]

Thus the explicit residual row \(z^*\) cancels from the numerator, but remains in the positive denominator \(\det J\). The complete inverse response \(G\), and the observation \((e_a^*Z_0^{-1})_{\{j,k\}}\), remain in (13). No zero-entry or sign assertion about them is made.

Equation (13), together with the explicit packet (9), is the precise next comparison. A quantitative bound on this actual packet does control its two-component source, as follows.

## The corrected mixed source is positive for all \(p\ge7\)

Define

\[
\Phi=\operatorname{adj}(I+K_0G)g_0.
\]

For every \(p\ge7\), both coordinates of \(\Phi\) are strictly positive, including the full inverse correction \(G\).

First, the exact one-box norms in (9) are

\[
\boxed{
s^2=\frac{2(2p-3)^2}{3(p-1)(p-2)}
=\frac83+\frac{2}{3(p-1)(p-2)},
\qquad
t^2=\frac{16(p-3)^2}{3(2p-7)(2p-5)}
=\frac43\left(1+\frac1{4(p-3)^2-1}\right).
}
\tag{14}
\]

The first follows from (8) and the displayed value of \(v_j^2\). For the second, use \(\|q_1\nu_1\|^2=2+\|d_1\nu_1\|^2\), subtract its \(h\)- and \(j\)-coordinates, and substitute (6). In this computation

\[
d_1H_m
=H_{m-1}
+\left(1+\frac1{(2m-3)(2m-1)}\right)e_{m-1}.
\]

Thus \(s^2\le25/9<3\) and \(4/3<t^2\le16/9\) for every \(p\ge4\).

Writing \(g_0=(g_1,g_2)^{\mathsf t}\), direct multiplication of the actual matrices (9) gives

\[
\Phi_1=g_1-\alpha G_{12}-\beta G_{22},
\qquad
\Phi_2=g_2+\alpha G_{11}+\beta G_{21},
\tag{15}
\]

where

\[
\alpha=\frac{3aw_1w_2}{16}s^2t(8-3B^2)>0,
\qquad
\beta=\frac{3aw_1w_2}{2}st^2>0.
\]

Indeed,

\[
8-3B^2
=\frac{8(p-1)(p-3)}{(2p-3)(2p-5)}>0.
\]

Since \(2<B^2<8/3\), (14) gives

\[
\frac{\alpha}{\beta}
=\frac{s}{t}\frac{8-3B^2}{8}
<\frac38.
\]

Using the exact positive source (10),

\[
\frac{\beta}{g_1}
=\frac{3t^2}{4(p-1)^2}
\le\frac4{3(p-1)^2},
\qquad
\frac{\beta}{g_2}
=\frac{3st}{2(p-1)(2p+1)}
<\frac5{3(p-1)^2}.
\]

Consequently,

\[
\boxed{
\frac{\sqrt{\alpha^2+\beta^2}}{\min(g_1,g_2)}
<
\frac{15}{8(p-1)^2}.
}
\tag{16}
\]

The uniform deletion theorem gives \(\|Z_0^{-1}\|\le1/\varepsilon_p\), hence \(\|G\|\le1/\varepsilon_p\). The accepted explicit bound is

\[
\varepsilon_p
=\frac{(p-2)(p-3)}{4(p-1)(2p-3)}
+\frac{p+1}{2\binom{2p-2}{p}}.
\]

For every \(p\ge6\), its first term already exceeds \(1/16\), because

\[
4(p-2)(p-3)-(p-1)(2p-3)
=(p-6)(2p-3)+3>0.
\]

For \(p\ge7\), (16) therefore yields

\[
\|\Phi-g_0\|
\le\|G\|\sqrt{\alpha^2+\beta^2}
<
\frac{30}{(p-1)^2}\min(g_1,g_2)
\le\frac56\min(g_1,g_2).
\tag{17}
\]

Both coordinates of \(\Phi\) are positive. This is a uniform estimate for the fully corrected actual mixed packet. It is not positivity of its denominator alone, and it does not omit \(G\).

Equation (13) now reduces the remaining issue, for \(p\ge7\), to a positive combination of the two actual residual inverse observations at \(j\) and \(k\). Their common sign or noncancellation is still not established. Thus this local cone preservation is not yet an invariant cone for every subsequent packet.

## Remaining gap

Arbitrary mixed channel packets can now be removed with a proved uniform inverse bound, and (2) gives an exact recursion with positive packet determinants. At the first mixed step, (9)--(13) retain both actual channels, their different output weights, and the full Schur correction. Equations (14)--(17) prove that its corrected two-component source stays strictly positive for every \(p\ge7\).

The scalar numerator in (13) is still uncontrolled: its two residual observations have not been shown to have a common sign or to satisfy the inequality needed for noncancellation. No all-packet variation-diminishing theorem, nonzero \(\gamma_{p-1}\), first-uncovered-block injection, full determinant theorem, or RC conclusion is asserted. No finite-\(p\) instance, numerical rank, result-record edit, or repository commit is made.
