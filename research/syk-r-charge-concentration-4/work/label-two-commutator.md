# The explicit label-two commutator at the axial boundary

Date: 2026-11-01. Status: the polynomial Cauchy model, complete boundary operators, and weight-zero block below have uniform derivations; independent review is pending. They specify the whole leading axial body defect on $M_{s,2}$. They do not remove the higher-order survivors of the axial compound deformation.

The [entry](../ENTRY.md) was reread in full after the research resumed. This continues the [actual Navier quotient](primitive-kernel-equation.md) and is complementary to the [universal axial Schur reduction](axial-star-schur.md). The body depth $s$ remains arbitrary. No physical parameter instance or numerical matrix rank is used.

## The actual normalized multiplier

Use orthogonal coefficient coordinates $(u,v,t)$ and $Q=u^2+v^2+t^2$. The complete critical source of $M_{s,2}$ is

$$
B_s=S_s\otimes\mathbb C^3,\qquad s\ge0.
$$

The actual target $(M_{s,2})_{s+2}$ is represented by the surjective operator

$$
\mathcal L=\Delta I_3-2\nabla\operatorname{div}
$$

as proved in the preceding note. Multiplication by $t^2$ is an isomorphism from $B_s$ to this target. A direct proof uses the polynomial Cauchy problem: if $p=t^2f$ and $\mathcal Lp=0$, both $p$ and $\partial_tp$ vanish on $t=0$. The coefficient of $\partial_t^2$ in $\mathcal L$ is $\operatorname{diag}(1,1,-1)$, so successive coefficient equations force $p=0$. Equality of source and target dimensions proves the isomorphism.

Define actual operators on the entire source by

$$
A=(t^2)^{-1}(tu\wedge-),\qquad
B=(t^2)^{-1}(tv\wedge-),\qquad
R_{ij}=(t^2)^{-1}(ij\wedge-),\quad i,j\in\{u,v\}.
\tag{1}
$$

The inverse in (1) is only the inverse between the two specified graded pieces. It is not localization of the body algebra. Put $T_u=A$, $T_v=B$, and

$$
D_{ij}=R_{ij}-T_iT_j.
\tag{2}
$$

The universal projector identity in the axial Schur note says that all these defects kill $t(M_{s,2})_{s-1}$ and have image in the Lefschetz-spin-one summand at the critical degree. Thus their full action is determined by the quotient

$$
\overline B_s=B_s/t(S_{s-1}\otimes\mathbb C^3)
\cong\mathbb C[u,v]_s\otimes\mathbb C^3.
\tag{3}
$$

This boundary quotient is canonically identified with that Lefschetz-spin-one summand by restriction. Negative graded pieces are zero when $s=0$.

## A polynomial Cauchy extension

Write a boundary vector as $g=(g_1,g_2,g_3)=(g_T,g_3)$, and let $\nabla_T$, $\operatorname{div}_T$, and $\delta$ denote the two-variable gradient, divergence, and Laplacian in $(u,v)$. Let $\mathcal E(g)$ be the unique homogeneous polynomial solution of

$$
\mathcal L\mathcal E(g)=0,\qquad
\mathcal E(g)|_{t=0}=0,\qquad
\partial_t\mathcal E(g)|_{t=0}=g.
$$

Existence and uniqueness follow from the same coefficient recurrence used above; homogeneity makes it terminate. Its first three coefficients are

$$
\mathcal E(g)=tg+t^2Kg+t^3Hg+O(t^4),
\tag{4}
$$

where

$$
K(g_T,g_3)=(\nabla_Tg_3,-\operatorname{div}_Tg_T),
$$

$$
H(g_T,g_3)=
\left(-\frac{\delta g_T+2\nabla_T\operatorname{div}_Tg_T}{6},
-\frac{\delta g_3}{2}\right).
\tag{5}
$$

For example, the tangential equation is

$$
\partial_t^2p_T=-\delta p_T+2\nabla_T\operatorname{div}_Tp_T
+2\nabla_T\partial_tp_3,
$$

and the normal equation is

$$
\partial_t^2p_3=\delta p_3-2\partial_t\operatorname{div}_Tp_T.
$$

Inserting the stated initial data gives (4)--(5), including the sign in the normal coefficient.

