# The first primitive body Tor vanishes for a generic ternary net

Date: 2026-10-28. Status: the generic-net first-Tor vanishing below is proved for every $h\ge3$, with the parameter opens and actual Pfaffian realization retained. Independent review pending. No higher-factor or full second-compound rank conclusion is asserted.

The unit [entry](../ENTRY.md) was reread in full. This note enlarges the scalar family beyond relative changes of the spin quadratic. It uses the fixed body resolution from [the body decomposition](spin-body-decomposition.md), the actual ternary-net framework from [the net inverse theorem](pfaffian-net-inverse-system.md), and the current [conormal comparison](relative-quadric-conormal-comparison.md). The body three-space and its quadratic are fixed throughout.

## The actual scalar condition

Put $h\ge3$, $q=2h+1$, $r=h+1$, and $S=\mathbb C[x_1,x_2,x_3]$. Let

$$
\Phi(y)\in\operatorname{Sym}^{2h-2}\mathbb C^3,\qquad
I_\Phi=\operatorname{Ann}\Phi,\qquad A_\Phi=S/I_\Phi.
$$

Initially allow arbitrary $\Phi$. The compressed pure-Pfaffian parameter open is specified below.

Let $Q_B$ be the fixed body quadratic and let
$\mathcal H_d(Q_B)\subset S_d$ be its degree-d harmonic space. In body type $(a,b)=(0,2)$, the first actual Cartan relation is, up to its fixed nonzero normalization,

$$
\mathcal H_{h+1}(Q_B)\longrightarrow
S_h\otimes\operatorname{Sym}^2H,\qquad F\longmapsto\nabla F.
\tag{1}
$$

For a compressed $A_\Phi$ with no relation below degree h, the first scalar/body Tor in this type is therefore the kernel of the literal map

$$
\boxed{
\mathcal D_\Phi:
\mathcal H_{h+1}(Q_B)\longrightarrow
S_{h-2}^{\,*}\otimes\mathbb C^3,\qquad
F\longmapsto
\bigl((\partial_{x_a}F)(\partial_y)\Phi\bigr)_{a=1}^3.}
\tag{2}
$$

The notation $S_{h-2}^{\,*}$ records that its elements are polynomials in the dual variables y. The condition is exactly that each derivative in (1) belongs to the actual degree-h ideal $(I_\Phi)_h$. No independent choice of that ideal piece is made.

## A uniform null-conic witness

Let

$$
k=\left\lceil\frac{2h+3}{3}\right\rceil.
\tag{3}
$$

Choose k distinct points $[v_1],\ldots,[v_k]$ on the fixed dual body null conic, and put $\lambda_j(y)=v_j\cdot y$. Define

$$
\boxed{\Phi_0(y)=\sum_{j=1}^k\lambda_j(y)^{2h-2}.}
\tag{4}
$$

The two uniform inequalities needed below are

$$
3k>2h+2,\qquad k\le2h-3 \quad(h\ge3).
\tag{5}
$$

The first is immediate from (3). For the second, $(2h+3)/3\le2h-3$ is equivalent to $h\ge3$, and the right side is an integer.

Because the points lie on a nondegenerate conic, their degree-$(h-2)$ powers lie on the rational normal curve of degree $2h-4$. Any at most $2h-3$ distinct points on that curve are linearly independent. In a finite conic coordinate this is the ordinary Vandermonde determinant after the Veronese basis identification. Thus

$$
\lambda_1^{h-2},\ldots,\lambda_k^{h-2}
\quad\text{are linearly independent.}
\tag{6}
$$

Applying an order-h differential operator to (4) gives the exact formula

$$
(\partial_{x_a}F)(\partial_y)\Phi_0
=\frac{(2h-2)!}{(h-2)!}
\sum_{j=1}^k
(\partial_{x_a}F)(v_j)\lambda_j(y)^{h-2}.
\tag{7}
$$

Hence $\mathcal D_{\Phi_0}F=0$ implies $\nabla F(v_j)=0$ for every j.

The harmonic restriction map identifies $\mathcal H_{h+1}(Q_B)$ with binary forms of degree $2h+2$ on the null conic. Under this identification the gradient, followed by restriction to the conic, is a nonzero multiple of second binary polarization. This follows directly from the unique Cartan inclusion

$$
\operatorname{Sym}^{2h+2}H
\longrightarrow
\operatorname{Sym}^{2h}H\otimes\operatorname{Sym}^2H;
$$

the ordinary gradient is equivariant, nonzero, and commutes with the body Laplacian.

For a binary form f of degree $2h+2$, vanishing of all its second partial derivatives at a point is equivalent to a root of order at least three there. At $[1:0]$, those three values are nonzero multiples of its coefficients of
$u^{2h+2}$, $u^{2h+1}v$, and $u^{2h}v^2$; every other point follows by an invertible binary coordinate change. Therefore each $\nabla F(v_j)=0$ is an actual triple root of the restricted binary form.

By (5), k distinct triple roots have total multiplicity greater than $2h+2$. The restricted form is zero, and injectivity of harmonic restriction gives $F=0$. We have proved

$$
\boxed{\mathcal D_{\Phi_0}\text{ is injective for every }h\ge3.}
\tag{8}
$$

This is a symbolic family of witnesses, not an enumeration of finite physical ranks.

## The exact parameter-open intersection

The map (2) depends linearly on the coefficients of $\Phi$. Its injectivity locus
$\mathcal U_{\rm jet}$ is consequently a nonempty Zariski open in the affine space of degree-$(2h-2)$ ternary forms, by (8).

