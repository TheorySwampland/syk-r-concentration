# Primitive separation and contraction exclusion

Date: 2026-10-27. Author: Lacia research team.

Status: a generic primitive-separation theorem and exclusion of the constructed contraction module from the actual residual-placement space, awaiting independent review. The coefficient \(D\) remains a fixed symplectic power. The result does not identify the whole penultimate module or settle the concentration conjecture.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The rank construction uses the established uniform one-deletion joint injection at parameter \(q-2\), a symbolic six-dimensional symplectic extension, and one first-order deformation at the endpoint. No finite exterior instance, enumeration, or numerical rank certificate is used.

## Primitive separation

Let

\[
q=2s+3\ge7,\qquad \dim U=M=3q-5,
\qquad E_U=\Lambda U,\qquad D_U=L_U^s,
\]

where \(L_U\) is symplectic. Take independent coefficients

\[
a\in(E_U)_{q-2},\qquad
b,c\in(E_U)_{q-1},\qquad
d\in(E_U)_q,
\]

and set \(I_U=(D_U,a,b,c,d)\). Define

\[
\mathcal A_{a,b,c,d}:
(E_U)_3\oplus(E_U)_2\oplus U\oplus U\oplus\mathbb C
\longrightarrow(E_U)_q,
\]

\[
\mathcal A(x,y,z,w,t)=D_Ux+ay+bz+cw+dt.
\tag{1}
\]

**Theorem.** On a nonempty complex Zariski open of the independent coefficient space, the composite \(D_U\mathcal A\) is injective. In particular,

\[
\boxed{\qquad
(I_U)_q\cap\operatorname{Ann}(D_U)_q=0.
\qquad}
\tag{2}
\]

The same open gives the full source dimension

\[
\dim(I_U)_q=\binom M3+\binom M2+2M+1.
\tag{3}
\]

Since \(\operatorname{Ann}(I_U)\subseteq\operatorname{Ann}(D_U)\), equation (2) also supplies the requested ideal-annihilator separation. The stronger form (2) will remove the need for the other annihilator conditions in the application.

## Lower consequence of the existing injection

Put

\[
q'=q-2=2s'+3,\qquad s'=s-1,
\qquad \dim U_0=3q'-5,
\qquad D'_0=L_0^{s'}.
\]

The established [one-deletion joint injection](20261027-joint-strong-symbol-socle.md#fixed-vector-divisibility), with parameter \(q'\ge5\), supplies coefficients

\[
a'\in\Lambda^{q'-2}U_0,\qquad
b',c'\in\Lambda^{q'-1}U_0,\qquad
d'\in\Lambda^{q'}U_0
\]

for which

