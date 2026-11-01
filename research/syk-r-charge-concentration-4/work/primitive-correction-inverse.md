# An explicit inverse for the primitive relation correction

Date: 2026-11-01. Status: the parity decomposition, reproducing kernels, and inverse formula below have uniform derivations. They remove the implicit relation-correction solve from the primitive crossed condition. They do not evaluate the remaining crossed radical or its antisymmetric lift.

The [entry](../ENTRY.md) was reread in full. The accepted [next-kernel embedding](primitive-next-embedding.md) and actual first-factor injection are inputs. No physical-parameter instance or numerical rank is computed. The scalar integrals below are exact polynomial coefficient functionals and can be evaluated by factorial arithmetic.

## The complete correction map

Use the orthogonal coefficient coordinates of the accepted embedding, let $h\ge2$, and put $q=2h+1$. Write $\mathcal H_j$ for the homogeneous harmonic polynomials of degree $j$ in three variables. On the real unit sphere use normalized surface measure $d\sigma$, with total mass one, and extend the resulting pairings complex bilinearly.

Choose the harmonic Pfaffian coordinates $P_b\in\mathcal H_h$ orthonormal for this spherical pairing. This fixes the common invariant normalization of the auxiliary identification. A different common normalization only rescales the adjoints and their explicitly stated eigenvalues together.

The actual correction map is

$$
\mathcal C_h:\mathcal H_h\otimes\mathcal H_{h+1}
\longrightarrow S_{2h}\otimes\mathbb C^3,
\qquad
\mathcal C_h(F)=\sum_bP_b\nabla F_b.
\tag{1}
$$

Put

$$
\mathcal D_h(W)=x\cdot\Delta W-2h\,\operatorname{div}W
\in S_{2h-1}.
\tag{2}
$$

The accepted first-factor injection implies that $\mathcal C_h$ is injective. Indeed, if $\sum_bP_b\nabla F_b=0$, exactness of the scalar Pfaffian resolution gives a polynomial first-factor preimage of $\nabla F$. Its class is in the preceding first-factor kernel in the primitive body channel, which is zero. The Cartan map $F\mapsto\nabla F$ is itself injective.

The image of (1) is exactly $\ker\mathcal D_h$. Directly, harmonicity of each factor gives

$$
\operatorname{div}\mathcal C_h(F)
=\sum_b\nabla P_b\cdot\nabla F_b,
\qquad
x\cdot\Delta\mathcal C_h(F)
=2h\sum_b\nabla P_b\cdot\nabla F_b.
$$

The dimension equality follows from the established complete next-kernel parameterization: the adjoint of (2) is $R\mapsto Q\nabla R-2h\,xR$, which is injective by Euler's identity. Thus (2) is onto, and

$$
\dim\ker\mathcal D_h
=3\binom{2h+2}{2}-\binom{2h+1}{2}
=(2h+1)(2h+3)
=\dim(\mathcal H_h\otimes\mathcal H_{h+1}).
\tag{3}
$$

This is the actual correction map; its coefficients are the same Pfaffians as in the body problem.

## Two scalar observations determine the correction

Define the harmonic multiplication and spherical Poisson product by

$$
\mathfrak m(F)=\sum_bP_bF_b,
\qquad
\mathfrak n(F)=\sum_bx\cdot(\nabla P_b\times\nabla F_b).
\tag{4}
$$

If $W=\mathcal C_h(F)$, the actual observations are

$$
\boxed{
\mathfrak m(F)=\frac{x\cdot W}{h+1},
\qquad
\mathfrak n(F)=x\cdot\operatorname{curl}W.}
\tag{5}
$$

The first identity is Euler's identity for $F_b$, and the second is the product rule for curl. Thus both observations are computed directly from the given $W$.

The domain of (1) decomposes without multiplicity into spins $J=1,2,\ldots,2h+1$. The map $\mathfrak m$ is supported on odd $J$, because its target has homogeneous degree $2h+1$. The map $\mathfrak n$ is supported on even $J$, because its target has homogeneous degree $2h$; its constant component is zero by integration of a spherical Poisson bracket.

For completeness, $\mathfrak n$ is nonzero on every even $J=2,4,\ldots,2h$. In $S_{2h}\otimes\mathbb C^3$ each such total spin occurs with multiplicity one, represented by

$$
W_J=Q^{(2h-J)/2}\,x\times\nabla H_J,
\qquad H_J\in\mathcal H_J.
$$

It obeys

$$
x\cdot\operatorname{curl}W_J
=-J(J+1)Q^{(2h-J)/2}H_J.
\tag{6}
$$

Since $\mathcal C_h$ is injective, its nonzero even-spin component cannot be killed by this observation. The positivity statements below use only the real spherical pairing, and establish nonzero scalar inverses; no positivity of the original crossed body form is asserted.

## Exact scalar multipliers

Let $L_j(t)$ denote the Legendre polynomial normalized by $L_j(1)=1$. The reproducing kernel of $\mathcal H_j$ for normalized spherical measure is $(2j+1)L_j(x\cdot y)$. The product inner product on the domain of (1) therefore gives the convolution kernel

