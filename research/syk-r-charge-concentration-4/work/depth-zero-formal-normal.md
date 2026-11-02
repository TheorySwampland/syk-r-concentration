# An invariant formula for the actual depth-zero self-normal

Date: 2026-11-01. Status: the highest-spin projection and invariant normal identities below have complete derivations. They turn the actual axial self-normal into a scalar operator on the fixed formal highest space, retaining the full critical lift and cokernel. They do not establish that the resulting scalar is nonzero at every surviving root.

The [entry](../ENTRY.md) was reread in full. The complete formal spaces and exact first-factor maps are those of [depth-zero-formal-highest.md](depth-zero-formal-highest.md). The [axial projector](depth-zero-axial-projector.md) gives an equivalent direct chart implementation. The [normal-lift theorem](depth-zero-crossed-normal.md) supplies the actual source-target interpretation. No fixed-label table or numerical rank certificate is used.

## Operator and normalization

Let $\mathbf J_A,\mathbf J_B$ be the two auxiliary spin-$h$ triples. On the full body $\operatorname{Sym}^{2c}(E\oplus U)$, put

$$
\mathbf J_{\mathrm b}=\mathbf J_E+\mathbf J_U,
\qquad
\mathbf S=\frac12U^{\mathsf T}\boldsymbol\sigma\,\partial_E,
\qquad D=U\cdot\partial_E.
$$

The vector $\mathbf S$ is the actual commuting body multiplier, with conventions

$$
2S_z=u\partial_e-v\partial_f,\qquad
S_+=u\partial_f,\qquad S_-=v\partial_e.
$$

Thus

$$
\Omega_A=2\mathbf J_A\cdot\mathbf S,\qquad
\Omega_B=2\mathbf J_B\cdot\mathbf S,\qquad
K=\Omega_A\Omega_B.
\tag{1}
$$

All factors retain the complete appropriate body level. Write

$$
\mathbf J=\mathbf J_A+\mathbf J_B+\mathbf J_{\mathrm b},
\quad
U_A=\mathbf J_A\cdot\mathbf J,
\quad
U_B=\mathbf J_B\cdot\mathbf J,
\quad
V=2\mathbf S\cdot\mathbf J.
\tag{2}
$$

The actual axial direction is

$$
A_A=2J_{A,z}S_z
=J_{A,z}(u\partial_e-v\partial_f),
\tag{3}
$$

and similarly for $B$. It is the derivative of $xF-(1+t)yH-zE$ at zero. It differs from the artificial scalar shift $-D$.

## A general self-spin projection identity

Let $\mathbf A,\mathbf B$ be two vector operators under a total angular momentum $\mathbf J$, and assume $[A_i,B_j]=0$. For a highest vector of total spin $T\ge1$, let $\operatorname{pr}_T$ denote projection to the highest part of the same spin in the output. Then

$$
\boxed{
\operatorname{pr}_T(A_zB_z)
=\frac1{2T+3}
\left(
\mathbf A\cdot\mathbf B+
\frac{\{\mathbf A\cdot\mathbf J,\mathbf B\cdot\mathbf J\}}{T+1}
\right).
}
\tag{4}
$$

The right side is an invariant operator between the complete source and target multiplicity spaces.

Here is a derivation including the normalization. Define the symmetric traceless tensors

$$
Q_{ij}=\frac{A_iB_j+A_jB_i}{2}
-\frac{\delta_{ij}}3\mathbf A\cdot\mathbf B,
$$

$$
Q^{(J)}_{ij}=\frac{J_iJ_j+J_jJ_i}{2}
-\frac{\delta_{ij}}3T(T+1).
$$

On the spin-$T$ representation,

$$
\sum_{i,j}Q^{(J)}_{ij}Q^{(J)}_{ij}
=\frac{T(T+1)\bigl(4T(T+1)-3\bigr)}6.
\tag{5}
$$

Also $Q^{(J)}_{zz}$ has highest value $T(2T-1)/3$. Multiplicity one for the rank-two tensor inside $\operatorname{End}(R_T)$ therefore gives

$$
\operatorname{pr}_T Q_{zz}
=\frac{2}{(T+1)(2T+3)}
\sum_{i,j}Q_{ij}Q^{(J)}_{ij}.
\tag{6}
$$

Using the vector commutators and $[A_i,B_j]=0$, the contraction is exactly

$$
\sum_{i,j}Q_{ij}Q^{(J)}_{ij}
=\frac12\{
\mathbf A\cdot\mathbf J,\mathbf B\cdot\mathbf J\}
-\frac{T(T+1)}3\mathbf A\cdot\mathbf B.
\tag{7}
$$

Adding the scalar part $\mathbf A\cdot\mathbf B/3$ to (6) proves (4).

## The exact body identity

The Pauli contraction

$$
\sum_i(\sigma_i)_{ab}(\sigma_i)_{cd}
=2\delta_{ad}\delta_{bc}-\delta_{ab}\delta_{cd}
$$

