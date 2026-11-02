# Actual spin-two curvature and the fusion defect

Date: 2026-11-01. Status: the uniform deformation identities below have complete derivations. They retain the actual kernel-to-cokernel normal and the first-order failure of symmetric fusion. They do not prove that the reduced normal is nonzero for every depth-zero crossed root.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the exact normal-lift theorem in [depth-zero-crossed-normal.md](depth-zero-crossed-normal.md) and the matched Casimir compression in [depth-zero-casimir-compression.md](depth-zero-casimir-compression.md). No fixed-label table or finite physical-parameter rank is computed.

## Exact two-term normal

Let $c\ge2$, $h\ge2c-1$, and retain the complete depth-zero critical, middle and next body spaces. Write

$$
K=\Omega_1\Omega_2,
\qquad \Omega_a=2\sum_iJ_{a,i}S_i,
\qquad J=J_{1,z}+J_{2,z},
\qquad A_a=[J_{a,z},\Omega_a].
\tag{1}
$$

The two auxiliary slots are distinct, while the body multipliers commute. For the actual relative direction $G_0=\operatorname{diag}(-1,-1,2)$, the one-factor derivative is

$$
D_{G_0}=2\Omega-3\operatorname{ad}(J_z)^2\Omega.
\tag{2}
$$

Indeed $\operatorname{ad}(J_z)^2$ is the identity on the transverse auxiliary components and zero on the longitudinal one. In the $x,y,z$ convention, (2) is the literal direction

$$
D_{G_0}=-xF-2yH+zE.
$$

The derivative of the ordinary two-factor product consequently satisfies the exact operator identity

$$
\boxed{
K'_{G_0}=4K-3\operatorname{ad}(J)^2K+6A_1A_2.
}
\tag{3}
$$

The last term comes from the mixed term in the double commutator. It is not a gauge term and must not be discarded.

For crossed-radical vectors $v,w$, let $X_v,X_w$ be the unique complete critical lifts from the normal-lift theorem. Thus $KX_v=KX_w=0$, and

$$
\dot{\mathcal C}_{G_0}(v,w)
=\langle\tau X_v,K'_{G_0}X_w\rangle_{-,+}.
$$

The actual invariant transpose gives $J^t=-J$ and $K^t=K$, and $\tau$ commutes with $J$ and $K$. Moving the outer terms of the double commutator across the pairing therefore gives

$$
\langle\tau X_v,\operatorname{ad}(J)^2K X_w\rangle
=2\langle\tau JX_v,KJX_w\rangle.
$$

Substitution in (3) proves the all-label identity

$$
\boxed{
\dot{\mathcal C}_{G_0}(v,w)
=6\left[
\langle\tau X_v,A_1A_2X_w\rangle
-\langle\tau JX_v,KJX_w\rangle
\right].
}
\tag{4}
$$

Both terms use actual lifts in the complete source. In particular the second term involves the action of the matched product away from its kernel. Knowing only its scalar value on a crossed-root constituent does not determine that term.

For a crossed root of spin $T$ and the invariant dual highest pair normalized as in the normal-lift theorem, (4) gives the exact reduced coefficient

$$
\boxed{
\kappa_c(h,T)=\frac6{T(2T-1)}
\left[
\langle\tau X_{v_T^\vee},A_1A_2X_{v_T}\rangle
-\langle\tau JX_{v_T^\vee},KJX_{v_T}\rangle
\right].
}
\tag{5}
$$

There is no singular denominator here: the crossed compression already excludes spin zero. This is an exact curvature formula, not a claim that either term has a definite sign.

The highest spin-two component has an equally simple version. With auxiliary raising $E_a$, put $D_+=xE=-\tfrac12\operatorname{ad}(E)^2\Omega$. Its product derivative is

$$
K'_{D_+}=-\tfrac12\operatorname{ad}(E_1+E_2)^2K
+[E_1,\Omega_1][E_2,\Omega_2].
\tag{6}
$$

This may be useful for a future highest-weight evaluation of the complete lift; it retains the same mixed correction as (3).

## The actual deformation leaves the Borel relation

For the axial path $\Omega_t=xF-(1+t)yH-zE$, fix the new body spinor $(u,v)$ and write $J_z=H/2$. Its old-spinor differential is

$$
\Omega_t=\mathsf A_t\partial_e+\mathsf B_t\partial_f,
\qquad
\mathsf A_t=vE+(1+t)uJ_z,
\quad
\mathsf B_t=uF-(1+t)vJ_z.
\tag{7}
$$

