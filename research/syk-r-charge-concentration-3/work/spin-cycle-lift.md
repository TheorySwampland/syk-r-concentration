# The odd-cycle lift and its exact edge contraction

Date: 2026-10-28. Status: frozen at the proved actual distance recurrence, generic nonedge contraction, reduced edge complex, and trace formulas on the specified full-cycle open. The remaining edge-kernel rank is not evaluated. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Let $q=2h+1$, $h\ge2$, and index vertices and edges by $\mathbb Z/q\mathbb Z$. The actual sparse net has

$$
\Omega_{j,j+1}=\ell_j,\qquad
\Omega_{j+1,j}=-\ell_j,
\tag{1}
$$

including the closing edge $q-1\to0$. Each $\ell_j$ is a linear combination of the three fixed body forms. The edge coefficients remain shared in every map. No $\ell_j$ is inverted as an exterior-algebra element.

Write $n=2h+2$ and, first, use the even body

$$
V=\Lambda^{n-2}Z,\qquad W_0=\Lambda^nZ,\qquad
V'=\Lambda^{n+2}Z,
\qquad \dim Z=2n.
$$

The actual compound and corrected map are
$T(X)=-\Omega X\Omega$
and $\mathcal K=T-\Omega c_\Omega/h$ on skew X.

## The common open and its scope

There is a nonempty open in the full q-edge coefficient space on which every product

