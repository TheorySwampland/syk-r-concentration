# An exact extension criterion for a strong quintic on 25 variables

Date: 2026-10-06. Author: Lacia. Status: analytic reduction prepared for fresh review. The physical extension pairing and the excluded subfamily below are proved. Its determinant nonvanishing, an actual strong25 seed, and RC38 remain unresolved. No rank trial, large differential matrix, or historical certificate replay was performed.

## Target and accepted input

Work over a field of characteristic zero. For an odd form \(C\in\Lambda^5V\), write

\[
H_C^j=\frac{\ker(C\wedge-:\Lambda^jV\to\Lambda^{j+5}V)}{C\wedge\Lambda^{j-5}V}.
\]

Strong25 means cohomology supported in degrees \(11,12,13,14\). The Euler characteristics then force the profile

\[
(2250000,3640625,3640625,2250000).
\tag{1}
\]

Generic support contained in \([10,15]\) is already accepted; it does not establish strong25. In degree ten, the full exterior pairing has dimension

\[
\binom{25}{10}=3268760.
\]

When lower exactness holds, its incoming image has dimension

\[
\binom{25}{5}-1=53129,
\]

and the required nonsingular quotient has dimension \(3215631\). In particular, full invertibility of the exterior pairing is not the target.

The accepted [quadratic inheritance and 24/25-variable construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md), with its [complete fresh review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md), supplies an actual strong quintic \(D\) on a 21-dimensional space \(V\) and an actual quadratic \(L\in\Lambda^2V\) such that

\[
U_i=H_D^{9+i},\qquad
(\dim U_0,\dim U_1,\dim U_2,\dim U_3)=(a,b,b,a),
\]

\[
a=171875,\qquad b=278125,
\qquad L:U_0\hookrightarrow U_2.
\tag{2}
\]

Exterior duality makes \(L:U_1\twoheadrightarrow U_3\). Put

\[
R=\ker(L:U_1\to U_3),\qquad \dim R=b-a=106250.
\tag{3}
\]

Choose \(X=\langle x_1,x_2,x_3\rangle\), write \(t=x_1x_2x_3\), and take the accepted actual quintic

\[
F=D+tL\in\Lambda^5(V\oplus X).
\tag{4}
\]

Its cohomology is confined to degrees 10 through 14, with profile

\[
(621875,1628125,2012500,1628125,621875).
\tag{5}
\]

All these spaces are cohomology quotients with incoming boundaries retained. No arbitrary matrix is substituted for an exterior multiplication action.

## Archive comparison

The bounded archive check found no accepted strong25 witness. The accepted [four-spectator fixed-cone and gauge criterion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-four-spectator-fixed-cone-and-gauge-primary.md) already reduces a different physical slice to a \(965625\)-dimensional first-order condition. The [quadratic-port primitive criterion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic-quadratic-port-primitive-secondary-criterion.md) and [two-auxiliary quotient reduction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic21-two-auxiliary-quotient-skew-reduction.md) also retain the true boundary quotient and secondary action. None supplies the determinant needed below.

The present slice takes (4) first and uses three independent cubic and three independent quadratic coefficients in one additional-variable extension. Positive \(X\)-degree makes its action exact on the explicit cohomology model, rather than a first-order approximation. It is a restricted slice of the full 25-variable coefficient space. Failure of a subfamily within it does not obstruct unrestricted strong25.

## Exact physical pairing

Fix the volume convention with the 21 old coordinates first, followed by \(x_1,x_2,x_3\). Write

\[
\chi_i=\iota_{x_i^*}t,\qquad \chi_i x_j=\delta_{ij}t.
\]

For actual old forms \(P_i\in\Lambda^3V\), \(Q_i\in\Lambda^2V\), and \(v\in V\), set

\[
A=\sum_{i=1}^3P_i x_i+\sum_{i=1}^3Q_i\chi_i+vt,
\qquad C=F+wA.
\tag{6}
\]

Thus \(A\) has degree four and strictly positive \(X\)-degree. For fixed \(D,L\), its coefficient space has dimension

\[
3\binom{21}{3}+3\binom{21}{2}+21=4641.
\]

There is a canonical identification

\[
H_F^{10}\cong R\oplus(U_0\otimes X).
\tag{7}
\]

Here is a representative-level description. For a \(D\)-cycle \(r\in\Lambda^{10}V\) representing a class in \(R\), choose \(\beta\in\Lambda^7V\) with \(Lr=D\beta\). Then

\[
\widehat r=r+t\beta
\tag{8}
\]

