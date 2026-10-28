# Axial anisotropy removes the matched second-compound resonance

Date: 2026-10-28. Status: the exact axial operator on the entire specified body channel is proved invertible for generic axial parameter, uniformly for every integer $h\ge3$. Independent review pending. No full-compound or full-candidate exactness is asserted.

The unit entry was reread in full. The completed [Pell obstruction](spin-compound-cokernel.md) concerns the matched isotropic spin coefficient. This note varies the actual coefficient pairing and keeps the complete ordinary exterior square.

## The actual anisotropic channel

Let $U=\operatorname{Sym}^{2h}H$, $r=h+1$, and retain the body channel
$V_{(2^h)}^{\operatorname{Sp}(2r)}\otimes M_{h,0}$.
Its multiplicity module is the actual $\operatorname{Sp}_4$ representation $(1,1)$, with one-dimensional bottom and top in physical degrees $2r-2$ and $2r+2$.

Choose a complex orthogonal basis $B_1,B_2,B_3$ for the nonzero invariant quadratic multiplication pairing between these two degrees. In that channel,

$$
B_iB_j=\kappa\,\delta_{ij}\,\vartheta,
\qquad \kappa\ne0,
\tag{1}
$$

where $\vartheta$ denotes a fixed nonzero bottom-to-top map. Use the dual Cartesian spin generators $J_1,J_2,J_3$ in the matched operator. For the actual recombination

$$
\Omega_t=\sum_{i=1}^3 t_iJ_i\otimes B_i,
$$

the ordinary second compound on this whole body channel is, up to the fixed nonzero factor in (1),

$$
\left.\sum_{i=1}^3 t_i^2J_i\otimes J_i\right|_{\Lambda^2U}.
\tag{2}
$$

Cross terms vanish by (1). Thus the coefficients in (2) come from the actual exterior body product, rather than an independently chosen quadratic matrix.

Let $J_3$ have weights $m=-h,-h+1,\ldots,h$, and put $E=J_1+iJ_2$, $F=J_1-iJ_2$. Normalize an orthonormal weight basis by

$$
J_3e_m=me_m,\qquad
Ee_m=c_me_{m+1},\qquad
Fe_m=c_{m-1}e_{m-1},\qquad
c_m^2=\mathcal H-m(m+1),\quad
\mathcal H=h(h+1).
\tag{3}
$$

An omitted endpoint coefficient is zero. Set $t_1^2=t_2^2=a\ne0$ and $t_3^2=d$. Then the exact spin operator in (2) is

$$
\boxed{
T_h(a,d)=
\left.d\,J_3\otimes J_3
+\frac a2(E\otimes F+F\otimes E)\right|_{\Lambda^2U}.}
\tag{4}
$$

At $d=a$ this is the isotropic Casimir coupling. The proof below allows all mixing of its total-spin summands caused by changing d.

There is also a direct realization in the original root coordinates of [the matched resonance proof](pfaffian-spin-resonance.md). In its convention, $H_0=2J_3$ and the actual body relations on this channel are

$$
B_+^2=B_-^2=B_0B_+=B_0B_-=0,\qquad
B_+B_-=-2B_0^2,\qquad B_0^2\ne0.
$$

Consequently the concrete one-parameter deformation

$$
\Omega_\lambda=\rho_h(\lambda B_0H_0+B_+E-B_-F)
$$

has the exact second-compound action

$$
\boxed{
\Lambda^2\Omega_\lambda
=4\,T_h(1,\lambda^2)\otimes B_0^2
}
\tag{4a}
$$

on the complete channel. Thus the axial parameter can be realized by changing the actual $B_0H_0$ coefficient alone, with all original relative signs retained.

## The antisymmetric weight block

The operator preserves total weight M. For $M\ge0$, take the antisymmetric basis

$$
v_m^M=e_m\wedge e_{M-m},
\qquad
I_M=\left\{m\in\mathbb Z:
\max(-h,M-h)\le m\le
\left\lfloor\frac{M-1}{2}\right\rfloor\right\}.
\tag{5}
$$

The nonempty blocks have $0\le M\le2h-1$. The negative-weight block is conjugate to the positive-weight block by the simultaneous spin reversal $J_3\mapsto-J_3$, $E\leftrightarrow F$.

Write $T_M(d)$ for the matrix in (5). It is symmetric tridiagonal. Its diagonal and adjacent entries are exactly

$$
\boxed{
\begin{aligned}
(T_M)_{m,m}
&=d\,m(M-m)
-\frac a2c_m^2\,\mathbf1_{\,M=2m+1},\\
(T_M)_{m,m+1}
&=(T_M)_{m+1,m}
=\frac a2c_mc_{M-m-1}
\qquad(m,m+1\in I_M).
\end{aligned}}
\tag{6}
$$

To see the diagonal correction, if the two occupied weights are adjacent, the exchange term sends $(m,m+1)$ to $(m+1,m)$ and contributes the antisymmetric sign. When the occupied weights differ by two, the inward move produces two equal weights and vanishes. Otherwise the exchange term moves to the adjacent basis vector. This derives every entry in (6), including the antisymmetric endpoints.

Let $N_M=|I_M|$. The coefficient of d in (6) is the diagonal matrix with entries $m(M-m)$. It is invertible for $M=0$ and for $h<M\le2h-1$. For $1\le M\le h$ it has exactly one zero entry, the pair $(0,M)$.

## The single zero diagonal entry

