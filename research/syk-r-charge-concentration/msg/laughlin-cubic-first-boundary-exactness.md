# Cubic Laughlin exactness at the first incoming degree

Date: 2026-10-08. Author: /root/generic_rc_independent_reset, with the transverse operator, local elimination, and full rational-kernel extension derived and independently checked by /root/generic_rc_independent_reset/generic_descent_check, /root/linear_u_koszul_construction, and /root. Status: complete contributor proof, awaiting separate whole-source review.

Let \(m\ge5\) be odd, let \(V_m=\operatorname{Sym}^{2m}\mathbb C^2\), and identify \(C_m\in\Lambda^3V_m\) with the alternant
\[
\Delta(x)^m,\qquad
\Delta(x)=\prod_{1\le i<j\le3}(x_j-x_i).
\]
Then
\[
\ker\!\left(C_m\wedge-:\Lambda^3V_m\longrightarrow\Lambda^6V_m\right)
=\mathbb C C_m.
\tag{1}
\]
Thus the actual exterior complex has \(H^3_{C_m}=0\). The right-hand side is precisely the incoming image from \(\Lambda^0V_m\); it is not discarded during the argument.

## Normalized source

Write a source alternant as
\[
\alpha(x)=\Delta(x)^mR(x).
\tag{2}
\]
Because \(\alpha\) and \(\Delta^m\) are alternating, \(R\) is symmetric and rational, with poles only on the three pair diagonals. The polynomial \(\alpha\) has degree at most \(2m\) in each variable. Hence \(R\), as a rational function of any one variable over the other two, has degree at infinity at most zero.

We will prove a statement on the full rational ring
\[
\mathscr R=\mathbb C[x_1,x_2,x_3,\Delta^{-1}]^{S_3},
\qquad E=\sum_i\partial_i.
\tag{3}
\]
The two operators extracted below have common kernel exactly the constants in \(\mathscr R\), without a rectangle or finite-dimensionality hypothesis. Applied to (2), this leaves precisely the incoming line \(R=1\). That line is present because the exterior degree of \(C_m\) is odd, so \(C_m\wedge C_m=0\).

## Actual transverse coefficient

Put \(g=2m\), \(d_{ij}=x_i-x_j\), \(w_{ij}=g/d_{ij}^2\), and \(D_i=\partial_i\). Define
\[
I=D_1D_2D_3+w_{12}D_3+w_{13}D_2+w_{23}D_1.
\tag{4}
\]
Let
\[
B_R(\epsilon)=\Delta(x)^{-2m}
\Delta(x+\epsilon)^m\Delta(x-\epsilon)^mR(x-\epsilon),
\qquad
J_1R=-[\epsilon_1^3\epsilon_2\epsilon_3]B_R.
\tag{5}
\]
The expansions are formal at distinct \(x_i\), so all rational denominators in \(R(x-\epsilon)\) are invertible there.

If the actual exterior product \(C_m\wedge\alpha\) vanishes, then
\[
IR=0,\qquad J_1R=0.
\tag{6}
\]
To verify that these are constraints on the actual map, evaluate its alternating shuffle at the six variables
\[
(x_1+\epsilon_1,x_1-\epsilon_1,
x_2+\epsilon_2,x_2-\epsilon_2,
x_3+\epsilon_3,x_3-\epsilon_3).
\]
Any assignment other than one member of each pair to the \(C_m\)-block puts a complete pair inside that block. Its polynomial contribution is divisible by \(\epsilon_j^m\) for that pair. It cannot contribute to either coefficient \(\epsilon_1\epsilon_2\epsilon_3\) or \(\epsilon_1^3\epsilon_2\epsilon_3\), since all requested exponents are less than \(m\). This uses the actual polynomial source \(\alpha\); no pole estimate for an unbalanced assignment is assumed.

There are eight balanced assignments. Exchanging the choice in any pair reverses the shuffle sign and replaces the corresponding \(\epsilon_i\) by \(-\epsilon_i\). Every exponent under consideration is odd, so all eight coefficient contributions agree. In the convention \(C_m\wedge\alpha\) with increasing Slater bases, their sum is \(-8\) times the coefficient of \(\Delta(x+\epsilon)^m\Delta(x-\epsilon)^mR(x-\epsilon)\). Its \(\epsilon_1\epsilon_2\epsilon_3\) coefficient is \(-\Delta^{2m}IR\), and (5) defines the other with the same minus sign. Thus the two actual shuffle coefficients are \(8\Delta^{2m}IR\) and \(8\Delta^{2m}J_1R\), proving (6).

The extra condition can be expressed by a third-order operator:
\[
\begin{aligned}
K_1={}&w_{12}D_3D_1^2+w_{13}D_2D_1^2
+\frac{2w_{12}}{d_{12}}D_3D_1
+\frac{2w_{13}}{d_{13}}D_2D_1
+3w_{12}w_{13}D_1 .
\end{aligned}
\tag{7}
\]
Every coefficient in (7) is on the left; all displayed derivatives act only on the input. The exact identity is
\[
6J_1=\bigl(D_1^2-3(w_{12}+w_{13})\bigr)\circ I+2K_1.
\tag{8}
\]
The first term is operator composition: \(D_1^2\) also differentiates the coefficients of \(I\).