is an \(F\)-cycle, since \(Dt=-tD\). The class is independent of the choice of \(\beta\), because \(H_D^7=0\). Replacing \(r\) by \(r+D\gamma\) permits replacing \(\beta\) by \(\beta+L\gamma\), and changes (8) by \(F\gamma\). For \(\alpha\in U_0\), the cycle \(\alpha x_i\) gives the other summand. There are no old cohomology groups in degrees eight or seven to give further degree-ten summands. This also follows from the cone of \(tL\) on \(H_D\otimes\Lambda X\).

Define the actual symmetric pairing

\[
\mathcal B_A(s,s')=\operatorname{top}_{V\oplus X}(A\widehat s\widehat{s'}),
\qquad s,s'\in H_F^{10}.
\tag{9}
\]

It is well defined on cohomology because \(A\) is even and commutes with \(F\): an \(F\)-boundary paired with an \(F\)-cycle gives zero. Every correction term \(t\beta\) in (8) is killed by \(A\), since \(A\) has positive \(X\)-degree. Consequently (9) has the following literal block formula on (7):

\[
\mathcal B_A=
\begin{pmatrix}
V_v&Q^{\mathsf T}\\
Q&K_P
\end{pmatrix},
\tag{10}
\]

where

\[
V_v(r,r')=\operatorname{top}_V(vrr'),
\tag{11}
\]

\[
\mathcal B_A(r,\alpha x_j)=\operatorname{top}_V(Q_jr\alpha),
\tag{12}
\]

\[
K_P(\alpha x_j,\beta x_k)
=-\sum_{i=1}^3\epsilon_{ijk}\operatorname{top}_V(P_i\alpha\beta).
\tag{13}
\]

The minus sign in (13) comes from moving \(x_i\) past the old degree-nine form \(\alpha\). Both \(\operatorname{top}_V(P_i\alpha\beta)\) and \(\epsilon_{ijk}\) are alternating, so their product is symmetric. Formulas (11) and (12) use the same old-first orientation. Reordering the old and auxiliary factors only changes the corresponding coefficient conventions.

There is no omitted transferred correction: in any transfer based on the \(D\)-complex, an insertion of \(tL\) together with an insertion of \(A\) has \(X\)-degree at least four and vanishes. The representative computation above proves the exact pairing without relying on a transfer choice.

## Equivalence with strongness in this slice

The one-variable cone for \(C=F+wA\) gives a short exact sequence

\[
0\longrightarrow
\operatorname{coker}(A:H_F^{j-5}\to H_F^{j-1})
\longrightarrow H_C^j
\longrightarrow
\ker(A:H_F^j\to H_F^{j+4})
\longrightarrow0.
\tag{14}
\]

By (5), all \(H_C^j\) vanish for \(j<10\), and

\[
H_C^{10}\cong\ker(A:H_F^{10}\to H_F^{14}).
\tag{15}
\]

The perfect cohomological volume pairing in dimension \(24\) identifies \(H_F^{14}\) with the dual of \(H_F^{10}\); under this identification the map in (15) is precisely (9). Since \(C\) lives in dimension \(25\), exterior duality gives the matching upper-degree vanishing. Therefore

\[
\boxed{C\text{ in (6) is strong}
\quad\Longleftrightarrow\quad
\det\mathcal B_A\ne0.}
\tag{16}
\]

The determinant in (16) has size \(621875\). It concerns the actual bottom cohomology of \(F\), not the full exterior space of degree ten. Its nonvanishing would automatically supply a strong25 form with all incoming boundaries present and profile (1). No point with nonzero determinant is constructed here.

## Forced quadratic condition

The complete [four-quadratic companion](strong-quintic25-four-quadratic-reduction.md) proves a useful obstruction and a smaller exact reduction. The essential consequence for (10) is as follows.

Take \(v\ne0\), put \(W=V/\mathbf Cv\), and let \(B\in\Lambda^5W\) be the image of \(D\). Strongness of \(D\) forces the hyperplane profile

\[
(h_B^8,h_B^9,h_B^{10},h_B^{11},h_B^{12})
=(47500,124375,153750,124375,47500).
\tag{17}
\]

Write \(E=H_B^9\). The cone provides a surjection \(\pi:U_0\twoheadrightarrow E\) and injection \(j:E\hookrightarrow U_1\), with \(j\pi=\mu_v|_{U_0}\). Moreover,

\[
\operatorname{rad}(V_v\text{ on }U_1)=j(E)=vU_0.
\]

Let \(\bar L,\bar Q_i\) denote the quotient quadratics on \(W\). Their pairings on \(E\) are alternating, and

\[
R\cap j(E)=j\ker(\bar L:E\to E^*).
\tag{18}
\]