For $1\le M\le h$, separate the vector $v_0^M$ from its complement. On that complement write

$$
K_M(d)=dD_M+aR_M,
$$

where every diagonal entry of $D_M$ is nonzero. Let b be the exchange column from $v_0^M$ to the complement, with the factor a removed, and let $\theta_M$ be its exchange diagonal, also with a removed. The exact Schur factor is

$$
a\theta_M-a^2b^{\mathsf T}K_M(d)^{-1}b.
\tag{7}
$$

Over the Laurent field in $d^{-1}$,

$$
K_M(d)^{-1}
=d^{-1}D_M^{-1}+O(d^{-2}).
\tag{8}
$$

This is only an expansion used to identify a nonzero leading coefficient of the actual determinant polynomial. No independent matrix entries or limiting kernel are substituted.

### Weight one

The pair $(0,1)$ is adjacent. Equation (6) gives

$$
\theta_1=-\frac{\mathcal H}{2}\ne0.
\tag{9}
$$

Hence the Schur factor has a nonzero constant leading term $-a\mathcal H/2$.

### Weight two

The inward neighbor $(1,1)$ is zero in the exterior square. The only possible neighbor is $(-1,3)$, which exists for every $h\ge3$. Its d-diagonal entry is $-3$, and its exchange coefficient squared, with a removed, is $\mathcal H(\mathcal H-6)/4$. Therefore

$$
\boxed{
b^{\mathsf T}D_2^{-1}b
=-\frac{\mathcal H(\mathcal H-6)}{12}\ne0
\qquad(h\ge3).}
\tag{10}
$$

The Schur factor consequently has leading term
$a^2\mathcal H(\mathcal H-6)/(12d)$.

### Every weight from three through h

For $3\le M\le h$, the inward neighbor is $(1,M-1)$ and the outward neighbor is $(-1,M+1)$. Their d-diagonal entries are $M-1$ and $-(M+1)$; their exchange coefficients squared, with a removed, are

$$
\frac{\mathcal H}{4}
\bigl(\mathcal H-M(M-1)\bigr),
\qquad
\frac{\mathcal H}{4}
\bigl(\mathcal H-M(M+1)\bigr).
$$

At $M=h$ the outward neighbor is absent, and its displayed coefficient is exactly zero. Thus the same formula covers that boundary. The possible Schur cancellation simplifies exactly to

$$
\boxed{
\begin{aligned}
b^{\mathsf T}D_M^{-1}b
&=\frac{\mathcal H}{4}
\left[
\frac{\mathcal H-M(M-1)}{M-1}
-\frac{\mathcal H-M(M+1)}{M+1}
\right]\\
&=\frac{\mathcal H^2}{2(M^2-1)}>0.
\end{aligned}}
\tag{11}
$$

The Schur factor has nonzero leading term
$-a^2\mathcal H^2/[2(M^2-1)d]$.

## A nonzero determinant for every h

Combining (7)–(11) with the invertible leading diagonal of $K_M$ gives the exact degree of every nonnegative-weight determinant:

$$
\begin{array}{c|c}
\text{Weight block}&\deg_d\det T_M(d)\\ \hline
M=0\ \text{or}\ M>h&N_M\\
M=1&N_M-1\\
2\le M\le h&N_M-2.
\end{array}
\tag{12}
$$

Every leading coefficient in this table is nonzero. The dimensions in its last row are at least two when $h\ge3$, by the explicit neighbors above. Negative weights have the same determinants as their positive partners.

Since $\dim\Lambda^2U=h(2h+1)$, summing the degree losses in (12) proves

$$
\boxed{
\det T_h(a,d)
=\gamma_h\,a^{\,4h-2}d^{\,2h^2-3h+2}
+\text{terms of lower d degree},
\qquad \gamma_h\ne0,\quad h\ge3.}
\tag{13}
$$

The coefficients are rational in the normalization (3): tridiagonal determinants involve the squares of off-diagonal coefficients. The paired positive and negative blocks also show that $\gamma_h$ has sign $(-1)^h$ over the real normalization; only its nonvanishing is needed.

It follows that for every integer $h\ge3$ and every fixed $a\ne0$, only finitely many d fail to give an invertible operator. In particular there are real nonzero d of arbitrarily large magnitude that work. If one wants one formal choice for all h, $a=1$ and a transcendental d over $\mathbb Q$ avoid every nonzero determinant polynomial (13).

## Exact scope of the repair

The anisotropic ordinary second compound is therefore invertible on the entire primitive body channel

$$
\Lambda^2U\otimes V_{(2^h)}^{\operatorname{Sp}(2h+2)}
\otimes M_{h,0}^{2r-2}
\longrightarrow
\Lambda^2U^*\otimes V_{(2^h)}^{\operatorname{Sp}(2h+2)}
\otimes M_{h,0}^{2r+2},
$$

including its full $\Lambda^2U$ spin multiplicity, for generic axial d and every $h\ge3$. Thus the infinite matched-isotropic Pell kernel from the completed note is removed on this channel by an actual deformation preserving the three-dimensional body span.

The proof does not address other primitive body channels, the higher compounds $\Lambda^k\Omega_t$, the incidence map, or the complete Gaussian residual. It gives no full-candidate exactness or RC conclusion. The hypothesis $h\ge3$ is used precisely in the weight-two Schur coefficient (10).

No finite parameter instance, numerical rank calculation, independent audit, RESULT edit, or commit was used.
