# The complete next kernel at every label-two depth

Date: 2026-11-01. Status: the uniform polynomial parameterization and its exact kernel below are proved. They extend the primitive next-kernel model to every physical label-two depth. The full crossed radical and the actual antisymmetric lift are not determined here. Independent review is pending.

The [entry](../ENTRY.md) was reread during the resumed exploration. Inputs are the accepted matched first-factor injection, the scalar harmonic Pfaffian algebra, and the complete label-two body presentation. No finite physical parameter instance or numerical rank is used.

## Actual source and full next kernel

Let $s\ge0$, $h\ge\max\{2,s+1\}$, $q=2h+1$, and let $U=R_h=\operatorname{Sym}^{2h}\mathbb C^2$. In Cartesian body coordinates put

$$
S=\mathbb C[x_1,x_2,x_3],\qquad Q=x_1^2+x_2^2+x_3^2.
$$

Let $\Omega(x)$ be the actual matched spin net and $P_h(x)\in U\otimes S_h$ its Pfaffian vector, normalized in the fixed invariant auxiliary form. Its coordinates span the harmonic space $\mathcal H_h$, and

$$
\Omega(x)P_h(x)=0,\qquad\Delta P_h=0,
\qquad (P_h)=\operatorname{Ann}(Q^{h-1}).
\tag{1}
$$

The physical body channel is $M=M_{s,2}$ with symplectic type $(2^{h-s-1},1^2)$. Its three critical levels are

$$
M_s=S_s\otimes\mathbb C^3,\qquad
M_{s+1}=(S_{s+1}\otimes\mathbb C^3)/\nabla\mathcal H_{s+2},
\qquad M_{s+2}.
$$

The accepted [full first-factor theorem](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md) makes

$$
\Omega_-:U\otimes M_s\longrightarrow U^*\otimes M_{s+1}
$$

injective in this nontrivial symplectic type. Its Frobenius transpose $\Omega_+$ is onto. Hence

$$
K_+(h,s)=\ker[\Omega_+:U\otimes M_{s+1}\to U^*\otimes M_{s+2}]
$$

satisfies

$$
\boxed{\dim K_+(h,s)=q(s+1).}
\tag{2}
$$

The actual middle Frobenius map $\Phi_s$ is obtained from the matrix potential

$$
Q^s(2xx^{\mathsf T}-QI_3).
\tag{3}
$$

Its image in the Fischer-dual polynomial model is exactly

$$
\mathcal W_{s+1}=
\{G\in S_{s+1}\otimes\mathbb C^3:
\operatorname{harm}_{s+2}(x\cdot G)=0\}.
\tag{4}
$$

The induced $\Phi_s:M_{s+1}\to\mathcal W_{s+1}$ is an isomorphism. Under this dual description, the next-kernel condition is the literal differential equation $\Omega(\partial)G=0$. The complete body inverse from [the primitive embedding](primitive-next-embedding.md) uses only the middle body degree and therefore applies with that degree set to $s+1$; no auxiliary-spin identification is made in this substitution.

## One uniform scalar-polynomial formula

For $R\in S_{h+s}$ define

$$
F_R=Q\nabla R-2(s+1)xR,
\qquad
G_R=P_h(\partial)F_R.
\tag{5}
$$

The latter belongs to $U\otimes S_{s+1}\otimes\mathbb C^3$. Equation (1), with commuting constant-coefficient operators, gives $\Omega(\partial)G_R=0$.

The remaining full-body constraint is the exact identity

$$
\boxed{x\cdot G_R=-(s+2)Q\,P_h(\partial)R.}
\tag{6}
$$

Here is a uniform derivation. For any homogeneous harmonic polynomial $P$ of degree $h$, and any homogeneous $R$ of degree $h+s$, the commutator identities for polynomial differentiation give

$$
\begin{aligned}
P(\partial)(QR)
&=Q P(\partial)R+2x\cdot\nabla P(\partial)R,\\
\nabla P(\partial)\cdot(Q\nabla R)
&=hQ P(\partial)R+2(h-1)x\cdot\nabla P(\partial)R,\\
\nabla P(\partial)\cdot(xR)
&=x\cdot\nabla P(\partial)R.
\end{aligned}
$$

The harmonicity of $P$ removes every Laplacian-of-$P$ term. Since $x\cdot\nabla R=(h+s)R$, these identities imply for any scalar $\kappa$

$$
x\cdot P(\partial)(Q\nabla R-\kappa xR)
=(s-\kappa)Q P(\partial)R
+(2s+2-\kappa)x\cdot\nabla P(\partial)R.
$$

Taking $\kappa=2(s+1)$ proves (6) componentwise in $P_h$.

The right side of (6) is divisible by $Q$, so its highest harmonic component vanishes. Equations (4) and (6) therefore make

$$
\Psi_{h,s}(R)=\Phi_s^{-1}G_R
\tag{7}
$$

an actual member of the whole next kernel, with all lower harmonic corrections retained.

## The parameter kernel is exactly a quadratic power

