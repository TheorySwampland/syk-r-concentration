# Extra primary annihilation and the critical quotient stratum

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. The exact cone calculation separates the extra primary annihilator of a line class into a fixed critical syzygy and an additional primitive relation. A literal exterior product constrains the latter. A separate parameter-image bound handles the full extra annihilator over every moving line quotient with moderately sized critical cohomology, using the accepted uniform secondary action theorem. No new RC parameter is claimed.

The unit [entry](../ENTRY.md) was read in full. No physical matrix, numerical rank, or independent review of an accepted proof was used.

## Setting

Let \(q\ge3\) be odd, \(V\) have dimension \(3q+1\), and

\[
H_\beta^j=0\qquad(j<q+1).
\tag{1}
\]

Fix a line \(L=\mathbb Cx\), choose \(V=\mathbb Cx\oplus W\), and write

\[
\beta=\beta_0+x\gamma,\qquad
\beta_0\in\Lambda^qW,\quad
\gamma\in\Lambda^{q-1}W.
\tag{2}
\]

Put

\[
K=H_{\beta_0}^{q}(W),\qquad
D=H_{\beta_0}^{2q-1}(W),\qquad
C=\Lambda^{q-1}W/J_0,
\]

where \(J_0=\{\iota_\xi\beta_0:\xi\in W^*\}\). Multiplication defines the actual bilinear map

\[
\mu:C\times K\longrightarrow D,\qquad
\mu(c,\eta)=[c\eta].
\tag{3}
\]

The Cartan identity

\[
(\iota_\xi\beta_0)\eta=\beta_0\iota_\xi\eta
\]

shows that (3) descends through \(J_0\). We use the same notation for a class and a cycle representative when the product is independent of that choice.

The lower gap (1) itself implies

\[
H_{\beta_0}^j=0\quad(j<q),
\qquad
\mu_\gamma:K\longrightarrow D\text{ is injective}.
\tag{4}
\]

Indeed, the one-variable cone sequence has segments

\[
H_{\beta_0}^{j-q}
\xrightarrow{\ \gamma\ }
H_{\beta_0}^{j-1}
\longrightarrow H_\beta^j
\longrightarrow H_{\beta_0}^{j}
\xrightarrow{\ \gamma\ }
H_{\beta_0}^{j+q-1}.
\]

For \(j\le q\), the incoming group on the left is zero: its degree is negative, or is zero and \(\beta_0\ne0\). Here \(\beta_0=0\) would make \(x\) a forbidden degree-one cycle of \(\beta\). The vanishing of \(H_\beta^j\) then gives both assertions in (4). These facts hold for every line of a coefficient satisfying (1), not just a general line.

By the [intrinsic linear-annihilator theorem](uniform-wall-linear-annihilator.md), every nonzero \(\eta\in K\) gives a nonzero class

\[
a=[x\eta]\in H_\beta^{q+1}.
\tag{5}
\]

## Exact extra-annihilator sequence

Write a primary coefficient as

\[
A=A_0+xA_1,\qquad
A_0\in\Lambda^{q-1}W.
\]

It kills the class (5) precisely when

\[
\mu_\eta(A_0)\in\mu_\gamma(K).
\tag{6}
\]

For the sign and the actual incoming space, write a degree-\(q\) boundary primitive as \(u_0+xu_1\). Then

\[
\beta(u_0+xu_1)
=\beta_0u_0+x(\gamma u_0-\beta_0u_1).
\]

Since \(A(x\eta)=xA_0\eta\), the boundary equation is exactly

\[
\beta_0u_0=0,\qquad
A_0\eta=\gamma u_0-\beta_0u_1.
\tag{7}
\]

Thus (6) uses the actual class \([u_0]\in K\). Conversely, (6) supplies such a primitive in (7).

The line ideal \(I_L^{q-1}=x\Lambda^{q-2}W\) accounts for the freely varying \(A_1\). Projection of the full contraction space \(J_\beta\) onto \(\Lambda^{q-1}W\) is

\[
J_0+\mathbb C\gamma.
\tag{8}
\]

Indeed, contraction by \(x^*\) gives \(\gamma\), while a covector on \(W\) gives \(\iota_\xi\beta_0-x\iota_\xi\gamma\).

Define

\[
T_{\gamma,\eta}
=\{\zeta\in K:\mu_\gamma(\zeta)\in\operatorname{im}\mu_\eta\}.
\tag{9}
\]

