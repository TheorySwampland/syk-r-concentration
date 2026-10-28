# The canonical-next trace and its actual middle Gram form

Date: 2026-10-28. Status: the matched Gram coefficients and generic axial/relative vanishing of the canonical-next trace below are proved. Independent review pending. The noncanonical-next intersection from the product-kernel note remains unbounded.

The unit entry was reread in full. This note keeps the [product-kernel proof](spin-compound-product-kernel.md) frozen and addresses only its remaining trace in body type $(1,1)$. It does not duplicate the separate incidence argument.

## The trace criterion in the actual multiplicity module

Let $h\ge2$, $r=h+1$, $q=2h+1$. The relevant body multiplicity is
$M_{0,2}=V_{(h+1,h-1)}^{\operatorname{Sp}_4}$.
Its bottom is spin one in physical degree two. At middle physical degree $2r=2h+2$ it has the actual presentation

$$
\mathcal M_h=
\frac{S_h\otimes V_1}
{\nabla\mathcal H_{h+1}},
\qquad
S=\mathbb C[x_1,x_2,x_3],\quad
Q=x_1^2+x_2^2+x_3^2,\quad
\mathcal H_j=\ker(\Delta|S_j).
\tag{1}
$$

Here $V_j$ denotes spin j, and $\nabla\mathcal H_{h+1}$ is the first Cartan relation, not an imposed extra quotient. Its representation is $V_{h+1}$.

For the relative scalar Pfaffian harmonic space $\mathcal H_h^g\subset S_h$, define the actual multiplication map

$$
p_g:\mathcal H_h^g\otimes V_1\longrightarrow\mathcal M_h,
\qquad f\longmapsto[f].
\tag{2}
$$

The body Frobenius pairing is nondegenerate at the middle degree. After pairing the fixed primitive $\operatorname{Sp}(E)$ factor with its dual, denote the resulting multiplicity pairing by $\mathscr F$.

In the product-kernel note, the trace is $\tau=p_g(\beta)$ and satisfies $P_g\tau=0$. By body Frobenius duality, the latter condition is exactly

$$
\mathscr F(\tau,\operatorname{im}p_g)=0.
\tag{3}
$$

Thus nondegeneracy of the actual restriction
$\mathscr F|_{\operatorname{im}p_g}$
forces $\tau=0$. No positivity is assumed.

## Derivation of the actual matrix inverse system

Choose symplectic E coordinates and fix the bottom highest vector using the first two E indices. Pair it against the corresponding lowest E vector. In one E block write the four exterior coordinates as $a,b,c,d$, so the generating two-form is

$$
XB_++YB_0+ZB_-
=Xab+\frac Y2(ad-bc)+Zcd.
$$

Its top coefficient in the exponential is $XZ-Y^2/4$. If one occupies the E-vector with H-spinor $\xi$ and the dual E-vector with H-spinor $\zeta$, the remaining coefficient is

$$
\xi^{\mathsf T}
\begin{pmatrix}Z&-Y/2\\-Y/2&X\end{pmatrix}\zeta.
$$

The first two occupied E blocks therefore give the symmetric square of this adjugate matrix; the other $r-2=h-1$ blocks give the $(h-1)$st power of the determinant. Converting the spin-one symmetric square to orthogonal three-vector coordinates yields, up to one fixed nonzero normalization,

$$
\boxed{
\mathscr F_{ij}(x)
=Q^{h-1}\bigl(2x_ix_j-Q\delta_{ij}\bigr).}
\tag{4}
$$

This is the actual exterior Frobenius matrix. One way to verify the last conversion is to identify the trace-zero two-spinor matrix R with $R^2=-QI$. On its symmetric square,
$\operatorname{Sym}^2R=QI+\rho_1(R)^2/2$;
in orthogonal three-vector coordinates $\rho_1(R)^2=4(xx^{\mathsf T}-QI)$, giving (4).

