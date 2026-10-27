# Coefficient quotient and the normal endpoint

Date: 2026-10-27. Author: Lacia research team.

Status: an exact coefficient-quotient presentation and explicit kernel descriptions of the remaining socle and normal obstructions, awaiting independent review. No new injectivity or normal-detection bound is asserted.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. This note uses the established actual joint multiplication injection, the [full joint universal-vector exactness](20261027-joint-quotient-linear-resolution.md), and the [power-quotient level theorem](20261027-symplectic-quotient-cartan-level.md) from the same research batch. No finite exterior instance, enumeration, or numerical rank computation is used.

## Setup and level input

Let

\[
q=2s+3\ge7,\qquad N=\dim W=3q-3,
\qquad E=\Lambda W,
\qquad D=L^s,
\]

where \(L\) is symplectic. Put

\[
F=E/(D),\qquad Q=F/(\alpha,\beta),\qquad
\deg\alpha=q-1,\quad\deg\beta=q,
\]

\[
T=2q-4,\qquad h=q-4.
\]

Write \(S=\operatorname{Sym}(W^*)\), and use \(v\in S_1\otimes W\) for the universal vector. For \(d\ge0\), set

\[
C_d(V)=\operatorname{coker}\bigl[
v:S_{d-1}\otimes V(-1)\longrightarrow S_d\otimes V
\bigr],\qquad S_{-1}=0.
\tag{1}
\]

For the quadratic case abbreviate

\[
A=C_2(E),\qquad P=C_2(F),\qquad M=C_2(Q).
\tag{2}
\]

The [power-quotient level theorem](20261027-symplectic-quotient-cartan-level.md) states that \(C_d(F)\) is level in exterior degree \(T\) for every \(d\ge0\). Its proof belongs to that accompanying deleted-quotient argument. In particular,

\[
\operatorname{Soc}(P)=P_T.
\tag{3}
\]

Also, \(A\) is level in degree \(N-1\). Indeed, top-wedge duality identifies its graded dual with the Cartan cycle module \(Z_2(E)\). The shifted module \(Z_2(E)\langle2\rangle\) is the third syzygy of the residue field in its linear Cartan resolution, so \(Z_2(E)\) has a full linear resolution generated in coefficient degree one. This proves the assertion about \(A\). Here \(V\langle a\rangle_r=V_{r-a}\) raises degrees by \(a\).

## Actual coefficient ideal

On the established actual joint-injection open, one has an internal direct sum of ideals in \(F\):

\[
(\alpha,\beta)F=\alpha F\oplus\beta F.
\tag{4}
\]

At degree \(T\), this is precisely the injection

\[
(E_{q-3}/\mathbb CD)\oplus E_{q-4}
\longrightarrow F_T,
\qquad(a,b)\longmapsto\alpha a+\beta b.
\]

Its lower-degree form follows by multiplication to degree \(T\), using the established exterior shadow argument. Above \(T\), the quotient \(F\) vanishes. The same injection gives

\[
\operatorname{Ann}_F(\alpha)=F_{\ge q-2},
\qquad
\operatorname{Ann}_F(\beta)=F_{\ge q-3}.
\tag{5}
\]

Thus, as graded exterior modules,

\[
\alpha F\cong R_\alpha\langle q-1\rangle,
\qquad
R_\alpha=E/(D,E_{\ge q-2}),
\]

\[
\beta F\cong R_\beta\langle q\rangle,
\qquad
R_\beta=E/E_{\ge q-3}.
\tag{6}
\]

One may use right exterior modules so that left multiplication by each coefficient is a module map. With left-module conventions, the shifted odd \(\beta\) summand carries the usual parity sign. The explicit formulas below retain that sign where needed.

## Absence of a tensor correction

The functor \(C_d\) is tensoring with \(C_d(E)\). For \(d\ge1\), the first part of its free presentation gives

\[
\operatorname{Tor}_1^E(C_d(E),Q)_r
\cong H_{d-1}^{r-1}(Q),
\tag{7}
\]

where the right side is universal-vector homology of polynomial degree \(d-1\) and exterior degree \(r-1\). For \(d=1\), the incoming term of that homology is absent, as required.

Full joint exactness below \(T\) makes (7) zero unless \(r=T+1\). At that degree,

\[
\operatorname{Tor}_1^E(C_d(E),Q)_{T+1}
=\frac{S_{d-1}\otimes Q_T}
{v(S_{d-2}\otimes Q_{T-1})}.
\tag{8}
\]

Because \(F_{>T}=0\), the analogous formula holds for the corresponding component with \(F\) in place of \(Q\). The map from that component to (8) is surjective: it is induced by the surjections \(F_T\to Q_T\) and \(F_{T-1}\to Q_{T-1}\). Consequently the connecting tensor correction for

