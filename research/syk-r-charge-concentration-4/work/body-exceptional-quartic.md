# The last exceptional quartic body operator is invertible

Date: 2026-11-01. Status: the ordered body reduction and the actual Hermitian definiteness argument below have complete derivations, pending independent review. The remaining primitive-sized exceptional quartic operator is invertible in every full $M_{s,2c}$ with $s\ge0,c\ge1$. The auxiliary Schur coverage and the remaining higher-Lefschetz body source belong to the separate higher-Schur calculation; no all-channel injection or RC conclusion is asserted here.

The unit [entry](../ENTRY.md) was reread in full. This uses [body-commutator-rank.md](body-commutator-rank.md), [primitive-cubic-map.md](primitive-cubic-map.md), and the exact transition table in [body-quartic-cancellation.md](body-quartic-cancellation.md). No finite physical-parameter computation or independent review is used.

## Actual maps and the exceptional operator

Retain the complete critical body source $\mathcal B$, its middle primitive space $\mathcal P$, and

$$
A=(y^2)^{-1}xy,\qquad B=(y^2)^{-1}yz,
\qquad R_i=(y^2)^{-1}i|_{\mathcal P},\quad L_i=\Pi i
\quad(i=x,z).
$$

Write

$$
\mathcal C=[A,B],\qquad \mathcal I=\operatorname{im}\mathcal C,
\qquad\mathcal K=\ker\mathcal C\cap\mathcal B_{J=1}.
$$

The inverse $\mathcal C^{-1}$ below means its inverse on $\mathcal I$, extended by zero on the complementary source. Let $*$ denote the Frobenius adjoint from the cited notes. Then

$$
R_i=L_i^*,\quad A^*=A,\quad B^*=B,\quad
\mathcal C^*=-\mathcal C,
$$

and

$$
W=A R_z-B R_x:\mathcal P\xrightarrow{\sim}\mathcal K,
\qquad N=L_xB-L_zA=-W^*.
\tag{1}
$$

In particular $NW$ is invertible on $\mathcal P$.

Set $D_{ij}=R_iL_j$, $X=(y^2)^{-1}x^2=A^2+D_{xx}$, and $Z=(y^2)^{-1}z^2=B^2+D_{zz}$. The full ordered exceptional matrix, after its nonzero auxiliary scalar is removed, is

$$
\mathcal M=
\begin{pmatrix}
D_{zx}^{\,2}+B^2A^2-XZ&B^2D_{xz}+D_{zx}B^2\\
A^2D_{zx}+D_{xz}A^2&D_{xz}^{\,2}+A^2B^2-ZX
\end{pmatrix}.
\tag{2}
$$

The residual source and quotient maps are

$$
\mathcal J_a=
\begin{pmatrix}\mathcal C^{-1}R_z\\-\mathcal C^{-1}R_x\end{pmatrix},
\qquad
\mathcal Q_a=
\begin{pmatrix}L_x\mathcal C^{-1}&-L_z\mathcal C^{-1}\end{pmatrix}.
\tag{3}
$$

The body task is to determine $\mathcal T=\mathcal Q_a\mathcal M\mathcal J_a$ with all product orders retained.

## Ordered reduction to a primitive Gram inverse

Put $R=(R_x,R_z)$, $L=(L_x,L_z)^{\mathsf T}$, and

$$
\mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad M_0=LR.
$$

The exact factorization $\mathcal C=R\mathsf J L$ and the proved primitive injection imply that $R:\mathcal P^2\to\mathcal I$ and $L|_{\mathcal I}$ are isomorphisms. Hence

$$
L\mathcal C^{-1}R=\mathsf J^{-1}.
\tag{4}
$$

Let $u=\mathcal C^{-1}R_z$ and $v=-\mathcal C^{-1}R_x$. Equation (4) gives

$$
L_xu=1,\quad L_zu=0,\quad L_xv=0,\quad L_zv=1.
\tag{5}
$$

Also $u^*=-L_z\mathcal C^{-1}$ and $v^*=L_x\mathcal C^{-1}$.

On $\mathcal I$, one has $\mathcal CA=\mathcal CB=0$: the flavor-weight parity changes under $A$ or $B$, while $\mathcal C$ is supported only on the opposite parity in spin one. Thus the exact commutator identity gives

$$
[B^2,A^2]|_{\mathcal I}=-BA\mathcal C-\mathcal CAB.
\tag{6}
$$

Expanding $XZ=(A^2+D_{xx})(B^2+D_{zz})$ and the reverse-ordered $ZX$, then using (5)–(6), the two components of $\mathcal M(u,v)^{\mathsf T}$ are

$$
\begin{aligned}
f_1={}&R_z\bigl((M_0)_{xz}+L_xB^2v\bigr)
-R_xL_xB^2u-\mathcal CABu-BW,\\
f_2={}&AW+\mathcal CR_x
+R_x\bigl((M_0)_{zx}+L_zA^2u\bigr)
+\mathcal CABv-R_zL_zA^2v.
\end{aligned}
\tag{7}
$$

Apply the quotient row in (3). The identities (4) cancel the primitive $M_0$ terms, retaining the order $AB-BA=\mathcal C$. The result is

