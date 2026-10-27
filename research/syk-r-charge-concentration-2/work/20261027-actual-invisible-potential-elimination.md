# Elimination of the actual invisible potential

Date: 2026-10-27. Author: Lacia research team.

Status: elimination of the potential-to-quotient kernel for the actual coefficient ideal on a nonempty complex open, awaiting independent review. The result holds in every homogeneous polynomial degree and for every odd coefficient \(\beta\), both at a fixed symplectic power and on a nonempty open of full even coefficient pairs. It does not eliminate the separate submodule missed by multiplication to the top normal target.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The argument uses the established compact primitive pairing, symplectic Lefschetz injectivity, and elementary polynomial lifting. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged theorem is used.

## Statement

Let

\[
q=2s+3\ge5,\qquad N=\dim W=6s+6=3q-3,
\qquad E=\Lambda W,
\]

and fix a symplectic form \(L\in E_2\). Set

\[
D=L^s,\qquad p=q+1,\qquad
\alpha\in E_{q-1},\quad \beta\in E_q,
\]

\[
I_0=(D,\alpha),\qquad I=(D,\alpha,\beta),
\qquad Q=E/I,\qquad J=\operatorname{Ann}_E(I).
\tag{1}
\]

Write \(S=\operatorname{Sym}(W^*)\), and let \(v\in S_1\otimes W\) be the universal vector. For each \(d\ge0\), define the exterior-graded module

\[
C_d(Q)=\operatorname{coker}\bigl[
v:S_{d-1}\otimes Q(-1)\longrightarrow S_d\otimes Q
\bigr],\qquad S_{-1}=0.
\tag{2}
\]

**Theorem.** There is a nonempty complex Zariski-open set \(U\subset E_{q-1}\), depending only on \(D\), such that for every \(\alpha\in U\), every \(\beta\in E_q\), every \(d\ge0\), and every potential

\[
g\in S_d\otimes E_q,
\qquad \Theta=vg\in S_{d+1}\otimes J_p,
\]

one has

\[
\boxed{\qquad [g]=0\text{ in }C_d(Q)_q
\quad\Longrightarrow\quad \Theta=0.\qquad}
\tag{3}
\]

The converse follows from the ambient universal-vector Koszul complex. Thus the two kernels agree on the space of potentials with \(vg\in S_{d+1}\otimes J_p\). No additional quadratic normal-form row or full linear resolution of \(J\) is needed for (3).

## Compact separation for the even ideal

Choose a Darboux basis

\[
W=\bigoplus_{i=1}^{3s+3}\langle e_i,f_i\rangle,
\qquad L=\sum_i e_if_i,
\]

and let \(C\) be the antilinear multiplicative map with

\[
Ce_i=f_i,\qquad Cf_i=-e_i.
\]

Then \(CL=L\), and \(C^2=(-1)^k\) on \(E_k\). In particular, \(C^2=1\) on the even coefficient space \(E_{q-1}\).

The primitive space in the relevant degree is

\[
P^p=\ker\bigl[L^s:E_p\longrightarrow E_{p+2s}\bigr]
=\operatorname{Ann}(D)_p,
\tag{4}
\]

