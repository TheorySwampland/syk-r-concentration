# The actual depth zero crossed normal and its lift

Date: 2026-11-01. Status: the deformation formula, gauge independence, and exact compound-normal identity below have complete derivations, pending independent review. They retain the full first-factor image, next kernel, and cokernel. They do not prove that the relative spin-two normal is nonzero on every crossed root.

The [entry](../ENTRY.md) was reread in full. The complete [next-kernel embedding](depth-zero-next-embedding.md), [fused realization](depth-zero-fused-spectrum.md), and [crossed Racah polynomial](depth-zero-crossed-racah.md) are starting points. No fixed-label enumeration, numerical rank calculation, or independent re-review is used.

## Fixed actual geometry

Let $c\ge2$, $h\ge2c-1$, and $U=R_h$. Retain the complete body levels

$$
B_-=\operatorname{Sym}^{c+1}H\otimes\operatorname{Sym}^{c-1}H,
\quad
B_0=\operatorname{Sym}^{c}H\otimes\operatorname{Sym}^{c}H,
\quad
B_+=\operatorname{Sym}^{c-1}H\otimes\operatorname{Sym}^{c+1}H.
$$

At the matched net, write

$$
A=\Omega_-:U\otimes B_-\longrightarrow U\otimes B_0,
\qquad
B=\Omega_+:U\otimes B_0\longrightarrow U\otimes B_+.
$$

The accepted first-factor theorem gives $A$ injective and $B$ surjective. Put $I=\operatorname{im}A$, $K=\ker B$. The complete Frobenius transpose gives $K=I^\perp$, using the actual invariant bilinear form, not a positive Hermitian replacement.

Let

$$
Y:U\xrightarrow{\sim}K
$$

be the actual product embedding from the cited note. For two auxiliary copies, let $\tau$ exchange them. Define

$$
\iota_Y:U_{\mathrm{ext}}\otimes U_{\mathrm{par}}
\longrightarrow U_1\otimes U_2\otimes B_0,
\qquad
(\iota_Y(v))_{ab}=\sum_iY_{ai}v_{bi}.
\tag{1}
$$

Thus its image is $K\otimes U$ in the first auxiliary position. The crossed bilinear form is exactly

$$
\boxed{
\mathcal C(v,w)
=\langle\iota_Y(v),\tau\iota_Y(w)\rangle_0.
}
\tag{2}
$$

Here $\langle\, ,\,\rangle_0$ uses both invariant auxiliary forms and the full middle-body Frobenius pairing. Formula (2) is the indexed crossing $\mathscr F_c(Y_{ai},Y_{bj})$; it is not the ordinary Gram form of $\iota_Y$.

## An actual first-order kernel deformation

Let $\Omega_t=\Omega+tD+O(t^2)$ be any actual alternating-net deformation, with the same body module and fixed pairings. Write $B_t=(\Omega_t)_+$ and choose a local complete kernel frame $Y_t$ with $Y_0=Y$. Such a frame exists because the accepted first-factor rank open persists near the matched point.

Its derivative $Z_D=\dot Y_0$ must satisfy the exact equation

$$
\boxed{BZ_D=-D_+Y.}
\tag{3}
$$

Choose any right inverse $S_+:U\otimes B_+\to U\otimes B_0$ of $B$. A complete explicit choice of derivative is

$$
\boxed{Z_D=-S_+D_+Y.}
\tag{4}
$$

For example, in the homogeneous polynomial model with its Bargmann Hermitian products,

$$
S_+=B^\dagger(BB^\dagger)^{-1}.
\tag{5}
$$

The inverse in (5) is nonsingular because $B$ is onto. It acts on the entire target and retains every body spin. The Hermitian adjoint in (5) is only a device for choosing a right inverse; it does not replace the Frobenius pairing in (2).

Every other solution of (3) is $Z_D+YG_D$ for an endomorphism $G_D$ of the parameter copy of $U$. Changing $S_+$ likewise changes (4) only by such a kernel term.

Differentiating (2) therefore gives the actual crossed variation

