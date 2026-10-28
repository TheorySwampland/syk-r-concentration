# The intrinsic tail tensor at one excess support direction

Date: 2026-10-28. Status: the coupled tail equations, complement invariants, and nonzero trace-source condition below are proved; independent review is pending. They constrain actual excess-one pairs but neither construct one generically nor eliminate all such pairs.

The unit [entry](../ENTRY.md) was read in full. The [all-dimension minimal-support theorem](all-dimension-product-support-gap.md) is an input. No finite parameter enumeration, numerical rank calculation, abstract-module replacement, or sparse genericity claim is used.

## Actual setting

Let $q\ge5$ be odd, $p\ge q+1$, and

$$
N=2p+q+1,\qquad u=2p+2=N-q+1.
\tag{1}
$$

Let C have full generic coefficients on the actual-origin open. Consider actual cycles

$$
C\alpha=C\gamma=0,\qquad
\deg\alpha=p,\quad\deg\gamma=p+2,\quad
\eta=\alpha\gamma\ne0.
\tag{2}
$$

Suppose their joint support W has dimension $u+1$. Every u-form in that space is decomposable, so $\eta$ has an intrinsic support U of dimension u. Choose a complement vector z and write

$$
W=U\oplus\mathbb Cz,\qquad
\alpha=\alpha_0+z\alpha_1,\qquad
\gamma=\gamma_0+z\gamma_1.
$$

With $\sigma=(-1)^p$, the exact product equations are

$$
\alpha_0\gamma_0=\eta,\qquad
\alpha_1\gamma_0+\sigma\alpha_0\gamma_1=0.
\tag{3}
$$

The tail degrees are $p-1$ and $p+1$. These are actual representatives. Their product is unchanged by C-boundaries, but their supports and tails can change. The complement invariants below are not asserted to descend through arbitrary changes of cycle representatives.

## Every coefficient component is retained

Physical contraction of the two cycle equations gives

$$
(\iota_fC)\eta=0\qquad(f\in V^*).
\tag{4}
$$

Since $\eta$ is a volume on U and $\dim(V/U)=q-1$, this forces the coefficient component with one U factor and $q-1$ normal factors to vanish. Equivalently, with $T_U=U^\perp$,

$$
\iota_{\det T_U}C=0.
\tag{5}
$$

Thus the intrinsic transverse map
$\Phi:\Lambda^{q-2}T_U\to\Lambda^2U$ is defined despite the tails.

Choose $V=W\oplus R$, with $\dim R=q-2$. Expand C in normal monomials from R. Each coefficient is $D_j+zB_{j-1}$, with $D_j\in\Lambda^jU$, $B_{j-1}\in\Lambda^{j-1}U$, and $2\le j\le q$. Separately at every normal monomial, the actual equations are

$$
\boxed{
\begin{aligned}
D_j\alpha_0&=0,&
B_{j-1}\alpha_0+(-1)^jD_j\alpha_1&=0,\\
D_j\gamma_0&=0,&
B_{j-1}\gamma_0+(-1)^jD_j\gamma_1&=0.
\end{aligned}}
\tag{6}
$$

For the lowest coefficient, (5) makes $B_1=0$. Its bivector $\Omega_0=D_2$ therefore annihilates all four forms $\alpha_0,\alpha_1,\gamma_0,\gamma_1$.

Write the next coefficients as $D_i+zB_i$, with $D_i\in\Lambda^3U$ and $B_i\in\Lambda^2U$. There are $q-2$ such pairs. Their equations are

$$
\boxed{
D_i\alpha_0=D_i\gamma_0=0,\qquad
B_i\alpha_0=D_i\alpha_1,\qquad
B_i\gamma_0=D_i\gamma_1.
}
\tag{7}
$$

The full transverse family is spanned by $\Omega_0,B_1,\ldots,B_{q-2}$, where these $B_i$ now denote the cubic coefficients' bivector parts.

Projection sends the bodies to cycles for the projected coefficient. It does not make them C-cycles or simultaneous annihilator vectors for the $B_i$: the sources on the right of (7) remain. Every higher component also retains (6).

