# Quadratic kernel and compatibility at infinity

Date: 2026-10-25. Author: Lacia.

Status: exact quadratic-kernel description of the fixed-column linear syzygy, valid without a minimal-corank hypothesis, awaiting independent review. Two explicit Koszul conditions at the infinity hyperplane retain the cycle-lifting information. An ambient normal-form calculation shows that the degeneration of the symplectic multiplier itself has only simple elementary divisors. No vanishing of the compatible quadratic kernel is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This continues the [Pfaffian-divisor reduction](20261025-fixed-column-pfaffian-divisor.md) and the [socle-curvature sequence](20261025-fixed-column-socle-curvature.md).

## Homogeneous secondary matrix

Let

$$
q=2s+3\ge5,\qquad R=W\oplus\mathbb Cz,\qquad
\dim W=3q-3,
\qquad D=\Omega^s
$$

for a symplectic two-form $\Omega$ on $W$. Let $\gamma=\beta+z\alpha$ be balanced, with $\beta\in\Lambda^qW$ and $\alpha\in\Lambda^{q-1}W$. Write

$$
\Gamma=\gamma\wedge:\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R,
\qquad
M=(D\wedge-)^{-1}:\Lambda^{2q-3}W\xrightarrow{\sim}\Lambda^qW.
$$

The first map is the balanced inverse, and the second is ambient Hard Lefschetz. Put $H=H_\gamma$, $A=H^q$, and $S=\operatorname{Sym}(R^*)$. Use homogeneous coordinates

$$
X=v+\tau z,
\qquad v\in S_1\otimes W,
\qquad \beta_h=\tau\beta-v\alpha.
$$

The transverse chart is $\tau\ne0$, and its complement is $\mathbb P(W)$. The actual homogeneous secondary matrix is

$$
T_h=\beta_hM\beta_h:
\Lambda^{q-3}W\otimes S
\longrightarrow\Lambda^{2q}W\otimes S(2).
\tag{1}
$$

It is alternating under exterior duality and has the forced kernel vector $D$, since $M(\beta_hD)=\beta_h$ and $\beta_h^2=0$.

Define the linear-syzygy space

$$
\mathcal L_D
=\ker\left[S_1\otimes A\xrightarrow{\ DX\ }S_2\otimes H^{2q-2}\right].
\tag{2}
$$

When the actual column $D:H^{q+1}\to H^{2q-2}$ is surjective, the [generator-layer theorem](20261025-fixed-column-generator-layer.md) identifies $\mathcal L_D\cong G_D^*$.

## Two compatibility conditions

Let $\mathcal Z_2$ be the following linear subspace of $S_2\otimes\Lambda^{q-3}W$. A quadratic polynomial form $\xi(\tau,v)$ belongs to $\mathcal Z_2$ exactly when

$$
\begin{aligned}
T_h\xi&=0,\\
v\xi(0,v)&=0,\\
v h_\xi(0,v)&=0,
\qquad
h_\xi=-\frac{M(\beta_h\xi)}{\tau}.
\end{aligned}
\tag{3}
$$

The quotient defining $h_\xi$ is polynomial: the second equation gives

$$
(\beta_h\xi)|_{\tau=0}=-v\alpha\xi(0,v)=0.
$$

Thus $h_\xi\in S_2\otimes\Lambda^qW$. The last two equations in (3) are literal exterior Koszul conditions on the hyperplane at infinity. They are not generic-rank conditions on an arbitrary quadratic matrix.

**Theorem.** There is a canonical isomorphism

$$
\boxed{
\mathcal L_D\cong\mathcal Z_2/(\tau S_1D).
}
\tag{4}
$$

In particular, on the surjective-column open,

$$
\boxed{G_D=0\quad\Longleftrightarrow\quad\mathcal Z_2=\tau S_1D.}
\tag{5}
$$

No assumption about the generic corank of $T_h$ or the induced alternating bundle form is used.

## From a linear syzygy

Choose an actual linear cycle representative $a(X)\in S_1\otimes\operatorname{Ann}(\gamma)^q$ of a class in (2). There is a unique

$$
p(X)\in S_2\otimes\Lambda^{q-2}R,
\qquad DXa=\gamma p.
\tag{6}
$$

Uniqueness uses the lower injection by $\gamma$. Applying $X$ to (6) and using the injection in degree $q-1$ gives $Xp=0$. Polynomial Koszul exactness supplies

$$
p=Xu,
\qquad u\in S_1\otimes\Lambda^{q-3}R.
$$

Split the actual forms as

$$
a=a_0+za_1,\qquad u=u_0+zu_1,
$$

and set

$$
\xi=\tau u_0-vu_1,
\qquad h=\tau a_0-va_1.
\tag{7}
$$

These are the $z$-components of $p$ and $Xa$, respectively. Hence $\xi$ is independent of the Koszul lift $u$. The literal equation $Xp=0$ gives $\tau p_W=v\xi$, where $p_W$ is the pure-$W$ component of $p$. Taking the $z$-component in (6) now gives

$$
\tau Dh
=\alpha v\xi-\tau\beta\xi
=-\beta_h\xi.
\tag{8}
$$

Thus $h=h_\xi$. Since $a$ is a cycle,

$$
\beta a_0=0,
\qquad \alpha a_0=\beta a_1,
$$

and consequently $\beta_hh=0$. Equation (8) proves $T_h\xi=0$. The two remaining conditions in (3) follow immediately from (7).