$$
\boxed{
\dot{\mathcal C}_D(v,w)
=
\langle\iota_{Z_D}(v),\tau\iota_Y(w)\rangle_0
+
\langle\iota_Y(v),\tau\iota_{Z_D}(w)\rangle_0.
}
\tag{6}
$$

Under $Y_t\mapsto Y_t(1+tG_D)$, this variation changes by the congruence term

$$
(1\otimes G_D)^t\mathcal C+\mathcal C(1\otimes G_D).
\tag{7}
$$

Consequently the restriction of (6) to
$\operatorname{rad}\mathcal C\times\operatorname{rad}\mathcal C$
is independent of the kernel frame and of the chosen right inverse.

Quantizing the complete middle body, let $R=\operatorname{Op}_c(Y)$ and $Z=\operatorname{Op}_c(Z_D)$. With the normalization of the crossed-spectrum note, equation (6) is equivalently

$$
\boxed{
\dot{\mathcal C}_D
=(-1)^c(c!)^2P_{12}t_1
\operatorname{Tr}_{W}
\bigl(Z_1R_2+R_1Z_2\bigr).
}
\tag{8}
$$

The actual inverse in (4), followed by the fixed quantization, is part of (8). Differentiating the matched scalar polynomial alone does not compute this inverse or the corresponding primitive correction.

## The unique critical lift

For $v\in\operatorname{rad}\mathcal C$, equation (2) says that
$\tau\iota_Y(v)$ is orthogonal to $K\otimes U$.
Using $K^\perp=I$,

$$
\iota_Y(v)\in(K\otimes U)\cap(U\otimes I).
$$

Because the critical first factor is injective, there is a unique complete critical tensor $X_v$ satisfying

$$
\boxed{
\Omega_2X_v=\iota_Y(v),
\qquad
X_v\in U_1\otimes U_2\otimes B_-.
}
\tag{9}
$$

It satisfies $\Omega_1\Omega_2X_v=0$. No antisymmetry has yet been imposed on $X_v$.

Let

$$
K'_D=D_1\Omega_2+\Omega_1D_2
\tag{10}
$$

be the literal derivative of the ordinary two-factor product. Both terms use the same actual net direction. The body coefficients are even and the auxiliary factors are separate, so the required cross-factor operators commute.

**Normal-lift theorem.** For every crossed-radical pair $v,w$,

$$
\boxed{
\dot{\mathcal C}_D(v,w)
=
\langle\tau X_v,K'_D X_w\rangle_{-,+}.
}
\tag{11}
$$

The right side uses the complete source-target Frobenius pairing. It therefore retains the actual cokernel test.

To prove (11), the differentiated next-kernel equation gives

$$
\Omega_1\iota_{Z_D}(v)=-D_1\iota_Y(v).
$$

Also $\tau\iota_Y(w)=\Omega_1\tau X_w$. The first term in (6), after moving the Frobenius-skew operator $\Omega_1$ to the other slot, is

$$
\langle D_1\iota_Y(v),\tau X_w\rangle_{+,-}.
$$

The second term is
$\langle\tau X_v,D_1\iota_Y(w)\rangle_{-,+}$.
On the other hand, the second summand in (10) obeys

$$
\begin{aligned}
\langle\tau X_v,\Omega_1D_2X_w\rangle
&=-\langle\Omega_1\tau X_v,D_2X_w\rangle\\
&=-\langle\tau\Omega_2X_v,D_2X_w\rangle\\
&=\langle D_1\Omega_2X_v,\tau X_w\rangle.
\end{aligned}
$$

Adding the first summand in (10) reproduces (6), proving the identity. Every transpose here is the actual Frobenius transpose of the full multiplication map.

If both lifts are antisymmetric, then $\tau X_v=-X_v$, and (11) becomes

$$
\boxed{
\dot{\mathcal C}_D(v,w)
=-\langle X_v,K'_D X_w\rangle_{-,+}.
}
\tag{12}
$$

Thus on an antisymmetrically lifted root sector the crossed normal is exactly the negative full compound kernel-to-cokernel normal. It is not merely a dimension proxy or an unprojected nonzero response.

## Relative spin-two direction

In Cartesian notation write the matched net as
$\Omega=2\sum_iJ_iS_i$. A relative coefficient direction $G$ gives the literal deformation