because the symplectic half-dimension is \(3s+3\) and \((3s+3)-p+1=s\). The established [compact primitive pairing](compact-orbit-forced-image-positivity-20261027.md#compact-conjugation) gives

\[
\operatorname{top}_W\bigl(wL^{s-1}Cw\bigr)
=(-1)^{p(p-1)/2}(s-1)!\,\|w\|^2
=(-1)^s(s-1)!\,\|w\|^2
\qquad(w\in P^p).
\tag{5}
\]

Here the Darboux monomials are orthonormal and \(\operatorname{top}_W(\prod_i e_if_i)=1\). Only definiteness up to the fixed sign is used.

Suppose \(C\alpha=\alpha\). Then \(I_0\) is \(C\)-stable. If

\[
w\in (I_0)_p\cap\operatorname{Ann}(D,\alpha)_p,
\]

then \(w\in P^p\), while \(Cw\in I_0\). Since \(w\) annihilates both generators of \(I_0\), it annihilates every element of that ideal. In particular, \(wCw=0\), so the left side of (5) vanishes. Definiteness gives \(w=0\). Therefore

\[
\boxed{\qquad
(I_0)_p\cap\operatorname{Ann}(D,\alpha)_p=0
\quad\text{whenever }C\alpha=\alpha.
\qquad}
\tag{6}
\]

This step involves only the even coefficient \(\alpha\). It imposes no reality condition on the odd coefficient \(\beta\).

## Complex open with controlled rank

The desired complex-open statement follows from (6), but it is necessary to control the varying image dimension of \((I_0)_p\). Define polynomial matrix families

\[
A_\alpha:E_4\oplus E_2\longrightarrow E_p,
\qquad A_\alpha(a,b)=Da+\alpha b,
\]

\[
B_\alpha:E_p\longrightarrow E_{2q-2}\oplus E_{2q},
\qquad B_\alpha(w)=(Dw,\alpha w).
\tag{7}
\]

Thus \(\operatorname{im}A_\alpha=(I_0)_p\), and \(\ker B_\alpha=\operatorname{Ann}(D,\alpha)_p\). For every \(\alpha\),

\[
\dim\bigl(\operatorname{im}A_\alpha\cap\ker B_\alpha\bigr)
=\operatorname{rank}A_\alpha
-\operatorname{rank}(B_\alpha A_\alpha).
\tag{8}
\]

Let \(r=\max_\alpha\operatorname{rank}A_\alpha\). The locus where \(A_\alpha\) has rank \(r\) is nonempty and Zariski open. Since \(C^2=1\) on \(E_{q-1}\), its fixed locus is a real form of that complex vector space and is complex Zariski dense. Indeed, after choosing a real basis, a complex polynomial vanishing on this locus vanishes on \(\mathbb R^m\), and hence is the zero polynomial. Choose a \(C\)-real \(\alpha_0\) in the maximal-rank locus.

At \(\alpha_0\), equations (6) and (8) give

\[
\operatorname{rank}(B_{\alpha_0}A_{\alpha_0})=r.
\]

Consequently

\[
U=\{\alpha:\operatorname{rank}(B_\alpha A_\alpha)=r\}
\tag{9}
\]

is a nonempty complex Zariski open, defined by nonvanishing of at least one \(r\times r\) minor. The inequalities

\[
\operatorname{rank}(B_\alpha A_\alpha)
\le\operatorname{rank}A_\alpha\le r
\]

show that every point of \(U\) also has \(\operatorname{rank}A_\alpha=r\). Equation (8) therefore proves

\[
(I_0)_p\cap\operatorname{Ann}(D,\alpha)_p=0
\qquad(\alpha\in U).
\tag{10}
\]

No openness assertion across lower-rank strata of \(A_\alpha\) is used, and no generic-rank assumption on \(B_\alpha\) is required.

Fix \(\alpha\in U\) and any \(\beta\). Since \(J_p\subseteq\operatorname{Ann}(D,\alpha)_p\), the projection

\[
j:J_p\longrightarrow H:=E_p/(I_0)_p
\tag{11}
\]

is injective. This is the sole separation property needed for the polynomial step.

## Polynomial lift

Suppose \([g]=0\) in (2). Lifting the quotient boundary and then the coefficient ideal gives

\[
g=vc+Da+\alpha b+\beta f,
\tag{12}
\]

where

\[
c\in S_{d-1}\otimes E_{q-1},\quad
a\in S_d\otimes E_3,\quad
b\in S_d\otimes W,\quad f\in S_d.
\]

For \(d=0\), the first summand is absent. Applying \(v\) and projecting to \(H\) eliminates the \(D\) and \(\alpha\) terms. Since \(q\) is odd, \(v\beta=-\beta v\), so

\[
j(\Theta)=-f\,b_\beta(v),
\qquad
b_\beta:W\longrightarrow H,\quad
b_\beta(v)=[\beta v].
\tag{13}
\]

If \(f=0\), the injectivity of \(j\) immediately gives \(\Theta=0\). Assume \(f\ne0\).

Reduce (13) modulo the fixed subspace \(j(J_p)\subset H\). It yields

\[
f\,\overline b_\beta(v)=0
\quad\text{in }S_{d+1}\otimes(H/j(J_p)).
\]

The polynomial ring \(S\) is a domain, and the tensor factor is a finite-dimensional complex vector space. Thus multiplication by the nonzero scalar polynomial \(f\) is injective, and \(\overline b_\beta(v)=0\). The entire linear map \(b_\beta\) therefore has image in \(j(J_p)\).

By (11), it has a unique linear lift

\[
F:W\longrightarrow J_p,\qquad jF=b_\beta.
\tag{14}
\]

Applying the same injection to (13) gives the polynomial identity

\[
\Theta=-fF\in S_{d+1}\otimes J_p.
\tag{15}
\]

This proves linearity of the lift directly. It does not divide a vector-valued polynomial pointwise, and it does not assume a polynomial section varying with \(\beta\).

## Vanishing of the lift

The identity \(v\Theta=v^2g=0\), combined with (15) and the domain property of \(S\), gives

\[
vF=0.
\tag{16}
\]

The ambient universal-vector Koszul complex is exact at polynomial degree one and exterior degree \(p<N\). Hence

\[
F=va_0\qquad\text{for some }a_0\in E_{p-1}=E_q.
\tag{17}
\]

For completeness, if \(h=\sum_i\partial_{x_i}\iota_{e_i^*}\) is the usual contraction homotopy, then \(vh+hv\) acts on \(S_1\otimes E_p\) by the nonzero scalar \(N+1-p\). Thus (16) gives (17) with \(a_0=hF/(N+1-p)\).

Since \(F\) takes values in \(J_p\), one has \(DF=0\). The degree of \(D\) is even, so (17) implies

\[
vDa_0=0.
\]

The form \(Da_0\) has exterior degree \(2q-3<N\). A form in a degree below the top that is annihilated by every vector is zero, so \(Da_0=0\). Finally, symplectic Lefschetz gives the central isomorphism

\[
D=L^s:E_q\xrightarrow{\ \sim\ }E_{2q-3},
\tag{18}
\]

because \(q+s=3s+3=N/2\). Therefore \(a_0=0\), then \(F=0\), and then \(\Theta=0\). This proves (3).

Conversely, \(vg=0\) in the ambient exterior algebra implies \(g=vc\) by the same universal-vector Koszul exactness, since \(q<N\). For \(d=0\), it implies \(g=0\). In either case \([g]=0\) in \(C_d(Q)_q\), proving the claimed equality of kernels.

## Consequence for normal detection

The same conclusion also holds on a nonempty open of full even coefficient pairs

\[
(D,\alpha)\in E_{q-3}\oplus E_{q-1},
\]

with every \(\beta\) and every homogeneous polynomial degree still permitted. To justify this finite-rank promotion, let \(A_{D,\alpha}\) and \(B_{D,\alpha}\) denote (7) with both even coefficients variable. On the central-isomorphism open for \(D\), the rank of \(A_{D,\alpha}\) is at most

\[
r_*=\dim E_4+\dim E_2-\mathbf1_{q=5}.
\]

For \(q=5\), the removed line is the unavoidable relation \((\alpha,-D)\). For \(q\ge7\), the displayed bound is simply the full source dimension. The established top joint injection and its [lower-degree descent](20261027-joint-quotient-linear-resolution.md#hilbert-series-and-betti-number) attain this bound at a power column: multiplication by \(\alpha\) modulo \((D)\) is injective on \(E_2\), except for exactly the scalar \(D\) line when \(q=5\).

Choose such a maximum-rank \(C\)-real \(\alpha\), using the Zariski density already proved. Compact separation then gives

\[
\operatorname{rank}(B_{D,\alpha}A_{D,\alpha})=r_*
\]

at that power witness. A nonzero minor supplies a full even-pair open on which the same equality holds, and hence on which \((D,\alpha)_p\cap\operatorname{Ann}(D,\alpha)_p=0\). Intersect it with the central-isomorphism open. The polynomial argument (11)--(17) uses only that separation and the central isomorphism (18), so it applies unchanged to every pair in this full open. No reality condition is imposed on its generic points or on \(\beta\).

For the actual quadratic potential \(g_0\), take \(d=2\). In the notation of the [Cartan cycle and detection-gap note](20261027-cartan-cycle-generator-and-detection-gap.md), the theorem gives

\[
\boxed{\qquad R(\ker\kappa)=0.\qquad}
\tag{19}
\]

This eliminates the actual invisible residual branch that was previously only bounded in dimension. The open \(U\) can be intersected with the established nonempty generic coefficient opens, because the ambient coefficient space is irreducible; \(U\times E_q\) already permits every \(\beta\). The same open works for all polynomial degrees, without an infinite intersection of degree-dependent opens.

The remaining normal-detection question is the interaction with the submodule \(\mathcal L\subset C_2(Q)\) annihilated by multiplication to its top degree. The present theorem proves that a nonzero actual residual has a nonzero potential class in \(C_2(Q)_q\); it does not prove that this class avoids \(\mathcal L_q\).
