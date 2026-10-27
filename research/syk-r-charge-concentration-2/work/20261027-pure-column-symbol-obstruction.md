# Pure column symbol obstruction

Date: 2026-10-27. Author: Lacia research team.

Status: a canonical necessary obstruction for the pure-hyperplane part of the full column variation, an exact dual Cartan test, and a separation lemma for double exterior contractions. These results await independent review. The separation lemma does not identify its tests with the actual Cartan tests, so normal detection and cubic vanishing remain unproved.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The established full linear resolution and actual invisible-potential elimination are used without a new review. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Setup

Let

\[
q=2s+3\ge5,\qquad N=\dim W=6s+6,\qquad
E=\Lambda W,\qquad D=L^s,
\]

where \(L\) is symplectic. Keep the same actual coefficients

\[
\alpha\in E_{q-1},\qquad\beta\in E_q,\qquad
K=\operatorname{Ann}_E(\alpha,\beta),\qquad
J=\operatorname{Ann}_E(D,\alpha,\beta).
\tag{1}
\]

Write \(A=\operatorname{Sym}(W^*)\), and let \(v\in A_1\otimes W\) be the universal vector. For an exterior module \(M\), set

\[
Z_d^r(M)=
\ker\!\left[v:A_d\otimes M_r\longrightarrow
A_{d+1}\otimes M_{r+1}\right].
\tag{2}
\]

An actual compatible cubic has the established normalized representative

\[
\xi=\tau\chi,\qquad h=\tau g,\qquad
\chi=va(v)+\tau b(v)+\tau^2c,\qquad
g=g_0(v)+\tau g_1(v)+\tau^2g_2.
\tag{3}
\]