\[
(\Lambda U_0/(D'_0))_{q'-3}
\oplus\Lambda^{q'-4}U_0
\oplus\Lambda^{q'-4}U_0
\oplus\Lambda^{q'-5}U_0
\longrightarrow(\Lambda U_0/(D'_0))_{2q'-5}
\tag{4}
\]

given by multiplication by \(a',b',c',d'\) is injective. A sign on the last block, depending on the deleted decomposition convention, does not affect any assertion here.

Consider, in any target degree \(k\), the full coefficient map

\[
P_{0,k}:
\Lambda^{k-q'+3}U_0\oplus\Lambda^{k-q'+2}U_0
\oplus\Lambda^{k-q'+1}U_0\oplus\Lambda^{k-q'+1}U_0
\oplus\Lambda^{k-q'}U_0
\longrightarrow\Lambda^kU_0
\]

with coefficient list \((D'_0,a',b',c',d')\). Negative source degrees mean zero.

If \(k<2q'-5\), this map is injective in the range \(k\le q'\) considered below. To see this, reduce a relation modulo \((D'_0)\), and multiply it by every exterior form of complementary degree \(2q'-5-k\). Equation (4) makes each of the last three coefficient shadows zero, and confines the \(a'\)-multiplier shadow to the single line \(\mathbb C D'_0\).

For a nonzero form of degree \(r\), multiplication by all forms of degree \(h\) has rank at least \(\binom{\dim U_0-r}{h}\), by distinct leading monomials. Here the relevant complementary degree is positive, and the shadow degree is strictly below \(\dim U_0\). The first shadow therefore cannot lie in a single line, and the other shadows cannot vanish. All four multipliers are zero. The remaining \(D'_0\)-multiplier has degree at most three and vanishes by Lefschetz injectivity.

Consequently:

* If \(q'>5\), every \(P_{0,k}\) with \(k\le q'\) is injective.
* If \(q'=5\), every \(P_{0,k}\) with \(k<5\) is injective, while

\[
\ker P_{0,5}
=\mathbb C\,(a',-L_0,0,0,0).
\tag{5}
\]

For the endpoint, (4) says that the \(a'\)-multiplier is a scalar multiple of \(L_0\) and all other multipliers vanish. Injectivity of \(L_0:\Lambda^3U_0\to\Lambda^5U_0\) then gives exactly (5).

## Six-dimensional extension

Let \(H\) be a six-dimensional symplectic space and write

\[
U=U_0\oplus H,\qquad L_U=L_0+L_H,
\qquad D'=L_U^{s'}.
\]

The dimensions agree because \(\dim U=3q-5=(3q'-5)+6\). Extend \(a',b',c',d'\) from \(U_0\) to \(U\), and put

\[
P:(E_U)_3\oplus(E_U)_2\oplus U\oplus U\oplus\mathbb C
\longrightarrow(E_U)_{q'},
\]

\[
P(x,y,z,w,t)=D'x+a'y+b'z+c'w+d't.
\tag{6}
\]

Filter a relation by exterior degree in \(H\). In its lowest nonzero \(H\)-degree \(j\), multiplication by \(D'\) contributes only its leading term \(D'_0\); every correction involving \(L_H\) raises the \(H\)-degree. The coefficient relation is therefore a direct sum of copies of \(P_{0,q'-j}\).

For \(q'>5\), the lower-target injections just proved eliminate the lowest component, so \(P\) is injective. For \(q'=5\), first subtract a scalar multiple of the global relation

\[
\kappa=(a',-L_U,0,0,0).
\tag{7}
\]

This removes the degree-zero component in \(H\). Any remaining lowest component has \(j>0\), where the lower-target injection applies. Thus

\[
\ker P=0\quad(q'>5),\qquad
\ker P=\mathbb C\kappa\quad(q'=5).
\tag{8}
\]

## Witness above the endpoint

For \(q\ge9\), choose the actual coefficients

\[
a=L_Ua',\qquad b=L_Ub',\qquad
c=L_Uc',\qquad d=L_Ud'.
\tag{9}
\]

Since \(D_U=L_UD'\), equation (1) becomes \(\mathcal A=L_UP\), and hence

\[
D_U\mathcal A=L_U^{s+1}P.
\]

The map \(P\) is injective by (8). Moreover,

\[
L_U^{s+1}:(E_U)_{q-2}\xrightarrow{\ \sim\ }(E_U)_{2q-3}
\tag{10}
\]

is the central Lefschetz isomorphism, because

\[
(q-2)+(s+1)=\frac{3q-5}{2}.
\]

Thus \(D_U\mathcal A\) is injective at this coefficient witness.

## Symbolic endpoint deformation

At \(q=7\), one has \(s=2\), \(q'=5\), and (8) leaves exactly the relation (7). The required deformation can be chosen by exterior support, without a numerical rank calculation.

In \(H\)-degree three, the image of (6) lies in

\[
\mathbb C L_0\otimes\Lambda^3H
+\Lambda^2U_0\otimes(L_H H).
\tag{11}
\]

Indeed, the \(a'\)-term has \(H\)-degree at most two, the \(b',c'\)-terms at most one, and the \(d'\)-term zero. The two terms in (11) are precisely the possible contributions of \(L_U(E_U)_3\).

Choose

\[
\zeta\in\Lambda^2U_0\setminus\mathbb C L_0,
\qquad
\eta\in\Lambda^3H\setminus L_H H,
\qquad \gamma=\zeta\eta.
\tag{12}
\]

For example, \(\zeta\) can be a product of two isotropic Darboux vectors in \(U_0\), and \(\eta\) the product of the three isotropic Darboux vectors in \(H\). Their classes in the two indicated quotients are nonzero. Projection of the \(H\)-degree-three component to

\[
(\Lambda^2U_0/\mathbb C L_0)
\otimes(\Lambda^3H/L_H H)
\]

therefore proves

\[
\gamma\notin\operatorname{im}P.
\tag{13}
\]

Keep \(b,c,d\) as in (9), and deform only

\[
a_\tau=L_Ua'+\tau\gamma.
\tag{14}
\]

At \(\tau=0\), the map \(D_U\mathcal A_0=L_U^3P\) has exactly the one-dimensional kernel \(\mathbb C\kappa\). Its derivative on that kernel is

\[
\left.\frac{d}{d\tau}\right|_{0}
D_U\mathcal A_\tau(\kappa)
=-L_U^3\gamma.
\tag{15}
\]

The central Lefschetz map \(L_U^3:(E_U)_5\to(E_U)_{11}\) is an isomorphism. Equation (13) therefore places (15) outside \(\operatorname{im}(D_U\mathcal A_0)=L_U^3\operatorname{im}P\).

A matrix with a one-dimensional kernel gains full column rank under such a first-order deformation: choose source coordinates with the kernel last and a target functional detecting (15) modulo the old image. The resulting maximal minor has a nonzero linear coefficient in \(\tau\). Hence \(D_U\mathcal A_\tau\) is injective for generic \(\tau\).

Both parameter ranges now have a full-column-rank witness. Nonvanishing of the corresponding maximal minor is a nonempty complex Zariski-open condition on independent \((a,b,c,d)\). This proves (2)--(3).

## Complementary compact argument

There is also a direct compact-pairing proof of generic separation from \(\operatorname{Ann}(D_U,b,c,d)_q\), which does not require \(xa=0\). Let \(C\) be compact symplectic conjugation, so \(CL_U=L_U\) and \(C^2=-1\) on odd-degree forms. Choose \(Cb=b\), \(Cc=c\), and \(d=L_UC(a)\).

If \(x=D_Uu+av+bw+cz+d\lambda\) is annihilated by \(D_U,b,c,d\), then \(x\) is primitive in degree \(q\). The primitive Hermitian pairing \(\operatorname{top}(xL_U^{s-1}Cx)\) equals \((-1)^{q(q-1)/2}(s-1)!\|x\|^2\) in an orthonormal Darboux basis: compact invariance and irreducibility reduce the scalar to evaluation on an isotropic product of \(q\) basis vectors. It is therefore definite up to one fixed sign. In its expansion, the \(C(a)C(v)\) term is

\[
\operatorname{top}\bigl(xdL_U^{s-2}C(v)\bigr)=0.
\]

The other terms vanish using \(xD_U=xb=xc=0\) and \(C(d)=-L_Ua\). Thus \(x=0\). The exponent \(s-2\) is nonnegative precisely in the range used here.

This family meets the unrestricted maximal-rank stratum of \((I_U)_q\). If \(r_0\) is the maximum dimension of \(D_U(E_U)_3+a(E_U)_2+bU+cU\), then

\[
r_0\le\binom M3+\binom M2+2M
<\binom M{q-2}=\dim L_U(E_U)_{q-2}.
\]

The inequality follows from \(M\ge16\), \(5\le q-2\le M/2\), and the elementary binomial ratios. Adding \(d\) inside \(L_U(E_U)_{q-2}\) therefore attains the same maximal image rank \(r_0+1\) as an unrestricted \(d\). The graph \((a,C(a))\) is a complex-Zariski-dense real form of two independent copies of \((E_U)_{q-2}\): it is the fixed locus of the antilinear involution \((a,a')\mapsto(-Ca',Ca)\). Together with the real forms for \(b,c\), it meets this maximal-rank open. The standard equality \(\operatorname{rank}(B\mathcal A)=\operatorname{rank}\mathcal A\), with \(B(x)=(D_Ux,bx,cx,dx)\), then gives generic separation by a nonzero minor. No odd coefficient line is assumed invariant under compact conjugation.

## Exclusion of the contraction module

Return to \(W\) of dimension \(N=3q-3\), with \(D=L^s\), and let

\[
F=\Lambda W/(D),\qquad I=(\alpha,\beta)F,
\qquad Q=F/I.
\]

Use the [symplectic contraction map](20261027-symplectic-contraction-penultimate-module.md)

\[
\mathfrak c:C_{\ell-1}(I)_{q+1}
\longrightarrow C_\ell(Q)_q,
\qquad[k]\longmapsto[\iota_{\lambda(v)}k],
\tag{16}
\]

where \(\ell\ge1\), \(\iota_{\lambda(v)}L=v\), and the contraction raises polynomial degree by one.

**Corollary.** On one nonempty actual coefficient open at the fixed power \(D=L^s\), simultaneously for every \(\ell\ge1\),

\[
g\in S_\ell\otimes\Lambda^qW,
\qquad D(vg)=0,
\qquad [g]\in\operatorname{im}\mathfrak c
\quad\Longrightarrow\quad vg=0.
\tag{17}
\]

In particular, the constructed contraction submodule has zero intersection with the actual residual-placement image in polynomial degree two.

Fix a nonzero vector \(e\), choose its symplectic partner \(f\), and write

\[
W=U\oplus\langle e,f\rangle,
\qquad L=L_U+ef.
\]

The four restrictions of the actual coefficients are

\[
\overline\alpha=\alpha_0+f\alpha_1,
\qquad \overline\beta=\beta_0+f\beta_1.
\]

Apply (2) to \((a,b,c,d)=(\alpha_1,\alpha_0,\beta_1,\beta_0)\). For fixed \(e\), these four coefficients are independent linear restrictions of \((\alpha,\beta)\), so the separation open pulls back to a nonempty open in the actual coefficient space.

Evaluate a potential at \(v=e\) and delete \(e\). Write its image as

\[
\overline g=g_0+fg_1,
\qquad g_0\in\Lambda^qU,\quad g_1\in\Lambda^{q-1}U.
\]

The condition \(D(eg(e))=0\) gives \(L_U^sg_0=L_U^sg_1=0\). The second equation forces \(g_1=0\), because

\[
L_U^s:\Lambda^{q-1}U\xrightarrow{\ \sim\ }\Lambda^{2q-4}U
\]

is the central Lefschetz isomorphism. Thus

\[
\overline g=g_0\in\operatorname{Ann}(D_U)_q.
\tag{18}
\]

Membership in (16) means that, before evaluation, one can write

\[
g=\iota_{\lambda(v)}k+vc+D c_3+\alpha d_1+\beta e_0,
\qquad k=\alpha A_2+\beta B_1,
\tag{19}
\]

with the indicated exterior degrees and their forced polynomial degrees. At \(v=e\), write the deleted coefficient multipliers as

\[
\overline A_2=A_{20}+fA_{21},\qquad
\overline B_1=B_{10}+fB_{11}.
\]

The contraction kills \(U\) and sends \(f\) to \(-1\). Its pure-\(U\) contribution to (19) is

\[
-\alpha_1A_{20}-\alpha_0A_{21}
-\beta_1B_{10}+\beta_0B_{11}.
\tag{20}
\]

The remaining pure contributions lie in \(D_U\Lambda^3U+\alpha_0U+\mathbb C\beta_0\), and the universal-vector boundary disappears after deleting \(e\). Therefore

\[
g_0\in(D_U,\alpha_1,\alpha_0,\beta_1,\beta_0)_q.
\tag{21}
\]

Equations (18), (21), and (2) give \(g_0=0\), hence \(eg(e)=0\).

For coefficients in the open at one fixed \(e_0\), the separation minor is not identically zero as a function of the vector: use a rational symplectic splitting on a vector chart containing \(e_0\). Thus the argument applies on a nonempty vector open for each such fixed coefficient pair. The polynomial \(vg(v)\) vanishes there and therefore vanishes identically. Ambient universal-vector exactness then also gives \([g]=0\). The coefficient open is independent of \(\ell\) and of \(g\), so this proves (17) for all polynomial degrees simultaneously. No infinite intersection of degree-dependent opens is used.

## Faithfulness modulo the contraction image

For \(\ell\ge0\), define the ambient \(D\)-annihilator space

\[
\mathcal V_{D,\ell}
=\bigl(\operatorname{Ann}_{C_\ell(E)}D\bigr)_q.
\]

Universal-vector exactness identifies its condition with \(D(vg)=0\) for a representative \(g\). Equation (17) therefore proves, on the same coefficient open for every \(\ell\), the injective map

\[
\boxed{\qquad
\mathcal V_{D,\ell}\hookrightarrow
\frac{C_\ell(Q)_q}
{\mathfrak c\bigl(C_{\ell-1}(I)_{q+1}\bigr)}.
\qquad}
\tag{22}
\]

For \(\ell=0\), set the contraction source to zero. In that case \(\mathcal V_{D,0}=\operatorname{Ann}_E(D)_q=0\) by the original-space central isomorphism \(D:E_q\to E_{2q-3}\), so (22) is immediate. For \(\ell\ge1\), a class in the kernel of (22) has a representative satisfying the hypotheses of (17), and hence is zero already in \(C_\ell(E)_q\).

In particular, reduction \(\mathcal V_{D,\ell}\to C_\ell(Q)_q\) itself is injective. This stronger faithfulness uses only the \(D\)-annihilator condition and holds simultaneously in all polynomial degrees. Its coefficient scope is a nonempty open of generic \((\alpha,\beta)\) at the fixed power \(D=L^s\); no assertion for every \(\beta\) or for generic unrestricted \(D\) is made here.

The accompanying [even-placement faithfulness theorem](20261027-even-placement-faithfulness.md) promotes this reduction-map injectivity to a nonempty open of unrestricted triples \((D,\alpha,\beta)\), using the full-source-rank witness above. That promotion concerns faithfulness; the explicit contraction-module exclusion in (22) retains the fixed symplectic-power setting.

## Remaining distinction

The contraction image is an explicit nonzero submodule of the penultimate-level module \(\mathcal L_q\). Equation (17) excludes that constructed submodule from the actual residual-placement image, using only the \(D\)-annihilator condition. It does not prove that the contraction image exhausts \(\mathcal L_q\). Potential classes in any remaining part of \(\mathcal L_q\) still require analysis, so this exclusion is not a proof of the original concentration conjecture.
