# Exact binary polarization of the primitive next kernel

Date: 2026-11-01. Status: the factorization and its complete harmonic normalization below have uniform symbolic derivations; independent review is pending. They make the identification with the alternating auxiliary square explicit. They do not evaluate the crossed radical or the actual antisymmetric first-factor lift.

The [entry](../ENTRY.md) was reread in full. The accepted [primitive embedding](primitive-next-embedding.md) supplies the complete next kernel and its actual body inverse. This note distinguishes its Fischer-dual binary polarization from literal Hermite pullback; their relative weights are essential in any exchange calculation. No physical-parameter instance or numerical rank is used.

## Normalization

Let $H=\mathbb C^2$, write $[a,b]=a_0b_1-a_1b_0$, and realize its spin-one space as $V=\operatorname{Sym}^2H$ with coordinates $(x_0,x_1,x_2)$. Use

$$
X\cdot Y=X_0Y_2+X_2Y_0-2X_1Y_1,
\qquad Q(X)=X\cdot X,
\qquad
\Delta=2\partial_0\partial_2-\tfrac12\partial_1^2.
\tag{1}
$$

For spinors $a,b,w$, put

$$
A=v(a)=(a_0^2,a_0a_1,a_1^2),\qquad B=v(b),\qquad W=v(w),
$$

$$
C=v(a,b)=\left(a_0b_0,\tfrac12(a_0b_1+a_1b_0),a_1b_1\right),
\qquad \ell_X(x)=X\cdot x.
\tag{2}
$$

Then

$$
Q(A)=Q(B)=0,\quad A\cdot B=[a,b]^2,\quad
A\cdot C=B\cdot C=0,\quad Q(C)=-\tfrac12[a,b]^2.
\tag{3}
$$

The Fischer pairing uses this same bilinear form: $\ell_X(\partial)$ means the directional derivative $D_X$. In particular multiplication by $Q$ is adjoint to $\Delta$, and $Q\nabla$ is adjoint componentwise to $x\Delta$. All formulas are complex bilinear.

Fix $h\ge2$ and write $U=\operatorname{Sym}^{2h}H$. In the accepted embedding a scalar $R\in S_{2h-1}(V)$ gives

$$
F_R=Q\nabla R-2h\,xR,
\qquad G_R=P(\partial)F_R,
\qquad Y_R=\Phi_B^{-1}G_R\in K_+.
\tag{4}
$$

The coherent auxiliary harmonic is normalized as $P_a(x)=\ell_A(x)^h$.

## The exact polarized factorization

Define the binary polynomial, including its normalization, by

$$
\boxed{
M_R(a,b;w)=
\left\langle\ell_A^h\ell_B^h,W\cdot F_R\right\rangle_{\rm F}.}
\tag{5}
$$

It is symmetric in $a,b$ and has separate degrees $(2h,2h,2)$. Equivalently, it is $h!$ times the coherent evaluation $W\cdot G_R(a;B)$; this factorial must be retained if the latter convention is used.

Set

$$
\boxed{
\mathcal B_hR(a,b)=
\left\langle R,\ell_A^{h-1}\ell_B^{h-1}\ell_C\right\rangle_{\rm F}.}
\tag{6}
$$

This is symmetric of bidegree $(2h-1,2h-1)$. Then

$$
\boxed{
M_R(a,b;w)=-4h^2[a,w][b,w]\,\mathcal B_hR(a,b).}
\tag{7}
$$

To prove (7), transpose both terms of $W\cdot F_R$ in (5). Since $A,B$ are null,

$$
\Delta(\ell_A^h\ell_B^h)
=2h^2(A\cdot B)\ell_A^{h-1}\ell_B^{h-1},
$$

$$
D_W(\ell_A^h\ell_B^h)
=h\ell_A^{h-1}\ell_B^{h-1}
\bigl((W\cdot A)\ell_B+(W\cdot B)\ell_A\bigr).
$$

Consequently the polynomial paired against $R$ is

$$
2h^2\ell_A^{h-1}\ell_B^{h-1}
\left((A\cdot B)\ell_W-(W\cdot A)\ell_B-(W\cdot B)\ell_A\right).
$$

The two-spinor identity

$$
(A\cdot B)W-(W\cdot A)B-(W\cdot B)A
=-2[a,w][b,w]C
\tag{8}
$$

gives (7). Identity (8) follows by expanding the three coordinates in (2), so it includes its exact sign and factor.

