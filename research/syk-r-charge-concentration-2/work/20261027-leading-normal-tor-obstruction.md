# Leading normal Tor obstruction

Date: 2026-10-27. Author: Lacia research team.

Status: a canonical leading obstruction for deformation of the actual cubic class in a full multiplier direction, with an exact Tor target and coefficient-normal quotient, awaiting independent review. The obstruction depends only on the canonical cubic residual. It is necessary for a first-order lift; its injectivity, a rank bound, and sufficiency for the remaining rows are not asserted.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or review of an unchanged theorem is used.

## Actual residual and quotient

Let

\[
q=2s+3\ge5,\qquad
R=W\oplus\mathbb Cz,\qquad
\dim W=N=3q-3,\qquad
E=\Lambda W,\qquad D=L^s,
\]

with \(L\) symplectic on \(W\). Retain the same actual coefficient

\[
\gamma=\beta+z\alpha,\qquad
\deg\alpha=q-1,\qquad \deg\beta=q,
\]

and put

\[
Q=E/(D,\alpha,\beta),\qquad
J=\operatorname{Ann}_E(D,\alpha,\beta),\qquad
A=\operatorname{Sym}(W^*),\qquad
\delta=v\wedge-.
\tag{1}
\]

The quotient \(E/(D)\), and therefore \(Q\), vanishes above exterior degree

\[
a=2q-4=4s+2.
\]

Use the established generic normal form of an actual compatible cubic. Its two-pencil representative can be chosen as

\[
\xi=\tau\chi,\qquad h=\tau g,
\qquad
\chi=va_1(v)+\tau b_1(v)+\tau^2c_0,
\qquad
g=g_0(v)+\tau g_1(v)+\tau^2g_2.
\tag{2}
\]

Here \(g_0\in A_2\otimes E_q\), and the canonical remaining obstruction is

\[
\Theta=vg_0
\in A_3\otimes J_{q+1},
\qquad v\Theta=0.
\tag{3}
\]

