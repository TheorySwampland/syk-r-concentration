# The uniform label-two correction inverse

Date: 2026-11-01. Status: the parity decomposition and explicit inverse below have complete symbolic derivations, conditional only on the accepted actual first-factor injection. They apply uniformly in both harmonic degrees. They do not estimate the rank of the crossed equation or the subsequent antisymmetry condition.

The [entry](../ENTRY.md) was reread in full. This extends the [primitive correction inverse](primitive-correction-inverse.md) to the two-parameter label-two family. The actual next-kernel embedding and first-factor injection are accepted inputs; they are not rederived. No finite physical-parameter instance or numerical rank is computed.

## The actual correction map

Let $h\ge\max\{2,s+1\}$ and $s\ge0$, and put

$$
m=s+2,\qquad L=h+m,\qquad n=L-1=h+s+1,
\qquad d=|h-m|.
\tag{1}
$$

Use orthogonal coefficient coordinates in three dimensions, $Q=x\cdot x$, and write $\mathcal H_j$ for the homogeneous harmonic polynomials of degree $j$. The spin-$h$ Pfaffian coordinates $P_b\in\mathcal H_h$ are normalized orthonormally for the unit-sphere pairing with total surface measure one. All pairings extend complex bilinearly. The coordinate normalization is one invariant common normalization, so it retains the actual harmonic Pfaffian vector.

The complete relation correction is the map

$$
\boxed{
\mathcal C_{h,s}:\mathcal H_h\otimes\mathcal H_m
\longrightarrow S_n\otimes\mathbb C^3,
\qquad
F=(F_b)_b\longmapsto W=\sum_bP_b\nabla F_b.}
\tag{2}
$$

Its image lies in the degree-$n$ piece of the actual Pfaffian ideal, component by component. It also lies in the kernel of

$$
\mathcal J_sW=x\cdot\Delta W-2(s+1)\operatorname{div}W.
\tag{3}
$$

Indeed, harmonicity gives $\operatorname{div}W=\sum_b\nabla P_b\cdot\nabla F_b$, and Euler's identity in degree $m-1$ gives $x\cdot\Delta W=2(m-1)\operatorname{div}W$. Since $m-1=s+1$, (3) vanishes.

The accepted critical first-factor injection makes (2) injective. Explicitly, if $\sum_bP_b\nabla F_b=0$, the polynomial Pfaffian resolution lifts each vector $(\partial_iF_b)_b$ uniquely through $\Omega$ in degree $s$. Its image is a body Cartan relation, so its body class is killed by the preceding first-factor map. Injection makes that lift zero, and then every $F_b$ is zero. The polynomial uniqueness uses $s<h$, which is exactly the stated range.

The uniform next-kernel calculation identifies the image of (2) with the full correction space $\ker\mathcal J_s$ inside the indicated actual ideal piece. The inverse below needs only that its argument belongs to this image. It does not replace ideal membership by the differential condition alone.

## Two scalar observations and their parity

Define the harmonic multiplication and Poisson-product maps

$$
\mathfrak m_{h,m}(F)=\sum_bP_bF_b,
\qquad
\mathfrak n_{h,m}(F)=\sum_bx\cdot(\nabla P_b\times\nabla F_b).
\tag{4}
$$

For the actual vector $W=\mathcal C_{h,s}(F)$, they are observed directly as

$$
\boxed{
T=\mathfrak m_{h,m}(F)=\frac{x\cdot W}{m},
\qquad
E=\mathfrak n_{h,m}(F)=x\cdot\operatorname{curl}W.}
\tag{5}
$$

The first equality is Euler's identity for $F_b$; the second is the curl product rule. The multiplicity-free domain decomposes into total spins

$$
\mathcal H_h\otimes\mathcal H_m
\cong\bigoplus_{J=d}^{L}\mathcal H_J.
\tag{6}
$$

Let

$$
\mathcal I_+=\{d,d+2,\ldots,L\},
\qquad
\mathcal I_-=\{d+1,d+3,\ldots,L-1\}.
\tag{7}
$$

The scalar polynomial $T$ has degree $L$, so multiplication detects only $\mathcal I_+$. The scalar polynomial $E$ has degree $L-1$, so the Poisson product detects only $\mathcal I_-$. These sets partition every summand in (6), including spin zero when $h=m$: that spin belongs to $\mathcal I_+$.

The Poisson observation is nonzero on every summand in $\mathcal I_-$. Such a $J$ satisfies $J\ge1$, $J\le n$, and $J\equiv n\pmod2$. Consequently the total-spin-$J$ component in $S_n\otimes\mathbb C^3$ occurs exactly once and has the form

$$
W_J=Q^{(n-J)/2}x\times\nabla H_J,
\qquad H_J\in\mathcal H_J.
$$

It satisfies the exact identity

$$
\boxed{
x\cdot\operatorname{curl}W_J
=-J(J+1)Q^{(n-J)/2}H_J.}
\tag{8}
$$

Since (2) is injective and $J>0$, its image on this summand has nonzero observation. Thus every opposite-parity summand is retained, even when the two harmonic degrees are far apart.

