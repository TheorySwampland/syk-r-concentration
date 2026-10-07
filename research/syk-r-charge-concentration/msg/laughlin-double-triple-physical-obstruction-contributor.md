# Laughlin double-triple physical obstruction

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction/jet_lift_audit`. Independent component contributor and whole-source reviewer: `/root/linear_u_koszul_construction/jet_lift_audit/double_triple_coefficient`. Status: completed bounded contributor derivation. This note records an obstruction to one proposed restriction, not a cohomology calculation.

For \(q=3\) and every odd \(m\ge9\), this note constructs an actual physical alternating source with nonzero first double jet that satisfies the cross-divisibility condition, has triple vanishing order at least \(2m\), and annihilates the entire outgoing double-triple coefficient of bidegree \((3,3)\). Thus this outgoing coefficient, even together with those source conditions, cannot force the first double jet to vanish. No assertion is made that the constructed source is a cycle.

## Setup

Fix odd \(m\ge9\), and put
\[
V=\mathbb C[z]_{\le 2m},\qquad
C(z_1,z_2,z_3)=\Delta_3(z_1,z_2,z_3)^m,
\qquad \alpha\in\Lambda^4V.
\tag{1}
\]
Throughout, \([ij]=z_j-z_i\) in the affine chart, and \(\Delta_n=\prod_{i<j}[ij]\). The exterior product uses the increasing Slater convention: evaluate it as the sum over order-preserving shuffles with their permutation signs.

For the first diagonal jet, use
\[
j_t\alpha(u,v)=\lim_{\theta\to0}
\frac{\alpha(u,v,t+\theta,t-\theta)}{-2\theta}.
\tag{2}
\]
Write the two-pair expansion as
\[
\begin{aligned}
\alpha(s+\eta,s-\eta,t+\theta,t-\theta)
=4\eta\theta\bigl(&B(s,t)+\eta^2J_s(s,t)+\theta^2J_t(s,t)\\
&+\eta^2\theta^2J_{st}(s,t)+\cdots\bigr).
\end{aligned}
\tag{3}
\]
Here \(B=j_sj_t\alpha\). The symbols \(J_s,J_t,J_{st}\) denote normal coefficients; subscripts on \(B\), such as \(B_s\) or \(B_{st}\), denote center derivatives. Other higher even normal powers are included in the ellipsis. They cannot enter the coefficient considered below.

For deviations \(a=(a_1,a_2,a_3)\) and \(b=(b_1,b_2,b_3)\), define the outgoing restriction \(\mathcal R_C(\alpha;s,t,y)\) by
\[
\begin{aligned}
&[(\deg_a,\deg_b)=(3,3)]\,
(C\wedge\alpha)(s+a_1,s+a_2,s+a_3,
t+b_1,t+b_2,t+b_3,y)\\
&\hspace{35mm}=\Delta_3(a)\Delta_3(b)\,
\mathcal R_C(\alpha;s,t,y).
\end{aligned}
\tag{4}
\]
Alternation in each triple makes this coefficient well-defined. An actual cycle necessarily satisfies \(\mathcal R_C(\alpha)=0\).

## Double-triple coefficient

Suppose for this section that \(\alpha\) has total vanishing order at least five whenever any three of its variables coalesce. At bidegree \((3,3)\), an occupancy with no \(C\)-slot in one of the triples vanishes by this hypothesis. An occupancy with at least two \(C\)-slots in a triple vanishes because the corresponding factor of \(C\) has order at least \(m>3\). Therefore the only surviving occupancy has one \(C\)-slot in each triple and its third slot at \(y\).

Set
\[
f(s,t,y)=C(s,t,y)
=\bigl((t-s)(y-s)(y-t)\bigr)^m.
\tag{5}
\]
There are exactly nine surviving shuffles. If \(i,j\in\{1,2,3\}\) specify the selected position in the \(s\)- and \(t\)-triple, their shuffle sign is \((-1)^{i+j}\), since the selected output positions are \(i,3+j,7\). Consequently they are the product of the ordinary three-term cofactor sums in the two triples.

For one such sum, let the selected factor be \(h(s+a_i)\), and write the complementary pair as its difference times

\[
A\!\left(s+\frac{a_j+a_k}{2}\right)
+\frac{(a_j-a_k)^2}{4}
J\!\left(s+\frac{a_j+a_k}{2}\right)+\cdots .
\]
Its homogeneous degree-three part is
\[
\frac{\Delta_3(a)}8
\left(hA''-4h'A'+4h''A-6hJ\right).
\tag{6}
\]
For example, evaluating the homogeneous alternant at \(a=(0,1,2)\) gives the coefficients in (6); alternation and degree three then determine it for every \(a\).

Introduce bilinear differential operators
\[
D_s=2\partial_s^{(f)}-\partial_s^{(\alpha)},
\qquad
D_t=2\partial_t^{(f)}-\partial_t^{(\alpha)}.
\]
The superscripts specify the factor differentiated. Thus \(D_s^2(fB)=4f_{ss}B-4f_sB_s+fB_{ss}\); the same convention applies with \(B\) replaced by a normal coefficient. Applying (6) independently to both triples gives the exact identity
\[
\boxed{
64\mathcal R_C(\alpha)
=D_s^2D_t^2(fB)
-6D_t^2(fJ_s)-6D_s^2(fJ_t)+36fJ_{st}.
}
\tag{7}
\]
The factor \(1/64\) and the signs agree with (2), (3), and the increasing Vandermonde convention. Only the vanishing of (7) will be used.

## Pole elimination

Put \(\delta=s-t\), and divide (7) by \(f\) over the rational function field. The resulting expression has poles in \(y\) only at \(s,t\), of order at most two, and is finite at infinity. Its double poles vanish exactly when
\[
\begin{aligned}
6J_s&=B_{ss}-\frac{8m}{\delta}B_s
+\frac{8m(2m-1)}{\delta^2}B,\\
6J_t&=B_{tt}+\frac{8m}{\delta}B_t
+\frac{8m(2m-1)}{\delta^2}B.
\end{aligned}
\tag{8}
\]
For example, write \(f=(y-s)^mg\). The coefficient of \((y-s)^{-2}\) in \(64\mathcal R_C(\alpha)/f\) is
\[
4m(m-1)\left[
B_{tt}-4A_tB_t+4(A_t^2+\partial_tA_t)B-6J_t
\right],
\quad
A_t=\left.\frac{g_t}{g}\right|_{y=s}
=-\frac{2m}{\delta}.
\tag{9}
\]
This gives the second equation in (8); exchanging \(s,t\) gives the first.

Define the center differential operator
\[
\begin{aligned}
Q_mB={}&-B_{sstt}
+\frac{8m}{\delta}(B_{stt}-B_{sst})\\
&-\frac{8m(2m-1)}{\delta^2}(B_{ss}+B_{tt})
+\frac{48m(m+1)}{\delta^2}B_{st}\\
&+\frac{16m(5m^2+5m-3)}{\delta^3}(B_s-B_t)
-\frac{16m^2(7m^2+10m-3)}{\delta^4}B.
\end{aligned}
\tag{10}
\]
After substituting (8), including all derivatives of \(J_s,J_t\) appearing in (7), the complete rational identity is
\[
\begin{aligned}
\frac{64\mathcal R_C(\alpha)}{f}
={}&36J_{st}+Q_mB\\
&-\frac{16m^2(m-5)}{\delta^3}
\left[
\frac{\delta B_t+(4m-2)B}{y-s}
+\frac{\delta B_s-(4m-2)B}{y-t}
\right].
\end{aligned}
\tag{11}
\]
Here and in (9), a rational identity on the distinct-point locus determines the original polynomial identity after denominators are cleared.

The calculation of (11) can be reproduced without any expansion of a high-degree polynomial. Set \(R_{ab}=f_{s^at^b}/f\), begin with \(R_{00}=1\), and use
\[
\begin{aligned}
\ell_s&=\frac{m}{\delta}-\frac{m}{y-s},
&\ell_t&=-\frac{m}{\delta}-\frac{m}{y-t},\\
R_{a+1,b}&=\partial_sR_{ab}+\ell_sR_{ab},
&R_{a,b+1}&=\partial_tR_{ab}+\ell_tR_{ab}.
\end{aligned}
\tag{12}
\]
Only \(0\le a,b\le2\) are needed. The first term in (7), divided by \(f\), is
\[
\sum_{a,b=0}^{2}
\binom2a\binom2b2^{a+b}(-1)^{a+b}
R_{ab}\,B_{s^{2-a}t^{2-b}}.
\tag{13}
\]
Use the corresponding one-variable sums for the two normal-coefficient terms, then substitute (8). Collecting the constant and the two simple poles yields precisely (10), (11). Exact symbolic differentiation with indeterminate \(m\) also verified this identity coefficientwise in \(B\) and its center derivatives.

Since \(m\ge9\), vanishing of the two simple residues in (11) implies
\[
\delta B_t+(4m-2)B=0,
\qquad
\delta B_s-(4m-2)B=0.
\tag{14}
\]
The first consequence is \(B_s+B_t=0\); the remaining equation then gives
\[
B=c\delta^{4m-2}
\tag{15}
\]
for a constant \(c\). This is a surviving mode, not a vanishing conclusion. Substitution into (8) and (10) gives
\[
\begin{aligned}
J_s=J_t&=-(2m-1)c\delta^{4m-4},\\
Q_mB&=8(m-1)(2m^3-18m^2-14m+15)c\delta^{4m-6}.
\end{aligned}
\tag{16}
\]
The remaining constant part of (11) requires
\[
J_{st}
=-\frac{2(m-1)(2m^3-18m^2-14m+15)}9
c\delta^{4m-6}.
\tag{17}
\]
For comparison, at \(m=5\) both simple residues in (11) vanish identically. That parameter is not needed for the construction below.

## Physical realization

Return to four source coordinates. Homogeneously, \([ij]\) is the invariant bracket of two binary spinors. Define
\[
A=[12][34],\qquad E=[13][24],\qquad D=[14][23],
\qquad A-E+D=0,
\tag{18}
\]
and put
\[
I=A^2+E^2+D^2,
\qquad
J=(A+E)(E+D)(D-A).
\tag{19}
\]
Both \(I\) and \(J\) are symmetric under \(S_4\). Indeed, the adjacent transpositions \((12)\) and \((34)\) send \((A,E,D)\) to \((-A,D,E)\), while \((23)\) sends it to \((E,A,-D)\); the expressions in (19) are invariant under these transformations. Also \(\Delta_4=AED\) is alternating.

Define
\[
\alpha_0=\Delta_4 JI^{m-3},
\qquad
\alpha_1=\Delta_4^3JI^{m-6}.
\tag{20}
\]
These are genuine physical sources. Each of \(A,E,D\) has homogeneous degree one in each of the four spinors, so \(I,J,\Delta_4\) have respective degrees two, three, three in each slot. Consequently the separate degrees of the two sources are
\[
3+3+2(m-3)=2m,
\qquad
9+3+2(m-6)=2m.
\tag{21}
\]
Their exponents are nonnegative for the stated range of \(m\), and dehomogenization gives alternating polynomials with separate degree at most \(2m\), hence elements of \(\Lambda^4V\). The construction is \(SL_2\)-invariant.

Both sources vanish to total order at least \(2m\) when any three source coordinates coalesce. Each matching product \(A,E,D\) contains an internal bracket of those three coordinates and thus has order at least one. Therefore \(I\) has order at least two, \(J\) at least three, and \(\Delta_4\) at least three. Applying these bounds to (20) gives respectively \(3+3+2(m-3)=2m\) and \(9+3+2(m-6)=2m\). In particular, the hypothesis used to derive (7) is satisfied.

To calculate all four normal coefficients, set
\[
\delta=s-t,\qquad
R=\delta^2-\eta^2-\theta^2,
\qquad Z=2\eta\theta,
\qquad c=2^{m-2}.
\tag{22}
\]
At the two-pair configuration from (3), one has \(A=2Z\), \(E=R+Z\), \(D=R-Z\). Thus the following are exact polynomial identities:
\[
\begin{aligned}
\frac{\alpha_0}{4\eta\theta}
&=cR(R^2-Z^2)(R^2-9Z^2)(R^2+3Z^2)^{m-3},\\
\frac{\alpha_1}{4\eta\theta}
&=\frac c2Z^2R(R^2-Z^2)^3(R^2-9Z^2)(R^2+3Z^2)^{m-6}.
\end{aligned}
\tag{23}
\]
Expanding only the needed normal orders gives
\[
\begin{array}{c|cccc}
 &B&J_s&J_t&J_{st}\\ \hline
\alpha_0&
c\delta^{4m-2}&
-(2m-1)c\delta^{4m-4}&
-(2m-1)c\delta^{4m-4}&
(4m^2+6m-74)c\delta^{4m-6}\\
\alpha_1&0&0&0&2c\delta^{4m-6}.
\end{array}
\tag{24}
\]
For instance, the first line of (23), through order \(Z^2\), is \(c[R^{2m-1}+(3m-19)R^{2m-3}Z^2]+O(Z^4)\). Its mixed normal coefficient is therefore \(c[(2m-1)(2m-2)+4(3m-19)]\delta^{4m-6}\), as in (24).

Set
\[
\lambda=-\frac{2(m^4-10m^3+11m^2+28m-174)}9,
\qquad
\boxed{\alpha_*=\alpha_0+\lambda\alpha_1.}
\tag{25}
\]
Its first three entries in (24) already satisfy (8), (14). The fourth satisfies (17), because
\[
36\bigl(4m^2+6m-74+2\lambda\bigr)
+8(m-1)(2m^3-18m^2-14m+15)=0.
\tag{26}
\]
Equations (11) and (26) prove the exact polynomial identity
\[
\boxed{\mathcal R_C(\alpha_*;s,t,y)=0,\qquad
j_sj_t\alpha_*=2^{m-2}(s-t)^{4m-2}\ne0.}
\tag{27}
\]

Finally, write \(Q(u,v;t)=(t-u)(t-v)\). At a single pair diagonal, \(A=0\), \(E=D=Q\), \(I=2Q^2\), and \(J=2Q^3\). Since the first jet of \(\alpha_1\) is zero, (2) yields
\[
\boxed{
j_t\alpha_*(u,v)
=2^{m-2}(v-u)Q(u,v;t)^{2m-1}.
}
\tag{28}
\]
This is divisible by \(Q^{m-1}\), yet its generic ordinary-pair valuation at \(u=v\) is exactly one. Thus it fails the desired stronger ordinary divisor \(\Delta_2(u,v)^m\). It meets the physical degree bound: its separate \(u,v\) degrees are \(2m\), and its \(t\)-degree is \(4m-2\).

## Scope and verification

The construction proves that the single outgoing restriction (4), even combined with actual physical source realization, cross divisibility, and triple vanishing of order at least \(2m\), does not force the first double jet to vanish. This \(q=3\) example already rules out a uniform sufficiency assertion for that restriction. The obstruction applies in particular to the nontriangular odd \(m\ge9\) subfamily, but the calculation does not need nontriangularity.

No assertion is made that \(C\wedge\alpha_*=0\). The source satisfies one full polynomial restriction of the outgoing equation; other outgoing coefficients may be nonzero. The result establishes neither a cohomology class nor a counterexample to RC, and it supplies no new generic RC case.

The one-triple coefficient, the double-triple differential expression, the pole elimination, the invariant source construction, and all four normal coefficients were independently checked by the component contributor. The author separately verified the complete arbitrary-\(B\) rational identity (11) using (12), (13), and independently recomputed (16), (26) from the raw expression (7) with symbolic \(m\). These were exact bounded symbolic identities, not parameter scans, rank experiments, or certificate replays.
