# The odd-core column residual

Date: 2026-10-23. Author: Lacia research team. Status: exact reduction and obstruction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

Let \(q=2s+3\ge5\) and \(\dim R=3q-2\). This note records the residual left by the paired-cube construction in this genuinely different dimension. It retains the independent boundary primitives and the cycle condition. It also identifies the vertical and horizontal parts seen by multipliers supported on an even hyperplane. Neither reduction alone proves joint injectivity of the requested columns.

## The ambient projection

Write

\[
R=W\oplus\mathbb Cz,\qquad
\dim W=3q-3=6s+6,
\]

and let \(L\) denote multiplication by a symplectic form on \(W\). Put \(D=L^{s-1}\). Then

\[
D:\Lambda^{q+1}W\longrightarrow\Lambda^{2q-4}W
\]

is an isomorphism, while

\[
D:\Lambda^qW\longrightarrow\Lambda^{2q-5}W
\]

is injective. Consequently \(D\) is injective on \(\Lambda^{q+1}R\), with the fixed direct sum

\[
\Lambda^{2q-4}R
=D\Lambda^{q+1}R\oplus T,\qquad
T=zL^{s-2}P_W^{q+2}\quad(s\ge2).
\tag{1}
\]

For \(s=1\), put \(T=0\), since \(D=1\).

The complement in (1) is not the whole kernel of \(L\). On the \(W\) component, \(D\) is already surjective, and

\[
\ker\!\left[L:\Lambda^{2q-4}W\to\Lambda^{2q-2}W\right]
=L^{s-1}P_W^{q+1}
\tag{2}
\]

lies inside its image. Thus the even-dimensional direct sum using the full kernel of \(L\) cannot be reused in this dimension.

## Gluing the independent primitive

Further split

\[
W=H\oplus U_1\oplus U_2\oplus U_3,\qquad
\dim H=6s,\quad \dim U_i=2,
\]

and write \(L=x+\eta_1+\eta_2+\eta_3\), with \(x\) symplectic on \(H\) and \(\eta_i\) the volume form of \(U_i\). Put

\[
I=\bigcap_{i=1}^3\operatorname{Ann}(\eta_i).
\]

Multiplication by \(L\) on \(I\) is multiplication by \(x\).

Take an actual coefficient \(\gamma\in\Lambda^qR\) whose multiplication is injective through degree \(q-1\). Suppose \(a\in\Lambda^{q+1}R\) is a cycle and has four initially independent boundary equations

\[
\gamma a=0,\qquad
LDa=\gamma b_0,\qquad
\eta_iDa=\gamma b_i,\qquad b_i\in\Lambda^{q-2}R.
\tag{3}
\]

Multiplying the \(i\)-th pair equation by either basis vector of \(U_i\), and using injectivity in degree \(q-1\), gives

\[
b_i=\eta_i h_i,\qquad h_i\in\Lambda^{q-4}R.
\tag{4}
\]

For \(i\ne j\), comparing the two equations yields

\[
\gamma\eta_i\eta_j(h_i-h_j)=0.
\tag{5}
\]

The coefficient condition

\[
\gamma\eta_i\eta_jv=0
\quad\Longrightarrow\quad
\eta_i\eta_jv=0,\qquad v\in\Lambda^{q-4}R,
\tag{6}
\]

is a nonempty open in the full coefficient space. Indeed, after factoring \(\eta_i\eta_j\), it is the ordinary exterior multiplication tensor on a quotient of dimension \(3q-6\), from degree \(q-4\) to degree \(2q-4\). Its scalar-Gram slope is

\[
\frac{q(q-3)}{4(2q-3)(2q-5)}
+\frac{(q-2)(q-3)}{(2q-2)(2q-3)}
<\frac38<1.
\tag{7}
\]

The ordinary balanced tensor argument therefore gives generic injection. The three quotient conditions can be intersected in the full irreducible coefficient space.

Under (6), the literal relations \(\eta_i\eta_j(h_i-h_j)=0\) glue coefficientwise to one \(h\in\Lambda^{q-4}R\) satisfying \(\eta_i h=\eta_i h_i\). Define

\[
r=Da-\gamma h,\qquad b=b_0-Lh.
\]

Then the original four boundary equations are equivalent to the actual residual system

\[
\boxed{
\begin{aligned}
&a\in\Lambda^{q+1}R,\quad
h\in\Lambda^{q-4}R,\quad
b\in\Lambda^{q-2}R,\quad
r\in I^{2q-4},\\
&\gamma a=0,\qquad
Da=\gamma h+r,\qquad
\gamma b=xr.
\end{aligned}}
\tag{8}
\]