$$
\boxed{m_{ab}=\ell_a\ell_b:V\longrightarrow V'\text{ is an isomorphism}.}
\tag{2}
$$

Indeed, taking every edge equal to one fixed nondegenerate symplectic form L makes every product $L^2$, which is an isomorphism at these complementary degrees. Each determinant is therefore a nonzero polynomial in the actual edge coefficients. Their finite intersection is nonempty and intersects the open condition that no three coefficient lines are concurrent. This is a uniform parameter argument, not a finite rank computation.

The coincident-edge point witnesses only nonzero determinant polynomials in the full edge space. It is not a point of the no-three-concurrent family and is not transferred to a more constrained chord family. The latter distinction is retained below.

## The whole skew source as a distance chain

For a skew source define its cyclic even-offset bands by

$$
d_k(j)=X_{j,j+2k},\qquad
0\le k\le h,\qquad d_0(j)=0.
\tag{3}
$$

Every unordered pair occurs exactly once among $1\le k\le h$. The last band is the edge band with reversed orientation:
$X_{j,j+1}=-d_h(j+1)$.

For $1\le k\le h-1$, the nonedge equation
$T(X)_{j+1,j+2k+1}=0$
is exactly

$$
\boxed{
m_{j,j+2k+1}d_{k+1}(j)
=m_{j+1,j+2k+1}d_k(j+2)
+m_{j,j+2k}d_k(j)
-m_{j+1,j+2k}d_{k-1}(j+2).}
\tag{4}
$$

To verify it, use the two nonzero entries in each row and column of (1). The four terms of $-\Omega X\Omega$ have source offsets $2k-2$, $2k$, $2k$, and $2k+2$, with precisely the signs in (4).

On (2), (4) determines every band uniquely from the q seed fields

$$
v_j=d_1(j)\in V.
$$

Every inverse in this recurrence is the actual clipped inverse $m_{ab}^{-1}:V'\to V$. The order of the resulting operators is retained; their ratios are not assumed to commute.

The remaining q edge equations are explicit. Put

$$
\begin{aligned}
\mathcal R_j(v)={}&
-m_{j-1,j+1}d_{h-1}(j+2)
+m_{j,j+1}d_h(j+2)\\
&+m_{j-1,j}d_h(j)
+m_{j,j}d_h(j+1).
\end{aligned}
\tag{5}
$$

Then $T(X)_{j,j+1}=-\mathcal R_j(v)$. Hence the entire literal scalar-image lift equation is

$$
\boxed{TX=\lambda\Omega
\quad\Longleftrightarrow\quad
\mathcal R_j(v)=-\ell_j\lambda\quad\text{for all }j,}
\tag{6}
$$

with X reconstructed by (4). In particular, $\lambda=0$ means the complete reduced q-field system $\mathcal R(v)=0$, not a pointwise scalar recurrence.

## A genuine symmetric contraction to the edge source

The recurrence also proves that the actual nonedge-to-nonedge block of T is invertible on a nonempty full-cycle open. At the common-edge witness $\ell_j=L$, all clipped ratios in (4) are identity maps and

$$
d_k(j)=\sum_{a=0}^{k-1}v_{j+2a}.
\tag{7}
$$

Let S be cyclic shift of the q seed positions. The seed-to-edge projection is

$$
v\longmapsto- S\left(1+S^2+\cdots+S^{2h-2}\right)v.
\tag{8}
$$

It is invertible for every odd q. On a qth-root shift eigenvalue $\zeta$, the geometric-sum factor equals h if $\zeta=1$ and
$(1-\zeta^{2h})/(1-\zeta^2)$ otherwise. Since $2h=q-1$ and q is odd, neither numerator nor denominator vanishes in the latter case.

Thus a source with zero edge band and zero nonedge output is zero at this witness. The nonedge source and target dimensions agree, proving invertibility of that block there and hence on a nonempty open. Intersect it with (2) and the coefficient-line arrangement open.

Split the full source into its q edge fields a and all nonedge fields z, and write the actual even-sector operator as

$$
T=\begin{pmatrix}A&B\\B^{\mathsf T}&D\end{pmatrix},
\qquad D\text{ invertible on the stated open}.
$$

The transpose is the actual exterior Frobenius transpose. The complete repaired source and reduced operator are

$$
\boxed{
X(a)=(a,-D^{-1}B^{\mathsf T}a),\qquad
S_{\rm cyc}=A-BD^{-1}B^{\mathsf T}.}
\tag{9}
$$

This is an actual symmetric Schur complement on $V^{\oplus q}$, and

$$
\boxed{\ker T\cong\ker S_{\rm cyc}.}
\tag{10}
$$

Equations (4)–(8) give a separate explicit construction of (9), with the seed-to-edge change included. There is no residual free nonedge source: every such field has been uniquely repaired.

At the common-edge witness the reduced matrix is

$$
\boxed{S_{\rm cyc}=\frac{L^2}{h}\,\mathbf1\mathbf1^{\mathsf T}.}
\tag{11}
$$

For example, setting all edge source fields equal gives constant seeds $-a/h$ in (7), and (5) yields the eigenvalue $qL^2/h$ on the constant edge vector. The canonical difference vectors span its zero-sum complement, proving (11). This is a witness formula, not the rank of the reduced matrix at general edge coefficients.

## The trace correction uses only this endpoint

For an edge source $a_j=X_{j,j+1}$ define the actual maps

$$
c_E(a)=\sum_j\ell_j a_j\in W_0,\qquad
f_E(\lambda)=(\ell_j\lambda)_j\in(V')^{\oplus q}.
\tag{12}
$$

The sparse matrix identity $c_\Omega X=-\operatorname{tr}(X\Omega)/2$ gives $c_\Omega X=c_E(a)$ exactly. Multiplication by $\Omega$ has only edge output. Hence T, $\mathcal K$, and the cofactor inverse $\mathscr R_2$ share the identical nonedge repair (9), and their reduced matrices are

$$
\boxed{
S_T=S_{\rm cyc},\qquad
S_K=S_{\rm cyc}-\frac1h f_Ec_E,\qquad
S_{R_2}=S_{\rm cyc}-\frac1{h-1}f_Ec_E.}
\tag{13}
$$

This specializes the all-lift trace correction to a literal sparse edge block. The reduced corrected map still need not be invertible.

Every solution of

$$
\boxed{S_{\rm cyc}a=f_E\lambda}
\tag{14}
$$

gives the complete lift by (9) and

$$
Y^{\mathsf T}=X(a)\Omega+\lambda I_U,
\qquad Y\Omega=0,
\qquad
\chi=c_E(a)-h\lambda.
\tag{15}
$$

Conversely any literal lift of this form satisfies (14). Its corrected-factor lift is $hX(a)$, because $S_K(ha)=-f_E\chi$. Thus the actual even lift form is

$$
\mathscr B(\psi,\chi)=-h\int_Z\psi\lambda_\chi,
\tag{16}
$$

with $a_\chi,\lambda_\chi$ constrained by (14)–(15). This is a genuine graph specialization of the trace evaluation: every nonedge source has already been eliminated by the same actual D inverse.

## The incoming source control is the cycle Jacobian

The signed Pfaffians may be normalized as

$$
P_i=\prod_{a=0}^{h-1}\ell_{i+1+2a}.
\tag{17}
$$

The two terms of $\Omega P$ agree as matching products, so $\Omega P=0$ literally. Let $J_P$ denote the q-by-q edge Jacobian

$$
(J_P)_{j i}=\frac{\partial P_i}{\partial\ell_j}.
\tag{18}
$$

Each entry is either zero or the product of the other $h-1$ matching edges. The edge component of the full Pfaffian gradient $\alpha_i$ is exactly this derivative. Since $\mathcal K\alpha=0$, its nonedge component is the unique repair in (9). Therefore the full critical pure-factor complex contracts to the actual edge complex

$$
\boxed{
U\otimes\mathcal B_2
\xrightarrow{J_P}
V^{\oplus q}
\xrightarrow{S_K}
(V')^{\oplus q}
\xrightarrow{J_P^{\mathsf T}}
U\otimes\mathcal B_{4h+2}.}
\tag{19}
$$

The standard fixed volume signs are chosen consistently with the original selfdual factor complex. Formula (19) is obtained by contracting the invertible nonedge middle block, so it preserves both pure-factor homology groups and every incoming boundary. In particular,

$$
\operatorname{Tor}_2\cong\ker S_K/\operatorname{im}J_P,
\qquad c_EJ_P=hP^{\mathsf T}.
\tag{20}
$$

The last identity is Euler's identity for the actual degree-h matching products. The canonical ordinary-compound source is also retained: $P\wedge u$ has edge entries $P_j u_{j+1}-P_{j+1}u_j$ and belongs to $\ker S_{\rm cyc}$.

Whenever the common first-factor and conormal hypotheses used to identify the noncanonical quotient are available for this cycle family, (19)–(20) give its complete incoming quotient in edge coordinates. Those additional family opens are not inferred solely from the contraction proved here.

## The complete body requires a clipped image condition

The spectator sector has source $V_z=\Lambda^{n-3}Z$ and target $V'_z=\Lambda^{n+1}Z$. Pair multiplication is generically injective, not an isomorphism. Choose its actual left inverse, for example

$$
m_{ab}^{\rm left}=(m_{ab}^*m_{ab})^{-1}m_{ab}^*.
$$

For this sector (4) means two conditions: its right side must lie in $\operatorname{im}m_{j,j+2k+1}$, and only then is $d_{k+1}$ its unique left-inverse image. Every cokernel condition is retained. They cannot be discarded by applying a formal inverse to the recurrence.

Likewise the full spectator nonedge block is generically injective, witnessed by the scalar nonedge block above tensored with the injective $L^2$. Write $C_z$ for its actual nonedge-row/edge-source block and $B_z$ for the edge-row/nonedge-source block; no adjoint identification of these two rectangular maps is made. If the nonedge block's left inverse is $D_z^{\rm left}$, the exact retained edge domain is

$$
\{a:(1-D_zD_z^{\rm left})C_za=0\},
\tag{21}
$$

and the unique source repair is $-D_z^{\rm left}C_za$. The edge output is $A_za-B_zD_z^{\rm left}C_za$. No same-degree symmetric-square identification is made for that sector. These formulas keep the complete body if a cycle-family spectator statement is still needed.

## Scope of the conic-chord specialization

The lead's actual chord family has

$$
\ell_j=x_--(t_j+t_{j+1})x_0+t_jt_{j+1}x_+,
\qquad
\Omega=x_-A-x_0(TA+AT)+x_+TAT,
$$

with $T=\operatorname{diag}(t_j)$ and A the constant skew cycle. On the fixed body conic it factors as $D(v-t_ju)A D(v-t_ju)$. This is compatible with the matching products and supplies an explicit scalar restriction.

The lead has separately supplied pair-product Lefschetz opens inside that chord family. This note does not yet supply a witness for the full nonedge-block determinant within that subfamily. An odd polygon cannot make every chord equal to one nonsingular form, so the common-edge witness used in (7)–(11) is not transferred there. On a chord point where the nonedge block is proved invertible, the same exact contraction applies; otherwise (4) remains valid with all pair inverses and its edge-projection invertibility remains a separate issue.

The full-cycle result is a genuine all-source contraction to q edge fields, with a matching-product Jacobian as incoming map and an exact trace equation. Establishing the rank of $S_{\rm cyc}$ or the nondegeneracy of (16) is still required. Pointwise division by edge forms, a commuting-ratio replacement, and the coincident-edge rank-one formula do not establish that rank.

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