For an arbitrary source $f$ and $g=f|_{t=0}$, the exact normalized multiplier is

$$
\boxed{
Af=\frac{uf}{t}-\frac{\mathcal E(ug)}{t^2},\qquad
Bf=\frac{vf}{t}-\frac{\mathcal E(vg)}{t^2}.}
\tag{6}
$$

The apparent negative powers cancel: the numerator is divisible by $t^2$. Indeed, $t^2Af-tuf=-\mathcal E(ug)$ is a complete target relation, which proves (6) in the actual body module.

## The complete commutator matrix

Let $f=g+tf_1+O(t^2)$. Formula (6) gives

$$
(Af)|_{t=0}=uf_1-K(ug),\qquad
(Bf)|_{t=0}=vf_1-K(vg).
$$

The dependence on $f_1$ cancels in the commutator. Using (4), its boundary action is exactly

$$
[A,B]g
=vH(ug)-uH(vg)
+K\bigl(uK(vg)-vK(ug)\bigr).
\tag{7}
$$

Here and below an operator on $g$ denotes the induced operator on (3). The full source operator kills every multiple of $t$; this also follows directly from $A(tf)=uf$, $B(tf)=vf$, and commutativity of multiplication.

Substituting (5) into (7) gives the complete matrix:

$$
\boxed{
[A,B]
\begin{pmatrix}g_1\\g_2\\g_3\end{pmatrix}
=\frac13
\begin{pmatrix}
u\partial_v&-(s+3+u\partial_u)&0\\
s+3+v\partial_v&-v\partial_u&0\\
0&0&0
\end{pmatrix}
\begin{pmatrix}g_1\\g_2\\g_3\end{pmatrix}.}
\tag{8}
$$

The Euler identity $u\partial_u+v\partial_v=s$ is used only after differentiating the products in (7). Thus (8) is uniform in the entire homogeneous boundary space, not a selected weight line.

There is a useful factorization of its tangential part. Put

$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
D=\begin{pmatrix}v\\-u\end{pmatrix}
\begin{pmatrix}\partial_v&-\partial_u\end{pmatrix}.
$$

Then

$$
\boxed{[A,B]_T=\frac13J\bigl((s+3)I_2+D\bigr),
\qquad D^2=(s+1)D.}
\tag{9}
$$

The last identity follows by applying $\partial_v(v\phi)+\partial_u(u\phi)=(s+1)\phi$ to a polynomial $\phi$ of degree $s-1$. Hence the two possible eigenvalues of $(s+3)I_2+D$ are $s+3$ and $2s+4$, both nonzero. The full tangent block in (8) is invertible, and the normal boundary component is its entire kernel.

Combined with the universal Lefschetz support statement used in (3), this gives

$$
\operatorname{rank}[A,B]=2(s+1),\qquad
\dim\ker[A,B]=\frac{(s+1)(3s+2)}2.
\tag{10}
$$

The accompanying all-label result in [the body commutator theorem](body-commutator-rank.md) obtains maximal commutator rank uniformly by the body Koszul gap. The distinctive content here is the actual differential matrix (8), which retains the multiplicity action needed beyond rank.

## Every exceptional star-block entry is explicit

The middle Lefschetz-spin-zero quotient has a simple boundary model. Modulo multiplication by $t$, the middle body presentation is

$$
\bigl(\mathbb C[u,v]_{s+1}\otimes\mathbb C^3\bigr)
\big/
\{(\partial_uF_0,\partial_vF_0,F_1)\}.
$$

Here $F_0$ is any homogeneous polynomial of degree $s+2$ and $F_1$ any homogeneous polynomial of degree $s+1$: both are freely specified Cauchy data of a harmonic polynomial of degree $s+2$. Planar curl therefore identifies the quotient with $\mathbb C[u,v]_s$. Under this identification, the two projected multiplication maps are

$$
\boxed{
\nu_u(g)=u\,\operatorname{curl}_Tg_T+g_2,
\qquad
\nu_v(g)=v\,\operatorname{curl}_Tg_T-g_1,
\quad
\operatorname{curl}_Tg_T=\partial_ug_2-\partial_vg_1.}
\tag{11}
$$