A direct calculation in the same auxiliary Lie algebra gives

$$
\boxed{
[\mathsf A_t,\mathsf B_t]
-(1+t)(v\mathsf A_t-u\mathsf B_t)
=2\bigl(1-(1+t)^2\bigr)uvJ_z.
}
\tag{8}
$$

The right side has first derivative $-4uvJ_z$. At the matched point the two operators span the Borel plane used by the product embedding; the actual axial deformation leaves that relation at first order. Therefore simply inserting deformed generators into the matched product embedding does not automatically supply a deformed next-kernel frame.

## Fundamental RLL defect

The same obstruction has a precise fusion form. Let $A$ be a scalar $3\times3$ coefficient matrix and put

$$
\ell_r(A)=\sum_i\sigma_{r,i}(A\mathbf J)_i,
\qquad L_r^A(z)=zI+\ell_r(A).
$$

Define the linear operator expression

$$
\Phi_{rs}(M)=
i\sum_{i,j,k,\ell}\epsilon_{ijk}
\sigma_{r,i}\sigma_{s,j}M_{k\ell}J_\ell.
$$

The auxiliary commutator and the Pauli permutation identity give, respectively,

$$
[\ell_r(A),\ell_s(A)]=\Phi_{rs}(\operatorname{cof}A),
\qquad
(\ell_s(A)-\ell_r(A))P_{rs}=\Phi_{rs}(A).
$$

Hence the exact fundamental defect is

$$
\boxed{
[\ell_r(A),\ell_s(A)]
-(\ell_s(A)-\ell_r(A))P_{rs}
=\Phi_{rs}(\operatorname{cof}A-A).
}
\tag{9}
$$

For $A=I+tM$, its derivative is controlled by

$$
\frac{d}{dt}\bigg|_0(\operatorname{cof}A-A)
=(\operatorname{tr}M)I-M^{\mathsf T}-M.
$$

For symmetric traceless $M$, this is exactly $-2M$. Thus the spin-two direction has a nonzero first-order RLL defect even though the matched RLL identity is exact.

The alternating contraction retains the defect more explicitly. Let $\varepsilon_{rs}$ be the invariant contraction of the two fusion spinors and put

$$
Q_A=\sum_i(A\mathbf J)_i(A\mathbf J)_i.
$$

Pauli multiplication gives the full left identity

$$
\boxed{
\varepsilon_{rs}L_r^A(z)L_s^A(z+1)
=[z(z+1)-Q_A]\varepsilon_{rs}
+\varepsilon_{rs}\ell_r(A-\operatorname{cof}A).
}
\tag{10}
$$

For symmetric traceless $M$, its derivative at $A=I+tM$ is

$$
-2(\mathbf J\cdot M\mathbf J)\varepsilon_{rs}
+2\varepsilon_{rs}\ell_r(M).
\tag{11}
$$

The second term survives on the symmetric input space, where the scalar contraction term vanishes. It is the explicit first-order leakage out of the matched symmetric fusion subspace. Any first-order fused-trace calculation must correct that leakage or identify it with the actual moving-kernel correction; treating it as a scalar variation of the quantum determinant changes the normal.

## Why the current energy route stops

The matched compression $J_c$ is a real symmetric Jacobi matrix, so its simple-root derivative has a positive eigenvector interpretation after a sign normalization. Formula (5), however, contains two complete critical-lift expressions, and neither has yet been identified with that Jacobi eigenvector energy. Equations (8)–(11) show explicitly why the identification does not follow by differentiating the matched fusion formula alone.

There is also no automatic positivity in the middle crossed pairing. With compact Hermitian products in the homogeneous model, the old/new exchange has body-spin eigenvalue $(-1)^{c-L}$, and auxiliary exchange has eigenvalue $(-1)^J$. Their product therefore has both signs $(-1)^{c-L+J}$. The actual Frobenius crossing cannot be replaced by a positive norm in a sign argument.

A concrete remaining route is to construct the exact map from a $J_c$ eigenvector to the complete critical lift $X_v$, then evaluate the two terms of (5) together and seek a positive boundary form or a strict interlacing cofactor. No unproved source ansatz is substituted for that actual lift in (4)–(5).

The new formulas retain the actual anisotropic defect and give a precise signed-energy target. They establish neither $\kappa_c(h,T)\ne0$ nor vanishing of inter-root spin-two couplings, and they do not replace the remaining all-label generic compound theorem.