Conversely a solution of (8) gives (3) with \(b_0=b+Lh\) and \(b_i=\eta_i h\). Thus (8) loses neither the independent-primitive issue nor the cycle condition.

Using (1), one may eliminate \(a\), but then both equations

\[
\pi_T(\gamma h+r)=0,\qquad
\gamma D^{-1}(\gamma h+r)=0
\tag{9}
\]

must be retained. The equation \(\gamma r=0\) follows from (8), but for \(s\ge2\) it cannot replace the second equation in (9) by cancellation: \(D\) is not injective in degree \(2q+1\). At \(s=1\), \(D=1\), so the two cycle conditions coincide.

The universal boundary solution is

\[
(a,b,r,h)
=\bigl(\gamma v,\;xt,\;\gamma t,\;Dv-t\bigr),
\qquad v\in R,\quad t\in I^{q-4}.
\tag{10}
\]

The target remains to show that every residual \(a\) is a boundary, possibly after adding further multipliers or changing their restrictions to \(H\).

## Why the residual primitive remains unrestricted

Equation (8) implies

\[
\gamma\eta_i b=0.
\]

It does not imply \(b\in I\). Factoring \(\eta_i\) gives multiplication by the quotient coefficient on a space of dimension \(3q-4\),

\[
\bar\gamma:
\Lambda^{q-2}(R/U_i)
\longrightarrow
\Lambda^{2q-2}(R/U_i).
\tag{11}
\]

The source and target have equal dimension. Under top-degree duality, (11) is skew-symmetric because \(q-2\) and \(q\) are odd.

In particular, for every \(q=2^t+1\) with \(t\ge2\),

\[
\binom{3q-4}{q-2}
=\binom{3\cdot2^t-1}{2^t-1}
\quad\text{is odd}.
\tag{12}
\]

For example-free verification, over \(\mathbb F_2\) the coefficient of \(u^{2^t-1}\) in

\[
(1+u)^{3\cdot2^t-1}
=(1+u^{2^{t+1}})(1+u)^{2^t-1}
\]

is one. Therefore every matrix (11) is singular in these degrees, for every coefficient. The former quotient-injection step cannot be imposed as a generic open condition here. The variable \(b\) in (8) must remain in the full space \(\Lambda^{q-2}R\) unless an additional argument eliminates its quotient components.

## The vertical and horizontal sequence

Return to \(R=W\oplus\mathbb Cz\), and write

\[
\gamma=\beta+z\alpha,\qquad
\beta\in\Lambda^qW,\quad \alpha\in\Lambda^{q-1}W.
\]

For \(a=a_0+za_1\), the cycle equations are

\[
\beta a_0=0,\qquad
\alpha a_0-\beta a_1=0.
\tag{13}
\]

A boundary coming from \(u_0+zu_1\) has components

\[
\beta u_0+z(\alpha u_0-\beta u_1).
\tag{14}
\]

Assume that \(\beta\) is injective through degree \(q-2\). This is a nonempty full coefficient open: at degree \(q-2\) the ordinary exterior tensor has slope

\[
\frac{3q-2}{2(2q-1)}<1,
\]

and injectivity in that degree implies injectivity below it.

Exterior duality then gives the short exact sequences

\[
\boxed{
0\longrightarrow H_\beta^q
\xrightarrow{\ [y]\mapsto[zy]\ }
H_\gamma^{q+1}
\xrightarrow{\ [a_0+za_1]\mapsto[a_0]\ }
H_\beta^{q+1}
\longrightarrow0,
}
\tag{15}
\]

and

\[
\boxed{
0\longrightarrow H_\beta^{2q-3}
\longrightarrow H_\gamma^{2q-2}
\longrightarrow H_\beta^{2q-2}
\longrightarrow0.
}
\tag{16}
\]

One direct way to see exactness is to use (13)--(14). The possible left-hand quotients are by \(\alpha H_\beta^1\) and \(\alpha H_\beta^{q-2}\), which vanish. The possible right-hand obstructions lie in \(H_\beta^{2q}\) and \(H_\beta^{3q-3}\), which vanish by duality with the lower-gap groups \(H_\beta^{q-3}\) and \(H_\beta^0\).

Every even multiplier \(F\in\Lambda^{q-3}W\) acts on these sequences. Therefore two separate statements for the same family of core multipliers suffice for joint column injection on \(R\):

* Joint injection \(H_\beta^q\to(H_\beta^{2q-3})^k\) on the vertical term.
* Joint injection \(H_\beta^{q+1}\to(H_\beta^{2q-2})^k\) on the horizontal quotient.