$$
\mathcal T
=N(Bv-Au)-L_x\mathcal C^{-1}BW-L_z\mathcal C^{-1}AW.
$$

Writing $Y=Au-Bv$, this is equivalently

$$
\boxed{\mathcal T=W^*Y+Y^*W.}
\tag{8}
$$

The source columns $u,v$ are the two columns of $RM_0^{-1}$. The actual transition table from [body-quartic-cancellation.md](body-quartic-cancellation.md), equation (6), therefore gives

$$
P_{\mathcal K}Y=\tfrac12W\Sigma,
\qquad
\Sigma=(M_0^{-1})_{xz}+(M_0^{-1})_{zx}.
\tag{9}
$$

Since $M_0=R^*R$, it is Frobenius-self-adjoint, as is $\Sigma$. Equations (8)–(9) yield

$$
\mathcal T=-\tfrac12(NW\Sigma+\Sigma NW).
$$

Both $NW$ and $\Sigma$ preserve flavor weight on $\mathcal P$. Each such weight has multiplicity one, by $\operatorname{ch}_H\mathcal P=D_s$. They commute, and thus

$$
\boxed{\mathcal T=-NW\Sigma.}
\tag{10}
$$

The remaining question is the invertibility of $\Sigma$; an indefinite Frobenius Gram matrix alone would not answer it.

## The actual positive Hermitian structure

Equip the exterior body with the usual positive Hermitian form in an orthonormal fermion basis, and write $\dagger$ for this Hermitian adjoint, distinct from $*$. In the actual body normalization,

$$
y=\tfrac12\sum_i\bigl((e_i u)\wedge(f_i v)
+(e_i v)\wedge(f_i u)\bigr),
$$

so its Lefschetz lowering operator is

$$
\boxed{f=4y^\dagger,\qquad E^\dagger=F.}
\tag{11}
$$

The middle primitive projector $\Pi$ is orthogonal for this Hermitian form: $\mathcal P=\ker f$ at weight zero is the orthogonal complement of $y\mathcal B$. These statements restrict to each full symplectic isotypic summand and then to its body multiplicity module.

Let $U_x=[f,E]$, $U_z=[f,F]$. Equation (11) and the actual brackets $[E,y]=x$, $[F,y]=z$ give

$$
U_x^\dagger=4z,\qquad U_z^\dagger=4x.
$$

Since $R_i=-U_i/2$ on $\mathcal P$, the **actual** adjoint signs are

$$
\boxed{R_x^\dagger=-2L_z,\qquad R_z^\dagger=-2L_x.}
\tag{12}
$$

Put $\Xi=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $\mathcal G=R^\dagger R$. The proved joint injection of $R_x,R_z$ makes $\mathcal G$ positive definite. Equation (12) now gives

$$
\boxed{M_0=LR=-\tfrac12\Xi\mathcal G,
\qquad M_0^{-1}=-2\mathcal G^{-1}\Xi.}
\tag{13}
$$

This uses a positive Hermitian Gram matrix with an explicit swap and sign; it does not declare the Frobenius form positive.

For reference, the same structure has a useful enveloping-algebra expression. Put $G_x=E$, $G_z=F$. From $eR_j=-G_j$ and $[G_i,e]=i$, projection to $\mathcal P$ gives

$$
\boxed{(M_0)_{ij}=L_iR_j=-\Pi G_iG_j|_{\mathcal P}.}
\tag{14}
$$

If $D=(E|_{\mathcal P},F|_{\mathcal P}):\mathcal P^2\to M_m$, then $\Xi M_0=-D^\dagger D$ and $\mathcal G=2D^\dagger D$. Joint injection of $D$ also follows directly: applying $y$ to $Eu+Fv=0$ gives $xu+zv=0$, and the positive-label primitive Koszul theorem makes $u=v=0$.

## Definiteness and the exact exceptional rank

Taking the two off-diagonal blocks of the inverse in (13),

$$
\boxed{\Sigma=-2\left[(\mathcal G^{-1})_{xx}
+(\mathcal G^{-1})_{zz}\right].}
\tag{15}
$$

For every nonzero $p\in\mathcal P$,

$$
-\langle p,\Sigma p\rangle
=2\langle(p,0),\mathcal G^{-1}(p,0)\rangle
+2\langle(0,p),\mathcal G^{-1}(0,p)\rangle>0.
$$

Thus $\Sigma$ is strictly negative definite and invertible, for every $s\ge0,c\ge1$. Together with the universal invertibility of $NW$, equation (10) proves:

**Theorem.** The complete exceptional body operator defined by (2)–(3) is

$$
\boxed{\mathcal Q_a\mathcal M\mathcal J_a=-NW\Sigma
\quad\text{and has rank }s+1.}
\tag{16}
$$

There is no exceptional positive label, scalar depth, or flavor weight in this result. The nonzero auxiliary prefactor supplied by the separate Schur calculation does not change this rank. All formulas tensor with the full physical symplectic multiplicity.

The theorem removes the specified final primitive-sized exceptional quartic body block. It does not assert that the still-retained higher Lefschetz-spin source, later Schur corrections, eta conditions, or the full corrected Pfaffian complex are exact.