Since \(\dim E=124375\) is odd, the kernel in (18) is always nonzero. A class in this kernel also killed by all three \(\bar Q_i\) is in the radical of the entire matrix (10), independently of all three cubics. Thus a necessary condition for (16) is the actual simultaneous injection

\[
E\longrightarrow(E^*)^4,
\qquad
\gamma\longmapsto
(\bar L\gamma,\bar Q_1\gamma,\bar Q_2\gamma,\bar Q_3\gamma).
\tag{19}
\]

In particular, zero quadratic cross blocks can never succeed. This includes \(Q_i=0\), and also \(Q_i\in\mathbf CL\), because \(Lr=0\) for \(r\in R\). If \(v=0\), zero cross blocks fail directly since the entire nonzero space \(R\) is then radical. These are obstructions only to the specified subfamilies of (6).

When \(\ell=\bar L\) is symplectic, the companion identifies the first kernel in (19) with the radical of the actual alternating form

\[
\tau_\ell([\beta],[\delta])
=\operatorname{top}_W\bigl((\ell^{-1}(B\beta))B\delta\bigr)
\tag{20}
\]

on

\[
M=\Lambda^6W/(B\Lambda^1W+\ell\Lambda^4W),
\qquad \dim M=33895.
\tag{21}
\]

Here \(\ell^{-1}\) is only the inverse \(\Lambda^{11}W\to\Lambda^9W\), and all operations are literal exterior multiplication. One obtains exactly

\[
\operatorname{rad}\tau_\ell
\cong\ker(\ell:H_B^9\to H_B^{11}).
\tag{22}
\]

On the accepted generic strong21 quotient-avoidance open, every nonzero class in this kernel imposes at least fourteen independent conditions on a quadratic coefficient. Thus the additional, unproved bound \(\operatorname{corank}\tau_\ell\le41\) would allow three further actual quadratics to satisfy (19), by projective incidence. Even that would establish only a necessary part of (16); the remaining cubic and quadratic pairing still needs a nonsingularity proof.

## Explicit repair of an invariant defect

A separate [spin-two companion](strong-quintic25-spin-two-repair.md) gives a different exact conditional route. It uses the physical \(SL_2\)-representation

\[
V_6\oplus4V_1,\qquad V_j=\operatorname{Sym}^{2j}\mathbb C^2,
\]

of total dimension \(25\). Every invariant quintic on this space has a fixed spin-\(25\) module of dimension \(51\) embedded in \(H^{10}\). It cannot be an incoming boundary, because \(\Lambda^5(V_6\oplus4V_1)\) has maximum spin weight 20.

Let \(\eta_z\) be the wedge of the five weight-zero vectors, one from each summand. The explicit rational physical quintic

\[
\eta_2=
\left[\prod_{j=3}^{10}
\frac{\mathcal C-j(j+1)}{6-j(j+1)}\right]\eta_z
\tag{23}
\]

uses the Casimir normalized to eigenvalue \(j(j+1)\) on spin \(j\). Its spin-two projection is nonzero, and its paired restriction to the protected module is, under invariant duality, a nonzero scalar multiple of

\[
3J_z^2-650.
\]

Its eigenvalues \(3m^2-650\), \(m=-25,\ldots,25\), are all nonzero. Thus this actual coefficient direction repairs the entire protected module.

Precisely, if an actual invariant \(C_0\) has \(H_{C_0}^j=0\) for \(j<10\) and \(H_{C_0}^{10}\) equal to exactly this \(51\)-dimensional module, then \(C_0+t\eta_2\) is strong for generic \(t\). The companion proves this with a \(3215631\)-dimensional minor whose leading coefficient has order \(t^{51}\), retaining the moving incoming image of dimension \(53129\). The necessary invariant baseline has not been constructed or proved to exist. The unconditional repair of one module does not imply that it is the full defect.

## Remaining existence problem

Equation (16) is an exact physical coefficient criterion of size \(621875\), with the necessary quotient-quadratic test (19) and exact smaller alternating reduction (22). The spin-two route has an explicit physical repair and a precise unresolved invariant-baseline hypothesis. Neither route establishes strong25.

The separately reviewed [odd-auxiliary bridge](quintic38-odd-auxiliary-parity.md) and its [fresh review](quintic38-odd-auxiliary-parity-review.md) show that a new strong25 seed alone would suffice for RC38 after exchanging the old and auxiliary blocks. That consequence remains conditional here.

The two companions received contributor component checks during derivation. Those checks are not a fresh whole-source review of this main note or its assembled dependency chain. The parent will request such a review before treating these analytic reductions as accepted. No aggregate, input, or previously frozen source was edited.
