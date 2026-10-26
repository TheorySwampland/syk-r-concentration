# Penultimate Koszul cohomology and the cubic bridge

Date: 2026-10-27. Author: Lacia research team.

Status: generic vanishing of every fixed polynomial-degree penultimate Koszul group of the actual joint quotient, and an exact compatible-cubic sequence with its first-compatible quadratic kernel retained, awaiting independent review. The cubic quotient is not identified with the Koszul group alone. The remaining first-compatible quadratic kernel need not satisfy its second infinity condition.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The polynomial primitive-symbol theorem and joint deleted-injection theorem are established inputs.

## Degree convention

Let

\[
q=2s+3\ge5,\qquad
\dim W=6s+6,\qquad
E=\Lambda W,\qquad D=L^s,\qquad
F=E/(D),\qquad Q=E/(D,\alpha,\beta),
\tag{1}
\]

where \(\alpha\in E_{2s+2}\), \(\beta\in E_{2s+3}\) are the same actual coefficient pair throughout. Put

\[
r=4s+1,\qquad A=\operatorname{Sym}(W^*),\qquad
\delta=v\wedge-.
\]

The differential raises polynomial and exterior degrees by one. For \(d\ge0\), define the penultimate vector-Koszul cohomology by

\[
\boxed{\quad
H_d^r(Q)=
\frac{\ker\bigl[\delta:A_d\otimes Q_r
\longrightarrow A_{d+1}\otimes Q_{r+1}\bigr]}
{\delta(A_{d-1}\otimes Q_{r-1})},
\qquad A_{-1}=0.
\quad}
\tag{2}
\]

Thus \(H_0^r(Q)=\operatorname{Soc}(Q)_r\). The next group \(H_1^r(Q)\) concerns linear polynomial classes in the same exterior degree, modulo constant Koszul boundaries.

The [polynomial primitive-symbol theorem](20261027-polynomial-primitive-symbol-kernel.md) proves that every homogeneous strong symbol is generated in degree one. In the present parameters, it also gives

\[
H_d^r(F)=0\qquad(d\ge0).
\tag{3}
\]

For clarity, (3) has a direct lift proof. If \(\delta T=0\) in \(F\), choose an ambient representative and write

\[
\delta T=D R,\qquad
R\in A_{d+1}\otimes E_{2s+2}.
\]

Applying \(\delta\), and using injection of \(D\) in exterior degree \(2s+3\), gives \(\delta R=0\). Ambient Koszul exactness gives \(R=\delta C\), then \(\delta(T-DC)=0\), and a second Koszul step gives \(T-DC=\delta B\). At \(d=0\), the last primitive has negative polynomial degree and is zero. This proves (3) with its actual \(v\wedge-\) gauge.

## Every fixed degree of the joint quotient

**Theorem.** For every fixed integer \(d\ge0\), a nonempty Zariski-open subset of the full actual coefficient space satisfies

\[
\boxed{\qquad H_d^r(Q)=0.\qquad}
\tag{4}
\]

The proof needs neither balancedness nor global joint-multiplication injection.