**Parameter-kernel theorem.** With negative homogeneous pieces understood as zero,

$$
\boxed{
\ker(R\mapsto G_R)=Q^{s+1}S_{h-s-2}.}
\tag{8}
$$

First recall the exact common differential kernel of the Pfaffian coordinates on homogeneous degree $D=h+s+1$. By the apolar identity (1), it is zero when $D>2h-2$. When $D\le2h-2$, put $r=2h-2-D=h-s-3$. The inverse-system space is

$$
S_r(\partial)Q^{h-1}=Q^{s+2}S_r.
\tag{9}
$$

Every $r$th derivative is divisible by $Q^{h-1-r}=Q^{s+2}$. The map from $S_r$ is injective by the accepted compressed quadratic-power apolar algebra, so the two displayed spaces have equal dimension and the inclusion is equality. Thus

$$
P_h(\partial)F=0
\quad\Longleftrightarrow\quad
F\in Q^{s+2}S_{h-s-3}
\tag{10}
$$

when $h\ge s+3$, while its left side implies $F=0$ in the two smaller physical ranges. The statement applies independently to each vector component.

If $R=Q^{s+1}R_0$, direct differentiation gives

$$
F_R=Q^{s+2}\nabla R_0.
\tag{11}
$$

Equations (9)–(10) show $G_R=0$. At $h=s+2$, $R_0$ is constant and (11) is zero. This proves inclusion of the right side of (8).

Conversely, suppose $G_R=0$. For $h\ge s+3$, (10) makes every component of $F_R$ divisible by $Q^{s+2}$. Euler's identity gives

$$
x\cdot F_R=Q(h-s-2)R.
\tag{12}
$$

Its nonzero scalar factor then forces $R$ to be divisible by $Q^{s+1}$, proving (8) in that range.

If $h=s+1$, the common kernel on degree $D$ is zero, so $F_R=0$. Equation (12) becomes $-QR=0$ and gives $R=0$, agreeing with the absent right side of (8).

If $h=s+2$, again $F_R=0$. In the fraction field this says

$$
\nabla(R/Q^{s+1})=0.
$$

In characteristic zero the quotient is constant. Hence $R$ is a scalar multiple of $Q^{s+1}$, exactly the remaining one-dimensional parameter kernel. This fraction-field argument proves a polynomial divisibility statement; it does not localize the body module. All physical boundary cases of (8) are now included.

## The complete next-kernel theorem

The quotient parameter dimension is

$$
\dim S_{h+s}-\dim S_{h-s-2}
=\binom{h+s+2}{2}-\binom{h-s}{2}
=(2h+1)(s+1).
$$

Combining (2), (7), and (8) proves the actual isomorphism

$$
\boxed{
\Psi_{h,s}:
S_{h+s}/Q^{s+1}S_{h-s-2}
\xrightarrow{\sim}K_+(h,s),
\qquad h\ge\max\{2,s+1\}.}
\tag{13}
$$

Equivalently, Fischer decomposition identifies its domain with

$$
\mathcal P_{h,s}=\ker(\Delta^{s+1}:S_{h+s}\to S_{h-s-2})
=\bigoplus_{j=0}^{s}Q^j\mathcal H_{h+s-2j}.
\tag{14}
$$

Consequently the entire matched representation is multiplicity-free:

$$
\boxed{K_+(h,s)\cong R_{h+s}\oplus R_{h+s-2}\oplus\cdots\oplus R_{h-s}.}
\tag{15}
$$

At $s=h-1$, (13) is exactly the earlier full primitive parameter $S_{2h-1}$. At $s=0$, it is the harmonic space $\mathcal H_h$. Equation (5) fixes the actual relative embedding coefficients of every summand in (15), not only their character.

## The full crossed equation remains explicit

Parameterize a member of $U\otimes K_+$ by a tuple $R_b\in\mathcal P_{h,s}$ and write

$$
Y_{ab}=\Psi_{h,s}(R_b)^a,\qquad
Z_a=\sum_bP_{h,b}Y_{ab}\in S_{h+s+1}\otimes\mathbb C^3.
$$

Fischer adjointness gives the complete crossed-radical condition

$$
\boxed{
x\cdot\Delta Z_a-2(s+1)\operatorname{div}Z_a=0
\quad\text{for every auxiliary index }a.}
\tag{16}
$$

Indeed pairing the crossed form against an arbitrary test parameter $R$ yields $\langle Z_a,F_R\rangle_F$, whose adjoint is the expression in (16). It annihilates the parameter ideal in (8), because that ideal has $G_R=0$. Therefore it lies in the Fischer complement (14), and vanishing against all quotient parameters is exactly literal vanishing in (16).

This is a uniform coupled differential equation on a space of dimension $q^2(s+1)$. Membership in its kernel still requires the unique preceding first-factor lift to be antisymmetric before it defines a raw ordinary-compound source. No rank, parity, or generic nonvanishing claim follows merely from the explicit embedding. The formulas in this note are matched-net formulas; deforming the net must also retain the moving next-kernel embedding and the actual full-cokernel normal.