Changing the actual representative by $a\mapsto a+\gamma\lambda$, with $\lambda\in S_1$, changes $p$ to $p-DX\lambda$ and therefore changes $\xi$ to $\xi-\tau D\lambda$. This proves that the construction maps (2) canonically to the quotient in (4).

## Reconstruction of a cycle

Conversely, take $\xi\in\mathcal Z_2$. Polynomial Koszul exactness on $W$ applied at $\tau=0$ gives linear families $u_0,u_1$ with

$$
\xi=\tau u_0-vu_1.
$$

Put $u=u_0+zu_1$ and $p=Xu$, so that $p_z=\xi$ and $Xp=0$. By definition,

$$
\beta_h\xi=-\tau D h_\xi.
$$

Since $T_h\xi=0$, one has $\beta_hh_\xi=0$. The last condition in (3), again by polynomial Koszul exactness, allows a linear family $a=a_0+za_1$ such that

$$
h_\xi=\tau a_0-va_1.
\tag{9}
$$

At this point $a$ need not be a cycle. Expanding $\beta_hh_\xi=0$ and cancelling $\tau$ gives

$$
\tau\beta a_0+v(\beta a_1-\alpha a_0)=0.
$$

This identity implies $X\gamma a=0$: its $z$-component is the displayed equality, and multiplication of that equality by $v$ eliminates the pure-$W$ component. Polynomial Koszul exactness therefore gives a constant form $r\in\Lambda^{2q-1}R$ with

$$
\gamma a=Xr.
$$

Choose $c=\Gamma^{-1}r$ and replace $a$ by $a+Xc$. The new $a$ is a literal $\gamma$-cycle, while $Xa$ and (9) are unchanged.

The $z$-components of $DXa$ and $\gamma p$ agree: multiplying their difference by $\tau$ gives $\tau Dh_\xi+\beta_h\xi=0$. Their full difference is consequently a pure-$W$ polynomial form. It is killed by $X$, because $X^2a=Xp=0$. Its $z$-component after multiplication by $X$ is $\tau$ times that pure-$W$ form, so the difference itself vanishes. Thus $DXa=\gamma p$, and the corrected family defines a class in (2).

If $\xi=0$, equation (8) gives $h=0$. Then $Xa$ is pure $W$ and is killed by $X$, which forces $Xa=0$. Koszul exactness writes $a=Xc$ for a constant form $c\in\Lambda^{q-1}R$. The cycle condition gives $X\gamma c=0$, hence $\gamma c=0$ and $c=0$ by balancedness. Thus the construction is injective before passing from actual cycles to cohomology.

Finally, $\xi=\tau D\lambda$ is obtained from the boundary representative $a=-\gamma\lambda$. This proves that the full kernel after taking cohomology is exactly $\tau S_1D$, completing (4).

## Ambient degeneration at infinity

The multiplier itself has an exact first-order normal form. Choose a symplectic pair $e,f\in W$ and write

$$
W=W_0\oplus\langle e,f\rangle,
\qquad \Omega=\Omega_0+ef,
\qquad \dim W_0=3q-5.
$$

Approach the infinity point $[e]$ along $X=e+\varepsilon z$. In the quotient $R/\mathbb CX$, replace $e$ by $-\varepsilon z$. The multiplier becomes

$$
D_\varepsilon
=\Omega_0^s-s\varepsilon zf\Omega_0^{s-1}
\quad\text{on }V=W_0\oplus\langle z,f\rangle.
\tag{10}
$$

Consider its ambient middle map $\Lambda^qV\to\Lambda^{2q-3}V$. At $\varepsilon=0$, the components with one of $z,f$ are isomorphisms. The pure-$W_0$ component is surjective with kernel $P_{W_0}^q$, while the $zf$ component is injective with cokernel $zf\Omega_0^{s-1}P_{W_0}^q$. The first derivative in (10) induces the isomorphism

$$
P_{W_0}^q\xrightarrow{\ -s\,zf\Omega_0^{s-1}\ }
zf\Omega_0^{s-1}P_{W_0}^q.
$$

Consequently the elementary divisors over the normal discrete valuation ring are units together with exactly $d_\infty$ copies of $\varepsilon$, where

$$
\boxed{
d_\infty=\dim P_{W_0}^q
=\binom{3q-5}{q}-\binom{3q-5}{q-2}.
}
\tag{11}
$$

The ambient inverse has poles of order at most one, and the ambient determinant vanishes to order $d_\infty$. This does not assign that order to the induced form on principal cohomology: the actual coefficient, cycle subspace, and boundary line also vary. Their effect is retained by the two compatibility conditions in (3) and by the intrinsic radical-line comparison.

## Remaining target

The original linear-syzygy problem is now exactly a degree-two problem for the actual homogeneous secondary matrix, with two specified conditions at infinity. This avoids assuming minimal generic corank and does not discard higher-corank components. A continuation must prove that every compatible quadratic kernel in (3) is the forced element $\tau D\lambda$, or control the dimension of the quotient in (4). A degree bound on affine Pfaffians alone does not establish that assertion.

The companion [corank-two alignment theorem](20261025-corank-two-primitive-alignment.md) determines the actual generic radical on the infinity hyperplane. The [intrinsic divisor comparison](20261025-pfaffian-infinity-comparison.md) computes the large forced hyperplane contribution and, conditional on generic corank one, reduces $G_D$ exactly to secondary-kernel degrees at most two. The [mixed-curvature theorem](20261025-generic-fixed-column-mixed-curvature.md) separately restricts the generic-coefficient conormal problem. None of these statements supplies the remaining compatible quadratic-kernel vanishing or the $9\rho$ product bound.