Use the established [fixed-vector joint divisibility](20261027-joint-strong-symbol-socle.md#fixed-vector-divisibility). For every prescribed nonzero \(e\in W\), there is a nonempty open of actual pairs such that

\[
\alpha u+\beta w\in(e,D)
\quad\Longrightarrow\quad
u\in eE_{2s-1}+\mathbb CD,\qquad
w\in eE_{2s-2}.
\tag{5}
\]

Choose a finite set of nonzero vectors whose evaluations determine homogeneous polynomials of degrees \(d+2\) and \(d+3\) on \(W\), and intersect their opens (5). This is a nonempty open in the same irreducible full coefficient space.

Let \(t\in A_d\otimes Q_r\) be \(\delta\)-closed. Lift it to \(A_d\otimes F_r\). A linear section of the coefficient-image map supplies actual polynomial families

\[
u\in A_{d+1}\otimes E_{2s},\qquad
w\in A_{d+1}\otimes E_{2s-1},
\]

such that

\[
vt=\alpha u(v)+\beta w(v)\quad\text{in }F_{r+1}.
\tag{6}
\]

No uniqueness of these families is required. At each chosen evaluation vector, (5) gives

\[
vu(v)\in\mathbb C vD,\qquad vw(v)=0.
\]

The second expression is homogeneous of degree \(d+2\). The first is detected by the homogeneous tensor of degree \(d+3\),

\[
(vu(v))\otimes(vD)-(vD)\otimes(vu(v)).
\tag{7}
\]

Interpolation makes both statements valid identically on \(W\).

Multiplication \(v\mapsto vD\) is injective. Choosing linear functionals that recover the coordinates of \(v\), and using their greatest common divisor one, shows that

\[
vu(v)=c(v)vD
\quad\text{with }c\in A_{d+1}.
\]

The ambient Koszul complex now gives actual families

\[
a\in A_d\otimes E_{2s-1},\qquad
b\in A_d\otimes E_{2s-2},
\qquad
u(v)-c(v)D=va(v),\qquad w(v)=vb(v).
\tag{8}
\]

Equation (6), with the odd sign of \(\beta\), becomes

\[
v\bigl(t-\alpha a+\beta b\bigr)=0\quad\text{in }F_{r+1}.
\]

By (3), \(t-\alpha a+\beta b=\delta B\) in \(F\), for \(B\in A_{d-1}\otimes F_{r-1}\). Passing to \(Q\) makes the class of \(t\) a boundary. This proves (4).

For each fixed finite list of polynomial degrees, the corresponding opens may be intersected. An assertion that one open works for all degrees simultaneously requires a separate finite-generation and base-change argument; it is not inferred here merely from a countable intersection.

## Compatible cubic source

Write

\[
S=A[\tau],\qquad
\beta_{\tau,v}=\tau\beta-v\alpha,\qquad
M=(D:E_{2s+3}\xrightarrow{\sim}E_{4s+3})^{-1},
\qquad T_{\tau,v}=\beta_{\tau,v}M\beta_{\tau,v}.
\tag{9}
\]

Let \(B=E_{2s}/\mathbb CD\), and impose the established nonempty open on which the actual joint map

\[
C_{\alpha,\beta}:B\oplus E_{2s-1}\longrightarrow F_{r+1},
\qquad (u,w)\longmapsto\alpha u+\beta w
\tag{10}
\]

is injective. Identifying \(F_{r+1}\) with its primitive factor makes this the usual joint primitive injection.

For \(m=2,3\), let \(\mathcal Z_m\subset S_m\otimes E_{2s}\) consist of the actual homogeneous polynomial forms satisfying both infinity conditions:

\[
\begin{aligned}
T_{\tau,v}\xi&=0,\\
v\xi(0,v)&=0,\\
v h_\xi(0,v)&=0,\qquad
h_\xi=-\frac{M(\beta_{\tau,v}\xi)}{\tau}.
\end{aligned}
\tag{11}
\]

The first infinity condition makes the displayed quotient polynomial. Define also the first-compatible quadratic space

\[
\mathcal Y_2=
\{\chi\in S_2\otimes E_{2s}:
T_{\tau,v}\chi=0,\quad v\chi(0,v)=0\}.
\tag{12}
\]

Thus \(\mathcal Z_2\subseteq\mathcal Y_2\); the second infinity condition has deliberately not been imposed in (12).

The scalar direction \(D\) is a kernel of \(T_{\tau,v}\). The correct scalar subspaces in these definitions are

\[
\tau S_2D\subseteq\mathcal Z_3,\qquad
\mathcal Y_2\cap S_2D=\tau S_1D.
\tag{13}
\]

For the second equality, the first infinity condition on \(D f(\tau,v)\) forces \(f(0,v)=0\), since \(vD\ne0\) for nonzero \(v\).

## Canonical cohomology map

**Theorem.** Under (10), there is a canonical exact sequence

\[
\boxed{\quad
0\longrightarrow
\frac{\mathcal Y_2}{\tau S_1D}
\xrightarrow{\ \times\tau\ }
\frac{\mathcal Z_3}{\tau S_2D}
\xrightarrow{\ \Theta\ }
H_1^r(Q).
\quad}
\tag{14}
\]

Surjectivity of \(\Theta\) is not asserted.

To construct \(\Theta\), write

\[
\xi=\xi_0(v)+\tau\xi_1(v)+\tau^2\xi_2(v)+\tau^3\xi_3,
\]

where the \(\xi_j\) have polynomial degrees \(3-j\) in \(v\). The first condition at infinity gives a quadratic family

\[
\lambda\in A_2\otimes E_{2s-1},\qquad \xi_0(v)=v\lambda(v).
\tag{15}
\]

The same actual odd sign as in the quadratic bridge gives

\[
h_\xi(0,v)=M\bigl(v(\alpha\xi_1(v)+\beta\lambda(v))\bigr).
\tag{16}
\]

Hence the primitive quadratic family

\[
P_2(v)=C_\alpha(\xi_1(v))+C_\beta(\lambda(v))
\]

satisfies \(\rho_vP_2(v)=0\). The full polynomial strong-symbol theorem therefore supplies a linear family \(t\in A_1\otimes F_r\) with

\[
\boxed{\qquad
vt(v)=\alpha\xi_1(v)+\beta\lambda(v)
\quad\text{in }F_{r+1}.
\qquad}
\tag{17}
\]

Its class in \(A_1\otimes Q_r\) is \(\delta\)-closed. Set \(\Theta[\xi]=[t]\in H_1^r(Q)\).

A different strong-symbol lift differs by a \(\delta\)-closed linear family in \(F_r\), hence by \(vB\) with \(B\in F_{r-1}\), by (3). This changes \(t\) only by a boundary in (2). A different lift in (15) has the form \(\lambda+v\mu(v)\), with \(\mu\in A_1\otimes E_{2s-2}\). It changes the right side of (17) by \(-v\beta\mu\), so it changes \(t\) by \(-\beta\mu\), up to a Koszul boundary. These changes vanish in (2). Finally, adding an element of \(\tau S_2D\) to \(\xi\) changes \(\xi_1\) only by a quadratic scalar multiple of \(D\). Thus \(\Theta\) is well defined on the stated quotient.

## Exact kernel

If \(\chi\in\mathcal Y_2\), then \(\tau\chi\in\mathcal Z_3\). Indeed, its first condition at infinity is automatic and

\[
h_{\tau\chi}=\tau h_\chi
\]

vanishes at \(\tau=0\). The intersection in (13) makes multiplication by \(\tau\) injective on the quotient in (14).

Write \(\chi(0,v)=va(v)\) by Koszul exactness. For \(\xi=\tau\chi\), one may choose \(\lambda=0\) in (15) and \(t=\alpha a\) in (17). Hence its cohomology class is zero, proving that the left-hand image lies in \(\ker\Theta\).

Conversely, suppose \(\Theta[\xi]=0\). Choose an ambient lift of its constant Koszul boundary in \(Q_{r-1}\). Then there are \(B_0\in F_{r-1}\) and linear families

\[
a\in A_1\otimes E_{2s-1},\qquad
b\in A_1\otimes E_{2s-2}
\]

such that

\[
t=vB_0+\alpha a+\beta b\quad\text{in }F_r.
\tag{18}
\]

Multiply by \(v\) and compare with (17). The resulting equality is

\[
\alpha(\xi_1-va)+\beta(\lambda+vb)=0
\quad\text{in }F_{r+1}.
\tag{19}
\]

Actual joint injection (10), applied coefficientwise, gives

\[
\xi_1=va\pmod{\mathbb CD},\qquad
\lambda=-vb\quad\text{literally}.
\tag{20}
\]

Thus \(\xi_0=v\lambda=0\) literally, and \(\xi=\tau\chi\). Write \(\xi_1=va+D c(v)\), with \(c\in A_2\), and replace \(\xi\) by the equivalent representative \(\xi-\tau Dc(v)\). Its quotient by \(\tau\) is now a member of \(\mathcal Y_2\): the raw equation follows by cancellation of \(\tau\), and its leading coefficient is exactly \(va\). This proves exactness at the middle of (14).

## Generic cubic reduction

The fixed-degree theorem (4), with \(d=1\), intersects the joint-injection open. On this nonempty full coefficient open, (14) gives

\[
\boxed{\qquad
\frac{\mathcal Z_3}{\tau S_2D}
\cong
\frac{\mathcal Y_2}{\tau S_1D}.
\qquad}
\tag{21}
\]

The established [final-generator vanishing](20261027-joint-socle-generator-injection.md#generic-generator-vanishing) supplies another compatible open on which \(\mathcal Z_2=\tau S_1D\). Intersecting once more yields the precise form

\[
\boxed{\qquad
\frac{\mathcal Z_3}{\tau S_2D}
\cong
\frac{\mathcal Y_2}{\mathcal Z_2}.
\qquad}
\tag{22}
\]

The remaining quotient measures failure of the second infinity condition for a first-compatible raw quadratic kernel. Multiplication by \(\tau\) makes that failure invisible in the cubic's own second condition, because \(h_{\tau\chi}(0,v)=0\). Thus the cubic obstruction cannot be discarded by treating division by \(\tau\) as preserving both compatibility conditions.

The direct mixed equations for the quotient in (22) retain one actual joint weak linear residual and the same \(\alpha,\beta\). Their elimination is the next step; it is not supplied by (4) or by generation of the polynomial strong-symbol module.