## A tensor invariant of the tails

Put

$$
P=\alpha_1\gamma_0=\iota_\lambda\eta,\qquad
\pi=\alpha_1\gamma_1\in\Lambda^{u-2}U,
\tag{8}
$$

and define, for $\xi\in U^*$,

$$
\boxed{
F_\xi=(\iota_\xi\alpha_1)\gamma_0+
\sigma(\iota_\xi\alpha_0)\gamma_1
\in\Lambda^{u-2}U.
}
\tag{9}
$$

Its exterior trace is

$$
\sum_i e_i\wedge F_{e^i}
=(p-1)P+\sigma p\alpha_0\gamma_1=-P.
\tag{10}
$$

Thus $\lambda$ retains only a contraction of F.

A nonzero common-contraction tail is impossible: if
$\alpha_1=\iota_\xi\alpha_0$ and $\gamma_1=\iota_\xi\gamma_0$, the second equation in (3) becomes $\iota_\xi\eta=0$, hence $\xi=0$. Genuine excess-one tails use a different syzygy of the complementary body pair.

Replace the complement by $z'=z+w$, with $w\in U$. The actual factors then have bodies

$$
\alpha_0'=\alpha_0-w\alpha_1,\qquad
\gamma_0'=\gamma_0-w\gamma_1,
$$

while the tails and $\pi$ are unchanged. Define the alternating map $J_\pi:U\to U^*$ by $w\pi=\iota_{J_\pi(w)}\eta$. Direct expansion gives

$$
\boxed{
\lambda'=\lambda+\sigma J_\pi(w),\qquad
F'_\xi=F_\xi-\sigma\xi(w)\pi.
}
\tag{11}
$$

For the second identity, the two contributions
$w(\iota_\xi\alpha_1)\gamma_1$ cancel. Therefore the class

$$
\boxed{
\overline F\in
\operatorname{Hom}(U^*,\Lambda^{u-2}U)/
\{\,\xi\mapsto\xi(w)\pi:w\in U\,\}
}
\tag{12}
$$

is independent of complement translation. Its vanishing is equivalent to the existence of a complement with $F'=0$.

Likewise, a complement killing $\lambda$ exists exactly when its class in $\operatorname{coker}J_\pi$ vanishes. That scalar condition does not imply (12) vanishes. Under $z'=cz$, the tails and F scale by $c^{-1}$, while $\pi$ scales by $c^{-2}$; both vanishing conditions remain intrinsic without normalizing $W/U$.

## The exact cubic source in the trace equation

Define $\mathsf T:U^*\to U^*$ by

$$
(\iota_\xi\alpha_0)\gamma_0=\iota_{\mathsf T\xi}\eta.
$$

The Euler identity gives

$$
\operatorname{tr}\mathsf T=p,\qquad
\mathsf A=\mathsf T-\tfrac12I,\qquad
\operatorname{tr}\mathsf A=-1.
\tag{13}
$$

For a cubic pair $D+zB$ in (7), define an alternating bilinear form $\mathcal E_{D,F}$ on $U^*$ by

$$
\boxed{
\mathcal E_{D,F}(\xi,\zeta)\eta
=(\iota_\xi D)F_\zeta-(\iota_\zeta D)F_\xi.
}
\tag{14}
$$

The retained equations imply

$$
\boxed{
B(\mathsf A\xi,\zeta)+B(\xi,\mathsf A\zeta)
=-\mathcal E_{D,F}(\xi,\zeta).
}
\tag{15}
$$

To verify this, apply two contractions to $B\alpha_0=D\alpha_1$ and multiply by $\gamma_0$. The terms containing B give

$$
[B(\xi,\zeta)-B(\xi,\mathsf T\zeta)
-B(\mathsf T\xi,\zeta)]\eta
+B(\iota_\zeta\iota_\xi\alpha_0)\gamma_0.
$$