The class \(\eta\) belongs to \(T_{\gamma,\eta}\), and injectivity in (4) makes the primitive \(\zeta\) in (6) unique. Consequently there is a short exact sequence

\[
\boxed{\quad
0\longrightarrow\ker\mu_\eta
\longrightarrow
\frac{\operatorname{Ann}_{\Lambda^{q-1}V}(a)}
{I_L^{q-1}+J_\beta}
\longrightarrow
\frac{T_{\gamma,\eta}}{\mathbb C\eta}
\longrightarrow0.
\quad}
\tag{10}
\]

In the left term, \(\mu_\eta\) has source \(C\), so contraction directions have already been removed.

To verify exactness after taking the quotient, first map the space in (6), with source \(C\), to \(T_{\gamma,\eta}\) by its unique primitive. Its kernel is \(\ker\mu_\eta\), and it is onto by definition. The vector \(\gamma\) maps to \(\eta\). Also \(\gamma\notin\ker\mu_\eta\), since \(\mu_\gamma(\eta)\ne0\). Quotienting these corresponding one-dimensional subspaces yields (10).

In particular,

\[
\begin{aligned}
\dim\frac{\operatorname{Ann}(a)}{I_L^{q-1}+J_\beta}
&=\dim\ker\mu_\eta+\dim T_{\gamma,\eta}-1,\\
\sigma_1(a)
&=\operatorname{rank}\mu_\eta-\dim T_{\gamma,\eta}.
\end{aligned}
\tag{11}
\]

Thus there are two distinct sources of extra primary annihilation. The fixed syzygy \(\ker\mu_\eta\) is independent of the extension coefficient \(\gamma\). The second term records intersections with the moving space \(\mu_\gamma(K)\) beyond the forced common vector \(\mu_\gamma(\eta)\). Merely varying \(\gamma\) cannot remove the first term.

## A literal constraint on the extra primitive

Equation (7) has a useful consequence not visible from a comparison of ambient dimensions. If \(A_0\eta=\gamma\zeta-\beta_0u_1\), multiplication by \(\eta\) gives

\[
\gamma\eta\zeta=0,
\tag{12}
\]

because \(\eta^2=0\) and \(\beta_0\eta=0\). Multiplication by \(\zeta\) similarly gives

\[
A_0\eta\zeta=0.
\tag{13}
\]

The product in (12) is literal in \(\Lambda^{3q-1}W\), rather than zero only in a cohomology quotient.

It defines a well-defined alternating map

\[
b_\gamma:\Lambda^2K\longrightarrow\Lambda^{3q-1}W,
\qquad
b_\gamma(\eta,\zeta)=\gamma\eta\zeta.
\tag{14}
\]

Changing either representative by a multiple of \(\beta_0\) does not change the product. Changing \(\gamma\) by a contraction of \(\beta_0\) also leaves it unchanged: the Cartan identity converts that added product to a multiple of \(\beta_0\zeta=0\).

Therefore

\[
T_{\gamma,\eta}\subseteq
\{\zeta\in K:b_\gamma(\eta,\zeta)=0\}.
\tag{15}
\]

Two cases give exact simplifications:

* If \(\dim K=1\), then \(T_{\gamma,\eta}=\mathbb C\eta\), so (10) identifies the entire extra annihilator with \(\ker\mu_\eta\).
* If \(\dim K=2\) and \(b_\gamma\ne0\), the same conclusion holds for every nonzero \(\eta\in K\), because the radical in (15) is exactly \(\mathbb C\eta\).

In either case,

\[
\frac{\operatorname{Ann}(a)}{I_L^{q-1}+J_\beta}
\cong\ker\mu_\eta,
\qquad
\sigma_1(a)=\operatorname{rank}\mu_\eta-1.
\tag{16}
\]

No assertion that \(b_\gamma\ne0\) holds at every two-dimensional critical quotient is made. On a regular critical locus where all critical products vanish literally, (14) vanishes and supplies no additional restriction. The [critical pencil syzygy note](uniform-wall-critical-pencil-syzygy.md) treats the remaining fixed syzygy in the one-dimensional case.

## Full parameter-image bound over small critical strata

There is a way to handle all the extra primary directions over a specified critical stratum without proving they vanish.

Fix \(\beta\) on the common lower-gap and uniform-secondary-action open. Write

\[
H=H_\beta^{q+1}.
\]

Assume that every nonzero class \(a\in H\) has actual secondary evaluation rank at least \(S\):

