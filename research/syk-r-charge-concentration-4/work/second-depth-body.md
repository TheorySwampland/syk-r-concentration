# A complete operator model for the second-depth body channel

Date: 2026-11-01. Status: complete symbolic body formulas, pending independent review. The eighteen-dimensional critical source, actual quotient target, nondegenerate normalization, and every quadratic multiplier are retained. These formulas do not by themselves prove the auxiliary/body compound injective.

The [entry](../ENTRY.md) was reread in full. The model extends the actual Frobenius potential used in [the first-depth operator calculation](first-depth-body-operator.md) and [the top-resonance pairing](top-resonance-pairing.md). No finite physical instance, numerical rank certificate, or separate costly symbolic process is used.

## A spherical formula for the full label-two module

In Cartesian coefficient coordinates put $Q=x_1^2+x_2^2+x_3^2$. For $M_{s,2}$ the complete critical source is the vector-polynomial space

$$
V_s=S_s\otimes\mathbb C^3.
$$

Its first relation occurs only in degree $s+1$, while the target is the actual quotient at degree $s+2$. The exterior Frobenius inverse matrix is, up to one common nonzero normalization,

$$
\Phi_{s,ij}=Q^s(2x_ix_j-Q\delta_{ij}).
\tag{1}
$$

Let $q_C=x^{\mathsf T}Cx$ for a symmetric matrix $C$, and let $d\sigma$ be normalized measure on the unit sphere. Set

$$
\kappa_s=2^{s+1}s!(2s+3)!!,\qquad
W_s(x)=(2s+5)xx^{\mathsf T}-(s+2)I.
$$

The exact actual multiplication pairings are

$$
\boxed{
\begin{aligned}
G_s(f,g)&=\mathscr F(f,Qg)
=\kappa_s\int_{\mathbb S^2}f^{\mathsf T}W_sg\,d\sigma,\\
F_{s,C}(f,g)&=\mathscr F(f,q_Cg)
=\kappa_s\int_{\mathbb S^2}q_C\,f^{\mathsf T}W_sg\,d\sigma.
\end{aligned}}
\tag{2}
$$

The integral extends complex bilinearly; no Hermitian conjugation is inserted. To derive it, apply the Gaussian moment identities to each homogeneous polynomial $p=f_iq_Cg_j$ of degree $2s+2$:

$$
\begin{aligned}
p(\partial)Q^{s+1}\big|_0
&=2^{s+1}(s+1)!(2s+3)!!\int_{\mathbb S^2}p\,d\sigma,\\
p(\partial)(x_ix_jQ^s)\big|_0
&=2^ss!(2s+3)!!
\int_{\mathbb S^2}p\big((2s+5)x_ix_j-\delta_{ij}\big)\,d\sigma.
\end{aligned}
$$

The second identity follows from Gaussian integration by parts and the radial moment ratio $2s+5$. Substitution in (1) gives the second line of (2). Taking $q_C=Q$, which is one on the sphere, gives the first.

Consequently the normalized quadratic action is exactly the finite-dimensional compression determined by

$$
G_s(f,D_Cg)=F_{s,C}(f,g),\qquad
D_C=Q^{-1}\circ(q_C\wedge-).
\tag{3}
$$

The inverse in (3) is the actual graded isomorphism between the two specified body levels, not a localization of the exterior algebra. Every target relation is already included through (1). The weight $W_s$ has radial eigenvalue $s+3$ and tangential eigenvalue $-(s+2)$, so this is an indefinite compression. It supplies no blanket positivity argument.

## The entire second-depth source

Now set $s=2$. Then

$$
V_2=S_2\otimes\mathbb C^3
\cong R_3\oplus R_2\oplus R_1\oplus R_1,
\qquad \dim V_2=18,
$$

where $R_j$ denotes spin $j$. The target $(M_{2,2})_4$ also has dimension eighteen and retains the Cartan relation beginning in degree three.

For a vector $a$, define the two spin-one embeddings

$$
r_a=x(a\cdot x),\qquad
t_a=Qa-x(a\cdot x).
\tag{4}
$$

On the unit sphere these are respectively radial and tangential, hence pointwise orthogonal. The remaining summands can be written as

$$
f_3=\nabla Y_3,\quad Y_3\in\mathcal H_3,
\qquad
f_2=x\times\nabla Y_2,\quad Y_2\in\mathcal H_2.
$$

Together these give the complete source, with no restriction on any of its four summands.

For $s=2$, $\kappa_2=1680$ and $W_2=9xx^{\mathsf T}-4I$. Equation (2) gives

$$
\boxed{
G_2(r_a,r_b)=2800\,a\cdot b,\qquad
G_2(t_a,t_b)=-4480\,a\cdot b,\qquad
G_2(r_a,t_b)=0.}
\tag{5}
$$

For homogeneous harmonic $Y_\ell$, the sphere identities
$\|x\cdot\nabla Y_\ell\|^2=\ell^2\|Y_\ell\|^2$ and
$\|\nabla Y_\ell\|^2=\ell(2\ell+1)\|Y_\ell\|^2$
give the other two coefficients. In the bilinear Fischer pairing
$\langle f,g\rangle_F=\sum_i f_i(\partial)g_i|_0$, they are