Replace the last term using $B\gamma_0=D\gamma_1$, expand the right side, and use $D\alpha_0=D\gamma_0=0$ and (3). The remaining terms are
$(\iota_\xi D)F_\zeta-(\iota_\zeta D)F_\xi$, proving (15).

For $\Omega_0$, the annihilation of both bodies gives the homogeneous equation

$$
\Omega_0(\mathsf A\xi,\zeta)+
\Omega_0(\xi,\mathsf A\zeta)=0.
\tag{16}
$$

The other family members retain the cubic/tail sources (14). Dropping them would change the actual equations.

## The source has a prescribed nonzero trace value

For the actual family $\Phi$, define

$$
\rho_\Phi:\operatorname{End}(U^*)\to
\operatorname{Hom}(\Lambda^{q-2}T_U,\Lambda^2U)
$$

by

$$
\rho_\Phi(A)(\omega)(\xi,\zeta)
=\Phi(\omega)(A\xi,\zeta)+\Phi(\omega)(\xi,A\zeta).
\tag{17}
$$

The generic actual-origin theorem implies

$$
A\in\ker\rho_\Phi\quad\Longrightarrow\quad\operatorname{tr}A=0.
\tag{18}
$$

Indeed, zero common radical and the exclusion of isotropic shrunk flags give this consequence by the generalized-eigenspace argument: a common infinitesimal preserver of nonzero trace would have unequal opposite eigenspaces and produce the excluded flag. This statement concerns the actual family; it does not require the bodies to be its cycle factors.

Trace therefore descends to a well-defined intrinsic linear functional

$$
\ell_\Phi:\operatorname{im}\rho_\Phi\to\mathbb C,
\qquad
\ell_\Phi(\rho_\Phi(A))=\operatorname{tr}A.
\tag{19}
$$

No extension of this functional outside $\operatorname{im}\rho_\Phi$ is chosen.

Let $\mathcal E_z$ be zero on the $\Omega_0$ direction and have components (14) on the remaining transverse directions. Equations (15)--(16) say
$\rho_\Phi(\mathsf A)=-\mathcal E_z$. Hence

$$
\boxed{\ell_\Phi(\mathcal E_z)=1.}
\tag{20}
$$

This holds for every complement z. Under $z'=z+w$, the projected cubics become $D_i'=D_i-wB_i$ and the body endomorphism changes, while its trace remains p. Formula (20) retains all these changes. In particular, at least one cubic/tail source must remain nonzero in every complement.

The conclusion is conditional on an actual pair (2)--(3). It does not construct a generic nonzero bottom class or assert that a freely assigned source family is realizable.

## A uniform necessary support-descent obstruction

**Theorem.** An actual excess-one active product on the stated full-generic open must satisfy

$$
\boxed{\overline F\ne0.}
\tag{21}
$$

If (12) vanished, choose a complement with $F'=0$. Every source (14) would vanish, as would the distinguished source (16), contradicting (20). This proves the theorem.

Equivalently, when $\pi\ne0$, the image of F cannot lie entirely in the line $\mathbb C\pi$. When $\pi=0$, F itself cannot vanish. Thus every actual pair whose tail tensor can be removed by a product-preserving complement change is excluded.

The scalar class of $\lambda$ in (11) is not a complete substitute: it may conceivably vanish while (12) does not. No generic vanishing of that scalar class is proved here.

## Remaining mechanism

The exact excess-one obstruction is a coupled cubic/tail source with the fixed value (20) under the intrinsic trace functional. An additional actual-cycle identity forcing $\ell_\Phi(\mathcal E_z)=0$ would eliminate this case. Neither the product relation (3), the full component system (6), nor the complement changes have supplied that identity here.

The calculation keeps every actual coefficient component and does not identify the projected coefficient with C. It proves a necessary non-removable tail tensor and its nonzero trace-source condition, while leaving the general excess-one case unresolved.

The companion [all-tail trace law](product-support-excess-trace.md) retains arbitrary support excess for a decomposable active product and identifies the same normalized trace class without truncating the tails. The present note supplies its explicit first-excess cubic formula and the finer complement invariants involving F, pi, and lambda.