These forms retain all rows of the [actual compatible-cubic normal form](20261027-compatible-cubic-quadratic-normal-form.md#remaining-second-infinity-obstruction). In particular, (3) does not replace the actual cubic image by all common-annihilator cycles.

## Canonical operation

For every actual residual \(\Theta\) in (3), define

\[
\boxed{\quad
\mathfrak o_\Theta:E_{q-4}\longrightarrow H_2^a(Q),
\qquad
\eta\longmapsto[\eta g_0],
\quad}
\tag{4}
\]

where

\[
H_2^a(Q)
=
\frac{A_2\otimes Q_a}
{v(A_1\otimes Q_{a-1})}.
\tag{5}
\]

There is no outgoing condition in (5), since \(Q_{a+1}=0\).

**Proposition.** Operation (4) is well defined by \(\Theta\), independently of its ambient quadratic Koszul primitive \(g_0\), and is linear in both \(\eta\) and \(\Theta\).

Indeed, if \(vg_0'=vg_0=\Theta\), ambient polynomial Koszul exactness gives

\[
g_0'-g_0=vc_1(v),
\qquad c_1\in A_1\otimes E_{q-1}.
\]

The degree \(q-4\) of \(\eta\) is odd, so

\[
\eta(g_0'-g_0)
=\eta vc_1=-v(\eta c_1),
\qquad
\eta c_1\in A_1\otimes E_{2q-5}.
\tag{6}
\]

This is precisely a boundary in (5). Thus any ambient Koszul primitive of the same \(\Theta\) gives the same class. A linear choice of such primitives gives a bilinear formula, and the independence just proved makes it canonical. In particular the scalar and Koszul gauges of the normalized quadratic do not affect (4).

## First-order multiplier variation

Vary the full even multiplier through

\[
D(t)=D+t\Delta,\qquad
\Delta=D_1+z\eta,\qquad
D_1\in E_{q-3},\quad \eta\in E_{q-4},
\tag{7}
\]

while holding \(\gamma\) fixed. The exact full-column pencils are

\[
D_h(t)=\tau(D+tD_1)-t\,v\eta,\qquad
\beta_h=\tau\beta-v\alpha.
\]

By the [two-pencil transfer](20261027-full-column-two-pencil-and-lefschetz-divisor.md), an actual compatible lift obeys

\[
D_h(t)h(t)+\beta_h\xi(t)=0,\qquad
\beta_hh(t)=0,
\tag{8}
\]

and both literal infinity conditions

\[
vh(t)|_{\tau=0}=0,\qquad
v\xi(t)|_{\tau=0}=0.
\tag{9}
\]

Assume that the base representative is normalized as in (2). Differentiate (8) at \(t=0\), using a dot for a derivative:

\[
\tau D\dot h+\tau^2D_1g-\tau v\eta g
=-\beta_h\dot\xi.
\tag{10}
\]

The first infinity condition on \(\dot\xi\) gives

\[
\dot\xi_0(v)=v\lambda_2(v),
\qquad \lambda_2\in A_2\otimes E_{q-4}.
\]

The coefficient of \(\tau^1\) in (10), with \(\beta v=-v\beta\), is exactly

\[
\boxed{\qquad
D\dot h_0
=v\bigl(\alpha\dot\xi_1+\beta\lambda_2+\eta g_0\bigr).
\qquad}
\tag{11}
\]

The other condition in (9) gives \(\dot h_0=vr_2(v)\), with \(r_2\in A_2\otimes E_{q-1}\). Hence (11) implies

\[
v\bigl(\alpha\dot\xi_1+\beta\lambda_2+\eta g_0-Dr_2\bigr)=0.
\]

Another ambient Koszul step supplies \(t_1\in A_1\otimes E_{2q-5}\) with

\[
\alpha\dot\xi_1+\beta\lambda_2+\eta g_0-Dr_2=vt_1.
\tag{12}
\]

Passing to \(Q\) proves the necessary condition

\[
\boxed{\qquad
\text{an actual first-order lift in direction }D_1+z\eta
\quad\Longrightarrow\quad
\mathfrak o_\Theta(\eta)=0.
\qquad}
\tag{13}
\]

The pure-\(W\) direction \(D_1\) first occurs in the coefficient of \(\tau^2\) in (10). It therefore cannot cancel the leading obstruction (13). Vanishing of (13) only supplies the leading compatible relation (12); the remaining coefficients of (8), including \(\beta_h\dot h=0\), must still be solved.

## Relation to the full normal map

The [actual column deformation theorem](20261027-column-normal-deformation-obstruction.md) defines, for the corresponding cubic class \(z_0\in\mathcal U_{D,3}\),

\[
\nu_{z_0}:\Lambda^{q-3}R\longrightarrow\mathcal C_{D,3},
\qquad
\Delta\longmapsto[\Delta z_0],
\tag{14}
\]

where \(\mathcal C_{D,3}\) is the cokernel of the actual degree-two column map. Its kernel is exactly the space of first-order multiplier directions admitting the actual degree-two syzygy lift, modulo the full principal quadratic kernel.

By the exact transfer to (8), implication (13) says

\[
\ker\nu_{z_0}
\subseteq
\ker\bigl(\mathfrak o_\Theta\circ\operatorname{pr}_{zE_{q-4}}\bigr).
\]

Consequently the leading operation factors through the image of the full normal map, and

\[
\boxed{\qquad
\operatorname{rank}\nu_{z_0}
\ge\operatorname{rank}\mathfrak o_\Theta.
\qquad}
\tag{15}
\]

This is an actual same-coefficient lower bound. No positive lower estimate for the right-hand rank is supplied here.

At a generic point of the symplectic-power stratum, the normal-deformation theorem also proves that \(\nu\) vanishes on its tangent directions

\[
L^{s-1}\Lambda^2R.
\]

Its \(z\)-component is \(zL^{s-1}W\). Thus (4), restricted to actual cubic classes on that generic open, factors through

\[
\boxed{\qquad
\frac{E_{q-4}}{L^{s-1}W}
=
\bigoplus_{j=0}^{s-2}L^jP_W^{\,2s-1-2j}.
\qquad}
\tag{16}
\]

The quotient is zero at \(s=1\), equivalently \(q=5\), and begins with \(P_W^3\) at \(q=7\). A detection theorem using this block must respect this endpoint; a universal injectivity assertion for (4) cannot simply ignore the empty normal coefficient space.

## Exact Tor target

Fix a symplectic top exterior volume on \(W\). Exterior duality identifies \(J_j\) with \(Q_{N-j}^*\). Dualizing the universal-vector complex, with symmetric powers identified with Cartan divided powers over \(\mathbb C\), gives

\[
\boxed{\qquad
H_2^a(Q)^*
\cong
\operatorname{Tor}_2^E(J,\mathbb C)_{N-a+2}
=
\operatorname{Tor}_2^E(J,\mathbb C)_{q+3}.
\qquad}
\tag{17}
\]

This is the linear Tor strand of \(J\), whose first possible generator degree is \(q+1\). It differs from the already vanishing strand
\(\operatorname{Tor}_i^E(J,\mathbb C)_{q+2+i}\).

Equations (4), (13), and (17) therefore identify a precise normal coefficient pairing with an actual linear Tor group. Both \(Q,J\) and the residual primitive arise from the same \(D,\alpha,\beta\). Neither an independently positioned syzygy space nor a separately chosen odd coefficient is substituted.

The outstanding issue is detection: whether every nonzero actual cubic residual has a nonzero image under some normal \(\eta\), or a sufficient rank lower bound to exclude a coefficient-dominating residual family. Even such leading detection would still have to be combined with the full deformation or incidence argument; (13) alone is only a necessary lifting condition.