For homogeneous vector polynomials f,g of degree h, their pairing is
$\sum_{i,j}(f_ig_j)(\partial)\mathscr F_{ij}|_0$.
Let $\langle\ ,\ \rangle_{\mathbb S^2}$ be normalized spherical integration in the compact real model. Gaussian moment differentiation of (4) gives

$$
\boxed{
\mathscr F(f,g)=\kappa_h\left[
(2h+3)\langle x\cdot f,x\cdot g\rangle_{\mathbb S^2}
-(h+1)\langle f,g\rangle_{\mathbb S^2}
\right],\qquad \kappa_h\ne0.}
\tag{5}
$$

For example, with the normalization in (4),
$\kappa_h=2^h(h-1)!(2h+1)!!$.
Indeed differentiation against $Q^h$ gives Gaussian moments with factor $2^hh!$, while differentiation against $x_ix_jQ^{h-1}$ is Gaussian integration against $(x_ix_j-\delta_{ij})$ with factor $2^{h-1}(h-1)!$. The radial moment ratio is $2h+3$. Formula (5) extends complex bilinearly.

## Exact matched coefficients

At the matched point,

$$
\mathcal H_h\otimes V_1=V_{h+1}\oplus V_h\oplus V_{h-1}.
$$

The first summand is the relation space in (1). The complete Gram coefficients on these three summands, relative to the spherical norm and up to the same factor $\kappa_h$, are

$$
\boxed{
0,\qquad -(h+1),\qquad \frac{2h+1}{2h-1}.}
\tag{6}
$$

For the first summand take $f=\nabla Y$, $Y\in\mathcal H_{h+1}$. Euler's identity and the spherical gradient norm give
$\|x\cdot f\|^2/\|f\|^2=(h+1)/(2h+3)$, so (5) is zero.

For spin h take the toroidal field $f=x\times\nabla Y$, $Y\in\mathcal H_h$. Its radial component is zero, giving the second coefficient.

For spin $h-1$, put $R\in\mathcal H_{h-1}$ and

$$
f_R=xR-\frac{Q}{2h-1}\nabla R.
\tag{7}
$$

Each component is harmonic of degree h. On the unit sphere its radial coefficient is $h/(2h-1)$, and its tangential coefficient is $-1/(2h-1)$. Hence
$\|x\cdot f_R\|^2/\|f_R\|^2=h/(2h-1)$.
Substitution in (5) gives the last coefficient in (6).

In particular, the matched spin-$h-1$ image is not isotropic. The actual matched image is nondegenerate, with dimension $4h$, although its two irreducible Gram signs are opposite. Therefore the canonical-next trace vanishes in the matched case.

## The second copy needed for deformation

The other spin-$h-1$ copy in $\mathcal M_h$ is represented by

$$
g_R=Q\nabla R,\qquad R\in\mathcal H_{h-1}.
\tag{8}
$$

It is independent of the matched image: its components belong to $Q\mathcal H_{h-2}$, while all matched components belong to $\mathcal H_h$; the relations in (1) also have harmonic components.

The actual two-copy Gram matrix on the ordered pair $(f_R,g_R)$, with $\langle R,R'\rangle_{\mathbb S^2}$ factored out, is

$$
\boxed{
\kappa_h
\begin{pmatrix}
\dfrac{h(2h+1)}{(2h-1)^2}
&
\dfrac{h(h-1)(2h+3)}{2h-1}\\[6pt]
\dfrac{h(h-1)(2h+3)}{2h-1}
&
-2(h-1)
\end{pmatrix}.}
\tag{9}
$$

This follows directly from (5). The two vectors are orthogonal for the ordinary spherical vector norm, but their radial inner product is $h(h-1)/(2h-1)$. The diagonal entries in (9) have opposite nonzero signs for $h\ge2$, so its determinant is strictly negative after removing $\kappa_h^2$. This proves the needed higher-copy nondegeneracy explicitly, rather than inferring it from a positive-form analogy.

Consequently the sum of the matched image and the copy (8) is a nondegenerate subspace of dimension

$$
4h+(2h-1)=6h-1.
\tag{10}
$$

## Actual axial deformation of the harmonic image

Use the concrete coordinate dilation