$$
(\mathfrak m\mathfrak m^*)(x,y)
=q(q+2)L_h(t)L_{h+1}(t),
\qquad t=x\cdot y.
\tag{7}
$$

Consequently the scalar on spin $J$ is

$$
\lambda_{h,J}
=\frac{q(q+2)}2\int_{-1}^{1}
L_h(t)L_{h+1}(t)L_J(t)\,dt.
\tag{8}
$$

For odd $J=1,3,\ldots,2h+1$, put $s=h+(J+1)/2$. The elementary triple-Legendre integral, obtained from Rodrigues' formula, gives

$$
\boxed{
\lambda_{h,J}=q(q+2)
\frac{(2s-2h)!(2s-2h-2)!(2s-2J)!}{(2s+1)!}
\left(\frac{s!}{(s-h)!(s-h-1)!(s-J)!}\right)^2>0.}
\tag{9}
$$

Every factorial argument is nonnegative in this range. Thus the odd-spin multiplication map loses no summand.

The Poisson-product kernel is equally explicit:

$$
\boxed{
(\mathfrak n\mathfrak n^*)(x,y)
=q(q+2)\left[
2tL_h'(t)L_{h+1}'(t)
-(1-t^2)\bigl(L_h''(t)L_{h+1}'(t)+L_h'(t)L_{h+1}''(t)\bigr)
\right].}
\tag{10}
$$

To derive it, apply the Poisson product in both variables to the product of the two harmonic reproducing kernels. For any scalar kernel $f(t)$ its mixed derivative is

$$
\partial_{x_i}\partial_{y_p}f(t)
=f''(t)y_ix_p+f'(t)\delta_{ip}.
$$

Contraction with $\epsilon_{kij}x_k\epsilon_{npq}y_n$ gives $2tf'g'-(1-t^2)(f''g'+f'g'')$, proving (10), including its sign.

The even-spin eigenvalue is therefore

$$
\boxed{
\mu_{h,J}
=\frac{q(q+2)}2\int_{-1}^{1}
(1-t^2)L_h'(t)L_{h+1}'(t)L_J'(t)\,dt
>0,
\quad J=2,4,\ldots,2h.}
\tag{11}
$$

The displayed integral follows by one integration by parts in (10). Its strict positivity follows from $\mathfrak n\mathfrak n^*$ and the nonvanishing proved using (6). It is an exact coefficient formula: substitute Rodrigues' finite polynomial for each $L_j$, multiply, and use $\int_{-1}^1t^{2k}\,dt=2/(2k+1)$ and vanishing of odd moments. No integral approximation or matrix-rank calculation is required.

## An inverse with no implicit linear solve

Let $\Pi_J$ be spherical harmonic projection onto $\mathcal H_J$. The adjoints in (7) and (10) are concrete:

$$
(\mathfrak m^*f)_b=\Pi_{h+1}(P_bf),
\qquad
(\mathfrak n^*f)_b
=\Pi_{h+1}\bigl(x\cdot(\nabla f\times\nabla P_b)\bigr).
\tag{12}
$$

The sign in the second formula is spherical integration by parts for the divergence-free vector field $x\times\nabla P_b$. Harmonic projections act on the restrictions to the sphere, and their outputs have unique homogeneous harmonic representatives of degree $h+1$.

For a given $W\in\ker\mathcal D_h$, define its two observed scalar functions on the sphere by

$$
T=\frac{x\cdot W}{h+1},
\qquad E=x\cdot\operatorname{curl}W.
$$

Then the complete inverse of the actual correction map (1) is

$$
\boxed{
\mathcal C_h^{-1}(W)
=\mathfrak m^*\!\left(
\sum_{\substack{1\le J\le2h+1\\J\ \mathrm{odd}}}
\frac{\Pi_JT}{\lambda_{h,J}}
\right)
+\mathfrak n^*\!\left(
\sum_{\substack{2\le J\le2h\\J\ \mathrm{even}}}
\frac{\Pi_JE}{\mu_{h,J}}
\right).}
\tag{13}
$$

The two terms recover the disjoint odd- and even-spin parts of the multiplicity-free domain. Equations (7)–(11) show that their scalar observations are exactly $T$ and $E$. Hence they recover $F$ on every summand, proving (13).

In the crossed problem, one first computes $V_a=\sum_bP_bY_{ab}$ from the complete actual embedding. The crossed condition is $\mathcal D_h(V_a)=0$. Formula (13), applied to $-V_a$, gives the unique harmonic relation correction $F_{ab}$ with

$$
\sum_bP_b\bigl(Y_{ab}+\nabla F_{ab}\bigr)=0.
$$

Thus the subsequent polynomial first-factor lift, and its actual auxiliary antisymmetry test, contain no unspecified relation solve. The number of surviving parameters after that test remains unevaluated; the inverse (13) is not itself a new kernel bound or an RC conclusion.