The maps in the opposite direction are also explicit in the same boundary coordinates:

$$
\boxed{
\lambda_i\phi
=\begin{pmatrix}J(e_i\phi+i\nabla_T\phi/3)\\0\end{pmatrix},
\qquad i\in\{u,v\}.}
\tag{12}
$$

Thus the complete defects are

$$
\boxed{D_{ij}=\lambda_i\nu_j.}
\tag{13}
$$

One direct derivation is again the polynomial Cauchy calculation. Let $\mathcal E_0(g)$ have initial values $\mathcal E_0(g)|_{t=0}=g$ and $\partial_t\mathcal E_0(g)|_{t=0}=0$. Its quadratic coefficient is

$$
H_0(g_T,g_3)=
\left(-\frac12\delta g_T+\nabla_T\operatorname{div}_Tg_T,
\frac12\delta g_3\right).
$$

The boundary defect is

$$
D_{ij}g=iH(jg)-H_0(ijg)-K\bigl(iK(jg)\bigr).
\tag{14}
$$

For $i=j=u$, substitution and the product rule yield

$$
D_{uu}g
=\left(-\frac u3\partial_v\nu_u(g),
\left(1+\frac u3\partial_u\right)\nu_u(g),0\right)
=\lambda_u\nu_u(g).
$$

Rotation gives the same identity for every tangential direction. Polarization gives the symmetric part of (13); subtracting the two mixed orders using (8) gives its antisymmetric part. This proves (13) for every ordered pair.

The row maps $\nu_u$ and $\nu_v$ are onto: for example, $\nu_u(0,g_2,0)=(u\partial_u+1)g_2$, which is invertible on homogeneous binary polynomials. The column maps $\lambda_i$ are injective; for $\lambda_u$, its second component is $(1+u\partial_u/3)\phi$, again invertible. These are actual operator statements in the chosen boundary model.

For the exceptional auxiliary weights $m=\pm1$, the whole second Schur block in the axial note is, up to its common nonzero auxiliary factor,

$$
\begin{pmatrix}
D_{vu}&-D_{vv}\\
-D_{uu}&D_{uv}
\end{pmatrix}
=
\begin{pmatrix}\lambda_v\\-\lambda_u\end{pmatrix}
\begin{pmatrix}\nu_u&-\nu_v\end{pmatrix}.
\tag{15}
$$

Equations (11)--(15) therefore specify every entry of this exceptional block with no remaining Clebsch--Gordan coefficient. They also keep its nontrivial kernel; the rank of the block is $s+1$.

## A surviving multiplicity cannot be replaced by a weight scalar

The stabilizer of the distinguished coordinate $t$ acts by planar rotations. On vector fields its infinitesimal action is $J-L$, where $L=u\partial_v-v\partial_u$; the physical flavor Cartan generator is a nonzero scalar multiple of this operator. For every odd depth $s=2k+1$, put

$$
g_r=\begin{pmatrix}u\\v\end{pmatrix}(u^2+v^2)^k,
\qquad
g_t=Jg_r.
$$

These are two independent flavor-weight-zero boundary vectors. Formula (9) gives

$$
\boxed{
[A,B]g_r=\frac{s+3}{3}g_t,
\qquad
[A,B]g_t=-\frac{2(s+2)}3g_r.}
\tag{16}
$$

Thus the commutator is an invertible nonscalar matrix on a common Lefschetz-spin-one, flavor-weight-zero multiplicity space for every odd $s$. It cannot be replaced by a scalar function of the Lefschetz Casimir and flavor Cartan eigenvalues alone. Equation (16) records the actual mixing rather than inferring a scalar from those two labels.

## Remaining deformation obligation

The leading axial Schur normal is now fully explicit on the label-two boundary. It vanishes on the higher Lefschetz-spin source and has the retained kernels in (8) and (15). Therefore its maximal rank does not prove generic injection of the whole body channel, and in the primitive channel the known relative harmonic kernel must remain.

Further progress requires the actual higher Schur coefficients on these surviving subspaces, with one common deformation parameter. The boundary formulas (6), (11), and (12) provide exact starting data for that calculation. They do not themselves establish its rank, the complete raw-kernel budget, or RC.
