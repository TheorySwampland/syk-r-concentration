# The actual matrix inverse system of the first higher spin factor

Date: 2026-10-28. Status: the exact inverse-system identification, all catalecticant ranks, and relative-coordinate transport below are proved. Independent review pending. They do not establish a rank for the full second compound or its remaining noncanonical-next intersection.

The unit [entry](../ENTRY.md) was reread in full. This note keeps the complete higher factor from [the pure-factor construction](spin-compound-factor.md), rather than replacing it by the scalar Pfaffian algebra. It provides an explicit pairing for the higher-factor quotient retained in [the relative compound sequence](spin-compound-relative-module.md) and [the conic comparison](spin-compound-conic.md).

## The actual presentation and compact real form

Put $h\ge2$, $q=2h+1$, and $U=\operatorname{Sym}^{2h}\mathbb C^2$. Choose the compact real form of the spin-h representation, an invariant positive real inner product on its real form, and orthogonal coordinates $x=(x_1,x_2,x_3)$ on the adjoint representation. Then

$$
S=\mathbb C[x_1,x_2,x_3],\qquad
Q(x)=x_1^2+x_2^2+x_3^2,\qquad
\Omega(x)=\sum_{a=1}^3x_aJ_a,\qquad
J_a^{\mathsf T}=-J_a.
\tag{1}
$$

This is a constant change of basis from the body and scalar conventions used elsewhere. Each S variable has standard degree one and physical exterior degree two.

Let $P(x)\in S_h\otimes U$ be the actual signed submaximal Pfaffian vector. Its coordinates are a basis of the degree-h harmonics for Q. The accepted scalar Pfaffian resolution gives

$$
\boxed{\ker[\Omega:S\otimes U\to S(1)\otimes U]=SP.}
\tag{2}
$$

Differentiate the universal Pfaffian vector with respect to the skew matrix entries before restricting to the spin plane. For a constant skew matrix $B\in\Lambda^2U$, put

$$
\alpha_B(x)=DP_{\Omega(x)}(B)\in S_{h-1}\otimes U.
$$

Differentiating the polynomial identity $\Omega P=0$ gives

$$
\boxed{\Omega(x)\alpha_B(x)=-BP(x).}
\tag{3}
$$

Thus the actual first higher factor is

$$
M_1=\operatorname{coker}\left[
S(-h+1)\otimes\Lambda^2U
\xrightarrow{\ DP\ }S\otimes U
\right].
\tag{4}
$$

Its corrected pure resolution, including its actual first presentation, is recorded in the pure-factor note. The present proof does not substitute the literal middle formula that was corrected there.

## The matrix potential and moment pairing

In dual variables y set

$$
t=2h-3,\qquad
\boxed{\mathcal T_h(y)=Q(y)^{h-2}\Omega(y).}
\tag{5}
$$

This is a skew-symmetric q-by-q homogeneous matrix of degree t. Define its left apolar relation module by

$$
\operatorname{Ann}\mathcal T_h
=\{F\in S\otimes U:F(\partial_y)^{\mathsf T}\mathcal T_h(y)=0\}.
\tag{6}
$$

For homogeneous $F\in S_d\otimes U$ and $G\in S_{t-d}\otimes U$, use the pairing

$$
\mathcal B_d(F,G)
=\left.\sum_{i,j}(F_iG_j)(\partial_y)(\mathcal T_h)_{ij}(y)\right|_{y=0}.
\tag{7}
$$

Let $d\sigma$ be normalized measure on the real unit sphere. The exact moment formula is

$$
\boxed{
\mathcal B_d(F,G)
=c_h\int_{\mathbb S^2}F(x)^{\mathsf T}\Omega(x)G(x)\,d\sigma(x),
\qquad
c_h=2^{h-2}(h-2)!(2h-1)!!\ne0.}
\tag{8}
$$

To derive it, put $m=h-2$. For any scalar homogeneous polynomial R of degree $2m+1$, the standard Gaussian identity
$\mathbb E[X_i\exp(z\cdot X)]=z_i\exp(Q(z)/2)$ gives

$$
R(\partial_y)[y_iQ(y)^m]\big|_0
=2^m m!\,\mathbb E[X_iR(X)].
$$