gives, on homogeneous total body degree $2c$,

$$
\boxed{2\mathbf J_{\mathrm b}\cdot\mathbf S=(c+1)D.}
\tag{8}
$$

For clarity, in $4\mathbf J_{\mathrm b}\cdot\mathbf S$, differentiating the displayed $U$ coefficient contributes $3D$. The normal-ordered contribution from the old row is $(d-1)D$, and that from the new row is $qD$, with $d+q=2c$. Their sum is $(2c+2)D$, proving (8) on every body level.

Equations (1), (2), and (8) imply

$$
\boxed{V=\Omega_A+\Omega_B+(c+1)D.}
\tag{9}
$$

In particular $V$ commutes with $\Omega_A,\Omega_B,D$.

## The complete projected axial product

Apply (4) with $\mathbf A=\mathbf J_A$ and $\mathbf B=\mathbf S$. The complete same-spin projection of (3) is

$$
\boxed{
A_{A,T}
=\frac{\Omega_A+\{U_A,V\}/(T+1)}{2T+3}.
}
\tag{10}
$$

This is equivalent to applying the finite extremal projector in the companion axial note. It retains the spin-zero contribution as well as the spin-two contribution.

Since each matched $\Omega$ is invariant, the self-spin part of the actual product derivative is

$$
A_{A,T}\Omega_B+\Omega_AA_{B,T}.
$$

The elementary cross-commutators are

$$
[U_A,\Omega_B]=[U_B,\Omega_A]=0,
\qquad
[U_A,D]=[U_B,D]=0.
\tag{11}
$$

For example $\Omega_B$ commutes with the total $\mathbf J$ and with $\mathbf J_A$, which proves the first identity. Put

$$
W=U_A\Omega_B+U_B\Omega_A.
\tag{12}
$$

Using (9) and (11) in (10) gives the exact invariant operator formula

$$
\boxed{
K'_{\mathrm{ax},T}
=\frac{2K+\{V,W\}/(T+1)}{2T+3}.
}
\tag{13}
$$

All compositions have their literal adjacent body degrees. Formula (13) is a same-spin projection of the actual axial tangent, not a derivative of the artificial shifted polynomial.

## Reduction in the actual kernel-to-cokernel pairing

Another exact commutator follows from (9) and (11):

$$
\boxed{[V,W]=[K,U_A+U_B].}
\tag{14}
$$

Let $X$ be a complete critical kernel vector and let $\ell$ be a complete target cokernel row, so $KX=0$ and $\ell K=0$. Equation (14) implies

$$
\ell\{V,W\}X=2\ell VWX.
$$

Consequently

$$
\boxed{
\ell K'_{\mathrm{ax},T}X
=\frac{2}{(T+1)(2T+3)}\,\ell VWX.
}
\tag{15}
$$

Expanding (9) and dropping only terms with a literal $K$ against the cokernel gives the equivalent expression

$$
\boxed{
\ell VWX
=\ell\left[
U_A\Omega_B\bigl(\Omega_B+(c+1)D\bigr)
+U_B\Omega_A\bigl(\Omega_A+(c+1)D\bigr)
\right]X.
}
\tag{16}
$$

The two summands are interchanged by auxiliary exchange. For a kernel vector and cokernel row in the same exchange sector, their scalar contributions are equal.

The factor $\Omega+(c+1)D$ is the artificial shifted operator at shift $-c-1$. This is the same reflected shift appearing in the exact identity
$(Y_c^{(0)})^{t}=(-1)^cY_c^{(-c-1)}$.
Equation (16) exhibits that reflection in the actual normal, but does not by itself evaluate the scalar.

## The reduced quadrupole coefficient

The traceless direction $G_0=\operatorname{diag}(-1,-1,2)$ obeys

$$
D_{G_0}=3A_{\mathrm{ax}}-\Omega,
\qquad
K'_{G_0}=3K'_{\mathrm{ax}}-2K.
$$

Let $X_{v_T}$ and $X_{v_T^\vee}$ be the actual lifts of a normalized dual highest pair, with the convention of the normal-lift theorem. Its cokernel row is
$\ell(Z)=\langle\tau X_{v_T^\vee},Z\rangle_{-,+}$.
Equation (15) therefore gives

$$
\boxed{
\kappa_c(h,T)
=
\frac{6\,
\langle\tau X_{v_T^\vee},VW X_{v_T}\rangle_{-,+}}
{T(2T-1)(T+1)(2T+3)}.
}
\tag{17}
$$

Every surviving root has $T\ge c+2\ge4$, so all displayed denominators are nonzero. The root-gap theorem already removes couplings between distinct surviving roots. The remaining all-label obligation is thus the nonvanishing of the complete scalar numerator in (17), or equivalently either of the equal one-site contributions in (16).

Equations (10), (13), and (17) reduce that obligation to invariant operators on the fixed formal highest grid. They retain every source correction and the actual cokernel, but they do not assign a sign or prove a nonzero value for the numerator.