The witness (4) is not asserted to be compressed or to define the desired Pfaffian net. In fact it is body harmonic and has a low-degree annihilating quadratic. Its purpose is solely to prove that the explicit linear map (2) has a nonzero maximal minor.

Let $\mathcal U_{\rm Pf}$ consist of forms whose apolar algebra has the compressed Hilbert function and whose ideal is generated by its degree-h piece. These are open conditions. The Hilbert condition is a finite collection of catalecticant maximal-rank conditions. On that locus the degree-h ideal spaces form a vector bundle, and generation is tested by the actual multiplication maps into the subsequent ideal pieces, up to the finite socle bound. Surjectivity of these maps is open.

This open is nonempty: the accepted scalar spin witness $\Phi=Q^{h-1}$ has the pure linear Pfaffian resolution. For every form in $\mathcal U_{\rm Pf}$, its apolar algebra is Artinian Gorenstein with socle degree $2h-2$. The codimension-three Pfaffian structure theorem gives its actual minimal resolution

$$
0\longrightarrow S(-2h-1)
\longrightarrow S(-h-1)^{2h+1}
\xrightarrow{\Omega_\Phi}
S(-h)^{2h+1}
\longrightarrow S
\longrightarrow A_\Phi\longrightarrow0.
\tag{9}
$$

Here $\Omega_\Phi$ is a ternary linear alternating matrix and its actual submaximal Pfaffians generate $I_\Phi$. The shifts in (9) follow from the degree-h generators and Gorenstein duality. Thus this is an actual height-three Pfaffian net, not a separately chosen matrix presentation.

The affine space of $\Phi$ is irreducible. Therefore

$$
\boxed{\mathcal U_{\rm jet}\cap\mathcal U_{\rm Pf}\ne\varnothing.}
\tag{10}
$$

This establishes a genuine common open of actual nets on which (2) is injective. Conversely every form in $\mathcal U_{\rm Pf}$ has a presentation (9), so the net parameter space maps dominantly to this form space. The vanishing is consequently also a nonempty open condition in the actual ternary-net coefficients.

Other previously established nonempty rank opens in that irreducible net space may be intersected with it. Such an intersection is not obtained by keeping the relative-spin coefficients fixed: the scalar family has been enlarged. Every chosen net must still use its own same $\Omega_\Phi,P_\Phi,\Phi$ in all later maps.

## Every other body type at this degree

For clarity, the absence of other critical first-Tor types uses only the initial ideal degree h and the fixed body resolution. It does not use a relative-quadric decomposition.

In the even body sector write $b=2j$. At total physical degree $2r=2h+2$, the first body-resolution term has scalar coefficient degree $j-1$, and its target has degree $h+1-a-j$. The first term is absent for $j=0$. For $j\ge1$, both pieces are below degree h unless $(a,j)=(0,1)$. In those below-h pieces $A_\Phi$ agrees with S, and exactness of the actual body resolution leaves no first homology; its second relation term has negative coefficient degree here. The only exceptional type is exactly (1).

For the spectator sector write $b=2j+1$ and include the exterior z shift. The corresponding coefficient degrees are $j-1$ and $h-a-j$. Whenever the first term is present, both are below h. The same exactness therefore gives no spectator first Tor at degree $2h+2$.

Combining these degree facts with (8)–(10) proves the complete statement

$$
\boxed{
\operatorname{Tor}_1^S(A_\Phi,\Lambda W)_{2r}=0
\quad\text{for a generic actual ternary Pfaffian net, for every }h\ge3.}
\tag{11}
$$

The fixed multiplicity $V_{\operatorname{Sp}(E)}(1,1)$ has been eliminated by an actual injective multiplicity map, not suppressed by a dimension estimate.

For $h=2$, the map (2) has a seven-dimensional source and a three-dimensional target, so it cannot be injective. The previously proved four-dimensional nonconformal joint-harmonic kernel is retained in that range. No extension of (11) to $h=2$ is claimed.

## Consequence and higher-factor limit

Equation (11) removes the persistent four-mode primitive two-form scalar-Tor contribution that exists for every nonconformal relative-spin quadratic. It therefore removes that particular gradient-lift submodule from the generic-net second compound. It does not prove that the entire canonical-next trace is zero for a new net, nor that the next noncanonical intersection vanishes.

The current conormal formulation still retains

$$
\theta[Y]=[\chi I_U],\qquad
[\operatorname{tr}Y+2\chi]=0,
\tag{12}
$$

with all maps formed from the same actual $\Omega_\Phi,P_\Phi$. Enlarging the inverse-form family does not transfer a relative-spin splitting to a general $\Phi$.

The null-conic argument directly controls the scalar Cartan-gradient test because (2) is linear in $\Phi$ and needs no chosen Pfaffian matrix at the degenerate witness (4). For a higher factor $M_i$, its potential is the actual
$\mathscr R_i(\Omega_\Phi(\partial))\Phi$.
The matrix $\Omega_\Phi$ and its cofactor inverse are correlated with $\Phi$. They cannot be assigned independently at (4), where the height-three pure-net condition fails. Thus the same witness does not by itself prove a higher-factor rank.

An extension to those channels must retain this correlated matrix potential and the incoming body Cartan image, as in [the complete middle pairing](spin-compound-middle-moment.md). The present result supplies the scalar first-Tor elimination and its valid open-set interface; it makes no higher-factor or full-trace promotion.

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