\[
0\longrightarrow\alpha F\oplus\beta F
\longrightarrow F\longrightarrow Q\longrightarrow0
\]

vanishes in every degree. For \(d=0\), tensoring is the identity functor. Therefore, for every \(d\ge0\),

\[
\boxed{\quad
0\longrightarrow
C_d(R_\alpha)\langle q-1\rangle
\oplus C_d(R_\beta)\langle q\rangle
\xrightarrow{\ (\alpha,\beta)\ }
C_d(F)\longrightarrow C_d(Q)\longrightarrow0.
\quad}
\tag{9}
\]

This is an exact sequence, rather than just the right-exact sequence supplied automatically by tensoring.

For \(d=2\), both source factors have a particularly simple description. Since \(A\) and \(P\) are generated in exterior degree zero,

\[
C_2(R_\alpha)=P_{\le q-3},\qquad
C_2(R_\beta)=A_{\le h},
\tag{10}
\]

where the right sides mean quotient truncations, with all higher graded pieces set to zero. Put

\[
K=P_{\le q-3}\langle q-1\rangle
\oplus A_{\le h}\langle q\rangle.
\tag{11}
\]

Then (9) becomes

\[
0\longrightarrow K\xrightarrow{j}P\longrightarrow M\longrightarrow0,
\qquad j(a,b)=\alpha a+\beta b.
\tag{12}
\]

The level statements for \(P\) and \(A\) imply that both truncations in (11), and hence \(K\), are level in their top degree \(T\). In particular,

\[
K_q=P_1\oplus A_0,
\qquad
K_T=P_{q-3}\oplus A_h,
\qquad
K_{T-1}=P_{q-4}\oplus A_{h-1}.
\tag{13}
\]

## Penultimate socle map

Use a second universal vector \(y\in\operatorname{Sym}^1(W^*)\otimes W\) for the socle complex, leaving \(v\) in (1) unchanged. For a module \(V\) vanishing above degree \(T\), write

\[
H_y^1(V;T)=
\frac{W^*\otimes V_T}{yV_{T-1}}.
\tag{14}
\]

The long exact sequence of the universal-\(y\) complexes applied to (12), together with \(\operatorname{Soc}(K)_{T-1}=\operatorname{Soc}(P)_{T-1}=0\), gives

\[
\boxed{\qquad
\operatorname{Soc}(M)_{T-1}
\cong\ker\bigl[\Phi_{\mathrm{soc}}:
H_y^1(K;T)\longrightarrow H_y^1(P;T)\bigr].
\qquad}
\tag{15}
\]

The source and target are explicit:

\[
H_y^1(K;T)=
\frac{W^*\otimes P_{q-3}}{yP_{q-4}}
\oplus
\frac{W^*\otimes A_h}{yA_{h-1}},
\qquad
H_y^1(P;T)=\frac{W^*\otimes P_T}{yP_{T-1}}.
\tag{16}
\]

The map is induced by multiplication by \(\alpha\) and \(\beta\).

Concretely, let a socle class of \(M_{T-1}\) have a lift \(g\in P_{T-1}\). For a basis vector \(e_i\), exactness of (12) gives unique classes

\[
a_i\in P_{q-3},\qquad b_i\in A_h,
\qquad e_i g=\alpha a_i+\beta b_i\quad\text{in }P_T.
\tag{17}
\]

For polynomial representatives, (17) means

\[
e_i g=\alpha a_i+\beta b_i+v r_i
\quad\text{in }S_2\otimes F_T,
\qquad r_i\in S_1\otimes F_{T-1}.
\]

The connecting class is represented by \((\sum_i y_i a_i,\sum_i y_i b_i)\) in (16). Changing the lift by \(\alpha a+\beta b\) changes this pair by \((ya,-yb)\), which is zero in the displayed cokernel.

There is no additional untruncated closure condition on these two linear families. The identity \(y^2g=0\) takes values in degree \(T+1\), where \(P\) and \(K\) vanish. It therefore does not imply that \(\sum_i y_i a_i\) or \(\sum_i y_i b_i\) is a universal-vector cycle in the untruncated modules. This is the precise endpoint where a new penultimate socle can enter.

## Normal multiplication map

For a graded module \(V\) supported through \(T\), let

\[
\lambda_V:V_q\longrightarrow
\operatorname{Hom}_{\mathbb C}(E_h,V_T),
\qquad \lambda_V(c)(\varepsilon)=\varepsilon c.
\tag{18}
\]

Since \(P\) and \(K\) are level in degree \(T=q+h\), both \(\lambda_P\) and \(\lambda_K\) are injective. Indeed, every nonzero cyclic submodule of a finite graded module contains a socle element; levelness forces it to reach degree \(T\).