For an explicit check of (8), work modulo \((\epsilon_1^4,\epsilon_2^2,\epsilon_3^2)\). For \(j=2,3\), the pair factor in \(B_R\) is
\[
\left(1-\frac{(\epsilon_1-\epsilon_j)^2}{d_{1j}^2}\right)^m
=1-\frac{m\epsilon_1^2}{d_{1j}^2}
+\frac{2m\epsilon_1\epsilon_j}{d_{1j}^2}
-\frac{2m(m-1)\epsilon_1^3\epsilon_j}{d_{1j}^4},
\tag{9}
\]
while the remaining pair factor is \(1+2m\epsilon_2\epsilon_3/d_{23}^2\). Multiplying these factors and the Taylor series of \(R(x-\epsilon)\), then using \(D_1w_{1j}=-2w_{1j}/d_{1j}\) and \(D_1^2w_{1j}=6w_{1j}/d_{1j}^2\), gives (8). Equations (6) and (8) imply
\[
K_1R=0.
\tag{10}
\]
Both \(I\) and \(K_1\) kill constants, as required for the incoming line.

## Translation-invariant vector

**Rational lemma.** For any \(g\in\mathbb C\setminus\{0\}\), the operators (4) and (7), with \(w_{ij}=g/d_{ij}^2\), satisfy
\[
\{R\in\mathscr R:IR=K_1R=0\}=\mathbb C.
\]

Their coefficients are translation invariant, so \(E\) preserves their common kernel. They are homogeneous operators of degrees \(-3\) and \(-5\), respectively, so that kernel is graded. Each element of \(\mathscr R\) has a finite homogeneous decomposition, by writing it as a polynomial divided by a power of the homogeneous polynomial \(\Delta\). Moreover \(E\) is locally nilpotent on \(\mathscr R\), because \(E\Delta=0\).

We first classify nonzero homogeneous common-kernel vectors satisfying \(ER=0\); no restriction on their degree is assumed.

Suppose \(R\) has a pole. Since its only possible pole divisors are pair diagonals and \(R\) is symmetric, it has a pole at \(x_1=x_2\). Use
\[
u=x_1-x_2,\qquad v=(x_1+x_2)/2-x_3.
\]
Translation invariance makes \(R\) a rational function of \(u,v\); symmetry under \(x_1\leftrightarrow x_2\) makes it even in \(u\). Its leading Laurent term has the form
\[
R=u^r a(v)+O(u^{r+2}),\qquad
r<0\text{ even},\quad a(v)\ne0.
\tag{11}
\]
On translation-invariant functions,
\[
D_1=\partial_u+\tfrac12\partial_v,\qquad
D_2=-\partial_u+\tfrac12\partial_v,\qquad
D_3=-\partial_v,\qquad d_{13}=v+u/2.
\tag{12}
\]
The coefficient of \(u^{r-4}\) in \(K_1R\) is
\[
-g\,r(r+1)a'(v).
\tag{13}
\]
Only the terms involving \(w_{12}D_3D_1^2\) and \(2w_{12}D_3D_1/u\) contribute at this order. Since \(g\ne0\) and \(r<0\) is even, (10) forces \(a(v)=a\), a nonzero constant. Homogeneity now fixes the total degree of \(R\) to be \(r\). Consequently
\[
R=a u^r+b u^{r+2}v^{-2}+O(u^{r+4})
\tag{14}
\]
for some constant \(b\). The next coefficient functions have the corresponding homogeneous degrees; they need not be determined.

## Pole elimination

The exact contribution of the first term in (14) is
\[
\begin{aligned}
K_1(a u^r)={}&
\frac{g a r[3g-(r-1)(r-2)]u^{r-3}}{(v+u/2)^2}\\
&-\frac{2g a r(r-1)u^{r-2}}{(v+u/2)^3}.
\end{aligned}
\tag{15}
\]
Thus the coefficient of \(u^{r-3}\) forces
\[
3g=(r-1)(r-2).
\tag{16}
\]
The \(b\)-term in (14) cannot contribute before order \(u^{r-2}\). Its two relevant coefficients are
\[
\begin{aligned}
[u^{r-2}]K_1(bu^{r+2}v^{-2})
&=2g(r+2)(r+3)b\,v^{-3},\\
[u^{r-1}]K_1(bu^{r+2}v^{-2})
&=g b\bigl[-6(r+3)+(r+2)(3g-r(r+1))\bigr]v^{-4}\\
&=-g(4r^2+12r+14)b\,v^{-4},
\end{aligned}
\tag{17}
\]
where the last equality uses (16). The \(w_{12}\)-terms give the first line and the contribution \(-6(r+3)\) in the second; the other leading terms give \((r+2)(3g-r(r+1))\).