## Explicit spectral multipliers

Let $L_j(t)$ be the Legendre polynomial with $L_j(1)=1$, and put

$$
\gamma_{h,m}=(2h+1)(2m+1).
$$

The adjoints of (4) use the product of the normalized spherical pairings. Harmonic reproducing kernels give

$$
(\mathfrak m_{h,m}\mathfrak m_{h,m}^*)(x,y)
=\gamma_{h,m}L_h(t)L_m(t),\qquad t=x\cdot y.
\tag{9}
$$

Hence its multiplier on spin $J$ is

$$
\lambda_{h,m,J}
=\frac{\gamma_{h,m}}2\int_{-1}^{1}L_h(t)L_m(t)L_J(t)\,dt.
\tag{10}
$$

For $J\in\mathcal I_+$, let $a=(h+m+J)/2$. The elementary triple-Legendre formula gives the explicit positive factorial expression

$$
\boxed{
\lambda_{h,m,J}
=\gamma_{h,m}
\frac{(2a-2h)!(2a-2m)!(2a-2J)!}{(2a+1)!}
\left(\frac{a!}{(a-h)!(a-m)!(a-J)!}\right)^2>0.}
\tag{11}
$$

The triangle inequalities in (6) ensure that every factorial argument is nonnegative. This proves that multiplication detects every summand in $\mathcal I_+$.

The complete Poisson-product kernel is

$$
\boxed{
(\mathfrak n_{h,m}\mathfrak n_{h,m}^*)(x,y)
=\gamma_{h,m}\left[
2tL_h'(t)L_m'(t)
-(1-t^2)\bigl(L_h''(t)L_m'(t)+L_h'(t)L_m''(t)\bigr)
\right].}
\tag{12}
$$

For its derivation, apply the Poisson product in each variable to the product of the two harmonic reproducing kernels. Contracting their mixed derivatives with $\epsilon_{kij}x_k\epsilon_{npq}y_n$ gives $2tf'g'-(1-t^2)(f''g'+f'g'')$. Radial extensions do not change this contraction, because the Poisson vector field is tangent to the sphere.

One integration by parts yields the scalar

$$
\boxed{
\mu_{h,m,J}
=\frac{\gamma_{h,m}}2\int_{-1}^{1}
(1-t^2)L_h'(t)L_m'(t)L_J'(t)\,dt>0,
\qquad J\in\mathcal I_-.}
\tag{13}
$$

Strict positivity follows from the positive real operator $\mathfrak n_{h,m}\mathfrak n_{h,m}^*$ and the nonzero observation proved in (8). Thus (13) is never divided by zero in the inverse below. This use of positivity concerns the two auxiliary reconstruction maps, not the indefinite crossed body pairing.

Equation (13) is an exact finite coefficient formula: Rodrigues' formula expands its integrand into a polynomial, and its moments are $\int_{-1}^1t^{2k}\,dt=2/(2k+1)$ and zero for odd powers. It requires neither numerical integration nor a matrix inverse.

## The complete inverse

Let $\Pi_J$ denote spherical harmonic projection. Both adjoints are explicit:

$$
(\mathfrak m_{h,m}^*f)_b=\Pi_m(P_bf),
\qquad
(\mathfrak n_{h,m}^*f)_b
=\Pi_m\bigl(x\cdot(\nabla f\times\nabla P_b)\bigr).
\tag{14}
$$

The sign in the Poisson adjoint is spherical integration by parts. Projection is applied to the restriction of the displayed polynomial to the sphere, and the result has its unique homogeneous harmonic representative in degree $m$.

For every $W$ in the actual image of (2), compute $T,E$ by (5). Its unique relation correction is

$$
\boxed{
\mathcal C_{h,s}^{-1}(W)
=\mathfrak m_{h,m}^*\!\left(
\sum_{J\in\mathcal I_+}\frac{\Pi_JT}{\lambda_{h,m,J}}
\right)
+\mathfrak n_{h,m}^*\!\left(
\sum_{J\in\mathcal I_-}\frac{\Pi_JE}{\mu_{h,m,J}}
\right),
\quad m=s+2.}
\tag{15}
$$

Each term recovers one of the disjoint parity sectors in (6), by (9)–(13). Their sum therefore recovers the entire domain vector $F$. In particular (15) keeps all harmonic degrees and does not replace the actual body correction by a top-harmonic representative.

For the uniform next-kernel parameter, one forms $V_a=\sum_bP_bY_{ab}$ using the actual Frobenius inverse. Crossed membership requires both its actual ideal membership and $\mathcal J_sV_a=0$. The complete correction space theorem then permits (15) to be applied to $-V_a$, producing the unique $F_{ab}\in\mathcal H_{s+2}$ with

$$
\sum_bP_b\bigl(Y_{ab}+\nabla F_{ab}\bigr)=0.
$$

Every coefficient in this relation repair is now explicit uniformly in $h$ and $s$. The ensuing first-factor lift and its auxiliary antisymmetry still impose the actual raw-compound condition. Their surviving rank is not determined by the reconstruction formula alone.