$$
D_G=2\sum_{i,j}G_{ij}J_iS_j.
\tag{13}
$$

Its scalar, antisymmetric, and symmetric-traceless parts transform as spins zero, one, and two.

The scalar part only rescales $\Omega$; its compound derivative is proportional to the old product and vanishes from kernel to cokernel. An antisymmetric $G$ is an infinitesimal rotation, hence an auxiliary conjugation tangent; its product derivative is a commutator with the old product and also has zero kernel-to-cokernel normal. By (11), the same statements hold for the intrinsic crossed normal.

Therefore the first potentially nonzero relative normal is the spin-two family. If $R_T$ is a crossed-root constituent, then its self-block has the form

$$
\pi_T\dot{\mathcal C}_{G}\pi_T
=\kappa_c(h,T)\,
\sum_{i,j}G_{ij}\,
\frac{J_i^{(T)}J_j^{(T)}+J_j^{(T)}J_i^{(T)}}2,
\qquad G=G^{\mathsf T},\quad\operatorname{tr}G=0.
\tag{14}
$$

This follows from the multiplicity-one occurrence of spin two in $\operatorname{End}(R_T)$; the crossed polynomial already excludes $T=0$. It does not prove $\kappa_c(h,T)\ne0$.

For $G_0=\operatorname{diag}(-1,-1,2)$, the operator on the right of (14) is $3J_z^2-T(T+1)I$. Choose a highest vector $v_T$ and its invariant dual $v_T^\vee$ with pairing one. Equations (11) and (14) give the exact coefficient formula

$$
\boxed{
\kappa_c(h,T)
=
\frac{
\langle\tau X_{v_T^\vee},
(D_{G_0,1}\Omega_2+\Omega_1D_{G_0,2})X_{v_T}\rangle_{-,+}
}
{T(2T-1)}.
}
\tag{15}
$$

The actual critical lifts in (9) are essential to this formula. If the root lifts antisymmetrically, (12) supplies the corresponding minus sign in the raw compound interpretation.

For different crossed roots $T,T'$, a spin-two normal can connect them whenever the Clebsch–Gordan range allows it, in particular only if $|T-T'|\le2$. Such off-diagonal blocks must be retained unless an actual exchange-parity or separation argument removes them. Nonzero self-coefficients alone do not establish invertibility of the full normal when several nearby root sectors survive.

## What a derivative-only formula would additionally require

Let $A_0$ denote the total auxiliary Casimir on the parameter space, with eigenvalue $t_T=T(T+1)$. The matched crossed operator is

$$
\mathcal C_0=(c!)^2P_{12}\mathcal P_c^{(h)}(A_0).
$$

This identity describes the matched operator. It does not assert that a relative-net deformation varies only $A_0$ inside that polynomial.

For a polynomial $p$, its exact Fréchet derivative satisfies

$$
\pi_{T'}\,\mathrm Dp(A_0)[B]\,\pi_T
=
p^{[1]}(t_{T'},t_T)\,\pi_{T'}B\pi_T,
\tag{16}
$$

where $p^{[1]}(x,x)=p'(x)$ and
$p^{[1]}(x,y)=(p(x)-p(y))/(x-y)$ for $x\ne y$.
This follows by differentiating each monomial of $p$.

Hence an identification of the actual normal with
$\mathrm D\mathcal P_c^{(h)}(A_0)[B_G]$,
even modulo the gauge congruences (7), would impose two additional facts:

* Its self-block at a root would be proportional to
  $\mathcal P_c^{(h)\prime}(t_T)$.
* Every block between two distinct crossed roots would vanish, because the divided difference in (16) is then zero.

Neither fact follows from the matched polynomial, equivariance, or a simple crossed root. They require an actual tangent identity for the deformation (13), compatible with (3)–(11). The full inverse and moving-kernel correction in (4) are the precise data that such an identity would have to account for.

Equations (4), (8), (11), and (15) supply an exact all-$c$ route to the desired reduced normal. The coefficient has not been evaluated or proved nonzero in this note. The integer-spin root set, antisymmetric lift, possible off-diagonal root couplings, and any resulting generic injection remain separate research steps.