$$
T_t f(x_1,x_2,x_3)
=f(x_1,x_2,(1+t)x_3),
\qquad
\mathcal H_h(t)=T_t\mathcal H_h.
\tag{11}
$$

This is the relative axial coefficient change; its tangent operator is
$D=x_3\partial_{x_3}$.
Apply it componentwise to a matched relation $\nabla Y$, with
$Y\in\mathcal H_{h+1}$.
The derivative is

$$
D\nabla Y=\nabla(DY)-e_3\partial_{x_3}Y.
$$

The last term belongs to the old matched image. Also

$$
DY=Y_{\rm harm}+Q\,\frac{\partial_{x_3}^2Y}{2h+1}.
$$

Modulo the old image, (7) identifies $xR$ with
$Q\nabla R/(2h-1)$. Thus the complete first-order new-image class is

$$
\boxed{
\left.\frac d{dt}\right|_{t=0}
[T_t\nabla Y]
\equiv
\frac{Q}{2h-1}\nabla(\partial_{x_3}^2Y)
\pmod{\operatorname{im}p_0}.}
\tag{12}
$$

This keeps the actual coordinate change and body relation. It is not a generic perturbation of the missing columns.

The harmonic map

$$
\partial_{x_3}^2:\mathcal H_{h+1}\longrightarrow\mathcal H_{h-1}
\tag{13}
$$

is onto. To see this uniformly, use the rotation-weight lines in solid harmonics of degree $\ell=h+1$. On weight m, the leading term is
$(x_1\pm ix_2)^{|m|}x_3^{\ell-|m|}$.
Its second derivative is nonzero precisely for $|m|\le\ell-2$, and is a nonzero multiple of the corresponding degree-$\ell-2$ harmonic weight vector. The four lines $m=\pm\ell,\pm(\ell-1)$ form the kernel. This proves surjectivity and kernel dimension four without any finite parameter computation.

Equations (12)–(13) therefore fill the entire second copy (8), modulo the old image, at first order.

## The rescaled Gram minor and exact conclusion

Choose $4h$ actual columns whose values at zero form the matched image, and choose $2h-1$ gradient-relation columns whose images under (13) form a basis. Divide the latter columns by t. They are regular at zero in the body quotient, and their limiting classes span (8) modulo the old image.

The limiting Gram matrix on all $6h-1$ rescaled columns is nondegenerate by (6) and (9). Therefore the corresponding unscaled actual Gram minor has a nonzero leading coefficient at exact order

$$
\boxed{t^{\,2(2h-1)}=t^{\,4h-2}.}
\tag{14}
$$

For a nonconformal relative change, the completed relative scalar calculation gives
$\dim\ker p_g=4$, so $\dim\operatorname{im}p_g=6h-1$.
The minor above therefore proves nondegeneracy of the whole actual image for generic axial t. It also proves the same on a nonempty open in the full relative coefficient space.

Intersect this open with the common first-factor and Pfaffian-multiplication open in the frozen product note. The intersection is nonempty: those latter rank conditions hold at the matched point, and hence on a neighborhood in the same axial family. Combining (3) with the trace reconstruction from that note gives

$$
\boxed{
\tau=0,\qquad
\dim\mathcal X_{\rm can}
=q+4\,\dim\Lambda^2_0E
=q+4h(2h+3)
}
\tag{15}
$$

for generic axial and generic relative coefficients, uniformly for every $h\ge2$. Its canonical part has dimension q; its remaining part is exactly the already-established four relative harmonic modes tensored with $\Lambda^2_0E$.

At conformal coefficients, the matched image is unchanged up to its invertible symmetry and scale, so the trace likewise vanishes; the known larger scalar-syzygy multiplicity there is retained. No claim is made that every nonconformal coefficient avoids additional Gram degeneracy.

This finishes the canonical-next trace problem on the stated opens. It does not bound the product note's residual noncanonical-next Tor intersection or establish full raw-kernel or RC bounds. No finite instance, numerical rank calculation, independent review, RESULT edit, or commit was used.
