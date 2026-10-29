# The remaining Pfaffian-base auxiliary pencil

Date: 2026-10-28. Status: the exact common-vector reduction and automatic quadratic identity below are proved. The retained raw source on this branch is not excluded. This is the stopping boundary for the current rank-two batch.

The unit [entry](../ENTRY.md) was reread in full. The companion [auxiliary-pencil note](eta-rank-two-auxiliary-pencil.md) treats the actual joint response and pencils whose common vector is outside the Pfaffian surface. The present note keeps the remaining common vector on that surface. It does not infer a dimension bound for the coefficient-span image from the smaller auxiliary parameter space.

## The actual common-vector source

Put \(q=2h+1\), \(r=h+1\), and

\[
Z=E_{2r}\otimes H_2,\qquad \dim Z=4r.
\]

Let \(S_1=\mathcal L\) be the actual three-dimensional body-form space, and let \(\Omega\) be a ternary Pfaffian net on the established height-three and product open. Its Pfaffian map

\[
P:\mathbb P(S_1^*)\longrightarrow\mathbb P(U)
\tag{1}
\]

is an embedding, since the actual product map identifies \(\operatorname{Sym}^2\langle P_i\rangle\) with the complete degree-\(2h\) system.

Fix a coefficient point \(t\) and a representative \(u=P(t)\). The map

\[
S_1^*\longrightarrow U^*,\qquad x\longmapsto\Omega(x)u
\]

has kernel exactly \(\mathbb Ct\). Its kernel contains \(t\); a second independent kernel vector would give a coefficient line on which every Pfaffian vector is proportional to \(u\), contrary to (1). Thus

\[
F=\Omega u=f_1L_1+f_2L_2,
\qquad
\langle L_1,L_2\rangle=\operatorname{ann}(t),
\qquad f_1,f_2\text{ independent}.
\tag{2}
\]

Consider a source with common auxiliary vector

\[
a=u\wedge s,\qquad
s\in U\otimes\Lambda^{2r-2}Z.
\tag{3}
\]

A rank-two all-decomposable auxiliary pencil is the special case
\(s=v\alpha+w\beta\), where \(u,v,w\) are independent and \(\alpha,\beta\) are independent body coefficients. The full raw equation is

\[
F\wedge V=0,\qquad V=\Omega s\in U^*\otimes\Lambda^{2r}Z.
\tag{4}
\]

Every entry and coefficient in (4) belongs to the same original net.

## A middle-degree intersection for the actual body

Suppose \(t\) is outside the invariant conic in \(\mathbb P(S_1^*)\). The body \(\operatorname{SL}_2\) action then puts its annihilating plane into the form

\[
\operatorname{ann}(t)=\langle B_+,B_-\rangle.
\]

There is a decomposition \(Z=Z_+\oplus Z_-\), with each half symplectic of dimension \(2r\), such that \(B_+\) is its symplectic form on \(Z_+\) and \(B_-\) is its symplectic form on \(Z_-\).

The exact middle-degree identity is

\[
\boxed{
\operatorname{Ann}(B_+,B_-)_{2r}
\cap
(B_+,B_-)\Lambda^{2r-2}Z=0.}
\tag{5}
\]

To prove it, split by bidegree \((i,j)\) on the two halves. Since \(B_+\) is injective in degree \(i\le r-1\), its annihilator requires \(i\ge r\). The analogous condition for \(B_-\) requires \(j\ge r\). At total degree \(2r\), only \((i,j)=(r,r)\) remains, and

\[
\operatorname{Ann}(B_+,B_-)_{2r}
=P^rZ_+\otimes P^rZ_-,
\tag{6}
\]

where \(P^rZ_\pm=\ker(B_\pm:\Lambda^rZ_\pm\to\Lambda^{r+2}Z_\pm)\).

The Lefschetz decompositions

\[
\Lambda^rZ_\pm
=
P^rZ_\pm\oplus B_\pm\Lambda^{r-2}Z_\pm
\]

show that the product of the two primitive summands has zero intersection with the sum of the two ideal summands. This proves (5) for the full exterior body, without removing any representation channel.

