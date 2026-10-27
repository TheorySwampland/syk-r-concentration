# Commuting kernel transport for the full coefficient pair

Date: 2026-10-27. Author: Lacia research team.

Status: a faithful commuting family of symplectically self-adjoint transport operators at a generic full coefficient pair, with an exact factorization and rank bound for the actual exterior multiplication commutators. These identities do not determine the generic corank.

The [unit entry](../ENTRY.md) was reread in full. The relevant [full even-coefficient Cartan level statement](20261027-symplectic-quotient-cartan-level.md#full-even-coefficient-promotion) was read; it is not needed for the result below. No finite exterior instance, enumeration, or numerical rank computation is used.

## Full coefficient setting

Let

$$
q=2s+3\ge5,\qquad N=3q-3,\qquad E=\Lambda W,
\qquad X=E^{q-3},\qquad B=E^q,
\qquad \mathcal H=X\oplus B.
$$

Fix a top exterior volume. Allow the even coefficient $D\in X$ to vary freely on its central-isomorphism open, and set

$$
M=(D:B\xrightarrow{\sim}E^{2q-3})^{-1},
\qquad A(D,\beta)=\beta M\beta,
\qquad \beta\in B.
\tag{1}
$$

Choose a generic full pair $(D,\beta)$, imposing both the maximal-rank condition below and the established [lower gap](20261027-constant-secondary-kernel-schur-reduction.md#constant-kernel), namely injection of $\beta:X\to E^{2q-3}$. All these conditions meet on a nonempty open of the irreducible full coefficient space.

Write

$$
\widetilde K=\ker[A(D,\beta):X\to E^{2q}],
\qquad K=\widetilde K/\mathbb CD,
\qquad \kappa=\dim K.
$$

Here $\kappa$ is the generic corank for the full even-and-odd pair. It need not equal the corank obtained by first restricting $D$ to symplectic powers; that restricted generic corank can be larger.

## Fixed alternating three-form

There is a fixed alternating three-form on $\mathcal H$:

$$
\Theta\bigl((D,\beta),(a,z),(b,w)\bigr)
=\int_W\bigl(Dzw-a\beta w+b\beta z\bigr).
\tag{2}
$$

All entries from $X$ have even exterior degree and all entries from $B$ have odd exterior degree, so (2) is alternating in its three arguments. Put $x=(D,\beta)$ and $\Omega_x=\iota_x\Theta$. Its kernel is

$$
\boxed{
\widehat K_x
=\{(a,z):Dz=\beta a,\ \beta z=0\}
=\{(a,Ra):a\in\widetilde K\},
\qquad R(a)=M(\beta a).
}
\tag{3}
$$

Thus $\dim\widehat K_x=\kappa+1$ and $x\in\widehat K_x$. The family $x\mapsto\Omega_x$ is linear, including variation of $D$. The maximal-rank open for this alternating pencil meets the central-isomorphism and lower-gap opens. In the rest of the note, $x$ lies in that intersection.

Constant-rank stationarity gives

$$
\boxed{\Theta(\widehat K_x,\widehat K_x,\mathcal H)=0.}
\tag{4}
$$

Indeed, the derivative in direction $h$ is $\iota_h\Theta$, and its compression to the kernel is zero on the maximal-rank locus. Testing (4) separately against the even and odd components of $\mathcal H$ gives the actual exterior identities

$$
zw=0,\qquad aw=bz
\qquad\bigl((a,z),(b,w)\in\widehat K_x\bigr).
\tag{5}
$$

These retain both the mirror equation in (3) and source commutativity. The [coupled linear family](20261027-mirror-cycle-zero-product-family.md#coupled-linear-family) is the resulting linear kernel leaf.

## Tangent equation and commuting transport

For a coefficient direction $h=(\Delta,\eta)$, extend $(a,z)$ locally as a section of the kernel bundle, and denote its derivative by $(a_h,z_h)$. Differentiating (3) gives the exact tangent equations

$$
\boxed{
Dz_h-\beta a_h=\eta a-\Delta z,
\qquad \beta z_h=-\eta z.
}
\tag{6}
$$

For a second kernel section $(b,w)$, differentiation of (5) also gives

$$
a_hw+aw_h=b_hz+bz_h,
\qquad z_hw+zw_h=0.
\tag{7}
$$

Let $Q=\mathcal H/\widehat K_x$, with its induced nondegenerate alternating form $\Omega$. For $k\in\widehat K_x$, define $T_k\in\operatorname{End}(Q)$ by

$$
\boxed{\Omega(T_k y,z)=\Theta(k,y,z).}
\tag{8}
$$

Equation (4) makes this independent of representatives. Each $T_k$ is $\Omega$-self-adjoint, meaning $\Omega(T_k y,z)=\Omega(y,T_k z)$, and $T_x=I$.

If $k'$ is the derivative of a kernel section in coefficient direction $y$, differentiation of $\Theta(x,k,z)=0$ gives

$$
\Omega(k',z)=-\Theta(y,k,z)=\Theta(k,y,z),
\qquad [k']=T_k[y].
\tag{9}
$$

Now differentiate $\Theta(k,l,z)=0$, where $k,l$ are kernel sections and $z$ is constant. Using (9) at the base point gives

$$
0=-\Omega(T_lT_k y,z)+\Omega(T_kT_l y,z).
$$

Since $\Omega$ is nondegenerate,

$$
\boxed{[T_k,T_l]=0\qquad(k,l\in\widehat K_x).}
\tag{10}
$$

The linear map $k\mapsto T_k$ is faithful. If $T_k=0$, equation (4) implies $\Theta(k,\mathcal H,\mathcal H)=0$. Write $k=(a,z)$. Testing against two odd arguments gives $\int_W a u v=0$ for all $u,v\in E^q$. Such products span $E^{2q}$, so perfect exterior duality gives $a=0$. Testing next against one even and one odd argument gives $bz=0$ for every $b\in E^{q-3}$. A nonzero $z$ has a nonzero exterior product in that degree, since $q+(q-3)<N$, so $z=0$.

Thus $\widehat K_x$ embeds as a linear space of pairwise commuting symplectically self-adjoint operators containing the identity. Closure under operator multiplication is not asserted.

## Actual multiplication commutator

On $B$, define

$$
\Omega_D(y,z)=\int_W Dyz,
\qquad C_a=M(a\mathbin{\cdot}):B\to B
\qquad(a\in X).
$$

The form $\Omega_D$ is nondegenerate, each $C_a$ is self-adjoint for it, $C_D=I$, and $R(a)=C_a\beta$. Let

$$
\omega(a,b)=\Omega_D(Ra,Rb).
$$

Its radical is $\widetilde K$. Thus $\overline X=X/\widetilde K$ carries a nondegenerate alternating form $\overline\omega$. There is a canonical decomposition

$$
\boxed{
Q\xrightarrow{\sim}\overline X\oplus B,
\qquad [(a,z)]\longmapsto([a],z-Ra),
\qquad \Omega=-\overline\omega\oplus\Omega_D.
}
\tag{11}
$$

The inverse sends $([a],y)$ to $[(a,Ra+y)]$; changing the representative $a$ changes this by an element of (3).

For $a\in\widetilde K$, source commutativity makes the following map well defined:

$$
\boxed{
F_a:\overline X\to B,
\qquad
F_a([c])=M(aRc-cRa)=[C_a,C_c]\beta.
}
\tag{12}
$$

Define its adjoint $F_a^*:B\to\overline X$ by

$$
\overline\omega([c],F_a^*y)=\Omega_D(F_a[c],y).
$$

In the canonical decomposition (11), direct evaluation of (8) gives the block form

$$
T_{(a,Ra)}=
\begin{pmatrix}
E_a&-F_a^*\\
F_a&C_a
\end{pmatrix}.
\tag{13}
$$

Only the displayed three blocks are needed. The lower-right block follows from $\Theta((a,Ra),(0,y),(0,z))=\int_W ayz$. The lower-left block is (12). The minus sign in the upper-right block follows from the form $-\overline\omega$ on the first summand of (11).

Taking the lower-right block of (10) now proves the exterior-specific factorization

$$
\boxed{
[C_a,C_b]=F_aF_b^*-F_bF_a^*
\qquad(a,b\in\widetilde K).
}
\tag{14}
$$

Writing $m=\dim\overline X=\operatorname{rank}A(D,\beta)$, it follows that

$$
\boxed{\begin{aligned}
\operatorname{im}[C_a,C_b]&\subseteq\operatorname{im}F_a+\operatorname{im}F_b,\\
\ker F_a^*\cap\ker F_b^*&\subseteq\ker[C_a,C_b],\\
\operatorname{rank}[C_a,C_b]&\le2m
=2\left(\binom N{q-3}-\kappa-1\right).
\end{aligned}}
\tag{15}
$$

The ambient dimensions satisfy

$$
\frac{\dim B}{\dim X}
=\frac{\binom Nq}{\binom N{q-3}}
=8+\frac{12}{q-2}>8.
$$

Thus the upper bound in (15) is strictly below one quarter of $\dim B$. It is a necessary restriction on the actual multiplication operators attached to kernel sources, rather than a bound obtained from arbitrary commuting matrices.

## Gauge and scope

For any $\theta\in E^3$, the coefficient change $\beta\mapsto\beta+D\theta$ leaves $A(D,\beta)$ unchanged and sends

$$
R(c)\longmapsto R(c)+\theta c.
$$

Consequently $\widetilde K$, $\omega$, and every $F_a$ in (12) are unchanged: the added terms in $aRc-cRa$ cancel because $a,c$ are even. The adjoints and factorization (14) are therefore invariant under the full odd coefficient gauge. Changing a kernel source by $a\mapsto a+tD$ adds $tI$ to $C_a$ and leaves $F_a$ unchanged, so (14)--(15) also respect that source ambiguity.

The commuting transport and factorization retain the actual exterior coefficient maps, the mirror equation, and source commutativity. They do not imply that the faithful commuting family consists only of scalar operators, nor that its dimension is at most two. The missing step is an exterior-specific lower bound or classification for the commutators $[C_a,C_b]$ that is incompatible with (14)--(15) when the generic full-pair corank exceeds its parity minimum. No such lower bound, minimal-corank witness, or concentration conclusion is proved here.