The undisplayed remainder in (14) begins at \(u^{r+4}\), while \(K_1\) lowers Laurent order by at most four. Therefore it contributes only from order \(u^r\) onward and cannot affect (15)--(17). Expanding (15) using (16) and combining with (17), the coefficients of \(u^{r-2}\) and \(u^{r-1}\) give
\[
(r+2)(r+3)b=r(r-1)a,
\qquad
(4r^2+12r+14)b=3r(r-1)a.
\tag{18}
\]
Subtracting three times the first equation from the second yields
\[
(r-4)(r+1)b=0.
\tag{19}
\]
For negative even \(r\), neither factor vanishes, so \(b=0\). The first equation of (18) then contradicts \(a\ne0\). This also covers \(r=-2\), for which that first equation already has zero left-hand coefficient.

Thus the homogeneous translation-invariant common-kernel vector has no poles and is polynomial.

## Regular valuation

Let \(r\ge0\) now be its valuation at \(x_1=x_2\); it is again even. If \(r=0\), write \(R=h(v)+O(u^2)\). The coefficient of \(u^{-2}\) in \(IR\) is \(-g h'(v)\), so \(h\) is a nonzero constant. Homogeneity forces the degree of \(R\) to be zero, hence \(R\) is constant.

If \(r>0\), equation (13) is still the coefficient of \(u^{r-4}\), and forces the leading coefficient to be constant. Homogeneity then gives \(\deg R=r\). Full symmetry makes the valuation at every pair diagonal equal to \(r\), so the nonzero polynomial \(R\) is divisible by \(\Delta^r\). This forces \(\deg R\ge3r>r\), a contradiction. We have proved that every homogeneous vector in the common kernel killed by \(E\) is constant.

## Translation descent

Suppose that the common kernel contains a nonconstant element. Its grading supplies a nonconstant homogeneous element \(f\). Local nilpotence of \(E\), together with the preceding conclusion, implies that the last nonzero vector in its \(E\)-sequence is a nonzero constant. Therefore there is a homogeneous common-kernel vector \(G\) of degree one such that
\[
EG=c\ne0.
\tag{20}
\]
If \(G\) has a pole of negative even order \(r\) at \(x_1=x_2\), write its leading term as \(u^r h(y,z)\), where \(y=(x_1+x_2)/2\) and \(z=x_3\). The coefficient of \(u^{r-4}\) in \(K_1G\) is \(g r(r+1)\partial_z h\), so \(\partial_z h=0\). Equation (20) has no pole, and its coefficient at \(u^r\) gives \((\partial_y+\partial_z)h=0\). Thus \(h\) is a nonzero constant. Homogeneity would then give \(\deg G=r<0\), contradicting \(\deg G=1\).

By symmetry, \(G\) has no diagonal pole, hence is a symmetric linear polynomial \(a(x_1+x_2+x_3)\). But
\[
K_1G=3a w_{12}w_{13},
\tag{21}
\]
which vanishes only when \(a=0\), contrary to (20). This proves the rational lemma. Equations (6) and (10) apply it to every actual kernel vector in (2), yielding \(R\) constant and proving (1).

## Scope

Together with [the accepted first-map theorem](generalized-laughlin-rational-pole-induction.md), which gives injectivity in source degrees \(0,1,2\) for these same forms, (1) proves \(H^k_{C_m}=0\) for \(0\le k\le3\), for all odd \(m\ge5\). The argument uses the actual exterior shuffle throughout; it does not infer cycles from the larger paired-restriction kernel.

At \(m=5\), \(N=11\), complementary-degree exterior duality also gives vanishing in degrees \(8,9,10,11\). Thus this specific \(C_5=\Delta_3^5\) has cohomology supported in \([4,7]\), recovering the already known invariant eleven-variable window witness. All-\(N\) generic cubic RC was already accepted; the new statement here is uniform exactness at source degree three for this explicit family.

Higher physical degrees are a genuine further issue. The accepted [invariant-cubic obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/sl2-invariant-cubic-structural-obstruction.md) proves that every invariant cubic on \(\operatorname{Sym}^{18}\mathbb C^2\), hence \(C_9=\Delta_3^9\), has at least two cohomology classes in each of degrees \(7\) and \(12\), outside its closed window \([8,11]\). Its invariant complex contains dimensions \(5\to10\to3\) in degrees \(9,12,15\), forcing the degree-12 defect and its dual. Thus the family is already known to fail full concentration at \(m=9,N=19\). Nothing here repairs that failure, enlarges generic RC coverage, or proves the corresponding statement for higher exterior order \(q\).

The bound \(m\ge5\) is essential to the transverse extraction used here. At \(m=3\), unbalanced assignments can contribute to \(\epsilon_1^3\epsilon_2\epsilon_3\), so (10) does not follow from the actual shuffle.

## Provenance

The preceding [next-degree restriction note](laughlin-next-degree-restriction-kernel.md) established why the ordinary paired operator alone is insufficient. The extra transverse operator was independently derived by /root/generic_rc_independent_reset/generic_descent_check and /root/linear_u_koszul_construction. The former found the local elimination (13)--(19); the latter independently checked the full jet identity and the decisive coefficients, and supplied the extension to the full rational common kernel. The author and /root independently expanded (15)--(17) by hand and checked the translation descent. No rank scan or new parameter trial is part of this proof. These contributor checks do not replace a separate review of this complete source.