\[
\operatorname{rank}\!\left(
E\in\Lambda^{q-2}V\longmapsto[Ea]\in H_\beta^{2q-1}
\right)\ge S.
\tag{17}
\]

For \(L\in\mathbb P(V)\), put

\[
d_L=\dim H_{\beta\bmod L}^q(V/L).
\]

For a positive integer \(d\), let \(B_d\) be the locally closed line stratum where \(d_L=d\), and put \(b_d=\dim B_d\) when it is nonempty. The exact line-annihilator identification makes the family

\[
\{(L,[a]):L\in B_d,\ 0\ne a\in\operatorname{Ann}_H(L)\}
\]

a projective bundle of fiber dimension \(d-1\). Its image in \(\mathbb P(H)\), and the closure of that image, have dimension at most

\[
b_d+d-1.
\tag{18}
\]

In particular, if \(Z_{\le D}\) is the closure of the classes annihilated by at least one line \(L\) with \(1\le d_L\le D\), then

\[
\dim Z_{\le D}\le 3q+D-1.
\tag{19}
\]

Taking a closure is harmless here: the uniform action bound (17) holds for every nonzero class in that closure as well.

Now fix any actual primary coefficients \(A,B\in\Lambda^{q-1}V\), and let \(K(A,B)\subset H\) be their common kernel. For

\[
F=\beta+yA+zB+yzE
\]

the accepted [two-variable correction formula](induction-route.md) identifies degree-\(q+1\) classes of \(F\) with the kernel of the canonical secondary map on \(K(A,B)\). For a fixed nonzero \(a\in K(A,B)\), its secondary equation is affine in the actual coefficient \(E\), and its linear part is exactly \(E\mapsto[Ea]\). Therefore its solution space is either empty or has codimension at least \(S\).

Incidence over the projective set \(Z_{\le D}\cap\mathbb P(K(A,B))\) now shows that the bad secondary coefficients have codimension at least

\[
S-3q-D+1
\tag{20}
\]

whenever that number is positive. Thus:

\[
\boxed{\quad
D\le S-3q
\ \Longrightarrow\
\begin{gathered}
\text{for every fixed actual primary pair, a generic secondary coefficient}\\
\text{eliminates every possible survivor whose leading class}\\
\text{is annihilated by a line with }d_L\le D.
\end{gathered}
\quad}
\tag{21}
\]

The same count over the full primary-pair parameter space gives a proper bad image for actual triples \((A,B,E)\). It includes every primary annihilator in (10), including its fixed and moving extra parts. No restriction to the literal coefficient ideal is used.

More precisely, all line-annihilated leading classes are eliminated whenever

\[
\boxed{\qquad
b_d+d-1<S
\quad\text{for every nonempty line stratum }B_d.
\qquad}
\tag{22}
\]

This is a sufficient critical-quotient dimension criterion. It is not asserted to hold at the unbounded critical strata.

## Explicit threshold

The accepted [uniform star theorem](unified-star-route.md) supplies (17), on one full-coefficient open chosen before the class, with

\[
S=S_r(q)=\binom{q+r+2}{r},
\qquad
r\ge2,\quad q\ge\max\{3r,2r+3\}.
\tag{23}
\]

The following thresholds therefore control full primary annihilators, not merely the directions generated by a linear factor:

| \(q\) | \(r\) | Uniform secondary rank \(S\) | Every line stratum with \(d_L\) at most |
| ---: | ---: | ---: | ---: |
| 7 | 2 | 55 | 34 |
| 9 | 3 | 364 | 337 |
| 11 | 3 | 560 | 527 |
| 13 | 4 | 3876 | 3837 |
| 15 | 5 | 26334 | 26289 |
| 17 | 5 | 42504 | 42453 |

For example, at \(q=11\), every class represented by \(x\eta\) from a line quotient with critical cohomology dimension at most \(527\) is eliminated by a generic actual secondary coefficient after any fixed primary pair. Its full extra primary annihilator may be nonzero or large; the parameter-image estimate still applies.

## Remaining target

The cone does not replace the physical primary annihilator by a generic matrix space. It gives the exact sequence (10), the literal primitive constraint (15), and the full bad-image bound (21).

For line classes, an obstruction surviving this analysis must involve a critical quotient stratum not covered by (22); the unrestricted upper bounds currently available for critical kernels do not exclude such strata. Classes with no degree-one annihilator are also outside this reduction. Thus the result narrows the actual surviving incidence, while leaving universal RC unresolved.