The bracket factors have a direct body meaning. The top Cartan projection of the body harmonic component is evaluation at $w=b$. Its vanishing is $M_R(a,b;b)=0$. Symmetry in $a,b$ gives vanishing also at $w=a$. Conversely, a polynomial of degree two in $w$ with these two vanishing conditions is divisible by $[a,w][b,w]$, and its quotient has exactly the bidegree in (6). Thus the factorization retains the complete top Cartan constraint, with no choice of an abstract representation copy.

## The harmonic weight of the scalar parameter

Write a summand of the Fischer decomposition of $R$ as

$$
R=Q^kH_J,\qquad \Delta H_J=0,\qquad
J=2h-1-2k,\qquad 0\le k\le h-1.
$$

Its image under (6) is

$$
\boxed{
\mathcal B_h(Q^kH_J)(a,b)
=b_{h,k}\,(Q^kH_J)(C),
\qquad
b_{h,k}=(-4)^k
\left(\frac{(h-1)!}{(h-1-k)!}\right)^2J!.}
\tag{9}
$$

All these scalars are nonzero. In particular, $\mathcal B_h$ is an isomorphism onto the symmetric binary polynomials of bidegree $(2h-1,2h-1)$.

For the derivation let $p=h-1$. The orthogonality identities in (3) show that the Laplacian can contract only an $A$ factor against a $B$ factor:

$$
\Delta^k(\ell_A^p\ell_B^p\ell_C)
=2^k\left(\frac{p!}{(p-k)!}\right)^2
[a,b]^{2k}\ell_A^{p-k}\ell_B^{p-k}\ell_C.
\tag{10}
$$

If $m=p-k$, then $J=2m+1$. Harmonic polarization gives

$$
\left\langle H_J,\ell_A^m\ell_B^m\ell_C\right\rangle_{\rm F}
=J!H_J(C).
\tag{11}
$$

Here is a symbolic highest-weight verification of its scalar. Take a null vector $V=v(v)$ and $H_J=\ell_V^J$. Direct differentiation gives the left side of (11) as

$$
J!(V\cdot A)^m(V\cdot B)^m(V\cdot C).
$$

The binary identities $V\cdot A=[v,a]^2$, $V\cdot B=[v,b]^2$, and $V\cdot C=[v,a][v,b]$ reduce this expression to $J!(V\cdot C)^J$. The coherent powers $\ell_V^J$ span the irreducible harmonic space, proving (11) for every $H_J$ and every symbolic $J$. This is an identity of highest-weight families, rather than a check at finitely many physical parameters.

Transpose $Q^k$ to $\Delta^k$, apply (10) and (11), and use $[a,b]^{2k}=(-2)^kQ(C)^k$. This gives (9). The literal Hermite pullback is $R\mapsto R(C)$; hence (9) specifies exactly the spin-dependent difference between that pullback and the Fischer-dual polarization used here.

## The alternating auxiliary parameter

Multiplication by $[a,b]$ gives the explicit Bezout isomorphism from symmetric bidegree $(2h-1,2h-1)$ polynomials to antisymmetric bidegree $(2h,2h)$ polynomials. Therefore

$$
\boxed{
\mathcal E_h:R\longmapsto[a,b]\,\mathcal B_hR(a,b)
\quad\text{identifies }S_{2h-1}(V)\text{ with }\Lambda^2U.}
\tag{12}
$$

Together with (4), (12) specifies the actual isomorphism between the complete next kernel and $\Lambda^2U$, including every odd-spin coefficient. There is no unspecified rescaling of the summands of spin $1,3,\ldots,2h-1$.

For example the entire canonical spin-one family has $R=Q^{h-1}\ell_V$, and (9) gives

$$
\mathcal E_h(R)
=2^{h-1}((h-1)!)^2[a,b]^{2h-1}\ell_V(C).
\tag{13}
$$

Its actual body vector remains $Y_R=-P\otimes V$ in the normalization of the accepted primitive embedding. Formula (13) fixes its relative position in (12).

For an external auxiliary spinor $c$, the full crossed problem is now a tensor with separate degrees $(2h-1,2h-1,2h)$, symmetric in $a,b$. This supplies a concrete starting point for three-spinor exchange calculations. The complete Frobenius inverse in (4), including its lower harmonic contributions, still enters the crossed form. The nonconstant weights (9) prohibit replacing that form by an unweighted permutation without a further identity.

The companion [crossed differential and permutation obstruction](primitive-crossed-differential.md) gives the exact radical equation with no test parameter and proves that complete cancellation to compressed three-factor permutations is impossible. Its argument uses the explicit highest spin-one bivector to show that the known canonical radical meets both nonzero Schur projections in $U\otimes\Lambda^2U$. Contraction diagrams and spin-dependent Casimir or transvectant operators remain possible. Neither note determines the full mixed radical or the antisymmetry of its unique preceding first-factor lift.