Using the identifications (13), write \(\mu=\lambda_K\). With left exterior multiplication and the displayed coefficient map \(j\), it has the concrete form

\[
\mu:P_1\oplus A_0\longrightarrow
\operatorname{Hom}(E_h,P_{q-3}\oplus A_h),
\qquad
\mu(a,b)(\varepsilon)=(\varepsilon a,-\varepsilon b),
\tag{19}
\]

because \(q\) and \(h\) are odd. This sign makes the multiplication square commute with \(j\).

Let

\[
\mathcal L_q=\ker\lambda_M
=\{c\in M_q:E_hc=0\text{ in }M_T\}.
\]

Taking degree \(q\) in (12), and applying \(\operatorname{Hom}(E_h,-)\) to its degree-\(T\) part, gives two short exact rows. The snake lemma, using the injectivity just proved, yields

\[
\boxed{\quad
\mathcal L_q\cong\ker\Phi_{\mathrm{nor}},
\quad
\Phi_{\mathrm{nor}}:
\frac{\operatorname{Hom}(E_h,P_{q-3}\oplus A_h)}
{\mu(P_1\oplus A_0)}
\longrightarrow
\frac{\operatorname{Hom}(E_h,P_T)}
{\lambda_P(P_q)}.
\quad}
\tag{20}
\]

The map is induced by \(j_T=(\alpha,\beta)\). In equivalent intersection form,

\[
\mathcal L_q\cong
\frac{\lambda_P(P_q)\cap
j_T\operatorname{Hom}(E_h,P_{q-3}\oplus A_h)}
j_T\mu(P_1\oplus A_0)}.
\tag{21}
\]

To see the identification directly, lift \(c\in\mathcal L_q\) to \(g\in P_q\). Every product \(\varepsilon g\) has a unique expression

\[
\varepsilon g
=\alpha A_g(\varepsilon)+\beta B_g(\varepsilon),
\qquad
A_g(\varepsilon)\in P_{q-3},\quad
B_g(\varepsilon)\in A_h.
\tag{22}
\]

The two coefficient lifts depend linearly on \(\varepsilon\). Changing \(g\) by an element of \(K_q\) changes this pair by \(\mu(K_q)\). Formula (22) therefore produces the class in the kernel of (20), and the snake lemma proves that every class in that kernel arises this way.

## Actual residual condition

The residual-placement condition has an intrinsic module formulation. Ambient universal-vector exactness gives an injection \(\delta:A\to S_3\otimes E\), raising exterior degree by one. Therefore

\[
\mathcal V=\bigl(\operatorname{Ann}_{A}(D,\alpha,\beta)\bigr)_q
\tag{23}
\]

is exactly the space of ambient potential classes whose residual \(\delta b\) lies in \(S_3\otimes J_{q+1}\). The actual compatible normal forms determine a subspace of \(\mathcal V\); equation (23) encodes residual placement, not all their additional coefficient rows.

The [invisible-potential elimination theorem](20261027-actual-invisible-potential-elimination.md) makes the reduction map \(\mathcal V\to M_q\) injective on the common generic open. In particular, a nonzero actual residual has a nonzero class \([g]\in M_q\). The normal obstruction vanishes exactly when this class belongs to \(\mathcal L_q\).

Equation (20) replaces that submodule by an explicit kernel involving the power quotient and the two actual coefficient images. It does not show that this kernel is zero or that the actual residual subspace avoids it. The unproved assertion is now an intersection with the kernel of \(\Phi_{\mathrm{nor}}\), retaining the actual normal-form conditions. No levelness statement for \(C_2(E/(D,\alpha))\) is assumed.

## Full coefficient scope

The accompanying [full even-coefficient promotion](20261027-symplectic-quotient-cartan-level.md#full-even-coefficient-promotion) provides one nonempty open of arbitrary \(D\in E_{q-3}\) on which every \(C_d(E/(D))\) is level of degree \(T\). Intersect it with the already established full-triple joint-injection, joint-exactness, and potential-faithfulness opens. These opens are nonempty in the same irreducible coefficient space, and the power witness retains its separate coefficient fiber.

All module statements (4)--(23) therefore hold on one nonempty full \((D,\alpha,\beta)\) open as well. Their proofs use central invertibility, joint multiplication injection, uniform vector exactness, and levelness of \(C_d(E/(D))\); after those inputs have been supplied, no identity specific to \(L^s\) remains. The relation of an actual residual to the leading normal map retains its power-based normal form as stated above. This promotion does not show that \(\ker\Phi_{\mathrm{nor}}\) vanishes.
