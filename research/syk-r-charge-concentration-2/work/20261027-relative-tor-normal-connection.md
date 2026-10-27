# Relative Tor and the normal connection

Date: 2026-10-27. Author: Lacia research team.

Status: an actual two-coefficient injection one degree beyond the joint quotient top, the two adjacent Tor strands of that quotient, and an exact connecting-map description of the pure-column normal obstruction. These results await independent review. The connecting map is not proved to have maximal rank, and its first variation is not proved to detect every actual cubic residual.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. Established linear resolutions and the coefficient-ideal exact sequence are used without a new review. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Let
\[
q=2s+3\ge5,\qquad N=\dim W=6s+6,\qquad E=\Lambda W,
\qquad d=q-3,\qquad T=2q-4.
\]
Work on the actual common generic coefficient open for
\[
D\in E_d,\qquad\alpha\in E_{q-1},\qquad\beta\in E_q.
\]
This open includes central invertibility of \(D\), joint multiplication injection, and the established linear resolution of \(\operatorname{Ann}(D)\). It may be taken in the full coefficient space or in the fixed symplectic-power fiber \(D=L^s\). Put
\[
F=E/(D),\qquad I=(D,\alpha,\beta),\qquad Q=E/I,
\qquad B=E/(\alpha,\beta),\qquad C=(\alpha,\beta)F.
\tag{1}
\]
All Tor groups below are over \(E\) with residue field \(\mathbb C\). Internal degrees are indicated by subscripts. We retain the actual maps induced by the displayed coefficient multiplications.

## Further two-coefficient injection

There is a nonempty open of the full \((\alpha,\beta)\) space on which
\[
\boxed{\quad
E_{q-2}\oplus E_{q-3}\longrightarrow E_{2q-3},
\qquad(u,w)\longmapsto\alpha u+\beta w
\quad\text{is injective}.
\quad}
\tag{2}
\]
The target degree is \(T+1\). This statement is before quotienting by \(D\).

For a witness, choose \(\alpha=L^{s+1}\), with \(L\) symplectic. The quotient
\[
E_{2q-3}/L^{s+1}E_{q-2}\cong L^sP^q
\]
has dimension \(m=\dim P^q\). Consider the actual multiplication tensor
\[
P^q\otimes E_{q-3}\longrightarrow L^sP^q,
\qquad(\beta,w)\longmapsto[\beta w].
\tag{3}
\]
Both coefficient and target slots are irreducible symplectic representations. Every Lefschetz summand of the source couples nontrivially. Indeed, write a source as \(L^rh\), with \(h\) primitive of degree \(2s-2r\), \(0\le r\le s\). Reserve \(r\) symplectic pair planes for the power of \(L\). On the remaining \(3s+3-r\) pairs, choose primitive monomials in three slots of degrees \(q,q,2s-2r\), placing the two vectors of each pair in distinct slots. Such a distribution exists: the three degrees sum to twice the remaining number of pairs, and each is at most that number. Their product with \(L^r\) is a nonzero top form. This is the actual primitive three-slot coupling used in the established rank-stratum argument.