The integrand has degree $2m+2$, and its radial moment in dimension three is $(2m+3)!!$. This proves (8) componentwise. The identity extends complex bilinearly.

## Every true presentation relation annihilates the potential

Take $F=\alpha_B$ in degree $h-1$ and any $G\in S_{h-2}\otimes U$. By (3) and skew-symmetry,

$$
\alpha_B^{\mathsf T}\Omega G
=-(\Omega\alpha_B)^{\mathsf T}G
=(BP)^{\mathsf T}G.
\tag{9}
$$

Each coordinate of P is harmonic of degree h, whereas each coordinate of $B^{\mathsf T}G$ has degree $h-2$. Their spherical inner product is zero, since a polynomial of degree $h-2$ restricts to a sum of harmonics of degrees at most $h-2$. Thus

$$
\boxed{DP(\Lambda^2U)\subseteq\operatorname{Ann}\mathcal T_h.}
\tag{10}
$$

The apolar relation space is an S-submodule, so all polynomial multiples of these actual relations are retained. There is a surjection

$$
M_1\longrightarrow (S\otimes U)/\operatorname{Ann}\mathcal T_h.
\tag{11}
$$

This uses the full universal Pfaffian derivative in (3), not only the three derivatives tangent to the spin plane.

## All lower catalecticants are injective

Let $0\le d\le h-2$ and suppose $F\in S_d\otimes U$ is in the left kernel of (7). With coefficient conjugation denoted by a bar, choose

$$
G(x)=Q(x)^{h-d-2}\Omega(x)\overline{F(x)}.
\tag{12}
$$

Its degree is $2(h-d-2)+1+d=t-d$. On the real unit sphere, (8) gives

$$
\begin{aligned}
0=\mathcal B_d(F,G)
&=c_h\int_{\mathbb S^2}
F(x)^{\mathsf T}\Omega(x)^2\overline{F(x)}\,d\sigma(x)\\
&=-c_h\int_{\mathbb S^2}\|\Omega(x)F(x)\|^2\,d\sigma(x).
\end{aligned}
\tag{13}
$$

Thus $\Omega(x)F(x)=0$ on the sphere. Homogeneity makes this a polynomial identity, and (2) gives $F=Pa$ for a polynomial a. Since $\deg P=h>d$, necessarily $F=0$. Therefore

$$
\boxed{\mathcal B_d\text{ is injective on its first factor for }0\le d\le h-2.}
\tag{14}
$$

Skew-symmetry of $\mathcal T_h$ identifies the complementary catalecticant with minus the transpose. Hence every complementary catalecticant is onto. The entire apolar Hilbert function is

$$
\boxed{
\dim\bigl((S\otimes U)/\operatorname{Ann}\mathcal T_h\bigr)_d
=q\min\left\{\binom{d+2}{2},\binom{2h-d-1}{2}\right\},
\quad 0\le d\le2h-3.}
\tag{15}
$$

All other degrees vanish. The positivity in (13) is a specific norm identity for the first matrix factor. It does not assert positivity for the ordinary second compound or its complete Schur remainder.

## Exact identification with the full higher factor

The actual pure resolution of $M_1$ has standard S shifts $(0,h-1,h+1,2h)$ and ranks $(q,qh,qh,q)$, so

$$
\operatorname{Hilb}_{M_1}(z)
=q\frac{1-hz^{h-1}+hz^{h+1}-z^{2h}}{(1-z)^3}.
\tag{16}
$$

Its coefficient formula is exactly (15). Thus the surjection (11) is an isomorphism in every degree:

$$
\boxed{
M_1\cong
(S\otimes U)/\operatorname{Ann}\bigl(Q^{h-2}\Omega\bigr).}
\tag{17}
$$

In particular the true degree-$(h-1)$ presentation image is precisely the corresponding catalecticant kernel. Degrees d and $2h-3-d$ are paired perfectly through the explicit skew matrix potential. The socle has standard degree $2h-3$ and coefficient representation U.

This is a matrix inverse system. It is not a scalar Artinian Gorenstein quotient, and it does not create the compatible graded Sp4 action ruled out for $M_1$ in the pure-factor note.

## Relative change and the fixed body

