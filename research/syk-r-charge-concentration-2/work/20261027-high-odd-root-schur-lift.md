# Root Schur lift of the high odd centralizer

Date: 2026-10-27. Author: Lacia research team. Status: a uniform quadratic Schur minor on the surviving symmetric-upper zero sector, awaiting independent review.

The [unit entry](../ENTRY.md) was reread in full. This note continues the [Cartan contraction](20261027-high-odd-cartan-triangle.md) and the [root and zero calculation](20261027-high-odd-root-zero-sector.md). It uses no finite instance, enumeration, or numerical rank certificate.

Put $q=2m+1\ge5$. A generic actual circulation direction has a surviving zero-weight radical
\[
Z_c=\{z\in\mathfrak{so}(\mathbf1^\perp):[z,c]=0\}
\]
of dimension $m$ in $W_s$. The following result removes all but its unavoidable one or two dimensions at the next Schur order.

**Theorem.** There is a fixed actual direction $\nu\in W_s$, supported on the two roots $\pm(e_1-e_2)$, for which the quadratic Schur form on $Z_c$ has generic rank
\[
2\left\lfloor\frac{m-1}{2}\right\rfloor.
\tag{1}
\]
Its residual dimension is one when $m$ is odd and two when $m$ is even. The circulation $c$ can simultaneously satisfy every nondegeneracy and transversality open from the root and zero calculation. This is a statement about the full Schur correction for the actual first-variation pencil; the correction is not omitted.

The theorem by itself leaves the extreme-weight sector. The final section explains its compatibility with the separate extreme-weight deformation.

## Exact root Schur form

Normalize the exact form on $W_s$ by
\[
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1},
\qquad
F_\eta(\delta,\varepsilon)
=\kappa_m\operatorname{Tr}(T_\delta T_\eta T_\varepsilon).
\]
Let $U,V$ be the root spaces of weights $e_1-e_2,e_2-e_1$. Use the coordinates of equations (10)--(13) in the root and zero note, and define $B_z$ by
\[
F_z(u_p,v_t)=\kappa_m p^{\mathsf T}B_z t.
\]
Thus $B_z=-M(z)$ in that note. Each of these root spaces has dimension $r=q-2$. Assume $B_c$ is invertible.

