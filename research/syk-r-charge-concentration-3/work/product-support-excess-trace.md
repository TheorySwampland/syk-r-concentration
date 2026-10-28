# The trace carried by actual support tails

Date: 2026-10-28. Status: the uniform tail formula and nonzero trace-class theorem below are proved; independent review is pending. They retain all transverse coefficient corrections for decomposable active products. They do not eliminate every nonzero trace source or decide RC.

The unit [entry](../ENTRY.md) was read in full. The [actual-origin support gap](all-dimension-product-support-gap.md) is an input, not re-reviewed. This continuation addresses excess support without projecting the factors to false cycles. No finite parameter enumeration or numerical rank computation is used.

## Scope

Let $q\ge5$ be odd and let

$$
N=2p+q+1,\qquad p\ge q+1,\qquad u=N-q+1=2p+2.
$$

Choose full generic $C\in\Lambda^qV$ on the open supplied by the actual-origin theorem. Suppose actual cycles have a nonzero decomposable active product

$$
C\alpha=C\gamma=0,\qquad
\deg\alpha=p,\quad\deg\gamma=p+2,\qquad
\eta=\alpha\gamma\ne0,
\tag{1}
$$

and let $U=\operatorname{supp}\eta$, so $\dim U=u$. The factors may have arbitrary tails outside U. In particular their joint support need not have dimension u.

This covers the first support-excess case automatically: a u-form supported on a $(u+1)$-dimensional space is decomposable. For larger joint supports it covers decomposable products only; no decomposability of every active product is asserted.

Fix any complement $V=U\oplus T$, with $\dim T=q-1$, and let $\pi_U:\Lambda V\to\Lambda U$ be the projection. Write

$$
\alpha=\alpha_0+\alpha_+,\qquad
\gamma=\gamma_0+\gamma_+,
\qquad
\alpha_0=\pi_U\alpha,\quad\gamma_0=\pi_U\gamma.
$$

The product condition gives $\alpha_0\gamma_0=\eta$. It does not make either body factor a C-cycle.

## Intrinsic transverse family

Physical contraction of (1) gives

$$
(\iota_\xi C)\eta=0\qquad(\xi\in V^*).
\tag{2}
$$

Because $\eta$ is a volume on U, equation (2) forces the coefficient component with one U factor and q−1 T factors to vanish. Thus $C_1=0$ relative to U, independently of the tails.

For $\lambda\in\Lambda^{q-2}(V/U)^*$ define

$$
\Omega_\lambda=\iota_\lambda C\in\Lambda^2U,
\qquad \Phi(\lambda)=\Omega_\lambda.
\tag{3}
$$

Normal covectors are interpreted as covectors annihilating U. The vanishing of $C_1$ makes (3) intrinsic, independent of the chosen complement.

The actual-origin theorem proves two properties of this family uniformly for all such U: its common radical is zero, and it has no isotropic shrunk flag. The proof of its trace argument consequently gives the following form that will be used here:

$$
\boxed{
\Omega(A\xi,\zeta)+\Omega(\xi,A\zeta)=0
\text{ for every }\Omega\in\operatorname{im}\Phi
\quad\Longrightarrow\quad\operatorname{tr}A=0.
}
\tag{4}
$$

Indeed, a nonzero trace would give unequal opposite generalized-eigenspace dimensions. The zero common radical removes a missing opposite eigenspace, and the unequal pair gives the forbidden flag. This statement concerns the actual full-generic contraction family.

Define

$$
\rho_\Phi(A)(\lambda)(\xi,\zeta)
=\Omega_\lambda(A\xi,\zeta)+\Omega_\lambda(\xi,A\zeta).
$$

By (4), trace descends to a well-defined linear functional

$$
\boxed{
\ell_\Phi:\operatorname{im}\rho_\Phi\longrightarrow\mathbb C,
\qquad \ell_\Phi(\rho_\Phi(A))=\operatorname{tr}A.
}
\tag{5}
$$

It is surjective: $\rho_\Phi(I)=2\Phi$ and $\ell_\Phi(2\Phi)=u$. It is not defined on an arbitrary independently chosen source family outside $\operatorname{im}\rho_\Phi$.

## Every tail order is retained

The exact failures of the body factors to be transverse cycles are

$$
\begin{aligned}
R^\alpha_\lambda
&=-\pi_U\iota_\lambda(C\alpha_+)
=\Omega_\lambda\alpha_0,\\
R^\gamma_\lambda
&=-\pi_U\iota_\lambda(C\gamma_+)
=\Omega_\lambda\gamma_0.
\end{aligned}
\tag{6}
$$