Let $g\in\operatorname{GL}_3$ act on the scalar presentation by $x\mapsto gx$, so $\Omega_g(x)=\Omega(gx)$ and $DP_g(x)=DP(gx)$. Dual variables transform contragrediently. The chain rule transports (17) to

$$
\boxed{
M_{1,g}\cong(S\otimes U)/\operatorname{Ann}\mathcal T_{h,g},
\qquad
\mathcal T_{h,g}(y)
=Q(g^{-\mathsf T}y)^{h-2}\Omega(g^{-\mathsf T}y).}
\tag{18}
$$

The matrix potential is generally not $Q(gy)^{h-2}\Omega(gy)$. This distinction matters when the body quadratic and the body module are held fixed.

The body remains the complete sum of the $M_{a,b}$ from the spin-body decomposition. No tensor flatness is inferred from (18). Instead, an actual coefficientwise class in $M_{1,g}$ vanishes exactly when all its complementary-degree pairings against (18) vanish. This gives a literal bilinear test for the $M_{1,g}(h-1)$ quotient in the conic comparison. Its extension connecting map and every body relation remain necessary.

The remaining second-compound problem is still the actual noncanonical-next intersection from [the product-kernel reduction](spin-compound-product-kernel.md). This inverse system makes a previously implicit higher-factor constraint explicit; no injectivity or quartic upper bound for that intersection is proved here.

## An actual image inside the scalar algebra

Let $A_h=S/(P)$, with its Frobenius functional normalized by the scalar inverse system $Q^{h-1}$. Differentiation gives the literal matrix identity

$$
\boxed{\Omega(\partial_y)Q(y)^{h-1}
=2(h-1)Q(y)^{h-2}\Omega(y).}
\tag{19}
$$

Consequently the M1 pairing is the scalar Frobenius pairing with one actual matrix insertion:

$$
\boxed{
\ell_{A_h}\bigl(F^{\mathsf T}\Omega G\bigr)
=2(h-1)\mathcal B_d(F,G).}
\tag{20}
$$

The perfect pairing on $A_h$ shows that $F\in\operatorname{Ann}\mathcal T_h$ if and only if $\Omega F=0$ in $A_h\otimes U$. Indeed testing (20) against every complementary-degree G is exactly the Frobenius test for each coordinate of $\Omega F$. Therefore there is an actual graded isomorphism

$$
\boxed{
M_1\xrightarrow{\ \sim\ }
\operatorname{im}\left[
\Omega:A_h\otimes U\longrightarrow A_h(1)\otimes U
\right],
\qquad [F]\longmapsto\Omega F.}
\tag{21}
$$

Its image inclusion is degree zero with the displayed shift. Relation (3) makes this map well-defined directly from the original presentation. The scalar and matrix quotients are still different modules.

For every relative g, let $\ell_{A_g}$ be the scalar functional with inverse system $Q(g^{-\mathsf T}y)^{h-1}$. The chain rule gives
$\Omega_g(\partial_y)Q(g^{-\mathsf T}y)^{h-1}=2(h-1)\mathcal T_{h,g}(y)$.
Thus (20)–(21) hold with the same actual $\Omega_g$ and $A_g$.

The image statement cannot be replaced by the image of an induced operator on Tor without retaining the kernel and cokernel of (21). There is nevertheless a useful exact homotopy in the diagonal tensor model. In the Koszul complex computing $\operatorname{Tor}^S(A_g,M_{a,b})$, use differential
$d=\sum_i(x_i^{A_g}-x_i^{M})\iota_{e_i}$.
On an external spin copy of U put

$$
\mathsf H_g=\sum_i \rho_h(g e_i)\,e_i\wedge-.
$$

The Koszul anticommutation relation gives, with every body channel retained,

$$
\boxed{
d\mathsf H_g+\mathsf H_gd
=\Omega_g(x^{A_g})-\Omega_g(x^M).}
\tag{22}
$$

Hence the scalar and body matrix actions on this external U copy induce the same map on scalar/body Tor. Equation (22) retains the same coefficient matrix and its actual grading. It supplies no assertion that taking the image in (21) commutes with derived tensor, and no assertion that the product-kernel antisymmetry condition is automatic.


No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