For a root direction $\nu=u_a+v_b$, the coupling from a centralizer element $z$ to $U\oplus V$, divided by $\kappa_m$, is
\[
L_z=\bigl(b^{\mathsf T}B_z^{\mathsf T},\,-a^{\mathsf T}B_z\bigr).
\]
The normalized root block at $c$ and its inverse are
\[
A_c=\begin{pmatrix}0&B_c\\-B_c^{\mathsf T}&0\end{pmatrix},
\qquad
A_c^{-1}=\begin{pmatrix}0&-B_c^{-\mathsf T}\\B_c^{-1}&0\end{pmatrix}.
\]
Consequently the coefficient of $t^2$ after eliminating the nondegenerate sectors of $F_{c+t\nu}$ is exactly
\[
\boxed{
Q_{c,\nu}(z,z')
=\kappa_m a^{\mathsf T}
\bigl(B_{z'}B_c^{-1}B_z-B_zB_c^{-1}B_{z'}\bigr)b.
}
\tag{2}
\]
Only the displayed root pair contributes: weight preservation forces the two couplings from zero weight to have opposite root weights. In particular, eliminating the other nondegenerate sectors adds nothing to (2).

Equation (2) gives $Q_{c,\nu}(c,-)=0$. Since the form is alternating on the $m$-dimensional space $Z_c$, its rank is at most the number in (1).

This calculation also gives an obstruction for a simpler perturbation. A four-distinct opposite weight pair has multiplicity one. Its analogue of every $B_z$ is a scalar, so the expression in (2) vanishes identically. Such a pair alone cannot lift this zero sector at quadratic order.

## Root matrix in an orthogonal splitting

Let $R=\{3,\ldots,q\}$ and identify
\[
H_R=\{x\in\mathbb C^R:\mathbf1_R^{\mathsf T}x=0\}.
\]
In $H=\mathbf1^\perp\subset\mathbb C^q$, use the orthonormal vectors
\[
u=\frac{e_1-e_2}{\sqrt2},
\qquad
v=\frac{r(e_1+e_2)-2\mathbf1_R}{\sqrt{2rq}}.
\]
Then $H=\langle u,v\rangle\oplus H_R$. Write a skew matrix in this splitting as
\[
z=\begin{pmatrix}
0&a&b^{\mathsf T}\\
-a&0&d^{\mathsf T}\\
-b&-d&C
\end{pmatrix},
\qquad b,d\in H_R,\quad C\in\mathfrak{so}(H_R).
\tag{3}
\]
Extend $C$ by zero on $\mathbb C\mathbf1_R$. Put
\[
\alpha=\sqrt{q/r},\qquad \gamma=\sqrt{q/(2r)},\qquad
G=I_r+\mathbf1_R\mathbf1_R^{\mathsf T}.
\]
The exact root matrix is
\[
\begin{split}
B_z={}&-\alpha aG-C
+\frac1{\sqrt2}(\mathbf1_Rb^{\mathsf T}+b\mathbf1_R^{\mathsf T})
+\sqrt2\operatorname{diag}(b)\\
&+\gamma(\mathbf1_Rd^{\mathsf T}-d\mathbf1_R^{\mathsf T}).
\end{split}
\tag{4}
\]

For verification directly from the root pairing, put $s=\sum_Rp_k$ and $t=\sum_Rt_k$. The vectors $P,Q$ in that pairing have coordinates
\[
P=(-s/\sqrt2,-\gamma s,p_0),\qquad
Q=(t/\sqrt2,-\gamma t,t_0)
\]
in the splitting (3). Also
\[
z_{1k}-z_{2k}-z_{12}=-\alpha a+\sqrt2 b_k.
\]
Substituting these expressions into
\[
p^{\mathsf T}B_zt=-P^{\mathsf T}zQ
+\sum_Rp_kt_k(z_{1k}-z_{2k}-z_{12})
\]
gives (4).

If $b=d=0$ and $z$ ranges through one fixed Cartan subalgebra of $\mathfrak{so}(H_R)$ together with $u\wedge v$, all the matrices in (4) commute. Thus this initial aligned configuration has $Q_{c,\nu}=0$. The next step rotates that configuration and keeps its first nonzero correction.

## Uniform rotation and direction

Write
\[
p=\left\lfloor\frac{m-1}{2}\right\rfloor.
\]
For $p=0$, the asserted rank is zero and requires no construction. Suppose $p\ge1$.

Order the coordinates of $R$ and use its orthonormal Helmert basis
\[
f_k=\frac{e_3+\cdots+e_{k+2}-k e_{k+3}}{\sqrt{k(k+1)}},
\qquad 1\le k\le r-1.
\]
For $j=1,\ldots,p$, put $n_j=4j-3$ and define two rotation planes by
\[
J_{2j-1}=f_{n_j}\wedge f_{n_j+2},
\qquad
J_{2j}=f_{n_j+1}\wedge f_{n_j+3}.
\tag{5}
\]
Here $x\wedge y$ denotes the skew operator $xy^{\mathsf T}-yx^{\mathsf T}$. If $m-1$ is odd, use the two remaining Helmert vectors as the last rotation plane. Set $J_0=u\wedge v$.

Choose nonzero real frequencies $\lambda_0,\ldots,\lambda_{m-1}$ with distinct squares, and put
\[
c_0=\sum_{i=0}^{m-1}\lambda_iJ_i,
\qquad z_0(s)=\sum_{i=0}^{m-1}s_iJ_i.
\tag{6}
\]
Then $c_0$ is regular and its skew centralizer consists exactly of the matrices $z_0(s)$. Equation (4) gives
\[
B_{z_0(s)}=-\alpha s_0G-\sum_{i=1}^{m-1}s_iJ_i.
\tag{7}
\]
In particular, $B_{c_0}$ is invertible: on $\mathbf1_R$ its eigenvalue is $-\alpha\lambda_0(r+1)$, and on the other rotation planes the paired eigenvalue products are $\alpha^2\lambda_0^2+\lambda_i^2>0$.

Define
\[
w=\sum_{j=1}^p f_{n_j+3},\qquad
L=u\wedge w,\qquad
\xi=\sum_{j=1}^p\chi_j,
\qquad
\chi_j=\frac{f_{n_j}-i f_{n_j+2}}{\sqrt2}.
\tag{8}
\]
The fixed actual perturbation is
\[
\nu=u_\xi+v_\xi\in U\oplus V.
\tag{9}
\]
These are the tracefree root vectors used in (2); in particular both root coefficient vectors are $\xi$.

Use an orthogonal rational rotation
\[
g_\epsilon=(I+\epsilon L/2)(I-\epsilon L/2)^{-1},
\qquad
c_\epsilon=g_\epsilon c_0g_\epsilon^{-1},
\qquad
z_\epsilon(s)=g_\epsilon z_0(s)g_\epsilon^{-1}.
\tag{10}
\]
It acts as the identity on $\mathbf1$, so each $c_\epsilon$ remains an actual circulation. Its centralizer is exactly the displayed transported $m$-dimensional space. The derivative of $g_\epsilon$ at zero is $L$.

## First nonzero Schur coefficient

Write $C_s=\sum_{i\ge1}s_iJ_i$. From $[L,z_0(s)]$, the derivatives of the four components in (3) are
\[
\dot a=0,\qquad \dot b=-C_sw,\qquad
\dot d=s_0w,\qquad \dot C=0.
\tag{11}
\]
On $H_R\times H_R$, every term containing $\mathbf1_R$ in (4) drops out. Thus
\[
\chi_j^{\mathsf T}\dot B_s\chi_k
=-\sqrt2\sum_{\ell=1}^p s_{2\ell}
\sum_{a\in R}(\chi_j)_a(\chi_k)_a(f_{n_\ell+1})_a.
\tag{12}
\]
The nested support of the Helmert basis evaluates this expression exactly:
\[
\chi_j^{\mathsf T}\dot B_s\chi_k
=\begin{cases}
h_js_{2j},&j=k,\\
0,&j\ne k,
\end{cases}
\qquad
h_j=-\frac1{\sqrt{2(n_j+1)(n_j+2)}}\ne0.
\tag{13}
\]

Here is the support argument. If $j<k$, the vector $\chi_k$ is constant on the support of $\chi_j$, so their coordinatewise product is a scalar multiple of $\chi_j$, orthogonal to every $f_{n_\ell+1}$. For $j=k$ and $\ell>j$, the latter Helmert vector is constant on the support of $\chi_j$ and $\chi_j^{\mathsf T}\chi_j=0$. For $\ell<j$, the vector $\chi_j$ is constant on the support of $f_{n_\ell+1}$, whose coordinates sum to zero. Finally,
\[
\sum_a(\chi_j)_a^2(f_{n_j+1})_a
=\frac1{2\sqrt{(n_j+1)(n_j+2)}}.
\]
The square of $f_{n_j}$ gives the displayed value, while the square of $f_{n_j+2}$ and the cross term have zero sum against $f_{n_j+1}$. This proves (13) for every $q$ at once.

The right and left eigenvalue functionals of the base matrix (7) on $\chi_j$ are
\[
d_j^R(s)=-\alpha s_0+i s_{2j-1},
\qquad
d_j^L(s)=-\alpha s_0-i s_{2j-1}.
\tag{14}
\]
Differentiating (2), the contribution from the $j$th diagonal entry is
\[
\frac{\kappa_m}{d_j^L(\lambda)d_j^R(\lambda)}
\det\begin{pmatrix}
d_j^L(\lambda)&d_j^R(\lambda)&h_j\lambda_{2j}\\
d_j^L(s)&d_j^R(s)&h_js_{2j}\\
d_j^L(t)&d_j^R(t)&h_jt_{2j}
\end{pmatrix}.
\tag{15}
\]
The cross entries vanish by (13). All inverse-matrix derivatives are included in this determinant; its third entry in the first row is precisely the contribution from differentiating $B_{c_\epsilon}^{-1}$.

Let $ds_i$ denote the coordinate linear functional on the centralizer parameter space, and let $\iota_\lambda\omega(s,t)=\omega(\lambda,s,t)$. Equations (14)--(15) give
\[
\left.\frac d{d\epsilon}\right|_0
Q_{c_\epsilon,\nu}(z_\epsilon(s),z_\epsilon(t))
=\kappa_m\sum_{j=1}^p\rho_j
\iota_\lambda(ds_0\wedge ds_{2j-1}\wedge ds_{2j})(s,t),
\tag{16}
\]
where
\[
\rho_j=
\frac{-2i\alpha h_j}{\alpha^2\lambda_0^2+\lambda_{2j-1}^2}
\ne0.
\tag{17}
\]
On the fixed parameter subspace $s_0=0$, with any unpaired last coordinate also zero, the form in (16) is
\[
\kappa_m\lambda_0\sum_{j=1}^p\rho_j\,
ds_{2j-1}\wedge ds_{2j}.
\tag{18}
\]
It is nondegenerate in dimension $2p$. Therefore the corresponding Pfaffian of the actual quadratic Schur form has a nonzero coefficient of $\epsilon^p$. This proves a rank of at least $2p$ for generic $\epsilon$. The universal radical vector $c_\epsilon$ and alternating parity give the opposite inequality, proving (1).

The use of a rational rotation is only to exhibit a nonzero algebraic minor. On the open of regular circulations with distinct nonzero squared frequencies, the centralizer has the rationally specified basis $c,c^3,\ldots,c^{2m-1}$. Thus the rank condition just proved is a nonempty open condition on the entire circulation space, with the direction (9) fixed. It may be intersected with all the nonempty opens established in the root and zero calculation.

## Compatibility with the extreme deformation

Let $W$ be the extreme-weight space and let $\eta^1\in W$ be an actual triple direction. Let $\eta^2$ be a sum of four-distinct directions used to couple the residual extreme lines. Consider
\[
\eta(\tau)=c+\tau(\nu+\eta^1)+\tau^2u\eta^2.
\tag{19}
\]
The root direction obeys
\[
F_\nu|_{W\times W}=0,
\qquad F_\nu(Z_c,W)=0.
\]
Every extreme direction annihilates all zero-weight vectors: an opposite extreme weight is absent from $W_s$. Also $F_{\eta^2}(Z_c,Z_c)=F_{\eta^2}(Z_c,W)=0$ by weight.

After eliminating the nondegenerate sector of $F_c$, the order-$\tau^2$ block on $Z_c$ is therefore exactly (2). Its order-$\tau^2$ cross block with $W$ vanishes. Indeed, two selected root weights sum to $0$ or $\pm2(e_1-e_2)$, none of which is an opposite extreme weight. A selected root and two extreme weights also cannot sum to zero: two extreme weights never sum to a root. To see the latter statement, two different carriers each retain a positive coefficient, whereas one root has only one positive coefficient; equal carriers retain coefficient four.

Thus the leading quadratic blocks on $Z_c$ and on the residual extreme space are separate. Eliminating the order-$\tau$ nondegenerate triple blocks does not change (2) at order $\tau^2$. This is the compatibility needed to add the rank (1) to the rank supplied by a valid extreme-line matching and its retained Schur correction.

There is a useful parity identity for that assembly. If the extreme construction leaves only its alternating parity
\[
\epsilon=\binom q3\bmod2=m\bmod2,
\]
then its residual plus the residual from (1) is always two. Together with the established $W_e$ zero bound $q-m=m+1$ and the canonical line, the resulting conditional whole-block allowance is $m+4$. The extreme matching and its noncancellation are supplied separately; they are not assumed proved by this note.