Here \(a,b\) are linear, \(g_0\) is quadratic, and the [canonical cubic residual](20261027-compatible-cubic-quadratic-normal-form.md#remaining-second-infinity-obstruction) is

\[
\Theta=vg_0\in Z_3^{q+1}(J).
\tag{4}
\]

The full actual equations in this normalization are

\[
\begin{aligned}
Dg_0&=v(\alpha b+\beta a),&
Dg_1&=v\alpha c-\beta b,&
Dg_2&=-\beta c,\\
v\alpha g_0&=0,&
\beta g_0&=v\alpha g_1,&
\beta g_1&=v\alpha g_2,&
\beta g_2&=0.
\end{aligned}
\tag{5}
\]

These equations are retained throughout. In particular, the space of actual \(\Theta\)'s is not replaced by all of \(Z_3^{q+1}(J)\).

## Exact pure column obstruction

Keep \(\alpha,\beta\) fixed and vary the hyperplane component alone:

\[
D(t)=D+tD_1,\qquad D_1\in E_{q-3},\qquad t^2=0.
\tag{6}
\]

The column remains supported on \(W\). Define

\[
\mathcal E_D=
\operatorname{coker}\!\left[
D:Z_3^{q+1}(K)\longrightarrow Z_3^{2q-2}(K)
\right].
\tag{7}
\]

Multiplication by \(D\) commutes with \(v\), since its exterior degree is even. The same holds for \(D_1\). Consequently the following map is defined by the actual residual alone:

\[
\boxed{\qquad
\mathfrak e_\Theta:E_{q-3}\longrightarrow\mathcal E_D,
\qquad D_1\longmapsto[D_1\Theta].
\qquad}
\tag{8}
\]

**Proposition.** Every first-order lift of the actual compatible cubic in direction \(D_1\) satisfies

\[
\mathfrak e_\Theta(D_1)=0.
\tag{9}
\]

The normalization (3) can be retained to first order. To see this without assuming a family of normal forms, start with an arbitrary compatible derivative \((\dot h,\dot\xi)\). The coefficient of \(\tau^1\) in the differentiated two-pencil equation is

\[
D\dot h_0
=v(\alpha\dot\xi_1+\beta\lambda_2),
\qquad
\dot\xi_0=v\lambda_2,\qquad v\dot h_0=0.
\tag{10}
\]

The pure-\(W\) direction \(D_1\) does not occur in this row: its contribution begins at \(\tau^2\). The established fixed-vector divisibility argument, on its finite interpolation open, therefore applies to (10) with the fixed base coefficients. It gives

\[
\dot\xi_0=0,\qquad
\dot\xi_1=v\dot a+D c_2,\qquad
\dot h_0=v\alpha c_2.
\tag{11}
\]

Subtracting the allowed scalar gauge \(\tau Dc_2\) from \(\dot\xi\), with its prescribed companion correction, removes both the scalar term in \(\dot\xi_1\) and \(\dot h_0\). Thus \(\dot\xi=\tau\dot\chi\) and \(\dot h=\tau\dot g\), with the derivative of \(\chi(0,v)\) still divisible by \(v\).

Differentiate the first equation in (5):

\[
D\dot g_0+D_1g_0
=v(\alpha\dot b+\beta\dot a).
\tag{12}
\]

Set \(\dot\Theta=v\dot g_0\). Multiplication of (12) by \(v\) gives

\[
D\dot\Theta=-D_1\Theta.
\tag{13}
\]

The differentiated last four rows of (5) also give

\[
\alpha\dot\Theta=\beta\dot\Theta=v\dot\Theta=0.
\tag{14}
\]

Hence \(\dot\Theta\in Z_3^{q+1}(K)\), and (13) proves (9).

Let \(\nu_\Theta\) denote the [full column normal map](20261027-column-normal-deformation-obstruction.md#exact-obstruction), with the actual compatible cubic identified with \(\Theta\). The exact lifting criterion and (9) give

\[
\ker\!\left(\nu_\Theta|_{E_{q-3}}\right)
\subseteq\ker\mathfrak e_\Theta,
\qquad
\operatorname{rank}\!\left(\nu_\Theta|_{E_{q-3}}\right)
\ge\operatorname{rank}\mathfrak e_\Theta.
\tag{15}
\]

Thus (8) factors through the image of the full normal map restricted to pure-\(W\) directions. It is only a necessary quotient of that map: the other rows of (5) are not reconstructed from a solution of (13).

At a generic point of the symplectic-power stratum, the full normal map vanishes on orbit tangent directions. Therefore (8) factors further through the actual normal coefficient quotient

\[
\boxed{\qquad
\frac{E_{q-3}}{L^{s-1}E_2}
=\bigoplus_{r=0}^{s-2}L^rP^{2s-2r}.
\qquad}
\tag{16}
\]

At \(q=5\), this quotient is zero.

## Exact dual test

Set \(B=E/(\alpha,\beta)\). Use the Cartan differential

\[
\partial=\sum_i e_i\wedge\frac{\partial}{\partial y_i}
\]

on divided powers, and define the exterior-graded quotient

\[
\mathscr C_3(B)_r=
\frac{\Gamma^3W\otimes B_r}
{\partial(\Gamma^4W\otimes B_{r-1})}.
\tag{17}
\]

Perfect top-wedge pairing identifies \(K_r^*=B_{N-r}\). Polynomial adjunction then gives

\[
Z_3^r(K)^*\cong\mathscr C_3(B)_{N-r}.
\]

Consequently the exact dual of (7) is

\[
\boxed{\qquad
\mathcal E_D^*
\cong
\ker\!\left[
D:\mathscr C_3(B)_{q-1}
\longrightarrow\mathscr C_3(B)_{2q-4}
\right].
\qquad}
\tag{18}
\]

In particular, a literal tensor \(Y\in\Gamma^3W\otimes E_{q-1}\) defines an allowed test precisely when

\[
DY=\partial Z\pmod{(\alpha,\beta)}
\quad\text{for some }
Z\in\Gamma^4W\otimes E_{2q-5}.
\tag{19}
\]

The class of \(Y\) is taken modulo both the coefficient ideal and Cartan boundaries in (17).

For an allowed test define

\[
\mathfrak p_\Theta(Y)
=\langle\Theta,Y\rangle_{\mathrm{pol},\wedge}
\in E_{2q}.
\tag{20}
\]

This is a literal, representative-independent exterior product. The coefficient ideal contributes zero because \(\Theta\) lies in \(K\); a Cartan boundary contributes zero because \(v\Theta=0\). The exact pairing is

\[
\boxed{\qquad
\langle\mathfrak e_\Theta(D_1),[Y]\rangle
=\operatorname{top}_W\!\left(D_1\mathfrak p_\Theta(Y)\right).
\qquad}
\tag{21}
\]

Thus (19), rather than an arbitrary tensor of the right degree, specifies the actual dual tests available for the pure column obstruction. On the generic power-stratum open of (16), their products lie in

\[
\mathfrak p_\Theta(\mathcal E_D^*)
\subseteq
\ker\!\left[L^{s-1}:E_{2q}\longrightarrow E_{N-2}\right].
\tag{22}
\]

## Double contraction separation

The following statement verifies the representation-theoretic part of a proposed cross-product detector. It does not prove condition (19) for the resulting tensors.

Assume \(q\ge7\), equivalently \(s\ge2\), and let

\[
\mathcal N=
\bigoplus_{r=0}^{s-2}L^rP^{2s-2r}
\subset E_{2s}.
\]

Let \(\pi_{\mathcal N^\vee}\) denote the Lefschetz projection of \(E_{2q}\) onto the top-wedge dual of \(\mathcal N\). Equivalently, its image is the kernel in (22), and its kernel consists of the primitive labels zero and two.

**Lemma.** For \(P\in E_{2q+2}\),

\[
\boxed{\qquad
\pi_{\mathcal N^\vee}(\iota_a\iota_bP)=0
\text{ for every }a,b\in W^*
\quad\Longleftrightarrow\quad
P\in\mathbb C L^{q+1}.
\qquad}
\tag{23}
\]

Here \(\iota_a,\iota_b\) are ordinary exterior contractions; they are not restricted to the symplectic trace.

To prove the lemma, first determine

\[
U=\operatorname{span}\{\iota_a\iota_b\eta:
\eta\in\mathcal N,\ a,b\in W^*\}
\subset E_{2s-2}.
\]

Give the exterior algebra its compact symplectic Hermitian metric. Contraction is adjoint to exterior multiplication. Because \(\mathcal N\) is orthogonal to \(L^{s-1}E_2\), every element of \(U\) is orthogonal to \(L^{s-1}\). Hence \(U\) has no scalar Lefschetz component.

Conversely, every positive primitive component occurs. For each even \(\ell\) with \(2\le\ell\le2s-2\), put \(r=s-1-\ell/2\) and choose a primitive highest-weight monomial \(h=e_1\cdots e_\ell\). Then

\[
e_{\ell+1}e_{\ell+2}L^rh
=L^r(e_1\cdots e_{\ell+2})
\]

is a nonzero element of \(\mathcal N\). By contraction adjunction its two contractions have a nonzero pairing with \(L^rh\). Since \(U\) is symplectic invariant and Lefschetz decomposition is multiplicity free, it contains the whole component \(L^rP^\ell\). Therefore

\[
U=\bigoplus_{\ell=2,4,\ldots,2s-2}
L^{s-1-\ell/2}P^\ell.
\tag{24}
\]

For the top-wedge pairing, contraction adjunction also gives

\[
\operatorname{top}_W(\eta\,\iota_a\iota_bP)
=\operatorname{top}_W((\iota_a\iota_b\eta)P)
\]

with a fixed sign if the contraction order is reversed. Thus the left side of (23) means that \(P\) annihilates \(U\). By (24), its annihilator in the complementary degree is exactly the scalar line \(\mathbb C L^{q+1}\). This proves (23).

In particular, let \(j\in J_{q+1}\). If every projected double contraction of the polynomial cross-product \(\Theta(v)j\) vanishes, (23) gives

\[
\Theta(v)j=f(v)L^{q+1}
\]

for a scalar cubic polynomial \(f\). But \(v\Theta(v)=0\), so

\[
f(v)\,vL^{q+1}=0.
\]

The map \(W\to E_{2q+3}\), \(v\mapsto vL^{q+1}\), is injective when \(q\ge7\): its Lefschetz exponent \(q+1=2s+4\) is at most \(N/2-1=3s+2\). The polynomial domain property forces \(f=0\). We conclude

\[
\boxed{\qquad
\Theta J_{q+1}\ne0
\quad\Longrightarrow\quad
\text{some projected double contraction of a coefficient of }
\Theta J_{q+1}\text{ is nonzero}.
\qquad}
\tag{25}
\]

At \(q=5\), the cross-product degree is the top degree and \(vL^{q+1}=0\); both the scalar exception and the empty normal coefficient space must be retained.

## Remaining Cartan lift

On the established full-resolution and invisible-potential opens, the [Cartan boundary pairing](20261027-cartan-cycle-generator-and-detection-gap.md#boundary-pairing) and [actual potential faithfulness](20261027-actual-invisible-potential-elimination.md) imply

\[
\Theta\ne0,\qquad \mathfrak o_\Theta=0
\quad\Longrightarrow\quad
\Theta J_{q+1}\ne0,
\tag{26}
\]

where \(\mathfrak o_\Theta\) is the leading \(z\eta\)-normal operation.

Equations (25)--(26) produce a nonzero vector in the correct pure-\(W\) normal dual space. They do not yet put that vector in the actual image (20), or in the larger full conormal image. For example, contracting \(j\in J\) once does not generally give a cycle for \(\gamma=\beta+z\alpha\):

\[
\gamma\,\iota_a j=(\iota_a\gamma)j,
\]

which need not vanish. Likewise a tensor whose coefficients are double contractions of \(j\) is not automatically a solution of (19).

The remaining bridge is therefore a specific corrected Cartan lift: realize a nonzero projected double-contraction product using tests satisfying (19), or using the full mixed Cartan completion for the column kernel. Without that lift, neither (23) nor the nonzero cross-product in (26) proves a nonzero normal obstruction.