This is a sufficient reduction; a smaller family may still work through the off-diagonal dependence on \(\alpha\), without horizontal injection by itself.

Put \(n=\dim W=3q-3\). The horizontal dimensions are

\[
\dim H_\beta^{q+1}
=\binom n{q+1}-\binom n{q-4}-n,\qquad
\dim H_\beta^{2q-2}
=\binom n{q-1}-\binom n{q-2}.
\tag{17}
\]

Their ratio tends to \(31/4\) as \(q\) tends to infinity through odd values. Thus this separate horizontal strategy requires at least eight multipliers for sufficiently large \(q\). It does not explain a three- or four-column construction on \(R\); such a construction would need the coupling through \(\alpha\).

## The actual extension obstruction

The off-diagonal dependence on \(\alpha\) admits a precise linear formulation. Fix \(\beta\) on the lower-gap open and actual even multipliers \(F_1,\ldots,F_k\in\Lambda^{q-3}W\). Set

\[
\begin{aligned}
A &: H_\beta^q\longrightarrow
(H_\beta^{2q-3})^k,
&[v]&\longmapsto([F_iv])_i,\\
B &: H_\beta^{q+1}\longrightarrow
(H_\beta^{2q-2})^k,
&[u]&\longmapsto([F_iu])_i,\\
K&=\ker B,\qquad
Q=(H_\beta^{2q-3})^k/\operatorname{im}A.
\end{aligned}
\tag{18}
\]

There is a canonical map

\[
\boxed{\quad
C_\alpha:K\longrightarrow Q,
\qquad
[u]\longmapsto
\bigl([F_i y-\alpha b_i]\bigr)_i
\pmod{\operatorname{im}A}.
\quad}
\tag{19}
\]

Here \(u\) is a cycle representative, \(b_i\in\Lambda^{q-2}W\) is the unique actual primitive with

\[
\beta b_i=F_i u,
\tag{20}
\]

and \(y\in\Lambda^qW\) is any solution of

\[
\beta y=\alpha u.
\tag{21}
\]

Existence in (20) is the condition \([u]\in K\), and uniqueness uses the lower gap. Equation (21) is solvable because \(\beta:\Lambda^qW\to\Lambda^{2q}W\) is surjective by duality with injectivity in degree \(q-3\).

Each expression in (19) is a cycle:

\[
\beta(F_i y-\alpha b_i)=F_i\alpha u-\alpha F_i u=0.
\]

Changing \(y\) by a cycle changes the tuple by \(\operatorname{im}A\). Changing \(u\) to \(u+\beta w\) allows the simultaneous choices

\[
b_i\longmapsto b_i+F_iw,\qquad
y\longmapsto y+\alpha w,
\]

which leave every expression in (19) unchanged. Thus the map is well-defined. For fixed \(\beta\) and \(F_i\), it is linear in the same actual coefficient \(\alpha\) appearing in \(\gamma=\beta+z\alpha\). No primitive is replaced by a common one.

Let \(G_\gamma\) be the requested joint column map on \(H_\gamma^{q+1}\). Equations (13)--(14) give the exact sequence

\[
\boxed{\qquad
0\longrightarrow\ker A
\longrightarrow\ker G_\gamma
\longrightarrow\ker C_\alpha
\longrightarrow0.
\qquad}
\tag{22}
\]

Indeed, a lift of \([u]\in K\) is represented by \(u+z(y+v)\), where \(v\) is a \(\beta\)-cycle. Its \(i\)-th image is a \(\gamma\)-boundary precisely when

\[
[F_i y-\alpha b_i]+[F_i v]=0
\quad\text{in }H_\beta^{2q-3}.
\]

This is equivalent to \(C_\alpha[u]=0\), and two choices differ by \(\ker A\).

Consequently the odd-dimensional column problem is exactly the conjunction

\[
\boxed{\qquad A\text{ injective},\qquad
C_\alpha:\ker B\longrightarrow
(H_\beta^{2q-3})^k/\operatorname{im}A
\text{ injective}.\qquad}
\tag{23}
\]

The [shifted paired-cube theorem](shifted-paired-cube-column.md) establishes the first condition for four actual symplectic powers on a nonempty full parameter open. The second condition is a remaining coefficient-rank problem for the even coefficient \(\alpha\); it is not asserted here.

The [single-power theorem](odd-maximal-power-rank.md) independently supplies generic surjectivity of one requested odd-dimensional column. Together, these results isolate the remaining obstruction, while (8) retains an alternative direct residual formulation.