Normalize the source-summand metrics to make the source Gram operator the identity. Irreducibility makes both other Gram operators scalar. With \(u=\binom N{q-3}\), the [balanced rank-stratum estimate](secondary-almost-lefschetz-injection.md#balanced-rank-stratum-estimate) has slope \(\theta=2u/m\). Adjacent binomial ratios give
\[
\frac{m}{u}
=\frac{\binom Nq-\binom N{q-2}}{\binom N{q-3}}
=\frac{12s+14}{2s+1}>6.
\tag{4}
\]
Thus \(\theta<1/3<1\), and the actual coefficient incidence gives a primitive \(\beta\) making (3) injective on all of \(E_{q-3}\). Reducing a relation in (2) modulo \(L^{s+1}\) gives \(w=0\); Lefschetz injection on \(E_{q-2}\) then gives \(u=0\). Rank openness proves (2) for unrestricted pairs.

The same injection holds in every lower total degree: multiply a lower relation by all complementary exterior forms up to degree \(2q-3\), and use the positive exterior multiplication shadow of every nonzero source.

The witness is used only to establish this unrestricted pair open. That open intersects the existing fixed-\(D\) or full-triple opens in the same irreducible coefficient space. The particular witness \(\alpha=L^{s+1}\) is not asserted to satisfy joint injection modulo \(D=L^s\).

Consequently \(B\) has no second minimal relation in internal degree at most \(2q-3\). Minimality raises internal degree by at least one at each further resolution step, so
\[
\boxed{\qquad
\operatorname{Tor}_i(B)_j=0
\quad(i\ge2,\ j<2q-4+i).
\qquad}
\tag{5}
\]
In particular, \(\operatorname{Tor}_4(B)_{2q-1}=0\).

## Coefficient module strand

The established [coefficient-ideal description](20261027-coefficient-quotient-and-normal-endpoint.md#actual-coefficient-ideal) gives
\[
C\cong R_\alpha\langle q-1\rangle\oplus R_\beta\langle q\rangle,
\qquad
R_\alpha=\frac{E}{(D,E_{\ge d+1})},\qquad
R_\beta=\frac{E}{E_{\ge d}}.
\tag{6}
\]
Here \(\langle a\rangle\) raises exterior degree by \(a\), and the odd summand has the standard parity twist.

For \(T_d=E/E_{\ge d+1}\), the top class \(D\) gives
\[
0\longrightarrow\mathbb C\langle d\rangle
\xrightarrow{1\mapsto D}T_d
\longrightarrow R_\alpha\longrightarrow0.
\tag{7}
\]
For \(i\ge1\), the Cartan complex gives \(\operatorname{Tor}_i(T_d)\) only in internal degree \(d+i\). A class represented by \(P\otimes D\), \(P\in\Gamma^iW\), is zero only if
\[
PD=\partial U,\qquad U\in\Gamma^{i+1}W\otimes E_{d-1}.
\]
Applying the ambient Cartan differential gives \(D\partial P=0\). Multiplication by \(D\) is injective on \(W\), while \(\partial P\) consists of all first derivatives of the positive-degree polynomial \(P\). Hence \(P=0\). Thus the map
\[
\operatorname{Tor}_i(\mathbb C\langle d\rangle)
\longrightarrow\operatorname{Tor}_i(T_d)
\]
is injective for every \(i\ge1\).

The long exact sequence of (7) shows that \(\operatorname{Tor}_i(R_\alpha)\), for \(i\ge2\), is concentrated in degree \(d+i\). In degree one it has the generator \(D\) in degree \(d\) and the remaining truncation generators in degree \(d+1\). The quotient \(R_\beta\) has its single truncation strand. After the shifts in (6),
\[
\boxed{\qquad
\operatorname{Tor}_i(C)_j=0
\quad(i\ge2,\ j\ne2q-4+i).
\qquad}
\tag{8}
\]
On the other hand, \(DE\cong(E/\operatorname{Ann}(D))\langle d\rangle\) and the full \((q+1)\)-linear resolution of \(\operatorname{Ann}(D)\) give
\[
\boxed{\qquad
\operatorname{Tor}_i(DE)_j=0
\quad(i\ge1,\ j\ne2q-3+i).
\qquad}
\tag{9}
\]

## One connecting map

Use the actual short exact sequence
\[
0\longrightarrow DE\longrightarrow I\longrightarrow C\longrightarrow0.
\tag{10}
\]
For \(i\ge2\), its connecting map on the relevant degree is
\[
\psi_i:
\operatorname{Tor}_i(C)_{2q-4+i}
\longrightarrow
\operatorname{Tor}_{i-1}(DE)_{2q-4+i}.
\tag{11}
\]
Equations (8)--(9), followed by \(0\to I\to E\to Q\to0\), show that for \(h\ge3\) the only possible internal degrees of \(\operatorname{Tor}_h(Q)\) are
\[
2q-5+h,\qquad 2q-4+h,
\tag{12}
\]
and more precisely
\[
\operatorname{Tor}_h(Q)_{2q-5+h}\cong\ker\psi_{h-1},
\qquad
\operatorname{Tor}_h(Q)_{2q-4+h}\cong\operatorname{coker}\psi_h.
\tag{13}
\]
In particular, one actual map gives the exact sequence
\[
\boxed{\quad
0\longrightarrow\operatorname{Tor}_4(Q)_{2q-1}
\longrightarrow\operatorname{Tor}_3(C)_{2q-1}
\xrightarrow{\ \psi_3\ }
\operatorname{Tor}_2(DE)_{2q-1}
\longrightarrow\operatorname{Tor}_3(Q)_{2q-1}
\longrightarrow0.
\quad}
\tag{14}
\]
The established compatible-cubic residual embeds in the dual of the last term. The unresolved residual and the degree-four tests therefore lie on opposite sides of the same connecting map. Its source and target are not independently chosen matrix spaces.

## Pure-column target

Let \(K=\operatorname{Ann}_E(\alpha,\beta)\), and retain the [pure-column target](20261027-pure-column-symbol-obstruction.md#exact-pure-column-obstruction)
\[
\mathcal E_D=
\operatorname{coker}\!\left[
D:Z_3^{q+1}(K)\longrightarrow Z_3^{2q-2}(K)
\right].
\tag{15}
\]
Its dual is the kernel of \(D\) on the Cartan cokernel
\[
\mathscr C_3(B)_r=
\frac{\Gamma^3W\otimes B_r}
{\partial(\Gamma^4W\otimes B_{r-1})},
\qquad
\mathcal E_D^*=
\ker\!\left[D:\mathscr C_3(B)_{q-1}
\longrightarrow\mathscr C_3(B)_T\right].
\tag{16}
\]

Multiplication by \(D\) on \(B\) is injective through degree \(q-1\). Indeed, if \(Du=\alpha a+\beta b\) in total degree at most \(T\), joint injection modulo \(D\) gives \(b=0\), and \(a=0\) except for \(a=cD\) at the endpoint. Central injectivity then gives \(u=0\) in \(B\), including the scalar case.

For \(R=\mathscr C_3(E)\), its free Cartan presentation gives
\[
\operatorname{Tor}_1(R,V)_r\cong\operatorname{Tor}_4(V)_{r+3}.
\tag{17}
\]
Tensor \(0\to DB\to B\to Q\to0\) with \(R\), and take degree \(T\). The injectivity of \(D\) identifies \((R\otimes DB)_T\) with \(\mathscr C_3(B)_{q-1}\). Hence
\[
\operatorname{Tor}_4(B)_{2q-1}
\longrightarrow\operatorname{Tor}_4(Q)_{2q-1}
\longrightarrow\mathcal E_D^*
\longrightarrow0
\tag{18}
\]
is exact. The first term vanishes by (5). Combining (14) and (18) proves
\[
\boxed{\qquad
\mathcal E_D^*
\cong\operatorname{Tor}_4(Q)_{2q-1}
\cong\ker\psi_3.
\qquad}
\tag{19}
\]
Without the additional pair open (2), (18) remains the exact relative quotient.

## Literal test and first variation

The identification (19) retains the actual test equation. Represent a class of \(\operatorname{Tor}_4(Q)_{2q-1}\) by
\[
Z_Q\in\Gamma^4W\otimes Q_{T-1},\qquad\partial Z_Q=0,
\]
and lift it to \(Z_B\). There is a unique \(Y\in\Gamma^3W\otimes B_{q-1}\) such that
\[
\boxed{\qquad\partial Z_B=DY.\qquad}
\tag{20}
\]
Uniqueness uses \(D\)-injectivity in degree \(q-1\). Changing a lift or Cartan representative changes \(Y\) by the boundaries allowed in (16). Thus (20) is precisely the required equation \(DY=\partial Z\pmod{(\alpha,\beta)}\); the relative Tor description does not discard it.

Vary \(D(t)=D+tD_1\), keeping \(\alpha,\beta\) fixed. The finite coefficient opens make the graded pieces of \(Q(t)\) flat to first order. Modulo \(D(t)\), (20) becomes
\[
\partial Z_B=-tD_1Y.
\]
The first-order Cartan obstruction is therefore, up to a fixed sign,
\[
\boxed{\qquad
\kappa_{D_1}:
\operatorname{Tor}_4(Q)_{2q-1}
\longrightarrow\operatorname{Tor}_3(Q)_{2q-1},
\qquad [Z_Q]\longmapsto[D_1Y].
\qquad}
\tag{21}
\]
Its displayed representative is a cycle because its coefficient degree is \(T\), the top of \(Q\). Changes of representative give Cartan boundaries, directly from (20) or from the first-order complex construction.

For the actual cubic residual \(\Theta\), top-wedge and polynomial adjunction give
\[
\boxed{\qquad
\langle\Theta,\kappa_{D_1}[Z_Q]\rangle
=
\operatorname{top}_W\!\left(
D_1\,\langle\Theta,Y\rangle_{\mathrm{pol},\wedge}
\right),
\qquad}
\tag{22}
\]
up to the same fixed sign. This is exactly the pure-column normal pairing. Thus the necessary normal detector is the dual of the actual first variation between the kernel and cokernel in (14).

## Remaining issue

Equation (19) interprets every allowed pure-column test as a relative Tor class, and (21) identifies its deformation operation. An arbitrary double contraction of \(\Theta J_{q+1}\) still has to arise from a cycle \(Z_Q\) satisfying (20), or from a full mixed Cartan completion.

Likewise, a nonzero kernel and cokernel in (14) do not force their first-variation pairing to be nonzero. The needed assertion is that every nonzero actual normal-form residual detects some map (21), possibly after the leading \(z\eta\) block has vanished. The extra actual quadratic rows remain essential; no detection claim is made for an arbitrary class of the dual cokernel.