These equalities are obtained by contracting the two full cycle equations and then projecting. They do not discard the projected error.

For clarity, if $\alpha_j$ denotes its component of T degree j, the contribution to (6) pairs $\alpha_j$ with $C_{j+2}$, the coefficient component of U degree j+2. The same holds for $\gamma_j$. All signs and contractions are retained by the displayed formula. Only orders $1\le j\le q-2$ can enter this transverse projection; the top T-degree tail alone cannot supply it.

The source in (6) therefore includes every potentially contributing support-tail order. Setting it to zero would be an additional assertion, not a consequence of quotient projection.

## Corrected trace identity

Use the body product to define $P_T:U^*\to U^*$ by

$$
(\iota_\xi\alpha_0)\gamma_0=\iota_{P_T\xi}\eta.
\tag{7}
$$

The exterior Euler identity gives $\operatorname{tr}P_T=p$. For every $\lambda,\xi,\zeta$, define a scalar $\mathcal E_T(\lambda)(\xi,\zeta)$ by

$$
\boxed{
\mathcal E_T(\lambda)(\xi,\zeta)\,\eta
=(\iota_\zeta\iota_\xi R^\alpha_\lambda)\gamma_0
-(\iota_\zeta\iota_\xi\alpha_0)R^\gamma_\lambda.
}
\tag{8}
$$

Both terms have degree u. This is an alternating bilinear form in $\xi,\zeta$, so $\mathcal E_T$ is a family of bivectors indexed by the same intrinsic transverse domain.

Double contraction of $\Omega_\lambda\alpha_0=R^\alpha_\lambda$, followed by multiplication by $\gamma_0$, gives

$$
\begin{aligned}
&\bigl[\Omega_\lambda(\xi,\zeta)
-\Omega_\lambda(\xi,P_T\zeta)
-\Omega_\lambda(P_T\xi,\zeta)\bigr]\eta\\
&\hspace{25mm}=
(\iota_\zeta\iota_\xi R^\alpha_\lambda)\gamma_0
-(\iota_\zeta\iota_\xi\alpha_0)R^\gamma_\lambda.
\end{aligned}
\tag{9}
$$

The final term on the right is essential: it comes from moving the even multiplier $\Omega_\lambda$ to $\gamma_0$, whose actual image is $R^\gamma_\lambda$, not zero. Equation (9) is the corrected form of the homogeneous trace identity.

Set $A_T=P_T-\tfrac12I$. Then

$$
\boxed{
\rho_\Phi(A_T)=-\mathcal E_T,
\qquad\operatorname{tr}A_T=p-u/2=-1.
}
\tag{10}
$$

In particular the combined source family belongs to $\operatorname{im}\rho_\Phi$. Applying (5) proves the uniform trace law

$$
\boxed{\ell_\Phi(\mathcal E_T)=1.}
\tag{11}
$$

More generally, complementary body factors of degrees a and u−a give the right side $u/2-a$ in (11).

## The complement-independent obstruction

The body factors and the displayed family $\mathcal E_T$ can change with the complement. Their trace class cannot. If $T'$ is another complement, equations (10) give

$$
\mathcal E_{T'}-\mathcal E_T
=-\rho_\Phi(P_{T'}-P_T),
\qquad\operatorname{tr}(P_{T'}-P_T)=0.
$$

Hence every complement gives the same nonzero class in

$$
\boxed{
\operatorname{im}\rho_\Phi/
\rho_\Phi(\mathfrak{sl}(U^*)),
}
\tag{12}
$$

identified with the scalar 1 by $\ell_\Phi$. This is an affine constraint on the actual coefficient-tail source, stronger than merely saying that some correction is nonzero.

Consequently no complement can make all the transverse source terms vanish, and no actual tail source lying in the traceless image can occur for an active pair. In particular, tails that have no contributing intermediate order in (6) cannot realize a decomposable active product. These statements follow from the full equations and do not treat source corrections as free variables.

The [excess-one note](product-support-excess-one.md) makes the first case explicit: the contributing source is cubic coefficient times the first tails, and a separate tensor class records when a complement change can remove its pointwise expression. Equation (11) supplies the uniform trace obstruction behind that case and remains valid when several tail orders interact.

## Remaining issue

The actual equations already guarantee (11); it is not a contradiction. A further mechanism would have to force the source in (8) into the traceless image, or otherwise prove that no actual tails can realize its fixed nonzero class. No such mechanism is established here.

For joint support exceeding u+1, the product itself may also cease to be decomposable. Such products have no u-dimensional volume support to which (7) applies and remain outside this note. Thus neither every larger-support active product nor the full late-head alternative has been eliminated.