## The scalar pairing vanishes literally

Contract (4) on the auxiliary factor by \(u\). Alternation gives \(F(u)=0\), and hence

\[
F\,\sigma=0,
\qquad
\sigma=F(s),
\tag{7}
\]

up to the fixed harmless sign in the definition of \(\Omega s\). Independence of \(f_1,f_2\) implies

\[
L_1\sigma=L_2\sigma=0.
\]

But

\[
\sigma=L_1 f_1(s)+L_2 f_2(s)
\in(L_1,L_2)\Lambda^{2r-2}Z.
\tag{8}
\]

For nonisotropic \(t\), equations (5), (7), and (8) therefore give

\[
\boxed{\Omega(u,s)=0\quad\text{literally}.}
\tag{9}
\]

No eta assumption is needed for (9). In particular, it holds for arbitrary coefficient-dependent sources satisfying the actual raw equation (4).

For a skew matrix \(a=u\wedge s\) over the even exterior coefficient algebra, direct matrix multiplication gives \(a\Omega a\) equal, up to convention sign, to \(\Omega(u,s)a\). Consequently

\[
\boxed{a\Omega a=0}
\tag{10}
\]

already follows from the raw equation on this whole nonisotropic common-\(u\) branch. If \(a=u\wedge s\) and \(b=u\wedge s'\) are two raw sources with this same \(u\), polarization also gives

\[
a\Omega b+b\Omega a=0.
\tag{11}
\]

Thus the first persistent quadratic identity does not distinguish genuine persistent limits from arbitrary raw vectors within this branch. This statement is about an actual raw branch, unlike the larger counterfamily in [the persistent-symbol boundary](eta-persistent-symbol-boundary.md).

## The retained cochain condition

The rest of (4) is not removed. Let \(H_F=\langle f_1,f_2\rangle\subset U^*\). Projection to \(U^*/H_F\) gives

\[
V_{U^*/H_F}
\in
(U^*/H_F)\otimes
\operatorname{Ann}(L_1,L_2)_{2r}.
\tag{12}
\]

In the nonisotropic case, the last factor is exactly the primitive product (6). It is not zero. After choosing a complement to \(H_F\), the two remaining coordinates satisfy the actual cochain equation

\[
L_1V_2-L_2V_1=0.
\tag{13}
\]

They must still come from the same source \(V=\Omega s\), with \(s=v\alpha+w\beta\) in the rank-two case. Equations (12)--(13) are not conditions on an independently selected cochain.

The full eta-cycle condition remains separate. Choosing \(s\) in a fixed complement to \(\mathbb Cu\), it is exactly \(\eta s=0\), or \(\eta\alpha=\eta\beta=0\) in the displayed rank-two form. The body coefficients also remain in the proved full summed ideal \(\mathcal L\Lambda^{q-3}Z\). Neither condition has been used to replace the raw equation.

At an isotropic coefficient point \(t\), its annihilating plane is tangent to the body conic. The separated-half decomposition proving (5) does not apply. Equations (7)--(8) remain valid, but (9) is not asserted there.

## The precise remaining family

For an all-decomposable auxiliary pencil with common vector on the Pfaffian surface, its auxiliary parameter is

\[
t\in\mathbb P^2,\qquad
K=u\wedge R,\qquad
R\in\operatorname{Gr}(2,U/\mathbb Cu).
\]

Its parameter dimension is

\[
\boxed{2+2(q-3)=2q-4.}
\tag{14}
\]

This is only the auxiliary-pencil dimension. The possible body coefficient planes solving (4), (12)--(13), eta closure, and the full-ideal restriction are still coupled to that parameter. Equation (14) is not a bound on the actual Grassmann image \(\Sigma_2(\Omega)\).

The current stopping boundary consists of these on-surface pencils, including the separate isotropic locus, and auxiliary pencils containing nondecomposable bivectors. The generic raw rank-one exclusion and the outside-surface Grassmann-pencil reduction do not remove them.

No new full compound injection, actual kernel counterexample, RC conclusion, finite rank computation, RESULT edit, or commit is asserted.
