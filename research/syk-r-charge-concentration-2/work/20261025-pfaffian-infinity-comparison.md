# Pfaffian divisor at infinity

Date: 2026-10-25. Author: Lacia research team.

Status: exact divisor and radical-line comparison, conditional on generic corank one, awaiting independent review. The correction at the support hyperplane is an explicit universal integer plus a normal order in $\{0,1,2\}$. The fixed-column generator layer is then determined by a degree-zero, degree-one, or degree-two kernel question for the actual homogeneous secondary matrix. Generic corank one and the required low-degree kernel vanishing remain unproved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or coefficient-wise rank certificate is used.

## Setup

Retain odd $q=2s+3\ge5$, $R=W\oplus\mathbb Cz$, $n=3q-2$, and $w=\dim W=3q-3$. Fix a symplectic form $\Omega$ on $W$ and put $D=\Omega^s$. Assume that $\gamma=\beta+z\alpha$ is balanced and that its actual column $D:B\to A^*$ is surjective, with $A=H_\gamma^q$ and $B=H_\gamma^{q+1}$.

On $\mathbb P(R)$ use the [root kernel bundle](20261025-fixed-column-pfaffian-divisor.md#actual-quotient-bundle)

$$
\mathcal K=\ker(A\mathcal O\xrightarrow{x}B\mathcal O(1)),
\qquad
\mathcal E=A\mathcal O/\mathcal K,
\qquad
\omega_D:\mathcal E\longrightarrow\mathcal E^*(1).
$$

Write

$$
\begin{aligned}
k&=\operatorname{rank}\mathcal K
=\binom w{q-1}-\binom w{q-2},\\
e&=\operatorname{rank}\mathcal E
=\binom wq-\binom w{q-3}-1,\\
h&=\binom w{q-3}.
\end{aligned}
$$

Thus $\det\mathcal E=\mathcal O(k)$. The support hyperplane is $H_\infty=\mathbb P(W)$, defined by $t=0$ for $x=v+tz$.

Let $M=(D:\Lambda^qW\to\Lambda^{2q-3}W)^{-1}$ and set

$$
B_x=t\beta-v\alpha,
\qquad
T_x=B_x M B_x.
\tag{1}
$$

The alternating quadratic matrix $T_x$ kills $D$ identically. It therefore defines an $\mathcal O(2)$-valued alternating form on the trivial space

$$
\overline U=\Lambda^{q-3}W/\mathbb CD,
\qquad \dim\overline U=h-1.
$$

Throughout the remainder of this note, assume explicitly that $\omega_D$ has generic corank one. Its radical is a line bundle $\mathcal J_\omega=\mathcal O(\ell)$. The actual symplectic fiber identification gives generic corank one for $T_x$ on $\overline U$ as well. Its saturated kernel is a line bundle

$$
\mathcal J_T=\mathcal O(-d),\qquad d\ge0.
\tag{2}
$$

Here $d$ is the degree of a primitive homogeneous polynomial generator of the kernel of the actual matrix (1). No entries of that matrix are replaced by independent parameters.

## Canonical comparison

Balancedness gives the fixed isomorphism

$$
\Gamma=\gamma\wedge:\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R.
$$

For a local section $u$ of $\ker T_x$, put

$$
h_u=M(B_xu),
\qquad
a_u=t h_u+x\Gamma^{-1}(\alpha h_u).
\tag{3}
$$

Then

$$
\gamma a_u=B_xh_u=T_xu=0,
\qquad
Dxa_u=t^2x\gamma u.
\tag{4}
$$

Thus $a_u$ is an actual quadratic family of cycle representatives in the kernel of the fixed-column pencil. Replacing $u$ by $u+D f$ changes its class in $\mathcal E$ by zero. Indeed, for $u=D$ one has

$$
a_D=t^2\gamma-\kappa_\gamma(\alpha^2)(x),
\qquad
\kappa_\gamma(c)(x)=\left[x\Gamma^{-1}(xc)\right],
$$

and the second term belongs to the root kernel $\mathcal K$ by the [quadratic kernel theorem](20261025-balanced-quadratic-kernel.md#exact-presentation).

At $t=0$, the actual representative $a_u=x\Gamma^{-1}(\alpha h_u)$ has the factor $x$. Its cycle class therefore lies in $\mathcal K_x$. The image of (3) in $\mathcal E(2)$ is divisible by $t$, and division gives a regular morphism

$$
\boxed{
\theta:\mathcal J_T\longrightarrow\mathcal J_\omega(1).
}
\tag{5}
$$

On $t\ne0$, the map $\theta/t$ is the actual symplectic radical isomorphism. Consequently the zero divisor of the line-bundle morphism (5) is supported on $H_\infty$. Write it as $\zeta H_\infty$. Then

$$
\boxed{\ell=-d+\zeta-1.}
\tag{6}
$$

## Normal order

The normal order in (6) satisfies

$$
\boxed{\zeta\in\{0,1,2\}.}
\tag{7}
$$

Here is the lattice calculation, retaining the actual quotient coefficient. At the generic point of $H_\infty$, choose a Darboux pair $e,f$ in $W$ and write

$$
x=e+\varepsilon z,
\qquad
W=\langle e,f\rangle\oplus M_0,
\qquad
\Omega=ef+\omega_0.
$$

Identify $R/\mathbb Cx$ with $V=M_0\oplus\langle z,f\rangle$. The map from the fixed transverse space sends $e$ to $-\varepsilon z$ and fixes $M_0,f$; denote it by $g_\varepsilon$. Then

$$
D_\varepsilon=(\omega_0-\varepsilon zf)^s
=\omega_0^s-s\varepsilon zf\omega_0^{s-1}.
$$

The middle map $D_\varepsilon:\Lambda^qV\to\Lambda^{2q-3}V$ has only unit and $\varepsilon$ Smith factors. Indeed, the single-carrier sectors are Lefschetz isomorphisms. The zero-carrier sector has kernel $P_{M_0}^q$, and the two-carrier sector has the corresponding cokernel $zf\omega_0^{s-1}P_{M_0}^q$. The displayed term linear in $\varepsilon$ identifies these two spaces. Its inverse consequently has at most a simple pole.

Let $\beta_\varepsilon=\gamma\bmod x$. Balancedness implies that multiplication by $\beta_\varepsilon$ is injective through degree $q-2$, including at $\varepsilon=0$. Hence its map on $\Lambda^{q-3}V$ is a saturated injection of local lattices. One has

$$
g_\varepsilon(B_x)=\varepsilon\beta_\varepsilon,
\qquad
g_\varepsilon(D)=D_\varepsilon.
$$

On the multiplier quotient by $D$, the induced map $G_\varepsilon$ has only unit and $\varepsilon$ Smith factors: exterior powers contain at most one $e$, and quotienting by the primitive vector $D$ removes a unit factor. For a primitive local generator $u$ of $\mathcal J_T$, write

$$
G_\varepsilon u=\varepsilon^\lambda c,
\qquad \lambda\in\{0,1\},
$$

with $c$ primitive in the local secondary-kernel lattice modulo $D_\varepsilon$.

The cohomology class

$$
b_c=D_\varepsilon^{-1}\beta_\varepsilon c
\quad\bmod\mathbb C\beta_\varepsilon
$$

has valuation $-j$ for some $j\in\{0,1\}$. The lower bound $-1$ follows from the simple pole of the inverse. Its valuation cannot be positive: applying $D_\varepsilon$ and using the saturated injection by $\beta_\varepsilon$ would then make $c$ divisible by $\varepsilon$ modulo $D_\varepsilon$, contradicting primitivity.

In this regular quotient chart, the image of (3) in $\mathcal E$ is

$$
[a_u]=\varepsilon^2D_\varepsilon^{-1}\beta_\varepsilon G_\varepsilon u.
$$

After the division in (5), its normal order is therefore exactly

$$
\boxed{\zeta=1+\lambda-j.}
\tag{8}
$$

This proves (7). The two indicators in (8) describe the actual radical line at infinity; neither is assigned its generic value without an additional argument.

## Divisor identity

Let $\Delta_\omega$ be the divisorial common factor of the maximal Pfaffians of $\omega_D$, and let $\Delta_T$ be that of the reduced quadratic matrix (1) on $\overline U$. Since $e=2m+1$ and $h-1$ is odd, their degrees satisfy

$$
\deg\Delta_\omega=\ell+m-k,
\qquad
\deg\Delta_T=h-2-d.
\tag{9}
$$

Away from $H_\infty$, their divisorial valuations agree. One may check this over a codimension-one local ring: the ambient middle pairing defined by $D$ is unimodular, and the quotient lower gap makes the $\beta_x$ image saturated. After quotienting the boundary line and splitting off the common radical line, the two even-rank forms are restrictions to primitive orthogonal complementary lattices in a unimodular symplectic lattice. Their discriminant modules are isomorphic to the same quotient of the ambient lattice by the sum of the two sublattices. They therefore have equal determinant valuations and equal Pfaffian valuations.

Combining this equality away from infinity with (6) and (9) gives the intrinsic identity

$$
\boxed{
\Delta_\omega
=\Delta_T+(\tau_q+\zeta)H_\infty,
}
\tag{10}
$$

where the universal shift is

$$
\boxed{
\tau_q=m-k-h+1
=\frac12\left[\binom wq-2k-3h\right]
=\binom wq\frac{q^2-3q-2}{8(q-1)(2q-1)}.
}
\tag{11}
$$

It is a positive integer in the generic-corank-one case. In particular, the precise multiplicity relation at infinity is

$$
\operatorname{ord}_{H_\infty}\Delta_\omega
=\operatorname{ord}_{H_\infty}\Delta_T+\tau_q+\zeta.
\tag{12}
$$

The affine Pfaffian degree alone therefore omits a large forced contribution at infinity. Formula (10) includes both that contribution and the remaining normal-lattice correction.

## Exact generator dimension

The earlier [Pfaffian-divisor argument](20261025-fixed-column-pfaffian-divisor.md#generic-corank-one) gave an injection $G_D^*\hookrightarrow H^0(\mathcal J_\omega(1))$. Here it is an isomorphism:

$$
\boxed{G_D^*\cong H^0(\mathcal J_\omega(1)).}
\tag{13}
$$

The additional fact is $H^1(\mathcal K(1))=0$. The [interior polynomial exactness theorem](20261025-fixed-column-generator-layer.md#interior-polynomial-exactness), at exterior degree $q+1$ and polynomial degree two, identifies the global sections of

$$
\operatorname{im}(A\mathcal O(1)\to B\mathcal O(2))
=\ker(B\mathcal O(2)\to H^{q+2}\mathcal O(3))
$$

with the image of $S_1\otimes A$. The exact sequence defining $\mathcal K(1)$ then gives the asserted $H^1$ vanishing. Together with $H^0(\mathcal K(1))=0$, it makes global sections exact in

$$
0\longrightarrow\mathcal K(1)
\longrightarrow\ker(\mathcal L_D)(1)
\longrightarrow\mathcal J_\omega(1)
\longrightarrow0,
$$

proving (13).

Equations (6), (7), and (13) now yield the exact conditional reduction

$$
\boxed{
G_D\ne0\quad\Longleftrightarrow\quad d\le\zeta\le2,
}
\tag{14}
$$

and

$$
\boxed{
\dim G_D=
\begin{cases}
\displaystyle\binom{n+\zeta-d-1}{n-1},&d\le\zeta,\\[4pt]
0,&d>\zeta.
\end{cases}
}
\tag{15}
$$

Thus generic corank one implies $\dim G_D\le\binom{n+1}{2}$. A primitive secondary-kernel degree at least one improves this bound to $n$, and degree at least two improves it to one. Degree at least three forces vanishing. These conclusions keep the condition of generic corank one explicit.

## Scope

The divisor at infinity is not discarded: (10) gives its exact comparison with the homogeneous secondary Pfaffians, and (8) identifies the three possible remaining normal orders. The resulting low-degree problem concerns the actual matrix $B_xMB_x$, with $B_x=t\beta-v\alpha$ and one shared balanced coefficient.

This note does not establish generic corank one, determine $\zeta$ for a generic coefficient, or exclude the degrees in (14). Higher generic corank requires the full secondary-kernel module rather than a radical line. No ten-column theorem or new RC range follows without further work.