$$
\boxed{
G_2(f_3,g_3)=-16\langle f_3,g_3\rangle_F,\qquad
G_2(f_2,g_2)=-448\langle f_2,g_2\rangle_F.}
\tag{6}
$$

All cross terms between distinct spins vanish by invariance. Thus, for
$f=f_3+f_2+r_a+t_b$ and $g=g_3+g_2+r_c+t_d$,

$$
\boxed{
G_2(f,g)=
-16\langle f_3,g_3\rangle_F
-448\langle f_2,g_2\rangle_F
+2800\,a\cdot c-4480\,b\cdot d.}
\tag{7}
$$

In particular the actual $Q$ multiplication is an isomorphism. On the compact real coefficient space this normalization has signature $(3,15)$. This signature concerns the invariant quadratic $Q$ normalization and is not the different $y^2$-Lefschetz signature.

## Explicit projections and inverse metric

Write a general source as

$$
g_i(x)=\sum_{j,k}B_{i;jk}x_jx_k,\qquad B_{i;jk}=B_{i;kj},
$$

and define its two contractions

$$
u_i=\sum_jB_{i;jj},\qquad
v_i=\sum_jB_{j;ij}.
$$

The two spin-one vectors in (4) are recovered by

$$
\boxed{a=\frac{u+2v}{5},\qquad b=\frac{2u-v}{5}.}
\tag{8}
$$

After subtracting $r_a+t_b$, both contractions vanish. Complete symmetrization of its three tensor indices gives the $R_3$ part, and subtraction gives its $R_2$ part. Explicitly the symmetric coefficient is
$(B_{i;jk}+B_{j;ki}+B_{k;ij})/3$ on that trace-free remainder. Thus (8) and symmetrization are concrete projectors onto all four actual source summands.

Let $\mathcal G$ be the Fischer representer of $G_2$:
$G_2(f,g)=\langle f,\mathcal Gg\rangle_F$.
For a vector polynomial $N=N_3+N_2+r_a+t_b$, its inverse is

$$
\boxed{
\mathcal G^{-1}N=
-\frac1{16}N_3-\frac1{448}N_2
+r_{(2a-b)/1400}
+t_{(a-3b)/2240}.}
\tag{9}
$$

Indeed the Fischer pairings on the ordered spin-one pair $(r_a,t_a)$ are the fixed matrix

$$
\begin{pmatrix}4&-2\\-2&6\end{pmatrix}(a\cdot b).
$$

Solving against the diagonal actual metric (5) gives the last two terms of (9). This retains the mixing of the two isomorphic spin-one copies.

## Every actual quadratic multiplier

For traceless symmetric $C$, write $q_C=x^{\mathsf T}Cx$. Applying $q_C(\partial)$ to (1) at $s=2$ gives the degree-four matrix

$$
\boxed{
\begin{aligned}
\Psi_{C,ij}={}&
16q_Cx_ix_j
+16Q\big((Cx)_ix_j+(Cx)_jx_i\big)\\
&+4C_{ij}Q^2-24\delta_{ij}Qq_C.
\end{aligned}}
\tag{10}
$$

For a source vector polynomial $g$, define

$$
(N_Cg)_i=\sum_jg_j(\partial)\Psi_{C,ij}.
$$

This is again a vector polynomial of degree two. By the actual Frobenius definition,

$$
F_{2,C}(f,g)=\langle f,N_Cg\rangle_F.
$$

Equations (8)--(10) therefore give a complete closed operator formula:

$$
\boxed{D_Cg=\mathcal G^{-1}N_Cg.}
\tag{11}
$$

For general symmetric $C$, split
$C=C_0+\operatorname{tr}(C)I/3$ and use

$$
D_C=\frac{\operatorname{tr}C}{3}\operatorname{id}+D_{C_0}.
$$

Formula (11) acts on all eighteen source coordinates, through only tensor contraction, complete symmetrization, and the displayed fixed rational coefficients. It does not discard a primitive piece or replace either spin-one copy by an independent model.

For one actual auxiliary net $\Omega=\sum_i t_i x_iJ_i$, the entire normalized second compound is then

$$
\begin{aligned}
(1\otimes Q^{-1})\Lambda^2\Omega
={}&
\sum_i t_i^2(J_i\otimes J_i)|_{\Lambda^2U}\otimes D_{E_{ii}}\\
&+\sum_{i<j}t_it_j
(J_i\otimes J_j+J_j\otimes J_i)|_{\Lambda^2U}
\otimes D_{(E_{ij}+E_{ji})/2}.
\end{aligned}
\tag{12}
$$

Every entry in (12) uses the same three actual auxiliary matrices. The full body spin content gives stable highest multiplicities eight for odd total spin and ten for even total spin, with the actual representation boundaries retained separately.

## Remaining use

The model provides a closed full-body realization for spectral and normal calculations on $M_{2,2}$, and an exact indefinite metric for their cokernel pairing. It does not make the resulting auxiliary multiplicity matrices generic and does not prove a full compound rank from their dimensions. The matched determinant factors and any actual deformation must still be evaluated on those matrices.

The low auxiliary value $h=3$ is the persistent canonical-next channel for this body depth and cannot support the desired full generic injection. The active second-depth range is $h\ge4$. No claim of full injection in that range follows from this body record alone.
